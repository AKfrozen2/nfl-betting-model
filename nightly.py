"""Shared layout for the NBA + NHL results: the short morning Discord post and the one-page grading summary.

morning():  paper trades + that sport's favorites from the last slate. Nothing about lines we wouldn't have bet.
one_page(): how far off the projections are, paper trades, and one line per shadow test; every full table goes in a
            fold-out appendix below it.
"""
import csv, os
import pandas as pd
import shadow

NAMES = dict(nba=("🏀", "NBA"), nhl=("🏒", "NHL"))
MAX_LINES = 30


def _rec(ts):
    w = sum(t["won"] for t in ts)
    return f"{w}–{len(ts) - w}, {sum(t['units'] for t in ts):+.1f} units"


def _short(label):
    """'Domantas Sabonis rebounds U11.5' -> 'Sabonis u11.5 reb'; game labels stay as they are."""
    from compact import LOW, last_name
    parts = label.rsplit(" ", 2)
    if len(parts) == 3 and parts[1] in LOW and parts[2][:1] in "OU":
        return f"{last_name(parts[0])} {parts[2].lower()} {LOW[parts[1]]}"
    return label


def favorites_lines(sport, day, trades):
    path = f"data/favorites/{day}.csv"
    if not os.path.exists(path):
        return []
    res = {t["label"]: t for t in trades if t["day"] == day}
    out = []
    for r in csv.DictReader(open(path)):
        s, _, label = r["legs"].partition("::")
        if r["type"] == "parlay" or s != sport or label not in res:
            continue
        won = res[label]["won"]
        out.append(f"{'✅' if won else '❌'} {'🏆 ' if r['type'] == 'potd' else ''}{_short(label)} @{float(r['mult']):g}x")
    return out


def morning(sport, trades, today=None):
    """-> markdown for Discord, or None when last night had nothing graded."""
    icon, name = NAMES[sport]
    main = [t for t in trades if t["bucket"] == "main"]
    yday = str((pd.Timestamp(today) if today else pd.Timestamp.now(tz="America/Denver")).date() - pd.Timedelta(days=1))[:10]
    y = [t for t in main if t["day"] == yday]
    if not any(t["day"] == yday for t in trades):
        return None
    md = [f"# {icon} {name} results · {pd.Timestamp(yday):%a %b %-d}", f"## 📒 Paper trades: {_rec(y)}" if y else "## 📒 Paper trades: none"]
    for kind, lab in (("game", "Game lines"), ("prop", "Props")):
        k = [t for t in y if t["kind"] == kind]
        if k:
            md.append(f"**{lab}: {_rec(k)}**")
            k = sorted(k, key=lambda t: (not t["won"], -t["units"]))
            md += [f"{'✅' if t['won'] else '❌'} {_short(t['label'])} @{t['mult']:.3g}x" for t in k[:MAX_LINES]]
            if len(k) > MAX_LINES:
                md.append(f"_+{len(k) - MAX_LINES} more on GitHub_")
    fav = favorites_lines(sport, yday, trades)
    if fav:
        md += ["", f"## ⭐ Favorites: {sum(x[0] == '✅' for x in fav)}–{sum(x[0] == '❌' for x in fav)}", *fav]
    md += ["", "## 📈 Season so far", _rec(main), f"Game lines {_rec([t for t in main if t['kind'] == 'game'])}",
           f"Props {_rec([t for t in main if t['kind'] == 'prop'])}", f"_Paper only. Full grading: reports/{sport}_grading.md on GitHub._"]
    return "\n".join(md) + "\n"


def one_page(sport, proj_md, paper_md, detail_md):
    """Summary on top, everything else folded away."""
    md = [f"## {NAMES[sport][1]} grading: one page", "", *proj_md, *paper_md]
    if shadow.VERDICTS:
        md += ["### 🧪 Shadow tests", *[f"- {v}" for v in shadow.VERDICTS],
               "_Promoted only after a few hundred graded lines, and only if it is more accurate._", ""]
    return md + ["<details><summary>Appendix: every table and last night's lines</summary>", "", *detail_md, "", "</details>"]


def range_table(rows):
    """rows: dicts stat, mu, y, d80=(lo,hi), d90=(lo,hi) -> the 'how far off' table used by NBA and NFL."""
    d = pd.DataFrame(rows)
    out = []
    for s, g in d.groupby("stat", sort=False):
        ins = lambda c: f"{sum(a <= y <= b for (a, b), y in zip(g[c], g.y)) / len(g):.0%}"
        out.append(dict(stat=s, players=len(g), avg_projected=round(g.mu.mean(), 2), avg_actual=round(g.y.mean(), 2),
                        avg_miss=round((g.y - g.mu).abs().mean(), 2), inside_80=ins("d80"), inside_90=ins("d90")))
    return pd.DataFrame(out).to_markdown(index=False)
