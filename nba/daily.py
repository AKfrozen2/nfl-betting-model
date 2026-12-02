"""Daily NBA projections -> reports/nba_today.md (phone-friendly) + data/nba/<date>_dist.json.gz (for the line bot).

    python nba/daily.py              # today's games (Mountain time)
    python nba/daily.py 2026-11-25   # a specific date

Injuries come from ESPN's public injury list (reachable from GitHub Actions). If it can't be fetched, the run
still works but flags that injuries weren't applied.
"""
import gzip, json, os, sys, urllib.request
import numpy as np, pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nba_model import NBA, STATS, COMBOS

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
RETURN_RECENT_GAMES = 2         # played in any of the team's last 2 games = in the rotation now (back from injury)...
RETURN_MIN_MINUTES = 15         # ...with real minutes: garbage-time cameos would otherwise take minutes from regulars

# Chance a day-to-day player plays. Measured on 69 morning day-to-day listings, Nov 24 - Dec 1 2026 (41 played, 59%),
# shrunk toward 59% with weight 10 because the groups are small: played the team's last game 28/42, missed it 13/27,
# 2nd night of a back-to-back 2/8. Refit as more mornings are saved.
DTD_STATUS = "day-to-day"
DTD_P_PLAYED_LAST = 0.65
DTD_P_MISSED_LAST = 0.51
DTD_P_B2B_MAX = 0.44
NEWS_MIN_MPG = 15               # day-to-day players worth an alert
NEWS_KEEP_DAYS = 3

MIN_PROJ_MIN = 8                # below this, a player's line is mostly noise (and rarely offered)
REPORT_MIN_MIN = 18             # the phone report lists rotation players only
DISPERSION_SEASONS = 2          # spread is fitted on this many past seasons plus the current one
DISPERSION_MIN_GAMES = 3        # player-games used for the fit need this much history

PROJ_COLUMNS = ["game_id", "pid", "name", "team", "opp", "pos", "status", "p_avail", "rest", "opp_rest", "proj_min"]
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


def espn_injuries():
    """{espn_athlete_id: status} with status like 'Out' / 'Day-To-Day'. Returns None if unreachable."""
    try:
        req = urllib.request.Request(ESPN_INJURIES_URL, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.loads(r.read())
    except Exception as e:      # any network/parse failure: run without injuries rather than not at all
        print("injury list unavailable:", e); return None
    out = {}
    for team in data.get("injuries", []):
        for inj in team.get("injuries", []):
            aid = _athlete_id(inj.get("athlete", {}) or {})
            if aid: out[aid] = inj.get("status", "")
    print(f"injury list: {len(out)} players")
    return out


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
    """-> (team's last games, games played in them per pid, season minutes per pid, latest row per rotation player,
    pids back from injury: in the last RETURN_RECENT_GAMES but not otherwise in the rotation)."""
    last = tp.game_id.drop_duplicates().tail(ROTATION_LOOKBACK)
    games_played = tp[tp.game_id.isin(last)].groupby("pid").size()
    season_min = tp.groupby("pid").minutes.mean()
    keep = set(games_played[games_played >= ROTATION_MIN_GAMES].index) | set(season_min[season_min >= REGULAR_MPG].index)
    recent_min = tp[tp.game_id.isin(last.tail(RETURN_RECENT_GAMES))].groupby("pid").minutes.mean()
    returning = set(recent_min[recent_min >= RETURN_MIN_MINUTES].index) - keep
    return last, games_played, season_min, tp[tp.pid.isin(keep | returning)].drop_duplicates("pid", keep="last"), returning


def p_play_rotation(pid, last, games_played, tp, returning):
    """How often he plays when available: share of the team's last games he played in.
    A player back from injury is judged on the games since his return, not the ones he missed hurt."""
    if pid not in games_played:
        return P_PLAY_RETURNING
    p = min(games_played[pid] / max(len(last), 1), 1.0)
    if pid in returning:
        recent = last.tail(RETURN_RECENT_GAMES)
        p = max(p, tp[tp.game_id.isin(recent) & (tp.pid == pid)].game_id.nunique() / len(recent))
    return p


def p_available(status, played_last, b2b):
    """Chance he plays tonight given his injury status (1.0 when not listed; Out players never reach here)."""
    if status.lower() != DTD_STATUS:
        return 1.0
    p = DTD_P_PLAYED_LAST if played_last else DTD_P_MISSED_LAST
    return min(p, DTD_P_B2B_MAX) if b2b else p


def player_pool(m, games, inj):
    """Players who've played for each team recently, minus those ruled Out."""
    pb = m.pb[m.pb.season == m.season].sort_values("game_date")
    rows = []
    for g in games.itertuples():
        for team in (g.home, g.away):
            tp = pb[pb.team == team]
            last, games_played, season_min, recent, returning = team_rotation(tp)
            in_last_game = set(tp[tp.game_id == last.iloc[-1]].pid) if len(last) else set()
            b2b = len(tp) > 0 and (pd.Timestamp(g.game_date) - pd.Timestamp(tp.game_date.max())).days == 1
            for r in recent.itertuples():
                status = (inj or {}).get(str(r.pid), "")
                mpg = season_min.get(r.pid, 0)
                if status.lower() in OUT_STATUSES:
                    NEWS.append(("out", f"{r.name} ({team}) — {status} · {mpg:.0f} min/g"))
                    continue
                if status and mpg >= NEWS_MIN_MPG:
                    NEWS.append(("dtd", f"{r.name} ({team}) — {status} · {mpg:.0f} min/g"))
                rows.append(dict(game_id=g.game_id, game_date=pd.Timestamp(g.game_date), season=m.season, pid=r.pid, name=r.name,
                                 team=team, pos=r.pos, status=status, tip=g.t,
                                 p_play=p_play_rotation(r.pid, last, games_played, tp, returning),
                                 p_avail=p_available(status, r.pid in in_last_game, b2b)))
    return pd.DataFrame(rows)


# ---------- projections and distributions

def _with_combos(df):
    for c, parts in COMBOS.items():
        if all(p in df for p in parts): df[c] = sum(df[p] for p in parts)
    return df


def project(m, games, pool):
    """Mean projections for today's pool; the stat spreads are refitted on recent seasons first."""
    q = pool.drop(columns=["status", "tip", "p_play", "p_avail"]).assign(starter=np.nan, minutes=np.nan)
    f = m.features(q)
    hist = f[f.minutes.notna() & f.exp_min.notna() & (f.m_one >= DISPERSION_MIN_GAMES)]
    m.fit_dispersion(_with_combos(m.project(hist[hist.season >= m.season - DISPERSION_SEASONS])))
    f = f[f.minutes.isna() & f.game_id.isin(games.game_id)]
    f = f.merge(pool[["game_id", "pid", "status", "tip", "p_play", "p_avail"]], on=["game_id", "pid"], how="left")
    pr = m.project(f)
    return pr[pr.proj_min >= MIN_PROJ_MIN].copy()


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
                                   proj_margin=round(mu_m, 1), proj_total=round(mu_t, 1))
    return out


def simulate(m, pr, games, day):
    """Distributions for the line bot (simulated, like the NFL props). Players first, then games, from one seeded stream."""
    rng = np.random.default_rng(SIM_SEED)
    dist = {"sport": "nba", "date": str(day), "season": m.season, "n_sims": N_SIMS, "players": {}}
    for r in pr.itertuples():
        stats = {s: _histogram(m.sample(getattr(r, f"mu_{s}"), s, N_SIMS, rng)) for s in STATS + list(COMBOS)}
        g = games[games.game_id == r.game_id].iloc[0]
        dist["players"][str(r.pid)] = dict(name=r.name, team=r.team, pos=r.pos, game=f"{g.away} @ {g.home}", stats=stats)
    dist["games"] = game_dists(pr, games, rng)
    return dist


# ---------- outputs

def save_dist(dist, day):
    path = f"data/nba/{day}_dist.json.gz"
    with gzip.open(path, "wt") as fh: json.dump(dist, fh, separators=(",", ":"))
    json.dump({"sport": "nba", "date": str(day), "dist": path}, open("data/nba/current.json", "w"))


def save_projections(m, pr, day):
    for s in QUANTILE_STATS:
        pr[f"q10_{s}"], pr[f"q50_{s}"], pr[f"q90_{s}"] = m.quantiles(pr[f"mu_{s}"], s)
    keep = PROJ_COLUMNS + [f"mu_{s}" for s in STATS + list(COMBOS)] + [c for c in pr.columns if c[:4] in ("q10_", "q50_", "q90_")]
    pr[keep].round(2).to_csv(f"data/nba/{day}_projections.csv", index=False)


def write_report(m, pr, games, day, have_inj):
    def med(r, s): return m.quantiles([getattr(r, f"mu_{s}")], s, qs=(0.5,))[0][0]
    def rng(r, s):
        lo, mid, hi = (x[0] for x in m.quantiles([getattr(r, f"mu_{s}")], s, qs=(0.1, 0.5, 0.9)))
        return f"{mid:.0f} ({lo:.0f}–{hi:.0f})"
    md = [f"# NBA {day:%a %b %-d} projections",
          f"_Median (80% range) · minutes projected from recent games · {'injuries applied (ESPN)' if have_inj else '⚠️ injury list unavailable, check before using'} · (DTD 59%) = day-to-day, chance he plays · 😴 B2B = 2nd night of a back-to-back (starters trimmed, bench bumped)_", ""]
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
        for team in (g.away, g.home):
            tp = gp[gp.team == team].sort_values("mu_pra", ascending=False)
            tp = tp[tp.proj_min >= REPORT_MIN_MIN]
            for r in tp.itertuples():
                flag = f" (DTD {r.p_avail:.0%})" if isinstance(r.status, str) and r.status and r.status.lower() != "active" else ""
                md.append(f"**{r.name}**{flag} {team} · {r.proj_min:.0f} min · PTS {rng(r, 'points')} · REB {med(r, 'rebounds'):.0f} · "
                          f"AST {med(r, 'assists'):.0f} · 3PM {med(r, 'threes'):.0f} · PRA {rng(r, 'pra')}  ")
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
    pool = player_pool(m, games, inj)
    if not replay and inj is not None:
        news_alert(day)
    pr = project(m, games, pool)
    save_dist(simulate(m, pr, games, day), day)
    save_projections(m, pr, day)
    write_report(m, pr, games, day, inj is not None)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    main(args[0] if args else None, replay="--replay" in sys.argv)
