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


STAR_PTS, STAR_MIN = 15, 24      # "star": projected 15+ points in 24+ minutes


def nba_star_out(proj, logged_players):
    """{team: [names]} of projected stars with no Underdog line on a slate where their teammates have lines.
    No line for a star usually means he's out (or the projections have him on the wrong team), and the model,
    which still counts him, underrates his teammates. proj: that date's projections DataFrame."""
    logged = set(logged_players)
    teams = set(proj[proj.name.isin(logged)].team)
    s = proj[proj.team.isin(teams) & (proj.mu_points >= STAR_PTS) & (proj.proj_min >= STAR_MIN) & ~proj.name.isin(logged)]
    return s.groupby("team").name.apply(list).to_dict()


def _prop_prices(r):
    """-> (over profit, under profit); one-price lines give only the side they were offered for."""
    o = str(r.get("odds") or "")
    m = re.match(r"o(\d+(?:\.\d+)?)x/u(\d+(?:\.\d+)?)x", o)
    if m:
        return float(m.group(1)) - 1, float(m.group(2)) - 1
    p = _profit(o)
    return (None, p) if (r.get("pick") or "") == "under" else (p, None)


def prop_live(r):
    """The chance the line bot showed (market-adjusted when logged with a price), as (over, under)."""
    try:
        o, u = float(r["p_over_adj"]), float(r["p_under_adj"])
        if o == o and u == u:
            return o, u
    except (KeyError, TypeError, ValueError):
        pass
    return float(r["p_over"]), float(r["p_under"])


def prop_star_out_mkt90(r):
    """NBA props on a team with a star missing from Underdog's board: lean 90% on Underdog's price
    (it has the news; our model doesn't). Every other line: same as live."""
    if str(r.get("star_out") or "") not in ("1", "True", "true"):
        return prop_live(r)
    a, b = _prop_prices(r)
    if a is None and b is None:
        return prop_live(r)
    o, u = float(r["p_over"]), float(r["p_under"])
    if a is not None:
        o, u, _ = market_blend(o, u, a, b, w=0.9)
    else:
        u, o, _ = market_blend(u, o, b, w=0.9)
    return round(o, 4), round(u, 4)


def _is_atd(r):
    try:
        return r.get("stat") == "tds" and float(r.get("line")) == 0.5
    except (TypeError, ValueError):
        return False


def _reblend(r, w):
    """Raw model chances re-mixed with Underdog's price at market share w -> (over, under), or None without a price."""
    a, b = _prop_prices(r)
    if a is None and b is None:
        return None
    o, u = float(r["p_over"]), float(r["p_under"])
    if a is not None:
        o, u, _ = market_blend(o, u, a, b, w=w)
    else:
        u, o, _ = market_blend(u, o, b, w=w)
    return round(o, 4), round(u, 4)


def attd_market(w):
    """Anytime TD only, at a fixed market share (live uses the learned share; 77% after Week 14)."""
    return lambda r: _reblend(r, w) if _is_atd(r) else None


def fill_live(rows, share_for):
    """Lines logged before the bot showed market-adjusted chances: fill p_over_adj/p_under_adj with the learned
    mix (share_for(stat) -> market share), so 'live' means what the bot shows today, the same as the money test."""
    for r in rows:
        try:
            ok = float(r.get("p_over_adj")) == float(r.get("p_over_adj"))
        except (TypeError, ValueError):
            ok = False
        if not ok:
            v = _reblend(r, share_for(r.get("stat")))
            if v:
                r["p_over_adj"], r["p_under_adj"] = v
    return rows


def nfl_consensus_veto(r):
    """NFL props: keep the live chance, except drop to Underdog's own price (= no edge) when the outside
    projection sites (ESPN/Sleeper average, logged as `consensus`) sit on the other side of Underdog's number."""
    try:
        cons = float(r.get("consensus"))
    except (TypeError, ValueError):
        return None
    if cons != cons:
        return None
    mkt = _reblend(r, 1.0)
    if not mkt:
        return None
    lo, lu = prop_live(r)
    m_over = mkt[0] / max(sum(mkt), 1e-9)
    model_over = lo / max(lo + lu, 1e-9) > m_over                      # the side the model finds value on
    cons_over = cons > m_over if _is_atd(r) else cons > float(r["line"])
    return mkt if model_over != cons_over else (lo, lu)


SHADOWS = {
    "game_market50": dict(kind="game", started="2026-12-15", fn=game_market50,
                          about="Game lines mixed 50/50 with Underdog's price (live = model alone)"),
    "nba_star_out": dict(kind="nba_prop", started="2026-12-15", fn=prop_star_out_mkt90,
                         about="NBA props when a teammate star has no Underdog line: 90% market instead of the learned mix",
                         only="star_out"),
    "nfl_attd_mkt25": dict(kind="nfl_prop", started="2026-12-15", fn=attd_market(0.25),
                           about="NFL anytime TD trusting the model more: 25% market (live: learned, 77% after Week 14)"),
    "nfl_attd_mkt50": dict(kind="nfl_prop", started="2026-12-15", fn=attd_market(0.50),
                           about="NFL anytime TD at a fixed 50% market (live: learned, 77% after Week 14)"),
    "nfl_consensus_veto": dict(kind="nfl_prop", started="2026-12-15", fn=nfl_consensus_veto,
                               about="NFL props: no edge when ESPN/Sleeper disagree with the model's side"),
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
    """rows: dicts with p_win, p_lose, odds, odds_other, logged_at, won (bool), push (bool)
    (kinds 'nba_prop' / 'nfl_prop': the logged prop row; won = went over).
    -> markdown lines: live vs each shadow on the same lines (money test + log loss), all lines and since it started."""
    import pandas as pd
    md = []
    for name, s in SHADOWS.items():
        if s["kind"] != kind:
            continue
        recs = []
        for r in rows:
            if r.get("push") or (s.get("only") and str(r.get(s["only"]) or "") not in ("1", "True", "true")):
                continue
            sh = _shadow_for(r, name)
            if not sh:
                continue
            if kind.endswith("_prop"):
                (pw, pl), (a, b) = prop_live(r), _prop_prices(r)
            else:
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
