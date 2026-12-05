"""Live NFL news from ESPN: game-status injuries and current team rosters (catches cuts/trades the same day).
Standard library only. nflverse's injury and roster data can lag by a day or more; ESPN updates within minutes,
including game-day inactives (~90 min before kickoff).

news(rw, teams) -> dict with
    out:   {gsis_id: reason}   players to remove (Out / Doubtful / IR / suspended / no longer on the team)
    quest: {gsis_id}           Questionable
    lines: [str]               human-readable list of what was applied
    ok:    bool                False if ESPN was unreachable (callers fall back to nflverse only)
"""
import json, urllib.request

from injury_text import describe, with_injury

UA = {"User-Agent": "Mozilla/5.0"}
ESPN_ABBR = {"LA": "lar", "WAS": "wsh"}                     # nflverse -> ESPN where they differ
OUT_WORDS = ("out", "doubtful", "injured reserve", "ir", "suspension", "suspended", "physically unable",
             "pup", "non-football", "nfi", "inactive", "reserve")


def _get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
        return json.loads(r.read())


def _athlete_id(ath):
    aid = str((ath or {}).get("id") or "")
    if not aid:
        for link in (ath or {}).get("links", []):
            href = link.get("href", "")
            if "/id/" in href:
                aid = href.split("/id/")[1].split("/")[0]
    return aid


INJURY = {}     # {espn_id: 'hamstring strain'}, filled by injuries()


def injuries():
    """{espn_id: status} from ESPN's league-wide injury list (injury descriptions go to INJURY)."""
    out = {}
    INJURY.clear()
    for team in _get("https://site.api.espn.com/apis/site/v2/sports/football/nfl/injuries").get("injuries", []):
        for inj in team.get("injuries", []):
            aid = _athlete_id(inj.get("athlete"))
            if aid:
                out[aid] = (inj.get("status") or "").strip()
                INJURY[aid] = describe(inj)
    return out


def roster_ids(team):
    """ESPN athlete ids currently on a team's roster (None if unavailable)."""
    data = _get(f"https://site.api.espn.com/apis/site/v2/sports/football/nfl/teams/{ESPN_ABBR.get(team, team.lower())}/roster")
    ids = set()
    for grp in data.get("athletes", []):
        for a in grp.get("items", []) if isinstance(grp, dict) and "items" in grp else [grp]:
            aid = _athlete_id(a)
            if aid:
                ids.add(aid)
    return ids or None


def news(rw, teams, ids=None, positions=("QB", "RB", "WR", "TE", "FB")):
    """rw: nflverse weekly roster rows (needs gsis_id, espn_id, team, full_name, position).
    ids: only check these players (the projection pool) so practice-squad churn doesn't create noise."""
    res = {"out": {}, "quest": set(), "lines": [], "ok": True}
    sk = rw[rw.team.isin(teams) & rw.position.isin(positions) & rw.espn_id.notna()].copy()
    if ids is not None:
        sk = sk[sk.gsis_id.isin(ids)]
    sk["espn_id"] = sk.espn_id.astype(str).str.replace(r"\.0$", "", regex=True)
    try:
        inj = injuries()
    except Exception as e:
        print("ESPN injuries unavailable:", e)
        res["ok"] = False
        return res
    for r in sk.itertuples():
        st = inj.get(r.espn_id, "")
        low = st.lower()
        hurt = INJURY.get(r.espn_id, "")
        if low.startswith("question"):
            res["quest"].add(r.gsis_id)
            res["lines"].append(f"{r.full_name} ({r.team}) — {with_injury(st, hurt)} (still projected)")
        elif low and any(low == w or low.startswith(w) for w in OUT_WORDS):
            res["out"][r.gsis_id] = st
            res["lines"].append(f"{r.full_name} ({r.team}) — {with_injury(st, hurt)}")
    # cuts / trades: on nflverse's roster for this team but not on ESPN's current roster
    for team in teams:
        try:
            cur = roster_ids(team)
        except Exception as e:
            print("ESPN roster unavailable for", team, e)
            continue
        if not cur:
            continue
        gone = sk[(sk.team == team) & ~sk.espn_id.isin(cur) & ~sk.gsis_id.isin(res["out"])]
        for r in gone.itertuples():
            res["out"][r.gsis_id] = "no longer on roster"
            res["lines"].append(f"{r.full_name} ({r.team}) — no longer on roster")
    print(f"ESPN news: {len(res['out'])} out, {len(res['quest'])} questionable")
    for ln in res["lines"]:
        print("  ", ln)
    return res
