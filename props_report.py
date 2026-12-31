"""Weekly player projections -> reports/props_this_week.md (phone-friendly) + data/props/<season>_wk<week>.csv
Run late in the week (after Friday's final injury reports). No API credits used."""
import os, json, gzip
import numpy as np, pandas as pd
from props import Props
from nflmodel import current_season
from compact import projected_score

def kick(r):
    t = pd.Timestamp(f"{pd.Timestamp(r.kickoff):%Y-%m-%d} {r.gametime}", tz="America/New_York").tz_convert("America/Denver")
    return t.strftime("%a %-I:%M%p").replace(":00", "")

def rng(r, k, unit=""):
    return f"{r[k]:.0f}{unit} ({r[k+'_lo']:.0f}–{r[k+'_hi']:.0f})"

def line(r):
    name = f"**{r.player}**" + (" (Q)" if r.questionable else "")
    parts = []
    if r.pos == "QB":
        parts = [f"{rng(r, 'pass_yds')} pass yds", f"{r.pass_tds:.0f} TD, {r.ints:.0f} INT"]
        if r.rush_yds >= 10: parts.append(f"{r.rush_yds:.0f} rush yds")
    else:
        if r.carries >= 6: parts.append(f"{rng(r, 'rush_yds')} rush yds")
        if r.targets >= 2: parts.append(f"{r.receptions:.0f} rec, {rng(r, 'rec_yds')} yds")
    parts.append(f"TD {r.anytime_td:.0%}")
    return f"{r.pos} {name} · " + " · ".join(parts)

def save_distributions(m, players, season):
    """Simulated outcomes per player/stat as value->count tables, so the line bot can price any line instantly."""
    out = {"season": season, "week": int(m.week), "n_sims": int(m.c["N_SIMS"]), "players": {}}
    try:                                       # paper-only: defense vs. position (nfl_dvp.py)
        import nfl_dvp
        dvp, rng = nfl_dvp.load(season, int(m.week)), np.random.default_rng(7)
    except Exception as e:
        print("matchup shadow skipped:", e); dvp = {}
    for r in players.itertuples():
        stats = {}
        for k, arr in m.sims.get(r.player_id, {}).items():
            if k == "anytime_td": continue
            v, c = np.unique(arr, return_counts=True)
            stats[k] = [v.tolist(), c.tolist()]
        out["players"][r.player_id] = dict(name=r.player, team=r.team, pos=r.pos, game=r.game, stats=stats)
        alt = {}
        for k in stats:
            fac = dvp.get((r.opp, r.pos, k))
            if fac:
                v, c = np.unique(nfl_dvp.scaled(m.sims[r.player_id][k], fac, rng), return_counts=True)
                alt[k] = [v.tolist(), c.tolist()]
        if alt:
            out["players"][r.player_id]["dvp"] = alt
    path = f"data/props/{season}_wk{m.week:02d}_dist.json.gz"
    with gzip.open(path, "wt") as f: json.dump(out, f, separators=(",", ":"))
    json.dump({"season": season, "week": int(m.week), "dist": path}, open("data/props/current.json", "w"))
    print("saved", path, round(os.path.getsize(path) / 1e6, 2), "MB")


THIN_BACKFIELD = 14          # a team's RBs combined; teams really run 13+ RB carries 95% of the time, median 22


def thin_backfields(p):
    """Teams whose listed backs add up to too few carries: usually the starter is out and nobody was moved up, so his work
    went nowhere. Weeks 13-17 (154 team-weeks): 8 flagged, and 7 of those teams really ran 16-34 times with their backs.
    Fix by naming the lead back in data/overrides_rb.csv. p: one row per player (team, pos, player, carries)."""
    out = []
    for team, g in p.groupby("team"):
        rb = g[g.pos.isin(["RB", "FB"])].sort_values("carries", ascending=False)
        tot = rb.carries.sum()
        if tot < THIN_BACKFIELD:
            who = ", ".join(f"{r.player} {r.carries:.0f}" for r in rb.head(3).itertuples()) or "no backs listed"
            out.append(f"{team} backs: only {tot:.0f} carries projected ({who})")
    return out


def main():
    season = current_season()
    m = Props(season).load()
    p = m.project_week()
    os.makedirs("data/props", exist_ok=True); os.makedirs("reports", exist_ok=True)
    path = f"data/props/{season}_wk{m.week:02d}.csv"
    out = p.drop(columns=["player_id"]).round(3)
    if os.path.exists(path):
        # refreshes only project games not yet played: keep the earlier rows for games already kicked off
        old = pd.read_csv(path)
        out = pd.concat([old[~old.game.isin(out.game)], out], ignore_index=True)
    out.to_csv(path, index=False)
    p["kick"] = p.apply(kick, axis=1)
    p["order"] = pd.to_datetime(p.kickoff.astype(str) + " " + p.gametime)
    show = p[(p.pos == "QB") | (p.targets >= 3) | (p.carries >= 6)]
    save_distributions(m, p, season)          # every projected player, so any line can be priced
    now = pd.Timestamp.now(tz="America/Denver")
    md = [f"# NFL Week {m.week} player projections",
          f"_Updated {now:%a %-I:%M%p} MT · median (80% range) · TD = chance of any rush/rec TD · (Q) = questionable_", ""]
    news = getattr(m, "news", None) or []
    thin = thin_backfields(p)
    for x in thin:
        print("::warning::thin backfield:", x)
    _news_alert(m.season, m.week, news, thin)       # injury news goes to the news channel only, not this post
    games = _game_dists()
    if thin:
        md += ["**⚠️ Backfield check:** " + " · ".join(thin) + ". Skip these teams' rushing lines until a lead back is set.", ""]
    md += ["## Top plays at a glance"]
    for stat, lab in [("rec_yds", "Receiving yds"), ("rush_yds", "Rushing yds"), ("anytime_td", "Anytime TD")]:
        t = p[p.pos != "QB"].sort_values(stat, ascending=False).head(5)
        vals = [f"{r.player} {r[stat]:.0%}" if stat == "anytime_td" else f"{r.player} {r[stat]:.0f}" for _, r in t.iterrows()]
        md.append(f"**{lab}:** " + " · ".join(vals))
    q = p[p.pos == "QB"].sort_values("pass_yds", ascending=False).head(5)
    md.append("**Passing yds:** " + " · ".join(f"{r.player} {r.pass_yds:.0f}" for _, r in q.iterrows()))
    md.append("")
    for game, g in show.sort_values(["order", "game"]).groupby("game", sort=False):
        md.append(f"## {game} · {g.kick.iloc[0]}")
        score = projected_score(games.get(g.game_id.iloc[0]))
        if score:
            md.append(score + "  ")
        wl = g.weather.iloc[0] if "weather" in g and isinstance(g.weather.iloc[0], str) else ""
        if wl:
            md.append(f"_{wl}_  ")
        for team, tg in g.groupby("team", sort=False):
            tg = tg.assign(_q=(tg.pos != "QB")).sort_values(["_q", "rush_rec_yds"], ascending=[True, False])
            md += [line(r) + "  " for _, r in tg.iterrows()]
        md.append("")
    md.append("**Check & log your lines:** reply to this post, one per line, e.g. `Chase rec yds 84.5` or `Burrow pass yds 264.5 over`. "
              "The bot answers with Over/Under % in about a minute and grades them Tuesday.")
    open("reports/props_this_week.md", "w").write("\n".join(md))
    print("\n".join(md[:30]))


def _game_dists():
    """Simulated game scores for this week (data/games/current.json), keyed by game_id; {} if missing."""
    import gzip, json
    try:
        cur = json.load(open("data/games/current.json"))
        with gzip.open(cur["dist"], "rt") as f:
            return json.load(f).get("games", {})
    except (OSError, ValueError, KeyError):
        return {}


QUEST_TAG = " (still projected)"


def _split_news(news):
    """-> (out lines, questionable lines without the tag)."""
    return [x for x in news if not x.endswith(QUEST_TAG)], [x[:-len(QUEST_TAG)] for x in news if x.endswith(QUEST_TAG)]


def _news_alert(season, week, news, thin=()):
    """Write /tmp/news_alert.md only when ESPN shows players out, or a backfield looks too thin, that we haven't alerted on
    yet this week."""
    import json, os
    path = "data/props/news_seen.json"
    seen = json.load(open(path)) if os.path.exists(path) else {}
    key = f"{season}_wk{week:02d}"
    new = [x for x in news if x not in seen.get(key, [])]
    tag = lambda x: "thin: " + x.split(" backs:")[0]          # once per team a week, not every time a number moves
    new_thin = [x for x in thin if tag(x) not in seen.get(key, [])]
    if not new and not new_thin:
        return
    seen[key] = seen.get(key, []) + new + [tag(x) for x in new_thin]
    json.dump(seen, open(path, "w"), indent=1)
    now = pd.Timestamp.now(tz="America/Denver")
    out, quest = _split_news(new)
    md = [f"# 📰 Injury/news update · {now:%a %-I:%M%p} MT", ""]
    if out: md += ["## Out (removed from projections)"] + [f"- {x}" for x in out] + [""]
    if quest: md += ["## Questionable (still projected, check before kickoff)"] + [f"- {x}" for x in quest] + [""]
    if new_thin: md += ["## ⚠️ Backfield check (too few carries)"] + [f"- {x}" for x in new_thin] + \
                       ["_Usually the starter is out and nobody was moved up. Skip that team's rushing lines until a lead back is set._", ""]
    md.append("_Projections refreshed: teammates pick up the share. Lines you log now are priced on the new numbers._")
    open("/tmp/news_alert.md", "w").write("\n".join(md) + "\n")


if __name__ == "__main__":
    main()
