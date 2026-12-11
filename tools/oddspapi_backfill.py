"""Backfill sportsbook NBA player-prop prices (FanDuel, DraftKings, Pinnacle) from OddsPapi's free historical odds,
for the games we logged Underdog lines on, so we can test whether Underdog's lines lag the sharp books.

Free tier: 250 requests/month. Cost per run: 2 (market + player catalogs) + 1 per day range of fixtures + 1 per game.
Games already saved are skipped (no request). MAX_GAMES caps a run.

    ODDSPAPI_KEY=... python tools/oddspapi_backfill.py 2026-11-24 2026-12-10 [max_games] [nba|nfl]

Writes data/{nba|nfl}_book_hist/{date}_{away}_{home}.csv: book, player, stat, line, side, open/close price and time
(close = last price before tip-off).
"""
import csv, glob, gzip, json, os, sys, time, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

BASE = "https://api.oddspapi.io/v4"
BOOKS = "fanduel,draftkings,pinnacle"
SPORT = "nba"
OUT = "data/nba_book_hist"
SPORT_ID = {"nba": 11}                 # NFL's id is looked up from /sports (1 request) on first use
MT = ZoneInfo("America/Denver")
ALIAS_NFL = {"JAC": "JAX", "LA": "LAR", "WSH": "WAS", "LV": "LV"}
ALIAS = {"GSW": "GS", "NOP": "NO", "NYK": "NY", "SAS": "SA", "UTA": "UTAH", "WAS": "WSH", "PHO": "PHX", "BRK": "BKN"}
FIELDS = ["date", "fixture", "home", "away", "book", "market_id", "market", "stat_type", "player_id", "player", "line",
          "side", "open_price", "open_time", "close_price", "close_time", "n_moves"]
used = 0


def get(path, **params):
    global used
    params["apiKey"] = os.environ["ODDSPAPI_KEY"]
    url = f"{BASE}/{path}?{urllib.parse.urlencode(params)}"
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "nfl-betting-model"}), timeout=180) as r:
                used += 1
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            used += 1
            print(f"::warning::{path} HTTP {e.code}: {e.read()[:200]!r}")
            if e.code == 429: time.sleep(30); continue
            return None
        except Exception as e:
            print(f"::warning::{path} {e}"); time.sleep(5)
    return None


def team(abbr):
    return (ALIAS_NFL if SPORT == "nfl" else ALIAS).get(abbr, abbr)


def logged_games():
    """{date: set of teams} from our Underdog line logs. NFL logs are by week: each team counts for the 7 days
    starting the day before its first logged line that week."""
    out = {}
    if SPORT == "nfl":
        for f in glob.glob("data/prop_lines/*.csv") + glob.glob("data/game_lines/*.csv"):
            with open(f) as fh:
                rows = list(csv.DictReader(fh))
            dates = sorted(r["logged_at"][:10] for r in rows if r.get("logged_at"))
            if not dates: continue
            start = datetime.fromisoformat(dates[0]) - timedelta(days=1)
            teams = {r.get("team") for r in rows} | {r.get("home") for r in rows} | {r.get("away") for r in rows}
            for i in range(8):
                out.setdefault((start + timedelta(days=i)).date().isoformat(), set()).update(t for t in teams if t)
        return out
    for f in glob.glob("data/nba_lines/*.csv"):
        d = os.path.basename(f)[:10]
        with open(f) as fh:
            for r in csv.DictReader(fh):
                if r.get("team"): out.setdefault(d, set()).add(r["team"])
    return out


def name_of(raw):
    if "," in raw:
        last, first = raw.split(",", 1)
        return f"{first.strip()} {last.strip()}"
    return raw


def keep_market(name):
    """Main full-game player over/unders (and anytime TD scorer for NFL)."""
    if SPORT == "nfl" and "anytime" in name.lower() and "touchdown" in name.lower():
        return True
    return name.startswith("Over Under Player") and "(incl. overtime)" in name


def main(day_from, day_to, max_games=999):
    os.makedirs(OUT, exist_ok=True)
    want = logged_games()
    if SPORT not in SPORT_ID:
        sports = get("sports") or []
        hit = [x for x in sports if "american football" in str(x.get("sportName", "")).lower()]
        print("sports:", [(x.get("sportId"), x.get("sportName")) for x in sports][:40])
        if not hit:
            print("::error::no American football sport id found"); return
        SPORT_ID[SPORT] = hit[0]["sportId"]
    sid = SPORT_ID[SPORT]
    markets = {m["marketId"]: m for m in (get("markets", sportId=sid) or []) if m.get("playerProp")}
    outcome_name = {o["outcomeId"]: o.get("outcomeName", "") for m in markets.values() for o in m.get("outcomes", [])}
    pj = get("players", sportId=sid) or {}
    players = {str(p["playerId"]): name_of(p["playerName"]) for t in (pj.get("participants") or {}).values() for p in t.get("players", [])}
    print(f"catalog: {len(markets)} prop markets, {len(players)} players")
    json.dump({str(k): {x: v.get(x) for x in ("marketName", "handicap", "statType", "period", "marketType")} for k, v in markets.items()},
              open(f"{OUT}/_markets.json", "w"))

    fixtures, d0, d1 = [], datetime.fromisoformat(day_from), datetime.fromisoformat(day_to)
    while d0 <= d1:                                  # fixtures in 4-day chunks
        e = min(d0 + timedelta(days=3), d1 + timedelta(days=1))
        fx = get("fixtures", sportId=sid, **{"from": d0.date().isoformat(), "to": e.date().isoformat()}) or []
        fixtures += [f for f in fx if f.get("tournamentSlug") == SPORT and f.get("statusName") == "Finished"]
        time.sleep(1.5)
        d0 = e + timedelta(days=1) if e > d0 else d0 + timedelta(days=1)
    games = 0
    for f in sorted({f["fixtureId"]: f for f in fixtures}.values(), key=lambda x: x["startTime"]):
        tip = datetime.fromisoformat(f["startTime"].replace("Z", "+00:00"))
        date = tip.astimezone(MT).date().isoformat()
        home, away = team(f.get("participant1Abbr", "")), team(f.get("participant2Abbr", ""))
        if not ({home, away} & want.get(date, set())):
            continue
        path = f"{OUT}/{date}_{away}_{home}.csv"
        if os.path.exists(path):
            continue
        if games >= max_games:
            break
        h = get("historical-odds", fixtureId=f["fixtureId"], bookmakers=BOOKS)
        games += 1
        rows = []
        for book, bd in ((h or {}).get("bookmakers") or {}).items():
            for mid, m in (bd.get("markets") or {}).items():
                meta = markets.get(int(mid))
                name = (meta or {}).get("marketName") or ""
                if not keep_market(name):
                    continue                            # main full-game O/U props only (skip milestones, quarters)
                for oid, o in (m.get("outcomes") or {}).items():
                    for pid, moves in (o.get("players") or {}).items():
                        pre = [x for x in moves if x.get("price") and x.get("active", True)
                               and datetime.fromisoformat(x["createdAt"].replace("Z", "+00:00")) <= tip]
                        if not pre or pid == "0":
                            continue
                        rows.append(dict(date=date, fixture=f["fixtureId"], home=home, away=away, book=book, market_id=mid,
                                         market=meta.get("marketName"), stat_type=meta.get("statType"), player_id=pid,
                                         player=players.get(pid, ""), line=meta.get("handicap"),
                                         side=outcome_name.get(int(oid), oid), open_price=pre[0]["price"], open_time=pre[0]["createdAt"],
                                         close_price=pre[-1]["price"], close_time=pre[-1]["createdAt"], n_moves=len(pre)))
        with open(path, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
        print(f"{date} {away}@{home}: {len(rows)} prop prices")
        time.sleep(2)
    print(f"done: {games} games pulled, {used} requests used this run")


if __name__ == "__main__":
    if len(sys.argv) > 4 and sys.argv[4] == "nfl":
        SPORT, OUT = "nfl", "data/nfl_book_hist"
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 999)
