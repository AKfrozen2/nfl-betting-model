"""NBA game lines: does weighing team defense fully (live: half), adjusting for opponents faced, or counting who is
sitting out beat the live game model? Every number uses earlier games only; weights are fit on earlier seasons and scored
on later ones. "who's playing" uses the players who actually played, so it assumes the injury news is known before tip.
usage: python tools/nba_defense_backtest.py"""
import glob, os, sys, warnings
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "nba")]
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from scipy.stats import norm
from sklearn.linear_model import Ridge
from daily import GAME
from nba_model import NBA, dsum

HLS = (12, 25, 50)
PRIOR = 5           # games of league average mixed into every team number
VALUE = dict(points=1.0, rebounds=.4, assists=.7, steals=1.0, blocks=.7, turnovers=-1.0)


def adjusted(t, hl=25, lam=6.0):
    """Opponent-adjusted offense/defense per 100 (ridge on every earlier game, recent games count more), refit daily."""
    teams = {x: i for i, x in enumerate(sorted(t.team.unique()))}; n = len(teams)
    o, d = t.team.map(teams).to_numpy(), t.opp.map(teams).to_numpy()
    y = t.off.to_numpy(); hm = np.where(t.home, .5, -.5); days = t.game_date.to_numpy()
    out = np.full((len(t), 2), np.nan); u, start = np.unique(days, return_index=True)
    for day, s in zip(u, start):
        lo = np.searchsorted(days, day - np.timedelta64(330, "D"))
        e = np.searchsorted(days, day, "right")
        if s - lo < 300: continue
        age = (day - days[lo:s]) / np.timedelta64(1, "D")
        w = .5 ** (age / (hl * 2.2)); X = np.zeros((s - lo, 2 * n + 2)); r = np.arange(s - lo)
        X[r, o[lo:s]] = 1; X[r, n + d[lo:s]] = 1; X[:, -2] = hm[lo:s]; X[:, -1] = 1
        P = np.diag([lam] * (2 * n) + [.01, 1e-6]); Xw = X * w[:, None]
        b = np.linalg.solve(X.T @ Xw + P, Xw.T @ y[lo:s])
        out[s:e, 0], out[s:e, 1] = b[o[s:e]], b[n + d[s:e]]
    return out


def lineup(m):
    """Each team-game's lineup value (recent minutes x per-minute production, scaled to 240) vs. that team's recent norm."""
    f = m.features()
    f["v"] = sum(w * f[f"rate_{s}"] for s, w in VALUE.items())
    f = f.dropna(subset=["exp_min", "v"])
    f["mv"] = f.exp_min * f.v
    g = f.groupby(["game_id", "team", "game_date"], as_index=False).agg(mv=("mv", "sum"), mn=("exp_min", "sum"))
    g["lu"] = g.mv / g.mn * 240
    g = g.sort_values("game_date").reset_index(drop=True); g["one"] = 1.0
    d = dsum(g, "team", ["lu", "one"], 12)
    g["lu_d"] = g.lu - d.lu / d.one
    return g[["game_id", "team", "lu_d"]]


def table():
    m = NBA().load()
    t = m.team_hist.copy(); t = t.sort_values(["game_date", "game_id", "team"]).reset_index(drop=True)
    t["home"] = t.team_home_away == "home"; t["off"] = t.team_score / ((t.poss + t.opp_poss) / 2) * 100
    t["dfn"] = t.opponent_team_score / ((t.poss + t.opp_poss) / 2) * 100
    real = t.team.value_counts().loc[lambda n: n >= 50].index                      # no All-Star teams
    t = t[t.team.isin(real) & t.opp.isin(real)].dropna(subset=["off", "dfn", "pace"]).reset_index(drop=True)
    day = t.groupby("game_date")[["team_score", "poss"]].agg(["sum", "count"])
    r = day.rolling(110, min_periods=20).sum().shift(1)
    t["lg_rtg"] = t.game_date.map(r[("team_score", "sum")] / r[("poss", "sum")] * 100)
    t["lg_pace"] = t.game_date.map(r[("poss", "sum")] / r[("poss", "count")])
    t["one"], t["or_"], t["dr_"] = 1.0, t.off - t.lg_rtg, t.dfn - t.lg_rtg
    for h in HLS:
        d = dsum(t, "team", ["or_", "dr_", "one"], h)
        t[f"o{h}"], t[f"d{h}"] = d.or_ / (d.one + PRIOR), d.dr_ / (d.one + PRIOR)
    t[["ao", "ad"]] = adjusted(t)
    t = t.merge(lineup(m), on=["game_id", "team"], how="left")
    t["b2b"] = (t.rest == 1).astype(float); t["ppp"] = t.d_team_score / t.d_poss
    cols = ["pace", "ppp", "drtg", "b2b", "ao", "ad", "lu_d"] + [f"{x}{h}" for h in HLS for x in "od"]
    h, a = t[t.home], t[~t.home]
    w = h[["game_id", "game_date", "season", "team", "opp", "team_score", "opponent_team_score", "lg_rtg", "lg_pace"] + cols].merge(
        a[["game_id"] + cols], on="game_id", suffixes=("", "_a"))
    w = w.dropna().sort_values(["game_date", "game_id"]).reset_index(drop=True)
    pace = (w.pace + w.pace_a) / 2
    live = lambda own, opp: own * pace * (1 + .5 * (opp / w.lg_rtg - 1))      # nba_model.project's team points
    mh, ma = live(w.ppp, w.drtg_a), live(w.ppp_a, w.drtg)
    w["lm"], w["lt"] = mh - ma, mh + ma
    w["mu_m"] = GAME["m_slope"] * w.lm + GAME["hca"] + GAME["b2b_home"] * w.b2b + GAME["b2b_away"] * w.b2b_a
    w["mu_t"] = GAME["t_slope"] * w["lt"] + GAME["t_int"]
    w["pc"] = pace; w["lgt"] = 2 * w.lg_rtg * w.lg_pace / 100
    for k, o, d in [(str(h), f"o{h}", f"d{h}") for h in HLS] + [("adj", "ao", "ad")]:
        w[f"mo{k}"], w[f"md{k}"] = w[o] - w[f"{o}_a"], w[f"{d}_a"] - w[d]            # home edge from offense / from defense
        w[f"so{k}"], w[f"sd{k}"] = w[o] + w[f"{o}_a"], w[d] + w[f"{d}_a"]
    w["lum"], w["lut"] = w.lu_d - w.lu_d_a, w.lu_d + w.lu_d_a
    w["mar"], w["tot"] = w.team_score - w.opponent_team_score, w.team_score + w.opponent_team_score
    return w


R = ["b2b", "b2b_a"]
VERS = {"live model": None, "live, refit (no new info)": (["lm"] + R, ["lt"] + R + ["lgt"])}
for k in [str(h) for h in HLS] + ["adj"]:
    nm = "schedule-adjusted" if k == "adj" else f"{k}g"
    VERS[f"full defense ({nm})"] = ([f"mo{k}", f"md{k}"] + R, [f"so{k}", f"sd{k}", "pc", "lgt"] + R)
    VERS[f"full defense + who's playing ({nm})"] = ([f"mo{k}", f"md{k}", "lum"] + R, [f"so{k}", f"sd{k}", "pc", "lgt", "lut"] + R)
VERS["live + who's playing"] = (["lm", "lum"] + R, ["lt", "lut", "lgt"] + R)


def predict(tr, te, v):
    if v is None:
        return te.mu_m.to_numpy(), te.mu_t.to_numpy(), GAME["m_sd"], GAME["t_sd"], None
    out, co = [], {}
    for y, c in zip(("mar", "tot"), v):
        r = Ridge(alpha=1.0).fit(tr[c], tr[y]); out += [(r.predict(te[c]), (tr[y] - r.predict(tr[c])).std())]
        co.update({f"{y}:{k}": round(float(z), 2) for k, z in zip(c, r.coef_)}); co[f"{y}:int"] = round(float(r.intercept_), 2); co[f"{y}:sd"] = round(float(out[-1][1]), 1)
    return out[0][0], out[1][0], out[0][1], out[1][1], co


def ll(p, y):
    p = np.clip(p, .01, .99); return -(y * np.log(p) + (1 - y) * np.log(1 - p))


if __name__ == "__main__":
    w = table(); ss = sorted(w.season.unique()); print(len(w), "games", w.groupby("season").size().to_dict())
    test = ss[2:]; res = {}
    for nm, v in VERS.items():
        out = []
        for s in test:
            te = w[w.season == s].copy(); te["pm"], te["pt"], te["sm"], te["st"], co = predict(w[w.season < s], te, v); out.append(te)
        x = pd.concat(out); x["p"] = norm.cdf(x.pm / x.sm); res[nm] = (x, co)
    base = res["live model"][0]; y = (base.mar > 0).astype(int); rng = np.random.default_rng(0)
    idx = rng.integers(0, len(base), (2000, len(base)))
    print(f"tested on {len(base)} games, seasons {test}\n\nversion | win logloss (vs live x1000 [90% range]) | winner right | margin miss | total miss | by season")
    for nm, (x, co) in res.items():
        d = (ll(x.p, y) - ll(base.p, y)).to_numpy(); bs = d[idx].mean(1)
        print(f"{nm:46} {ll(x.p, y).mean():.4f} ({1000*d.mean():+.1f} [{1000*np.quantile(bs,.05):+.1f},{1000*np.quantile(bs,.95):+.1f}]) | {((x.p>.5)==y).mean():.1%} | {np.abs(x.pm-x.mar).mean():.2f} | {np.abs(x.pt-x.tot).mean():.2f} bias {(x.pt-x.tot).mean():+.1f} | {[round(float(1000*d[(x.season==s).to_numpy()].mean()),1) for s in test]}")
    for nm in ("full defense (25g)", "full defense (schedule-adjusted)", "full defense + who's playing (schedule-adjusted)"):
        print(nm, res[nm][1])
    print("\nfavorites: said vs. actual")
    for nm in ("live model", "full defense (schedule-adjusted)", "full defense + who's playing (schedule-adjusted)"):
        x = res[nm][0]; f = np.maximum(x.p, 1 - x.p); hit = np.where(x.p > .5, y, 1 - y)
        z = pd.DataFrame(dict(f=f.to_numpy(), hit=hit)); z["b"] = pd.cut(z.f, [.5, .6, .7, .8, 1])
        print(nm); print(z.groupby("b", observed=True).agg(n=("f", "size"), said=("f", "mean"), hit=("hit", "mean")).round(3).to_string())
    # the underdog lean: games where the live model likes a side more than the new one
    n = res["full defense + who's playing (schedule-adjusted)"][0]; g = base.p - n.p
    for lo, hi in ((.05, .1), (.1, 1)):
        k = g.abs().between(lo, hi); s = g[k] > 0
        print(f"live likes a team {lo:.0%}-{hi:.0%} more than the new one: {k.sum()} games, live said {np.where(s, base.p[k], 1-base.p[k]).mean():.1%}, new said {np.where(s, n.p[k], 1-n.p[k]).mean():.1%}, won {np.where(s, y[k], 1-y[k]).mean():.1%}")
    # against Underdog's logged prices
    L = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(os.path.join(ROOT, "data/nba_game_lines/*.csv")))], ignore_index=True)
    L = L.drop_duplicates(["week", "kind", "team", "home", "away"], keep="first"); L["line"] = pd.to_numeric(L.line, errors="coerce")
    num = lambda q: float(str(q).replace("x", "")) if str(q) not in ("nan", "") else np.nan
    print("\nUnderdog lines logged so far (paper: EV +5% to +30%); dogs = to win at 2x or better")
    for nm in VERS:
        x = res[nm][0]; x = x[x.season == ss[-1]].assign(d=lambda q: q.game_date.dt.strftime("%Y-%m-%d")).drop_duplicates(["d", "team"]).set_index(["d", "team", "opp"])
        bets, loss, mk = [], [], []
        for r in L.to_dict("records"):
            k = (str(r["week"]), r["home"], r["away"])
            if k not in x.index: continue
            q = x.loc[k]; sg = 1 if r["team"] == r["home"] else -1
            if r["kind"] == "ml": pw, won = norm.cdf(sg * q.pm / q.sm), sg * q.mar > 0
            elif r["kind"] == "spread": pw, won = norm.cdf((sg * q.pm + r["line"]) / q.sm), sg * q.mar + r["line"] > 0
            else: pw, won = norm.cdf((q.pt - r["line"]) / q.st), q.tot > r["line"]
            a, b = num(r["odds"]), num(r["odds_other"]); b0 = b
            if r["kind"] == "ml":
                z = L[(L.week == r["week"]) & (L.home == r["home"]) & (L.away == r["away"]) & (L.kind == "ml") & (L.team != r["team"])]
                b0 = num(z.odds.iloc[0]) if len(z) else np.nan
            if a == a and b0 == b0 and not (r["kind"] == "ml" and sg < 0):
                loss.append(ll(pw, int(won))); mk.append(ll((1 / a) / (1 / a + 1 / b0), int(won)))
            for p, o, hit in ((pw, a, won), (1 - pw, b, not won)):
                if o == o and .05 < p * o - 1 <= .30: bets.append((r["kind"], o, (o - 1) if hit else -1))
        u = lambda c: f"{sum(z > 0 for *_, z in c)}-{sum(z < 0 for *_, z in c)} {sum(z for *_, z in c):+.1f}u"
        print(f"{nm:46} lines {len(loss)} logloss {np.mean(loss):.4f} (Underdog {np.mean(mk):.4f}) | all {u(bets)} | dogs {u([z for z in bets if z[0]=='ml' and z[1]>=2])} | spreads {u([z for z in bets if z[0]=='spread'])} | totals {u([z for z in bets if z[0]=='total'])}")
