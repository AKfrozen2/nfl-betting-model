"""Daily NHL projections: tonight's games -> data/nhl/{date}_projections.csv + {date}_dist.json.gz + reports/nhl_today.md

    python nhl/daily.py [YYYY-MM-DD]        (Mountain date; default today)

Needs the NHL API (GitHub Actions can reach it; the dev workspace can't) and box scores topped up by nhl/fetch.py.

Skaters: the players who dressed in their team's last game, minus anyone listed out, plus fill-ins (nhl/injuries.py). Each gets one "next game" row
appended to the history, so the model projects it exactly like the backtest did (only earlier games are used).
Goalies: the NHL doesn't name starters before the game. Every goalie with a recent start gets a saves projection
*if he starts* (Underdog voids a saves prop when its goalie doesn't play), plus a start chance from his recent
workload and back-to-backs (right ~68% of the time; 79% when it's 75-90% sure). When you log a saves line, the
goalie Underdog lists is treated as the starter.
"""
import gzip, json, os, sys, urllib.request
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
import shadow  # noqa: E402
import defense  # noqa: E402
import injuries  # noqa: E402
from model import NHL, SK_STATS, back_to_back  # noqa: E402

API = "https://api-web.nhle.com/v1/"
OUT = "data/nhl"
N_SIMS = 20000
TOP_SKATERS = 8         # per team in the report (everyone is still projected and priceable)
SHOTS_K = 24.0          # negative binomial size for shots faced (matches the ~7-save miss in the backtest)
RNG = np.random.default_rng(7)


def get(path):
    with urllib.request.urlopen(urllib.request.Request(API + path, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
        return json.loads(r.read())


def mt_today():
    return (datetime.now(timezone.utc) - timedelta(hours=7)).date().isoformat()


def schedule(day):
    """-> list of dict(game_id, home, away, start_utc) for games on that (Eastern) date."""
    sch = get(f"schedule/{day}")
    games = [g for w in sch.get("gameWeek", []) if w.get("date") == day for g in w.get("games", [])]
    return [dict(game_id=g["id"], home=g["homeTeam"]["abbrev"], away=g["awayTeam"]["abbrev"], start_utc=g["startTimeUTC"])
            for g in games if g.get("gameType") == 2]


def roster(team):
    r = get(f"roster/{team}/current")
    out = {}
    for grp in ("forwards", "defensemen", "goalies"):
        for p in r.get(grp, []):
            out[p["id"]] = dict(name=f"{p['firstName']['default']} {p['lastName']['default']}", pos=p["positionCode"])
    return out


def _counts(x):
    v, c = np.unique(np.asarray(x).round().astype(int), return_counts=True)
    return [v.tolist(), c.tolist()]


# ---------- goalies: who starts ----------

START_X = ["s5", "s20", "last", "last2", "b2b", "last_b2b"]


def start_features(starts, team, day, pid):
    """starts: past starters (team, date, player_id) sorted by date. Features for 'pid starts for team on day'."""
    g = starts[starts.team == team]
    h20, h5 = g.player_id.tail(20), g.player_id.tail(5)
    last = g.iloc[-1] if len(g) else None
    b2b = int(last is not None and (pd.Timestamp(day) - last.date).days == 1)
    is_last = int(last is not None and last.player_id == pid)
    return dict(s5=(h5 == pid).mean() if len(h5) else 0, s20=(h20 == pid).mean() if len(h20) else 0, last=is_last,
                last2=int(len(g) >= 2 and (g.player_id.tail(2) == pid).all()), b2b=b2b, last_b2b=is_last * b2b)


def fit_start_model(starts):
    """Logistic start model on past games (all goalies who started for the team in its previous 20)."""
    from sklearn.linear_model import LogisticRegression
    rows = []
    for team, g in starts.groupby("team"):
        g = g.reset_index(drop=True)
        for i in range(20, len(g)):
            for pid in set(g.player_id[i - 20:i]):
                f = start_features(g.iloc[:i], team, g.date[i], pid)
                rows.append(dict(f, y=int(g.player_id[i] == pid)))
    d = pd.DataFrame(rows)
    return LogisticRegression(max_iter=1000).fit(d[START_X], d.y)


# ---------- main ----------

def main(day=None):
    day = day or mt_today()
    games = schedule(day)
    if not games:
        print(f"{day}: no NHL games"); return
    m = NHL().load()
    sk, go = m.sk, m.go
    rows, grows = [], []
    rosters = {}
    inj, ovr, notes, holes = injuries.espn(), injuries.overrides(day), [], {}
    for g in games:
        for team, opp, home in ((g["home"], g["away"], 1), (g["away"], g["home"], 0)):
            ros = rosters.setdefault(team, roster(team))
            past = sk[sk.team == team]
            if past.empty:
                continue
            ids, why, holes[(g["game_id"], team)] = injuries.lineup(past, ros, team, day, inj, ovr)
            notes += why
            dressed = past[past.player_id.isin(ids)].drop_duplicates("player_id", keep="last")
            for _, p in dressed.iterrows():
                rows.append(dict(game_id=g["game_id"], date=pd.Timestamp(day), team=team, opp=opp, home=home,
                                 player_id=p.player_id, name=ros[p.player_id]["name"], pos=p.pos, toi=0, goals=0, assists=0, points=0, sog=0,
                                 season=p.season, pg=p.pg))
            gl = go[(go.team == team) & (go.starter == 1)]
            pool = set(gl.player_id.tail(20)) & set(ros)
            healthy = {p for p in pool if not injuries.is_out(ros[p]["name"], "G", team, inj, ovr)}
            notes += [f"{ros[p]['name']} ({team}, goalie) out" for p in pool - healthy] if healthy else []
            for pid in healthy or pool:
                last = gl[gl.player_id == pid].iloc[-1]
                grows.append(dict(game_id=g["game_id"], date=pd.Timestamp(day), team=team, opp=opp, home=home,
                                  player_id=pid, name=ros[pid]["name"], starter=1, toi=0, shots_against=0, saves=0, season=last.season))
    m.sk = pd.concat([sk, pd.DataFrame(rows)], ignore_index=True)
    m.go = pd.concat([go, pd.DataFrame(grows)], ignore_index=True)
    today_ids = {g["game_id"] for g in games}
    f = m.features()
    f = f[f.game_id.isin(today_ids)].copy()
    gf = m.goalie_features()
    gf = gf[gf.game_id.isin(today_ids)].copy()

    # start chances, normalised within each team
    starts = go[go.starter == 1][["team", "date", "player_id"]].sort_values("date").reset_index(drop=True)
    sm = fit_start_model(starts)
    gf["p_start_raw"] = [sm.predict_proba(pd.DataFrame([start_features(starts, r.team, day, r.player_id)])[START_X])[0, 1]
                         for r in gf.itertuples()]
    gf["p_start"] = gf.p_start_raw / gf.groupby("team").p_start_raw.transform("sum")

    # distributions
    players = {}
    for r in f.itertuples():
        st = {}
        n = m.c["NB_K"]["sog"]
        st["sog"] = _counts(RNG.negative_binomial(n, n / (n + r.mu_sog), N_SIMS))
        for s in ("goals", "assists", "points"):
            st[s] = _counts(RNG.poisson(getattr(r, f"mu_{s}"), N_SIMS))
        players[str(int(r.player_id))] = dict(name=r.name, team=r.team, pos=r.pos, game=_label(games, r.game_id), stats=st)
    for r in gf.itertuples():
        shots = RNG.negative_binomial(SHOTS_K, SHOTS_K / (SHOTS_K + r.exp_shots), N_SIMS)
        saves = RNG.binomial(shots, r.sv_rate)
        players[str(int(r.player_id))] = dict(name=r.name, team=r.team, pos="G", game=_label(games, r.game_id),
                                              p_start=round(float(r.p_start), 3), stats=dict(saves=_counts(saves)))

    # games: team goals ~ Poisson(sum of its skaters' expected goals); regulation ties go to OT (+1 to a coin-flip side)
    gd = {}
    for g in games:
        mu_h = f[(f.game_id == g["game_id"]) & (f.team == g["home"])].mu_goals.sum()
        mu_a = f[(f.game_id == g["game_id"]) & (f.team == g["away"])].mu_goals.sum()
        spare = lambda t: sum(n * injuries.SPARE_GOALS[p] for p, n in holes.get((g["game_id"], t), {}).items())
        mu_h, mu_a = mu_h + spare(g["home"]), mu_a + spare(g["away"])
        k = shadow.empty_net_scale(mu_h, mu_a)            # the late goals added below are already in the averages
        h, a = RNG.poisson(mu_h * k, N_SIMS), RNG.poisson(mu_a * k, N_SIMS)
        tie, late = h == a, RNG.random(N_SIMS) < shadow.EMPTY_NET
        up_h, up_a = late & (h - a == 1), late & (a - h == 1)
        h, a = h + up_h, a + up_a
        home_ot = RNG.random(N_SIMS) < 0.52
        h = h + (tie & home_ot); a = a + (tie & ~home_ot)
        gd[str(g["game_id"])] = dict(home=g["home"], away=g["away"], start=g["start_utc"], margin=_counts(h - a),
                                     total=_counts(h + a), proj_home=round(float(mu_h), 2), proj_away=round(float(mu_a), 2))

    try:                                  # shadow: expected goals counting team defense (nhl/defense.py), for game lines only
        lg, form = defense.team_form(sk)
        for x in gd.values():
            x["def_home"], x["def_away"] = defense.expected(day, x["home"], x["away"], x["proj_home"], x["proj_away"], lg, form)
    except Exception as e:
        print(f"::warning::NHL team-defense shadow skipped: {e}")
    try:                                  # shadow: the same plus 5-on-5 shot quality (ratings refreshed each morning)
        x = json.load(open(f"{OUT}/xg_form.json"))
        if (pd.Timestamp(day) - pd.Timestamp(x["made"])).days in (0, 1):
            for g in gd.values():
                g["xg_home"], g["xg_away"] = defense.expected(day, g["home"], g["away"], g["proj_home"], g["proj_away"], lg, form, x["teams"])
        else:
            print(f"::warning::NHL shot-quality ratings are from {x['made']}; nhl_xg shadow skipped")
    except Exception as e:
        print(f"::warning::NHL shot-quality shadow skipped: {e}")

    os.makedirs(OUT, exist_ok=True)
    proj = pd.concat([
        f.assign(p_start="")[["game_id", "team", "opp", "player_id", "name", "pos", "exp_toi"] + [f"mu_{s}" for s in SK_STATS]],
        gf.rename(columns={"exp_shots": "mu_shots", "mu_saves": "mu_saves"})[["game_id", "team", "opp", "player_id", "name",
                                                                              "p_start", "mu_shots", "sv_rate", "mu_saves"]].assign(pos="G"),
    ], ignore_index=True).round(3)
    proj.to_csv(f"{OUT}/{day}_projections.csv", index=False)
    dist = f"{OUT}/{day}_dist.json.gz"
    with gzip.open(dist, "wt") as fh:
        json.dump(dict(sport="nhl", date=day, season=int(f.season.max()), n_sims=N_SIMS, players=players, games=gd), fh, separators=(",", ":"))
    json.dump(dict(sport="nhl", date=day, dist=dist), open(f"{OUT}/current.json", "w"))
    b2b = back_to_back(m.sk)
    report(day, games, f, gf, gd, {t for (gid, t), tired in b2b.items() if tired and gid in today_ids}, notes)


def _label(games, gid):
    g = next(x for x in games if x["game_id"] == gid)
    return f"{g['away']} @ {g['home']}"


def report(day, games, f, gf, gd, tired=(), notes=()):
    md = [f"# NHL {pd.Timestamp(day):%a %b %-d} projections", "_Expected per player: shots on goal · points · assists · chance to score · ice time. Top 8 skaters per team; "
          "everyone is priceable. Goalie saves are *if he starts*; start % is the model's guess (the NHL doesn't name starters "
          "early; Underdog's saves line usually shows who)._", ""]
    if notes:
        md += ["**Lineup changes since each team's last game** · " + " · ".join(notes), ""]
    for g in sorted(games, key=lambda x: x["start_utc"]):
        G = gd[str(g["game_id"])]
        h, a = G["proj_home"], G["proj_away"]
        t = pd.Timestamp(g["start_utc"]).tz_convert("America/Denver")
        md += [f"## {g['away']} @ {g['home']} · {t:%-I:%M%p} MT" + (f" · 😴 played last night: {', '.join(x for x in (g['away'], g['home']) if x in tired)}" if {g["away"], g["home"]} & set(tired) else ""),
               f"**{g['away']} {a:.1f} – {h:.1f} {g['home']}** · total {a + h:.1f}  "]
        for team in (g["away"], g["home"]):
            md.append(f"**{team}**  ")
            gs = gf[(gf.game_id == g["game_id"]) & (gf.team == team)].sort_values("p_start", ascending=False)
            md += [f"G **{r.name}** · {r.mu_saves:.0f} saves if he starts · {r.p_start:.0%} start chance  " for r in gs.itertuples()]
            top = f[(f.game_id == g["game_id"]) & (f.team == team)].sort_values("mu_points", ascending=False).head(TOP_SKATERS)
            md += [f"{r.pos} **{r.name}** · {r.mu_sog:.1f} SOG · {r.mu_points:.2f} pts · {r.mu_assists:.2f} ast · "
                   f"goal {1 - np.exp(-r.mu_goals):.0%} · {r.exp_toi:.0f} min  " for r in top.itertuples()]
        md.append("")
    md.append("_Tracking only until graded results show an edge. Reply with Underdog lines to price and log them._")
    os.makedirs("reports", exist_ok=True)
    open("reports/nhl_today.md", "w").write("\n".join(md) + "\n")
    print("\n".join(md[:20]))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
