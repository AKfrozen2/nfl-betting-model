"""NHL player projections: ice time x per-60 rates, shrunk toward position averages, opponent-adjusted.

Skaters: shots on goal, goals, assists, points (+ anytime goal = P(goals >= 1)).
Goalies (starters): saves = opponent shots on goal x save rate.

Everything uses only games before the one being projected (walk-forward), so the backtest is honest.
Distributions: SOG negative binomial, goals/assists/points Poisson-ish (dispersion tuned), saves normal on shots x sv%.
"""
import glob, os
import numpy as np
import pandas as pd
from scipy import stats

DATA = "data/nhl"
SK_STATS = ["sog", "goals", "assists", "points"]
# Back-to-backs (tools/nhl_b2b_backtest.py, 2023-24 -> Dec 2026, same size in every season): what a team does on the second
# night of a back-to-back, and against an opponent on one, relative to both teams rested.
B2B_OWN = {"sog": 0.980, "goals": 0.921, "assists": 0.927, "points": 0.924}
B2B_OPP = {"sog": 1.037, "goals": 1.059, "assists": 1.066, "points": 1.063}
CFG = dict(
    B2B=True,            # apply the back-to-back factors (the backtest turns this off to measure them)
    HL_TOI=8,            # games: half-life for expected ice time
    HL_RATE=30,          # games: half-life for per-60 rates
    PRIOR_MIN={"sog": 120, "goals": 300, "assists": 400, "points": 400},   # minutes of position average; goals 300
                         # best log loss on 2024-25 and 2025-27 (600 squeezed anytime-goal toward the middle)
    OPP_DAMP=0.5,        # opponent shots-allowed effect, damped
    HOME=0.02,           # home shot bump
    NB_K={"sog": 12.0},  # negative binomial size for SOG (lower = wider)
    GOALIE_HL=25,        # games: half-life for goalie save %
    GOALIE_PRIOR_SHOTS=600,
)


def load(kind="skaters"):
    fs = sorted(glob.glob(f"{DATA}/{kind}_*.csv.gz"))
    d = pd.concat([pd.read_csv(f).assign(season=int(os.path.basename(f).split("_")[1][:8])) for f in fs], ignore_index=True)
    d["date"] = pd.to_datetime(d.date)
    return d.sort_values(["date", "game_id"]).reset_index(drop=True)


def back_to_back(games):
    """games: one row per game_id + team, with date. -> {(game_id, team): played the day before}."""
    g = games.drop_duplicates(["game_id", "team"]).sort_values("date")
    tired = g.groupby("team").date.diff().dt.days == 1
    return dict(zip(zip(g.game_id, g.team), tired))


def dsum(df, key, cols, hl):
    """Exponentially decayed sums of PRIOR games (current game excluded), per key, in game order."""
    a = 0.5 ** (1 / hl)
    out = np.zeros((len(df), len(cols)))
    vals = df[cols].to_numpy(float)
    for _, idx in df.groupby(key, sort=False).indices.items():
        acc = np.zeros(len(cols))
        for i in idx:
            out[i] = acc
            acc = acc * a + vals[i]
    return pd.DataFrame(out, columns=cols, index=df.index)


class NHL:
    def __init__(self, cfg=None):
        self.c = dict(CFG, **(cfg or {}))

    def load(self):
        self.sk = load("skaters")
        self.sk = self.sk[self.sk.toi > 0].reset_index(drop=True)
        self.sk["pg"] = np.where(self.sk.pos == "D", "D", "F")
        self.go = load("goalies")
        return self

    # ---------- skaters ----------
    def features(self):
        c, s = self.c, self.sk.copy()
        s["toi_min"] = s.toi / 60
        s["one"] = 1.0
        t = dsum(s, "player_id", ["toi_min", "one"], c["HL_TOI"])
        s["exp_toi"] = t.toi_min / t.one.replace(0, np.nan)
        s["n_prior"] = s.groupby("player_id").cumcount()
        r = dsum(s, "player_id", ["toi_min"] + SK_STATS, c["HL_RATE"]).add_prefix("r_")
        s = pd.concat([s, r], axis=1)
        # position priors per minute from all PRIOR seasons' data (league level is stable; use full-sample means)
        pri = s.groupby("pg")[SK_STATS].sum().div(s.groupby("pg").toi_min.sum(), axis=0)
        for st in SK_STATS:
            P = c["PRIOR_MIN"][st]
            s[f"rate_{st}"] = (s[f"r_{st}"] + s.pg.map(pri[st]) * P) / (s.r_toi_min + P)
        # opponent: shots on goal allowed per game vs league, decayed, damped
        tg = s.groupby(["game_id", "team", "opp", "date"], as_index=False).sog.sum().sort_values(["date", "game_id"]).reset_index(drop=True)
        tg["one"] = 1.0
        a = dsum(tg, "opp", ["sog", "one"], 20)                       # shots the opponent allowed in its prior games
        tg["opp_sa"] = a.sog / a.one.replace(0, np.nan)
        lg = tg.sog.mean()
        tg["opp_adj"] = (1 + c["OPP_DAMP"] * (tg.opp_sa / lg - 1)).fillna(1.0)
        s = s.merge(tg[["game_id", "team", "opp_adj"]], on=["game_id", "team"], how="left")
        s["opp_adj"] = s.opp_adj.fillna(1.0) * np.where(s.home == 1, 1 + c["HOME"], 1 - c["HOME"])
        for st in SK_STATS:
            adj = s.opp_adj if st == "sog" else s.opp_adj ** 0.5    # scoring tracks shots, but less than one-for-one
            s[f"mu_{st}"] = s.exp_toi * s[f"rate_{st}"] * adj
        if c["B2B"]:
            b = back_to_back(s)
            own = np.array([b[k] for k in zip(s.game_id, s.team)]); opp = np.array([b.get(k, False) for k in zip(s.game_id, s.opp)])
            for st in SK_STATS:
                s[f"mu_{st}"] *= np.where(own, B2B_OWN[st], 1.0) * np.where(opp, B2B_OPP[st], 1.0)
        return s

    def probs(self, mu, stat, line):
        """P(over), P(under) for a .5 line."""
        k = int(np.floor(line))
        if stat == "sog":
            n = self.c["NB_K"]["sog"]; p = n / (n + mu)
            under = stats.nbinom.cdf(k, n, p)
        else:
            under = stats.poisson.cdf(k, mu)
        return 1 - under, under

    # ---------- goalies ----------
    def goalie_features(self):
        c, g = self.c, self.go[self.go.starter == 1].copy().reset_index(drop=True)
        r = dsum(g, "player_id", ["shots_against", "saves"], c["GOALIE_HL"])
        lg_sv = g.saves.sum() / g.shots_against.sum()
        g["sv_rate"] = (r.saves + lg_sv * c["GOALIE_PRIOR_SHOTS"]) / (r.shots_against + c["GOALIE_PRIOR_SHOTS"])
        # opponent shots for (team offense) and own team shots against (defense), decayed
        tg = self.sk.groupby(["game_id", "team", "opp", "date"], as_index=False).sog.sum().sort_values(["date", "game_id"]).reset_index(drop=True)
        tg["one"] = 1.0
        off = dsum(tg, "team", ["sog", "one"], 20); tg["sf"] = off.sog / off.one.replace(0, np.nan)
        dfn = dsum(tg, "opp", ["sog", "one"], 20); tg["sa_opp"] = dfn.sog / dfn.one.replace(0, np.nan)   # what 'opp' allowed
        lg = tg.sog.mean()
        # shots the goalie faces = opponent's offense x own team's defense (allowed), relative to league
        own_allowed = tg.rename(columns={"opp": "gteam", "sa_opp": "allowed"})[["game_id", "gteam", "allowed"]]
        opp_off = tg.rename(columns={"team": "shooter", "opp": "gteam"})[["game_id", "gteam", "shooter", "sf"]]
        m = g.merge(opp_off, left_on=["game_id", "team"], right_on=["game_id", "gteam"], how="left")
        m = m.merge(own_allowed.rename(columns={"gteam": "team2"}), left_on=["game_id", "opp"], right_on=["game_id", "team2"], how="left")
        # 'allowed' here is what the goalie's team allowed before (opp of the shooter = goalie team)
        m["exp_shots"] = (lg * (m.sf / lg) * (m.allowed / lg)).fillna(lg)
        m["exp_shots"] = m.exp_shots * np.where(m.home == 1, 1 - c["HOME"], 1 + c["HOME"])
        if c["B2B"]:                     # a goalie on a tired team sees more shots; against one, fewer
            b = back_to_back(self.sk)
            own = np.array([b.get(k, False) for k in zip(m.game_id, m.team)]); opp = np.array([b.get(k, False) for k in zip(m.game_id, m.opp)])
            m["exp_shots"] *= np.where(own, B2B_OPP["sog"], 1.0) * np.where(opp, B2B_OWN["sog"], 1.0)
        m["mu_saves"] = m.exp_shots * m.sv_rate
        return m

