"""Parlay research: every 1-5 leg combination of each day's graded edges (all sports, props + game lines mixed).

Reads data/paper_ledger_{nba,nhl,nfl}.csv (written by the graders; ⚠️ edges excluded). For each day and each size k,
grades ALL combinations without listing them (elementary symmetric sums):
  combos = C(n,k) · hits = C(won,k) · model-expected hits = e_k(p) (legs treated as independent)
  payout if priced as the legs multiplied together = e_k(mult over won legs)
Real Underdog parlay prices are lower than the product and only known at lock-in (data/paper_parlays.csv), so the
"product price" ROI is an upper bound; the report also says what share of the product price a parlay must pay to
break even.
Writes reports/parlay_report.md (full, GitHub) and /tmp/parlay_report.md (short, phone / Discord).

usage: python tools/parlay_report.py
"""
import glob, os, sys
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from nightly import short  # noqa: E402

MAXK = 5


def esym(vals, k=MAXK):
    """e_0..e_k of vals (elementary symmetric sums)."""
    e = [1.0] + [0.0] * k
    for v in vals:
        for j in range(k, 0, -1):
            e[j] += e[j - 1] * v
    return e


def day_stats(g):
    e_n = esym([1.0] * len(g)); e_p = esym(g.p); won = g[g.won.astype(bool)]
    e_w = esym([1.0] * len(won)); e_pay = esym(won.mult)
    return {k: dict(combos=e_n[k], hits=e_w[k], exp=e_p[k], pay=e_pay[k]) for k in range(1, MAXK + 1)}


def load():
    fs = sorted(glob.glob("data/paper_ledger_*.csv"))
    if not fs:
        return pd.DataFrame()
    d = pd.concat([pd.read_csv(f) for f in fs], ignore_index=True)
    d = d[(d.bucket == "main") & d.day.notna() & d.p.notna() & d.mult.notna()]
    return d


def table(stats, title):
    md = [f"**{title}**", "", "| legs | combos | hit | hit % | model said | ROI if paid legs × | needs ≥ |",
          "|---|---|---|---|---|---|---|"]
    for k in range(1, MAXK + 1):
        c = sum(s[k]["combos"] for s in stats); h = sum(s[k]["hits"] for s in stats)
        e = sum(s[k]["exp"] for s in stats); pay = sum(s[k]["pay"] for s in stats)
        if c < 1:
            md.append(f"| {k} | 0 | – | – | – | – | – |"); continue
        roi = pay / c - 1
        need = c / pay if pay else float("inf")
        md.append(f"| {k} | {c:,.0f} | {h:,.0f} | {100 * h / c:.1f}% | {100 * e / c:.1f}% | {100 * roi:+.0f}% | "
                  + (f"{100 * need:.0f}%" if pay else "never hit") + " |")
    return md + [""]


def favorites_graded(d):
    """Grade data/favorites/{day}.csv against the paper ledgers (leg key = sport::label on that day)."""
    fs = sorted(glob.glob("data/favorites/*.csv"))
    if not fs or d.empty:
        return [], [], {}
    res = {(r.sport, str(r.day), r.label): bool(r.won) for r in d.itertuples()}
    graded_days = {(r.sport, str(r.day)) for r in d.itertuples()}
    singles, potd, parl = [], [], {}
    for f in fs:
        day = os.path.basename(f)[:10]
        for r in pd.read_csv(f).itertuples():
            legs = [x.split("::", 1) for x in str(r.legs).split(" | ")]
            outs = [res.get((s, day, lab)) for s, lab in legs]
            if any(o is None and (s, day) not in graded_days for (s, _), o in zip(legs, outs)):
                continue                                   # that sport hasn't graded this day yet
            outs = [o for o in outs if o is not None]       # leg not in the ledger = voided / pushed: dropped
            if not outs:
                continue
            won = all(outs)
            if r.type in ("single", "potd"):
                t = dict(won=won, units=(r.mult - 1) if won else -1.0, pc=r.pc)
                singles.append(t)
                if r.type == "potd":
                    potd.append(t)
            else:
                parl.setdefault(int(r.rank), []).append(dict(won=won, pc=r.pc, need=r.need, product=r.mult))
    return singles, potd, parl


def favorites_section(singles, potd, parl):
    if not singles and not parl:
        return []
    row = lambda name, ts: (f"| {name} | {len(ts)} | {sum(t['won'] for t in ts)}–{sum(not t['won'] for t in ts)} | "
                            f"{sum(t['units'] for t in ts):+.1f} | {100 * sum(t['units'] for t in ts) / len(ts):+.1f}% |"
                            if ts else f"| {name} | 0 | – | – | – |")
    md = ["## ⭐ Favorite plays, graded", "", "| | bets | W–L | units | per bet |", "|---|---|---|---|---|",
          row("🏆 Play of the day", potd), row("Top singles (incl. play of the day)", singles), ""]
    if parl:
        md += ["| parlay | played | hit | hit % | corrected % said | units if locked at the 'worth it' price | if paid legs × |",
               "|---|---|---|---|---|---|---|"]
        for k in sorted(parl):
            ts = parl[k]; n = len(ts); h = sum(t["won"] for t in ts)
            at_need = sum((t["need"] - 1) if t["won"] else -1 for t in ts)
            at_prod = sum((t["product"] - 1) if t["won"] else -1 for t in ts)
            md.append(f"| {k} legs | {n} | {h} | {100 * h / n:.0f}% | {100 * sum(t['pc'] for t in ts) / n:.0f}% | "
                      f"{at_need:+.1f} | {at_prod:+.1f} |")
        md += ["", "_Locking in at exactly the 'worth it' price should break even if the corrected % is right; "
                   "above zero means the correction is too cautious, below means still too confident._"]
    return md + [""]


SLIPS = "data/parlay_results.csv"
ICON = dict(won="✅", lost="❌", void="➖")


def record(rows):
    """'2–28, -7.5 units' for slips/bets with .result and .units"""
    w, l = (rows.result == "won").sum(), (rows.result == "lost").sum()
    return f"{w}–{l}, {rows.units.sum():+.1f} units"


def slip_line(r):
    """One short line per slip, led by whose it is when it isn't Rick's: '❌ AlgoNate 5-leg @16.3x · 2 of 5 · missed Mitchell 28+ p+a (25), ...'"""
    live = int(r.legs - r.void)
    txt = lambda v: "" if v != v or not v else str(v).replace("; ", ", ")
    note = txt(getattr(r, "note", ""))
    who = note.split(":")[0].strip() if ":" in note else ""
    who = "" if who in ("Rick", "Outside slip") or len(who) > 20 else who + " · "
    if r.legs == 1:
        return f"{ICON[r.result]} {who}{txt(r.hits) or txt(r.misses) or txt(r.voids)} @{r.mult:.3g}x · {r.units:+.1f}u"
    head = f"{ICON[r.result]} **{who}{int(r.legs)}-leg @{r.mult:.3g}x** · {int(r.hit)} of {live}"
    if r.result == "won":
        return head + f" · {r.units:+.1f}u"
    return head + (f" · missed {txt(r.misses)}" if r.result == "lost" else " · no action")


def slips_md(full=False):
    if not os.path.exists(SLIPS):
        return []
    s = pd.read_csv(SLIPS)
    if s.empty:
        return []
    multi, one = s[s.legs > 1], s[s.legs == 1]
    best = multi[multi.result == "won"].units.max() if (multi.result == "won").any() else 0
    md = ["## 🎟️ Slips so far", f"Parlays: {record(multi)}", f"Singles: {record(one)}"]
    near = ((multi.result == "lost") & (multi.legs - multi.void - multi.hit == 1)).sum()
    md.append(f"One leg short: {near} of {(multi.result == 'lost').sum()} losing parlays")
    if best > 5:
        md.append(f"_One long shot paid {best:+.1f}u; without it parlays are {multi.units.sum() - best:+.1f}u._")
    md.append("")
    if full:
        md += ["## Every slip", ""]
        for day, g in sorted(s.groupby("date"), reverse=True):
            md += [f"**{pd.Timestamp(day):%a %b %-d}**", ""] + [f"- {slip_line(r)}" for r in g.itertuples()] + [""]
        return md
    yday = str((pd.Timestamp.now(tz="America/Denver") - pd.Timedelta(days=1)).date())
    y = s[s.date == yday]
    top = [f"## Last night's slips ({pd.Timestamp(yday):%a %b %-d})"] + ([slip_line(r) for r in y.itertuples()] or ["_None logged._"]) + [""]
    return top + md


def favorites_short(singles, potd, parl):
    if not singles and not parl:
        return []
    f = lambda ts: f"{sum(t['won'] for t in ts)}–{sum(not t['won'] for t in ts)}, {sum(t['units'] for t in ts):+.1f} units"
    md = ["## ⭐ Favorites so far"]
    if potd:
        md.append(f"🏆 Play of the day: {f(potd)}")
    if singles:
        md.append(f"Top singles: {f(singles)}")
    if parl:
        n, h = sum(map(len, parl.values())), sum(t["won"] for ts in parl.values() for t in ts)
        md.append(f"Suggested parlays: {h} of {n} hit (" + ", ".join(
            f"{k}-leg {sum(t['won'] for t in parl[k])}/{len(parl[k])}" for k in sorted(parl)) + ")")
    return md + [""]


def short_table(stats):
    """Phone width: hit % vs the model's % per parlay size."""
    md = ["| legs | hit | model said |", "|---|---|---|"]
    for k in range(1, MAXK + 1):
        c, h, e = (sum(s[k][x] for s in stats) for x in ("combos", "hits", "exp"))
        if c >= 1:
            md.append(f"| {k} | {100 * h / c:.1f}% | {100 * e / c:.1f}% |")
    return md


SPORTS = (("nba", "🏀 NBA"), ("nhl", "🏒 NHL"), ("nfl", "🏈 NFL"))


def group_of(legs):
    sports = {x.split("::", 1)[0] for x in str(legs).split(" | ")}
    return sports.pop() if len(sports) == 1 else "mixed"


def plays_md(d, day):
    """Last night's plays (every paper trade, ⭐ = favorite) and suggested parlays: by sport, then mixed."""
    y = d[d.day.astype(str) == day]
    path = f"data/favorites/{day}.csv"
    F = pd.read_csv(path) if os.path.exists(path) else pd.DataFrame(columns=["type", "rank", "legs", "mult"])
    fav = set(F[F.type != "parlay"].legs)
    res = {f"{r.sport}::{r.label}": bool(r.won) for r in y.itertuples()}
    done = set(y.sport)
    par = {}
    for r in F[F.type == "parlay"].itertuples():
        legs = str(r.legs).split(" | ")
        if {x.split("::")[0] for x in legs} - done:
            continue                                        # one of its sports hasn't graded yet
        outs = [(short(x.split("::", 1)[1]), res[x]) for x in legs if x in res]      # not in the ledger = void
        if outs:
            miss = [n for n, w in outs if not w]
            par.setdefault(group_of(r.legs), []).append(
                f"{'❌' if miss else '✅'} **{int(r.rank)}-leg** · {len(outs) - len(miss)} of {len(outs)}"
                + (f" · missed {', '.join(miss)}" if miss else f" · {r.mult:.1f}x"))
    md = []
    for sp, name in SPORTS:
        g = y[y.sport == sp]
        if g.empty:
            continue
        g = g.assign(star=[f"{sp}::{x}" in fav for x in g.label]).sort_values(["won", "star", "units"], ascending=False)
        w = int(g.won.sum())
        md += [f"## {name}: {w}–{len(g) - w}, {g.units.sum():+.1f} units",
               *[f"{'✅' if r.won else '❌'} {'⭐ ' if r.star else ''}{short(r.label)} · {r.mult:.3g}x" for r in g.itertuples()],
               *par.get(sp, []), ""]
    if par.get("mixed"):
        md += ["## 🔀 Mixed", *par["mixed"], ""]
    return md


def season_md(d):
    f = lambda g: f"{int(g.won.sum())}–{int((~g.won.astype(bool)).sum())}, {g.units.sum():+.1f} units"
    return ["## 📈 Season so far", *[f"{name}: {f(d[d.sport == sp])}" for sp, name in SPORTS if (d.sport == sp).any()], ""]


# Two groups that looked best when 1,299 trades were sorted on Dec 22. Found by looking, so only picks made from
# GROUPS_SINCE on count as the test; the earlier record is shown for comparison. Don't move the cut-offs.
GROUPS_SINCE, GROUPS_NEED = "2026-12-22", 100
GROUPS = (("70%+ chance", lambda d: d.p > 0.70), ("EV 20–30%", lambda d: (d.p * d.mult - 1).between(0.20, 0.30, inclusive="right")))


def groups_md(d):
    """d: graded paper trades, over-30% edges already left out."""
    f = lambda g: (f"{int(g.won.sum())}–{int((~g.won.astype(bool)).sum())}, {g.won.mean():.0%} hit (said {g.p.mean():.0%}), "
                   f"{g.units.sum():+.1f} units") if len(g) else "none graded yet"
    new = d.day.astype(str) >= GROUPS_SINCE
    md = ["## 🔬 Groups being tested"]
    for name, rule in GROUPS:
        g = d[rule(d)]
        n = int(new[g.index].sum())
        md += [f"**{name}** · {n} of {GROUPS_NEED} picks", f"New: {f(g[new[g.index]])}", f"Before Dec 22: {f(g[~new[g.index]])}"]
    rest = d[new & ~pd.concat([rule(d) for _, rule in GROUPS], axis=1).any(axis=1)]
    return md + [f"Everything else since Dec 22: {f(rest)}", ""]


def main():
    d = load()
    yday = str((pd.Timestamp.now(tz="America/Denver") - pd.Timedelta(days=1)).date())
    full, brief = ["# 🎟️ Parlay research", ""] + slips_md(full=True), [f"# 🎯 Play results · {pd.Timestamp(yday):%a %b %-d}"]
    if not d.empty:
        brief += plays_md(d, yday)
    brief += slips_md()
    if d.empty:
        full.append("_No graded edges yet._")
    else:
        fav = favorites_graded(d)
        days = sorted(d.day.unique())
        per = {day: day_stats(g) for day, g in d.groupby("day")}
        last = days[-1]
        brief += season_md(d) + groups_md(d) + favorites_short(*fav)
        brief += ["## Every possible combo of my edges", *short_table(list(per.values())),
                  f"_{len(days)} days, {len(d)} edges. Hit below 'model said' = the model is too confident on parlays._", ""]
        full += favorites_section(*fav)
        full += ["## Every 1–5 leg combination of each day's edges", "",
                 "_NBA + NHL + NFL, props and game lines; ⚠️ excluded. **model said** = average chance the model gave the "
                 "combos (legs as independent). **ROI if paid legs ×** = profit if the legs' multipliers were multiplied "
                 "together (an upper bound: real parlays pay less). **needs ≥** = the share of that product a parlay must "
                 "pay to break even. Paper only._", ""]
        full += table([per[last]], f"Last slate ({last} · {(d.day == last).sum()} edges)")
        full += table(list(per.values()), f"All graded ({len(days)} days · {len(d)} edges)")
    brief.append("## More\n_Paper only. Every slip leg by leg: reports/parlay_report.md on GitHub._")
    os.makedirs("reports", exist_ok=True)
    for path, md in (("reports/parlay_report.md", full), ("/tmp/parlay_report.md", brief)):
        open(path, "w").write("\n".join(md) + "\n")
    print("\n".join(brief))


if __name__ == "__main__":
    main()
