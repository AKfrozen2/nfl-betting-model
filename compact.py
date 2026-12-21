"""Short Discord version of a priced batch: grouped by game (time order), then name; every line, one row each.

Built from the rows line_bot logs, so it shows exactly what was logged. The full detail stays on the GitHub post.
Standard library only (line_bot must start fast).
"""
import csv
import os
from datetime import datetime
from zoneinfo import ZoneInfo

from pricing import CLEAR_EV, STRONG_LEAN_PCT, confidence_mark, ev_mark, expected_value, profit_from_text, two_sided_profits

MT, ET = ZoneInfo("America/Denver"), ZoneInfo("America/New_York")
SHORT = dict(points="PTS", rebounds="REB", assists="AST", threes="3PM", pra="PRA", pr="P+R", pa="P+A", ra="R+A",
             steals="STL", blocks="BLK", stocks="STL+BLK", turnovers="TO",
             pass_yds="Pass yds", pass_tds="Pass TDs", pass_att="Pass att", completions="Comp", ints="INTs",
             rec_yds="Rec yds", receptions="Rec", rush_yds="Rush yds", carries="Carries", targets="Targets",
             rush_rec_yds="Rush+Rec", tds="TDs", sog="SOG", goals="Goals", saves="Saves")
LOW = dict(points="pts", rebounds="reb", assists="ast", threes="3pm", pra="pra", pr="p+r", pa="p+a", ra="r+a",
           steals="stl", blocks="blk", stocks="stl+blk", turnovers="to",
           pass_yds="pass yds", pass_tds="pass TDs", pass_att="pass att", completions="comp", ints="INTs",
           rec_yds="rec yds", receptions="rec", rush_yds="rush yds", carries="carries", targets="targets",
           rush_rec_yds="rush+rec", tds="TDs", sog="SOG", goals="goals", saves="saves")
SUFFIX = {"jr", "jr.", "sr", "sr.", "ii", "iii", "iv", "v"}
LEGEND = ("**Key** · ✅ edge (over +5% EV) · ➖ about fair · ❌ price too short · ⚠️ edge over +30%, usually missing news · "
          "🟢🟡⚪ model lean when there's no price · line = pick · model's chance · Underdog multiplier · EV per $1 · "
          "props % = market-adjusted · others = ESPN+Sleeper avg (🆚 = they disagree)")
KEY = ("_✅ edge at the price · ⚠️ edge over +30% (usually missing news, skip) · ➖ no edge · ❌ price too short · "
       "🟢 60%+ / 🟡 55–60% / ⚪ under 55% when unpriced · "
       "O/U = over/under · % = model's chance · EV = profit per $1_")
OTHERS_KEY = "_others = average of ESPN + Sleeper projections · 🆚 they're on the other side of the line from the model_"
NBA_GAME_KEY = "_📋 {S} game lines: ✅ edges are paper trades._"
NBA_PROPS_KEY = "_📋 {S} props are paper trades: % = market-adjusted (model + Underdog's price, weighted by track record)._"


# ---------- choosing what to show for one line

def _best(p_a, p_b, odds_txt, odds_other=""):
    """-> (side 'a'/'b', model %, odds text or '', EV or None). Two prices: the better EV. One price: side a.
    No price: the model's lean."""
    two = two_sided_profits(odds_txt)
    if two is None and odds_other:
        two = (profit_from_text(odds_txt), profit_from_text(odds_other))
        txts = (odds_txt, odds_other)
    elif two:
        txts = tuple(x[1:] for x in odds_txt.split("/", 1))
    if two and None not in two:
        ev_a, ev_b = expected_value(p_a, p_b, two[0]), expected_value(p_b, p_a, two[1])
        return ("a", p_a, txts[0], ev_a) if ev_a >= ev_b else ("b", p_b, txts[1], ev_b)
    one = profit_from_text(odds_txt) if odds_txt else None
    if one is not None:
        return "a", p_a, odds_txt, expected_value(p_a, p_b, one)
    return ("a", p_a, "", None) if p_a >= p_b else ("b", p_b, "", None)


def _worth_showing(p, ev):
    """Priced: a real edge. Unpriced: a strong lean."""
    return ev > CLEAR_EV if ev is not None else round(p * 100) >= STRONG_LEAN_PCT


def _tail(p, odds, ev):
    """' · 61% · 1.8x · +9%' (price and EV only when priced)."""
    return f" · {p:.0%}" + (f" · {odds}" if odds else "") + (f" · {(ev if round(ev, 2) else 0.0):+.0%}" if ev is not None else "")


def last_name(full):
    parts = full.split()
    while len(parts) > 1 and parts[-1].lower() in SUFFIX:
        parts = parts[:-1]
    return parts[-1] if parts else full


def short_name(full, clash):
    """Last name; 'M. Tkachuk' when two players in the same game share it."""
    ln = last_name(full)
    return f"{full.split()[0][0]}. {ln}" if ln in clash and len(full.split()) > 1 else ln


def prop_line(r, clash=frozenset()):
    """-> (show?, sort value, text). r = a logged prop row; clash = last names shared within its game."""
    adj = r.get("p_over_adj") not in (None, "")       # NBA: market-adjusted chances when both sides were priced
    p_o, p_u = (float(r["p_over_adj"]), float(r["p_under_adj"])) if adj else (float(r["p_over"]), float(r["p_under"]))
    odds = r.get("odds") or ""
    if odds and "/" not in odds and r.get("pick") == "under":       # one price, for the under
        side, p, odds_shown, ev = _best(p_u, p_o, odds)
        side = "b" if side == "a" else "a"
    else:
        side, p, odds_shown, ev = _best(p_o, p_u, odds)
    atd = r["stat"] in ("tds", "goals") and float(r["line"]) == 0.5
    name = short_name(r["player"], clash)
    if atd:
        what = f"{name} {'goal' if r['stat'] == 'goals' else 'TD'} {'yes' if side == 'a' else 'no'}"
    else:
        what = f"{name} {'o' if side == 'a' else 'u'}{float(r['line']):g} {LOW.get(r['stat'], r['stat'])}"
    mark = ev_mark(ev) if ev is not None else confidence_mark(p)
    st = float(r["stake"]) if r.get("stake") not in (None, "") else 0.0
    stake = f" · **stake {st:.1%}**" if st > 0 else ""
    return (_worth_showing(p, ev), ev if ev is not None else p - 1,
            f"{mark} {what}{_tail(p, odds_shown, ev)}{stake}{_others(r, side == 'a', atd)}")


def _others(r, model_over, atd):
    """' · others 64' (+ 🆚 when that average sits on the other side of the line from the model's pick)."""
    cons = r.get("consensus")
    if cons in (None, ""):
        return ""
    cons = float(cons)
    if atd:
        return f" · others {cons:.0%}"
    disagree = (cons < float(r["line"])) if model_over else (cons > float(r["line"]))
    return f" · others {cons:g}" + (" 🆚" if disagree else "")


def game_line(r, nba):
    """-> (show?, sort value, text). r = a logged game-line row."""
    p_w, p_l = float(r["p_win"]), float(r["p_lose"])
    other = r["away"] if r["team"] == r["home"] else r["home"]
    side, p, odds, ev = _best(p_w, p_l, r.get("odds") or "", r.get("odds_other") or "")
    mine = side == "a"
    if r["kind"] == "total":
        pick = r.get("pick") or "over"
        o_u = pick if mine else ("under" if pick == "over" else "over")
        what = f"{o_u.capitalize()} {float(r['line']):g}"
    elif r["kind"] == "spread":
        ln = float(r["line"])
        what = f"{r['team']} {ln:+g}" if mine else f"{other} {-ln:+g}"
    else:
        what = f"{r['team'] if mine else other} to win"
    mark = ev_mark(ev) if ev is not None else confidence_mark(p)
    return _worth_showing(p, ev), ev if ev is not None else p - 1, f"{mark} {what}{_tail(p, odds, ev)}"


# ---------- game headers

def _fmt_time(dt):
    return dt.astimezone(MT).strftime("%a %-I:%M%p").replace(":00", "") + " MT"


def game_info(D, G, sport):
    """{'AWAY @ HOME': (sort key, 'time text', 'weather text')} from whatever the projections carry."""
    info = {}
    for g in ((G or {}).get("games") or {}).values():
        key = f"{g['away']} @ {g['home']}"
        when = g.get("tip") or g.get("kickoff") or g.get("start")
        if when:
            dt = datetime.fromisoformat(str(when).replace(" ", "T"))
            dt = dt if dt.tzinfo else dt.replace(tzinfo=MT)
            info[key] = (dt.isoformat(), _fmt_time(dt), "")
    if sport == "nfl" and "season" in D and "week" in D:
        path = f"data/props/{D['season']}_wk{int(D['week']):02d}.csv"
        if os.path.exists(path):
            for r in csv.DictReader(open(path)):
                if r["game"] in info and info[r["game"]][2]:
                    continue
                try:
                    dt = datetime.fromisoformat(f"{r['kickoff']}T{r['gametime']}").replace(tzinfo=ET)
                    info[r["game"]] = (dt.isoformat(), _fmt_time(dt), r.get("weather") or "")
                except ValueError:
                    pass
    return info


def projected_score(g):
    """'**LA 53%** · KC 22–23 LA · total 45' from the simulated game (works for both sports), or ''."""
    if not g or "margin" not in g or "total" not in g:
        return ""
    mv, mc = g["margin"]; tv, tc = g["total"]
    n, nt = sum(mc), sum(tc)
    p_home = (sum(c for v, c in zip(mv, mc) if v > 0) + sum(c for v, c in zip(mv, mc) if v == 0) / 2) / n
    margin = sum(v * c for v, c in zip(mv, mc)) / n
    total = sum(v * c for v, c in zip(tv, tc)) / nt
    home_pts, away_pts = (total + margin) / 2, (total - margin) / 2
    win, pw = (g["home"], p_home) if p_home >= 0.5 else (g["away"], 1 - p_home)
    f = ".1f" if total < 20 else ".0f"            # hockey: 3.3–2.9 reads better than 3–3
    return f"**{win} {pw:.0%}** · {g['away']} {away_pts:{f}}–{home_pts:{f}} {g['home']} · total {total:{f}}"


def short_score(g):
    """'CHA 57% · total 220' (hockey: one decimal), or ''."""
    full = projected_score(g)
    if not full:
        return ""
    win, rest = full.split(" · ", 1)
    total = rest.split(" · ")[-1]
    return f"{win.strip('*')} · {total}"


# ---------- the post

def render(prop_rows, game_rows, D, G, sport, title=""):
    """Style A: one header line per game, edges first, one short line per pick. The icon key is pinned in Discord."""
    info = game_info(D, G, sport)
    players = D.get("players", {})
    games = {f"{g['away']} @ {g['home']}": g for g in ((G or {}).get("games") or {}).values()}
    game_of = lambda r: (players.get(str(r["player_id"])) or {}).get("game", r["team"])
    names = {}
    for r in prop_rows:
        names.setdefault(game_of(r), {}).setdefault(last_name(r["player"]), set()).add(r["player"])
    clash = {g: {ln for ln, full in d.items() if len(full) > 1} for g, d in names.items()}
    groups, edges = {}, 0
    for r in game_rows:
        show, val, text = game_line(r, True)
        edges += show
        groups.setdefault(f"{r['away']} @ {r['home']}", []).append((not show, 0, -val, text))
    for r in prop_rows:
        g = game_of(r)
        show, val, text = prop_line(r, clash.get(g, set()))
        edges += show
        groups.setdefault(g, []).append((not show, 1, -val, text))
    counts = [f"{len(prop_rows)} props"] + ([f"{len(game_rows)} game lines"] if game_rows else []) + [f"{edges} with an edge"]
    md = ([title] if title else []) + [f"**{' · '.join(counts)}**", ""]
    for game in sorted(groups, key=lambda k: (info.get(k, ("~",))[0], k)):
        _, when, wx = info.get(game, ("", "", ""))
        head = [f"**{game}**"] + ([when.split(" ", 1)[-1]] if when else []) + ([short_score(games[game])] if games.get(game) else [])
        md.append(" · ".join(x for x in head if x))
        if wx:
            md.append(f"_{wx}_")
        md += [t for *_, t in sorted(groups[game], key=lambda x: (x[0], 0 if x[0] else x[1], x[2]))]   # edges: game lines first; the rest by EV
        md.append("")
    md.append("_Key is pinned · full detail on the GitHub post._")
    return "\n".join(md).rstrip() + "\n"
