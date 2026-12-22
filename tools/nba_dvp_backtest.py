"""Does defense-vs-position (guards / forwards / centers) predict what the NBA model misses? Walk-forward, no peeking.

For each defense x position x stat: actual / projected production of the opponents it has faced EARLIER this season,
shrunk toward 1. Measured against our own projections, so it is already adjusted for who those opponents were, for pace
and for the team-wide defense adjustment. `team` = the same ratio over all positions; `extra` = position beyond team.
Players in each game's pool are the ones who played (minutes are still projected from earlier games only).
usage: python tools/nba_dvp_backtest.py
"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "nba")]
import numpy as np, pandas as pd

ST = ["points", "rebounds", "assists", "threes", "pra"]
GROUP = dict(PG="G", SG="G", G="G", SF="F", PF="F", F="F", C="C")
MIN = dict(points=6, rebounds=2, assists=1.5, threes=0.7, pra=10)


def rows():
    from nba_model import NBA
    m = NBA().load(); f = m.features()
    f = f[(f.season >= 2024) & f.exp_min.notna()]
    p = pd.concat([m.project(g, m.league(g.game_date.min())) for _, g in f.groupby([f.season, f.game_date.dt.to_period("M")])])
    p["pra"] = p.points + p.rebounds + p.assists
    p["g"] = p.pos.map(GROUP)
    p = p[(p.proj_min >= 18) & p.g.notna()]
    v = pd.concat([p[["season", "game_date", "game_id", "pid", "team", "opp", "g"]].assign(stat=s, actual=p[s], mean=p[f"mu_{s}"]) for s in ST])
    return v[v["mean"].notna()]


def ratios(v, k=8, hl=None):
    """k = shrinkage in average games. hl = half-life in games (None = whole season so far)."""
    def roll(keys, name):
        g = v.groupby(["season", "opp", *keys, "stat", "game_date"])[["actual", "mean"]].sum().reset_index().sort_values("game_date")
        by = g.groupby(["season", "opp", *keys, "stat"])
        for c in ("actual", "mean"):
            g["p_" + c] = by[c].transform(lambda s: (s.ewm(halflife=hl).sum() if hl else s.cumsum()).shift(1)).fillna(0)
        avg = g.groupby([*keys, "stat"])["mean"].transform("mean")
        g[name] = (g.p_actual + k * avg) / (g.p_mean + k * avg)
        g["n"] = by.cumcount()
        return g[["season", "opp", *keys, "stat", "game_date", name] + (["n"] if keys else [])]
    lg = v.groupby(["season", "stat"])[["actual", "mean"]].transform("sum"); v = v.assign(mean=v["mean"] * lg.actual / lg["mean"])
    v = v.merge(roll(["g"], "dvp"), on=["season", "opp", "g", "stat", "game_date"]).merge(roll([], "team_r"), on=["season", "opp", "stat", "game_date"])
    v["extra"] = v.dvp / v.team_r
    return v[v.n >= 10]


def slope(d, c="dvp"):
    x = d["mean"] * (d[c] - 1); return (x * (d.actual - d["mean"])).sum() / (x ** 2).sum()


if __name__ == "__main__":
    v = rows(); v.to_pickle("/tmp/nba_dvp.pkl"); print(len(v) // len(ST), "player-games", v.groupby("season").size().floordiv(len(ST)).to_dict())
    rng = np.random.default_rng(0)
    for k, hl in ((8, None), (8, 12), (20, None)):
        w = ratios(v, k, hl); print(f"\n== shrink {k} games, memory {'season' if hl is None else str(hl) + '-game half-life'}")
        for (s, g), d in w.groupby(["stat", "g"]):
            d = d[d["mean"] >= MIN[s]]; seas = d.season.unique(); q0 = q1 = a0 = a1 = 0
            for se in seas:
                b = slope(d[d.season != se]); h = d[d.season == se]; adj = h["mean"] * (1 + b * (h.dvp - 1))
                q0 += ((h.actual - h["mean"]) ** 2).sum(); q1 += ((h.actual - adj) ** 2).sum()
                a0 += (h.actual - h["mean"]).abs().sum(); a1 += (h.actual - adj).abs().sum()
            cl = [x for _, x in d.groupby(["season", "opp"])]
            bs = [slope(pd.concat([cl[i] for i in rng.integers(0, len(cl), len(cl))])) for _ in range(60)] if hl is None and k == 8 else [np.nan]
            print(f"{s:9} {g} n={len(d):6} carry-over {slope(d):+.2f} [{np.quantile(bs, .05):+.2f},{np.quantile(bs, .95):+.2f}] pos beyond team {slope(d, 'extra'):+.2f} "
                  f"| avg miss {a0 / len(d):.3f}->{a1 / len(d):.3f} ({100 * (a1 / a0 - 1):+.2f}%) sq err {100 * (q1 / q0 - 1):+.2f}% | {({int(x): round(slope(d[d.season == x]), 2) for x in seas})}")
