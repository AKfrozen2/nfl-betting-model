from retry import retry
"""Grade NBA projections and logged lines against box scores -> reports/nba_grading.md (+ a short 'yesterday' block).

1. Projections: did players land inside the 80% range? How often over the median? (should be ~80% / ~50%)
2. Your logged lines (data/nba_lines/): model's side hit rate by confidence, your picks, and value at the multipliers.
Players who didn't play are voided.
"""
import glob, os, sys
import numpy as np, pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nba_model import COMBOS

BOX = ["points", "rebounds", "assists", "threes", "steals", "blocks", "turnovers"]
LAB = dict(points="PTS", rebounds="REB", assists="AST", threes="3PM", pra="PRA", pr="P+R", pa="P+A", ra="R+A",
           steals="STL", blocks="BLK", stocks="STL+BLK", turnovers="TO")


def box_scores(dates):
    import sportsdataverse.nba as nba
    seasons = sorted({(pd.Timestamp(d).year + 1 if pd.Timestamp(d).month >= 8 else pd.Timestamp(d).year) for d in dates})
    pb = retry(nba.load_nba_player_boxscore, seasons=seasons, return_as_pandas=True)
    for c in ["minutes", "points", "rebounds", "assists", "three_point_field_goals_made", "steals", "blocks", "turnovers"]:
        pb[c] = pd.to_numeric(pb[c], errors="coerce")
    pb = pb.rename(columns={"three_point_field_goals_made": "threes", "athlete_id": "pid"})
    pb["date"] = pd.to_datetime(pb.game_date_time, utc=True).dt.tz_convert("America/Denver").dt.date.astype(str)
    for c, parts in COMBOS.items(): pb[c] = sum(pb[p] for p in parts)
    return pb[pb.minutes > 0][["pid", "date", "game_id", "minutes"] + BOX + list(COMBOS)]


def odds_profit(txt, side):
    """'o1.83x/u1.76x' -> profit per $1 on the given side; plain '1.83x' or American also handled."""
    if not isinstance(txt, str) or not txt: return np.nan
    part = txt
    if "/" in txt:
        o, u = txt.split("/"); part = o[1:] if side == "over" else u[1:]
    part = part.strip()
    if part.endswith("x"): return float(part[:-1]) - 1
    try:
        a = int(part); return a / 100 if a > 0 else 100 / abs(a)
    except ValueError:
        return np.nan


def grade_game_lines(today):
    """NBA game lines logged through the bot (tracking only): did the team model's side win?"""
    files = [f for f in sorted(glob.glob("data/nba_game_lines/*.csv")) if os.path.basename(f)[:10] < today]
    if not files:
        return []
    import sportsdataverse.nba as nba
    G = pd.concat([pd.read_csv(f, dtype=str).assign(date=os.path.basename(f)[:10]) for f in files], ignore_index=True)
    seasons = sorted({(pd.Timestamp(d).year + 1 if pd.Timestamp(d).month >= 8 else pd.Timestamp(d).year) for d in G.date})
    sch = retry(nba.load_nba_schedule, seasons=seasons, return_as_pandas=True)
    sch["date"] = pd.to_datetime(sch.game_date_time, utc=True).dt.tz_convert("America/Denver").dt.date.astype(str)
    sch = sch[pd.to_numeric(sch.home_score, errors="coerce").fillna(0) > 0]
    sc = sch.rename(columns={"home_abbreviation": "home", "away_abbreviation": "away"})[["date", "home", "away", "home_score", "away_score"]]
    d = G.merge(sc, on=["date", "home", "away"], how="inner")
    if d.empty:
        return []
    hs, as_ = d.home_score.astype(float), d.away_score.astype(float)
    tm = np.where(d.team == d.home, hs - as_, as_ - hs)                       # bet team's margin
    line = pd.to_numeric(d.line, errors="coerce").fillna(0)
    under = d.pick.fillna("") == "under"
    won = np.where(d.kind == "total", np.where(under, hs + as_ < line, hs + as_ > line),
                   np.where(d.kind == "ml", tm > 0, tm + line > 0))
    push = np.where(d.kind == "total", hs + as_ == line, (d.kind == "spread") & (tm + line == 0))
    pw = d.p_win.astype(float)
    model_won = np.where(pw >= 0.5, won, ~won)
    k = ~push
    t = pd.DataFrame({"kind": d.kind[k], "model_won": model_won[k]}).groupby("kind").model_won.agg(["size", "mean"])
    t.columns = ["lines", "model_side_won"]; t["model_side_won"] = (t.model_side_won * 100).round(0).astype(int).astype(str) + "%"
    return ["", "### NBA game lines (tracking only)", f"_{int(k.sum())} graded · the team model isn't a betting signal yet_", "",
            t.to_markdown(), ""]


def main(today=None):
    today = str(pd.Timestamp(today).date() if today else pd.Timestamp.now(tz="America/Denver").date())
    proj_files = [f for f in sorted(glob.glob("data/nba/*_projections.csv")) if os.path.basename(f)[:10] < today]
    line_files = [f for f in sorted(glob.glob("data/nba_lines/*.csv")) if os.path.basename(f)[:10] < today]
    if not proj_files and not line_files:
        print("nothing to grade yet"); return
    dates = [os.path.basename(f)[:10] for f in proj_files + line_files]
    box = box_scores(dates)
    md = ["## NBA grading"]
    yday_md = []

    # ---- 1. projections
    if proj_files:
        P = pd.concat([pd.read_csv(f).assign(date=os.path.basename(f)[:10]) for f in proj_files], ignore_index=True)
        if "q50_points" in P:
            P = P.merge(box, on=["pid", "date"], how="inner", suffixes=("", "_act"))
            P = P[P.proj_min >= 18]
            rows = []
            for s in ["points", "rebounds", "assists", "threes", "pra"]:
                if f"q50_{s}" not in P: continue
                d = P.dropna(subset=[f"q50_{s}"])
                y = d[s]; nonpush = y != d[f"q50_{s}"]
                rows.append(dict(stat=LAB[s], players=len(d),
                                 over_median=f"{((y > d[f'q50_{s}']) & nonpush).sum() / max(nonpush.sum(), 1):.0%}",
                                 inside_80=f"{((y >= d[f'q10_{s}']) & (y <= d[f'q90_{s}'])).mean():.0%}",
                                 avg_miss=round((d[f"mu_{s}"] - y).abs().mean(), 1)))
            if rows:
                md += ["### Projections vs. box scores (players projected 18+ min)",
                       "_Targets: over median ≈ 50%, inside 80% range ≈ 80%._", "", pd.DataFrame(rows).to_markdown(index=False), ""]

    # ---- 2. logged lines
    if line_files:
        L = pd.concat([pd.read_csv(f, dtype={"player_id": str}).assign(date=os.path.basename(f)[:10]) for f in line_files],
                      ignore_index=True)
        L = L.sort_values("logged_at").drop_duplicates(["date", "player_id", "stat", "line"], keep="last")
        L["player_id"] = L.player_id.astype(str)
        box["pid"] = box.pid.astype(str)
        act = box.melt(id_vars=["pid", "date"], value_vars=BOX + list(COMBOS), var_name="stat", value_name="actual")
        d = L.merge(act, left_on=["player_id", "date", "stat"], right_on=["pid", "date", "stat"], how="left")
        void = d.actual.isna().sum()
        d = d.dropna(subset=["actual"])
        if len(d):
            d["result"] = np.where(d.actual > d.line, "over", np.where(d.actual < d.line, "under", "push"))
            d["model_side"] = np.where(d.p_over >= d.p_under, "over", "under")
            d["conf"] = d[["p_over", "p_under"]].max(axis=1)
            g = d[d.result != "push"].copy()
            g["hit"] = g.model_side == g.result
            g["bucket"] = pd.cut(g.conf, [0, .55, .60, 1.01], labels=["⚪ <55%", "🟡 55–60%", "🟢 60%+"], right=False)
            # value at the actual multipliers, betting the model's side 1 unit each
            g["prof"] = [odds_profit(o, s) for o, s in zip(g.get("odds", pd.Series([""] * len(g))).fillna(""), g.model_side)]
            g["units"] = np.where(g.prof.notna(), np.where(g.hit, g.prof, -1.0), np.nan)
            t = g.groupby("bucket", observed=True).agg(lines=("hit", "size"), model_hit=("hit", "mean"),
                                                       units=("units", "sum"), priced=("units", "count"))
            t["model_hit"] = (t.model_hit * 100).round(0).astype(int).astype(str) + "%"
            t["units"] = t.units.round(2)
            md += ["### Your logged lines (model's side)",
                   f"_{len(d)} graded · {void} void (didn't play) · pushes excluded · units = 1 unit on the model's side at your multipliers_",
                   "", t.to_markdown(), ""]
            mine = g[g.pick.fillna("").isin(["over", "under"])]
            if len(mine):
                md.append(f"**Your picks:** {(mine.pick == mine.result).sum()}–{(mine.pick != mine.result).sum()} "
                          f"({(mine.pick == mine.result).mean():.0%})")
            last = d.date.max()
            y = d[d.date == last].sort_values("conf", ascending=False)
            yb = g[g.date == last]
            head = f"**{pd.Timestamp(last):%a %b %-d} results:** model {int(yb.hit.sum())}–{int((~yb.hit).sum())}"
            gr = yb[yb.conf >= .6]
            if len(gr): head += f" · 🟢 {int(gr.hit.sum())}–{int((~gr.hit).sum())}"
            if yb.units.notna().any(): head += f" · {yb.units.sum():+.2f} units"
            lines = [f"{'➖' if r.result == 'push' else ('✅' if r.result == r.model_side else '❌')} {r.player} {LAB.get(r.stat, r.stat)} "
                     f"{r.line:g}: model {r.model_side} {r.conf:.0%} → {r.actual:g}" for r in y.itertuples()]
            md += ["", head, *[l + "  " for l in lines]]
            # only the most recent slate belongs in "Last night"; older results stay in the cumulative report
            yday = (pd.Timestamp.now(tz="America/Denver") - pd.Timedelta(days=1)).date()
            if pd.Timestamp(last).date() >= yday:
                yday_md = [head]
    md += grade_game_lines(today)
    open("reports/nba_grading.md", "w").write("\n".join(md) + "\n")
    open("reports/nba_yesterday.md", "w").write("\n".join(yday_md) + ("\n" if yday_md else ""))
    print("\n".join(md))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
