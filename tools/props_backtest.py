"""Walk-forward check of the NFL prop simulation (from notebooks/NFL_Props_v2.ipynb, section 7).
For every played team-game in the given seasons, simulate with pre-game features only and compare with the box score.
usage: python tools/props_backtest.py [seasons=2025,2026] [stats=pass_yds,carries] [n=1000]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np, pandas as pd
from props import Props

ACT = dict(targets="targets", receptions="receptions", rec_yds="receiving_yards", carries="carries",
           rush_yds="rushing_yards", pass_yds="passing_yards", completions="completions", pass_att="attempts")


def run(m, seasons, n=1000, stats=None):
    feats = m.player_features()
    rng = np.random.default_rng(1); rows = []
    for season in seasons:
        m.fit_volume(season)
        tg = m.tg[(m.tg.season == season) & (m.tg.played == 1)]
        for (wk, team), trow in tg.groupby(["week", "team"]):
            trow = trow.iloc[0]
            P = feats[(feats.season == season) & (feats.week == wk) & (feats.team == team) & (feats.d_one > 0)]
            P = P[(P.position != "QB") | (P.player_id == trow.qb_id)]
            if P.empty or pd.isna(trow.e_pass_att) or pd.isna(trow.opp_pass_att): continue
            sims = m.simulate_team(P, trow, rng, n)
            for r in P.itertuples():
                for stat, arr in sims.get(r.player_id, {}).items():
                    if stat not in ACT or (stats and stat not in stats): continue
                    rows.append(dict(season=season, week=wk, pos=r.position, stat=stat, actual=getattr(r, ACT[stat]),
                                     mean=arr.mean(), med=np.median(arr), p05=np.percentile(arr, 5), p10=np.percentile(arr, 10),
                                     p90=np.percentile(arr, 90), p95=np.percentile(arr, 95)))
    return pd.DataFrame(rows)


def summarize(v, min_mean=None):
    out = []
    for (stat, pos), d in v.groupby(["stat", "pos"]):
        if min_mean and stat in min_mean: d = d[d["mean"] >= min_mean[stat]]
        if len(d) < 150: continue
        y = d.actual
        out.append(dict(stat=stat, pos=pos, n=len(d), mae=(d["mean"] - y).abs().mean(),
                        over_med=((y > d.med).sum() / max((y != d.med).sum(), 1)),
                        in80=((y >= d.p10) & (y <= d.p90)).mean(), in90=((y >= d.p05) & (y <= d.p95)).mean()))
    return pd.DataFrame(out).round(3)


if __name__ == "__main__":
    seasons = [int(s) for s in (sys.argv[1] if len(sys.argv) > 1 else "2025,2026").split(",")]
    stats = (sys.argv[2] if len(sys.argv) > 2 else "pass_yds,carries,rush_yds,completions").split(",")
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
    m = Props(max(seasons)); m.load()
    v = run(m, seasons, n, stats)
    print(summarize(v, dict(carries=3)).to_string(index=False))


def grid(seasons, stats, n, settings):
    """settings: list of CFG overrides; prints one summary per setting (shares one data load)."""
    m = Props(max(seasons)); m.load()
    for cfg in settings:
        m.c.update(cfg)
        print("==", cfg); print(summarize(run(m, seasons, n, stats), dict(carries=3)).to_string(index=False))
