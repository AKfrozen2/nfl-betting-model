"""NHL game lines: does adding team defense (goals allowed), team scoring and the starting goalie to the projected goals beat the
live model? Every team number uses earlier games only; weights are fit on earlier seasons and scored on later ones.
usage: python tools/nhl_defense_backtest.py"""
import glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "nhl")]
import numpy as np, pandas as pd
from sklearn.linear_model import PoissonRegressor
import shadow
from model import NHL, back_to_back, dsum

HLS = (20, 40, 80)
PRIOR = 15         # games of league average mixed into every team number


def table():
    m = NHL().load(); s = m.features()
    s["mu_goals"] = s.mu_goals.fillna(0)
    t = s.groupby(["season", "game_id", "date", "team", "opp", "home"], as_index=False)[["mu_goals", "goals", "sog"]].sum()
    t = t.merge(s.groupby(["game_id", "team"]).size().rename("n").reset_index()).sort_values(["date", "game_id", "team"]).reset_index(drop=True)
    o = t[["game_id", "team", "goals", "sog"]].rename(columns={"team": "opp", "goals": "ga", "sog": "sa"})
    t = t.merge(o, on=["game_id", "opp"]).sort_values(["date", "game_id", "team"]).reset_index(drop=True)
    t["one"] = 1.0
    lg = t.groupby("season").goals.transform(lambda x: x.shift(2).expanding(60).mean()).fillna(t.goals.expanding(60).mean().shift(2)).fillna(t.goals.mean())
    t["lg"] = lg
    t["gf_r"], t["ga_r"] = t.goals / lg, t.ga / lg
    for h in HLS:
        d = dsum(t, "team", ["gf_r", "ga_r", "one"], h)
        t[f"gf{h}"], t[f"dga{h}"] = np.log((d.gf_r + PRIOR) / (d.one + PRIOR)), np.log((d.ga_r + PRIOR) / (d.one + PRIOR))
    g = m.goalie_features(); lsv = m.go[m.go.starter == 1]; lsv = lsv.saves.sum() / lsv.shots_against.sum()
    g["gq"] = np.log((1 - g.sv_rate) / (1 - lsv))
    g = g.sort_values("date").drop_duplicates(["game_id", "team"])
    t = t.merge(g[["game_id", "team", "gq", "team_goals", "opp_goals"]], on=["game_id", "team"], how="left")
    opp = t[["game_id", "team", "gq"] + [f"dga{h}" for h in HLS]].rename(columns={"team": "opp", "gq": "o_gq", **{f"dga{h}": f"o_dga{h}" for h in HLS}})
    t = t.merge(opp, on=["game_id", "opp"], how="left")
    t["base"] = np.log(t.mu_goals.clip(lower=1) / t.lg)
    b = back_to_back(m.sk)
    t["own_b2b"] = [int(b[k]) for k in zip(t.game_id, t.team)]; t["opp_b2b"] = [int(b.get(k, False)) for k in zip(t.game_id, t.opp)]
    # the goalie each team would be EXPECTED to use isn't needed: actual starters are known before puck drop
    t = t[t.n >= 15].sort_values(["date", "game_id"])
    day = t.groupby("date")[["goals", "mu_goals"]].sum().rolling(60, min_periods=10).sum().shift(1)
    t["level"] = t.date.map(day.goals / day.mu_goals).fillna(1.0).clip(.8, 1.2)
    return t.dropna(subset=["team_goals", "o_gq"])


VERS = {"live model": None, "live, scoring level reset": "level", "live, refit (no new info)": ["base", "home", "own_b2b", "opp_b2b"]}
for _h in HLS:
    VERS[f"+ goals allowed ({_h}g)"] = ["base", f"o_dga{_h}", "home", "own_b2b", "opp_b2b"]
VERS["+ opposing goalie"] = ["base", "o_gq", "home", "own_b2b", "opp_b2b"]
for _h in HLS:
    VERS[f"+ allowed + goalie ({_h}g)"] = ["base", f"o_dga{_h}", "o_gq", "home", "own_b2b", "opp_b2b"]
    VERS[f"+ allowed + team scoring ({_h}g)"] = ["base", f"o_dga{_h}", f"gf{_h}", "home", "own_b2b", "opp_b2b"]
    VERS[f"+ all three ({_h}g)"] = ["base", f"o_dga{_h}", f"gf{_h}", "o_gq", "home", "own_b2b", "opp_b2b"]


def predict(tr, te, cols):
    if cols is None:
        return te.mu_goals.to_numpy(), None
    if cols == "level":          # live model x (recent real goals / projected goals), earlier games only
        return te.mu_goals.to_numpy() * te.level.to_numpy(), None
    r = PoissonRegressor(alpha=1e-4, max_iter=500).fit(tr[cols], tr.goals / tr.lg, sample_weight=tr.lg)
    return r.predict(te[cols]) * te.lg.to_numpy(), dict(zip(cols, r.coef_.round(2)))


def games(te, mu):
    d = te.assign(mu=mu); h, a = d[d.home == 1], d[d.home == 0]
    w = h.merge(a[["game_id", "mu", "team"]].rename(columns={"mu": "mu_a", "team": "away"}), on="game_id")
    P = [shadow.nhl_game_probs(x, y) for x, y in zip(w.mu, w.mu_a)]
    w["p"] = [sum(q for k, q in mg.items() if k > 0) for mg, _ in P]
    w["cov"] = [sum(q for k, q in mg.items() if k > 1.5) for mg, _ in P]
    for L in (5.5, 6.5):
        w[f"o{L}"] = [sum(q for k, q in tt.items() if k > L) for _, tt in P]
    w["win"] = (w.team_goals > w.opp_goals).astype(int); w["c"] = (w.team_goals - w.opp_goals > 1.5).astype(int); w["tot"] = w.team_goals + w.opp_goals
    return w


def ll(p, y):
    p = np.clip(p, .01, .99); return -(y * np.log(p) + (1 - y) * np.log(1 - p))


if __name__ == "__main__":
    t = table(); ss = sorted(t.season.unique()); print(len(t) // 2, "games", t.groupby("season").size().floordiv(2).to_dict())
    res = {}
    for nm, cols in VERS.items():
        out = []
        for s in ss[1:]:
            mu, co = predict(t[t.season < s], t[t.season == s], cols); out.append(games(t[t.season == s], mu))
        res[nm] = (pd.concat(out), co)
    base = res["live model"][0].set_index("game_id"); rng = np.random.default_rng(0)
    print(f"\n{'version':34} win-loss logloss (vs live, 90% range) | -1.5 | o5.5 | o6.5 | goals MAE | by season; weights")
    for nm, (w, co) in res.items():
        w = w.set_index("game_id").loc[base.index]; dl = (ll(w.p, w.win) - ll(base.p, base.win)).to_numpy()
        bs = dl[rng.integers(0, len(dl), (2000, len(dl)))].mean(1)
        by = [round(1000 * dl[(w.season == s).to_numpy()].mean(), 1) for s in ss[1:]]
        tl = [ll(w[f"o{L}"], (w.tot > L).astype(int)).mean() for L in (5.5, 6.5)]
        print(f"{nm:34} {ll(w.p, w.win).mean():.4f} ({1000*dl.mean():+.1f} [{1000*np.quantile(bs,.05):+.1f},{1000*np.quantile(bs,.95):+.1f}]) | {ll(w['cov'], w.c).mean():.4f} | {tl[0]:.4f} | {tl[1]:.4f} | {np.abs(w.mu-w.goals).mean():.3f} | {by} {co}")
    p0 = base.win.mean(); print("always the home win rate:", round(ll(np.full(len(base), p0), base.win).mean(), 4))
    for nm in ("live model", "+ goals allowed (40g)", "+ allowed + team scoring (40g)", "+ all three (40g)", "+ all three (80g)"):
        w = res[nm][0]; f = np.maximum(w.p, 1 - w.p); hit = np.where(w.p >= .5, w.win, 1 - w.win)
        print(nm, "favorite:")
        x = pd.DataFrame(dict(f=f.to_numpy(), hit=hit)); x["b"] = pd.cut(x.f, [.5, .55, .6, .65, 1]); g = x.groupby("b", observed=True).agg(n=("f", "size"), said=("f", "mean"), hit=("hit", "mean")).round(3)
        print(g.to_string())
    # against Underdog's logged prices
    L = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(os.path.join(ROOT, "data/nhl_game_lines/*.csv")))], ignore_index=True)
    L = L.drop_duplicates(["week", "kind", "team", "home", "away"], keep="first"); L["line"] = pd.to_numeric(L.line, errors="coerce")
    n = lambda x: float(str(x).replace("x", "")) if str(x) not in ("nan", "") else np.nan
    print("\nUnderdog lines logged so far (paper: EV +5% to +30%)")
    for nm in ("live model", "live, scoring level reset", "+ goals allowed (40g)", "+ opposing goalie", "+ allowed + goalie (40g)", "+ allowed + team scoring (40g)", "+ all three (20g)", "+ all three (40g)", "+ all three (80g)"):
        w = res[nm][0]; w = w[w.season == ss[-1]].assign(d=lambda x: x.date.dt.strftime("%Y-%m-%d")).set_index(["d", "team", "away"])
        bets, loss, mk = [], [], []
        for r in L.to_dict("records"):
            k = (r["week"], r["home"], r["away"])
            if k not in w.index: continue
            g = w.loc[k]; mg, tt = shadow.nhl_game_probs(g.mu, g.mu_a); pw, pl = shadow.nhl_row_probs(dict(r, pick=None), mg, tt)
            m = (g.team_goals - g.opp_goals) * (1 if r["team"] == r["home"] else -1)
            won = m > 0 if r["kind"] == "ml" else (m + r["line"] > 0 if r["kind"] == "spread" else g.tot > r["line"])
            a, b = n(r["odds"]), n(r["odds_other"])
            if r["kind"] == "ml":
                z = L[(L.week == r["week"]) & (L.home == r["home"]) & (L.away == r["away"]) & (L.kind == "ml") & (L.team != r["team"])]
                b0 = n(z.odds.iloc[0]) if len(z) else np.nan
            else: b0 = b
            if a == a and b0 == b0 and not (r["kind"] == "ml" and r["team"] != r["home"]):
                loss.append(ll(pw, int(won))); mk.append(ll((1 / a) / (1 / a + 1 / b0), int(won)))
            for p, o, y in ((pw, a, won), (pl, b, not won)):
                if o == o and .05 < p * o - 1 <= .30: bets.append((o - 1) if y else -1)
        print(f"{nm:34} lines {len(loss)} logloss {np.mean(loss):.4f} (Underdog {np.mean(mk):.4f}) | bets {len(bets)} won {sum(x > 0 for x in bets)} {sum(bets):+.1f}u")
