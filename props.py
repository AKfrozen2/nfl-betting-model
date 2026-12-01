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
           PRIOR=dict(catch=30, ypt=40, ypc=60, rec_td=80, rush_td=80, ypa=150, int=300))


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
        st = pg[(pg.position == "QB") & (pg.attempts >= 20) & (pg.team_carries > 0)]
        self.qb_car_prior = float((st.carries / st.team_carries).median()) if len(st) else 0.10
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
        return out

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
        """players: pre-game feature rows for one team's active players. trow: team-game row."""
        c = self.c
        mp = self.vp.predict(trow[self.VX_P].to_frame().T.astype(float))[0]
        mr = self.vr.predict(trow[self.VX_R].to_frame().T.astype(float))[0]
        i = rng.integers(len(self.vresid), size=n)
        # weather (see weather.py): wind trims attempts, completion rate and yards per catch; strong wind adds carries
        wx = lambda k: float(trow[k]) if k in trow and pd.notna(trow[k]) else 1.0
        w_att, w_cmp, w_ypc, w_car = wx("wx_att"), wx("wx_cmp"), wx("wx_ypc"), wx("wx_car")
        A = np.clip(np.round((mp + self.vresid[i, 0]) * w_att), 12, None)          # team pass attempts
        R = np.clip(np.round((mr + self.vresid[i, 1]) * w_car), 8, None)           # team carries
        TT = np.round(A * np.clip(trow.e_tpa if pd.notna(trow.e_tpa) else .95, .85, 1.0))

        P = players.copy()
        qb = P[P.position == "QB"]
        starter = qb.iloc[[0]] if len(qb) else None
        # a starting QB with little history (new starter / backup stepping in) gets the typical starter's carry share,
        # blended with his own by how many games we've seen; otherwise a QB with a few kneel-downs projects 0 rush yds
        if starter is not None:
            i0 = starter.index[0]
            seen = float(P.at[i0, "d_one"]) if "d_one" in P and pd.notna(P.at[i0, "d_one"]) else 0.0
            own = P.at[i0, "car_share"] if pd.notna(P.at[i0, "car_share"]) else 0.0
            w = min(seen / 4.0, 1.0)
            P.at[i0, "car_share"] = w * own + (1 - w) * self.qb_car_prior
        # shares: renormalize among active players (absent players' share flows to teammates)
        # missing players' share flows to teammates, but at most +25% (the rest goes to call-ups / less volume)
        ts, cs = P.tgt_share.fillna(0).clip(0), P.car_share.fillna(0).clip(0)
        P["ts"] = ts * min(1 / ts.sum(), 1.25) if ts.sum() > 0 else 0
        P["cs"] = cs * min(1 / cs.sum(), 1.25) if cs.sum() > 0 else 0

        # adjustments: opponent (damped) and starting QB vs. the team's recent passing efficiency
        damp = c["OPP_DAMP"]
        adj_pass = 1 + damp * (trow.opp_ypa / self.lg["ypa"] - 1) if pd.notna(trow.opp_ypa) else 1
        adj_rush = 1 + damp * (trow.opp_ypc / self.lg["ypc"] - 1) if pd.notna(trow.opp_ypc) else 1
        adj_td = 1 + damp * (trow.opp_td_play / self.lg["td_play"] - 1) if pd.notna(trow.opp_td_play) else 1
        # QB adjustment only when the starter ISN'T the team's usual passer (his shrunk rating vs the team's raw
        # efficiency would otherwise dock every good QB a few %, which biased passing/receiving props low)
        adj_qb = 1.0
        if starter is not None and pd.notna(trow.e_ypa) and pd.notna(trow.get("d_pass_att")) and trow.d_pass_att > 0:
            share = (starter.d_attempts.iloc[0] if pd.notna(starter.d_attempts.iloc[0]) else 0) / trow.d_pass_att
            if share < 0.6:
                adj_qb = float(np.clip(starter.qb_ypa.iloc[0] / trow.e_ypa, .75, 1.25))

        # expected TDs: scale player TD rates so the team total matches the implied team total
        exp_tgt, exp_car = P.ts * TT.mean(), P.cs * R.mean()
        raw_td = (exp_tgt * P.rec_td + exp_car * P.rush_td).sum() * adj_td
        team_td = self.vtd.predict([[trow.imp_total]])[0] if pd.notna(trow.imp_total) else raw_td
        td_scale = team_td / raw_td if raw_td > 0 else 1

        out = {}
        team_rec_yds = np.zeros(n); team_rec_td = np.zeros(n)
        for r in P.itertuples():
            tg = rng.binomial(TT.astype(int), min(r.ts, 1.0))
            rec = rng.binomial(tg, float(np.clip(r.catch * w_cmp, .2, .95)))
            ypr = r.ypt / r.catch * adj_pass * adj_qb * w_ypc
            k = (ypr / self.sd_catch.get(r.position, 9)) ** 2                # gamma shape per catch
            ry = np.where(rec > 0, rng.gamma(np.maximum(rec * k, 1e-9), ypr / k), 0.0)
            car = rng.binomial(R.astype(int), min(r.cs, 1.0))
            rush_mu = car * r.ypc * adj_rush
            uy = np.round(rush_mu + rng.standard_normal(n) * np.sqrt(car) * self.sd_carry.get(r.position, 5.5))
            rtd = rng.poisson(tg * r.rec_td * adj_td * td_scale)
            utd = rng.poisson(car * r.rush_td * adj_td * td_scale)
            team_rec_yds += ry; team_rec_td += rtd
            out[r.player_id] = dict(targets=tg, receptions=rec, rec_yds=np.round(ry), carries=car, rush_yds=uy,
                                    rush_rec_yds=np.round(ry) + uy, anytime_td=((rtd + utd) > 0).astype(float),
                                    tds=rtd + utd)
        if starter is not None:
            s = starter.iloc[0]
            comp = rng.binomial(A.astype(int), float(np.clip(s.qb_comp * w_cmp, .45, .75)))
            # passing yards/TDs are the team's receiving totals (keeps QB and receivers consistent)
            cov = max(P.ts.sum(), 1e-6)
            o = out.setdefault(s.player_id, {})
            o.update(pass_att=A, completions=comp, pass_yds=np.round(team_rec_yds / cov),
                     pass_tds=np.round(team_rec_td / cov), ints=rng.poisson(A * s.qb_int))
        return out


# ====================================================================== weekly projections
STATS = ["pass_att", "completions", "pass_yds", "pass_tds", "ints", "targets", "receptions", "rec_yds",
         "carries", "rush_yds", "rush_rec_yds", "tds", "anytime_td"]
LABEL = dict(pass_att="Pass attempts", completions="Completions", pass_yds="Pass yards", pass_tds="Pass TDs", ints="Interceptions",
             targets="Targets", receptions="Receptions", rec_yds="Receiving yards", carries="Carries", rush_yds="Rushing yards",
             rush_rec_yds="Rush + rec yards", tds="Total TDs", anytime_td="Anytime TD")


def _project_week(self, week=None, n=None):
    season, n = self.season, n or self.c["N_SIMS"]
    tg = self.tg
    if week is None:
        week = int(tg[(tg.season == season) & (tg.played == 0)].week.min())
    games = tg[(tg.season == season) & (tg.week == week) & (tg.played == 0)]     # games not yet played
    ros = _fix(nfl.load_rosters_weekly([season]).to_pandas(), ["team"])
    rw = ros[ros.week == week] if (ros.week == week).any() else ros[ros.week == ros.week.max()]
    injw = self.inj[(self.inj.season == season) & (self.inj.week == week)]
    # active = roster ACT, plus anyone on this week's injury report who isn't ruled out
    # (IR players aren't on the report, so being listed means they've been activated; roster data can lag)
    act_ids = set(rw[rw.status == "ACT"].gsis_id) | set(injw[~injw.report_status.isin(["Out", "Doubtful"])].gsis_id)
    active = (pd.concat([rw[["gsis_id", "team"]], injw[["gsis_id", "team"]]]).drop_duplicates("gsis_id", keep="last")
              .query("gsis_id in @act_ids").rename(columns={"gsis_id": "player_id"}))
    out_ids = set(injw[injw.report_status.isin(["Out", "Doubtful"])].gsis_id)
    # manual overrides for news that lands before nflverse updates (data/overrides_out.csv: season,week,player,team)
    try:
        ov = pd.read_csv("data/overrides_out.csv")
        ov = ov[(ov.season == season) & (ov.week == week)]
        for o in ov.itertuples():
            ids = set(rw[(rw.full_name == o.player) & (rw.team == o.team)].gsis_id)
            print(f"override OUT: {o.player} ({o.team}) -> {len(ids)} match")
            out_ids |= ids
            act_ids -= ids
        active = active[~active.player_id.isin(out_ids)]
    except FileNotFoundError:
        pass
    q_ids = set(injw[injw.report_status == "Questionable"].gsis_id)
    # live news from ESPN (game-day statuses, inactives, cuts) - nflverse can lag a day or more
    self.news = []
    if self.c.get("ESPN_NEWS", True):
        try:
            import espn_nfl
            pool_ids = set(self.pg_raw[(self.pg_raw.season == season) & (self.pg_raw.week >= week - 6)].player_id)
            nw = espn_nfl.news(rw, list(games.team.unique()), ids=pool_ids)
            if nw["ok"]:
                out_ids |= set(nw["out"]); act_ids -= set(nw["out"]); q_ids |= nw["quest"]
                active = active[~active.player_id.isin(out_ids)]
                self.news = nw["lines"]
        except Exception as e:
            print("ESPN news step failed (continuing with nflverse only):", e)
    # pool: played in the last 4 weeks, OR played this season and has been on the injury report since (returning from injury)
    this = self.pg_raw[self.pg_raw.season == season]
    hurt_recent = set(self.inj[(self.inj.season == season) & (self.inj.week.between(week - 6, week - 1))
                               & self.inj.report_status.isin(["Out", "Doubtful"])].gsis_id)
    returning = this[this.player_id.isin(hurt_recent)].player_id.unique()
    recent = this[(this.week >= week - 4) | this.player_id.isin(returning)]
    recent = recent.sort_values("week").drop_duplicates("player_id", keep="last")[["player_id", "name", "position"]]
    last_qb = (tg[tg.qb_id.notna() & (tg.played == 1)].sort_values(["season", "week"]).groupby("team").qb_id.last())

    q = []
    for t in games.itertuples():
        cand = active[active.team == t.team].merge(recent, on="player_id")
        cand = cand[~cand.player_id.isin(out_ids)]
        qb = t.qb_id if pd.notna(t.qb_id) else last_qb.get(t.team)
        if qb not in set(cand.player_id):
            # listed starter isn't active (e.g. on IR): use the active QB with the most attempts in the team's latest game
            tq = self.pg_raw[(self.pg_raw.season == season) & (self.pg_raw.team == t.team) & (self.pg_raw.position == "QB")
                             & self.pg_raw.player_id.isin(cand.player_id)]
            if len(tq):
                qb = tq.sort_values(["week", "attempts"]).iloc[-1].player_id
                print(f"{t.team}: listed QB not active; using {tq[tq.player_id == qb].name.iloc[-1]}")
        cand = cand[(cand.position != "QB") | (cand.player_id == qb)]
        q.append(cand.assign(season=season, week=week, query=True))
    q = pd.concat(q, ignore_index=True)
    feats = self.player_features(q)
    feats = feats[feats["query"] == True]
    self.fit_volume(season + 1)
    rng = np.random.default_rng(self.c["SEED"])
    self.wx = {}
    if self.c.get("WEATHER", True):
        try:
            import weather
            self.wx = weather.game_weather(self.sched[self.sched.game_id.isin(games.game_id)])
            weather.record(self.wx, season, week)
        except Exception as e:
            print("weather step failed (continuing without):", e)
    sims, rows = {}, []
    for t in games.itertuples():
        trow = games.loc[t.Index].copy()
        w = self.wx.get(t.game_id)
        if w:
            trow["wx_att"], trow["wx_cmp"], trow["wx_ypc"], trow["wx_car"] = w["att"], w["cmp"], w["ypc"], w["car"]
            if pd.notna(trow.imp_total):
                trow["imp_total"] = trow.imp_total + w["total_adj"] / 2     # market under-reacts to 10-19 mph wind
        P = feats[(feats.team == t.team) & feats.tgt_share.notna()]
        if P.empty: continue
        res = self.simulate_team(P, trow, rng, n)
        for r in P.itertuples():
            s = res.get(r.player_id, {})
            sims[r.player_id] = {k: v.astype(np.int16) for k, v in s.items()}
            row = dict(player_id=r.player_id, player=r.name, pos=r.position, team=t.team, opp=t.opp,
                       game_id=t.game_id, gametime=t.gametime,
                       game=f"{t.opp} @ {t.team}" if t.is_home else f"{t.team} @ {t.opp}",
                       kickoff=t.gameday, questionable=r.player_id in q_ids,
                       weather=(self.wx.get(t.game_id) or {}).get("label", ""))
            for k, v in s.items():
                row[k] = v.mean() if k == "anytime_td" else np.median(v)
                if k != "anytime_td":
                    row[k + "_lo"], row[k + "_hi"] = np.percentile(v, 10), np.percentile(v, 90)
            rows.append(row)
    self.week, self.sims = week, sims
    self.proj = pd.DataFrame(rows)
    return self.proj


def _check(self, player, stat, line):
    """P(over/under) for any line, e.g. m.check("Chase", "rec_yds", 74.5)."""
    hits = self.proj[self.proj.player.str.contains(player, case=False, na=False)]
    if hits.empty: return print(f"No projected player matching '{player}'.")
    if len(hits) > 1: return print("Be more specific:", ", ".join(hits.player + " (" + hits.team + ")"))
    r = hits.iloc[0]; arr = self.sims[r.player_id].get(stat)
    if arr is None: return print(f"No '{stat}' for {r.player}. Options: {', '.join(self.sims[r.player_id])}")
    over, under = (arr > line).mean(), (arr < line).mean()
    push = 1 - over - under
    print(f"{r.player} ({r.team}) {LABEL.get(stat, stat)} {line}:  OVER {over:.0%}  ·  UNDER {under:.0%}" +
          (f"  ·  push {push:.0%}" if push > 0.005 else "") + f"   (median {np.median(arr):g})")
    return None


Props.project_week = _project_week
Props.check = _check
