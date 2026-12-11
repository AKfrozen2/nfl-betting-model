"""OddsPapi lookups (~3 requests): market catalog and player names, saved to /tmp/probe."""
import json, os, sys, urllib.parse, urllib.request, gzip
BASE, KEY = "https://api.oddspapi.io/v4", os.environ["ODDSPAPI_KEY"]
os.makedirs("/tmp/probe", exist_ok=True); log = []
def get(path, **params):
    params["apiKey"] = KEY
    try:
        with urllib.request.urlopen(f"{BASE}/{path}?{urllib.parse.urlencode(params)}", timeout=60) as r: body, code = r.read(), r.status
    except urllib.error.HTTPError as e: body, code = e.read(), e.code
    log.append(dict(path=path, params={k: v for k, v in params.items() if k != "apiKey"}, status=code, bytes=len(body), head=body[:300].decode("utf8", "replace")))
    with gzip.open(f"/tmp/probe/oddspapi2_{path.replace('/', '_')}_{len(log)}.json.gz", "wb") as f: f.write(body)
get("markets", sportId=11)
get("participants", sportId=11)
get("players", sportId=11)
json.dump(log, open("/tmp/probe/oddspapi2_summary.json", "w"), indent=1)
print(json.dumps(log, indent=1))
