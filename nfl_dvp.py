"""NFL defense vs. position, SHADOW ONLY: never shown, never in the live numbers.

Tuesday run (tracker 'early'): re-simulate this season's finished weeks from pre-game information, compare each defense's
allowed production by position with our projections, and save a small multiplier per defense x position x stat
(data/nfl_dvp.csv). props_report.py turns it into a second distribution per player; line_bot.py logs the shadow chance.
The backtest (tools/dvp_backtest.py, 2023-26) found almost no gain, so CARRY only keeps pairs with a carry-over of
0.15 or more; the shadow is here to check that on live lines.
usage: python nfl_dvp.py
"""
import os, sys
import numpy as np, pandas as pd

PATH = "data/nfl_dvp.csv"
SHRINK, MIN_GAMES = 4, 4                    # games of league average mixed in; games a defense must have played
CARRY = {("TE", "receptions"): 0.18, ("WR", "receptions"): 0.17, ("RB", "receptions"): 0.20, ("TE", "rec_yds"): 0.17,
         ("RB", "rush_yds"): 0.19}


def factors(v):
    """v: rows week, opp, pos, stat, actual, mean (finished games). -> DataFrame opp, pos, stat, games, factor."""
    out = []
    for (pos, stat), carry in CARRY.items():
        d = v[(v.pos == pos) & (v.stat == stat)]
        if d.empty:
            continue
        g = d.groupby(["opp", "week"])[["actual", "mean"]].sum()
        g["mean"] *= g.actual.sum() / g["mean"].sum()                   # league-wide bias isn't a matchup
        t = g.groupby("opp").agg(a=("actual", "sum"), m=("mean", "sum"), games=("mean", "size"))
        avg = g["mean"].mean()
        ratio = (t.a + SHRINK * avg) / (t.m + SHRINK * avg)
        for o in t.index[t.games >= MIN_GAMES]:
            out.append(dict(opp=o, pos=pos, stat=stat, games=int(t.games[o]), factor=round(1 + carry * (ratio[o] - 1), 4)))
    return pd.DataFrame(out, columns=["opp", "pos", "stat", "games", "factor"])


def load(season, week):
    """{(defense, pos, stat): factor}, or {} when the file is missing, last season's, or more than two weeks old."""
    try:
        d = pd.read_csv(PATH)
    except FileNotFoundError:
        return {}
    d = d[(d.season == season) & (d.through_week < week) & (d.through_week >= week - 2)]
    return {(r.opp, r.pos, r.stat): r.factor for r in d.itertuples()}


def scaled(arr, factor, rng):
    """Whole-number simulations x factor, rounded up or down at random so a 3% change isn't lost to rounding."""
    return np.floor(np.asarray(arr, float) * factor + rng.random(len(arr))).astype(int)


def main():
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools"))
    from dvp_backtest import simulate
    now = pd.Timestamp.now(tz="America/Denver"); season = now.year if now.month >= 8 else now.year - 1
    v = simulate([season], 400)
    v["actual"] = v.actual.fillna(0)
    f = factors(v).assign(season=season, through_week=int(v.week.max()))
    f.to_csv(PATH, index=False)
    print(f"{len(f)} matchup factors through week {v.week.max()}, {f.factor.min():.2f} to {f.factor.max():.2f}")


if __name__ == "__main__":
    main()
