"""Price a slip from tonight's projections and, with --log, add it to data/paper_parlays.csv (graded in the morning).
usage: python tools/price_slip.py nba|nhl|nfl MULTIPLIER "Name: title" "leg;leg;..." [--log]
legs: prop|player_id|stat|line|name (over) · TEAM|HOME|AWAY|spread|+pts · over|HOME|AWAY|total|line
Two numbers per leg: the model, and the model mixed 50/50 with tonight's logged price. Legs are treated as independent."""
import csv, datetime, glob, gzip, json, math, os, sys, zoneinfo
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT); os.chdir(ROOT)
import pandas as pd
from pricing import market_blend, profit_from_text

FILE = "data/paper_parlays.csv"
lo = lambda p: math.log(min(max(p, 1e-4), 1 - 1e-4) / (1 - min(max(p, 1e-4), 1 - 1e-4)))
ex = lambda x: 1 / (1 + math.exp(-x))


def tail(d, line, sign=1):
    """P(sign * value > line) from [[values], [counts]]; ties (pushes) drop out."""
    w = sum(c for v, c in zip(*d) if sign * v > line); l_ = sum(c for v, c in zip(*d) if sign * v < line)
    return w / (w + l_)


def leg(x, D, props, games):
    """-> (label, model chance, 50/50 chance). The 50/50 one shifts the whole curve by how far tonight's price moved the logged line."""
    f = x.split("|")
    if f[0] == "prop":
        p = tail(D["players"][f[1]]["stats"][f[2]], float(f[3])); r = props[(props.player_id == f[1]) & (props.stat == f[2])]
        shift = lo(r.p_over_adj.iloc[-1]) - lo(r.p_over.iloc[-1]) if len(r) and r.p_over_adj.notna().iloc[-1] else 0
        return f"{f[4]} {f[2]} {float(f[3]) + .5:.0f}+", p, ex(lo(p) + shift)
    g = next(g for g in D["games"].values() if (g["home"], g["away"]) == (f[1], f[2])) if isinstance(D["games"], dict) else None
    q = games[(games.home == f[1]) & (games.away == f[2]) & (games.kind == f[3])]; r = q.iloc[-1] if len(q) else None
    if f[3] == "total":
        s = 1 if f[0].lower().startswith("o") else -1; p = tail(g["total"], s * float(f[4]), s); flip = s < 0
    else:
        s = 1 if f[0] == f[1] else -1; p = tail(g["margin"], -float(f[4] or 0), s); flip = r is not None and r.team != f[0]
    shift = 0
    if r is not None and isinstance(r.odds_other, str):
        w, l_, _ = market_blend(r.p_win, r.p_lose, profit_from_text(r.odds), profit_from_text(r.odds_other), w=.5)
        shift = lo(w / (w + l_)) - lo(r.p_win / (r.p_win + r.p_lose))
    return f"{f[0]} {f[3]} {f[4]} ({f[2]}@{f[1]})", p, ex(lo(p) + (-shift if flip else shift))


if __name__ == "__main__":
    sport, mult, note, legs = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]
    if sport == "nfl":                      # a week's file, not a day's: the slip is dated today (Mountain time)
        path = sorted(glob.glob("data/props/*_dist.json.gz"))[-1]; wk = os.path.basename(path).replace("_dist.json.gz", "")
        D = json.load(gzip.open(path, "rt")); D["games"] = json.load(gzip.open(f"data/games/{wk}_dist.json.gz", "rt"))["games"]
        day = datetime.datetime.now(zoneinfo.ZoneInfo("America/Denver")).date().isoformat()
        props = pd.read_csv(f"data/prop_lines/{wk}.csv", dtype={"player_id": str}); games = pd.read_csv(f"data/game_lines/{wk}.csv")
    else:
        path = sorted(glob.glob(f"data/{sport}/*_dist.json.gz"))[-1]; D = json.load(gzip.open(path, "rt")); day = D["date"]
        props = pd.read_csv(f"data/{sport}_lines/{day}.csv", dtype={"player_id": str}); games = pd.read_csv(f"data/{sport}_game_lines/{day}.csv")
    a = b = 1.0
    for x in legs.split(";"):
        n, p, q = leg(x, D, props, games); a *= p; b *= q; print(f"{n:40} model {p:.1%} · with price {q:.1%}")
    print(f"ALL: model {a:.2%} (EV {a * mult - 1:+.0%}) · with price {b:.2%} (EV {b * mult - 1:+.0%}) · needs {1 / mult:.2%}")
    if "--log" in sys.argv:
        have = list(csv.DictReader(open(FILE)))
        if any(r["date"] == day and r["legs"] == legs and r["note"] == note for r in have):
            print("already logged"); sys.exit(0)
        pid = f"p{max(int(r['id'][1:]) for r in have) + 1}"
        with open(FILE, "a", newline="") as fh:
            fh.write(f'{day},{sport},{pid},{mult:g},{b:.4f},"{legs}","{note}"\n')
        print("logged", pid)
