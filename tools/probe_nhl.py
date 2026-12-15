"""One-off: sample the NHL API for a game-day (schedule, pre-game landing/boxscore/right-rail, rosters) -> /tmp/probe."""
import json, os, sys, urllib.request
from datetime import datetime, timedelta, timezone

os.makedirs("/tmp/probe", exist_ok=True)
def get(path):
    url = "https://api-web.nhle.com/v1/" + path
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
            return json.loads(r.read())
    except Exception as e:
        return {"_error": str(e), "_url": url}
def save(name, obj):
    json.dump(obj, open(f"/tmp/probe/{name}.json", "w"), indent=1)

day = sys.argv[1] if len(sys.argv) > 1 else (datetime.now(timezone.utc) - timedelta(hours=7)).date().isoformat()
sch = get(f"schedule/{day}"); save("schedule", sch)
games = [g for w in sch.get("gameWeek", []) if w.get("date") == day for g in w.get("games", [])]
print(day, len(games), "games")
for g in games[:2]:
    gid = g["id"]
    for part in ("landing", "boxscore", "right-rail"):
        save(f"{gid}_{part}", get(f"gamecenter/{gid}/{part}"))
    for side in ("awayTeam", "homeTeam"):
        ab = g[side]["abbrev"]
        save(f"roster_{ab}", get(f"roster/{ab}/current"))
        save(f"clubsched_{ab}", get(f"club-schedule-season/{ab}/now"))
