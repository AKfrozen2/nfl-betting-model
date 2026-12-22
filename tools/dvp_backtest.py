"""Does defense-vs-position predict what the NFL model misses? Walk-forward, no peeking.

1. Simulate every played team-game from pre-game features only (same engine as tools/props_backtest.py).
2. For each defense x position group x stat: how much more or less than OUR projection its opponents have produced so
   far that season (sum actual / sum projected, shrunk toward 1 with `k` average games). Because it is measured against
   our projection, it is already adjusted for how good those opponents were and for the team-wide defense adjustment.
3. Does scaling this week's projection by that ratio cut the miss?
usage: python tools/dvp_backtest.py [seasons] [n_sims]    -> /tmp/dvp_rows.csv + printed tables
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd

STATS = {"receptions": "receptions", "rec_yds": "receiving_yards", "targets": "targets", "rush_yds": "rushing_yards"}
MIN = dict(receptions=1.5, rec_yds=15, targets=2, rush_yds=15)


def simulate(seasons, n):
    from props import Props
    m = Props(max(seasons)); m.load(); feats = m.player_features(); rng = np.random.default_rng(1); rows = []
    for season in seasons:
        m.fit_volume(season)
        tg = m.tg[(m.tg.season == season) & (m.tg.played == 1)]
        for (wk, team), t in tg.groupby(["week", "team"]):
            t = t.iloc[0]
            P = feats[(feats.season == season) & (feats.week == wk) & (feats.team == team) & (feats.d_one > 0)]
            P = P[(P.position != "QB") | (P.player_id == t.qb_id)]
            if P.empty or pd.isna(t.e_pass_att) or pd.isna(t.opp_pass_att): continue
            sims = m.simulate_team(P, t, rng, n)
            for r in P.itertuples():
                for s, col in STATS.items():
                    if s in sims.get(r.player_id, {}) and r.position in ("RB", "WR", "TE"):
                        rows.append((season, wk, team, t.opp, r.player_id, r.position, s, getattr(r, col), sims[r.player_id][s].mean()))
        print("season done", season, len(rows), flush=True)
    return pd.DataFrame(rows, columns="season week team opp pid pos stat actual mean".split())


def add_ratio(v, k):
    """dvp = shrunk (actual / projected) allowed by this week's opponent to this position in EARLIER weeks this season."""
    g = v.groupby(["season", "opp", "pos", "stat", "week"])[["actual", "mean"]].sum().reset_index().sort_values("week")
    by = g.groupby(["season", "opp", "pos", "stat"])
    g["a"], g["m"] = by.actual.cumsum() - g.actual, by["mean"].cumsum() - g["mean"]
    g["avg"] = g.groupby(["pos", "stat"])["mean"].transform("mean")
    g["dvp"] = (g.a + k * g.avg) / (g.m + k * g.avg)
    return v.merge(g[["season", "opp", "pos", "stat", "week", "dvp"]], on=["season", "opp", "pos", "stat", "week"])


if __name__ == "__main__":
    seasons = [int(s) for s in (sys.argv[1] if len(sys.argv) > 1 else "2024,2025,2026").split(",")]
    v = simulate(seasons, int(sys.argv[2]) if len(sys.argv) > 2 else 400)
    v.to_csv("/tmp/dvp_rows.csv", index=False)
