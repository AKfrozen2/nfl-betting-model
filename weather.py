"""Game-time weather for NFL games (Open-Meteo forecast; free, no key) and its measured effect on the projections.

Effects were measured on 2,600+ outdoor games 2013-2021 vs. each team's leave-one-out expectation
(its offense x the opponent's defense), then checked on held-out 2022-2026 (see reports/weather_effects.md):
  - passing yards  -0.65% per mph of wind above 8 mph   (fit -0.66%, held-out -0.64%)
      of which attempts -0.2%/mph, completions -0.5%/mph, so completion % and yards per catch both drop
  - carries / rush yards  +0.4% per mph above 12 mph   (teams lean on the run in strong wind)
  - very cold (25F or below): passing -4%;  domes / closed roofs: passing +1.5%
  - game totals: 10-19 mph games finish ~1.5 pts under the market (unders 56-57% in both periods);
    20+ mph is already priced by the market, so no total adjustment there.
Standard library only.
"""
import json, urllib.request
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

# home stadium: (lat, lon, indoor). Retractable roofs count as indoor (closed in bad weather).
STADIUMS = {
    "ARI": (33.5276, -112.2626, True), "ATL": (33.7554, -84.4008, True), "BAL": (39.2780, -76.6227, False),
    "BUF": (42.7738, -78.7870, False), "CAR": (35.2258, -80.8528, False), "CHI": (41.8623, -87.6167, False),
    "CIN": (39.0955, -84.5161, False), "CLE": (41.5061, -81.6995, False), "DAL": (32.7473, -97.0945, True),
    "DEN": (39.7439, -105.0201, False), "DET": (42.3400, -83.0456, True), "GB": (44.5013, -88.0622, False),
    "HOU": (29.6847, -95.4107, True), "IND": (39.7601, -86.1639, True), "JAX": (30.3239, -81.6373, False),
    "KC": (39.0489, -94.4839, False), "LV": (36.0909, -115.1833, True), "LAC": (33.9535, -118.3392, True),
    "LA": (33.9535, -118.3392, True), "MIA": (25.9580, -80.2389, False), "MIN": (44.9737, -93.2581, True),
    "NE": (42.0909, -71.2643, False), "NO": (29.9511, -90.0812, True), "NYG": (40.8135, -74.0745, False),
    "NYJ": (40.8135, -74.0745, False), "PHI": (39.9008, -75.1675, False), "PIT": (40.4468, -80.0158, False),
    "SF": (37.4030, -121.9700, False), "SEA": (47.5952, -122.3316, False), "TB": (27.9759, -82.5033, False),
    "TEN": (36.1665, -86.7713, False), "WAS": (38.9078, -76.8645, False),
}
INDOOR_ROOFS = {"dome", "closed"}


def effects(wind, temp, indoor):
    """Multipliers for the props sim + points to add to the game total."""
    if indoor:
        return dict(att=1.0, cmp=1.0, ypc=1.015, car=1.0, total_adj=0.0)
    w = min(max(wind or 0, 0), 30)
    x = max(w - 8, 0)
    att = 1 - 0.002 * x
    cmp_rate = (1 - 0.005 * x) / att                    # completions per attempt
    ypc = (1 - 0.0065 * x) / (1 - 0.005 * x)            # yards per completion
    if temp is not None and temp <= 25:
        ypc *= 0.96
    car = 1 + 0.004 * max(w - 12, 0)
    total_adj = -1.5 if 10 <= w < 20 else 0.0
    return dict(att=att, cmp=cmp_rate, ypc=ypc, car=min(car, 1.08), total_adj=total_adj)


def forecast(lat, lon, kickoff_utc):
    """Wind (mph), temp (F), precip (in/hr), snow at the kickoff hour; averaged over kickoff and the next 2 hours."""
    d0 = kickoff_utc.date()
    url = ("https://api.open-meteo.com/v1/forecast?"
           f"latitude={lat}&longitude={lon}&hourly=temperature_2m,wind_speed_10m,wind_gusts_10m,precipitation,snowfall"
           "&temperature_unit=fahrenheit&wind_speed_unit=mph&precipitation_unit=inch&timezone=UTC"
           f"&start_date={d0}&end_date={d0 + timedelta(days=1)}")
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "nfl-model"}), timeout=20) as r:
        h = json.loads(r.read())["hourly"]
    times = [datetime.fromisoformat(t).replace(tzinfo=timezone.utc) for t in h["time"]]
    idx = [i for i, t in enumerate(times) if kickoff_utc - timedelta(minutes=30) <= t <= kickoff_utc + timedelta(hours=2, minutes=30)]
    if not idx:
        return None
    avg = lambda k: sum(h[k][i] for i in idx) / len(idx)
    return dict(wind=round(avg("wind_speed_10m"), 1), gust=round(max(h["wind_gusts_10m"][i] for i in idx), 1),
                temp=round(avg("temperature_2m")), precip=round(sum(h["precipitation"][i] for i in idx), 2),
                snow=round(sum(h["snowfall"][i] for i in idx), 2))


def game_weather(games):
    """games: DataFrame with game_id, home_team, gameday, gametime (ET), roof, location.
    Returns {game_id: dict(wind, temp, ..., indoor, effects..., label)}; games we can't place get no entry."""
    out = {}
    for g in games.itertuples():
        st = STADIUMS.get(g.home_team)
        if st is None or str(getattr(g, "location", "Home")) == "Neutral":
            continue
        lat, lon, indoor = st
        roof = str(getattr(g, "roof", "") or "").lower()
        indoor = indoor or roof in INDOOR_ROOFS
        info = dict(indoor=indoor, wind=None, temp=None, precip=0.0, snow=0.0)
        if not indoor:
            try:
                ko = datetime.fromisoformat(f"{g.gameday}T{g.gametime}").replace(tzinfo=ZoneInfo("America/New_York"))
                f = forecast(lat, lon, ko.astimezone(timezone.utc))
                if f:
                    info.update(f)
            except Exception as e:
                print("weather unavailable for", g.game_id, e)
        info.update(effects(info["wind"], info["temp"], indoor))
        info["label"] = label(info)
        out[g.game_id] = info
    n_out = sum(1 for v in out.values() if not v["indoor"] and v["wind"] is not None)
    print(f"weather: {len(out)} games placed, {n_out} outdoor forecasts")
    return out


def label(w):
    """Short tag for reports, only when weather moves the numbers (or there's rain/snow worth knowing)."""
    if w["indoor"] or w["wind"] is None:
        return ""
    bits = []
    if w["wind"] >= 10:
        bits.append(f"🌬️ {w['wind']:.0f} mph wind" + (f" (gusts {w['gust']:.0f})" if w.get("gust", 0) >= w["wind"] + 8 else ""))
    if w["temp"] is not None and w["temp"] <= 25:
        bits.append(f"🥶 {w['temp']}°F")
    if w.get("snow", 0) >= 0.1:
        bits.append("❄️ snow")
    elif w.get("precip", 0) >= 0.1:
        bits.append("🌧️ rain")
    if not bits:
        return ""
    py = (w["att"] * w["cmp"] * w["ypc"] - 1) * 100
    tail = f" → passing {py:+.0f}%" if abs(py) >= 1 else ""
    if w["total_adj"]:
        tail += f", total {w['total_adj']:+.1f}"
    return " · ".join(bits) + tail


def record(wx, season, week, path_dir="data/weather"):
    """Append this run's forecasts (one row per outdoor game) so rain/snow effects can be measured once there's a sample.
    The last forecast before kickoff (the pre-kickoff refresh) is the one to use."""
    import csv, os
    from datetime import datetime, timezone
    rows = [dict(logged_at=datetime.now(timezone.utc).isoformat(timespec="seconds"), season=season, week=week, game_id=g,
                 indoor=int(w["indoor"]), wind=w.get("wind"), gust=w.get("gust"), temp=w.get("temp"),
                 precip=w.get("precip"), snow=w.get("snow"))
            for g, w in wx.items() if not w["indoor"] and w.get("wind") is not None]
    if not rows:
        return
    os.makedirs(path_dir, exist_ok=True)
    path = f"{path_dir}/{season}_wk{week:02d}.csv"
    new = not os.path.exists(path)
    with open(path, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        if new: w.writeheader()
        w.writerows(rows)
