"""Daily NBA projections -> reports/nba_today.md (phone-friendly) + data/nba/<date>_dist.json.gz (for the line bot).

    python nba/daily.py              # today's games (Mountain time)
    python nba/daily.py 2026-11-25   # a specific date

Injuries come from ESPN's public injury list (reachable from GitHub Actions). If it can't be fetched, the run
still works but flags that injuries weren't applied.
"""
import gzip, json, os, sys, urllib.request
import numpy as np, pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nba_model import NBA, STATS, COMBOS, CAL

MT = "America/Denver"
SHOW = ["points", "rebounds", "assists", "threes", "pra"]
LABEL = dict(points="PTS", rebounds="REB", assists="AST", threes="3PM", pra="PRA", pr="P+R", pa="P+A", ra="R+A",
             steals="STL", blocks="BLK", stocks="STL+BLK", turnovers="TO")
N_SIMS = 20000


def espn_injuries():
    """{espn_athlete_id: status} with status like 'Out' / 'Day-To-Day'. Returns None if unreachable."""
    url = "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/injuries"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=20) as r:
            data = json.loads(r.read())
    except Exception as e:
        print("injury list unavailable:", e); return None
    out = {}
    for team in data.get("injuries", []):
        for inj in team.get("injuries", []):
            ath = inj.get("athlete", {}) or {}
            aid = str(ath.get("id") or "")
            if not aid:
                for link in ath.get("links", []):
                    href = link.get("href", "")
                    if "/id/" in href: aid = href.split("/id/")[1].split("/")[0]
            if aid: out[aid] = inj.get("status", "")
    print(f"injury list: {len(out)} players")
    return out


def todays_games(m, day, replay=False):
    s = m.sch.copy()
    s["t"] = pd.to_datetime(s.game_date_time, utc=True).dt.tz_convert(MT)
    g = s[(s.t.dt.date == day) & ((s.status_type_completed != True) | replay)]
    return g.rename(columns={"home_abbreviation": "home", "away_abbreviation": "away"})[["game_id", "game_date", "t", "home", "away"]]


NEWS = []   # (kind, line) for rotation players ruled out / day-to-day, filled by player_pool


def news_alert(day):
    """Write /tmp/nba_news.md only for injury news not already alerted today (runs can repeat through the day)."""
    path = "data/nba/news_seen.json"
    seen = json.load(open(path)) if os.path.exists(path) else {}
    key = str(day)
    seen = {k: v for k, v in seen.items() if k >= str(pd.Timestamp(day) - pd.Timedelta(days=3))[:10]}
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


def player_pool(m, games, inj):
    """Players who've played for each team recently, minus those ruled Out."""
    pb = m.pb[m.pb.season == m.season].sort_values("game_date")
    rows = []
    for g in games.itertuples():
        for team in (g.home, g.away):
            tp = pb[pb.team == team]
            last = tp.game_id.drop_duplicates().tail(10)
            games_played = tp[tp.game_id.isin(last)].groupby("pid").size()
            season_min = tp.groupby("pid").minutes.mean()
            # rotation = played 5+ of the team's last 10 games, OR a regular (24+ min/game this season) back from
            # injury and not ruled out. Deep-bench players would otherwise dilute everyone's minutes.
            keep = set(games_played[games_played >= 5].index) | set(season_min[season_min >= 24].index)
            recent = tp[tp.pid.isin(keep)].drop_duplicates("pid", keep="last")
            for r in recent.itertuples():
                status = (inj or {}).get(str(r.pid), "")
                mpg = season_min.get(r.pid, 0)
                if status.lower() in ("out", "suspension", "suspended"):
                    NEWS.append(("out", f"{r.name} ({team}) — {status} · {mpg:.0f} min/g"))
                    continue
                if status and mpg >= 15:
                    NEWS.append(("dtd", f"{r.name} ({team}) — {status} · {mpg:.0f} min/g"))
                rows.append(dict(game_id=g.game_id, game_date=pd.Timestamp(g.game_date), season=m.season, pid=r.pid, name=r.name,
                                 team=team, pos=r.pos, status=status, tip=g.t,
                                 p_play=min(games_played.get(r.pid, 0) / max(len(last), 1), 1.0) if r.pid in games_played else 0.8))
    return pd.DataFrame(rows)


# Team scores -> margin / total. Fit 2022-23..2024-25 on the model's projected team points, checked on 2025-26 (1,577
# games held out): winner right 66%, margin off by 11.7 pts on average. It doesn't know who sits beyond the props pool,
# so the line bot treats NBA game lines as TRACKING ONLY until logged lines show it can compete.
GAME = dict(m_slope=0.89, hca=2.16, b2b_home=-3.06, b2b_away=2.70, m_sd=14.9, t_slope=0.77, t_int=52.68, t_sd=19.6)


def game_dists(pr, games, rng, n=20000):
    out = {}
    for g in games.itertuples():
        t = pr[pr.game_id == g.game_id].drop_duplicates("team").set_index("team")
        if g.home not in t.index or g.away not in t.index or "team_mu_points" not in t:
            continue
        mh, ma = float(t.at[g.home, "team_mu_points"]), float(t.at[g.away, "team_mu_points"])
        b2b = lambda tm: float(t.at[tm, "rest"] == 1) if "rest" in t else 0.0
        mu_m = GAME["m_slope"] * (mh - ma) + GAME["hca"] + GAME["b2b_home"] * b2b(g.home) + GAME["b2b_away"] * b2b(g.away)
        mu_t = GAME["t_slope"] * (mh + ma) + GAME["t_int"]
        mar = np.round(rng.normal(mu_m, GAME["m_sd"], n)); mar[mar == 0] = rng.choice([-1, 1], (mar == 0).sum())
        tot = np.round(rng.normal(mu_t, GAME["t_sd"], n))
        hist = lambda a: [x.tolist() for x in np.unique(a, return_counts=True)]
        out[str(g.game_id)] = dict(home=g.home, away=g.away, margin=hist(mar), total=hist(tot),
                                   proj_margin=round(mu_m, 1), proj_total=round(mu_t, 1))
    return out


def main(day=None, replay=False):
    """replay=True re-runs a past date using only data from before it (for testing/grading checks; no injuries)."""
    day = pd.Timestamp(day).date() if day else pd.Timestamp.now(tz=MT).date()
    m = NBA().load()
    if replay:
        cut = pd.Timestamp(day)
        m.pb = m.pb[m.pb.game_date < cut]; m.tb = m.tb[m.tb.game_date < cut]; m._team_features()
    games = todays_games(m, day, replay)
    os.makedirs("reports", exist_ok=True); os.makedirs("data/nba", exist_ok=True)
    if games.empty:
        open("reports/nba_today.md", "w").write(f"# NBA {day:%a %b %-d}: no games\n"); print("no games"); return
    if replay:   # stand-in for the injury list: players who missed THIS game for a non-coaching reason
        dd = m.pb_all[(pd.to_datetime(m.pb_all.game_date).dt.date == day) & (m.pb_all.minutes.fillna(0) == 0)]
        dd = dd[~dd.reason.fillna("").str.upper().str.contains("COACH")]
        inj = {str(x): "Out" for x in dd.pid}
    else:
        inj = espn_injuries()
    m.add_upcoming(games)
    pool = player_pool(m, games, inj)
    if not replay and inj is not None:
        news_alert(day)
    q = pool.drop(columns=["status", "tip", "p_play"]).assign(starter=np.nan, minutes=np.nan)
    f = m.features(q)
    hist = f[f.minutes.notna() & f.exp_min.notna() & (f.m_one >= 3)]
    m.fit_dispersion(_with_combos(m.project(hist[hist.season >= m.season - 2])))
    f = f[f.minutes.isna() & f.game_id.isin(games.game_id)]
    f = f.merge(pool[["game_id", "pid", "status", "tip", "p_play"]], on=["game_id", "pid"], how="left")
    pr = m.project(f)
    pr = pr[pr.proj_min >= 8].copy()

    # distributions for the line bot (simulated, like the NFL props)
    rng = np.random.default_rng(7)
    dist = {"sport": "nba", "date": str(day), "season": m.season, "n_sims": N_SIMS, "players": {}}
    for r in pr.itertuples():
        stats = {}
        for s in STATS + list(COMBOS):
            arr = m.sample(getattr(r, f"mu_{s}"), s, N_SIMS, rng)
            v, c = np.unique(arr, return_counts=True); stats[s] = [v.tolist(), c.tolist()]
        g = games[games.game_id == r.game_id].iloc[0]
        dist["players"][str(r.pid)] = dict(name=r.name, team=r.team, pos=r.pos, game=f"{g.away} @ {g.home}", stats=stats)
    dist["games"] = game_dists(pr, games, rng)
    path = f"data/nba/{day}_dist.json.gz"
    with gzip.open(path, "wt") as fh: json.dump(dist, fh, separators=(",", ":"))
    json.dump({"sport": "nba", "date": str(day), "dist": path}, open("data/nba/current.json", "w"))
    for s in SHOW + ["pr", "pa", "ra"]:                          # saved so tomorrow's grading can check ranges/medians
        q10, q50, q90 = m.quantiles(pr[f"mu_{s}"], s)
        pr[f"q10_{s}"], pr[f"q50_{s}"], pr[f"q90_{s}"] = q10, q50, q90
    keep = ["game_id", "pid", "name", "team", "opp", "pos", "status", "rest", "opp_rest", "proj_min"] + [f"mu_{s}" for s in STATS + list(COMBOS)] \
        + [c for c in pr.columns if c[:4] in ("q10_", "q50_", "q90_")]
    pr[keep].round(2).to_csv(f"data/nba/{day}_projections.csv", index=False)
    write_report(m, pr, games, day, inj is not None)


def _with_combos(df):
    for c, parts in COMBOS.items():
        if all(p in df for p in parts): df[c] = sum(df[p] for p in parts)
    return df


def write_report(m, pr, games, day, have_inj):
    def med(r, s): return m.quantiles([getattr(r, f"mu_{s}")], s, qs=(0.5,))[0][0]
    def rng(r, s):
        lo, mid, hi = (x[0] for x in m.quantiles([getattr(r, f"mu_{s}")], s, qs=(0.1, 0.5, 0.9)))
        return f"{mid:.0f} ({lo:.0f}–{hi:.0f})"
    md = [f"# NBA {day:%a %b %-d} projections",
          f"_Median (80% range) · minutes projected from recent games · {'injuries applied (ESPN)' if have_inj else '⚠️ injury list unavailable, check before using'} · (DTD) = day-to-day · 😴 B2B = 2nd night of a back-to-back (starters trimmed, bench bumped)_", ""]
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
            tp = tp[tp.proj_min >= 18]
            for r in tp.itertuples():
                flag = " (DTD)" if isinstance(r.status, str) and r.status and r.status.lower() != "active" else ""
                md.append(f"**{r.name}**{flag} {team} · {r.proj_min:.0f} min · PTS {rng(r, 'points')} · REB {med(r, 'rebounds'):.0f} · "
                          f"AST {med(r, 'assists'):.0f} · 3PM {med(r, 'threes'):.0f} · PRA {rng(r, 'pra')}  ")
        md.append("")
    md.append("**Check & log your lines:** reply to this post, e.g. `Tatum pts 27.5`, `Jokic pra 52.5 1.83x 1.76x`, "
              "or send screenshots. Stats: pts, reb, ast, 3pm, pra, pr, pa, ra, stl, blk, stocks, to.")
    open("reports/nba_today.md", "w").write("\n".join(md) + "\n")
    print("\n".join(md[:40]))


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    main(args[0] if args else None, replay="--replay" in sys.argv)
