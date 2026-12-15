"""Shadow models: alternative versions that run beside the live model on paper.

A shadow never changes what the line bot shows you. It logs its own chance for each line (column `shadow`, JSON
{name: [p_win, p_lose]}) and the graders compare it with the live model on the same lines, at your real prices.
Promote a shadow only after it beats live over a few hundred graded lines.

To add one: write a function row -> (p_win, p_lose) or None (None = this shadow has no opinion on that line), then
add it to SHADOWS with the date it started. It may only use what was known when the line was logged.
"""
import json
import math
import re

from pricing import market_blend

CLEAR_EV = 0.05


def _profit(odds):
    m = re.search(r"(\d+(?:\.\d+)?)x", str(odds or ""))
    return float(m.group(1)) - 1 if m else None


def game_market50(r):
    """Game lines: 50/50 log-odds mix of the model with Underdog's no-vig price. Two-sided prices only
    (spreads, totals); a lone moneyline price can't be de-vigged reliably, so no opinion there."""
    a, b = _profit(r.get("odds")), _profit(r.get("odds_other"))
    if a is None or b is None:
        return None
    w, l_, _ = market_blend(float(r["p_win"]), float(r["p_lose"]), a, b, w=0.5)
    return round(w, 4), round(l_, 4)


SHADOWS = {
    "game_market50": dict(kind="game", started="2026-12-15", fn=game_market50,
                          about="Game lines mixed 50/50 with Underdog's price (live = model alone)"),
}


def shadow_json(kind, row):
    """Shadow chances for a freshly logged row, as the JSON string stored in its `shadow` column ('' if none)."""
    out = {}
    for name, s in SHADOWS.items():
        if s["kind"] == kind:
            v = s["fn"](row)
            if v:
                out[name] = list(v)
    return json.dumps(out, separators=(",", ":")) if out else ""


def _shadow_for(row, name):
    """The logged shadow chance, else recompute it (allowed: shadows only use what was logged with the line)."""
    try:
        v = json.loads(row.get("shadow") or "{}").get(name)
    except (TypeError, ValueError):
        v = None
    return tuple(v) if v else SHADOWS[name]["fn"](row)


def _money(p_win, p_lose, a, b, won):
    """Bet the side with EV over +5% (if any) at its price -> units for this line, or None for no bet."""
    best = None
    for pw, pl, pr, side_won in ((p_win, p_lose, a, won), (p_lose, p_win, b, not won)):
        if pr is None:
            continue
        q = pw / max(pw + pl, 1e-9)
        ev = q * (1 + pr) - 1
        if ev > CLEAR_EV and (best is None or ev > best[0]):
            best = (ev, pr if side_won else -1.0)
    return None if best is None else best[1]


def compare(rows, kind):
    """rows: dicts with p_win, p_lose, odds, odds_other, logged_at, won (bool), push (bool).
    -> markdown lines: live vs each shadow on the same lines (money test + log loss), all lines and since it started."""
    import pandas as pd
    md = []
    for name, s in SHADOWS.items():
        if s["kind"] != kind:
            continue
        recs = []
        for r in rows:
            if r.get("push"):
                continue
            sh = _shadow_for(r, name)
            if not sh:
                continue
            a, b = _profit(r.get("odds")), _profit(r.get("odds_other"))
            pw, pl = float(r["p_win"]), float(r["p_lose"])
            for ver, (x, y) in (("live", (pw, pl)), ("shadow", sh)):
                q = min(max(x / max(x + y, 1e-9), 1e-4), 1 - 1e-4)
                recs.append(dict(ver=ver, new=str(r.get("logged_at", ""))[:10] >= s["started"],
                                 units=_money(x, y, a, b, r["won"]),
                                 ll=-math.log(q if r["won"] else 1 - q)))
        if not recs:
            continue
        d = pd.DataFrame(recs)
        out = []
        for period, sub in (("since it started", d[d.new]), ("all logged lines", d)):
            for ver in ("live", "shadow"):
                v = sub[sub.ver == ver]
                bets = v.units.dropna()
                if v.empty:
                    continue
                out.append({"lines": period, "version": ver, "graded": len(v), "log loss": round(v.ll.mean(), 4),
                            "bets": len(bets), "units": round(bets.sum(), 1),
                            "per bet": f"{bets.mean():+.1%}" if len(bets) else "–"})
        md += ["", f"**🧪 Shadow `{name}`:** {s['about']} · started {s['started']}", "",
               pd.DataFrame(out).to_markdown(index=False),
               "_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; "
               "'since it started' is the clean test. Promote only after a few hundred graded lines._"]
    return md
