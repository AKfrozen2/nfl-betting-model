"""Month-end NBA prop prices from other books, using Odds API credits that would otherwise expire.

The free tier gives 500 credits a month and they don't roll over; the NFL tracker uses ~3 per snapshot. On the last
day of each month (Mountain time) this spends what's left above a floor on NBA player props from Underdog, PrizePicks,
DraftKings, FanDuel and the other US books: an "early" pull in the morning and a "late" pull near tip-off, so we can see
(1) whether Underdog's lines differ from the sportsbooks', and (2) which way prop prices move before games.

    python nba/props_pull.py auto              # picks early or late from the clock; nothing outside those windows
    python nba/props_pull.py early|late        # does nothing unless it's the last day of the month
    FORCE=1 python nba/props_pull.py early     # any day (spends credits)
    FORCE=1 SMOKE=1 python nba/props_pull.py early   # any day, 1 game x points only (~2 credits), saved as a test file

Cost: each game costs (markets returned x regions). Never spends below CREDIT_FLOOR, so the NFL tracker keeps its
credits. Safe to trigger twice: a pull already saved for today is skipped.
Writes data/nba_book_props/{date}_{early|late}.csv: one row per book x player x stat x side.
"""
import csv, json, os, sys, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

BASE = "https://api.the-odds-api.com/v4/sports/basketball_nba"
MT = ZoneInfo("America/Denver")
REGIONS = ["us", "us_dfs"]                   # us: DraftKings, FanDuel, BetMGM...; us_dfs: Underdog, PrizePicks, Pick6
MARKETS = {                                   # most useful first; dropped from the end if credits run short
    "player_points": "points", "player_rebounds": "rebounds", "player_assists": "assists",
    "player_points_rebounds_assists": "pra", "player_threes": "threes",
}
CREDIT_FLOOR = 60                             # always left for the NFL tracker
EARLY_SHARE = 0.5                             # the morning pull may use half of what's spare; the late pull the rest
WINDOWS = {"early": (8 * 60, 13 * 60), "late": (15 * 60 + 30, 20 * 60)}   # minutes after midnight, Mountain time
OUT_DIR = "data/nba_book_props"
FIELDS = ["pulled_at", "pull", "event_id", "commence_time", "home", "away", "region", "book", "market", "stat",
          "player", "side", "line", "price"]


def today_mt():
    v = os.environ.get("NOW")                 # testing
    return (datetime.fromisoformat(v) if v else datetime.now(timezone.utc)).astimezone(MT)


def window(d):
    """GitHub starts scheduled runs 4-6 hours late, so the label comes from the real time, not the planned one."""
    m = d.hour * 60 + d.minute
    return next((k for k, (a, b) in WINDOWS.items() if a <= m < b), None)


def is_last_day(d):
    return (d + timedelta(days=1)).month != d.month


def _get(path, **params):
    fx = os.environ.get("ODDS_FIXTURE_DIR")
    if fx:
        name = "events" if path == "events" else "event_odds"
        with open(os.path.join(fx, f"nba_{name}.json")) as f:
            return json.load(f), {"x-requests-remaining": os.environ.get("FIXTURE_REMAINING", "300"), "x-requests-last": "10"}
    params["apiKey"] = os.environ["ODDS_API_KEY"]
    with urllib.request.urlopen(f"{BASE}/{path}?{urllib.parse.urlencode(params)}", timeout=30) as r:
        return json.loads(r.read()), {k.lower(): v for k, v in r.headers.items()}


def remaining_credits():
    """The events list is free and still reports the quota."""
    data, hdr = _get("events")
    left = hdr.get("x-requests-remaining")
    return data, (int(float(left)) if left not in (None, "") else None)


def todays_games(events, now):
    """Games tipping off later today (Mountain time) that haven't started."""
    out = []
    for ev in events:
        t = datetime.fromisoformat(ev["commence_time"].replace("Z", "+00:00"))
        if t > now and t.astimezone(MT).date() == now.date():
            out.append(ev)
    return sorted(out, key=lambda e: e["commence_time"])


def plan(n_games, budget):
    """-> (markets to request, how many games). Keeps every game if it can, dropping the least useful markets first."""
    if n_games == 0 or budget <= 0:
        return [], 0
    mk = list(MARKETS)
    while mk and len(mk) * len(REGIONS) * n_games > budget:
        mk.pop()
    if len(mk) >= 3:
        return mk, n_games
    mk = list(MARKETS)[:3]                    # too many games for even 3 markets: keep 3, cover fewer games
    return mk, max(0, min(n_games, budget // (len(mk) * len(REGIONS))))


def rows_for(ev, data, pull, pulled_at):
    out = []
    for bk in data.get("bookmakers", []):
        region = "us_dfs" if bk["key"] in ("underdog", "prizepicks", "pick6", "parlayplay", "dabble_us_dfs") else "us"
        for m in bk.get("markets", []):
            stat = MARKETS.get(m["key"])
            if not stat: continue
            for o in m.get("outcomes", []):
                out.append(dict(pulled_at=pulled_at, pull=pull, event_id=ev["id"], commence_time=ev["commence_time"],
                                home=ev["home_team"], away=ev["away_team"], region=region, book=bk["key"], market=m["key"],
                                stat=stat, player=o.get("description", ""), side=o.get("name", "").lower(),
                                line=o.get("point", ""), price=o.get("price", "")))
    return out


def main(pull):
    now = today_mt()
    if not (is_last_day(now) or os.environ.get("FORCE")):
        print(f"{now:%Y-%m-%d} isn't the last day of the month; nothing to do."); return 0
    if pull == "auto":
        pull = window(now)
        if not pull:
            print(f"{now:%H:%M} Mountain is outside the early and late windows; nothing to do."); return 0
    path = f"{OUT_DIR}/{now:%Y-%m-%d}_{pull}{'_smoke' if os.environ.get('SMOKE') else ''}.csv"
    if os.path.exists(path):
        print(f"{path} already saved; skipping (no credits spent)."); return 0
    events, left = remaining_credits()
    games = todays_games(events, now)
    if os.environ.get("SMOKE") and not games:   # test on the next game, whatever day it is
        games = sorted((e for e in events if e["commence_time"] > now.astimezone(timezone.utc).isoformat()),
                       key=lambda e: e["commence_time"])[:1]
    if left is None:
        print("::warning::couldn't read remaining credits; not spending any."); return 0
    spare = left - CREDIT_FLOOR
    budget = int(spare * EARLY_SHARE) if pull == "early" else spare
    markets, n = plan(len(games), budget)
    if os.environ.get("SMOKE"):               # live check of names/format: 1 game, points only (~2 credits)
        markets, n = list(MARKETS)[:1], min(n, 1)
    print(f"{len(games)} games today · {left} credits left · floor {CREDIT_FLOOR} · budget {budget} · "
          f"pulling {n} games x {len(markets)} markets x {len(REGIONS)} regions (max {n * len(markets) * len(REGIONS)} credits)")
    if not n:
        return 0
    pulled_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    rows = []
    for ev in games[:n]:
        data, hdr = _get(f"events/{ev['id']}/odds", regions=",".join(REGIONS), markets=",".join(markets), oddsFormat="decimal")
        rows += rows_for(ev, data, pull, pulled_at)
        print(f"  {ev['away_team']} @ {ev['home_team']}: cost {hdr.get('x-requests-last')} · left {hdr.get('x-requests-remaining')}")
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
    books = sorted({r["book"] for r in rows})
    print(f"Saved {len(rows)} prices to {path} from {len(books)} books: {', '.join(books)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in ("early", "late", "auto") else "early"))
