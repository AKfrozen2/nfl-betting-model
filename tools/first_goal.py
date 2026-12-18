"""NHL first goalscorer: price, log, and grade. Tracking only (a long shot; we want the numbers).

    python3 tools/first_goal.py log FILE [FILE ...]   # Underdog text: "First goalscorer" then "E. Malkin 15.4x" rows
    python3 tools/first_goal.py grade                  # settle logged days whose games are final (needs the NHL API)

Model: goals arrive as independent Poisson streams. The chance a given player scores the game's first goal is
  (his share of his team's expected goals) x (his team's share of the game's expected goals) x P(at least one goal),
with expected goals from tonight's NHL projections. Shootout goals don't count; no goal at all = every pick loses.
Log: data/nhl_first_goal/{date}.csv. Grading appends to /tmp/nhl_results.md when it settles anything.
"""
import csv, glob, gzip, json, math, os, re, sys, urllib.request

os.environ.setdefault("SPORT", "nhl")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import line_bot as lb

OUT = "data/nhl_first_goal"
COLS = ["logged_at", "date", "game_id", "game", "player_id", "player", "team", "mult", "p_model", "p_book", "ev",
        "result", "first_scorer"]
LANDING = "https://api-web.nhle.com/v1/gamecenter/{gid}/landing"
ROW = re.compile(r"^(.+?)\s+(\d+(?:\.\d+)?)x\b", re.I)


def mean(dist):
    v, c = dist; n = sum(c)
    return sum(a * b for a, b in zip(v, c)) / n if n else 0.0


def price(pid, D, G):
    """-> (p_first, game_id, game label) for one player, or None."""
    p = D["players"][pid]
    gid, g = next(((k, x) for k, x in G["games"].items() if p["team"] in (x["home"], x["away"])), (None, None))
    if not g or "goals" not in p["stats"]: return None
    home = p["team"] == g["home"]
    team_x, total = (g["proj_home"] if home else g["proj_away"]), g["proj_home"] + g["proj_away"]
    lam = mean(p["stats"]["goals"])
    team_lam = sum(mean(q["stats"]["goals"]) for q in D["players"].values() if q["team"] == p["team"] and "goals" in q["stats"])
    if not team_lam or not total: return None
    return (lam / team_lam) * (team_x / total) * (1 - math.exp(-total)), gid, f"{g['away']} @ {g['home']}"


def read_rows(text):
    """Rows under a 'first goal' heading (or anywhere, if the text has no heading)."""
    out, on = [], "first goal" not in text.lower()
    for raw in text.splitlines():
        s = raw.strip()
        if not s: continue
        if not ROW.match(s):
            on = "first goal" in s.lower(); continue
        if on:
            m = ROW.match(s); out.append((m.group(1).strip(), float(m.group(2))))
    return out


def log(files):
    D, G = lb.load_dists()
    rows, msgs = [], []
    for f in files:
        for name, mult in read_rows(open(f).read()):
            hits = lb.find_player(name, D["players"])
            if len(hits) != 1:
                msgs.append(f"❓ {name}: " + ("not in tonight's projections" if not hits else "which one? " +
                            ", ".join(D["players"][h]["name"] for h in hits))); continue
            pid = hits[0]; r = price(pid, D, G)
            if not r: msgs.append(f"❓ {name}: no game"); continue
            p, gid, game = r
            rows.append(dict(logged_at=lb.now_utc(), date=D["date"], game_id=gid, game=game, player_id=pid,
                             player=D["players"][pid]["name"], team=D["players"][pid]["team"], mult=mult,
                             p_model=round(p, 4), p_book=round(1 / mult, 4), ev=round(p * mult - 1, 3),
                             result="", first_scorer=""))
    os.makedirs(OUT, exist_ok=True)
    path = f"{OUT}/{D['date']}.csv"
    new = not os.path.exists(path)
    with open(path, "a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS)
        if new: w.writeheader()
        w.writerows(rows)
    md = [f"**🥇 First goalscorer · {len(rows)} logged** · _tracking only: long shots, logged to build a record_",
          "_% = model's chance he scores the game's first goal · break-even = 1 ÷ multiplier_"]
    for game in dict.fromkeys(r["game"] for r in rows):
        md.append(f"\n**{game}**")
        for r in sorted((r for r in rows if r["game"] == game), key=lambda r: -r["ev"]):
            mark = "⚠️" if r["ev"] > 0.30 else "✅" if r["ev"] > 0.05 else "➖" if r["ev"] > -0.05 else "❌"
            md.append(f"{mark} {r['player']} ({r['team']}) @{r['mult']:g}x · model {r['p_model']:.1%} vs needs "
                      f"{r['p_book']:.1%} · EV {r['ev']:+.0%}")
    print("\n".join(md + ([""] + msgs if msgs else [])))


def first_scorer(gid):
    req = urllib.request.Request(LANDING.format(gid=gid), headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r: b = json.loads(r.read())
    if b.get("gameState") not in ("OFF", "FINAL"): return None
    for per in b.get("summary", {}).get("scoring", []):
        if per.get("periodDescriptor", {}).get("periodType") == "SO": continue
        for g in per.get("goals", []):
            return str(g.get("playerId"))
    return "none"                                    # 0-0 through overtime: nobody scored first


def grade():
    settled, wins, units = 0, 0, 0.0
    for path in sorted(glob.glob(f"{OUT}/*.csv")):
        rows = list(csv.DictReader(open(path)))
        todo = {r["game_id"] for r in rows if not r["result"]}
        if not todo: continue
        firsts = {}
        for gid in todo:
            try: firsts[gid] = first_scorer(gid)
            except Exception as e: print(f"{gid}: {e}", file=sys.stderr)
        for r in rows:
            fs = firsts.get(r["game_id"])
            if r["result"] or fs is None: continue
            r["first_scorer"] = fs; won = fs == str(r["player_id"])
            r["result"] = "W" if won else "L"
            settled += 1; wins += won; units += (float(r["mult"]) - 1) if won else -1
        with open(path, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=COLS); w.writeheader(); w.writerows(rows)
    if not settled: print("nothing to settle"); return
    allr = [r for p in glob.glob(f"{OUT}/*.csv") for r in csv.DictReader(open(p)) if r["result"]]
    tw = sum(r["result"] == "W" for r in allr); tu = sum((float(r["mult"]) - 1) if r["result"] == "W" else -1 for r in allr)
    exp = sum(float(r["p_model"]) for r in allr)
    line = (f"\n**🥇 First goalscorer (tracking)** · last night {wins}/{settled} hit, {units:+.1f}u at 1u each · "
            f"all-time {tw}/{len(allr)} ({tu:+.1f}u) · model expected {exp:.1f} hits")
    print(line)
    with open("/tmp/nhl_results.md", "a") as fh: fh.write(line + "\n")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "log": log(sys.argv[2:])
    elif len(sys.argv) > 1 and sys.argv[1] == "grade": grade()
    else: print(__doc__)
