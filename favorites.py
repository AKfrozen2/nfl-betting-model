"""Favorite plays of the day: the model's best singles, suggested parlays (2-5 legs) and one play of the day.

Built from every line logged today across NBA, NHL and NFL (same edge rule as the rundown / paper trades), then
re-ranked by CORRECTED EV: the model's chance is shrunk by how overconfident it has been on graded paper trades
(actual wins / chances the model gave, separately for props and game lines). ⚠️ edges (EV over +30%) are left out.

Parlays use the favorite singles only. Underdog's parlay price is only known at lock-in, so each parlay shows the
multiplier it needs to be worth playing (1 / corrected chance of all legs hitting) next to the legs multiplied
together. Saves data/favorites/{day}.csv (overwritten each run: the last run of the day is the final list), which
tools/parlay_report.py grades as its own ledger.

usage: python favorites.py [YYYY-MM-DD]      (also called by tools/edge_rundown.py after each rundown)
"""
import glob, itertools, json, math, os, sys

import pandas as pd

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import paper  # noqa: E402

MT = "America/Denver"
OUT_DIR = "data/favorites"
MAX_SINGLES = 8
POOL = 8                      # parlays are built from the top this-many singles
MIN_EVC = 0.01                # corrected EV needed to be a favorite
MIN_GRADED = 100              # graded trades needed before the correction is trusted
SHRINK_FLOOR = 0.70


def corrections():
    """{kind: factor} = actual wins / sum of the model's chances on graded (non-⚠️) paper trades."""
    fs = glob.glob(paper.LEDGER.format("*"))
    out = {"prop": 1.0, "game": 1.0}
    if not fs:
        return out, {}
    d = pd.concat([pd.read_csv(f) for f in fs], ignore_index=True)
    d = d[(d.bucket == "main") & d.p.notna()]
    n = {}
    for kind, g in d.groupby("kind"):
        n[kind] = len(g)
        if len(g) >= MIN_GRADED and g.p.sum() > 0:
            out[kind] = float(min(1.0, max(SHRINK_FLOOR, g.won.astype(bool).sum() / g.p.sum())))
    return out, n


def _read(path, keys):
    if not os.path.exists(path):
        return pd.DataFrame()
    d = pd.read_csv(path, dtype={"player_id": str})
    if "logged_at" in d:
        d = d.sort_values("logged_at")
    return d.drop_duplicates([k for k in keys if k in d], keep="last")


def todays_rows(day):
    """[(sport, kind, row dict)] for every line logged for `day`."""
    rows = []
    for s in ("nba", "nhl"):
        for kind, path, keys in (("prop", f"data/{s}_lines/{day}.csv", ["player_id", "stat", "line"]),
                                 ("game", f"data/{s}_game_lines/{day}.csv", ["kind", "team", "home", "away", "line"])):
            for r in _read(path, keys).to_dict("records"):
                rows.append((s, kind, dict(r, date=day)))
    try:
        wk = json.load(open("data/props/current.json"))
        season, week = wk["season"], wk["week"]
        for kind, path, keys in (("prop", f"data/prop_lines/{season}_wk{week}.csv", ["player_id", "stat", "line"]),
                                 ("game", f"data/game_lines/{season}_wk{week}.csv", ["kind", "team", "home", "away", "line"])):
            d = _read(path, keys)
            if len(d):
                d = d[d.logged_at.astype(str).str[:10] == day]
            for r in d.to_dict("records"):
                rows.append(("nfl", kind, r))
    except (OSError, KeyError, ValueError):
        pass
    return rows


def candidates(day, shrink):
    out = []
    for sport, kind, r in todays_rows(day):
        r = {k: (None if isinstance(v, float) and v != v else v) for k, v in r.items()}
        p = paper.pick_prop(r) if kind == "prop" else paper.pick_game(r)
        if not p or p["ev"] > paper.BIG_EV:
            continue
        pc = p["p"] * shrink[kind]
        mult = p["profit"] + 1
        label = paper.prop_label(r, p) if kind == "prop" else paper.game_label(r, p)
        game = r.get("team") if kind == "prop" else f"{r.get('away')}@{r.get('home')}"
        out.append(dict(sport=sport, kind=kind, label=label, game=game, p=p["p"], pc=pc, mult=mult,
                        ev=p["ev"], evc=pc * mult - 1))
    return sorted(out, key=lambda c: -c["evc"])


def best_parlays(pool):
    """Best combination per size: highest corrected value per leg (product of chance x multiplier)."""
    out = {}
    ok = lambda c: len({(x["sport"], x["game"]) for x in c if x["kind"] == "game"}) == sum(x["kind"] == "game" for x in c)
    for k in range(2, min(5, len(pool)) + 1):
        combos = [c for c in itertools.combinations(pool, k) if ok(c)]      # one game line per game
        if not combos:
            break
        best = max(combos, key=lambda c: math.prod(x["pc"] * x["mult"] for x in c))
        pc = math.prod(x["pc"] for x in best)
        out[k] = dict(legs=list(best), pc=pc, need=1 / pc, product=math.prod(x["mult"] for x in best))
    return out


def tag(c):
    return f"{c['sport'].upper()} {c['label']}"


def render(day, cands, singles, parlays, shrink, n):
    md = [f"## ⭐ Favorite plays · {day}", ""]
    if not cands:
        return md + ["_No edges logged today yet._"]
    if not singles:
        return md + [f"_No favorites: after correcting for the model's overconfidence, none of today's {len(cands)} "
                     "edges is still worth playing._"]
    top = singles[0]
    md += [f"🏆 **Play of the day:** {tag(top)} @{top['mult']:g}x · {top['pc']:.0%} (corrected) · EV {top['evc']:+.0%}", "",
           f"**Top singles ({len(singles)})**"]
    md += [f"{i}. {tag(c)} @{c['mult']:g}x · {c['pc']:.0%} · EV {c['evc']:+.0%}" for i, c in enumerate(singles, 1)]
    if parlays:
        md += ["", "**Suggested parlays** — _lock in only at the multiplier shown or better_"]
        for k, pl in parlays.items():
            md.append(f"- **{k} legs** · {pl['pc']:.0%} to hit · **worth it at ≥{pl['need']:.1f}x** "
                      f"(legs multiplied {pl['product']:.1f}x): " + " + ".join(tag(c) for c in pl["legs"]))
    md += ["", f"_Corrected % = model % × {shrink['prop']:.2f} for props, × {shrink['game']:.2f} for game lines "
               f"(how often graded edges actually hit vs what the model said; {n.get('prop', 0)} props, "
               f"{n.get('game', 0)} game lines graded). ⚠️ edges left out. Paper ledger: graded tomorrow._"]
    return md


def save(day, singles, parlays):
    os.makedirs(OUT_DIR, exist_ok=True)
    rows = [dict(type="potd" if i == 1 else "single", rank=i, legs=f"{c['sport']}::{c['label']}", pc=c["pc"],
                 mult=c["mult"], need=None) for i, c in enumerate(singles, 1)]
    rows += [dict(type="parlay", rank=k, legs=" | ".join(f"{c['sport']}::{c['label']}" for c in pl["legs"]),
                  pc=pl["pc"], mult=pl["product"], need=pl["need"]) for k, pl in parlays.items()]
    pd.DataFrame(rows, columns=["type", "rank", "legs", "pc", "mult", "need"]).to_csv(f"{OUT_DIR}/{day}.csv", index=False)


def build(day=None):
    day = day or str(pd.Timestamp.now(tz=MT).date())
    shrink, n = corrections()
    cands = candidates(day, shrink)
    singles = [c for c in cands if c["evc"] > MIN_EVC][:MAX_SINGLES]
    parlays = best_parlays(singles[:POOL]) if len(singles) >= 2 else {}
    if cands:
        save(day, singles, parlays)
    return "\n".join(render(day, cands, singles, parlays, shrink, n))


if __name__ == "__main__":
    print(build(sys.argv[1] if len(sys.argv) > 1 else None))
