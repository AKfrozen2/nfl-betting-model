"""Decide whether to take a closing-line snapshot. Standard library only, so it runs before any installs.
Uses the free /events endpoint (no quota). Sets run=true in $GITHUB_OUTPUT if a game kicks off within WINDOW minutes."""
import json, os, sys, urllib.request, urllib.parse
from datetime import datetime, timezone, timedelta

WINDOW = int(sys.argv[1]) if len(sys.argv) > 1 else 75

def parse(t): return datetime.fromisoformat(t.replace("Z", "+00:00"))

now = parse(os.environ["NOW"]) if os.environ.get("NOW") else datetime.now(timezone.utc)
fx = os.environ.get("ODDS_FIXTURE_DIR")
if fx:
    evs = json.load(open(os.path.join(fx, "events.json")))
else:
    q = urllib.parse.urlencode({"apiKey": os.environ["ODDS_API_KEY"]})
    with urllib.request.urlopen(f"https://api.the-odds-api.com/v4/sports/americanfootball_nfl/events?{q}", timeout=30) as r:
        evs = json.loads(r.read())

soon = [e for e in evs if now < parse(e["commence_time"]) <= now + timedelta(minutes=WINDOW)]
for e in soon: print("kicking off soon:", e["away_team"], "@", e["home_team"], e["commence_time"])
run = "true" if soon else "false"
print("run =", run)
if os.environ.get("GITHUB_OUTPUT"):
    with open(os.environ["GITHUB_OUTPUT"], "a") as f: f.write(f"run={run}\n")
