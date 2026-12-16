"""Pre-tip re-check: after a later daily.py run (fresh ESPN injury list), re-price the lines already logged today.

Writes /tmp/nba_recheck.md ONLY when something moved enough to matter:
  - a logged player is no longer projected (ruled out / dropped from the rotation)
  - a line crossed the +5% edge bar (market-adjusted, same rule as the rundown), plus a short list of big moves
Saves every re-priced line to data/nba_lines_recheck/{date}.csv (the 'second column': grading stays on the logged price).
Repeat runs only alert on changes since the last re-check.

usage: python nba/recheck.py [/tmp/proj_before.csv]   (the projections file from before this run, for status changes)
"""
import gzip, json, os, sys
from datetime import datetime, timezone

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]          # nba/ modules + the repo-root pricing helpers
from nba_model import STAT_LABELS
from recheck_core import (GONE, best_ev, gone_section, is_big_move, lean, load_previous_recheck,  # noqa: F401 (re-exported)
                          changes_section, has_news, reprice as _reprice)

STATUS_MIN_MINUTES = 15    # status changes worth listing: players who'd matter to a teammate's line
MT = "America/Denver"
RECHECK_DIR = "data/nba_lines_recheck"
OUT_MD = "/tmp/nba_recheck.md"


def label(r):
    return f"{STAT_LABELS.get(r.stat, r.stat)} {r.line:g}"


def load_todays_players(day):
    """Player distributions from this run, or None if today's run hasn't produced them."""
    cur = json.load(open("data/nba/current.json"))
    if cur.get("date") != str(day):
        return None
    with gzip.open(cur["dist"], "rt") as f:
        return json.load(f)["players"]


def _status(df, pid, missing):
    s = df.status.get(pid) if pid in df.index else missing
    return s if isinstance(s, str) and s else "active"


def _share(stat):
    try:
        from market_weights import share_for
        return share_for(stat)
    except Exception:
        from pricing import MARKET_WEIGHT
        return MARKET_WEIGHT


def reprice(lines, players, prev_p):
    return _reprice(lines, players, prev_p, label, share_for=_share)


def status_changes(before_path, day):
    """Injury-status changes since the morning run, for players who'd matter."""
    if not before_path or not os.path.exists(before_path):
        return []
    b = pd.read_csv(before_path, dtype={"pid": str}).set_index("pid")
    a = pd.read_csv(f"data/nba/{day}_projections.csv", dtype={"pid": str}).set_index("pid")
    out = []
    for pid in b.index.union(a.index):
        was, now = _status(b, pid, "not projected"), _status(a, pid, "OUT / not projected")
        row = b.loc[pid] if pid in b.index else a.loc[pid]
        if was != now and (row.proj_min or 0) >= STATUS_MIN_MINUTES:
            out.append(f"- {row['name']} ({row.team}): {was} → **{now}**")
    return out


def alert_markdown(changes, gone, moved):
    now = pd.Timestamp.now(tz=MT)
    md = [f"# 🔁 Pre-tip re-check · {now:%a %-I:%M%p} MT", "",
          "_Today's logged lines re-priced with the latest injury news, same market-adjusted % and +5% bar as the rundown. Paper trades still use the price when you logged it._", ""]
    if changes:
        md += ["## Status changes"] + changes + [""]
    md += gone_section(gone, "## No longer projected (likely out: don't play these)")
    md += changes_section(moved)
    return "\n".join(md)


def main(before_path=None):
    day = pd.Timestamp.now(tz=MT).date()
    lines_path = f"data/nba_lines/{day}.csv"
    if not os.path.exists(lines_path):
        print("no lines logged today; nothing to re-check"); return
    players = load_todays_players(day)
    if players is None:
        print("current.json isn't today's; skipping"); return
    lines = pd.read_csv(lines_path, dtype={"player_id": str}).drop_duplicates(["player_id", "stat", "line"], keep="last")
    out_path = f"{RECHECK_DIR}/{day}.csv"
    prev = {} if FULL else load_previous_recheck(out_path)          # --full: compare with the logged price
    rows, gone, moved = reprice(lines, players, prev)

    os.makedirs(RECHECK_DIR, exist_ok=True)
    pd.DataFrame(rows).assign(checked_at=datetime.now(timezone.utc).isoformat(timespec="seconds")).to_csv(out_path, index=False)

    changes = status_changes(before_path, day)
    print(f"re-priced {len(rows)} lines · {len(gone)} players gone · " + " · ".join(f"{k} {len(v)}" for k, v in moved.items()) + f" · {len(changes)} status changes")
    if not has_news(gone, moved):
        print("nothing changed enough to alert"); return
    md = alert_markdown(changes, gone, moved)
    open(OUT_MD, "w").write(md)
    print(md)


FULL = "--full" in sys.argv

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--full"]
    main(args[0] if args else None)
