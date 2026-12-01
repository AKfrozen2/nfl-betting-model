"""NFL game-line model, v1.1 (same logic as NFL_Betting_Model_v1_1.ipynb).

    from nflmodel import Model
    m = Model().load()              # downloads nflverse data, builds features
    m.fit()                         # fits on every completed game
    M, T = m.draws(game_row)        # 10k simulated (home margin, total) pairs
"""
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, polars as pl
import nflreadpy as nfl
from nfl_data import load_schedules, load_injuries
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge, LinearRegression

CFG = dict(
    FIRST_SEASON=2019, TRAIN_START=2020,
    HALFLIFE_GAMES=6, QB_DECAY=0.97, QB_PRIOR_EPA=-0.10, QB_PRIOR_N=150,
    RIDGE_ALPHA=100, N_SIMS=20_000, SEED=7,
)
TEAM_FIX = {"OAK": "LV", "SD": "LAC", "STL": "LA"}
MARGIN_X = ["home","d_exp_off","d_sr","d_net_pts","d_qb","d_inj_off","d_inj_def","d_rest","div_game"]
TOTAL_X  = ["s_exp_off","s_pts","s_plays","s_qb","s_inj_off","s_inj_def","dome","wind_f","temp_f"]
RATING_COLS = ["off_epa","off_sr","off_pass_epa","off_rush_epa","def_epa","def_sr","pf","pa","plays"]


def _fix(df, cols):
    for c in cols:
        if c in df: df[c] = df[c].replace(TEAM_FIX)
    return df


def current_season(today=None):
    t = pd.Timestamp(today or pd.Timestamp.now())
    return t.year if t.month >= 8 else t.year - 1


class Blend:
    """Stage 1 ridge on football features; stage 2 = a + b*line + c*model, fit on out-of-season preds."""
    def __init__(self, X, y, line, alpha):
        self.X, self.y, self.line, self.alpha = X, y, line, alpha
    def _make(self): return make_pipeline(StandardScaler(), Ridge(alpha=self.alpha))
    def fit(self, d):
        d = d[d[self.line].notna()]
        self.m1 = self._make().fit(d[self.X], d[self.y])
        oof = np.full(len(d), np.nan)
        for s in d.season.unique():
            tr, te = (d.season != s).values, (d.season == s).values
            if tr.sum() >= 200:
                oof[te] = self._make().fit(d[self.X][tr], d[self.y][tr]).predict(d[self.X][te])
        ok = ~np.isnan(oof)
        self.m2 = LinearRegression().fit(np.c_[d[self.line].values[ok], oof[ok]], d[self.y].values[ok])
        return self
    def raw(self, d): return self.m1.predict(d[self.X])
    def predict(self, d): return self.m2.predict(np.c_[d[self.line].values, self.raw(d)])


class Model:
    def __init__(self, season=None, **cfg):
        self.c = {**CFG, **cfg}
        self.season = season or current_season()

    # ------------------------------------------------------------------ data
    def load(self):
        c = self.c; seasons = list(range(c["FIRST_SEASON"], self.season + 1))
        s = _fix(load_schedules(seasons).to_pandas(), ["home_team","away_team"])
        s["gameday"] = pd.to_datetime(s["gameday"]); self.sched = s
        cols = ["game_id","season","week","posteam","defteam","play_type","epa","success",
                "pass","rush","qb_dropback","passer_player_id","qb_epa","wp"]
        self.pbp = _fix(nfl.load_pbp(seasons).select(cols)
                        .filter(pl.col("play_type").is_in(["pass","run"]) & pl.col("epa").is_not_null())
                        .to_pandas(), ["posteam","defteam"])
        self.inj = _fix(load_injuries(seasons).to_pandas(), ["team"])
        self.snaps = _fix(nfl.load_snap_counts(seasons).to_pandas(), ["team"])
        self.ids = nfl.load_players().to_pandas()[["gsis_id","pfr_id"]].dropna()
        try:
            ros = nfl.load_rosters_weekly([self.season]).to_pandas()
            self.active_ids = set(ros[(ros.week == ros.week.max()) & (ros.status == "ACT")].gsis_id)
        except Exception:
            self.active_ids = None
        self._ratings(); self._qb(); self._injuries()
        self.games = self._build(self.sched[self.sched.season >= c["TRAIN_START"]])
        return self

    def _ratings(self):
        pbp, s = self.pbp, self.sched
        clean = pbp[pbp["wp"].between(0.05, 0.95)]
        off  = clean.groupby(["game_id","posteam"]).agg(off_epa=("epa","mean"), off_sr=("success","mean"))
        offp = clean[clean["pass"]==1].groupby(["game_id","posteam"]).agg(off_pass_epa=("epa","mean"))
        offr = clean[clean["rush"]==1].groupby(["game_id","posteam"]).agg(off_rush_epa=("epa","mean"))
        pace = pbp.groupby(["game_id","posteam"]).size().rename("plays")
        off = off.join(offp).join(offr).join(pace).reset_index().rename(columns={"posteam":"team"})
        dfn = clean.groupby(["game_id","defteam"]).agg(def_epa=("epa","mean"), def_sr=("success","mean")).reset_index().rename(columns={"defteam":"team"})
        g = s[s.home_score.notna()]
        long = pd.concat([
            pd.DataFrame({"game_id":g.game_id,"team":g.home_team,"date":g.gameday,"pf":g.home_score,"pa":g.away_score}),
            pd.DataFrame({"game_id":g.game_id,"team":g.away_team,"date":g.gameday,"pf":g.away_score,"pa":g.home_score})])
        tg = long.merge(off, on=["game_id","team"], how="left").merge(dfn, on=["game_id","team"], how="left").sort_values(["team","date"])
        r = tg[["team","date"]].copy()
        for col in RATING_COLS:
            r[col] = tg.groupby("team")[col].transform(lambda x: x.ewm(halflife=self.c["HALFLIFE_GAMES"], ignore_na=True).mean())
        self.ratings = r.sort_values("date")

    def _qb(self):
        c = self.c
        qbg = (self.pbp[(self.pbp.qb_dropback==1) & self.pbp.passer_player_id.notna()]
               .groupby(["game_id","passer_player_id"]).agg(epa_sum=("qb_epa","sum"), n=("qb_epa","size")).reset_index()
               .merge(self.sched[["game_id","gameday"]], on="game_id").sort_values(["passer_player_id","gameday"]))
        rows = []
        for qb, d in qbg.groupby("passer_player_id"):
            sm = n = 0.0
            for r in d.itertuples():
                sm = sm*c["QB_DECAY"] + r.epa_sum; n = n*c["QB_DECAY"] + r.n
                rows.append((qb, r.gameday, (sm + c["QB_PRIOR_EPA"]*c["QB_PRIOR_N"])/(n + c["QB_PRIOR_N"])))
        self.qb_ratings = pd.DataFrame(rows, columns=["qb_id","date","qb_rating"]).sort_values("date")

    def _injuries(self):
        sn = self.snaps.merge(self.ids, left_on="pfr_player_id", right_on="pfr_id")
        sn["off_pct"] = sn.offense_pct.fillna(0); sn["def_pct"] = sn.defense_pct.fillna(0)
        sn = sn.sort_values(["gsis_id","season","week"])
        for col in ["off_pct","def_pct"]:
            sn[col+"_role"] = sn.groupby(["gsis_id","season"])[col].transform(lambda x: x.rolling(3, min_periods=1).mean())
        hurt = self.inj[self.inj.report_status.isin(["Out","Doubtful"]) & (self.inj.position != "QB")][["season","team","week","gsis_id"]].drop_duplicates()
        m = hurt.merge(sn[["gsis_id","season","week","off_pct_role","def_pct_role"]], on=["gsis_id","season"], suffixes=("","_snap"))
        m = m[m.week_snap < m.week].sort_values("week_snap").groupby(["gsis_id","season","week"]).tail(1)
        self.inj_score = m.groupby(["season","team","week"]).agg(inj_off=("off_pct_role","sum"), inj_def=("def_pct_role","sum")).reset_index()

    # -------------------------------------------------------------- features
    def _build(self, games):
        s = self.sched
        last_qb = (pd.concat([s[s.home_qb_id.notna()][["home_team","home_qb_id","gameday"]].set_axis(["team","qb","d"],axis=1),
                              s[s.away_qb_id.notna()][["away_team","away_qb_id","gameday"]].set_axis(["team","qb","d"],axis=1)])
                   .sort_values("d").groupby("team").tail(1).set_index("team")["qb"])
        G = games.copy()
        for side in ["home","away"]:
            left = G[["game_id", f"{side}_team", "gameday"]].rename(columns={f"{side}_team":"team","gameday":"date"}).sort_values("date")
            t = pd.merge_asof(left, self.ratings, on="date", by="team", allow_exact_matches=False)
            t = t.drop(columns=["team","date"]).set_index("game_id").add_prefix(f"{side}_")
            q = G[["game_id", f"{side}_qb_id", f"{side}_team", "gameday"]].copy()
            q["qb_id"] = q[f"{side}_qb_id"].fillna(q[f"{side}_team"].map(last_qb))
            if self.active_ids:   # upcoming game whose listed QB isn't active (e.g. on IR) -> team's most recent starter
                fut = G.home_score.isna().values & (G.season == self.season).values
                bad = fut & ~q.qb_id.isin(self.active_ids).values
                q.loc[bad, "qb_id"] = q.loc[bad, f"{side}_team"].map(self._active_passer())
            q = pd.merge_asof(q.rename(columns={"gameday":"date"}).sort_values("date")[["game_id","qb_id","date"]],
                              self.qb_ratings, on="date", by="qb_id", allow_exact_matches=False)
            q = q.set_index("game_id")["qb_rating"].fillna(self.c["QB_PRIOR_EPA"]).rename(f"{side}_qb")
            i = G[["game_id","season","week",f"{side}_team"]].merge(
                self.inj_score.rename(columns={"team":f"{side}_team"}), on=["season","week",f"{side}_team"], how="left")
            i = i.set_index("game_id")[["inj_off","inj_def"]].fillna(0).add_prefix(f"{side}_")
            G = G.join(t, on="game_id").join(q, on="game_id").join(i, on="game_id")
        G["neutral"] = (G.location == "Neutral").astype(int); G["home"] = 1 - G.neutral
        G["dome"] = G.roof.isin(["dome","closed"]).astype(int)
        G["wind_f"] = np.where(G.dome == 1, 0, G.wind.fillna(G.wind.median()))
        G["temp_f"] = np.where(G.dome == 1, 70, G.temp.fillna(60))
        G["exp_home_off"] = G.home_off_epa + G.away_def_epa
        G["exp_away_off"] = G.away_off_epa + G.home_def_epa
        G["d_exp_off"] = G.exp_home_off - G.exp_away_off
        G["d_sr"] = (G.home_off_sr - G.home_def_sr) - (G.away_off_sr - G.away_def_sr)
        G["d_net_pts"] = (G.home_pf - G.home_pa) - (G.away_pf - G.away_pa)
        G["d_qb"] = G.home_qb - G.away_qb
        G["d_inj_off"] = G.home_inj_off - G.away_inj_off
        G["d_inj_def"] = G.home_inj_def - G.away_inj_def
        G["d_rest"] = (G.home_rest - G.away_rest).clip(-7, 7)
        G["s_exp_off"] = G.exp_home_off + G.exp_away_off
        G["s_pts"] = G.home_pf + G.away_pa + G.away_pf + G.home_pa
        G["s_plays"] = G.home_plays + G.away_plays
        G["s_qb"] = G.home_qb + G.away_qb
        G["s_inj_off"] = G.home_inj_off + G.away_inj_off
        G["s_inj_def"] = G.home_inj_def + G.away_inj_def
        return G

    def _active_passer(self):
        """Per team: the active QB with the most dropbacks in the team's latest game this season."""
        p = self.pbp[(self.pbp.season == self.season) & (self.pbp.qb_dropback == 1) & self.pbp.passer_player_id.notna()]
        p = p[p.passer_player_id.isin(self.active_ids)]
        latest = p.groupby("posteam").week.transform("max")
        p = p[p.week == latest]
        return p.groupby(["posteam","passer_player_id"]).size().reset_index().sort_values(0).groupby("posteam").passer_player_id.last()

    # ----------------------------------------------------------------- model
    def fit(self, before=None):
        h = self.games[self.games.result.notna() & self.games.spread_line.notna() & self.games.total_line.notna()]
        if before is not None: h = h[h.gameday < pd.Timestamp(before)]
        h = h.dropna(subset=MARGIN_X + TOTAL_X)
        self.mm = Blend(MARGIN_X, "result", "spread_line", self.c["RIDGE_ALPHA"]).fit(h)
        self.tm = Blend(TOTAL_X, "total", "total_line", self.c["RIDGE_ALPHA"]).fit(h)
        self.resid = np.c_[h.result - self.mm.predict(h), h.total - self.tm.predict(h)]
        return self

    def draws(self, row, rng=None):
        """row: 1-row DataFrame from self.games, with spread_line/total_line set to the market you price against."""
        rng = rng or np.random.default_rng(self.c["SEED"])
        pm, pt = self.mm.predict(row)[0], self.tm.predict(row)[0]
        i = rng.integers(len(self.resid), size=self.c["N_SIMS"])
        M, T = pm + self.resid[i, 0], pt + self.resid[i, 1]
        hs, as_ = np.round((T + M) / 2), np.round((T - M) / 2)
        return hs - as_, hs + as_, pm, pt


def american_to_profit(o):
    o = np.asarray(o, dtype=float)
    return np.where(o > 0, o / 100, 100 / np.abs(o))


def side_probs(M, T, mkt, side, point):
    """(P win, P lose) for one side of one market. Spread point is from that side's view (home -3.5)."""
    if mkt == "spreads":
        x = M if side == "home" else -M          # that side's margin
        return (x + point > 0).mean(), (x + point < 0).mean()
    if mkt == "totals":
        return ((T > point).mean(), (T < point).mean()) if side == "over" else ((T < point).mean(), (T > point).mean())
    pw = (M > 0).mean() + (M == 0).mean() / 2
    return (pw, 1 - pw) if side == "home" else (1 - pw, pw)
