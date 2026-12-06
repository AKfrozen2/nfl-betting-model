"""Outside stat projections (ESPN, Sleeper) saved next to ours, so we can (1) show a consensus beside each line and
(2) grade every source the same way we grade the model. Shared core: a sport adds a fetcher returning rows of
(source, name, team, stat, proj); matching, saving and the consensus are common.

Writes data/external/{sport}/{season}_wk{week:02d}.csv (NFL) with columns:
    source, player_id, player, team, stat, proj
Only players we also project are kept (matched on normalized name + team), so every row is comparable.
pandas is imported only where it's needed: line_bot reads the consensus with the standard library alone.

usage: python external_proj.py            (season/week from data/props/current.json)
"""
import csv, gzip, json, os, re, sys, unicodedata, urllib.request
from collections import defaultdict

UA = {"User-Agent": "Mozilla/5.0"}
TIMEOUT = 60
OUT_DIR = "data/external"
SUFFIX = re.compile(r"\b(jr|sr|ii|iii|iv|v)\b")

# ESPN proTeamId -> our team abbreviations (nflverse style)
ESPN_NFL_TEAM = {1: "ATL", 2: "BUF", 3: "CHI", 4: "CIN", 5: "CLE", 6: "DAL", 7: "DEN", 8: "DET", 9: "GB", 10: "TEN",
                 11: "IND", 12: "KC", 13: "LV", 14: "LA", 15: "MIA", 16: "MIN", 17: "NE", 18: "NO", 19: "NYG", 20: "NYJ",
                 21: "PHI", 22: "ARI", 23: "PIT", 24: "LAC", 25: "SF", 26: "SEA", 27: "TB", 28: "WAS", 29: "CAR",
                 30: "JAX", 33: "BAL", 34: "HOU"}
# ESPN stat ids (checked against nflverse box scores for Week 12): ours <- espn
ESPN_NFL_STAT = {"pass_att": "0", "completions": "1", "pass_yds": "3", "pass_tds": "4", "ints": "20",
                 "carries": "23", "rush_yds": "24", "receptions": "53", "rec_yds": "42", "targets": "58"}
ESPN_TD_IDS = ("25", "43")                       # rush TD, rec TD -> our "tds" (anytime-TD stat excludes passing)
ESPN_SLOTS = [0, 2, 4, 6]                        # QB, RB, WR, TE
ESPN_PROJECTION, ESPN_WEEKLY = 1, 1              # statSourceId, statSplitTypeId

SLEEPER_STAT = {"pass_att": "pass_att", "completions": "pass_cmp", "pass_yds": "pass_yd", "pass_tds": "pass_td",
                "ints": "pass_int", "carries": "rush_att", "rush_yds": "rush_yd", "receptions": "rec",
                "rec_yds": "rec_yd", "targets": "rec_tgt"}
SLEEPER_TEAM_FIX = {"LAR": "LA", "WSH": "WAS", "JAC": "JAX"}


def get_json(url, headers=None):
    req = urllib.request.Request(url, headers={**UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return json.load(r)


def norm_name(name):
    s = unicodedata.normalize("NFKD", str(name)).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z ]", "", s.replace("-", " "))
    return " ".join(SUFFIX.sub("", s).split())


def with_combos(rows):
    """Add the combo stats we price (rush+rec yds) wherever both parts exist."""
    import pandas as pd
    df = pd.DataFrame(rows)
    if df.empty:
        return df
    wide = df.pivot_table(index=["source", "name", "team"], columns="stat", values="proj", aggfunc="first")
    if {"rush_yds", "rec_yds"} <= set(wide.columns):
        combo = (wide.rush_yds.fillna(0) + wide.rec_yds.fillna(0)).rename("proj").reset_index()
        df = pd.concat([df, combo.assign(stat="rush_rec_yds")], ignore_index=True)
    return df


# ---------- fetchers: each returns rows of dict(source, name, team, stat, proj)

def espn_nfl(season, week):
    flt = {"players": {"limit": 2000, "filterSlotIds": {"value": ESPN_SLOTS},
                       "filterStatsForCurrentSeasonScoringPeriodId": {"value": [week]},
                       "sortPercOwned": {"sortPriority": 1, "sortAsc": False}}}
    url = (f"https://lm-api-reads.fantasy.espn.com/apis/v3/games/ffl/seasons/{season}/segments/0/leaguedefaults/3"
           f"?scoringPeriodId={week}&view=kona_player_info")
    rows = []
    for entry in get_json(url, {"X-Fantasy-Filter": json.dumps(flt)})["players"]:
        p = entry["player"]
        proj = next((s["stats"] for s in p.get("stats", []) if s.get("scoringPeriodId") == week
                     and s.get("statSourceId") == ESPN_PROJECTION and s.get("statSplitTypeId") == ESPN_WEEKLY), None)
        team = ESPN_NFL_TEAM.get(p.get("proTeamId"))
        if not proj or not team:
            continue
        base = dict(source="ESPN", name=p["fullName"], team=team)
        rows += [dict(base, stat=ours, proj=float(proj[sid])) for ours, sid in ESPN_NFL_STAT.items() if sid in proj]
        rows.append(dict(base, stat="tds", proj=sum(float(proj.get(i, 0)) for i in ESPN_TD_IDS)))
    return rows


def sleeper_nfl(season, week):
    pos = "&".join(f"position[]={p}" for p in ("QB", "RB", "WR", "TE"))
    rows = []
    for entry in get_json(f"https://api.sleeper.app/projections/nfl/{season}/{week}?season_type=regular&{pos}"):
        p, st = entry.get("player") or {}, entry.get("stats") or {}
        team = SLEEPER_TEAM_FIX.get(entry.get("team") or p.get("team"), entry.get("team") or p.get("team"))
        if not team or not st.get("gp"):          # gp 0: not expected to play (bye / out)
            continue
        base = dict(source="Sleeper", name=f"{p.get('first_name', '')} {p.get('last_name', '')}", team=team)
        rows += [dict(base, stat=ours, proj=float(st[k])) for ours, k in SLEEPER_STAT.items() if k in st]
        rows.append(dict(base, stat="tds", proj=float(st.get("rush_td", 0)) + float(st.get("rec_td", 0))))
    return rows


NFL_SOURCES = {"ESPN": espn_nfl, "Sleeper": sleeper_nfl}


# ---------- shared: match to our players, save, consensus

def match_to_ours(df, ours):
    """ours: DataFrame(player_id, player, team). Keep rows whose (normalized name, team) we also project."""
    import pandas as pd
    key = ours.assign(nk=ours.player.map(norm_name))[["player_id", "player", "team", "nk"]]
    df = df.assign(nk=df.name.map(norm_name))
    return df.merge(key, on=["nk", "team"], how="inner")[["source", "player_id", "player", "team", "stat", "proj"]]


def path_for(sport, season, week):
    return f"{OUT_DIR}/{sport}/{season}_wk{week:02d}.csv"


def collect(sources, args, ours):
    import pandas as pd
    frames = []
    for name, fetch in sources.items():
        try:
            rows = with_combos(fetch(*args))
            got = match_to_ours(rows, ours) if len(rows) else rows
            print(f"{name}: {len(rows)} rows fetched, {len(got)} matched to our players")
            frames.append(got)
        except Exception as e:                    # one source failing must not stop the others
            print(f"::warning::{name} projections failed: {e!r}")
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()


def consensus(sport, season, week):
    """{(player_id, stat): (mean of sources, {source: proj})}, or {} if nothing saved for that week."""
    path = path_for(sport, season, week)
    if not os.path.exists(path):
        return {}
    by_key = defaultdict(dict)
    for r in csv.DictReader(open(path)):
        by_key[(r["player_id"], r["stat"])][r["source"]] = float(r["proj"])
    return {k: (sum(v.values()) / len(v), v) for k, v in by_key.items()}


def our_nfl_players(dist_path):
    import pandas as pd
    with gzip.open(dist_path, "rt") as f:
        players = json.load(f)["players"]
    return pd.DataFrame([dict(player_id=k, player=v["name"], team=v["team"]) for k, v in players.items()])


def main():
    cur = json.load(open("data/props/current.json"))
    season, week = cur["season"], cur["week"]
    df = collect(NFL_SOURCES, (season, week), our_nfl_players(cur["dist"]))
    if df.empty:
        print("no outside projections collected"); return
    save(df, path_for("nfl", season, week))


def save(df, path):
    """Overwrite with the fresh pull, but keep earlier rows for players no longer in it: once a game kicks off our
    refresh stops projecting its players, and their pre-kickoff numbers are the ones to grade."""
    import pandas as pd
    key = ["source", "player_id", "stat"]
    if os.path.exists(path):
        old = pd.read_csv(path, dtype={"player_id": str})
        old = old.merge(df[key].drop_duplicates(), on=key, how="left", indicator=True)
        df = pd.concat([old[old._merge == "left_only"].drop(columns="_merge"), df], ignore_index=True)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    df.round(2).to_csv(path, index=False)
    print(f"saved {len(df)} rows -> {path}")


if __name__ == "__main__":
    sys.exit(main())
