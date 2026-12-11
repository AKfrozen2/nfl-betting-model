from retry import retry
"""NBA player projections (v1): minutes x per-minute rates x pace x opponent, with negative-binomial distributions.

    from nba_model import NBA
    m = NBA().load()                 # box scores 2021-22 -> today (sportsdataverse / hoopR data on GitHub)
    feats = m.features()             # pre-game features for every player-game (+ query rows)
    proj = m.project(feats)          # mean projection per stat
    m.fit_dispersion(train)          # spread of outcomes around the projection, per stat

Why minutes first: an NBA stat line is mostly minutes. A 30-minute player and a 20-minute player with the same
per-minute rate are 50% apart. So we project minutes, then multiply by per-minute production.
"""
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd

STATS = ["points", "rebounds", "assists", "threes", "steals", "blocks", "turnovers"]
# Shot volume, projected for the report only (no distributions, not priced): each is tied to a scoring stat, so it
# picks up the same minutes, pace, opponent, usage and rest adjustments. ratio = attempts per point (or per made three).
ATTEMPTS = {"fga": ("field_goals_attempted", "points"), "fg3a": ("three_point_field_goals_attempted", "threes"),
            "fta": ("free_throws_attempted", "points")}
# Per-minute rate priors (minutes of position average), per stat. Grid-tested Dec 2026 (prior 0-2000 min x memory
# half-life 10-80 games; tuned 2023-24, checked 2025-27): points/rebounds/assists/threes are best at the light 30-minute
# prior already in use -- these counting stats settle fast (unlike shooting %); steals/blocks/turnovers gain ~0.2%
# from a heavier prior, on both periods.
PRIOR_MIN_BY_STAT = {"steals": 200.0, "blocks": 100.0, "turnovers": 100.0}
ATTEMPT_PRIOR = {"points": 40.0, "threes": 8.0}     # shrink a player's ratio toward his position's (light history = noisy)
COMBOS = {"pra": ["points", "rebounds", "assists"], "pr": ["points", "rebounds"], "pa": ["points", "assists"],
          "ra": ["rebounds", "assists"], "stocks": ["steals", "blocks"]}
STAT_LABELS = dict(points="PTS", rebounds="REB", assists="AST", threes="3PM", pra="PRA", pr="P+R", pa="P+A", ra="R+A",
                   steals="STL", blocks="BLK", stocks="STL+BLK", turnovers="TO")
CFG = dict(FIRST_SEASON=2022, HL_MIN=5, HL_RATE=20, HL_TEAM=12, PRIOR_MIN=30.0, OPP_DAMP=0.5, MIN_CAP=1.25, ANCHOR=0.5,
           TEAM_MIN=228.0)   # minutes the projected pool shares: 240 minus ~5% that live grading shows goes to
                             # deep bench / garbage time (pool players played 94% of projected minutes, 639 player-games)
# Median calibration (fit on 2022-23/2023-24, verified on 2024-25 -> now): NBA stat distributions are skewed, so the
# projection's median sat a bit low (actuals went over it ~53%). These factors re-center over/under at 50%.
CAL = {"points": 1.04, "rebounds": 1.01, "assists": 1.05, "threes": 1.08, "pra": 1.03, "pr": 1.03, "pa": 1.035,
       "ra": 1.02, "steals": 1.08, "blocks": 1.0, "stocks": 1.035, "turnovers": 1.025}


# Back-to-backs (2nd night), measured vs. the model's own projections 2022-23 -> 2026-27 and checked on held-out
# seasons: coaches trim starters' minutes and the bench picks them up; tired legs cost rebounds most.
# Factors are relative to the same player on normal rest. Tier = the player's usual minutes.
B2B = {"bench":   {"minutes": 1.020, "points": 1.024, "rebounds": 1.009, "assists": 1.033},   # < 22 min
       "rotation": {"minutes": 0.990, "points": 0.993, "rebounds": 0.974, "assists": 0.980},  # 22-30
       "starter": {"minutes": 0.975, "points": 0.983, "rebounds": 0.964, "assists": 0.975}}   # 30+
OPP_B2B = {"points": 1.010, "rebounds": 1.007, "assists": 1.015}                            # opponent on 2nd night


def current_season(today=None):
    t = pd.Timestamp(today or pd.Timestamp.now())
    return t.year + 1 if t.month >= 8 else t.year          # 2026-27 season is labeled 2027


def dsum(df, by, cols, hl):
    g = df.groupby(by, sort=False)
    return pd.DataFrame({c: g[c].transform(lambda s: s.ewm(halflife=hl, ignore_na=True).sum().shift(1)) for c in cols},
                        index=df.index)


class NBA:
    def __init__(self, season=None, **cfg):
        self.season = season or current_season()
        self.c = {**CFG, **cfg}

    # ------------------------------------------------------------------ data
    def load(self):
        import sportsdataverse.nba as nba
        seasons = list(range(self.c["FIRST_SEASON"], self.season + 1))
        pb = retry(nba.load_nba_player_boxscore, seasons=seasons, return_as_pandas=True)
        tb = retry(nba.load_nba_team_boxscore, seasons=seasons, return_as_pandas=True)
        sch = retry(nba.load_nba_schedule, seasons=[self.season], return_as_pandas=True)
        pb = pb[pb.season_type.isin([2, 3])].copy()
        num = ["minutes", "points", "rebounds", "assists", "three_point_field_goals_made", "steals", "blocks", "turnovers",
               "field_goals_attempted", "free_throws_attempted", "three_point_field_goals_attempted"]
        for c in num: pb[c] = pd.to_numeric(pb[c], errors="coerce")
        for a, (col, _) in ATTEMPTS.items(): pb[a] = pb[col]
        pb = pb.rename(columns={"three_point_field_goals_made": "threes", "athlete_id": "pid", "athlete_display_name": "name",
                                "team_abbreviation": "team", "athlete_position_abbreviation": "pos"})
        pb["game_date"] = pd.to_datetime(pb.game_date)
        played = pb[pb.minutes > 0]
        ok = played.groupby(["game_id", "team"]).minutes.transform("sum") >= 200      # drop broken box scores
        self.pb = played[ok].copy()
        self.pb_all = pb                                                               # includes DNPs (injury reasons)
        tb = tb[tb.season_type.isin([2, 3])].copy()
        for c in ["field_goals_attempted", "offensive_rebounds", "total_turnovers", "free_throws_attempted", "team_score",
                  "opponent_team_score", "total_rebounds", "assists", "three_point_field_goals_made"]:
            tb[c] = pd.to_numeric(tb[c], errors="coerce")
        tb["game_date"] = pd.to_datetime(tb.game_date)
        tb["poss"] = tb.field_goals_attempted - tb.offensive_rebounds + tb.total_turnovers + 0.44 * tb.free_throws_attempted
        self.tb = tb.rename(columns={"team_abbreviation": "team", "opponent_team_abbreviation": "opp"})
        self.sch = sch
        self._team_features()
        return self

    def _team_features(self, upcoming=None):
        t = self.tb[["game_id", "game_date", "season", "team", "opp", "team_home_away", "poss", "team_score",
                     "opponent_team_score", "total_rebounds", "assists", "three_point_field_goals_made"]].copy()
        if upcoming is not None:                       # future games: no stats yet, but they get pre-game ratings
            t = pd.concat([t, upcoming], ignore_index=True)
        # what each team ALLOWED = the opponent's numbers in that game
        opp = t[["game_id", "team", "poss", "total_rebounds", "assists", "three_point_field_goals_made"]].rename(
            columns={"team": "opp", "poss": "opp_poss", "total_rebounds": "reb_allowed", "assists": "ast_allowed",
                     "three_point_field_goals_made": "threes_allowed"})
        t = t.merge(opp, on=["game_id", "opp"], how="left").sort_values("game_date").reset_index(drop=True)
        t["one"] = 1.0
        cols = ["poss", "team_score", "opponent_team_score", "reb_allowed", "ast_allowed", "threes_allowed", "opp_poss", "one"]
        D = dsum(t, "team", cols, self.c["HL_TEAM"]).add_prefix("d_")
        t = pd.concat([t, D], axis=1)
        t["pace"] = t.d_poss / t.d_one
        t["ortg"] = t.d_team_score / t.d_poss * 100
        t["drtg"] = t.d_opponent_team_score / t.d_opp_poss * 100
        t["reb_allowed_pp"] = t.d_reb_allowed / t.d_opp_poss
        t["ast_allowed_pp"] = t.d_ast_allowed / t.d_opp_poss
        t["thr_allowed_pp"] = t.d_threes_allowed / t.d_opp_poss
        # days since the team's previous game (1 = second night of a back-to-back); season breaks -> NaN
        rest = t.groupby("team").game_date.diff().dt.days
        t["rest"] = rest.where(rest <= 10)
        self.team_hist = t

    def add_upcoming(self, games):
        """games: DataFrame with game_id, game_date, home, away. Rebuild team features including these games."""
        rows = []
        for g in games.itertuples():
            for team, opp, ha in [(g.home, g.away, "home"), (g.away, g.home, "away")]:
                rows.append(dict(game_id=g.game_id, game_date=pd.Timestamp(g.game_date), season=self.season,
                                 team=team, opp=opp, team_home_away=ha))
        self._team_features(pd.DataFrame(rows))
        return self

    # -------------------------------------------------------------- players
    def features(self, query=None):
        """Pre-game player features for every played player-game, plus optional query rows (upcoming games)."""
        p = self.pb[["game_id", "game_date", "season", "pid", "name", "team", "pos", "starter", "minutes"] + STATS[:3]
                    + ["threes", "steals", "blocks", "turnovers"] + list(ATTEMPTS)].copy()
        p["starter"] = p.starter.astype(float)
        if query is not None: p = pd.concat([p, query], ignore_index=True)
        p = p.sort_values("game_date").reset_index(drop=True)
        p["one"] = p.minutes.notna().astype(float)
        m = dsum(p, "pid", ["minutes", "one", "starter"], self.c["HL_MIN"]).add_prefix("m_")
        r = dsum(p, "pid", ["minutes"] + STATS, self.c["HL_RATE"]).add_prefix("r_")
        p = pd.concat([p, m, r], axis=1)
        p["exp_min"] = p.m_minutes / p.m_one
        p["start_rate"] = p.m_starter / p.m_one
        # position priors (per minute), from history
        h = p[p.minutes.notna()]
        pos = h.groupby("pos")[STATS + ["minutes"]].sum()
        prior = pos[STATS].div(pos.minutes, axis=0)
        glob = h[STATS].sum() / h.minutes.sum()
        for s in STATS:
            P = PRIOR_MIN_BY_STAT.get(s, self.c["PRIOR_MIN"])
            pr = p.pos.map(prior[s]).fillna(glob[s])
            p[f"rate_{s}"] = (p[f"r_{s}"] + pr * P) / (p.r_minutes + P)
        ra = dsum(p, "pid", list(ATTEMPTS), self.c["HL_RATE"]).add_prefix("r_")
        p = pd.concat([p, ra], axis=1)
        for a, (_, base) in ATTEMPTS.items():
            by_pos = h.groupby("pos")[a].sum() / h.groupby("pos")[base].sum()
            pos_ratio = p.pos.map(by_pos).fillna(h[a].sum() / h[base].sum())
            K = ATTEMPT_PRIOR[base]
            p[f"att_ratio_{a}"] = (p[f"r_{a}"] + pos_ratio * K) / (p[f"r_{base}"] + K)
        for s in STATS:                                                     # naive baseline: recent per-game average
            p[f"naive_{s}"] = p[f"r_{s}"] / (p.r_minutes / p.exp_min.replace(0, np.nan))
        # attach team / opponent pre-game state for this game
        th = self.team_hist[["game_id", "team", "opp", "team_home_away", "pace", "ortg", "drtg",
                             "reb_allowed_pp", "ast_allowed_pp", "thr_allowed_pp"]]
        tt = self.team_hist[["game_id", "team", "d_team_score", "d_poss"]].copy()
        tr = dsum(self.team_hist.assign(reb=self.team_hist.total_rebounds, ast=self.team_hist.assists,
                                        thr=self.team_hist.three_point_field_goals_made),
                  "team", ["reb", "ast", "thr"], self.c["HL_TEAM"])
        tt["pts_pp"] = tt.d_team_score / tt.d_poss
        tt["reb_pp"], tt["ast_pp"], tt["thr_pp"] = tr.reb / tt.d_poss, tr.ast / tt.d_poss, tr.thr / tt.d_poss
        p = p.merge(self.team_hist[["game_id", "team", "opp", "team_home_away", "pace", "rest"]], on=["game_id", "team"], how="left")
        p = p.merge(tt[["game_id", "team", "pts_pp", "reb_pp", "ast_pp", "thr_pp"]], on=["game_id", "team"], how="left")
        o = th.rename(columns={"team": "opp2", "pace": "opp_pace", "drtg": "opp_drtg", "reb_allowed_pp": "opp_reb_pp",
                               "ast_allowed_pp": "opp_ast_pp", "thr_allowed_pp": "opp_thr_pp"})[
            ["game_id", "opp2", "opp_pace", "opp_drtg", "opp_reb_pp", "opp_ast_pp", "opp_thr_pp"]]
        o = o.merge(self.team_hist[["game_id", "team", "rest"]].rename(columns={"team": "opp2", "rest": "opp_rest"}),
                    on=["game_id", "opp2"], how="left")
        p = p.merge(o, left_on=["game_id", "opp"], right_on=["game_id", "opp2"], how="left").drop(columns="opp2")
        return p

    def league(self, upto=None):
        t = self.team_hist if upto is None else self.team_hist[self.team_hist.game_date < upto]
        t = t.tail(1500)
        return dict(pace=t.poss.mean(), rtg=(t.team_score.sum() / t.poss.sum()) * 100,
                    reb_pp=(t.reb_allowed.sum() / t.opp_poss.sum()), ast_pp=(t.ast_allowed.sum() / t.opp_poss.sum()),
                    thr_pp=(t.threes_allowed.sum() / t.opp_poss.sum()))

    # ------------------------------------------------------------ projection
    def project(self, f, lg=None):
        """Mean projection per stat for each row (team's active pool must be the rows of that game/team)."""
        lg = lg or self.league()
        f = f.copy()
        # minutes: active players share TEAM_MIN (240 less garbage time / deep bench); if teammates are out, the rest absorb it (capped)
        # Each player's minutes IF he plays = his recent minutes. The team has 240 to hand out:
        #  - too few projected (teammates out): everyone scales up, capped
        #  - too many (healthy scratches / deep bench in the pool): trim the BENCH first, weighting players
        #    who often sit (p_play) by how often they actually play; starters keep their minutes
        pp = f["p_play"].fillna(1.0) if "p_play" in f else pd.Series(1.0, index=f.index)
        eff = f.exp_min * pp
        key = [f.game_id, f.team]
        T = self.c.get("TEAM_MIN", 240.0)
        tot = eff.groupby(key).transform("sum")
        bench = f.exp_min < 24
        bench_tot = eff.where(bench, 0).groupby(key).transform("sum")
        excess = (tot - T).clip(lower=0)
        bench_cut = np.where(bench_tot > 0, (excess.clip(upper=bench_tot) / bench_tot.replace(0, np.nan)).fillna(0), 0)
        starters_tot = eff.where(~bench, 0).groupby(key).transform("sum")
        left = (excess - bench_tot).clip(lower=0)
        starter_scale = np.where(starters_tot > 0, 1 - left / starters_tot.replace(0, np.nan), 1)
        down = np.where(bench, 1 - bench_cut, np.nan_to_num(starter_scale, nan=1.0))
        up = np.clip(T / tot, 1.0, self.c["MIN_CAP"])
        scale = np.where(tot > T, down, up)
        f["proj_min"] = np.clip(f.exp_min * scale, 0, 42)
        game_pace = (f.pace.fillna(lg["pace"]) + f.opp_pace.fillna(lg["pace"])) / 2
        pace_f = game_pace / lg["pace"]
        d = self.c["OPP_DAMP"]
        team_adj = {"points": 1 + d * (f.opp_drtg.fillna(lg["rtg"]) / lg["rtg"] - 1)}
        for s, col, lgk in [("points", "pts_pp", None), ("rebounds", "reb_pp", None), ("assists", "ast_pp", None), ("threes", "thr_pp", None)]:
            if col in f:
                oa = {"points": team_adj["points"], "rebounds": 1 + d * (f.opp_reb_pp.fillna(lg["reb_pp"]) / lg["reb_pp"] - 1),
                      "assists": 1 + d * (f.opp_ast_pp.fillna(lg["ast_pp"]) / lg["ast_pp"] - 1),
                      "threes": 1 + d * (f.opp_thr_pp.fillna(lg["thr_pp"]) / lg["thr_pp"] - 1)}[s]
                f[f"team_mu_{s}"] = f[col] * game_pace * oa
        adj = {"points": 1 + d * (f.opp_drtg.fillna(lg["rtg"]) / lg["rtg"] - 1),
               "rebounds": 1 + d * (f.opp_reb_pp.fillna(lg["reb_pp"]) / lg["reb_pp"] - 1),
               "assists": 1 + d * (f.opp_ast_pp.fillna(lg["ast_pp"]) / lg["ast_pp"] - 1),
               "threes": 1 + d * (f.opp_thr_pp.fillna(lg["thr_pp"]) / lg["thr_pp"] - 1)}
        for s in STATS:
            f[f"mu_{s}"] = f.proj_min * f[f"rate_{s}"] * pace_f * adj.get(s, 1.0)
        # usage: anchor each team's players to what the TEAM should produce. If a high-usage player is out,
        # the players left get a bigger share of the shots (and rebounds/assists), not just more minutes.
        if self.c.get("ANCHOR", 0) > 0 and "team_mu_points" in f:
            for s in ["points", "rebounds", "assists", "threes"]:
                pool = f.groupby(["game_id", "team"])[f"mu_{s}"].transform("sum")
                share = self.c.get("TEAM_MIN", 240.0) / 240.0          # the pool's share; the rest is deep bench / garbage time
                fac = np.clip(f[f"team_mu_{s}"] * share / pool, 0.85, 1.25) ** self.c["ANCHOR"]
                f[f"mu_{s}"] = f[f"mu_{s}"] * fac.fillna(1.0)
        # rest: second night of a back-to-back (for this team, and for the opponent)
        if self.c.get("REST", True) and "rest" in f:
            tier = np.where(f.exp_min >= 30, "starter", np.where(f.exp_min >= 22, "rotation", "bench"))
            b2b = (f.rest == 1).to_numpy()
            ob2b = (f.opp_rest == 1).to_numpy() if "opp_rest" in f else np.zeros(len(f), bool)
            for s in STATS:
                key = s if s in B2B["starter"] else "minutes"        # threes/steals/blocks/TO follow minutes
                fac = np.array([B2B[t][key] for t in tier])
                f[f"mu_{s}"] = f[f"mu_{s}"] * np.where(b2b, fac, 1.0) * np.where(ob2b, OPP_B2B.get(s, 1.0), 1.0)
            f["proj_min"] = f.proj_min * np.where(b2b, [B2B[t]["minutes"] for t in tier], 1.0)
            f["b2b"] = b2b
        for c, parts in COMBOS.items():
            f[f"mu_{c}"] = sum(f[f"mu_{s}"] for s in parts)
        for a, (_, base) in ATTEMPTS.items():
            if f"att_ratio_{a}" in f:
                f[f"mu_{a}"] = f[f"mu_{base}"] * f[f"att_ratio_{a}"]     # not simulated: a projection only
        return f

    # ------------------------------------------------------------- dispersion
    def fit_dispersion(self, proj):
        """Negative binomial 'k' per stat: Var = mu + mu^2/k, fitted on history (method of moments)."""
        self.k = {}
        for s in STATS + list(COMBOS):
            y = proj[s] if s in proj else sum(proj[x] for x in COMBOS[s])
            mu = proj[f"mu_{s}"]
            ok = mu.notna() & y.notna() & (mu > 0.05)
            excess = ((y[ok] - mu[ok]) ** 2 - mu[ok]).sum()
            self.k[s] = float(np.clip((mu[ok] ** 2).sum() / max(excess, 1e-9), 0.5, 500))
        return self.k

    def quantiles(self, mu, stat, qs=(0.1, 0.5, 0.9)):
        from scipy.stats import nbinom
        mu = np.asarray(mu) * CAL.get(stat, 1.0)
        k = self.k[stat]; p = k / (k + mu)
        return [nbinom.ppf(q, k, p) for q in qs]

    def p_over(self, mu, stat, line):
        from scipy.stats import nbinom
        mu = np.asarray(mu) * CAL.get(stat, 1.0)
        k = self.k[stat]; p = k / (k + mu)
        return 1 - nbinom.cdf(np.floor(line), k, p)

    def sample(self, mu, stat, n, rng):
        mu = mu * CAL.get(stat, 1.0)
        k = self.k[stat]; lam = rng.gamma(k, mu / k, size=n)
        return rng.poisson(lam)
