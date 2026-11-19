"""The Odds API v4 client. Set ODDS_API_KEY. For offline tests set ODDS_FIXTURE_DIR (events.json / odds.json)."""
import json, os, urllib.request, urllib.parse
from datetime import datetime, timezone
import pandas as pd

BASE = "https://api.the-odds-api.com/v4/sports/americanfootball_nfl"
NAME2ABBR = {"Arizona Cardinals":"ARI","Atlanta Falcons":"ATL","Baltimore Ravens":"BAL","Buffalo Bills":"BUF",
 "Carolina Panthers":"CAR","Chicago Bears":"CHI","Cincinnati Bengals":"CIN","Cleveland Browns":"CLE","Dallas Cowboys":"DAL",
 "Denver Broncos":"DEN","Detroit Lions":"DET","Green Bay Packers":"GB","Houston Texans":"HOU","Indianapolis Colts":"IND",
 "Jacksonville Jaguars":"JAX","Kansas City Chiefs":"KC","Las Vegas Raiders":"LV","Los Angeles Chargers":"LAC",
 "Los Angeles Rams":"LA","Miami Dolphins":"MIA","Minnesota Vikings":"MIN","New England Patriots":"NE",
 "New Orleans Saints":"NO","New York Giants":"NYG","New York Jets":"NYJ","Philadelphia Eagles":"PHI",
 "Pittsburgh Steelers":"PIT","San Francisco 49ers":"SF","Seattle Seahawks":"SEA","Tampa Bay Buccaneers":"TB",
 "Tennessee Titans":"TEN","Washington Commanders":"WAS"}


def now_utc():
    """Current UTC time; NOW env var overrides (ISO string) for testing."""
    v = os.environ.get("NOW")
    return pd.Timestamp(v).tz_convert("UTC") if v else pd.Timestamp(datetime.now(timezone.utc))


def _get(path, **params):
    fx = os.environ.get("ODDS_FIXTURE_DIR")
    if fx:
        with open(os.path.join(fx, f"{path}.json")) as f: return json.load(f), {}
    params["apiKey"] = os.environ["ODDS_API_KEY"]
    url = f"{BASE}/{path}?{urllib.parse.urlencode(params)}"
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.loads(r.read()), dict(r.headers)


def events():
    """Upcoming games. Free: does not use quota."""
    data, _ = _get("events")
    return data


def odds_snapshot(kind):
    """One pull of every US book's h2h/spreads/totals (3 credits). Returns long DataFrame."""
    data, hdr = _get("odds", regions="us", markets="h2h,spreads,totals", oddsFormat="american")
    if hdr: print("Odds API credits remaining:", hdr.get("x-requests-remaining"), "| this call:", hdr.get("x-requests-last"))
    ts = now_utc(); rows = []
    for ev in data:
        h, a = NAME2ABBR.get(ev["home_team"]), NAME2ABBR.get(ev["away_team"])
        for bk in ev.get("bookmakers", []):
            for mk in bk.get("markets", []):
                for o in mk.get("outcomes", []):
                    nm = o["name"]
                    side = "home" if nm == ev["home_team"] else "away" if nm == ev["away_team"] else nm.lower()
                    rows.append(dict(snap_ts=ts, kind=kind, event_id=ev["id"], commence_time=pd.Timestamp(ev["commence_time"]),
                                     home_team=h, away_team=a, book=bk["key"], mkt=mk["key"], side=side,
                                     point=o.get("point"), price=o["price"]))
    return pd.DataFrame(rows)
