"""Shared pieces of the pre-game re-check (NBA: nba/recheck.py, NFL: nfl_recheck.py).

Logged lines are re-priced against the newest projections; only real changes are worth an alert:
a logged player who is no longer projected, or a line whose probability moved a lot or flipped sides.
Grading always stays on the price at logging time; the re-check is a second column, saved for later study.
"""
import os

import pandas as pd

from pricing import expected_value, price_distribution, two_sided_profits

MOVE_ALERT = 0.08          # smaller moves are within normal run-to-run noise for a re-projected player
FLIP_MIN_MOVE = 0.03       # a lean flipping 51% -> 49% isn't news; it has to move at least this much too
MAX_LISTED = 25            # keep the Discord post readable
GONE = "not projected"


def load_previous_recheck(path):
    """{(player_id, stat, line): p_over at the last re-check}, so repeat runs only alert on new movement."""
    if not os.path.exists(path):
        return {}
    prev = pd.read_csv(path, dtype={"player_id": str})
    return {(r.player_id, r.stat, r.line): r.p_over_now for r in prev.itertuples()}


def lean(p_over, p_under):
    return ("over", p_over) if p_over > p_under else ("under", p_under)


def best_ev(p_over, p_under, odds_txt):
    """(side, EV) of the better side at the logged prices; None when the line wasn't logged with both prices."""
    profits = two_sided_profits(odds_txt) if isinstance(odds_txt, str) else None
    if not profits or None in profits:
        return None
    ev_over = expected_value(p_over, p_under, profits[0])
    ev_under = expected_value(p_under, p_over, profits[1])
    return ("over", ev_over) if ev_over >= ev_under else ("under", ev_under)


def is_big_move(ref, p_over):
    flipped = (ref > 0.5) != (p_over > 0.5)
    return abs(p_over - ref) >= MOVE_ALERT or (flipped and abs(p_over - ref) >= FLIP_MIN_MOVE)


def move_text(r, p_over, p_under, label):
    side0, p0 = lean(r.p_over, r.p_under)
    side1, p1 = lean(p_over, p_under)
    ev0, ev1 = best_ev(r.p_over, r.p_under, r.odds), best_ev(p_over, p_under, r.odds)
    ev = "" if ev0 is None else f" · best EV {ev0[1]:+.0%} → **{ev1[1]:+.0%}** ({ev1[0]})"
    return f"- **{r.player}** ({r.team}) {label(r)}: {side0} {p0:.0%} → **{side1} {p1:.0%}**{ev}"


def reprice(lines, players, prev_p, label):
    """lines: logged rows. players: {player_id: {"stats": {stat: [values, counts]}}}. label(row) -> 'PTS 24.5'.
    -> (rows to save, {(player, team): [labels]} newly not projected, [(size of move, text)])."""
    rows, gone, moved = [], {}, []
    for r in lines.itertuples():
        key = (r.player_id, r.stat, r.line)
        base = dict(player_id=r.player_id, player=r.player, team=r.team, stat=r.stat, line=r.line, p_over_logged=r.p_over)
        pl = players.get(r.player_id)
        if not pl or r.stat not in pl["stats"]:
            rows.append(dict(base, p_over_now=float("nan"), status=GONE))
            if key not in prev_p or pd.notna(prev_p[key]):              # not already reported as gone
                gone.setdefault((r.player, r.team), []).append(label(r))
            continue
        p_over, p_under, _ = price_distribution(pl["stats"][r.stat], r.line)
        rows.append(dict(base, p_over_now=round(p_over, 4), status=""))
        ref = prev_p.get(key, r.p_over)
        ref = r.p_over if pd.isna(ref) else ref                        # player came back: compare with the logged price
        if is_big_move(ref, p_over):
            moved.append((abs(p_over - ref), move_text(r, p_over, p_under, label)))
    return rows, gone, moved


def gone_section(gone, heading):
    if not gone:
        return []
    return [heading] + [f"- **{p}** ({t}): {', '.join(v)}" for (p, t), v in gone.items()] + [""]


def moved_section(moved):
    if not moved:
        return []
    md = [f"## Lines that moved ({len(moved)})"] + [x for _, x in sorted(moved, reverse=True)[:MAX_LISTED]]
    if len(moved) > MAX_LISTED:
        md.append(f"- …and {len(moved) - MAX_LISTED} more")
    return md + [""]
