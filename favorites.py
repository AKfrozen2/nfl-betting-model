"""Favorite plays of the day: the model's best singles, suggested parlays (2-5 legs) and one play of the day.

Built from every line logged today across NBA, NHL and NFL (same edge rule as the rundown / paper trades), then
re-ranked by CORRECTED EV: the model's chance is shrunk by how overconfident it has been on graded paper trades
(actual wins / chances the model gave, separately for props and game lines). ⚠️ edges (EV over +30%) are left out.

Posted by sport (every edge, ⭐ = still worth it after the correction), then mixed parlays that span two or more sports.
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
from nightly import short  # noqa: E402
from tools.edge_rundown import game_edges, prop_edges  # noqa: E402  (same wording as the edge rundown Rick likes)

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


def candidate(sport, kind, r, p, shrink):
    """One edge as a dict: its label, rundown wording, chance, corrected chance and EVs."""
    pc = p["p"] * shrink[kind]
    mult = p["profit"] + 1
    label = paper.prop_label(r, p) if kind == "prop" else paper.game_label(r, p)
    game = r.get("team") if kind == "prop" else f"{r.get('away')}@{r.get('home')}"
    text = (prop_edges([r], sport) if kind == "prop" else game_edges([r])) or [dict(text=label)]
    return dict(sport=sport, kind=kind, text=text[0]["text"], label=label, game=game, p=p["p"], pc=pc, mult=mult,
                ev=p["ev"], evc=pc * mult - 1)


PROP_KEY, GAME_KEY = ("player_id", "stat", "line"), ("kind", "team", "home", "away", "line")


def line_key(kind, r):
    return "|".join([kind] + [str(r.get(k)) for k in (PROP_KEY if kind == "prop" else GAME_KEY)])


def rechecked(day):
    """{sport: {line key: state}} from today's re-checks (plays_update.py): the newest view of each logged line."""
    out = {}
    for s in ("nba", "nhl"):
        try:
            out[s] = json.load(open(f"data/plays_state/{day}_{s}.json"))
        except (OSError, ValueError):
            pass
    return out


def current_pick(kind, r, st):
    """The play a re-check left on this line, as a pick dict, or None when it's no longer one."""
    if not st["label"]:
        return None
    a, b = paper._prices(r.get("odds"))
    if kind == "game" and r.get("kind") != "ml":
        b = paper._prices(r.get("odds_other"))[0]
    for side, pr in zip(("over", "under") if kind == "prop" else ("this", "other"), (a, b)):
        p = dict(side=side, profit=pr, ev=st["ev"], p=(st["ev"] + 1) / (pr + 1)) if pr else None
        if p and (paper.prop_label(r, p) if kind == "prop" else paper.game_label(r, p)) == st["label"]:
            return p
    return None


def candidates(day, shrink):
    out = []
    states = rechecked(day)
    for sport, kind, r in todays_rows(day):
        r = {k: (None if isinstance(v, float) and v != v else v) for k, v in r.items()}
        st = states.get(sport, {}).get(line_key(kind, r))
        p = current_pick(kind, r, st) if st else paper.pick_prop(r) if kind == "prop" else paper.pick_game(r)
        if not p or p["ev"] > paper.BIG_EV:
            continue
        c = candidate(sport, kind, r, p, shrink)
        out.append(dict(c, text=st["text"]) if st else c)
    return sorted(out, key=lambda c: -c["evc"])


def best_parlays(pool, mixed=False):
    """mixed=True: only combinations that use two or more sports. Best combination per size: highest corrected value per leg (product of chance x multiplier)."""
    out = {}
    ok = lambda c: len({(x["sport"], x["game"]) for x in c if x["kind"] == "game"}) == sum(x["kind"] == "game" for x in c)
    for k in range(2, min(5, len(pool)) + 1):
        combos = [c for c in itertools.combinations(pool, k) if ok(c) and (not mixed or len({x["sport"] for x in c}) > 1)]      # one game line per game
        if not combos:
            break
        best = max(combos, key=lambda c: math.prod(x["pc"] * x["mult"] for x in c))
        pc = math.prod(x["pc"] for x in best)
        out[k] = dict(legs=list(best), pc=pc, need=1 / pc, product=math.prod(x["mult"] for x in best))
    return out


SPORTS = (("nba", "🏀 NBA"), ("nhl", "🏒 NHL"), ("nfl", "🏈 NFL"))


def parlay_lines(parlays):
    return [f"**{k}-leg** · {pl['pc']:.0%} · play at {pl['need']:.1f}x or better\n" + " + ".join(short(c["label"]) for c in pl["legs"])
            for k, pl in parlays.items()]


def render(day, cands, singles, groups, logged):
    """groups: {'nba': {2: parlay, ...}, ..., 'mixed': {...}}; logged: sports with lines in today."""
    fav = {(c["sport"], c["label"]) for c in singles}
    md = [f"# 🎯 Plays · {pd.Timestamp(day):%a %b %-d}"]
    if singles:
        t = singles[0]
        md.append(f"🏆 **Play of the day:** {short(t['label'])} ({t['sport'].upper()}) · {t['mult']:g}x · {t['pc']:.0%} corrected")
    elif cands:
        md.append("_No play of the day: nothing holds up after correcting for the model's overconfidence._")
    for sp, name in SPORTS:
        mine = sorted((c for c in cands if c["sport"] == sp), key=lambda c: ((sp, c["label"]) not in fav, -c["ev"]))
        if sp == "nfl" and sp not in logged:
            continue
        md += [f"## {name}"]
        if not mine:
            md.append("_No edges today_" if sp in logged else "_Waiting on lines_"); continue
        for kind, name2 in (("prop", "Props"), ("game", "Game lines")):
            k = [c for c in mine if c["kind"] == kind]
            if k:
                md += [f"**{name2} ({len(k)})**", *[f"✅ {'⭐ ' if (sp, c['label']) in fav else ''}{c['text']}" for c in k], ""]
        md += ["**Parlays**"] + (parlay_lines(groups.get(sp, {})) or ["_None worth playing_"])
    md += ["## 🔀 Mixed"] + (parlay_lines(groups.get("mixed", {})) or ["_Needs ⭐ plays from two sports_"])
    return md + ["", "_⭐ = still worth it after correcting for overconfidence. Paper only; graded tomorrow._"]


def save(day, singles, groups):
    os.makedirs(OUT_DIR, exist_ok=True)
    rows = [dict(type="potd" if i == 1 else "single", rank=i, legs=f"{c['sport']}::{c['label']}", pc=c["pc"],
                 mult=c["mult"], need=None) for i, c in enumerate(singles, 1)]
    rows += [dict(type="parlay", rank=k, legs=" | ".join(f"{c['sport']}::{c['label']}" for c in pl["legs"]),
                  pc=pl["pc"], mult=pl["product"], need=pl["need"]) for ps in groups.values() for k, pl in ps.items()]
    pd.DataFrame(rows, columns=["type", "rank", "legs", "pc", "mult", "need"]).to_csv(f"{OUT_DIR}/{day}.csv", index=False)


def build(day=None):
    day = day or str(pd.Timestamp.now(tz=MT).date())
    shrink, _ = corrections()
    cands = candidates(day, shrink)
    good = [c for c in cands if c["evc"] > MIN_EVC]
    singles = good[:MAX_SINGLES]
    groups = {sp: best_parlays([c for c in good if c["sport"] == sp][:POOL]) for sp, _ in SPORTS}
    groups["mixed"] = best_parlays(good[:POOL], mixed=True)
    if cands:
        save(day, singles, groups)
    return "\n".join(render(day, cands, singles, groups, {r[0] for r in todays_rows(day)}))


if __name__ == "__main__":
    print(build(sys.argv[1] if len(sys.argv) > 1 else None))
