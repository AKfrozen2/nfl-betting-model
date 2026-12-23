"""Shadow NBA margins and totals that count team defense at full weight: offense and defense per 100 possessions, adjusted
for the opponents each team has faced, plus who's playing tonight. Tested in tools/nba_defense_backtest.py; weights frozen
Dec 23, 2026 (fit on 2021-22 -> Dec 22, 2026) so the grades are a clean test. Paper only: live prices don't use it."""
import numpy as np
import pandas as pd

HL_DAYS, LAM, WINDOW = 55, 6.0, 330      # days: half-life of a game's weight; pull toward average; how far back to look
VALUE = dict(points=1.0, rebounds=.4, assists=.7, steals=1.0, blocks=.7, turnovers=-1.0)     # a player's per-minute worth
HL_LINEUP = 12                           # games: half-life of a team's usual lineup value
W_MARGIN = dict(const=1.967, off=1.122, dfn=1.159, lineup=0.177, b2b_home=-2.520, b2b_away=2.192, sd=14.0)
W_TOTAL = dict(const=-200.508, off=0.750, dfn=0.941, pace=3.473, league=0.656, lineup=0.181, b2b_home=0.348, b2b_away=0.704, sd=18.6)


def game_log(team_hist):
    """Played games, one row per team: points per 100 scored, home or not. All-Star teams dropped."""
    t = team_hist.dropna(subset=["team_score", "poss", "opp_poss"]).sort_values(["game_date", "game_id", "team"])
    real = t.team.value_counts().loc[lambda n: n >= 50].index
    t = t[t.team.isin(real) & t.opp.isin(real)].reset_index(drop=True)
    t["home"] = t.team_home_away == "home"
    t["off"] = t.team_score / ((t.poss + t.opp_poss) / 2) * 100
    return t


def ratings(t, day):
    """{team: (offense, defense)} per 100 possessions vs. average, opponent-adjusted, from games before `day` only.
    Higher defense = allows more. None if there's too little history."""
    d = t[(t.game_date < day) & (t.game_date >= day - pd.Timedelta(days=WINDOW))]
    if len(d) < 300:
        return None
    teams = sorted(set(d.team) | set(d.opp)); ix = {x: i for i, x in enumerate(teams)}; n = len(teams); r = np.arange(len(d))
    X = np.zeros((len(d), 2 * n + 2))
    X[r, d.team.map(ix).to_numpy()] = 1; X[r, n + d.opp.map(ix).to_numpy()] = 1
    X[:, -2] = np.where(d.home, .5, -.5); X[:, -1] = 1
    w = .5 ** ((day - d.game_date).dt.days.to_numpy() / HL_DAYS); Xw = X * w[:, None]
    b = np.linalg.solve(X.T @ Xw + np.diag([LAM] * (2 * n) + [.01, 1e-6]), Xw.T @ d.off.to_numpy())
    return {x: (float(b[i]), float(b[n + i])) for x, i in ix.items()}


def league_level(t, day):
    """League points per team-game over the last 110 game days before `day`."""
    d = t[t.game_date < day]; d = d[d.game_date.isin(np.sort(d.game_date.unique())[-110:])]
    return float(d.team_score.sum() / len(d))


def lineup_value(f):
    """Value per 240 minutes of the players in each (game, team): recent minutes x per-minute production.
    p_play, when present, counts players who often sit by how often they play."""
    f = f.assign(v=sum(w * f[f"rate_{s}"] for s, w in VALUE.items())).dropna(subset=["exp_min", "v"])
    mn = f.exp_min * (f.p_play.fillna(1.0) if "p_play" in f else 1.0)
    g = f.assign(mn=mn, mv=mn * f.v).groupby(["game_id", "team", "game_date"], as_index=False)[["mn", "mv"]].sum()
    g["lu"] = g.mv / g.mn * 240
    return g.sort_values("game_date").reset_index(drop=True)


def features(h, a, rt, pace, league):
    """The model's inputs. h / a: dicts with team, lineup (vs. usual), b2b."""
    (oh, dh), (oa, da) = rt[h["team"]], rt[a["team"]]
    side = dict(b2b_home=h["b2b"], b2b_away=a["b2b"])
    return (dict(off=oh - oa, dfn=da - dh, lineup=h["lineup"] - a["lineup"], **side),
            dict(off=oh + oa, dfn=dh + da, pace=pace, league=league, lineup=h["lineup"] + a["lineup"], **side))


def apply(w, x):
    return w["const"] + sum(w[k] * v for k, v in x.items())


def tonight(m, games, f):
    """{game_id: dict(def_margin, def_total, def_msd, def_tsd)} for today's games (margin = home minus away).
    m: the NBA model after add_upcoming; f: its player features, history plus today's pool with p_play and out."""
    t = game_log(m.team_hist); day = pd.to_datetime(games.game_date).min()
    rt = ratings(t, day)
    if rt is None:
        return {}
    today = f.game_id.isin(games.game_id) & f.minutes.isna()
    past = lineup_value(f[f.minutes.notna()].drop(columns=["p_play"], errors="ignore"))
    usual = past.groupby("team").lu.apply(lambda s: s.ewm(halflife=HL_LINEUP).mean().iloc[-1])
    now = lineup_value(f[today & ~f.out.fillna(False).astype(bool)]).set_index(["game_id", "team"]).lu
    up = m.team_hist.set_index(["game_id", "team"]); lg = league_level(t, day)
    out = {}
    for g in games.itertuples():
        side = lambda x: dict(team=x, b2b=float(up.rest.get((g.game_id, x)) == 1), lineup=float(now[(g.game_id, x)] - usual[x]))
        pace = float(up.pace[(g.game_id, g.home)] + up.pace[(g.game_id, g.away)]) / 2
        xm, xt = features(side(g.home), side(g.away), rt, pace, lg)
        out[str(g.game_id)] = dict(def_margin=round(float(apply(W_MARGIN, xm)), 2), def_total=round(float(apply(W_TOTAL, xt)), 2),
                                   def_msd=W_MARGIN["sd"], def_tsd=W_TOTAL["sd"])
    return out
