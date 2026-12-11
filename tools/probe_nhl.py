"""One-off: confirm the NHL's public API works from GitHub Actions and save samples of the formats we'd build on."""
import json, os, urllib.request
os.makedirs("/tmp/probe", exist_ok=True)
URLS = {
    "schedule": "https://api-web.nhle.com/v1/schedule/2026-12-10",
    "boxscore": "https://api-web.nhle.com/v1/gamecenter/2025020500/boxscore",
    "pbp": "https://api-web.nhle.com/v1/gamecenter/2025020500/play-by-play",
    "skater_gamelog": "https://api-web.nhle.com/v1/player/8478402/game-log/20252026/2",
    "stats_skaters": "https://api.nhle.com/stats/rest/en/skater/summary?limit=3&cayenneExp=seasonId=20252026%20and%20gameTypeId=2",
    "stats_games": "https://api.nhle.com/stats/rest/en/game?cayenneExp=season=20252026%20and%20gameType=2&limit=3",
}
out = {}
for k, u in URLS.items():
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
            b = r.read(); out[k] = dict(status=r.status, bytes=len(b))
            open(f"/tmp/probe/nhl_{k}.json", "wb").write(b)
    except Exception as e:
        out[k] = dict(error=str(e)[:200])
json.dump(out, open("/tmp/probe/nhl_summary.json", "w"), indent=1)
print(json.dumps(out, indent=1))
