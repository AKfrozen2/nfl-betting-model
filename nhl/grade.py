"""Grade NHL lines logged through the line bot -> reports/nhl_grading.md (+ /tmp/nhl_results.md for Discord).

    python nhl/grade.py [YYYY-MM-DD]     (grades every logged date before this one; default today, Mountain)

Props: data/nhl_lines/{date}.csv vs. box scores (data/nhl/skaters_*, goalies_*). A player who didn't dress, or a
goalie who didn't play, is void (Underdog voids those too). Game lines: data/nhl_game_lines/{date}.csv vs. final scores
(shootout winner counted +1, as books do). Units = 1 unit at your multipliers on the side the version flags (EV > +5%).
Tracking only: this is how we'll know whether NHL ever earns real money.
"""
import glob, math, os, sys
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import shadow  # noqa: E402
import paper  # noqa: E402

DATA = os.path.join(ROOT, "data")
CLEAR_EV = 0.05


def mt_today():
    return (datetime.now(timezone.utc) - timedelta(hours=7)).date().isoformat()


def _files(pattern, today):
    return [f for f in sorted(glob.glob(pattern)) if os.path.basename(f)[:10] < today]


def _read(files):
    if not files:
        return pd.DataFrame()
    return pd.concat([pd.read_csv(f, dtype={"player_id": str}).assign(date=os.path.basename(f)[:10]) for f in files],
                     ignore_index=True)


def actuals():
    """Long table (player_id, date, stat, actual) from skater + goalie box scores."""
    sk = pd.concat([pd.read_csv(f) for f in glob.glob(f"{DATA}/nhl/skaters_*.csv.gz")], ignore_index=True)
    go = pd.concat([pd.read_csv(f) for f in glob.glob(f"{DATA}/nhl/goalies_*.csv.gz")], ignore_index=True)
    sk = sk[sk.toi > 0]
    go = go[go.toi > 0]
    a = sk.melt(id_vars=["player_id", "date"], value_vars=["sog", "goals", "assists", "points"], var_name="stat", value_name="actual")
    b = go.assign(stat="saves").rename(columns={"saves": "actual"})[["player_id", "date", "stat", "actual"]]
    out = pd.concat([a, b], ignore_index=True)
    out["player_id"] = out.player_id.astype(str)
    return out, go


def units(p_side, p_other, profit, won):
    """1 unit on this side if its EV clears +5%: profit if it won, -1 if it lost; None when not flagged."""
    if profit is None:
        return None
    q = p_side / max(p_side + p_other, 1e-9)
    if q * (1 + profit) - 1 <= CLEAR_EV:
        return None
    return profit if won else -1.0


def money_rows(d, live):
    """Per line: units for the best flagged side under `live` (True = market-adjusted % shown, False = model alone)."""
    out = []
    for r in d.to_dict("records"):
        o, u = shadow.prop_live(r) if live else (float(r["p_over"]), float(r["p_under"]))
        a, b = shadow._prop_prices(r)
        went_over = r["result"] == "over"
        best = [x for x in (units(o, u, a, went_over), units(u, o, b, not went_over)) if x is not None]
        out.append(max(best) if best else None)   # at most one side clears +5% in practice
    return pd.Series(out, index=d.index, dtype=float)


def money_table(d):
    rows = []
    for label, live in (("Market-adjusted (shown)", True), ("Model alone", False)):
        u = money_rows(d, live).dropna()
        rows.append({"version": label, "bets": len(u), "hit": f"{(u > 0).mean():.0%}" if len(u) else "–",
                     "units": round(u.sum(), 1), "per bet": f"{u.mean():+.1%}" if len(u) else "–"})
    return pd.DataFrame(rows).to_markdown(index=False)


PAPER = []


def grade_props(today, act):
    L = _read(_files(f"{DATA}/nhl_lines/*.csv", today))
    if L.empty:
        return [], []
    L = L.sort_values("logged_at").drop_duplicates(["date", "player_id", "stat", "line"], keep="last")
    d = L.merge(act, on=["player_id", "date", "stat"], how="left")
    void = int(d.actual.isna().sum())
    d = d.dropna(subset=["actual"]).copy()
    if d.empty:
        return [f"_{void} logged NHL props, none graded yet (box scores pending or players didn't play)._"], []
    d["line"] = d.line.astype(float)
    d["result"] = np.where(d.actual > d.line, "over", np.where(d.actual < d.line, "under", "push"))
    o, u = zip(*[shadow.prop_live(r) for r in d.to_dict("records")])
    d["shown_over"] = np.array(o) / (np.array(o) + np.array(u))
    PAPER.extend(paper.settle_props(d.astype(object).where(d.notna(), None).to_dict("records")))
    g = d[d.result != "push"].copy()
    g["side"] = np.where(g.shown_over >= 0.5, "over", "under")
    g["hit"] = g.side == g.result
    g["conf"] = np.maximum(g.shown_over, 1 - g.shown_over)
    g["bucket"] = pd.cut(g.conf, [0, .55, .6, 1.01], labels=["<55%", "55–60%", "60%+"], right=False)
    t = g.groupby(["stat", "bucket"], observed=True).hit.agg(lines="size", hit_rate="mean")
    t["hit_rate"] = (t.hit_rate * 100).round().astype(int).astype(str) + "%"
    md = ["### NHL props",
          f"_{len(d)} graded · {void} void (didn't play) · market-adjusted side (% the bot showed) · pushes excluded_", "",
          t.to_markdown(), "", "**Money test at your multipliers**", "", money_table(g), ""]
    last = d.date.max()
    y = g[g.date == last]
    uu = money_rows(y, True)
    head = f"**🏒 {pd.Timestamp(last):%a %b %-d} NHL props:** {int(y.hit.sum())}–{int((~y.hit).sum())} on the bot's side"
    if uu.notna().any():
        head += f" · edges {int((uu > 0).sum())}–{int((uu < 0).sum())}, {uu.sum():+.1f} units"
    lines = []
    for r, x in zip(y.itertuples(), uu):
        if x == x:      # flagged edges only
            lines.append(f"{'✅' if x > 0 else '❌'} {r.player} {r.stat} {r.line:g} → {r.actual:g}")
    return md + [head] + [l + "  " for l in lines] + [""], [head] + lines


def grade_games(today, go):
    G = _read(_files(f"{DATA}/nhl_game_lines/*.csv", today))
    if G.empty:
        return []
    G = G.sort_values("logged_at").drop_duplicates(["date", "kind", "team", "home", "away", "line"], keep="last")
    fin = go[go.starter == 1][["date", "team", "opp", "home", "team_goals", "opp_goals"]].drop_duplicates(["date", "team"])
    fin = fin[fin.home == 1].drop(columns="home").rename(columns={"team": "home", "opp": "away", "team_goals": "hs", "opp_goals": "as_"})[["date", "home", "away", "hs", "as_"]]
    d = G.merge(fin, on=["date", "home", "away"], how="inner")
    if d.empty:
        return []
    tm = np.where(d.team == d.home, d.hs - d.as_, d.as_ - d.hs)
    line = pd.to_numeric(d.line, errors="coerce").fillna(0)
    under = d.pick.fillna("") == "under"
    tot = d.hs + d.as_
    won = np.where(d.kind == "total", np.where(under, tot < line, tot > line), np.where(d.kind == "ml", tm > 0, tm + line > 0))
    push = np.where(d.kind == "total", tot == line, (d.kind == "spread") & (tm + line == 0))
    mw = np.where(d.p_win.astype(float) >= 0.5, won, ~won)
    k = ~push
    t = pd.DataFrame({"kind": d.kind[k], "model_won": mw[k]}).groupby("kind").model_won.agg(lines="size", model_side_won="mean")
    t["model_side_won"] = (t.model_side_won * 100).round().astype(int).astype(str) + "%"
    md = ["### NHL game lines", f"_{int(k.sum())} graded_", "", t.to_markdown()]
    recs = d.astype(object).where(d.notna(), None).to_dict("records")
    graded = [dict(r, won=bool(w), push=bool(p)) for r, w, p in zip(recs, won, push)]
    PAPER.extend(paper.settle_games(graded))
    md += shadow.compare(graded, "game")
    return md + [""]


def main(today=None):
    today = today or mt_today()
    act, go = actuals()
    md = ["## NHL grading"]
    prop_md, last_night = grade_props(today, act)
    md += prop_md + grade_games(today, go)
    if PAPER:
        md += paper.report(PAPER, "NHL")
        paper.save_ledger(PAPER, "nhl")
        h = paper.headline(PAPER, "NHL")
        if h and last_night:
            last_night = last_night + ["", h]
    if len(md) == 1:
        md.append("_Nothing logged to grade yet._")
    os.makedirs(os.path.join(ROOT, "reports"), exist_ok=True)
    open(os.path.join(ROOT, "reports/nhl_grading.md"), "w").write("\n".join(md) + "\n")
    if last_night:
        open("/tmp/nhl_results.md", "w").write("# 🏒 NHL results\n\n" + "\n".join(last_night) +
                                               "\n\n_Paper trades only. Full grading on GitHub (reports/nhl_grading.md)._\n")
    print("\n".join(md))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
