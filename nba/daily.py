"""Daily NBA projections -> reports/nba_today.md (phone-friendly) + data/nba/<date>_dist.json.gz (for the line bot).

    python nba/daily.py              # today's games (Mountain time)
    python nba/daily.py 2026-11-25   # a specific date

Injuries come from ESPN's public injury list (reachable from GitHub Actions). If it can't be fetched, the run
still works but flags that injuries weren't applied.
"""
import csv, gzip, json, os, sys, urllib.request
import numpy as np, pandas as pd

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from injury_text import describe, with_injury
from pricing import shortest_range
import team_defense, minutes_shadow
from nba_model import NBA, STATS, COMBOS, ATTEMPTS

MT = "America/Denver"
SHOW = ["points", "rebounds", "assists", "threes", "pra"]
N_SIMS = 20000
SIM_SEED = 7                    # fixed so re-runs with the same inputs give the same distributions

ESPN_INJURIES_URL = "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/injuries"
OUT_STATUSES = ("out", "suspension", "suspended")

# Rotation = played ROTATION_MIN_GAMES of the team's last ROTATION_LOOKBACK games, OR a regular (REGULAR_MPG+ this
# season) back from injury and not ruled out. Deep-bench players would otherwise dilute everyone's minutes.
ROTATION_LOOKBACK = 10
ROTATION_MIN_GAMES = 5
REGULAR_MPG = 24
P_PLAY_RETURNING = 0.8          # a regular with no recent games: assume he usually plays when not ruled out
NEWS_MIN_MPG = 15               # day-to-day players worth an alert
NEWS_KEEP_DAYS = 3

# Teammates of an Out player absorb his minutes/usage. The model's even redistribution under-gives it: replaying every
# game of 2024-25 (fit) and 2025-26 (check), teammates' PRA error was lowest with 1.25x the model's bump, for fresh
# and ongoing absences alike (e.g. 40+ min out, 2025-26: bias -3.2 -> -2.2 PRA, MAE 7.87 -> 7.79).
OUT_ABSORB = 1.25
# Live minutes check (13 slates, Nov 24 - Dec 7): rotation players (18+ projected min) played ~6% fewer minutes than
# projected (starters 35.7 -> 33.1) while per-minute production matched, so medians ran high (PTS/PRA actuals over the
# median only 43-45%). Fit on Nov 24-Dec 1, checked on Dec 2-7: x0.95 re-centers PRA 44% -> 51%, PTS 43% -> 47%.
LIVE_MIN_CAL, LIVE_MIN_CAL_FROM = 0.96, 18
# Blowouts: starters on big favorites sit late. History 2024-27 (walk-forward) and the live slates both show favorites'
# rotation players losing ~0.25% of minutes per point of projected margin (margin = team's summed projected points minus
# the opponent's). Live check (fit Nov 24-Dec 3, test Dec 4-7): big-favorite players over the median 41% -> 44%, overall
# 48.6% -> 49.1%, 90% range 88.4% -> 88.9%, vs the flat 0.95 cut.
LIVE_MIN_FAV_PER_PT = 0.0025

MAX_MIN = 42                    # same cap the minutes model uses
MIN_PROJ_MIN = 8                # below this, a player's line is mostly noise (and rarely offered)
REPORT_MIN_MIN = 18             # the phone report lists rotation players only
DISPERSION_SEASONS = 2          # spread is fitted on this many past seasons plus the current one
DISPERSION_MIN_GAMES = 3        # player-games used for the fit need this much history

PROJ_COLUMNS = ["game_id", "pid", "name", "team", "opp", "pos", "status", "injury", "rest", "opp_rest", "proj_min"]
QUANTILE_STATS = SHOW + ["pr", "pa", "ra"]   # saved so tomorrow's grading can check ranges/medians


# ---------- injuries

def _athlete_id(ath):
    """ESPN sometimes omits athlete.id; the profile link carries it."""
    aid = str(ath.get("id") or "")
    if aid:
        return aid
    for link in ath.get("links", []):
        href = link.get("href", "")
        if "/id/" in href:
            aid = href.split("/id/")[1].split("/")[0]
    return aid


INJURY = {}     # {espn_athlete_id: 'hamstring strain'}, filled with the injury list


def espn_injuries():
    """{espn_athlete_id: status} with status like 'Out' / 'Day-To-Day'. Returns None if unreachable."""
    try:
        req = urllib.request.Request(ESPN_INJURIES_URL, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.loads(r.read())
    except Exception as e:      # any network/parse failure: run without injuries rather than not at all
        print("injury list unavailable:", e); return None
    out = {}
    INJURY.clear()
    for team in data.get("injuries", []):
        for inj in team.get("injuries", []):
            aid = _athlete_id(inj.get("athlete", {}) or {})
            if aid:
                out[aid] = inj.get("status", "")
                INJURY[aid] = describe(inj)
    print(f"injury list: {len(out)} players")
    return out


def overrides(day, path="data/overrides_nba.csv"):
    """{(team, player lower-case): out/in} for news ESPN's list shows only as Day-To-Day (doubtful, late scratches).
    Same format as data/overrides_nhl.csv: date,team,player,status. status "traded" = see trades()."""
    if not os.path.exists(path):
        return {}
    return {(r["team"], r["player"].strip().lower()): r["status"].strip().lower()
            for r in csv.DictReader(open(path)) if r["date"] == str(day)}


def trades(day, path="data/overrides_nba.csv"):
    """[(date, new team, player lower-case)] from "traded" rows dated up to today: a player whose first game for his new
    team is still to come, so the box scores don't show the move yet."""
    if not os.path.exists(path):
        return []
    return [(r["date"], r["team"], r["player"].strip().lower()) for r in csv.DictReader(open(path))
            if r["status"].strip().lower() == "traded" and r["date"] <= str(day)]


def move_traded(box, cur, share, moves):
    """Apply trades() to current_teams' answer, until a box score on or after the trade row's date takes over."""
    cur, share = cur.copy(), dict(share)
    for date, team, name in moves:
        mine = box[box.name.str.lower() == name].sort_values("game_date")
        if mine.empty:
            print(f"::warning::trade override: no box score for {name}"); continue
        if pd.to_datetime(mine.game_date.iloc[-1]) >= pd.Timestamp(date):
            continue
        pid = mine.pid.iloc[-1]; last = mine.tail(ROTATION_LOOKBACK)
        cur[pid] = team; share[pid] = float((last.minutes.fillna(0) > 0).mean())
    return cur, share


def replay_injuries(m, day):
    """Stand-in for the injury list when replaying a past date: players who missed THAT game for a non-coaching reason."""
    dd = m.pb_all[(pd.to_datetime(m.pb_all.game_date).dt.date == day) & (m.pb_all.minutes.fillna(0) == 0)]
    dd = dd[~dd.reason.fillna("").str.upper().str.contains("COACH")]
    return {str(x): "Out" for x in dd.pid}


NEWS = []   # (kind, line) for rotation players ruled out / day-to-day, filled by player_pool


def news_alert(day):
    """Write /tmp/nba_news.md only for injury news not already alerted today (runs can repeat through the day)."""
    path = "data/nba/news_seen.json"
    seen = json.load(open(path)) if os.path.exists(path) else {}
    key = str(day)
    oldest_kept = str(pd.Timestamp(day) - pd.Timedelta(days=NEWS_KEEP_DAYS))[:10]
    seen = {k: v for k, v in seen.items() if k >= oldest_kept}
    new = [(k, x) for k, x in NEWS if f"{k}|{x}" not in seen.get(key, [])]
    if not new:
        print("no new injury news"); return
    seen[key] = seen.get(key, []) + [f"{k}|{x}" for k, x in new]
    json.dump(seen, open(path, "w"), indent=1)
    now = pd.Timestamp.now(tz=MT)
    first = len(seen[key]) == len(new)
    md = [f"# 🏀 {'Injury report' if first else 'Injury update'} · {now:%a %-I:%M%p} MT", ""]
    outs = [x for k, x in new if k == "out"]; dtd = [x for k, x in new if k == "dtd"]
    if outs: md += ["## Out (removed from projections)"] + [f"- {x}" for x in outs] + [""]
    if dtd: md += ["## Day-to-day (still projected, check before tip)"] + [f"- {x}" for x in dtd] + [""]
    md.append("_Projections refreshed: teammates pick up the minutes. Lines you log now are priced on the new numbers._")
    open("/tmp/nba_news.md", "w").write("\n".join(md) + "\n")


# ---------- who plays

def todays_games(m, day, replay=False):
    s = m.sch.copy()
    s["t"] = pd.to_datetime(s.game_date_time, utc=True).dt.tz_convert(MT)
    g = s[(s.t.dt.date == day) & ((s.status_type_completed != True) | replay)]
    return g.rename(columns={"home_abbreviation": "home", "away_abbreviation": "away"})[["game_id", "game_date", "t", "home", "away"]]


def team_rotation(tp):
    """-> (team's last games, games played in them per pid, season minutes per pid, latest row per rotation player)."""
    last = tp.game_id.drop_duplicates().tail(ROTATION_LOOKBACK)
    games_played = tp[tp.game_id.isin(last)].groupby("pid").size()
    season_min = tp.groupby("pid").minutes.mean()
    keep = set(games_played[games_played >= ROTATION_MIN_GAMES].index) | set(season_min[season_min >= REGULAR_MPG].index)
    return last, games_played, season_min, tp[tp.pid.isin(keep)].drop_duplicates("pid", keep="last")


def current_teams(m, pb, games):
    """-> ({pid: team in his latest box score}, {pid: share of his last games he played} for recently traded players).
    Box scores list the whole bench, so a traded player counts as moved from his first night there, even without playing."""
    box = getattr(m, "pb_all", m.pb)
    box = box[(box.season == m.season) & (box.game_date < pd.to_datetime(games.game_date).min())].sort_values("game_date")
    cur = box.groupby("pid").team.last()
    share = {}
    for pid in box.groupby("pid").team.nunique().loc[lambda n: n > 1].index:
        mine = box[box.pid == pid].tail(ROTATION_LOOKBACK)
        if mine.team.nunique() > 1:
            share[pid] = float((mine.minutes.fillna(0) > 0).mean())
    return cur, share


def apply_trades(pb, team, recent, season_min, cur, new_share):
    """Drop players now on another team; add new arrivals who were in a rotation, counting their old team's games too."""
    for r in recent[recent.pid.map(cur) != team].itertuples():
        print(f"traded: dropping {r.name} from {team} (now {cur.get(r.pid)})")
    recent = recent[recent.pid.map(cur) == team]
    add = [p for p, sh in new_share.items() if cur.get(p) == team]
    mpg = pb[pb.pid.isin(add)].groupby("pid").minutes.mean()
    season_min = pd.concat([season_min.drop(mpg.index, errors="ignore"), mpg])
    add = [p for p in mpg.index if p not in set(recent.pid)
           and (new_share[p] * ROTATION_LOOKBACK >= ROTATION_MIN_GAMES or mpg[p] >= REGULAR_MPG)]
    new = pb[pb.pid.isin(add)].drop_duplicates("pid", keep="last")
    for r in new.itertuples():
        print(f"traded: adding {r.name} to {team}")
    return pd.concat([recent, new]), season_min


def player_pool(m, games, inj, ovr=None, moves=()):
    """Players who've played for each team recently. Those ruled Out stay in (out=True): projecting the team with
    and without them measures what their teammates absorb (see absorb_absences)."""
    pb = m.pb[m.pb.season == m.season].sort_values("game_date")
    cur, new_share = current_teams(m, pb, games)
    cur, new_share = move_traded(getattr(m, "pb_all", m.pb).loc[lambda d: d.season == m.season], cur, new_share, moves)
    rows = []
    for g in games.itertuples():
        for team in (g.home, g.away):
            last, games_played, season_min, recent = team_rotation(pb[pb.team == team])
            recent, season_min = apply_trades(pb, team, recent, season_min, cur, new_share)
            for r in recent.itertuples():
                status = (inj or {}).get(str(r.pid), "")
                status = {"out": "Out", "in": ""}.get((ovr or {}).get((team, r.name.lower())), status)
                hurt = INJURY.get(str(r.pid), "")
                mpg = season_min.get(r.pid, 0)
                out = status.lower() in OUT_STATUSES
                if out:
                    NEWS.append(("out", f"{r.name} ({team}) — {with_injury(status, hurt)} · {mpg:.0f} min/g"))
                elif status and mpg >= NEWS_MIN_MPG:
                    NEWS.append(("dtd", f"{r.name} ({team}) — {with_injury(status, hurt)} · {mpg:.0f} min/g"))
                p_play = new_share[r.pid] if r.pid in new_share else min(games_played.get(r.pid, 0) / max(len(last), 1), 1.0) if r.pid in games_played else P_PLAY_RETURNING
                rows.append(dict(game_id=g.game_id, game_date=pd.Timestamp(g.game_date), season=m.season, pid=r.pid, name=r.name,
                                 team=team, pos=r.pos, status=status, injury=hurt, tip=g.t, p_play=p_play, out=out))
    return pd.DataFrame(rows)


# ---------- projections and distributions

def _with_combos(df):
    for c, parts in COMBOS.items():
        if all(p in df for p in parts): df[c] = sum(df[p] for p in parts)
    return df


# Shadow only (never shown, never in the live numbers): defense vs. position. How much of a defense's past gap vs. our
# projections carries over to its next opponent, 2023-24 -> Dec 2026 (tools/nba_dvp_backtest.py). Every other
# position/stat pair was too weak to use.
DVP_GROUP = dict(PG="G", SG="G", G="G", SF="F", PF="F", F="F", C="C")
DVP_CARRY = {("G", "assists"): 0.56, ("C", "points"): 0.44, ("C", "pra"): 0.43}
DVP_SHRINK, DVP_MIN_GAMES = 8, 10


def dvp_factors(hist_proj):
    """{(defense, group, stat): multiplier} from this season's games: actual / projected allowed, shrunk, then damped."""
    h = hist_proj[hist_proj.proj_min >= 18].assign(g=lambda d: d.pos.map(DVP_GROUP))
    out = {}
    for (g, s), carry in DVP_CARRY.items():
        d = h[(h.g == g) & h[f"mu_{s}"].notna()]
        act = d[s] if s in d else sum(d[x] for x in COMBOS[s])
        d = d.assign(a=act.astype(float), mu=d[f"mu_{s}"].astype(float) * act.sum() / d[f"mu_{s}"].sum())
        t = d.groupby("opp").agg(a=("a", "sum"), mu=("mu", "sum"), n=("game_id", "nunique"))
        avg = t.mu.sum() / t.n.sum()
        ratio = (t.a + DVP_SHRINK * avg) / (t.mu + DVP_SHRINK * avg)
        out.update({(o, g, s): 1 + carry * (r - 1) for o, r in ratio[t.n >= DVP_MIN_GAMES].items()})
    return out


def project(m, games, pool):
    """Mean projections for today's available players; the stat spreads are refitted on recent seasons first."""
    q = pool.drop(columns=["status", "injury", "tip", "p_play", "out"]).assign(starter=np.nan, minutes=np.nan)
    f = m.features(q)
    hist = f[f.minutes.notna() & f.exp_min.notna() & (f.m_one >= DISPERSION_MIN_GAMES)]
    hp = _with_combos(m.project(hist[hist.season >= m.season - DISPERSION_SEASONS]))
    m.fit_dispersion(hp)
    try:
        m.dvp = dvp_factors(hp[hp.season == m.season])
    except Exception as e:                  # a shadow must never stop the projections
        print(f"dvp shadow skipped: {e}"); m.dvp = {}
    try:                                    # shadow: game margins/totals counting team defense, for game lines only
        info = pool[["game_id", "pid", "p_play", "out"]]
        m.def_games = team_defense.tonight(m, games, f.merge(info, on=["game_id", "pid"], how="left"))
    except Exception as e:
        print(f"::warning::NBA team-defense shadow skipped: {e!r}"); m.def_games = {}
    f = f[f.minutes.isna() & f.game_id.isin(games.game_id)]
    f = f.merge(pool[["game_id", "pid", "status", "injury", "tip", "p_play", "out"]], on=["game_id", "pid"], how="left")
    pr = live_minutes_cal(absorb_absences(m, f))
    # each player's random draws follow row order, so fix the order (it would otherwise shift with who's out)
    pr = pr.sort_values(["game_id", "team", "pid"], kind="stable")
    return pr[pr.proj_min >= MIN_PROJ_MIN].copy()


def live_minutes_cal(pr):
    """Trim rotation players' minutes (and everything they produce): LIVE_MIN_CAL, plus more on big favorites."""
    rot = (pr.proj_min >= LIVE_MIN_CAL_FROM).to_numpy()
    fav = projected_margin(pr).clip(lower=0).fillna(0).to_numpy()
    fac = np.where(rot, LIVE_MIN_CAL - LIVE_MIN_FAV_PER_PT * fav, 1.0)
    cols = ["proj_min"] + [c for c in pr.columns if c.startswith("mu_")]
    pr[cols] = pr[cols].mul(fac, axis=0)
    return pr


def projected_margin(pr):
    """Each player's team's projected margin: summed player points for his team minus the opponent's."""
    if "opp" not in pr or "mu_points" not in pr:
        return pd.Series(0.0, index=pr.index)
    tot = pr.groupby("team").mu_points.sum()
    return pr.team.map(tot) - pr.opp.map(tot)


def absorb_absences(m, f):
    """Project the available players, scaling what they gain from Out teammates by OUT_ABSORB:
    available + (OUT_ABSORB - 1) x (available - as if nobody were out). At OUT_ABSORB = 1 this is the plain projection."""
    out = f.out.fillna(False).astype(bool)
    avail = m.project(f[~out])
    if OUT_ABSORB == 1 or not out.any():
        return avail
    key = ["game_id", "pid"]
    cols = ["proj_min"] + [c for c in avail.columns if c.startswith("mu_")]
    full = m.project(f)[key + cols].set_index(key).loc[avail.set_index(key).index]
    now, base = avail[cols].to_numpy(float), full[cols].to_numpy(float)
    avail[cols] = np.clip(now + (OUT_ABSORB - 1) * (now - base), 0, None)
    avail["proj_min"] = avail.proj_min.clip(upper=MAX_MIN)
    return avail


def _histogram(a):
    """Simulated values -> [values, counts], the compact form the line bot prices from."""
    return [x.tolist() for x in np.unique(a, return_counts=True)]


# Team scores -> margin / total. Fit 2022-23..2024-25 on the model's projected team points, checked on 2025-26 (1,577
# games held out): winner right 66%, margin off by 11.7 pts on average. It doesn't know who sits beyond the props pool,
# so the line bot treats NBA game lines as TRACKING ONLY until logged lines show it can compete.
GAME = dict(m_slope=0.89, hca=2.16, b2b_home=-3.06, b2b_away=2.70, m_sd=14.9, t_slope=0.77, t_int=52.68, t_sd=19.6)


def game_dists(pr, games, rng, n=N_SIMS):
    out = {}
    for g in games.itertuples():
        t = pr[pr.game_id == g.game_id].drop_duplicates("team").set_index("team")
        if g.home not in t.index or g.away not in t.index or "team_mu_points" not in t:
            continue
        mh, ma = float(t.at[g.home, "team_mu_points"]), float(t.at[g.away, "team_mu_points"])
        b2b = lambda tm: float(t.at[tm, "rest"] == 1) if "rest" in t else 0.0
        mu_m = GAME["m_slope"] * (mh - ma) + GAME["hca"] + GAME["b2b_home"] * b2b(g.home) + GAME["b2b_away"] * b2b(g.away)
        mu_t = GAME["t_slope"] * (mh + ma) + GAME["t_int"]
        mar = np.round(rng.normal(mu_m, GAME["m_sd"], n))
        mar[mar == 0] = rng.choice([-1, 1], (mar == 0).sum())          # games can't end tied
        tot = np.round(rng.normal(mu_t, GAME["t_sd"], n))
        out[str(g.game_id)] = dict(home=g.home, away=g.away, margin=_histogram(mar), total=_histogram(tot),
                                   proj_margin=round(mu_m, 1), proj_total=round(mu_t, 1), tip=g.t.isoformat())
    return out


def simulate(m, pr, games, day):
    """Distributions for the line bot (simulated, like the NFL props). Players first, then games, from one seeded stream."""
    rng = np.random.default_rng(SIM_SEED)
    rng_dvp = np.random.default_rng(SIM_SEED + 1)      # its own stream: the live draws stay exactly the same
    rng_min = np.random.default_rng(SIM_SEED + 2)      # same for the minutes shadow
    dist = {"sport": "nba", "date": str(day), "season": m.season, "n_sims": N_SIMS, "players": {}}
    for r in pr.itertuples():
        stats = {s: _histogram(m.sample(getattr(r, f"mu_{s}"), s, N_SIMS, rng)) for s in STATS + list(COMBOS)}
        g = games[games.game_id == r.game_id].iloc[0]
        dist["players"][str(r.pid)] = dict(name=r.name, team=r.team, pos=r.pos, game=f"{g.away} @ {g.home}", stats=stats)
        alt = {}
        for (grp, s) in DVP_CARRY:
            fac = getattr(m, "dvp", {}).get((r.opp, grp, s))
            if fac and DVP_GROUP.get(r.pos) == grp:
                alt[s] = _histogram(m.sample(getattr(r, f"mu_{s}") * fac, s, N_SIMS, rng_dvp))
        if alt:
            dist["players"][str(r.pid)]["dvp"] = alt
        mins = minutes_shadow.means(r.proj_min, {s: getattr(r, f"mu_{s}") for s in minutes_shadow.POWER})
        if mins:
            dist["players"][str(r.pid)]["mins"] = {s: _histogram(m.sample(v, s, N_SIMS, rng_min)) for s, v in mins.items()}
    dist["games"] = game_dists(pr, games, rng)
    for gid, x in getattr(m, "def_games", {}).items():
        if gid in dist["games"]:
            dist["games"][gid].update(x)
    return dist


# ---------- outputs

def save_dist(dist, day):
    path = f"data/nba/{day}_dist.json.gz"
    with gzip.open(path, "wt") as fh: json.dump(dist, fh, separators=(",", ":"))
    json.dump({"sport": "nba", "date": str(day), "dist": path}, open("data/nba/current.json", "w"))


def save_projections(m, pr, day):
    for s in QUANTILE_STATS:
        pr[f"q10_{s}"], pr[f"q50_{s}"], pr[f"q90_{s}"] = m.quantiles(pr[f"mu_{s}"], s)
        pr[f"q05_{s}"], pr[f"q95_{s}"] = m.quantiles(pr[f"mu_{s}"], s, (0.05, 0.95))
    keep = PROJ_COLUMNS + [f"mu_{s}" for s in STATS + list(COMBOS) + list(ATTEMPTS)] + [c for c in pr.columns if c[:4] in ("q05_", "q10_", "q50_", "q90_", "q95_")]
    pr[keep].round(2).to_csv(f"data/nba/{day}_projections.csv", index=False)


def projected_score_line(gp):
    """'**DEN 58%** · PHI 113–116 DEN · total 229' from the simulated game, like the NFL week report. '' if none."""
    if not gp:
        return ""
    mv, mc = gp["margin"]
    p_home = sum(c for v, c in zip(mv, mc) if v > 0) / sum(mc)
    win, pw = (gp["home"], p_home) if p_home >= 0.5 else (gp["away"], 1 - p_home)
    home_pts = (gp["proj_total"] + gp["proj_margin"]) / 2
    away_pts = gp["proj_total"] - home_pts
    return (f"**{win} {pw:.0%}** · {gp['away']} {away_pts:.0f}–{home_pts:.0f} {gp['home']} · total {gp['proj_total']:.0f} "
            f"_(team model: tracking only)_")


def write_report(m, pr, games, day, have_inj, game_proj=None, players=None):
    """players: the simulated distributions; ranges shown are the narrowest that hold 90% of them."""
    def med(r, s): return m.quantiles([getattr(r, f"mu_{s}")], s, qs=(0.5,))[0][0]
    def rng(r, s):
        mid = med(r, s)
        lo, hi = shortest_range(players[str(r.pid)]["stats"][s])
        return f"{mid:.0f} ({lo:.0f}–{hi:.0f})"
    md = [f"# NBA {day:%a %b %-d} projections",
          f"_Median (90% range) · minutes projected from recent games · {'injuries applied (ESPN)' if have_inj else '⚠️ injury list unavailable, check before using'} · (ankle sprain · DTD) = day-to-day, with the injury · 😴 B2B = 2nd night of a back-to-back (starters trimmed, bench bumped)_", ""]
    yday = open("reports/nba_yesterday.md").read().strip() if os.path.exists("reports/nba_yesterday.md") else ""
    if yday: md += ["## Last night", yday, ""]
    md.append("## Top plays at a glance")
    for s, lab in [("points", "Points"), ("rebounds", "Rebounds"), ("assists", "Assists"), ("pra", "PRA")]:
        t = pr.sort_values(f"mu_{s}", ascending=False).head(5)
        md.append(f"**{lab}:** " + " · ".join(f"{r.name} {med(r, s):.0f}" for r in t.itertuples()))
    md.append("")
    for g in games.sort_values("t").itertuples():
        gp = pr[pr.game_id == g.game_id]
        tired = [t for t in (g.away, g.home) if "rest" in gp and (gp[gp.team == t].rest == 1).any()]
        md.append(f"## {g.away} @ {g.home} · {g.t:%-I:%M%p} MT".replace(":00", "") + (f" · 😴 B2B: {', '.join(tired)}" if tired else ""))
        score = projected_score_line((game_proj or {}).get(str(g.game_id)))
        if score:
            md.append(score + "  ")
        for team in (g.away, g.home):
            tp = gp[gp.team == team].sort_values("mu_pra", ascending=False)
            tp = tp[tp.proj_min >= REPORT_MIN_MIN]
            for r in tp.itertuples():
                hurt = r.injury if isinstance(getattr(r, "injury", ""), str) and r.injury else ""
                flag = f" ({hurt + ' · ' if hurt else ''}DTD)" if isinstance(r.status, str) and r.status and r.status.lower() != "active" else ""
                md.append(f"**{r.name}**{flag} {team} · {r.proj_min:.0f} min · PTS {rng(r, 'points')} · REB {rng(r, 'rebounds')} · "
                          f"AST {rng(r, 'assists')} · 3PM {rng(r, 'threes')} · PRA {rng(r, 'pra')}  "
                          + (f"\n  _shots: FGA {r.mu_fga:.0f} · 3PA {r.mu_fg3a:.0f} · FTA {r.mu_fta:.0f}_  " if hasattr(r, "mu_fga") else ""))
        md.append("")
    md.append("**Check & log your lines:** reply to this post, e.g. `Tatum pts 27.5`, `Jokic pra 52.5 1.83x 1.76x`, "
              "or send screenshots. Stats: pts, reb, ast, 3pm, pra, pr, pa, ra, stl, blk, stocks, to.")
    open("reports/nba_today.md", "w").write("\n".join(md) + "\n")
    print("\n".join(md[:40]))


# ---------- run

def load_model(day, replay):
    m = NBA().load()
    if replay:                  # only data from before the replayed date
        cut = pd.Timestamp(day)
        m.pb = m.pb[m.pb.game_date < cut]; m.tb = m.tb[m.tb.game_date < cut]; m._team_features()
    return m


def main(day=None, replay=False):
    """replay=True re-runs a past date using only data from before it (for testing/grading checks; no injuries)."""
    day = pd.Timestamp(day).date() if day else pd.Timestamp.now(tz=MT).date()
    m = load_model(day, replay)
    games = todays_games(m, day, replay)
    os.makedirs("reports", exist_ok=True); os.makedirs("data/nba", exist_ok=True)
    if games.empty:
        open("reports/nba_today.md", "w").write(f"# NBA {day:%a %b %-d}: no games\n"); print("no games"); return
    inj = replay_injuries(m, day) if replay else espn_injuries()
    m.add_upcoming(games)
    pool = player_pool(m, games, inj, {} if replay else overrides(day), [] if replay else trades(day))
    if not replay and inj is not None:
        news_alert(day)
    pr = project(m, games, pool)
    dist = simulate(m, pr, games, day)
    save_dist(dist, day)
    save_projections(m, pr, day)
    write_report(m, pr, games, day, inj is not None, dist.get("games", {}), dist["players"])


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    main(args[0] if args else None, replay="--replay" in sys.argv)
