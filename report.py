import sys
"""Closing-line value (CLV) + results report.  python report.py  ->  reports/clv_report.md, data/graded.csv

CLV = how good your Tuesday price was compared with the closing line.
  * points_clv : points gained vs. the close (Under 48.5 when it closes 47 = +1.5)
  * clv_ev     : expected value of your bet if the CLOSING line is the truth (devigged consensus,
                 shifted to your number using how often NFL results land on each number historically)
Beating the close over 100+ bets is the most reliable sign of a real edge; results alone take thousands.
"""
import glob, os
import numpy as np, pandas as pd
import nflreadpy as nfl
from nfl_data import load_schedules, add_zero_games
from nflmodel import american_to_profit, TEAM_FIX
from pricing import LEAN_PCT, STRONG_LEAN_PCT

def implied(o): o = np.asarray(o, float); return np.where(o > 0, 100 / (o + 100), -o / (-o + 100))
OTHER = {"home": "away", "away": "home", "over": "under", "under": "over"}
HISTORY_FIRST_SEASON = 2019     # results history for shifting the close to your number (CLV)
CONF_BINS = [0, LEAN_PCT / 100, STRONG_LEAN_PCT / 100, 1.01]
CONF_LABELS = ["<55%", "55–60%", "60%+"]


def pct_text(x, dtype=int):
    """0.567 -> '57%'. dtype "Int64" keeps empty buckets as <NA> instead of failing."""
    return (x * 100).round(0).astype(dtype).astype(str) + "%"


def load():
    picks = pd.concat([pd.read_csv(f) for f in sorted(glob.glob("data/picks/*.csv"))], ignore_index=True)
    snaps = pd.concat([pd.read_csv(f) for f in sorted(glob.glob("data/snapshots/*.csv"))], ignore_index=True)
    for d in (picks, snaps):
        for c in ("snap_ts", "commence_time"): d[c] = pd.to_datetime(d[c], utc=True)
    # if "early" ran more than once in a week, the latest run's picks are the ones that count
    picks = picks[picks.snap_ts == picks.groupby(["season", "week"]).snap_ts.transform("max")]
    return picks, snaps


def closing_lines(snaps):
    """Consensus (median across books) from the last snapshot before each game's kickoff."""
    s = snaps[snaps.snap_ts < snaps.commence_time]
    last = s.groupby("event_id").snap_ts.transform("max")
    s = s[s.snap_ts == last]
    return (s.groupby(["event_id", "mkt", "side"])
             .agg(close_ts=("snap_ts", "first"), close_point=("point", "median"), close_price=("price", "median"))
             .reset_index())


def history(seasons):
    h = load_schedules(seasons).to_pandas()
    for c in ("home_team", "away_team"): h[c] = h[c].replace(TEAM_FIX)
    done = h[h.result.notna() & h.spread_line.notna() & h.total_line.notna()]
    return h, (done.result - done.spread_line).values, (done.total - done.total_line).values


def clv_row(r, dm, dt):
    profit = float(american_to_profit(r.price))
    q = implied(r.close_price) / (implied(r.close_price) + implied(r.close_price_other))   # devigged close prob
    if r.mkt == "h2h":
        return np.nan, q * profit - (1 - q)
    if r.mkt == "spreads":
        home_close = r.close_point if r.side == "home" else -r.close_point
        X = (-home_close + dm) * (1 if r.side == "home" else -1)      # that side's margin, centered on the close
        wl = lambda p: ((X + p > 0).mean(), (X + p < 0).mean())
        pts = r.point - r.close_point
    else:
        T = r.close_point + dt
        wl = (lambda p: ((T > p).mean(), (T < p).mean())) if r.side == "over" else (lambda p: ((T < p).mean(), (T > p).mean()))
        pts = (r.close_point - r.point) if r.side == "over" else (r.point - r.close_point)
    wc, lc = wl(r.close_point); wb, lb = wl(r.point)
    adj = q - wc / (wc + lc)
    pw = wb + adj * (wb + lb); pl = (wb + lb) - pw
    return pts, pw * profit - pl


def grade(r):
    if pd.isna(r.result): return np.nan
    if r.mkt == "h2h":
        x = r.result if r.side == "home" else -r.result
    elif r.mkt == "spreads":
        x = (r.result if r.side == "home" else -r.result) + r.point
    else:
        x = (r.total - r.point) * (1 if r.side == "over" else -1)
    return float(american_to_profit(r.price)) if x > 0 else (-1.0 if x < 0 else 0.0)


def summarize(d):
    g = d[d.units.notna()]
    return pd.Series({"bets": len(d), "avg_points_clv": d.points_clv.mean(), "beat_close_%": (d.clv_ev > 0).mean(),
                      "avg_clv_ev": d.clv_ev.mean(), "graded": len(g), "units": g.units.sum(),
                      "roi": g.units.sum() / len(g) if len(g) else np.nan})


PROP_ACTUAL = dict(pass_yds="passing_yards", completions="completions", pass_att="attempts", pass_tds="passing_tds",
                   ints="passing_interceptions", targets="targets", receptions="receptions", rec_yds="receiving_yards",
                   carries="carries", rush_yds="rushing_yards")


ACCURACY_STATS = [("pass_yds", "Pass yds"), ("completions", "Completions"), ("targets", "Targets"), ("receptions", "Receptions"),
                  ("rec_yds", "Rec yds"), ("carries", "Carries"), ("rush_yds", "Rush yds"), ("rush_rec_yds", "Rush+Rec yds")]


def inside(x, y, lo, hi):
    """Share of results inside [lo, hi], over the rows that have that range; '–' if none do."""
    has = x[lo].notna() & x[hi].notna()
    return f"{((y >= x[lo]) & (y <= x[hi]))[has].mean():.0%} ({has.sum()})" if has.any() else "–"


def grade_projection_accuracy():
    """Weekly props projections vs. what happened -> reports/projection_accuracy.md
    Same three checks as the NBA report: avg miss of the median, % over the median (target 50%), % inside the 80% range
    (target 80%). Uses each week's last saved projections (the pre-kickoff refresh)."""
    files = sorted(glob.glob("data/props/*_wk*.csv"))
    if not files: return
    P = pd.concat([pd.read_csv(f).assign(season=int(os.path.basename(f)[:4]), week=int(f.split("_wk")[1][:2])) for f in files],
                  ignore_index=True)
    ps = add_zero_games(nfl.load_player_stats(sorted(P.season.unique().tolist())).to_pandas())
    ps["rush_rec_yds"] = ps.rushing_yards + ps.receiving_yards
    ps = ps.rename(columns={v: k for k, v in PROP_ACTUAL.items()})
    ps = ps.rename(columns={"player_display_name": "player"})
    if "team" not in ps and "recent_team" in ps: ps = ps.rename(columns={"recent_team": "team"})
    ps["team"] = ps.team.replace(TEAM_FIX)
    keep = ["player", "team", "season", "week"] + [s for s, _ in ACCURACY_STATS]
    for s, _ in ACCURACY_STATS:                  # 90% ranges are saved from Week 13 on; older weeks show "–"
        for c in (f"{s}_lo90", f"{s}_hi90"):
            if c not in P: P[c] = float("nan")
    d = P.merge(ps[keep], on=["player", "team", "season", "week"], how="inner", suffixes=("", "_act"))
    if d.empty: return
    rows = []
    for s, lab in ACCURACY_STATS:
        x = d[d[s].notna() & (d[s] > 0) & d[f"{s}_act"].notna()]
        if x.empty: continue
        y, med = x[f"{s}_act"], x[s]
        nonpush = y != med
        rows.append(dict(stat=lab, players=len(x),
                         over_median=f"{((y > med) & nonpush).sum() / max(nonpush.sum(), 1):.0%}",
                         inside_80=f"{((y >= x[f'{s}_lo']) & (y <= x[f'{s}_hi'])).mean():.0%}",
                         inside_90=inside(x, y, f"{s}_lo90", f"{s}_hi90"),
                         avg_miss=round((med - y).abs().mean(), 1)))
    weeks = sorted(d.week.unique().tolist())
    md = ["## Projections vs. box scores",
          f"_Weeks {weeks[0]}–{weeks[-1]} · players who played · targets: over median ≈ 50%, inside 80% range ≈ 80%, "
          "inside 90% range ≈ 90% (85% at least) · avg miss: lower is better_", "",
          pd.DataFrame(rows).to_markdown(index=False)] + source_comparison(d)
    open("reports/projection_accuracy.md", "w").write("\n".join(md) + "\n")
    print("\n".join(md))


def source_comparison(d):
    """Model vs. other sites (data/external/nfl) on the SAME player-stats, so the comparison is fair.
    d: model projections merged with actuals (columns stat and stat_act). -> markdown lines ([] if nothing to compare)."""
    files = sorted(glob.glob("data/external/nfl/*_wk*.csv"))
    if not files:
        return []
    ext = pd.concat([pd.read_csv(f).assign(season=int(os.path.basename(f)[:4]), week=int(f.split("_wk")[1][:2]))
                     for f in files], ignore_index=True)
    stats = [s for s, _ in ACCURACY_STATS]
    keys = ["player", "team", "season", "week"]
    model = d.melt(id_vars=keys, value_vars=stats, var_name="stat", value_name="proj").assign(source="Model")
    act = d.melt(id_vars=keys, value_vars=[f"{s}_act" for s in stats], var_name="stat", value_name="actual")
    act["stat"] = act.stat.str.removesuffix("_act")
    allp = pd.concat([model, ext[keys + ["stat", "proj", "source"]]], ignore_index=True).merge(act, on=keys + ["stat"])
    allp = allp[allp.proj.notna() & (allp.proj > 0) & allp.actual.notna()]
    n_src = allp.groupby(keys + ["stat"]).source.nunique()
    shared = n_src[n_src == n_src.max()].index                     # only player-stats every source projected
    allp = allp.set_index(keys + ["stat"]).loc[lambda x: x.index.isin(shared)].reset_index()
    if allp.empty or n_src.max() < 2:
        return []
    labels = dict(ACCURACY_STATS)
    rows = []
    for (stat, src), g in allp.groupby(["stat", "source"]):
        nonpush = g.actual != g.proj
        rows.append(dict(stat=labels[stat], source=src, players=len(g), avg_miss=round((g.proj - g.actual).abs().mean(), 1),
                         over_proj=f"{((g.actual > g.proj) & nonpush).sum() / max(nonpush.sum(), 1):.0%}"))
    table = pd.DataFrame(rows).sort_values(["stat", "avg_miss"])
    return ["", "## Model vs. other sites",
            "_Same players for every source · lower avg miss is better · over_proj near 50% means no lean_", "",
            table.to_markdown(index=False)]


PAPER = []          # NFL paper trades (props + game lines), written by main()


def grade_prop_lines():
    """Grade the prop lines logged by replying to the Saturday issue -> reports/prop_lines_report.md"""
    files = sorted(glob.glob("data/prop_lines/*.csv"))
    if not files: return
    L = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    L = L.sort_values("logged_at").drop_duplicates(["season", "week", "player_id", "stat"], keep="last")
    ps = add_zero_games(nfl.load_player_stats(sorted(L.season.unique().tolist())).to_pandas())
    ps["rush_rec_yds"] = ps.rushing_yards + ps.receiving_yards
    ps["tds"] = ps.rushing_tds + ps.receiving_tds
    ps = ps.rename(columns={v: k for k, v in PROP_ACTUAL.items()})
    cols = list(PROP_ACTUAL) + ["rush_rec_yds", "tds"]
    act = ps.melt(id_vars=["player_id", "season", "week"], value_vars=cols, var_name="stat", value_name="actual")
    d = L.merge(act, on=["player_id", "season", "week", "stat"], how="left")
    d = d[d.actual.notna()].copy()
    if d.empty:
        open("reports/prop_lines_report.md", "w").write("## Your logged prop lines\n_Nothing graded yet._\n"); return
    d["result"] = np.where(d.actual > d.line, "over", np.where(d.actual < d.line, "under", "push"))
    try:
        import paper
        PAPER.extend(paper.settle_props(d.assign(date="Week " + d.week.astype(int).astype(str).str.zfill(2))
                                         .astype(object).where(d.notna(), None).to_dict("records")))
    except Exception as e:
        print(f"::warning::paper trades (props) failed: {e}")
    d["model_side"] = np.where(d.p_over >= d.p_under, "over", "under")
    d["model_conf"] = d[["p_over", "p_under"]].max(axis=1)
    g = d[d.result != "push"]
    g["model_hit"] = g.model_side == g.result
    g["bucket"] = pd.cut(g.model_conf, CONF_BINS, labels=CONF_LABELS, right=False)
    t = g.groupby("bucket").agg(lines=("model_hit", "size"), model_hit_rate=("model_hit", "mean"), avg_model_conf=("model_conf", "mean"))
    t["model_hit_rate"] = pct_text(t.model_hit_rate, "Int64")
    t["avg_model_conf"] = pct_text(t.avg_model_conf, "Int64")
    md = ["## Your logged prop lines", f"_{len(d)} graded lines ({(d.result == 'push').sum()} pushes) · weeks {sorted(d.week.unique().tolist())}_", "",
          "**Model's side hit rate by confidence** (Underdog break-even is roughly 55–58% per pick, depending on entry type):", "",
          t.to_markdown()]
    md += at_price_table(d)
    try:
        from shadow import compare, fill_live
        sys.path.insert(0, "nba"); import market_weights as mw
        W = mw.load(mw.NFL_WEIGHTS_FILE)
        recs = fill_live(d.astype(object).where(d.notna(), None).to_dict("records"), lambda st: mw.share_for(st, W))
        md += compare([dict(r, won=r["result"] == "over", push=r["result"] == "push") for r in recs], "nfl_prop")
    except Exception as e:
        print(f"::warning::shadow comparison failed: {e}")
    mine = g[g.pick.fillna("").isin(["over", "under"])]
    if len(mine):
        md += ["", f"**Your picks:** {(mine.pick == mine.result).mean():.0%} hit ({len(mine)} picks) · "
                   f"when you agreed with the model: {((mine.pick == mine.result) & (mine.pick == mine.model_side)).sum()}/{(mine.pick == mine.model_side).sum()}"]
    last = d[d.week == d.week.max()].sort_values("model_conf", ascending=False)
    md += ["", f"**Week {int(d.week.max())} results**"]
    md += [f"{'✅' if r.result == r.model_side else ('➖' if r.result == 'push' else '❌')} {r.player} {r.stat.replace('_', ' ')} {r.line:g}: "
           f"model {r.model_side} {r.model_conf:.0%} → actual {r.actual:g}" for r in last.itertuples()]
    open("reports/prop_lines_report.md", "w").write("\n".join(md) + "\n")
    d.to_csv("data/prop_lines_graded.csv", index=False)
    try:                                            # learned model-vs-Underdog weight per stat (nba/market_weights.py)
        sys.path.insert(0, "nba")
        import market_weights
        market_weights.update(d, path=market_weights.NFL_WEIGHTS_FILE)
    except Exception as e:
        print(f"::warning::NFL market weights not updated: {e}")
    print("\n".join(md))


def at_price_table(d):
    """Hit rates flatter short-priced favorites; this is the money test at your logged multipliers."""
    try:
        sys.path.insert(0, "nba")
        import market_weights as mw
        from pricing import two_sided_profits, profit_from_text
    except Exception:
        return []
    q = d[d.result.isin(["over", "under"])].copy()
    q["po"] = q.p_over / (q.p_over + q.p_under)
    q["pm"] = [mw.market_over(o, pk if isinstance(pk, str) else "") for o, pk in zip(q.odds, q.pick)]
    q = q.dropna(subset=["pm"])
    if not len(q):
        return []
    def prof(o, side, pk):
        t = two_sided_profits(o)
        if t and None not in t: return t[0] if side == "over" else t[1]
        return profit_from_text(o) if side == ("under" if pk == "under" else "over") else None
    W = mw.load(mw.NFL_WEIGHTS_FILE)
    learned = np.array([1 / (1 + np.exp(-((1 - mw.share_for(s, W)) * mw._logit(a) + mw.share_for(s, W) * mw._logit(b))))
                        for s, a, b in zip(q.stat, q.po, q.pm)])
    # what the line bot actually showed: the logged market-adjusted % where there is one (Week 14 on), else the learned mix now
    if "p_over_adj" in q:
        adj = pd.to_numeric(q.p_over_adj, errors="coerce") / (pd.to_numeric(q.p_over_adj, errors="coerce")
                                                               + pd.to_numeric(q.p_under_adj, errors="coerce"))
        shown = np.where(adj.notna(), adj, learned)
    else:
        shown = learned
    attd = ((q.stat == "tds") & (pd.to_numeric(q.line, errors="coerce") == 0.5)).to_numpy()
    last_wk = (q.week == q.week.max()).to_numpy()

    def money(label, p, keep):
        n = win = 0; units = 0.0
        for pr, o, pk, res in zip(p[keep], q.odds[keep], q.pick.fillna("")[keep], q.result[keep]):
            best = None
            for side, pw in (("over", pr), ("under", 1 - pr)):
                pf = prof(o, side, pk)
                if pf is not None and (best is None or pw * (1 + pf) - 1 > best[0]):
                    best = (pw * (1 + pf) - 1, side, pf)
            if best and best[0] > 0.05:
                n += 1; w = best[1] == res; win += w; units += best[2] if w else -1
        return dict(version=label, bets=n, hit=f"{win / n:.0%}" if n else "–", units=round(units, 1),
                    per_bet=f"{units / n:+.1%}" if n else "–")

    every = np.ones(len(q), bool)
    rows = [money("Model alone", q.po.to_numpy(), every), money("Market-adjusted (learned)", learned, every)]
    logged = (adj.notna().to_numpy() if "p_over_adj" in q else np.zeros(len(q), bool))   # % saved when you logged it
    real = [money(f"Week {int(q.week.max())} (as shown)", shown, attd & last_wk & logged),
            money("Season, as shown (Week 14 on)", shown, attd & logged),
            money("Season, re-scored at today's mix", learned, attd)]
    return ["", "**Money test at your multipliers** (bets the version would flag, EV over +5%; this is what matters, not hit rate):", "",
            pd.DataFrame(rows).to_markdown(index=False),
            "", "**💵 Real money: anytime TD edges only** (1 unit per bet). _As shown_ = the % the bot showed you when you logged it. "
                "_Re-scored_ = every TD line run through today's learned mix, including weeks before the bot showed it (a what-if, not bets you saw):", "",
            pd.DataFrame(real).rename(columns={"version": "period"}).to_markdown(index=False)]


def grade_winners():
    """Straight-up record of the model's projected winners -> reports/winners_report.md"""
    files = sorted(glob.glob("data/picks/*.csv"))
    if not files: return
    P = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    P["snap_ts"] = pd.to_datetime(P.snap_ts, utc=True)
    P = P[P.snap_ts == P.groupby(["season", "week"]).snap_ts.transform("max")]
    h = P[(P.mkt == "h2h") & (P.side == "home")][["season", "week", "game_id", "home_team", "away_team", "p_win"]]
    s = load_schedules(sorted(h.season.unique().tolist())).to_pandas()[["game_id", "result"]]
    d = h.merge(s, on="game_id").dropna(subset=["result"])
    d = d[d.result != 0]
    if d.empty:
        open("reports/winners_report.md", "w").write("## Projected winners\n_No finished games yet._\n"); return
    d["pick"] = np.where(d.p_win >= .5, d.home_team, d.away_team)
    d["conf"] = np.where(d.p_win >= .5, d.p_win, 1 - d.p_win)
    d["hit"] = (d.p_win >= .5) == (d.result > 0)
    d["bucket"] = pd.cut(d.conf, [.5, .6, .7, .8, 1.01], labels=["50–60%", "60–70%", "70–80%", "80%+"], right=False)
    t = d.groupby("bucket").agg(games=("hit", "size"), predicted=("conf", "mean"), won=("hit", "mean"))
    t = t[t.games > 0]; t.index.name = "Model win %"
    for c in ("predicted", "won"): t[c] = pct_text(t[c])
    wk = d[d.week == d.week.max()]
    md = ["## Projected winners (straight up)",
          f"**Season: {d.hit.sum()}–{(~d.hit).sum()} ({d.hit.mean():.0%})** · Week {int(wk.week.iloc[0])}: {wk.hit.sum()}–{(~wk.hit).sum()}",
          "_History 2015–26: 66% straight up (same as picking the favorite). Win % should match \"won\" in each row._", "",
          t.to_markdown(), "", f"**Week {int(wk.week.iloc[0])}:** " +
          " · ".join(f"{'✅' if r.hit else '❌'} {r.pick} {r.conf:.0%}" for r in wk.sort_values("conf", ascending=False).itertuples())]
    open("reports/winners_report.md", "w").write("\n".join(md) + "\n"); print("\n".join(md))


def grade_game_lines():
    """Grade spreads / moneylines / totals logged through the line bot -> reports/game_lines_report.md"""
    files = sorted(glob.glob("data/game_lines/*.csv"))
    if not files: return
    L = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    L["line"] = pd.to_numeric(L.line, errors="coerce")
    L = L.sort_values("logged_at").drop_duplicates(["season", "week", "kind", "team", "home", "away", "line"], keep="last")
    s = load_schedules(sorted(L.season.unique().tolist())).to_pandas()
    for c in ("home_team", "away_team"): s[c] = s[c].replace(TEAM_FIX)
    s = s[["season", "week", "home_team", "away_team", "result", "total"]].rename(columns={"home_team": "home", "away_team": "away"})
    d = L.merge(s, on=["season", "week", "home", "away"], how="left").dropna(subset=["result"])
    if d.empty:
        open("reports/game_lines_report.md", "w").write("## Your logged game lines\n_Nothing graded yet._\n"); return
    tm = np.where(d.team == d.home, d.result, -d.result)               # logged team's margin
    pick_side = d.pick.fillna("").replace("", "over")
    x = np.select([d.kind == "spread", d.kind == "ml"], [tm + d.line.fillna(0), tm],
                  np.where(pick_side == "under", d.line - d.total, d.total - d.line))
    d["outcome"] = np.where(x > 0, "win", np.where(x < 0, "loss", "push"))   # for the logged side
    d["model_likes"] = d.p_win >= d.p_lose
    g = d[d.outcome != "push"].copy()
    g["model_hit"] = (g.outcome == "win") == g.model_likes
    g["conf"] = g[["p_win", "p_lose"]].max(axis=1)
    g["bucket"] = pd.cut(g.conf, CONF_BINS, labels=CONF_LABELS, right=False)
    t = g.groupby(["kind", "bucket"]).agg(lines=("model_hit", "size"), model_hit_rate=("model_hit", "mean")).dropna()
    t["model_hit_rate"] = pct_text(t.model_hit_rate)
    md = ["## Your logged game lines", f"_{len(d)} graded ({(d.outcome == 'push').sum()} pushes). Break-even at -110 is 52.4%._", "",
          t.to_markdown()]
    wk = d[d.week == d.week.max()]
    lab = lambda r: (f"{r.team} {r.line:+g}" if r.kind == "spread" else (f"{r.team} ML" if r.kind == "ml" else f"{r.away}@{r.home} {pick_side[r.Index]} {r.line:g}"))
    md += ["", f"**Week {int(wk.week.max())}:** " + " · ".join(
        f"{'➖' if r.outcome == 'push' else ('✅' if (r.outcome == 'win') == r.model_likes else '❌')} {lab(r)}" for r in wk.itertuples())]
    try:
        import paper
        PAPER.extend(paper.settle_games([dict(r, won=r["outcome"] == "win", push=r["outcome"] == "push",
                                              date=f"Week {int(r['week']):02d}")
                                         for r in d.astype(object).where(d.notna(), None).to_dict("records")]))
    except Exception as e:
        print(f"::warning::paper trades (games) failed: {e}")
    try:
        from shadow import compare
        md += compare([dict(r, won=r["outcome"] == "win", push=r["outcome"] == "push")
                       for r in d.astype(object).where(d.notna(), None).to_dict("records")], "game")
    except Exception as e:
        print(f"::warning::shadow comparison failed: {e}")
    open("reports/game_lines_report.md", "w").write("\n".join(md) + "\n"); print("\n".join(md))


def run_section(fn, what):
    """The side reports are independent: one failing (e.g. a data download) shouldn't block the others."""
    try:
        fn()
    except Exception as e:
        print(f"{what} grading failed:", e)


def picks_with_close(picks, snaps):
    """Each pick joined to its closing consensus (and the other side's close, to remove the vig)."""
    close = closing_lines(snaps)
    close = close.merge(close.rename(columns={"side": "other", "close_price": "close_price_other"})[["event_id", "mkt", "other", "close_price_other"]],
                        on=["event_id", "mkt"])
    close = close[close.other == close.side.map(OTHER)].drop(columns="other")
    d = picks.merge(close, on=["event_id", "mkt", "side"], how="left")
    return d[d.close_ts > d.snap_ts]                               # need a close taken after the pick


def grade_picks(d):
    """Adds points/EV CLV and graded units."""
    sched, dm, dt = history(list(range(HISTORY_FIRST_SEASON, int(d.season.max()) + 1)))
    d = d.merge(sched[["game_id", "result", "total"]], on="game_id", how="left")
    d[["points_clv", "clv_ev"]] = d.apply(lambda r: pd.Series(clv_row(r, dm, dt)), axis=1)
    d["units"] = d.apply(grade, axis=1)
    return d


def clv_markdown(d):
    mk = lambda x: x.groupby("mkt").apply(summarize).round(3)
    fmt = lambda t: t.to_markdown(floatfmt=".3f") if len(t) else "_none yet_"
    live, shadow = d[d.live], d[d.shadow]
    weekly = live.groupby(["season", "week"]).apply(summarize).round(3) if len(live) else pd.DataFrame()
    return ["# CLV & results report", f"_Updated {pd.Timestamp.now(tz='UTC'):%Y-%m-%d %H:%M} UTC · {d.game_id.nunique()} games with a closing snapshot._", "",
            "**How to read:** `avg_clv_ev` > 0 means your Tuesday prices beat the closing line on average. Over 100+ bets, "
            "that is the strongest evidence of a real edge. `units`/`roi` need thousands of bets to mean much.", "",
            "## Live picks (what v1.1 actually bets)", fmt(mk(live)), "",
            "## Shadow picks (EV ≥ 3%, all markets: is the model finding early value anywhere?)", fmt(mk(shadow)), "",
            "## Baseline: every side logged (should average ≈ −vig; a sanity check on the CLV math)", fmt(mk(d)), "",
            "## Live picks by week", fmt(weekly)]


def main():
    os.makedirs("reports", exist_ok=True)
    run_section(grade_game_lines, "game line")
    run_section(grade_winners, "winner")
    run_section(grade_prop_lines, "prop line")
    run_section(grade_projection_accuracy, "projection accuracy")
    try:
        import paper
        md = paper.report(PAPER, "NFL")
        paper.save_ledger(PAPER, "nfl")
        md[1] += " Real money is still anytime-TD only (see the real-money table)."
        open("reports/paper_trades.md", "w").write("\n".join(md) + "\n")
    except Exception as e:
        print(f"::warning::paper report failed: {e}")
    if not glob.glob("data/picks/*.csv"):
        print("No picks logged yet; nothing to report."); return
    d = picks_with_close(*load())
    if d.empty:
        msg = "# CLV & results report\n\n_No graded picks yet: closing lines are captured about an hour before each kickoff._\n"
        open("reports/clv_report.md", "w").write(msg)
        print("No picks with a closing line yet."); return
    d = grade_picks(d)
    d.to_csv("data/graded.csv", index=False)
    md = clv_markdown(d)
    open("reports/clv_report.md", "w").write("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main()
