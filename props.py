"""NFL player prop projections (v2). Projections only, no odds.

Pipeline: team volume (pass att / carries, with game script from the spread & total)
          x player share (targets / carries, injuries removed, shares renormalized)
          x efficiency (catch %, yds/target, yds/carry, TD rates; shrunk to position priors; opponent + QB adjusted)
          -> Monte Carlo -> distribution per player per stat.
"""
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import nflreadpy as nfl
from nfl_data import load_schedules, load_injuries
from sklearn.linear_model import LinearRegression

TEAM_FIX = {"OAK": "LV", "SD": "LAC", "STL": "LA"}
POS = ["QB", "RB", "WR", "TE"]
CFG = dict(FIRST_SEASON=2019, HL_PLAYER=4, HL_TEAM=6,
           HL_CARRY=1.5,                     # carry share reacts faster: backtest 2019-26, role shifts miss 20% less (targets stay at 4)
           N_SIMS=20_000, SEED=11,
           OPP_DAMP=0.5,                     # how much of the opponent's over/under-performance we believe
           TGT_SHARE_K=55,                 # game-to-game spread of target shares (Dirichlet concentration); None = fixed shares
           CARRY_SHARE_K=8,                  # same for non-QB carry shares
           RUSH_REAL_SHAPE=True,             # walk-forward: RB rush yds centered 45.7% -> 47.6%, 90% range 93.5% -> 91.8%
           RB_YPC_CAL=0.965,                 # RB yards/carry ran ~3% high (walk-forward); centers RB rush yds at 50%
           EARLY_EXIT_P=0.04,                 # chance a non-QB leaves a game early (in-game injury, benching), keeping a random
                                             #   part of his volume; props still settle on what he finished with
           PASS_YDS_SPREAD=0.83,             # QB pass-yard draws pulled toward their median; walk-forward:
                                             #   inside 80% range 88% -> 80% (2025-26), 87% -> 79% (2023-24, untuned)
           PRIOR=dict(catch=30, ypt=40, ypc=60, rec_td=80, rush_td=80, ypa=150, int=300))

# simulation guardrails
MIN_TEAM_PASS_ATT, MIN_TEAM_CARRIES = 12, 8         # floors on simulated team volume (blowout/weather tails)
TPA_DEFAULT, TPA_RANGE = .95, (.85, 1.0)            # targets per pass attempt (sacks/throwaways/spikes aren't targets)
CATCH_RANGE, COMP_RANGE = (.2, .95), (.45, .75)     # keep weather-adjusted catch / completion rates realistic
DEFAULT_SD_CATCH, DEFAULT_SD_CARRY = 9, 5.5
RUSH_SHAPE_MIN_CAR, RUSH_SHAPE_BUCKETS = 3, [9, 16]   # real rush-yard shapes for 3-8, 9-15 and 16+ carries         # yards spread per catch / per carry when a position has no history
SHARE_BOOST_CAP = 1.25                              # an injured teammate's share is only partly absorbed by the rest
QB_FULL_HISTORY_GAMES = 4.0                         # games before a QB's own carry share fully replaces the prior
USUAL_PASSER_SHARE = 0.6                            # starter with fewer of the team's recent attempts = a backup
QB_ADJ_RANGE = (.75, 1.25)                          # cap the backup-QB efficiency adjustment
STARTER_MIN_ATT = 20                                # a game with this many attempts counts as a start
QB_CAR_PRIOR_DEFAULT = 0.10
# who gets projected
OUT_STATUSES = ["Out", "Doubtful"]
RECENT_WEEKS = 4                                    # played within this many weeks = in the pool
HURT_LOOKBACK_WEEKS = 6                             # ...or was hurt within this window and is back
NEWS_POOL_WEEKS = 6                                 # ESPN news is checked for players seen this recently
OVERRIDES_PATH = "data/overrides_out.csv"
QB_OVERRIDES_PATH = "data/overrides_qb.csv"     # season,week,team,player: force a starting QB the data doesn't know yet
RB_OVERRIDES_PATH = "data/overrides_rb.csv"           # manual lead backs
LEAD_BACK_SHARE = 0.55                               # share of team carries a clear lead back gets
PUSH_SHOWN = 0.005


def _fix(df, cols):
    for c in cols:
        if c in df: df[c] = df[c].replace(TEAM_FIX)
    return df


def dsum(df, by, cols, hl):
    """Pre-game decayed sums: exponentially weighted sum of each col over the group's PREVIOUS rows."""
    out = pd.DataFrame(index=df.index)
    g = df.groupby(by, sort=False)
    for c in cols:
        out[c] = g[c].transform(lambda s: s.ewm(halflife=hl, ignore_na=True).sum().shift(1))
    return out


class Props:
    def __init__(self, season, **cfg):
        self.season, self.c = season, {**CFG, **cfg}

    # ------------------------------------------------------------------ data
    def load(self):
        seasons = list(range(self.c["FIRST_SEASON"], self.season + 1))
        ps = _fix(nfl.load_player_stats(seasons).to_pandas(), ["team", "opponent_team"])
        self.sched = _fix(load_schedules(seasons).to_pandas(), ["home_team", "away_team"])
        sn = _fix(nfl.load_snap_counts(seasons).to_pandas(), ["team"])
        ids = nfl.load_players().to_pandas()[["gsis_id", "pfr_id"]].dropna().drop_duplicates("pfr_id")
        self.inj = _fix(load_injuries(seasons).to_pandas(), ["team"])

        stat_cols = ["attempts", "completions", "passing_yards", "passing_tds", "passing_interceptions",
                     "carries", "rushing_yards", "rushing_tds", "targets", "receptions", "receiving_yards", "receiving_tds"]
        ps = ps[["player_id", "player_display_name", "position", "season", "week", "game_id", "team", "opponent_team"] + stat_cols]
        sn = sn.merge(ids, left_on="pfr_player_id", right_on="pfr_id")
        sn = sn[(sn.offense_snaps > 0)][["gsis_id", "player", "position", "season", "week", "team", "offense_pct"]]
        sn = sn.rename(columns={"gsis_id": "player_id", "player": "name_sn", "position": "pos_sn"})
        pg = sn.merge(ps, on=["player_id", "season", "week"], how="outer", suffixes=("_sn", ""))
        pg["team"] = pg["team"].fillna(pg["team_sn"])
        pg["position"] = pg["position"].fillna(pg["pos_sn"])
        pg["name"] = pg["player_display_name"].fillna(pg["name_sn"])
        pg = pg[pg.position.isin(POS)].drop(columns=["team_sn", "pos_sn", "name_sn", "player_display_name"])
        pg[stat_cols] = pg[stat_cols].fillna(0)
        self.stat_cols, self.pg_raw = stat_cols, pg
        self._team_tables(ps)
        return self

    def _team_tables(self, ps):
        """One row per team-game (incl. upcoming games), with offense totals, defense-allowed totals and game script."""
        s = self.sched[self.sched.game_type.isin(["REG", "WC", "DIV", "CON", "SB"])]
        sides = []
        for side, opp, sgn in [("home", "away", 1), ("away", "home", -1)]:
            d = s[["game_id", "season", "week", "gameday", "gametime", f"{side}_team", f"{opp}_team", "spread_line", "total_line", f"{side}_qb_id"]].copy()
            d.columns = ["game_id", "season", "week", "gameday", "gametime", "team", "opp", "spread_line", "total_line", "qb_id"]
            d["imp_margin"] = sgn * d.spread_line
            d["imp_total"] = d.total_line / 2 + d.imp_margin / 2
            d["is_home"] = int(side == "home")
            sides.append(d)
        tg = pd.concat(sides, ignore_index=True)
        off = ps.groupby(["season", "week", "team"]).agg(
            pass_att=("attempts", "sum"), pass_yds=("passing_yards", "sum"), pass_tds=("passing_tds", "sum"),
            carries=("carries", "sum"), rush_yds=("rushing_yards", "sum"), rush_tds=("rushing_tds", "sum"),
            targets=("targets", "sum"), rec_tds=("receiving_tds", "sum"), ints=("passing_interceptions", "sum")).reset_index()
        tg = tg.merge(off, on=["season", "week", "team"], how="left")
        tg["off_tds"] = tg.rush_tds + tg.pass_tds
        allowed = off.rename(columns={"team": "opp"}).add_prefix("a_").rename(columns={"a_season": "season", "a_week": "week", "a_opp": "opp"})
        tg = tg.merge(allowed, on=["season", "week", "opp"], how="left")
        tg["played"] = tg.pass_att.notna().astype(float)
        tg = tg.sort_values(["season", "week"]).reset_index(drop=True)
        hl = self.c["HL_TEAM"]
        tg["a_off_tds"] = tg.a_rush_tds + tg.a_pass_tds
        own = ["pass_att", "pass_yds", "carries", "rush_yds", "targets", "off_tds", "played",
               "a_pass_att", "a_pass_yds", "a_carries", "a_rush_yds", "a_off_tds"]
        D = dsum(tg, "team", own, hl).add_prefix("d_")
        tg = pd.concat([tg, D], axis=1)
        n = tg.d_played
        tg["e_pass_att"], tg["e_carries"] = tg.d_pass_att / n, tg.d_carries / n
        tg["e_tpa"] = tg.d_targets / tg.d_pass_att                       # targets per pass attempt
        tg["e_ypa"] = tg.d_pass_yds / tg.d_pass_att
        # defensive (allowed) pre-game rates for THIS team, then attach the opponent's
        tg["def_pass_att"], tg["def_carries"] = tg.d_a_pass_att / n, tg.d_a_carries / n
        tg["def_ypa"] = tg.d_a_pass_yds / tg.d_a_pass_att
        tg["def_ypc"] = tg.d_a_rush_yds / tg.d_a_carries
        tg["def_td_play"] = tg.d_a_off_tds / (tg.d_a_pass_att + tg.d_a_carries)
        opp = tg[["season", "week", "team", "def_pass_att", "def_carries", "def_ypa", "def_ypc", "def_td_play"]] \
            .rename(columns=lambda c: c.replace("def_", "opp_") if c.startswith("def_") else c).rename(columns={"team": "opp"})
        tg = tg.merge(opp, on=["season", "week", "opp"], how="left")
        done = tg[tg.played == 1]
        self.lg = dict(ypa=done.pass_yds.sum() / done.pass_att.sum(), ypc=done.rush_yds.sum() / done.carries.sum(),
                       td_play=done.off_tds.sum() / (done.pass_att + done.carries).sum())
        self.tg = tg

    # -------------------------------------------------------------- players
    def player_features(self, query=None):
        """Pre-game player features for every historical player-game (+ optional query rows for an upcoming week)."""
        pg = self.pg_raw.copy()
        if query is not None: pg = pd.concat([pg, query], ignore_index=True)
        tt = self.tg[["season", "week", "team", "opp", "pass_att", "carries", "targets", "qb_id",
                      "e_pass_att", "e_carries", "e_tpa", "e_ypa", "opp_ypa", "opp_ypc", "opp_td_play", "imp_total", "imp_margin"]]
        pg = pg.drop(columns=[c for c in ["opponent_team"] if c in pg]).merge(
            tt.rename(columns={"pass_att": "team_pass_att", "carries": "team_carries", "targets": "team_targets"}),
            on=["season", "week", "team"], how="left")
        pg = pg.sort_values(["season", "week"]).reset_index(drop=True)
        cols = ["targets", "team_targets", "carries", "team_carries", "receptions", "receiving_yards", "receiving_tds",
                "rushing_yards", "rushing_tds", "attempts", "completions", "passing_yards", "passing_interceptions"]
        pg["one"] = pg.targets.notna().astype(float) * pg.team_targets.notna()
        D = dsum(pg, "player_id", cols + ["one"], self.c["HL_PLAYER"]).add_prefix("d_")
        pg = pd.concat([pg, D], axis=1)
        P = self.c["PRIOR"]
        pos_rates = self._pos_priors(pg)
        pr = pg.position.map(pos_rates)
        g = lambda k: pr.map(lambda d: d[k])
        pg["tgt_share"] = pg.d_targets / pg.d_team_targets
        # carry share on a short memory: backfield roles change fast (injuries, a new lead back) and the
        # backtest (2019-24 fit, 2025-26 held out) favours a 1.5-game half-life for carries; targets stay at HL_PLAYER
        Dc = dsum(pg, "player_id", ["carries", "team_carries"], self.c.get("HL_CARRY", self.c["HL_PLAYER"]))
        pg["car_share"] = Dc.carries / Dc.team_carries
        # a starting QB's typical share of team carries (scrambles + designed runs); used for QBs with little history
        st = pg[(pg.position == "QB") & (pg.attempts >= STARTER_MIN_ATT) & (pg.team_carries > 0)]
        self.qb_car_prior = float((st.carries / st.team_carries).median()) if len(st) else QB_CAR_PRIOR_DEFAULT
        pg["catch"] = (pg.d_receptions + g("catch") * P["catch"]) / (pg.d_targets + P["catch"])
        pg["ypt"] = (pg.d_receiving_yards + g("ypt") * P["ypt"]) / (pg.d_targets + P["ypt"])
        pg["ypc"] = (pg.d_rushing_yards + g("ypc") * P["ypc"]) / (pg.d_carries + P["ypc"])
        pg["rec_td"] = (pg.d_receiving_tds + g("rec_td") * P["rec_td"]) / (pg.d_targets + P["rec_td"])
        pg["rush_td"] = (pg.d_rushing_tds + g("rush_td") * P["rush_td"]) / (pg.d_carries + P["rush_td"])
        pg["qb_ypa"] = (pg.d_passing_yards + self.lg["ypa"] * 0.9 * P["ypa"]) / (pg.d_attempts + P["ypa"])
        pg["qb_comp"] = (pg.d_completions + 0.64 * P["ypa"]) / (pg.d_attempts + P["ypa"])
        pg["qb_int"] = (pg.d_passing_interceptions + 0.024 * P["int"]) / (pg.d_attempts + P["int"])
        # naive baseline for validation: decayed per-game averages
        for c in ["receptions", "receiving_yards", "rushing_yards", "carries", "targets", "passing_yards", "completions", "attempts"]:
            pg["naive_" + c] = pg["d_" + c] / pg.d_one
        return pg

    def _pos_priors(self, pg):
        h = pg[pg.team_targets.notna()]
        out = {}
        for p, d in h.groupby("position"):
            t, c = d.targets.sum(), d.carries.sum()
            out[p] = dict(catch=d.receptions.sum() / t if t else .6, ypt=d.receiving_yards.sum() / t if t else 7,
                          ypc=d.rushing_yards.sum() / c if c else 4.2, rec_td=d.receiving_tds.sum() / t if t else .04,
                          rush_td=d.rushing_tds.sum() / c if c else .03)
        # spread of yards around the mean, per catch / per carry (for the simulation)
        rr = h[h.receptions > 0]
        self.sd_catch = {p: np.sqrt(((d.receiving_yards - d.receptions * d.receiving_yards.sum() / d.receptions.sum()) ** 2).sum() / d.receptions.sum())
                         for p, d in rr.groupby("position")}
        cc = h[h.carries > 0]
        self.sd_carry = {p: np.sqrt(((d.rushing_yards - d.carries * d.rushing_yards.sum() / d.carries.sum()) ** 2).sum() / d.carries.sum())
                         for p, d in cc.groupby("position")}
        self.rush_z = self._rush_shape(cc, out)
        return out

    def _rush_shape(self, cc, priors):
        """Real RB rush-yard misses, standardized, by carry bucket: {bucket: array}. Rushing is lopsided (many short
        gains, a few long runs), so the typical game sits below the average; a symmetric (normal) draw put RB medians
        too high (walk-forward: actual over the model's middle only ~45% of the time, even with yards/carry right).
        Fewer carries = more lopsided, hence the buckets."""
        rb = cc[(cc.position == "RB") & (cc.carries >= RUSH_SHAPE_MIN_CAR)]
        if rb.empty or "RB" not in self.sd_carry:
            return {}
        z = (rb.rushing_yards - rb.carries * priors["RB"]["ypc"]) / (np.sqrt(rb.carries) * self.sd_carry["RB"])
        z = (z - z.mean()) / z.std()                     # keep the old mean and spread; borrow only the shape
        b = np.digitize(rb.carries, RUSH_SHAPE_BUCKETS)
        return {k: z[b == k].to_numpy() for k in np.unique(b) if (b == k).sum() >= 200}

    # --------------------------------------------------------- team volume
    def fit_volume(self, before_season):
        d = self.tg[(self.tg.played == 1) & (self.tg.season < before_season) & self.tg.e_pass_att.notna()
                    & self.tg.opp_pass_att.notna() & self.tg.imp_total.notna()]
        self.VX_P = ["e_pass_att", "opp_pass_att", "imp_margin", "imp_total"]
        self.VX_R = ["e_carries", "opp_carries", "imp_margin", "imp_total"]
        self.vp = LinearRegression().fit(d[self.VX_P], d.pass_att)
        self.vr = LinearRegression().fit(d[self.VX_R], d.carries)
        self.vresid = np.c_[d.pass_att - self.vp.predict(d[self.VX_P]), d.carries - self.vr.predict(d[self.VX_R])]
        self.vtd = LinearRegression().fit(d[["imp_total"]], d.off_tds)
        return self

    # ---------------------------------------------------------- simulation
    def simulate_team(self, players, trow, rng, n):
        """players: pre-game feature rows for one team's active players. trow: team-game row.
        Random draws happen in a fixed order (volume, then each player, then the QB) so a seed reproduces a run."""
        A, R, TT, w = self._team_volume(trow, rng, n)
        P = players.copy()
        qb = P[P.position == "QB"]
        starter = qb.iloc[[0]] if len(qb) else None
        if starter is not None:
            self._blend_qb_carry_share(P, starter.index[0])
        _renormalize_shares(P)
        adj_pass, adj_rush, adj_td = self._opponent_adjustments(trow)
        adj_qb = self._backup_qb_adjustment(starter, trow)
        td_scale = self._td_scale(P, TT, R, trow, adj_td)

        out = {}
        team_rec_yds, team_rec_td = np.zeros(n), np.zeros(n)
        is_qb = (P.position == "QB").to_numpy()
        TS = _share_draws(P.ts, self.c.get("TGT_SHARE_K"), np.zeros(len(P), bool), rng, n)
        CS = _share_draws(P.cs, self.c.get("CARRY_SHARE_K"), is_qb, rng, n)
        played = _early_exit(self.c.get("EARLY_EXIT_P"), ~is_qb, rng, n)
        TS, CS = TS * played, CS * played
        for i, r in enumerate(P.itertuples()):
            adj = dict(pass_=adj_pass, qb=adj_qb, rush=adj_rush, td=adj_td, td_scale=td_scale, w_ypc=w["ypc"], w_cmp=w["cmp"])
            sims, rec_yds, rec_td = self._simulate_player(r, TT, R, rng, n, adj, TS[i], CS[i])
            team_rec_yds += rec_yds; team_rec_td += rec_td
            out[r.player_id] = sims
        if starter is not None:
            # passing yards/TDs are the team's receiving totals (keeps QB and receivers consistent)
            s = starter.iloc[0]
            # realized share of targets our players got in each draw: a receiver's lost targets (early exit, cold game)
            # went to someone, so the QB's yards shouldn't drop with them
            cov = np.maximum(TS.sum(axis=0), 1e-6)
            comp = rng.binomial(A.astype(int), float(np.clip(s.qb_comp * w["cmp"], *COMP_RANGE)))
            out.setdefault(s.player_id, {}).update(pass_att=A, completions=comp, pass_yds=self._pass_yds(team_rec_yds / cov),
                                                   pass_tds=np.round(team_rec_td / cov), ints=rng.poisson(A * s.qb_int))
        return out

    def _pass_yds(self, raw):
        """QB yards = team receiving yards / covered target share. That sum treats volume and per-catch yards as
        independent, but in real games they offset (trailing teams throw more, shorter), so its spread ran wide
        (walk-forward 2025-26: 88% inside the 80% range). Pull draws toward the median; the median itself is unchanged."""
        k = self.c.get("PASS_YDS_SPREAD", 1.0)
        if k == 1.0:
            return np.round(raw)
        mid = np.median(raw)
        return np.round(mid + k * (raw - mid))

    def _team_volume(self, trow, rng, n):
        """Simulated team pass attempts, carries and targets (with weather), plus the weather factors."""
        mp = self.vp.predict(trow[self.VX_P].to_frame().T.astype(float))[0]
        mr = self.vr.predict(trow[self.VX_R].to_frame().T.astype(float))[0]
        i = rng.integers(len(self.vresid), size=n)                     # resample the fit's real misses
        w = _weather_factors(trow)
        A = np.clip(np.round((mp + self.vresid[i, 0]) * w["att"]), MIN_TEAM_PASS_ATT, None)
        R = np.clip(np.round((mr + self.vresid[i, 1]) * w["car"]), MIN_TEAM_CARRIES, None)
        tpa = trow.e_tpa if pd.notna(trow.e_tpa) else TPA_DEFAULT
        TT = np.round(A * np.clip(tpa, *TPA_RANGE))
        return A, R, TT, w

    def _blend_qb_carry_share(self, P, i0):
        """A starting QB with little history (new starter / backup stepping in) gets the typical starter's carry share,
        blended with his own by how many games we've seen; otherwise a QB with a few kneel-downs projects 0 rush yds."""
        seen = float(P.at[i0, "d_one"]) if "d_one" in P and pd.notna(P.at[i0, "d_one"]) else 0.0
        own = P.at[i0, "car_share"] if pd.notna(P.at[i0, "car_share"]) else 0.0
        w = min(seen / QB_FULL_HISTORY_GAMES, 1.0)
        P.at[i0, "car_share"] = w * own + (1 - w) * self.qb_car_prior

    def _opponent_adjustments(self, trow):
        """Pass yds, rush yds and TD multipliers from the opponent's allowed rates, damped (they're noisy)."""
        damp = self.c["OPP_DAMP"]
        adj = lambda val, lg: 1 + damp * (val / lg - 1) if pd.notna(val) else 1
        return (adj(trow.opp_ypa, self.lg["ypa"]), adj(trow.opp_ypc, self.lg["ypc"]), adj(trow.opp_td_play, self.lg["td_play"]))

    def _backup_qb_adjustment(self, starter, trow):
        """Only when the starter ISN'T the team's usual passer: his shrunk rating vs the team's raw efficiency would
        otherwise dock every good QB a few %, which biased passing/receiving props low."""
        if starter is None or pd.isna(trow.e_ypa) or pd.isna(trow.get("d_pass_att")) or not trow.d_pass_att > 0:
            return 1.0
        att = starter.d_attempts.iloc[0] if pd.notna(starter.d_attempts.iloc[0]) else 0
        if att / trow.d_pass_att >= USUAL_PASSER_SHARE:
            return 1.0
        return float(np.clip(starter.qb_ypa.iloc[0] / trow.e_ypa, *QB_ADJ_RANGE))

    def _td_scale(self, P, TT, R, trow, adj_td):
        """Scale player TD rates so the expected team total matches the market's implied team total."""
        exp_tgt, exp_car = P.ts * TT.mean(), P.cs * R.mean()
        raw_td = (exp_tgt * P.rec_td + exp_car * P.rush_td).sum() * adj_td
        team_td = self.vtd.predict([[trow.imp_total]])[0] if pd.notna(trow.imp_total) else raw_td
        return team_td / raw_td if raw_td > 0 else 1

    def _rush_noise(self, pos, car, rng, n):
        """Standardized rush-yard noise: real RB shapes (by carry bucket) when enabled, otherwise normal."""
        if pos != "RB" or not self.c.get("RUSH_REAL_SHAPE") or not getattr(self, "rush_z", None):
            return rng.standard_normal(n)
        b = np.digitize(car, RUSH_SHAPE_BUCKETS)
        z = rng.standard_normal(n)
        for k, pool in self.rush_z.items():
            m = b == k
            if m.any():
                z[m] = pool[rng.integers(len(pool), size=m.sum())]
        return z

    def _simulate_player(self, r, TT, R, rng, n, adj, ts, cs):
        """-> (stat arrays, unrounded receiving yards, receiving TDs) for one player.
        Multipliers are applied one at a time, in this order, so results match earlier runs to the last digit."""
        tg = rng.binomial(TT.astype(int), np.minimum(ts, 1.0))
        rec = rng.binomial(tg, float(np.clip(r.catch * adj["w_cmp"], *CATCH_RANGE)))
        ypr = r.ypt / r.catch * adj["pass_"] * adj["qb"] * adj["w_ypc"]
        k = (ypr / self.sd_catch.get(r.position, DEFAULT_SD_CATCH)) ** 2       # gamma shape per catch
        ry = np.where(rec > 0, rng.gamma(np.maximum(rec * k, 1e-9), ypr / k), 0.0)
        car = rng.binomial(R.astype(int), np.minimum(cs, 1.0))
        rush_mu = car * r.ypc * adj["rush"] * (self.c.get("RB_YPC_CAL", 1.0) if r.position == "RB" else 1.0)
        uy = np.round(rush_mu + self._rush_noise(r.position, car, rng, n) * np.sqrt(car) * self.sd_carry.get(r.position, DEFAULT_SD_CARRY))
        rtd = rng.poisson(tg * r.rec_td * adj["td"] * adj["td_scale"])
        utd = rng.poisson(car * r.rush_td * adj["td"] * adj["td_scale"])
        sims = dict(targets=tg, receptions=rec, rec_yds=np.round(ry), carries=car, rush_yds=uy,
                    rush_rec_yds=np.round(ry) + uy, anytime_td=((rtd + utd) > 0).astype(float), tds=rtd + utd)
        return sims, ry, rtd

    # ---------------------------------------------------------- weekly projections
    def project_week(self, week=None, n=None):
        season, n = self.season, n or self.c["N_SIMS"]
        tg = self.tg
        if week is None:
            week = int(tg[(tg.season == season) & (tg.played == 0)].week.min())
        games = tg[(tg.season == season) & (tg.week == week) & (tg.played == 0)]     # games not yet played
        rw = _week_roster(season, week)
        active, out_ids, q_ids = self._availability(rw, games, season, week)
        q = self._query_rows(games, active, out_ids, season, week)
        feats = self.player_features(q)
        feats = feats[feats["query"] == True]
        self.fit_volume(season + 1)
        rng = np.random.default_rng(self.c["SEED"])
        self.wx = self._weather(games, season, week)
        sims, rows = {}, []
        for t in games.itertuples():
            P = feats[(feats.team == t.team) & feats.tgt_share.notna()]
            if P.empty: continue
            if getattr(self, "rb_override", None):
                P = P.assign(lead_share=P.player_id.map(self.rb_override))
            res = self.simulate_team(P, self._game_row(games, t), rng, n)
            for r in P.itertuples():
                s = res.get(r.player_id, {})
                sims[r.player_id] = {k: v.astype(np.int16) for k, v in s.items()}
                rows.append(self._summary_row(r, t, s, q_ids))
        self.week, self.sims = week, sims
        self.proj = pd.DataFrame(rows)
        return self.proj

    def _availability(self, rw, games, season, week):
        """-> (active players with team, ids ruled out, ids questionable).
        Active = roster ACT, plus anyone on this week's injury report who isn't ruled out (IR players aren't on the
        report, so being listed means they've been activated; roster data can lag)."""
        injw = self.inj[(self.inj.season == season) & (self.inj.week == week)]
        ruled_out = injw.report_status.isin(OUT_STATUSES)
        self.rb_override = _override_rbs(rw, season, week)
        act_ids = set(rw[rw.status == "ACT"].gsis_id) | set(injw[~ruled_out].gsis_id) \
            | set(self.rb_override)              # a practice-squad call-up we named by hand plays
        active = (pd.concat([rw[["gsis_id", "team"]], injw[["gsis_id", "team"]]]).drop_duplicates("gsis_id", keep="last")
                  .query("gsis_id in @act_ids").rename(columns={"gsis_id": "player_id"}))
        out_ids = set(injw[ruled_out].gsis_id) | _override_outs(rw, season, week)
        self.qb_override = _override_qbs(rw, season, week)
        q_ids = set(injw[injw.report_status == "Questionable"].gsis_id)
        self.news = []
        if self.c.get("ESPN_NEWS", True):
            nw = self._espn_news(rw, games, season, week)
            if nw:
                out_ids |= set(nw["out"]); q_ids |= nw["quest"]
                self.news = nw["lines"]
        return active[~active.player_id.isin(out_ids)], out_ids, q_ids

    def _espn_news(self, rw, games, season, week):
        """Live news from ESPN (game-day statuses, inactives, cuts): nflverse can lag a day or more. None if unavailable."""
        try:
            import espn_nfl
            pool_ids = set(self.pg_raw[(self.pg_raw.season == season) & (self.pg_raw.week >= week - NEWS_POOL_WEEKS)].player_id)
            nw = espn_nfl.news(rw, list(games.team.unique()), ids=pool_ids)
            return nw if nw["ok"] else None
        except Exception as e:      # news is a bonus; never let it stop the projections
            print("ESPN news step failed (continuing with nflverse only):", e)
            return None

    def _recent_players(self, season, week):
        """Pool: played in the last RECENT_WEEKS, OR played this season and has been on the injury report since
        (returning from injury)."""
        this = self.pg_raw[self.pg_raw.season == season]
        inj = self.inj
        hurt_recent = set(inj[(inj.season == season) & (inj.week.between(week - HURT_LOOKBACK_WEEKS, week - 1))
                              & inj.report_status.isin(OUT_STATUSES)].gsis_id)
        returning = this[this.player_id.isin(hurt_recent)].player_id.unique()
        recent = this[(this.week >= week - RECENT_WEEKS) | this.player_id.isin(returning)]
        return recent.sort_values("week").drop_duplicates("player_id", keep="last")[["player_id", "name", "position"]]

    def _starting_qb(self, t, cand, last_qb, season):
        """The listed starter, or if he isn't active (e.g. on IR) the active QB with the most attempts in the team's
        latest game."""
        qb = t.qb_id if pd.notna(t.qb_id) else last_qb.get(t.team)
        if qb in set(cand.player_id):
            return qb
        pg = self.pg_raw
        tq = pg[(pg.season == season) & (pg.team == t.team) & (pg.position == "QB") & pg.player_id.isin(cand.player_id)]
        if len(tq):
            qb = tq.sort_values(["week", "attempts"]).iloc[-1].player_id
            print(f"{t.team}: listed QB not active; using {tq[tq.player_id == qb].name.iloc[-1]}")
        return qb

    def _query_rows(self, games, active, out_ids, season, week):
        """One row per player to project: active, recently used, and only the starting QB."""
        recent = self._recent_players(season, week)
        tg = self.tg
        last_qb = tg[tg.qb_id.notna() & (tg.played == 1)].sort_values(["season", "week"]).groupby("team").qb_id.last()
        q = []
        for t in games.itertuples():
            cand = active[active.team == t.team].merge(recent, on="player_id")
            cand = cand[~cand.player_id.isin(out_ids)]
            forced = getattr(self, "qb_override", {}).get(t.team)
            if forced:
                pid, name = forced
                if pid not in set(cand.player_id):       # no recent snaps for this team: add him to the pool by hand
                    cand = pd.concat([cand, pd.DataFrame([dict(player_id=pid, team=t.team, name=name, position="QB")])],
                                     ignore_index=True)
                qb = pid
                print(f"{t.team}: starting QB set by override -> {name}")
            else:
                qb = self._starting_qb(t, cand, last_qb, season)
            cand = cand[(cand.position != "QB") | (cand.player_id == qb)]
            q.append(cand.assign(season=season, week=week, query=True))
        return pd.concat(q, ignore_index=True)

    def _weather(self, games, season, week):
        if not self.c.get("WEATHER", True):
            return {}
        try:
            import weather
            wx = weather.game_weather(self.sched[self.sched.game_id.isin(games.game_id)])
            weather.record(wx, season, week)
            return wx
        except Exception as e:      # forecasts are a bonus; project without them rather than fail
            print("weather step failed (continuing without):", e)
            return {}

    def _game_row(self, games, t):
        """The team-game row with this game's weather effects attached."""
        trow = games.loc[t.Index].copy()
        w = self.wx.get(t.game_id)
        if w:
            trow["wx_att"], trow["wx_cmp"], trow["wx_ypc"], trow["wx_car"] = w["att"], w["cmp"], w["ypc"], w["car"]
            if pd.notna(trow.imp_total):
                trow["imp_total"] = trow.imp_total + w["total_adj"] / 2     # market under-reacts to 10-19 mph wind
        return trow

    def _summary_row(self, r, t, s, q_ids):
        """Medians, 80% and 90% ranges for the report and the weekly CSV (anytime TD is a probability)."""
        row = dict(player_id=r.player_id, player=r.name, pos=r.position, team=t.team, opp=t.opp,
                   game_id=t.game_id, gametime=t.gametime,
                   game=f"{t.opp} @ {t.team}" if t.is_home else f"{t.team} @ {t.opp}",
                   kickoff=t.gameday, questionable=r.player_id in q_ids,
                   weather=(self.wx.get(t.game_id) or {}).get("label", ""))
        for k, v in s.items():
            row[k] = v.mean() if k == "anytime_td" else np.median(v)
            if k != "anytime_td":
                row[k + "_lo"], row[k + "_hi"] = np.percentile(v, 10), np.percentile(v, 90)
                row[k + "_lo90"], row[k + "_hi90"] = np.percentile(v, 5), np.percentile(v, 95)
        return row

    def check(self, player, stat, line):
        """P(over/under) for any line, e.g. m.check("Chase", "rec_yds", 74.5)."""
        hits = self.proj[self.proj.player.str.contains(player, case=False, na=False)]
        if hits.empty: return print(f"No projected player matching '{player}'.")
        if len(hits) > 1: return print("Be more specific:", ", ".join(hits.player + " (" + hits.team + ")"))
        r = hits.iloc[0]; arr = self.sims[r.player_id].get(stat)
        if arr is None: return print(f"No '{stat}' for {r.player}. Options: {', '.join(self.sims[r.player_id])}")
        over, under = (arr > line).mean(), (arr < line).mean()
        push = 1 - over - under
        print(f"{r.player} ({r.team}) {LABEL.get(stat, stat)} {line}:  OVER {over:.0%}  ·  UNDER {under:.0%}" +
              (f"  ·  push {push:.0%}" if push > PUSH_SHOWN else "") + f"   (median {np.median(arr):g})")
        return None


# ---------------------------------------------------------------------- helpers

def _weather_factors(trow):
    """Weather (see weather.py): wind trims attempts, completion rate and yards per catch; strong wind adds carries."""
    wx = lambda k: float(trow[k]) if k in trow and pd.notna(trow[k]) else 1.0
    return dict(att=wx("wx_att"), cmp=wx("wx_cmp"), ypc=wx("wx_ypc"), car=wx("wx_car"))


def _share_draws(shares, k, fixed, rng, n):
    """-> (players, n) per-game shares. A player's share isn't fixed game to game (game flow, hot hand, packages,
    nagging injuries); fixed shares made target, catch and carry ranges too narrow in the walk-forward check.
    Drawn jointly (Dirichlet, with the unassigned remainder as one more slot) so a team's shares still add up:
    one player's big game comes out of his teammates'. `fixed` rows (the QB's carries) keep their share."""
    s = shares.to_numpy(float)
    out = np.repeat(s[:, None], n, axis=1)
    free = (s > 0) & ~fixed
    if not k or not free.any():
        return out
    budget = 1 - s[~free].sum()
    rem = budget - s[free].sum()
    alpha = (np.r_[s[free], rem] if rem > 1e-6 else s[free]) / budget * k
    out[free] = rng.dirichlet(alpha, n).T[:free.sum()] * budget
    return out


def _early_exit(p, who, rng, n):
    """-> (players, n) share of the game played: 1, or with chance p a uniform part of it (in-game injury, benching).
    Every projection assumed a full game, which ran ~2-4% high on RB volume in the walk-forward check (ESPN and Sleeper
    showed the same lean). QBs excluded: an injured starter's volume goes to his backup, not to nobody."""
    out = np.ones((len(who), n))
    if not p:
        return out
    hit = (rng.random((len(who), n)) < p) & who[:, None]
    return np.where(hit, rng.random((len(who), n)), out)


def _renormalize_shares(P):
    """Absent players' target/carry share flows to active teammates, but each share grows at most SHARE_BOOST_CAP
    (the rest goes to call-ups / less volume)."""
    ts, cs = P.tgt_share.fillna(0).clip(0), P.car_share.fillna(0).clip(0)
    P["ts"] = ts * min(1 / ts.sum(), SHARE_BOOST_CAP) if ts.sum() > 0 else 0
    P["cs"] = cs * min(1 / cs.sum(), SHARE_BOOST_CAP) if cs.sum() > 0 else 0
    lead = P["lead_share"].notna() if "lead_share" in P else pd.Series(False, index=P.index)
    if lead.any():                       # manual lead back: he gets his share, the others split what's left
        P["cs"] = P["cs"].astype(float)
        P.loc[lead, "cs"] = np.maximum(P.cs[lead], P.lead_share[lead].astype(float))
        rest = P.cs[~lead].sum()
        if rest > 0:
            P.loc[~lead, "cs"] *= min(1.0, max(0.0, 1 - P.cs[lead].sum()) / rest)


def _week_roster(season, week):
    """This week's roster, or the latest one if this week's isn't published yet."""
    ros = _fix(nfl.load_rosters_weekly([season]).to_pandas(), ["team"])
    return ros[ros.week == week] if (ros.week == week).any() else ros[ros.week == ros.week.max()]


def _override_outs(rw, season, week):
    """Manual outs for news that lands before nflverse updates (data/overrides_out.csv: season,week,player,team)."""
    try:
        ov = pd.read_csv(OVERRIDES_PATH)
    except FileNotFoundError:
        return set()
    ids = set()
    for o in ov[(ov.season == season) & (ov.week == week)].itertuples():
        match = set(rw[(rw.full_name == o.player) & (rw.team == o.team)].gsis_id)
        print(f"override OUT: {o.player} ({o.team}) -> {len(match)} match")
        ids |= match
    return ids


def _override_rbs(rw, season, week):
    """Manual lead backs (data/overrides_rb.csv: season,week,team,player,carry_share) for when the starter is out and
    his backup's recent carries undersell his new role. carry_share blank = LEAD_BACK_SHARE. -> {player_id: share}."""
    try:
        ov = pd.read_csv(RB_OVERRIDES_PATH)
    except FileNotFoundError:
        return {}
    out = {}
    for o in ov[(ov.season == season) & (ov.week == week)].itertuples():
        m = rw[(rw.full_name == o.player) & (rw.team == o.team)]
        if m.empty:
            print(f"override RB: {o.player} ({o.team}) -> no roster match, ignored"); continue
        out[m.gsis_id.iloc[0]] = float(o.carry_share) if pd.notna(o.carry_share) else LEAD_BACK_SHARE
        print(f"override RB: {o.player} ({o.team}) leads at {out[m.gsis_id.iloc[0]]:.0%} of carries")
    return out


def _override_qbs(rw, season, week):
    """Manual starting QBs (data/overrides_qb.csv: season,week,team,player) for when the starter has no recent snaps
    for his team (new signing, backup promoted) so the data can't pick him. -> {team: (player_id, name)}."""
    try:
        ov = pd.read_csv(QB_OVERRIDES_PATH)
    except FileNotFoundError:
        return {}
    out = {}
    for o in ov[(ov.season == season) & (ov.week == week)].itertuples():
        m = rw[(rw.full_name == o.player) & (rw.team == o.team)]
        if m.empty:
            m = rw[rw.full_name == o.player]          # roster team can lag a trade/signing
        if m.empty:
            print(f"override QB: {o.player} ({o.team}) -> no roster match, ignored")
            continue
        out[o.team] = (m.gsis_id.iloc[-1], o.player)
        print(f"override QB: {o.player} ({o.team})")
    return out


STATS = ["pass_att", "completions", "pass_yds", "pass_tds", "ints", "targets", "receptions", "rec_yds",
         "carries", "rush_yds", "rush_rec_yds", "tds", "anytime_td"]
LABEL = dict(pass_att="Pass attempts", completions="Completions", pass_yds="Pass yards", pass_tds="Pass TDs", ints="Interceptions",
             targets="Targets", receptions="Receptions", rec_yds="Receiving yards", carries="Carries", rush_yds="Rushing yards",
             rush_rec_yds="Rush + rec yards", tds="Total TDs", anytime_td="Anytime TD")
