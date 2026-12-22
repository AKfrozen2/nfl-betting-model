"""Shared layout for the NBA + NHL results.

results():  the morning post in each sport's channel: every logged line, one short row each.
one_page(): how far off the projections are, paper trades, and one line per shadow test; every full table goes in a
            fold-out appendix below it.
Plays, parlays and the season record live in the parlays channel (tools/parlay_report.py).
"""
import pandas as pd
import shadow

NAMES = dict(nba=("🏀", "NBA"), nhl=("🏒", "NHL"))


def short(label):
    """'Domantas Sabonis rebounds U11.5' -> 'Sabonis u11.5 reb'; 'NY@CLE O219.5' -> 'NY@CLE o219.5'; 'LAC +3' as is."""
    from compact import LOW, last_name
    parts = label.rsplit(" ", 2)
    if len(parts) == 3 and parts[1] in LOW and parts[2][:1] in "OU":
        return f"{last_name(parts[0])} {parts[2].lower()} {LOW[parts[1]]}"
    game, _, side = label.rpartition(" ")
    return f"{game} {side.lower()}" if "@" in game and side[:1] in "OU" else label


def result_line(player, team, stat, line, side, conf, actual, result):
    """'✅ Kolek (NY) u21.5 pra · 92% → 16'"""
    from compact import LOW, last_name
    mark = "➖" if result == "push" else "✅" if result == side else "❌"
    what = ("goal" if side == "over" else "no goal") if stat == "goals" and float(line) == 0.5 else f"{side[0]}{line:g} {LOW.get(stat, stat)}"
    return f"{mark} {last_name(player)} ({team}) {what} · {conf:.0%} → {actual:g}"


def results(sport, day, head, lines, today=None):
    """-> markdown for Discord, or None unless `day` was last night."""
    icon, name = NAMES[sport]
    yday = str((pd.Timestamp(today) if today else pd.Timestamp.now(tz="America/Denver")).date() - pd.Timedelta(days=1))[:10]
    if str(day) != yday or not lines:
        return None
    return "\n".join([f"# {icon} {name} results · {pd.Timestamp(yday):%a %b %-d}", head, "## Every line", *lines,
                      "", "_Plays and parlays are in the parlays channel. Full grading is on GitHub._"]) + "\n"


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
