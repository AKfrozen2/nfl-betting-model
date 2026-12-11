"""Small OddsPapi test (uses ~4 of the 250 free monthly requests): finds one finished NBA game we logged lines for and
saves the raw responses (fixtures list, current odds, historical odds) so the backfill parser matches the real format.
Writes /tmp/probe/oddspapi_*.json plus a summary. Key comes from the ODDSPAPI_KEY secret; never printed."""
import json, os, sys, urllib.parse, urllib.request
BASE = "https://api.oddspapi.io/v4"
KEY = os.environ["ODDSPAPI_KEY"]
os.makedirs("/tmp/probe", exist_ok=True)
log = []

def get(path, **params):
    params["apiKey"] = KEY
    url = f"{BASE}/{path}?{urllib.parse.urlencode(params)}"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "nfl-betting-model"}), timeout=60) as r:
            body, code, hdr = r.read(), r.status, {k.lower(): v for k, v in r.headers.items()}
    except urllib.error.HTTPError as e:
        body, code, hdr = e.read(), e.code, {k.lower(): v for k, v in e.headers.items()}
    quota = {k: v for k, v in hdr.items() if "limit" in k or "remain" in k or "quota" in k}
    log.append(dict(path=path, params={k: v for k, v in params.items() if k != "apiKey"}, status=code, quota=quota, bytes=len(body)))
    name = path.replace("/", "_")
    open(f"/tmp/probe/oddspapi_{name}.json", "wb").write(body)
    try:
        return json.loads(body)
    except ValueError:
        return None

day_from, day_to = (sys.argv[1] if len(sys.argv) > 1 else "2026-12-07"), (sys.argv[2] if len(sys.argv) > 2 else "2026-12-08")
fx = get("fixtures", sportId=11, **{"from": day_from, "to": day_to})
items = fx if isinstance(fx, list) else (fx or {}).get("data") or (fx or {}).get("fixtures") or []
fid = None
for f in items if isinstance(items, list) else []:
    fid = f.get("fixtureId") or f.get("id")
    if fid: break
if fid:
    get("odds", fixtureId=fid)
    get("historical-odds", fixtureId=fid, bookmakers="fanduel,draftkings,pinnacle")
json.dump(dict(fixture_id=fid, n_fixtures=len(items) if isinstance(items, list) else None,
               sample_fixture=(items[0] if isinstance(items, list) and items else fx), calls=log),
          open("/tmp/probe/oddspapi_summary.json", "w"), indent=1, default=str)
print(json.dumps(log, indent=1))
