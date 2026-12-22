"""One-off, read-only probe of Polymarket US public prices (gateway.polymarket.us, no key): what games and markets are there,
and what do the prices look like? Samples -> /tmp/probe/*.json (pushed to the throwaway 'probe-polymarket' branch).
usage: python tools/probe_polymarket.py 2026-12-22T19:00:00Z 2026-12-23T09:00:00Z"""
import collections, json, os, sys, time, urllib.error, urllib.parse, urllib.request

BASE, OUT = "https://gateway.polymarket.us", "/tmp/probe"
os.makedirs(OUT, exist_ok=True)


def get(path, **q):
    url = f"{BASE}{path}" + (f"?{urllib.parse.urlencode(q, doseq=True)}" if q else "")
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "nfl-betting-model"}), timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        print("HTTP", e.code, url, e.read()[:200])
    except Exception as e:
        print("FAILED", url, repr(e))


def save(name, x):
    json.dump(x, open(f"{OUT}/{name}.json", "w"))


sports = get("/v1/sports"); save("sports", sports)
print("sports:", [(s.get("slug"), [l.get("slug") for l in s.get("leagues", [])][:12]) for s in (sports or {}).get("sports", [])])
events, off = [], 0
while off < 1000:
    page = (get("/v1/events", limit=100, offset=off, active="true", closed="false", startTimeMin=sys.argv[1], startTimeMax=sys.argv[2]) or {}).get("events", [])
    events += page; off += 100
    if len(page) < 100: break
    time.sleep(0.3)
save("events", events)
print(len(events), "events")
for e in events:
    ms = e.get("markets") or []
    kinds = collections.Counter(str(m.get("sportsMarketType") or m.get("marketType") or m.get("sportsMarketTypeV2") or "?") for m in ms)
    print("-", e.get("startTime"), "|", e.get("title"), "|", e.get("slug"), "|", len(ms), dict(kinds.most_common(8)))
if events:
    m = next((m for e in events for m in e.get("markets") or []), None)
    print("market keys:", sorted(m) if m else None); print("event keys:", sorted(events[0]))
    slugs = [m["slug"] for e in events[:3] for m in (e.get("markets") or [])[:3]]
    for s in slugs[:6]:
        b = get(f"/v1/markets/{s}/bbo"); print(s, json.dumps(b)[:400]); time.sleep(0.2)

# The event list only carries each game's main market; look for the spreads, totals and props behind it.
def kinds(ms):
    return dict(collections.Counter(str(m.get("sportsMarketTypeV2") or "?").replace("SPORTS_MARKET_TYPE_", "") + ":" + str(m.get("sportsMarketType")) for m in ms).most_common(40))


games = [e for e in events if e["slug"].startswith(("nba-", "nhl-")) and "-lead-" not in e["slug"]]
full = {}
for e in games:
    d = get(f"/v1/events/slug/{e['slug']}") or {}
    full[e["slug"]] = d.get("event", d)
    time.sleep(0.2)
save("full", full)
print("DETAIL")
for s, d in full.items():
    print("*", s, len(d.get("markets") or []), kinds(d.get("markets") or []))
for label, q in {"gameId": {"gameId": games[0].get("gameId")}, "eventSlug": {"eventSlug": games[0]["slug"]}, "eventId": {"eventId": games[0]["id"]},
                 "slug": {"slug": games[0]["slug"]}, "types": {"sportsMarketTypes": ["SPORTS_MARKET_TYPE_SPREAD", "SPORTS_MARKET_TYPE_TOTAL", "SPORTS_MARKET_TYPE_PROP"]}}.items():
    r = get("/v1/markets", limit=100, active="true", closed="false", **q) or {}
    ms = r.get("markets") or []; save(f"markets_{label}", r)
    print("* markets by", label, len(ms), kinds(ms), [m.get("slug") for m in ms[:4]])
