"""NHL game lines: does shot quality (MoneyPuck expected goals for / against) beat the `nhl_defense` shadow, which uses real goals?
Earlier games only; weights fit on earlier seasons. Data: MoneyPuck.com (free for non-commercial use), fetched by tools/fetch_moneypuck.py.
usage: python tools/nhl_xg_backtest.py moneypuck_teams.csv.gz"""
import sys

from nhl_defense_backtest import PRIOR, VERS, dsum, games, ll, np, pd, predict, table

FIX = {"L.A": "LAK", "N.J": "NJD", "S.J": "SJS", "T.B": "TBL"}
XG = {"x": ("all", "scoreVenueAdjustedxGoals"), "f": ("all", "flurryScoreVenueAdjustedxGoals"), "e": ("5on5", "scoreVenueAdjustedxGoals"), "raw": ("all", "xGoals")}


def xg_form(path, hl):
    m = pd.read_csv(path); m["team"] = m.team.replace(FIX); out = None
    for k, (sit, col) in XG.items():
        d = m[m.situation == sit].drop_duplicates(["gameId", "team"]).sort_values(["gameDate", "gameId", "team"]).reset_index(drop=True)
        lg = d.groupby("season")[f"{col}For"].transform(lambda x: x.shift(2).expanding(60).mean()).fillna(d[f"{col}For"].mean())
        d["f"], d["a"], d["one"] = d[f"{col}For"] / lg, d[f"{col}Against"] / lg, 1.0
        s = dsum(d, "team", ["f", "a", "one"], hl)
        d[f"{k}f"], d[f"{k}a"] = (np.log((s[c] + PRIOR) / (s.one + PRIOR)) for c in ("f", "a"))
        d = d.rename(columns={"gameId": "game_id"})[["game_id", "team", f"{k}f", f"{k}a"]]
        out = d if out is None else out.merge(d, on=["game_id", "team"], how="outer")
    return out


def fit(path):
    """Final weights for nhl/defense.py (all games so far), and a check that nhl/xg_form.py gives the same ratings as the backtest."""
    from sklearn.linear_model import PoissonRegressor
    from xg_form import team_xg
    D = VERS["+ allowed + team scoring (40g)"] + ["ef", "o_ea"]
    x = xg_form(path, 20); t = table().merge(x, on=["game_id", "team"]).merge(x.rename(columns={"team": "opp", "ea": "o_ea"})[["game_id", "opp", "o_ea"]], on=["game_id", "opp"])
    r = PoissonRegressor(alpha=1e-4, max_iter=500).fit(t[D], t.goals / t.lg, sample_weight=t.lg)
    print("FIT", dict(zip(D, r.coef_.round(4).tolist())), "const", round(float(r.intercept_), 4), len(t) // 2, "games")
    m = pd.read_csv(path); worst = 0
    for day in ("2025-01-14", "2026-03-10", "2026-12-19"):
        f = team_xg(m[m.gameDate < int(day.replace("-", ""))])
        for q in t[t.date == day].itertuples():
            worst = max(worst, abs(f[q.team][0] - q.ef), abs(f[q.opp][1] - q.o_ea))
    print("CHECK largest gap between live ratings and backtest ratings:", round(worst, 4))


if __name__ == "__main__":
    if "--fit" in sys.argv:
        fit(sys.argv[1]); sys.exit(0)
    t0 = table(); D = VERS["+ allowed + team scoring (40g)"]; B = ["base", "home", "own_b2b", "opp_b2b"]; rng = np.random.default_rng(0)
    for hl in (20, 40, 80):
        x = xg_form(sys.argv[1], hl); t = t0.merge(x, on=["game_id", "team"], how="left")
        t = t.merge(x.rename(columns={"team": "opp", **{f"{k}{s}": f"o_{k}{s}" for k in XG for s in "fa"}}), on=["game_id", "opp"], how="left")
        n = len(t); t = t.dropna(subset=["xf", "o_xa", "ef", "o_ea"]); ss = sorted(t.season.unique())
        print(f"\n== half-life {hl} games: {len(t) // 2} games ({(n - len(t)) // 2} unmatched)")
        V = {"live": None, "nhl_defense shadow": D}
        for k, nm in (("x", "shot quality"), ("f", "shot quality, flurry adj"), ("e", "shot quality 5v5"), ("raw", "shot quality, unadjusted")):
            V[f"{nm} instead of goals"] = B + [f"{k}f", f"o_{k}a"]
        V["shot quality + goals"] = D + ["xf", "o_xa"]; V["5v5 shot quality + goals"] = D + ["ef", "o_ea"]
        V["shot quality + goals + goalie"] = D + ["xf", "o_xa", "o_gq"]
        R = {}
        for nm, c in V.items():
            o = [(predict(t[t.season < s], t[t.season == s], c), t[t.season == s]) for s in ss[1:]]
            R[nm] = pd.concat([games(te, p[0]) for p, te in o]).set_index("game_id"), o[-1][0][1]
        ref = R["nhl_defense shadow"][0]; i = ref.index
        for nm, (w, co) in R.items():
            w = w.loc[i]; l = ll(w.p, w.win); dl = (l - ll(ref.p, ref.win)).to_numpy(); bs = 1000 * dl[rng.integers(0, len(dl), (2000, len(dl)))].mean(1)
            fav = np.where(w.p >= .5, w.win, 1 - w.win); tl = [ll(w[f"o{L}"], (w.tot > L).astype(int)).mean() for L in (5.5, 6.5)]
            print(f"{nm:36} {l.mean():.4f} vs shadow {1000 * dl.mean():+5.1f} [{np.quantile(bs, .05):+.1f},{np.quantile(bs, .95):+.1f}] | -1.5 {ll(w['cov'], w.c).mean():.4f} | o5.5 {tl[0]:.4f} o6.5 {tl[1]:.4f} | "
                  + " ".join(f"{s}: {l[w.season == s].mean():.4f}/{fav[(w.season == s).to_numpy()].mean():.1%}" for s in ss[1:]) + (" " + str({k: round(float(v), 2) for k, v in co.items()}) if co else ""))
