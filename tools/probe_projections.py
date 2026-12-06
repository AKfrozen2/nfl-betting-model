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


def espn(game, period, limit=50, stats_filter=None):
    stats_filter = stats_filter or {"filterStatsForTopScoringPeriodIds": {"value": 2, "additionalValue": [f"10{SEASON}", f"11{SEASON}"]}}
    flt = {"players": {"limit": limit, "sortPercOwned": {"sortPriority": 1, "sortAsc": False}, **stats_filter}}
    url = (f"https://lm-api-reads.fantasy.espn.com/apis/v3/games/{game}/seasons/{SEASON}"
           f"/segments/0/leaguedefaults/3?scoringPeriodId={period}&view=kona_player_info")
    return get(url, {"X-Fantasy-Filter": json.dumps(flt)})


by_period = lambda p: {"filterStatsForCurrentSeasonScoringPeriodId": {"value": [p]}}
for name, f in {"a": by_period(WEEK),
                "b": {"filterStatsForSourceIds": {"value": [1]}, "filterStatsForSplitTypeIds": {"value": [1]}, **by_period(WEEK)},
                "c": {"filterStatsForTopScoringPeriodIds": {"value": 5, "additionalValue": [f"11{SEASON}{WEEK}", f"11{SEASON}"]}}}.items():
    save(f"espn_nfl_{name}", lambda f=f: espn("ffl", WEEK, 5, f))
save("espn_nba_day", lambda: espn("fba", int(sys.argv[3]), 5, {"filterStatsForTopScoringPeriodIds": {"value": 5, "additionalValue": [f"10{SEASON + 1}", f"11{SEASON + 1}"]}}))
save("espn_nba_day_b", lambda: espn("fba", int(sys.argv[3]), 5, by_period(int(sys.argv[3]))))
pos = "&".join(f"position[]={p}" for p in ("QB", "RB", "WR", "TE"))
save("sleeper_nfl_proj", lambda: get(f"https://api.sleeper.app/projections/nfl/{SEASON}/{WEEK}?season_type=regular&{pos}")[:40])
pass  # save("sleeper_nfl_proj_v1", lambda: get(f"https://api.sleeper.app/v1/projections/nfl/regular/{SEASON}/{WEEK}"))
