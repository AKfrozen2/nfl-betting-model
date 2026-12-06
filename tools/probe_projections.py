"""One-off probe: save small samples of outside projection feeds so parsers are written against real data.
Runs in GitHub Actions (this repo's dev workspace can't reach these hosts). Output: /tmp/probe/*.json"""
import json, os, sys, urllib.request

OUT = "/tmp/probe"
os.makedirs(OUT, exist_ok=True)
SEASON, WEEK = int(sys.argv[1]), int(sys.argv[2])
UA = {"User-Agent": "Mozilla/5.0"}


def get(url, headers=None):
    req = urllib.request.Request(url, headers={**UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def save(name, fn):
    try:
        data = fn()
        json.dump(data, open(f"{OUT}/{name}.json", "w"))
        print(name, "ok", len(json.dumps(data)))
    except Exception as e:                       # a probe: record every failure, keep going
        print(name, "FAILED", repr(e))


def espn(game, period, limit=50):
    flt = {"players": {"limit": limit, "sortPercOwned": {"sortPriority": 1, "sortAsc": False},
                       "filterStatsForTopScoringPeriodIds": {"value": 2, "additionalValue": [f"10{SEASON}", f"11{SEASON}"]}}}
    url = (f"https://lm-api-reads.fantasy.espn.com/apis/v3/games/{game}/seasons/{SEASON}"
           f"/segments/0/leaguedefaults/3?scoringPeriodId={period}&view=kona_player_info")
    return get(url, {"X-Fantasy-Filter": json.dumps(flt)})


save("espn_nfl", lambda: espn("ffl", WEEK))
save("espn_nba", lambda: espn("fba", 0))
pos = "&".join(f"position[]={p}" for p in ("QB", "RB", "WR", "TE"))
save("sleeper_nfl_proj", lambda: get(f"https://api.sleeper.app/projections/nfl/{SEASON}/{WEEK}?season_type=regular&{pos}")[:40])
save("sleeper_nfl_proj_v1", lambda: get(f"https://api.sleeper.app/v1/projections/nfl/regular/{SEASON}/{WEEK}"))
