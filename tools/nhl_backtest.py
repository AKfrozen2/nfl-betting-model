"""NHL walk-forward calibration: over-median / 80% / 90% range per stat, anytime-goal buckets, goalie saves bias."""
import sys, numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, "nhl"); from model import NHL, SK_STATS
m = NHL().load(); s = m.features()
s = s[(s.n_prior >= 10) & s.exp_toi.notna() & (s.exp_toi >= 10)]
rng = np.random.default_rng(0)
def pitv(stat, mu, y, k_nb=None):
    if stat == "sog" and k_nb:
        n = k_nb; p = n / (n + mu); F = stats.nbinom.cdf(y - 1, n, p); f = stats.nbinom.pmf(y, n, p)
    else:
        F = stats.poisson.cdf(y - 1, mu); f = stats.poisson.pmf(y, mu)
    return F + rng.random(len(y)) * f
def summ(stat, d, k_nb=None):
    p = pitv(stat, d[f"mu_{stat}"].to_numpy(), d[stat].to_numpy(), k_nb)
    return dict(n=len(d), bias=round((d[f"mu_{stat}"] - d[stat]).mean(), 3), over_mid=round((p > .5).mean(), 3),
                in80=round(((p >= .1) & (p <= .9)).mean(), 3), in90=round(((p >= .05) & (p <= .95)).mean(), 3))
for era, ss in [("tune 2024-25", [20242025]), ("check 2025-27", [20252026, 20262027])]:
    d = s[s.season.isin(ss)]
    print("==", era)
    for st in SK_STATS:
        print(f"  {st:8s}", summ(st, d, m.c["NB_K"]["sog"] if st == "sog" else None))
    # anytime goal calibration
    pg = 1 - np.exp(-d.mu_goals); b = pd.cut(pg, [0, .15, .25, .35, .45, 1])
    print("  anytime goal:", d.assign(pg=pg, g=(d.goals > 0)).groupby(b, observed=True).agg(n=("g", "size"), model=("pg", "mean"), actual=("g", "mean")).round(3).to_dict("index"))
g = m.goalie_features(); g = g[g.groupby("player_id").cumcount() >= 5]
for era, ss in [("tune", [20242025]), ("check", [20252026, 20262027])]:
    d = g[g.season.isin(ss)]
    print("goalie", era, "saves bias", round((d.mu_saves - d.saves).mean(), 2), "sd resid", round((d.saves - d.mu_saves).std(), 2),
          "shots bias", round((d.exp_shots - d.shots_against).mean(), 2), "n", len(d))
