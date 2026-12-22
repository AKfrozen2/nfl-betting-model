"""Paper trades: every edge the model agrees with, props AND game lines, 1 unit each at the logged price.

One rule everywhere (the end-of-slate rundown and every sport's grader use these two functions):
- a pick is the better side of a logged line when its EV beats +5% (pricing.CLEAR_EV)
- props use the market-adjusted % when it was logged (what the bot showed), else the model's %
- EV over +30% (pricing.BIG_EV, usually missing news) is kept as a separate "⚠️" row, not in the main total
- game lines use the team/total model's % as logged (spreads and totals both sides; moneyline only the logged team)
Real money stays NFL anytime-TD only; this ledger is paper for everything.
"""
from pricing import BIG_EV, CLEAR_EV, expected_value, two_sided_profits, profit_from_text


def _num(x):
    try:
        f = float(x)
        return None if f != f else f
    except (TypeError, ValueError):
        return None


def _prices(odds):
    """'o1.8x/u1.74x' or '1.8x' -> (over_profit, under_profit); missing side None."""
    both = two_sided_profits(odds) if isinstance(odds, str) else None
    if both:
        return both
    one = profit_from_text(odds) if isinstance(odds, str) else None
    return one, None


def pick_prop(r):
    """Row of a logged prop -> dict(side='over'|'under', profit, ev, p) or None."""
    po = _num(r.get("p_over_adj"));  pu = _num(r.get("p_under_adj"))
    if po is None or pu is None:
        po, pu = _num(r.get("p_over")), _num(r.get("p_under"))
    if po is None or pu is None or po + pu <= 0:
        return None
    o, u = _prices(r.get("odds"))
    best = None
    for side, w, l_, pr in (("over", po, pu, o), ("under", pu, po, u)):
        if pr:
            ev = expected_value(w, l_, pr)
            if best is None or ev > best["ev"]:
                best = dict(side=side, profit=pr, ev=ev, p=w / (w + l_))
    return best if best and best["ev"] > CLEAR_EV else None


def pick_game(r):
    """Row of a logged game line -> dict(side='this'|'other', profit, ev, p, label) or None.
    'this' = the row's own side (its team, or its total pick, over by default); 'other' = the opposite side."""
    w, l_ = _num(r.get("p_win")), _num(r.get("p_lose"))
    if w is None or l_ is None:
        return None
    a = _prices(r.get("odds"))[0]
    b = _prices(r.get("odds_other"))[0] if r.get("kind") != "ml" else None
    best = None
    for side, pw, pl, pr in (("this", w, l_, a), ("other", l_, w, b)):
        if pr:
            ev = expected_value(pw, pl, pr)
            if best is None or ev > best["ev"]:
                best = dict(side=side, profit=pr, ev=ev, p=pw / (pw + pl))
    return best if best and best["ev"] > CLEAR_EV else None


def prop_label(r, p):
    return f"{r.get('player')} {r.get('stat')} {p['side'][0].upper()}{float(r.get('line') or 0):g}"


def game_label(r, p):
    """Readable and stable: 'DAL +8.5', 'DAL to win', 'ATL@DEN U232.5'."""
    team, kind, line = r.get("team"), r.get("kind"), _num(r.get("line")) or 0.0
    home, away = r.get("home"), r.get("away")
    if kind == "total":
        over = (p["side"] == "this") == (r.get("pick") != "under")
        return f"{away}@{home} {'O' if over else 'U'}{line:g}"
    other = away if team == home else home
    if kind == "spread":
        return f"{team} {line:+g}" if p["side"] == "this" else f"{other} {-line:+g}"
    return f"{team} to win" if p["side"] == "this" else f"{other} to win"


def _bucket(ev):
    return "warn" if ev > BIG_EV else "main"


def _day(r):
    """Calendar day of the game: the row's date when it is one (NBA/NHL), else the day it was logged (NFL)."""
    d = str(r.get("date") or "")
    return d if len(d) == 10 and d[4] == "-" else str(r.get("logged_at") or "")[:10]


def settle_props(rows):
    """rows: graded props with 'result' in over/under/push and 'date'. -> list of trade dicts."""
    out = []
    for r in rows:
        if r.get("result") not in ("over", "under"):
            continue
        p = pick_prop(r)
        if p:
            won = p["side"] == r["result"]
            out.append(dict(date=str(r.get("date")), day=_day(r), kind="prop", bucket=_bucket(p["ev"]), won=won,
                            units=p["profit"] if won else -1.0, p=p["p"], mult=p["profit"] + 1, game=r.get("team"),
                            label=prop_label(r, p)))
    return out


def settle_games(rows):
    """rows: graded game lines with 'won' (the row's own side won) and 'push'. -> list of trade dicts."""
    out = []
    for r in rows:
        if r.get("push"):
            continue
        p = pick_game(r)
        if p:
            won = bool(r["won"]) if p["side"] == "this" else not bool(r["won"])
            lab = game_label(r, p)
            out.append(dict(date=str(r.get("date")), day=_day(r), kind="game", bucket=_bucket(p["ev"]), won=won,
                            units=p["profit"] if won else -1.0, p=p["p"], mult=p["profit"] + 1, game=r.get("home"),
                            label=lab))
    return out


def _line(name, ts):
    n = len(ts)
    if not n:
        return f"| {name} | 0 | – | – | – |"
    w = sum(t["won"] for t in ts); u = sum(t["units"] for t in ts)
    return f"| {name} | {n} | {w}–{n - w} | {u:+.1f} | {100 * u / n:+.1f}% |"


def report(trades, sport, since=None):
    """Markdown ledger: last slate, all time, split props / game lines; ⚠️ picks shown apart."""
    if not trades:
        return [f"### 📒 {sport} paper trades", "_No edges graded yet._", ""]
    main = [t for t in trades if t["bucket"] == "main"]
    warn = [t for t in trades if t["bucket"] == "warn"]
    last = max(t["date"] for t in trades)
    md = [f"### 📒 {sport} paper trades",
          "_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your "
          "multiplier. Paper only._", "",
          "| | bets | W–L | units | per bet |", "|---|---|---|---|---|",
          _line(f"Last slate ({last})", [t for t in main if t["date"] == last]),
          _line("  · props", [t for t in main if t["date"] == last and t["kind"] == "prop"]),
          _line("  · game lines", [t for t in main if t["date"] == last and t["kind"] == "game"]),
          _line("All graded" + (f" (since {since})" if since else ""), main),
          _line("  · props", [t for t in main if t["kind"] == "prop"]),
          _line("  · game lines", [t for t in main if t["kind"] == "game"]),
          _line("⚠️ EV over +30% (not in totals)", warn), ""]
    return md


def headline(trades, sport):
    """One line for the Discord results post: last slate's paper result."""
    main = [t for t in trades if t["bucket"] == "main"]
    if not main:
        return None
    last = max(t["date"] for t in main)
    y = [t for t in main if t["date"] == last]
    w = sum(t["won"] for t in y); u = sum(t["units"] for t in y)
    allu = sum(t["units"] for t in main)
    return f"**📒 Paper trades:** {w}–{len(y) - w}, {u:+.1f} units last slate · {allu:+.1f} units all-time ({len(main)} bets)"


# ---------- parlays (logged by hand in data/paper_parlays.csv; 1 unit at the locked multiplier) ----------
PARLAYS = "data/paper_parlays.csv"


def _leg_result(pick, home, away, kind, line, hs, as_):
    """True win / False loss / None push for one leg. pick = team code, or 'over'/'under' for totals."""
    if kind == "total":
        t = hs + as_
        return None if t == line else ((t > line) if pick == "over" else (t < line))
    m = (hs - as_) if pick == home else (as_ - hs)
    if kind == "ml":
        return m > 0
    return None if m + line == 0 else m + line > 0


COMBO = {"pra": ("points", "rebounds", "assists"), "pr": ("points", "rebounds"), "pa": ("points", "assists"),
         "ra": ("rebounds", "assists"), "stocks": ("steals", "blocks")}


def _prop_leg(leg, date, box, days):
    """-> (True/False/None = void/'wait', short text)."""
    from compact import LOW, last_name
    _, pid, stat, line, name = leg.split("|")
    need = f"{float(line) + 0.5:g}+"
    what = f"{last_name(name)} " + ("double-double" if stat == "dd" else "TD" if stat == "tds" and float(line) == 0.5
                                   else f"{need} {LOW.get(stat, stat)}")
    row = box.get((date, pid))
    if row is None:
        return (None, f"{what} (didn't play)") if date in days else ("wait", what)
    if stat == "dd":                          # 10+ in two of points/rebounds/assists/steals/blocks
        return sum(float(row.get(k) or 0) >= 10 for k in ("points", "rebounds", "assists", "steals", "blocks")) >= 2, what
    act = sum(float(row[k]) for k in COMBO.get(stat, (stat,)))
    return act > float(line), what if stat == "tds" and float(line) == 0.5 else f"{what} ({act:g})"


def _game_leg(leg, date, scores):
    pick, home, away, kind, line = leg.split("|")
    what = f"{away}@{home} {'O' if pick == 'over' else 'U'}{line}" if kind == "total" else (
        f"{pick} to win" if kind == "ml" else f"{pick} {float(line):+g}")
    # schedule codes can differ (UTA/UTAH, WAS/WSH); match on either team
    key = next((k for k in scores if k[0] == date and (home in k[1:] or away in k[1:]) and
                {home[:2], away[:2]} <= {k[1][:2], k[2][:2]}), None)
    if key is None:
        return "wait", what
    hs, as_ = scores[key]
    if home[:2] != key[1][:2]:                # stored order flipped vs schedule
        hs, as_ = as_, hs
    return _leg_result(pick, home, away, kind, float(line or 0), hs, as_), what


def settle_slips(slips, scores, box):
    """slips: rows of data/paper_parlays.csv (one sport). scores: DataFrame date,home,away,home_score,away_score.
    box: player box scores (pid, date, stat columns) for legs 'prop|player_id|stat|line|name' (didn't play = void).
    Voided / pushed legs drop out; every leg void = the slip is void (0 units, not a win).
    -> one dict per slip whose games are all final."""
    sc = {(str(r.date), r.home, r.away): (float(r.home_score), float(r.away_score)) for r in scores.itertuples()}
    bx = {(str(r["date"]), str(r["pid"])): r for r in box.to_dict("records")} if box is not None and len(box) else {}
    days = {d for d, _ in bx}
    out = []
    for p in slips:
        legs = [_prop_leg(x, p["date"], bx, days) if x.startswith("prop|") else _game_leg(x, p["date"], sc)
                for x in p["legs"].split(";")]
        if any(r == "wait" for r, _ in legs):
            continue
        pick = lambda v: [t for r, t in legs if r is v]
        hits, misses, voids = pick(True), pick(False), pick(None)
        result = "lost" if misses else "won" if hits else "void"
        m = float(p["multiplier"])
        out.append(dict(date=p["date"], sport=p["sport"], id=p["id"], legs=len(legs), hit=len(hits), void=len(voids), mult=m,
                        p=float(p["model_prob"]), result=result, units=dict(won=m - 1, lost=-1.0, void=0.0)[result],
                        hits="; ".join(hits), misses="; ".join(misses), voids="; ".join(voids), note=p.get("note") or ""))
    return out


# ---------- ledger files (one per sport) -> cross-sport parlay research (tools/parlay_report.py) ----------
LEDGER = "data/paper_ledger_{}.csv"


def save_ledger(trades, sport):
    import pandas as pd
    cols = ["day", "date", "kind", "bucket", "label", "game", "p", "mult", "won", "units"]
    pd.DataFrame(trades).reindex(columns=cols).assign(sport=sport).to_csv(LEDGER.format(sport), index=False)
