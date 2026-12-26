"""Who's out tonight (NHL). ESPN's injury list plus data/overrides_nhl.csv for news the list hasn't caught up with.

ESPN has its own player ids, so players match on last name + first three letters + forward/defence/goalie
(that tells Vancouver's two Elias Petterssons apart). Day-to-day players stay in and get listed.
Overrides: date,team,player,status   status = out, or in (plays tonight, even if he missed the last game)."""
import csv, json, os, unicodedata, urllib.request

URL = "https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/injuries"
OUT = ("out", "injured reserve", "ir", "ir-lt", "ir-nr", "suspension", "suspended", "long term injured reserve")
OVERRIDES = "data/overrides_nhl.csv"
LOOKBACK_DAYS = 60                       # a fill-in must have played for the team this recently
SPARE_GOALS = {"F": 0.11, "D": 0.04}     # expected goals for a slot nobody on file fills (a fourth-liner / third pair)


def group(pos):
    return pos if pos in ("D", "G") else "F"


def key(name, pos):
    s = "".join(c for c in unicodedata.normalize("NFKD", str(name)) if not unicodedata.combining(c)).lower()
    w = "".join(c if c.isalpha() or c == " " else "" for c in s).split()
    return (w[0][:3], "".join(w[1:]), group(pos)) if len(w) > 1 else (s, "", group(pos))


def parse(data):
    """ESPN payload -> {key: status}. Entries without a position are skipped rather than guessed."""
    out = {}
    for team in data.get("injuries", []):
        for x in team.get("injuries", []):
            a = x.get("athlete") or {}; pos = (a.get("position") or {}).get("abbreviation")
            if a.get("displayName") and pos:
                out[key(a["displayName"], pos)] = x.get("status", "")
    return out


def espn():
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"}), timeout=20) as r:
            d = parse(json.loads(r.read()))
        print(f"NHL injury list: {len(d)} players"); return d
    except Exception as e:                # no list: project as before rather than not at all
        print(f"::warning::NHL injury list unavailable: {e}"); return {}


def overrides(day, path=OVERRIDES):
    if not os.path.exists(path):
        return {}
    return {(r["team"], r["player"].strip().lower()): r["status"].strip().lower() for r in csv.DictReader(open(path)) if r["date"] == str(day)}


def lineup(past, ros, team, day, inj, ovr):
    """past: the team's skater rows, oldest first. ros: {player_id: name/pos}.
    -> (player ids for tonight, notes, unfilled slots by group). Starts from last game's skaters, drops the ones who are
    out, and fills each hole with the healthy same-group skater who played for the team most recently."""
    import pandas as pd
    def state(pid):
        r = ros[pid]
        return ovr.get((team, r["name"].lower())) or ("out" if inj.get(key(r["name"], r["pos"]), "").lower() in OUT else "")
    last = [p for p in past[past.game_id == past.game_id.iloc[-1]].player_id if p in ros]
    out = [p for p in last if state(p) == "out"]; keep = [p for p in last if p not in out]
    recent = past[past.date >= pd.Timestamp(day) - pd.Timedelta(days=LOOKBACK_DAYS)].player_id.tolist()[::-1]
    spare = [p for p in dict.fromkeys(recent) if p in ros and p not in last and state(p) != "out"]
    notes = [f"{ros[p]['name']} ({team}) out" for p in out]
    size = {g: sum(group(ros[p]["pos"]) == g for p in last) for g in ("F", "D")}
    back = [p for p in dict.fromkeys(past.player_id.tolist()[::-1]) if p in ros and p not in last and state(p) == "in"]
    for p in back:
        keep.append(p); notes.append(f"{ros[p]['name']} ({team}) back in")
    holes = {}
    for g in ("F", "D"):
        need = size[g] - sum(group(ros[p]["pos"]) == g for p in keep)
        for p in [p for p in spare if p not in keep and group(ros[p]["pos"]) == g][:max(need, 0)]:
            keep.append(p); need -= 1; notes.append(f"{ros[p]['name']} ({team}) fills in")
        if need < 0:                      # someone is back: the lightest-used skater in his group sits
            toi = past[past.game_id == past.game_id.iloc[-1]].set_index("player_id").toi
            for p in sorted([p for p in keep if p in last and group(ros[p]["pos"]) == g], key=lambda p: toi[p])[:-need]:
                keep.remove(p); notes.append(f"{ros[p]['name']} ({team}) assumed to sit")
        holes[g] = max(need, 0)
    return keep, notes, holes


def is_out(name, pos, team, inj, ovr):
    s = ovr.get((team, name.lower()))
    return s == "out" if s else inj.get(key(name, pos), "").lower() in OUT
