"""NHL back-to-backs: how much do teams miss our projections on the second night, and when the opponent is on one?
Walk-forward projections (nhl/model.py), 2023-24 -> now. usage: python tools/nhl_b2b_backtest.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "nhl"))
import numpy as np, pandas as pd
from scipy import stats
from model import NHL


def table():
    m = NHL(dict(B2B=False)).load(); s = m.features(); s = s[(s.n_prior >= 5) & s.exp_toi.notna()]
    t = s.groupby(["season", "game_id", "date", "team", "opp", "home"], as_index=False)[["mu_sog", "sog", "mu_goals", "goals"]].sum()
    n = s.groupby(["game_id", "team"]).size().rename("n").reset_index(); t = t.merge(n); t = t[t.n >= 15]
    allg = m.sk.drop_duplicates(["game_id", "team"])[["game_id", "team", "date"]].sort_values("date")
    allg["b2b"] = (allg.groupby("team").date.diff().dt.days == 1).astype(int)
    t = t.merge(allg[["game_id", "team", "b2b"]]).merge(allg.rename(columns={"team": "opp", "b2b": "opp_b2b"})[["game_id", "opp", "opp_b2b"]])
    g = m.goalie_features(); g["nth"] = g.groupby("player_id").cumcount()
    g = g.sort_values("date").reset_index(drop=True); last = g.groupby("team").player_id.shift(1); g["same_goalie"] = (g.player_id == last).astype(int)
    fin = g[["game_id", "team", "team_goals", "opp_goals", "shots_against", "saves", "sv_rate", "exp_shots", "mu_saves", "nth", "same_goalie"]]
    return t.merge(fin, on=["game_id", "team"]), s, allg


def ratio(d, a, b, B=1000, rng=np.random.default_rng(0)):
    x, y = d[a].to_numpy(float), d[b].to_numpy(float); i = rng.integers(0, len(d), (B, len(d)))
    bs = x[i].sum(1) / y[i].sum(1)
    return x.sum() / y.sum(), np.quantile(bs, .05), np.quantile(bs, .95)


if __name__ == "__main__":
    t, s, allg = table()
    for c, m in (("goals", "mu_goals"), ("sog", "mu_sog")):          # season level isn't a schedule effect
        t[m] *= t.groupby("season")[c].transform("sum") / t.groupby("season")[m].transform("sum")
    print(len(t), "team-games", t.groupby("season").b2b.agg(["size", "mean"]).round(2).to_dict())
    G = {"both rested": (0, 0), "tired vs rested": (1, 0), "rested vs tired": (0, 1), "both tired": (1, 1)}
    for nm, (a, b) in G.items():
        d = t[(t.b2b == a) & (t.opp_b2b == b)]
        print(f"{nm:16} n={len(d):5} goals {'%.3f [%.3f, %.3f]' % ratio(d, 'goals', 'mu_goals')}  shots {'%.3f [%.3f, %.3f]' % ratio(d, 'sog', 'mu_sog')}  home {d.home.mean():.2f}")
    print("\nby season, goals for (tired vs rested | rested vs tired)")
    for se, d in t.groupby("season"):
        print(se, *[f"{ratio(d[(d.b2b == a) & (d.opp_b2b == b)], 'goals', 'mu_goals')[0]:.3f} (n={len(d[(d.b2b == a) & (d.opp_b2b == b)])})" for a, b in ((1, 0), (0, 1))])
    # win chance: model (Poisson + OT 52/48, no knowledge of rest) vs actual
    o = t[["game_id", "team", "mu_goals"]].rename(columns={"team": "opp", "mu_goals": "mu_opp"}); w = t.merge(o, on=["game_id", "opp"])
    k = np.arange(15); P = lambda mu: stats.poisson.pmf(k[None], np.asarray(mu)[:, None]); a, b = P(w.mu_goals), P(w.mu_opp)
    J = a[:, :, None] * b[:, None, :]; diff = k[:, None] - k[None]
    pw, pt = (J * (diff > 0)).sum((1, 2)), (J * (diff == 0)).sum((1, 2)); w["p"] = pw + pt * np.where(w.home == 1, .52, .48)
    w["cover"] = pw + pt + (J * (diff == -1)).sum((1, 2)); w["win"] = w.team_goals > w.opp_goals; w["cov"] = w.team_goals - w.opp_goals > -1.5
    print("\nwin % and +1.5 cover %: model vs actual")
    for nm, q in (("tired vs rested", (w.b2b == 1) & (w.opp_b2b == 0)), ("  away", (w.b2b == 1) & (w.opp_b2b == 0) & (w.home == 0)), ("  home", (w.b2b == 1) & (w.opp_b2b == 0) & (w.home == 1)), ("both rested, away", (w.b2b == 0) & (w.opp_b2b == 0) & (w.home == 0))):
        d = w[q]; se = np.sqrt(.25 / len(d)); print(f"{nm:18} n={len(d):4} win {d.p.mean():.3f} -> {d.win.mean():.3f} (±{1.64 * se:.3f})  +1.5 {d.cover.mean():.3f} -> {d['cov'].mean():.3f}")
    # goalies
    g = t[t.nth >= 15]
    print("\ngoalie: saves actual/proj, save % minus expected, opponent shots")
    for nm, q in (("rested team", g.b2b == 0), ("tired team", g.b2b == 1), ("tired team, same goalie again", (g.b2b == 1) & (g.same_goalie == 1)), ("tired team, other goalie", (g.b2b == 1) & (g.same_goalie == 0))):
        d = g[q]; print(f"{nm:30} n={len(d):4} saves {ratio(d, 'saves', 'mu_saves')[0]:.3f}  sv% {1000 * (d.saves.sum() / d.shots_against.sum() - (d.sv_rate * d.shots_against).sum() / d.shots_against.sum()):+.1f} pts/1000  shots {ratio(d, 'shots_against', 'exp_shots')[0]:.3f}")
    # players
    s = s.merge(allg[["game_id", "team", "b2b"]]).merge(allg.rename(columns={"team": "opp", "b2b": "opp_b2b"})[["game_id", "opp", "opp_b2b"]])
    s["toi_min"] = s.toi / 60; s["tier"] = pd.cut(s.exp_toi, [0, 13, 18, 40], labels=["<13 min", "13-18", "18+"])
    print("\nplayers on a tired team: actual/proj relative to the rested ratio")
    for tier, d in s.groupby("tier", observed=True):
        r = lambda q, a, b: q[a].sum() / q[b].sum(); x, y = d[d.b2b == 1], d[d.b2b == 0]
        print(tier, len(x), {c: round(r(x, c, m) / r(y, c, m), 3) for c, m in (("toi_min", "exp_toi"), ("sog", "mu_sog"), ("goals", "mu_goals"), ("assists", "mu_assists"), ("points", "mu_points"))})
