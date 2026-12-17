"""Parlay research: every 1-5 leg combination of each day's graded edges (all sports, props + game lines mixed).

Reads data/paper_ledger_{nba,nhl,nfl}.csv (written by the graders; ⚠️ edges excluded). For each day and each size k,
grades ALL combinations without listing them (elementary symmetric sums):
  combos = C(n,k) · hits = C(won,k) · model-expected hits = e_k(p) (legs treated as independent)
  payout if priced as the legs multiplied together = e_k(mult over won legs)
Real Underdog parlay prices are lower than the product and only known at lock-in (data/paper_parlays.csv), so the
"product price" ROI is an upper bound; the report also says what share of the product price a parlay must pay to
break even. Writes reports/parlay_report.md and /tmp/parlay_report.md.

usage: python tools/parlay_report.py
"""
import glob, os
import pandas as pd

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


def main():
    d = load()
    md = ["# 🎟️ Parlay research", "",
          "_Every 1–5 leg combination of each day's graded edges (NBA + NHL + NFL, props and game lines; ⚠️ excluded). "
          "**model said** = average chance the model gave the combos (legs as independent). **ROI if paid legs ×** = profit "
          "if Underdog paid the legs' multipliers multiplied together (an upper bound: real parlays pay less). "
          "**needs ≥** = the share of that product a parlay must pay to break even. Paper only._", ""]
    if d.empty:
        md.append("_No graded edges yet._")
    else:
        days = sorted(d.day.unique())
        per = {day: day_stats(g) for day, g in d.groupby("day")}
        last = days[-1]
        n_last = (d.day == last).sum()
        md += table([per[last]], f"Last slate ({last} · {n_last} edges)")
        md += table(list(per.values()), f"All graded ({len(days)} days · {len(d)} edges)")
        md += ["_Hit % well below **model said** means the model is overconfident on combos; real-price results "
               "for parlays you lock in are in each sport's 🎟️ section._"]
    out = "\n".join(md) + "\n"
    os.makedirs("reports", exist_ok=True)
    open("reports/parlay_report.md", "w").write(out)
    open("/tmp/parlay_report.md", "w").write(out)
    print(out)


if __name__ == "__main__":
    main()
