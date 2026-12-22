"""Shadow NHL expected goals that count team defense: our skaters' projected goals (the live number), how much each team has
been scoring, and how many goals its opponent has been allowing. Tested in tools/nhl_defense_backtest.py; weights frozen
Dec 22, 2026 (fit on 2023-24 -> Dec 21, 2026) so tonight's grades are a clean test. Paper only: live prices don't use it."""
import numpy as np
import pandas as pd

HL, PRIOR = 40, 15          # games: half-life of team form; games of league average mixed in
W = dict(const=-0.0231, base=0.3382, opp_allowed=0.7679, scoring=0.5052, home=0.0491, own_b2b=-0.0562, opp_b2b=0.0263)


# Same idea plus 5-on-5 shot quality (nhl/xg_form.py, built from MoneyPuck.com data): shadow `nhl_xg`, tools/nhl_xg_backtest.py.
W_XG = dict(const=-0.0393, base=0.2850, opp_allowed=0.3781, scoring=0.2940, home=0.0494, own_b2b=-0.0641, opp_b2b=0.0290,
            created=0.5490, opp_xg_allowed=0.8830)


def team_form(sk):
    """sk: skater box scores, only games already played. -> (league goals per team-game, {team: (log scoring, log allowed, last date)})."""
    t = sk.groupby(["season", "game_id", "date", "team", "opp"], as_index=False).goals.sum().sort_values(["date", "game_id", "team"])
    t = t.merge(t[["game_id", "team", "goals"]].rename(columns={"team": "opp", "goals": "ga"}), on=["game_id", "opp"])
    t = t.sort_values(["date", "game_id", "team"]).reset_index(drop=True)
    before = t.goals.shift(2)
    lg = before.groupby(t.season).transform(lambda x: x.expanding(60).mean()).fillna(before.expanding(60).mean()).fillna(t.goals.mean())
    t["f"], t["a"] = t.goals / lg, t.ga / lg
    form = {}
    for team, d in t.groupby("team"):
        w = 0.5 ** (np.arange(len(d))[::-1] / HL)
        form[team] = tuple(float(np.log(((d[c] * w).sum() + PRIOR) / (w.sum() + PRIOR))) for c in ("f", "a")) + (d.date.iloc[-1],)
    now = t[t.season == t.season.iloc[-1]]
    return float((now if len(now) >= 60 else t).goals.mean()), form


def expected(day, home, away, mu_h, mu_a, lg, form, xg=None):
    """-> (home, away) expected goals counting defense, from the live model's expected goals. xg: {team: [created, allowed]}."""
    W = W_XG if xg else globals()["W"]
    tired = {t: (pd.Timestamp(day) - form[t][2]).days == 1 for t in (home, away)}
    out = []
    for team, opp, mu, at_home in ((home, away, mu_h, 1), (away, home, mu_a, 0)):
        out.append(lg * np.exp(W["const"] + W["base"] * np.log(max(mu, 1.0) / lg) + W["opp_allowed"] * form[opp][1] + W["scoring"] * form[team][0]
                               + W["home"] * at_home + W["own_b2b"] * tired[team] + W["opp_b2b"] * tired[opp]
                               + (W["created"] * xg[team][0] + W["opp_xg_allowed"] * xg[opp][1] if xg else 0)))
    return round(float(out[0]), 3), round(float(out[1]), 3)
