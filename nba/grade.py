"""Grade NBA projections and logged lines against box scores -> reports/nba_grading.md (+ a short 'yesterday' block).

1. Projections: did players land inside the 80% range? How often over the median? (should be ~80% / ~50%)
2. Your logged lines (data/nba_lines/): model's side hit rate by confidence, your picks, and value at the multipliers.
3. NBA game lines (tracking only): did the team model's side win?
Players who didn't play are voided.
"""
import functools, glob, gzip, json, os, sys
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]          # nba/ modules + the repo-root pricing helpers
from nba_model import COMBOS, STAT_LABELS, STATS
from pricing import LEAN_PCT, STRONG_LEAN_PCT, dist_quantile, market_blend, profit_from_text, shortest_range, two_sided_profits
from retry import retry

MT = "America/Denver"
BOX = STATS
LAB = STAT_LABELS
RANGE_STATS = ["points", "rebounds", "assists", "threes", "pra"]
RANGE_MIN_MIN = 18              # same cut as the phone report: grade the players it actually lists
STRONG, LEAN = STRONG_LEAN_PCT / 100, LEAN_PCT / 100
BUCKETS = dict(bins=[0, LEAN, STRONG, 1.01], labels=["⚪ <55%", "🟡 55–60%", "🟢 60%+"])
BOX_NUMERIC = ["minutes", "points", "rebounds", "assists", "three_point_field_goals_made", "steals", "blocks", "turnovers"]
OUT_REPORT, OUT_YESTERDAY = "reports/nba_grading.md", "reports/nba_yesterday.md"   # yesterday: one line for the projections post


# ---------- inputs

def season_of(date):
    """NBA seasons are named by the year they end in (Dec 2026 -> 2027)."""
    t = pd.Timestamp(date)
    return t.year + 1 if t.month >= 8 else t.year


def files_before(pattern, today):
    """Dated files (name starts YYYY-MM-DD) for slates before today: today's games haven't finished."""
    return [f for f in sorted(glob.glob(pattern)) if os.path.basename(f)[:10] < today]


def file_date(path):
    return os.path.basename(path)[:10]


ESPN_SCOREBOARD = "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates={}"
ESPN_SUMMARY = "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/summary?event={}"
ESPN_LABELS = dict(MIN="minutes", PTS="points", REB="rebounds", AST="assists", STL="steals", BLK="blocks", TO="turnovers")


def _espn_json(url):
    import json, urllib.request
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read())


def _espn_stat(label, val):
    if label == "3PT":
        return "threes", pd.to_numeric(str(val).split("-")[0], errors="coerce")
    return ESPN_LABELS.get(label), pd.to_numeric(val, errors="coerce")


def espn_box_scores(dates):
    """Box scores straight from ESPN for finished games. The usual data source can lag a day or more; ESPN has them
    within minutes. Only reachable from GitHub Actions; returns an empty frame when it can't be reached."""
    rows = []
    for d in dates:
        try:
            events = _espn_json(ESPN_SCOREBOARD.format(d.replace("-", "")))["events"]
        except Exception as e:      # unreachable (e.g. local runs): grade what we have, call the rest pending
            print("ESPN scoreboard unavailable:", e); return pd.DataFrame()
        for ev in events:
            if not ev.get("status", {}).get("type", {}).get("completed"):
                continue
            try:
                box = _espn_json(ESPN_SUMMARY.format(ev["id"]))["boxscore"]["players"]
            except Exception as e:
                print("ESPN box score unavailable for", ev["id"], e); continue
            for team in box:
                st = team["statistics"][0]
                for a in st.get("athletes", []):
                    if a.get("didNotPlay") or not a.get("stats"):
                        continue
                    r = dict(pid=str(a["athlete"]["id"]), date=d, game_id=str(ev["id"]))
                    for lab, val in zip(st["labels"], a["stats"]):
                        k, v = _espn_stat(lab, val)
                        if k: r[k] = v
                    rows.append(r)
    if not rows:
        return pd.DataFrame()
    pb = pd.DataFrame(rows)
    for c, parts in COMBOS.items(): pb[c] = sum(pb[p] for p in parts)
    print(f"ESPN box scores: {len(pb)} player rows for {sorted(pb.date.unique())}")
    return pb[pb.minutes > 0]


def box_scores(dates):
    import sportsdataverse.nba as nba
    pb = retry(nba.load_nba_player_boxscore, seasons=sorted({season_of(d) for d in dates}), return_as_pandas=True)
    for c in BOX_NUMERIC:
        pb[c] = pd.to_numeric(pb[c], errors="coerce")
    pb = pb.rename(columns={"three_point_field_goals_made": "threes", "athlete_id": "pid"})
    pb["date"] = pd.to_datetime(pb.game_date_time, utc=True).dt.tz_convert(MT).dt.date.astype(str)
    for c, parts in COMBOS.items(): pb[c] = sum(pb[p] for p in parts)
    pb = pb[pb.minutes > 0][["pid", "date", "game_id", "minutes"] + BOX + list(COMBOS)]
    missing = sorted(set(map(str, dates)) - set(pb.date))
    if missing:                      # slates the usual source hasn't published yet
        espn = espn_box_scores(missing)
        if len(espn):
            pb = pd.concat([pb, espn[[c for c in pb.columns if c in espn]]], ignore_index=True)
    return pb


def odds_profit(txt, side, priced_side="over"):
    """Profit per $1 on the side bet, from the logged odds ('o1.83x/u1.76x', or one price: '1.83x' / '+150'). NaN if unpriced.
    One price belongs to one side only (the logged pick, else the over, as line_bot reads it): the other side had no
    price, so it can't be graded for units."""
    if not isinstance(txt, str) or not txt: return np.nan
    both = two_sided_profits(txt)
    if not both and side != priced_side: return np.nan
    profit = (both[0] if side == "over" else both[1]) if both else profit_from_text(txt)
    return np.nan if profit is None else profit


def pct(series):
    return (series * 100).round(0).astype(int).astype(str) + "%"


# ---------- 1. projections

def add_90_ranges(P):
    """q05_/q95_ columns: saved in projections from Dec 6 on; older slates rebuilt from that day's simulated
    distributions (same model, sampled instead of exact, so within a point of the saved version)."""
    for s in RANGE_STATS:
        for c in (f"q05_{s}", f"q95_{s}"):
            if c not in P: P[c] = np.nan
    for date in P.loc[P[f"q05_{RANGE_STATS[0]}"].isna(), "date"].unique():
        path = f"data/nba/{date}_dist.json.gz"
        if not os.path.exists(path): continue
        with gzip.open(path, "rt") as f: players = json.load(f)["players"]
        rows = P.index[(P.date == date) & P[f"q05_{RANGE_STATS[0]}"].isna()]
        for i in rows:
            dists = players.get(str(P.at[i, "pid"]), {}).get("stats", {})
            for s in RANGE_STATS:
                if s in dists:
                    P.at[i, f"q05_{s}"], P.at[i, f"q95_{s}"] = dist_quantile(dists[s], 0.05), dist_quantile(dists[s], 0.95)
    return P


def inside_90(d, y, s):
    has = d[f"q05_{s}"].notna()
    return f"{((y >= d[f'q05_{s}']) & (y <= d[f'q95_{s}']))[has].mean():.0%}" if has.any() else "–"


def inside_new_90(d, y, s):
    """Share inside the range shown since Dec 22 (pricing.shortest_range), replayed on every slate's saved simulations."""
    hit = []
    for (date, pid), act in zip(zip(d.date, d.pid), y):
        dist = _dists(date).get(str(pid), {}).get("stats", {}).get(s)
        if dist:
            lo, hi = shortest_range(dist)
            hit.append(lo <= act <= hi)
    return f"{np.mean(hit):.0%}" if hit else "–"


@functools.lru_cache(maxsize=None)
def _dists(date):
    path = f"data/nba/{date}_dist.json.gz"
    if not os.path.exists(path):
        return {}
    with gzip.open(path, "rt") as f:
        return json.load(f)["players"]


def grade_projections(proj_files, box):
    P = pd.concat([pd.read_csv(f).assign(date=file_date(f)) for f in proj_files], ignore_index=True)
    if "q50_points" not in P:          # files from before ranges were saved
        return []
    P = P.merge(box, on=["pid", "date"], how="inner", suffixes=("", "_act"))
    P = add_90_ranges(P[P.proj_min >= RANGE_MIN_MIN].reset_index(drop=True))
    rows = []
    for s in RANGE_STATS:
        if f"q50_{s}" not in P: continue
        d = P.dropna(subset=[f"q50_{s}"])
        y = d[s]; nonpush = y != d[f"q50_{s}"]
        rows.append(dict(stat=LAB[s], players=len(d),
                         over_median=f"{((y > d[f'q50_{s}']) & nonpush).sum() / max(nonpush.sum(), 1):.0%}",
                         inside_80=f"{((y >= d[f'q10_{s}']) & (y <= d[f'q90_{s}'])).mean():.0%}",
                         inside_90=inside_new_90(d, y, s), old_90=inside_90(d, y, s),
                         avg_miss=round((d[f"mu_{s}"] - y).abs().mean(), 1)))
    if not rows:
        return []
    return ["### Projections vs. box scores (players projected 18+ min)",
            "_Targets: over median ≈ 50%, inside 80% range ≈ 80%, inside 90% range ≈ 90% (85% at least; old_90 = how it was cut before Dec 22) · avg miss: lower is better._", "", pd.DataFrame(rows).to_markdown(index=False), ""]


# ---------- 2. logged lines

def load_logged_lines(line_files):
    """Every logged line; a line re-logged the same day keeps its latest price."""
    L = pd.concat([pd.read_csv(f, dtype={"player_id": str}).assign(date=file_date(f)) for f in line_files], ignore_index=True)
    L = L.sort_values("logged_at").drop_duplicates(["date", "player_id", "stat", "line"], keep="last")
    L["player_id"] = L.player_id.astype(str)
    return L


def attach_results(L, box):
    """-> (lines that were played, count voided). Adds actual, result, the model's side and its confidence."""
    box = box.assign(pid=box.pid.astype(str))
    act = box.melt(id_vars=["pid", "date"], value_vars=BOX + list(COMBOS), var_name="stat", value_name="actual")
    d = L.merge(act, left_on=["player_id", "date", "stat"], right_on=["pid", "date", "stat"], how="left")
    void = d.actual.isna().sum()
    d = d.dropna(subset=["actual"])
    d["result"] = np.where(d.actual > d.line, "over", np.where(d.actual < d.line, "under", "push"))
    d["model_side"] = np.where(d.p_over >= d.p_under, "over", "under")
    d["conf"] = d[["p_over", "p_under"]].max(axis=1)
    return d, void


def decided(d):
    """Non-push lines with hit/bucket and units won betting the model's side 1 unit at the logged multipliers."""
    g = d[d.result != "push"].copy()
    g["hit"] = g.model_side == g.result
    g["bucket"] = pd.cut(g.conf, right=False, **BUCKETS)
    picks = g.get("pick", pd.Series([""] * len(g), index=g.index)).fillna("")
    g["prof"] = [odds_profit(o, s, "under" if pk == "under" else "over")
                 for o, s, pk in zip(g.get("odds", pd.Series([""] * len(g), index=g.index)).fillna(""), g.model_side, picks)]
    g["units"] = np.where(g.prof.notna(), np.where(g.hit, g.prof, -1.0), np.nan)
    return g


def market_adjusted(d):
    """Same lines with p_over/p_under swapped for the market-adjusted chances (line_bot's NBA mix), worked out from
    the logged prices so lines logged before the switch are graded the same way. Lines with no price keep the model's."""
    d = d.copy()
    for i, r in d.iterrows():
        txt = r.get("odds") if isinstance(r.get("odds"), str) else ""
        both = two_sided_profits(txt) if txt else None
        if both and None not in both:
            d.at[i, "p_over"], d.at[i, "p_under"], _ = market_blend(r.p_over, r.p_under, both[0], both[1])
        elif txt:
            one = profit_from_text(txt)
            if one is None: continue
            if r.get("pick") == "under":
                d.at[i, "p_under"], d.at[i, "p_over"], _ = market_blend(r.p_under, r.p_over, one)
            else:
                d.at[i, "p_over"], d.at[i, "p_under"], _ = market_blend(r.p_over, r.p_under, one)
    d["model_side"] = np.where(d.p_over >= d.p_under, "over", "under")
    d["conf"] = d[["p_over", "p_under"]].max(axis=1)
    return d


def ev_table(g):
    """Bets the line bot would flag (EV over +5% at the logged price): count, hit rate, units."""
    pw = g.conf; ev = pw * (1 + g.prof) - 1
    rows = []
    for lab, m in [("EV > 0", ev > 0), ("EV > +5%", ev > 0.05), ("EV > +10%", ev > 0.10)]:
        m = m & g.prof.notna()
        rows.append(dict(flag=lab, bets=int(m.sum()), hit=f"{g.hit[m].mean():.0%}" if m.any() else "–",
                         units=round(g.units[m].sum(), 2), per_bet=f"{g.units[m].mean():+.1%}" if m.any() else "–"))
    return pd.DataFrame(rows)


def bucket_table(g):
    t = g.groupby("bucket", observed=True).agg(lines=("hit", "size"), model_hit=("hit", "mean"),
                                               units=("units", "sum"), priced=("units", "count"))
    t["model_hit"] = pct(t.model_hit)
    t["units"] = t.units.round(2)
    return t


def your_picks_line(g):
    mine = g[g.pick.fillna("").isin(["over", "under"])]
    if not len(mine):
        return []
    won = mine.pick == mine.result
    return [f"**Your picks:** {won.sum()}–{(~won).sum()} ({won.mean():.0%})"]


def slate_summary(d, g, day):
    """-> (headline, one line per graded line) for one slate."""
    y = d[d.date == day].sort_values("conf", ascending=False)
    yb = g[g.date == day]
    head = f"**{pd.Timestamp(day):%a %b %-d} results:** model {int(yb.hit.sum())}–{int((~yb.hit).sum())}"
    strong = yb[yb.conf >= STRONG]
    if len(strong): head += f" · 🟢 {int(strong.hit.sum())}–{int((~strong.hit).sum())}"
    if yb.units.notna().any(): head += f" · {yb.units.sum():+.2f} units"
    import nightly
    lines = [nightly.result_line(r.player, r.team, r.stat, r.line, r.model_side, r.conf, r.actual, r.result) for r in y.itertuples()]
    return head, lines


PAPER = []          # paper trades from props + game lines, reported once at the end
LAST_NIGHT = []     # [day, headline, lines] for the morning Discord post


def grade_logged_lines(line_files, box):
    """-> report markdown (appendix tables + last night, line by line)."""
    L = load_logged_lines(line_files)
    have = set(box.date)
    pending = L[~L.date.isin(have)]          # slate's box scores not out yet: not void, just not graded
    d, void = attach_results(L[L.date.isin(have)], box)
    if not len(d):
        return []
    g = decided(d)
    _paper_props(d)
    wait = f" · {len(pending)} pending ({', '.join(sorted(pending.date.unique()))}: box scores not out yet)" if len(pending) else ""
    md = ["### Your logged lines (model's side)",
          f"_{len(d)} graded · {void} void (didn't play){wait} · pushes excluded · units = 1 unit on the model's side at your multipliers_",
          "", bucket_table(g).to_markdown(), ""]
    ga = decided(market_adjusted(d))
    md += ["#### Model alone vs. market-adjusted (50/50 mix)",
           "_Market-adjusted = half model, half Underdog's no-vig price, as a fixed yardstick (the line bot now uses the learned mix below). NBA props stay tracking only until one of these "
           "makes money over a few weeks._", "",
           "**Model alone**", "", ev_table(g).to_markdown(index=False), "",
           "**Market-adjusted**", "", ev_table(ga).to_markdown(index=False), ""]
    try:
        import market_weights
        md += market_weights.report_md(market_weights.update(d))
    except Exception as e:
        print(f"::warning::market weights not updated: {e}")
    try:
        sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        import shadow
        flags = set()
        for day, sub in L.groupby("date"):
            pf = f"data/nba/{day}_projections.csv"
            if os.path.exists(pf):
                flags |= {(day, t) for t in shadow.nba_star_out(pd.read_csv(pf), sub.player)}
        import market_weights
        recs = shadow.fill_live(d.astype(object).where(d.notna(), None).to_dict("records"), market_weights.share_for)
        md += shadow.compare([dict(r, star_out=(r["date"], r["team"]) in flags, won=r["result"] == "over",
                                   push=r["result"] == "push") for r in recs], "nba_prop")
    except Exception as e:
        print(f"::warning::shadow comparison failed: {e}")
    md += your_picks_line(g)
    last = d.date.max()
    head, lines = slate_summary(d, g, last)
    LAST_NIGHT[:] = [last, head, lines]
    md += ["", head, *[l + "  " for l in lines]]
    return md


# ---------- 3. game lines

def espn_final_scores(dates):
    """Final scores from ESPN's scoreboard (same team abbreviations); empty when unreachable."""
    rows = []
    for d in dates:
        try:
            events = _espn_json(ESPN_SCOREBOARD.format(d.replace("-", "")))["events"]
        except Exception as e:
            print("ESPN scoreboard unavailable:", e); break
        for ev in events:
            if not ev.get("status", {}).get("type", {}).get("completed"):
                continue
            side = {c["homeAway"]: c for c in ev["competitions"][0]["competitors"]}
            rows.append(dict(date=d, home=side["home"]["team"]["abbreviation"], away=side["away"]["team"]["abbreviation"],
                             home_score=float(side["home"]["score"]), away_score=float(side["away"]["score"])))
    return pd.DataFrame(rows, columns=["date", "home", "away", "home_score", "away_score"])


def final_scores(dates):
    import sportsdataverse.nba as nba
    sch = retry(nba.load_nba_schedule, seasons=sorted({season_of(d) for d in dates}), return_as_pandas=True)
    sch["date"] = pd.to_datetime(sch.game_date_time, utc=True).dt.tz_convert(MT).dt.date.astype(str)
    sch = sch[pd.to_numeric(sch.home_score, errors="coerce").fillna(0) > 0]
    out = sch.rename(columns={"home_abbreviation": "home", "away_abbreviation": "away"})[["date", "home", "away", "home_score", "away_score"]]
    missing = sorted(set(map(str, dates)) - set(out.date))
    if missing:                      # same lag as the box scores: fill from ESPN
        out = pd.concat([out, espn_final_scores(missing)], ignore_index=True)
    return out


def _paper_props(d):
    try:
        sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        import paper
        PAPER.extend(paper.settle_props(d.astype(object).where(d.notna(), None).to_dict("records")))
    except Exception as e:
        print(f"::warning::paper trades (props) failed: {e}")


def grade_game_lines(today):
    """NBA game lines logged through the bot (tracking only): did the team model's side win?"""
    files = files_before("data/nba_game_lines/*.csv", today)
    if not files:
        return []
    G = pd.concat([pd.read_csv(f, dtype=str).assign(date=file_date(f)) for f in files], ignore_index=True)
    d = G.merge(final_scores(G.date), on=["date", "home", "away"], how="inner")
    if d.empty:
        return []
    hs, as_ = d.home_score.astype(float), d.away_score.astype(float)
    tm = np.where(d.team == d.home, hs - as_, as_ - hs)                       # bet team's margin
    line = pd.to_numeric(d.line, errors="coerce").fillna(0)
    under = d.pick.fillna("") == "under"
    won = np.where(d.kind == "total", np.where(under, hs + as_ < line, hs + as_ > line),
                   np.where(d.kind == "ml", tm > 0, tm + line > 0))
    push = np.where(d.kind == "total", hs + as_ == line, (d.kind == "spread") & (tm + line == 0))
    model_won = np.where(d.p_win.astype(float) >= 0.5, won, ~won)
    k = ~push
    t = pd.DataFrame({"kind": d.kind[k], "model_won": model_won[k]}).groupby("kind").model_won.agg(["size", "mean"])
    t.columns = ["lines", "model_side_won"]; t["model_side_won"] = pct(t.model_side_won)
    md = ["", "### NBA game lines", f"_{int(k.sum())} graded · model's side on every line; edges are paper-traded below_", "",
          t.to_markdown()]
    try:
        sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        from shadow import compare
        recs = d.astype(object).where(d.notna(), None).to_dict("records")
        graded = [dict(r, won=bool(wn), push=bool(ps)) for r, wn, ps in zip(recs, won, push)]
        import paper
        PAPER.extend(paper.settle_games(graded))
        md += compare(graded, "game")
    except Exception as e:
        print(f"::warning::shadow comparison failed: {e}")
    return md + [""]


# ---------- run

def main(today=None):
    today = str(pd.Timestamp(today).date() if today else pd.Timestamp.now(tz=MT).date())
    proj_files = files_before("data/nba/*_projections.csv", today)
    line_files = files_before("data/nba_lines/*.csv", today)
    if not proj_files and not line_files:
        print("nothing to grade yet"); return
    box = box_scores([file_date(f) for f in proj_files + line_files])
    proj_md = grade_projections(proj_files, box) if proj_files else []
    detail = grade_logged_lines(line_files, box) if line_files else []
    detail += grade_game_lines(today)
    paper_md, post = [], None
    try:
        import paper
        paper_md = paper.report(PAPER, "NBA")
        paper.save_ledger(PAPER, "nba")
        import nightly
        post = nightly.results("nba", *LAST_NIGHT, today) if LAST_NIGHT else None
        open(OUT_YESTERDAY, "w").write((paper.headline(PAPER, "NBA") or "") + "\n" if post else "")
    except Exception as e:
        print(f"::warning::paper report failed: {e}")
    import nightly
    md = nightly.one_page("nba", proj_md, paper_md, detail)
    open(OUT_REPORT, "w").write("\n".join(md) + "\n")
    if post:
        open("/tmp/nba_results.md", "w").write(post)
    print("\n".join(md))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
