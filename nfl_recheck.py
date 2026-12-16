"""NFL pre-kickoff re-check: after a news refresh (props_report.py on game day), re-price the week's logged prop lines.

Writes /tmp/nfl_recheck.md ONLY when something moved enough to matter (see recheck_core): a logged player who is no
longer projected (ruled out / inactive), or a line whose probability moved 8+ points or flipped sides.
Every re-priced line is saved to data/prop_lines_recheck/{season}_wk{week}.csv; grading stays on the logged price.
Lines for games that already kicked off are skipped: the refresh no longer projects those players.

usage: python nfl_recheck.py
"""
import gzip, json, os, sys
from datetime import datetime, timezone

import pandas as pd

from line_bot import ANYTIME_TD_LINE, LABEL
from recheck_core import changes_section, gone_section, has_news, load_previous_recheck, reprice


def _share(stat):
    try:
        sys.path.insert(0, "nba")
        from market_weights import share_for, NFL_WEIGHTS_FILE
        return share_for(stat, path=NFL_WEIGHTS_FILE)
    except Exception:
        from pricing import MARKET_WEIGHT
        return MARKET_WEIGHT

MT, ET = "America/Denver", "America/New_York"
RECHECK_DIR = "data/prop_lines_recheck"
OUT_MD = "/tmp/nfl_recheck.md"
KEY = ["player_id", "stat", "line"]


def label(r):
    if r.stat == "tds" and r.line == ANYTIME_TD_LINE:
        return "Anytime TD"
    return f"{LABEL.get(r.stat, r.stat)} {r.line:g}"


def load_week():
    """-> (season, week, players) from the latest projection run."""
    cur = json.load(open("data/props/current.json"))
    with gzip.open(cur["dist"], "rt") as f:
        return cur["season"], cur["week"], json.load(f)["players"]


def kickoffs(season, week):
    """{team: kickoff timestamp} from the week's projection file (gametime is Eastern)."""
    path = f"data/props/{season}_wk{week:02d}.csv"
    if not os.path.exists(path):
        return {}
    p = pd.read_csv(path, usecols=["team", "kickoff", "gametime"]).drop_duplicates("team")
    when = pd.to_datetime(p.kickoff.astype(str) + " " + p.gametime.astype(str)).dt.tz_localize(ET)
    return dict(zip(p.team, when))


def not_started(lines, kicks, now):
    """Lines whose game hasn't kicked off (unknown team: keep, better a false alert than a missed one)."""
    started = lines.team.map(lambda t: t in kicks and kicks[t] <= now)
    return lines[~started]


def save(rows, out_path):
    """Keep earlier re-check rows for games no longer being re-checked (already played)."""
    new = pd.DataFrame(rows).assign(checked_at=datetime.now(timezone.utc).isoformat(timespec="seconds"))
    if os.path.exists(out_path):
        old = pd.read_csv(out_path, dtype={"player_id": str})
        keep = old.merge(new[KEY], on=KEY, how="left", indicator=True).query("_merge == 'left_only'").drop(columns="_merge")
        new = pd.concat([keep, new], ignore_index=True)
    os.makedirs(RECHECK_DIR, exist_ok=True)
    new.to_csv(out_path, index=False)


def alert_markdown(gone, moved):
    now = pd.Timestamp.now(tz=MT)
    md = [f"# 🔁 Pre-kickoff re-check · {now:%a %-I:%M%p} MT", "",
          "_This week's logged lines re-priced with the latest injury/inactive news. "
          "Same market-adjusted % and +5% bar as the rundown; paper trades still use the price when you logged it._", ""]
    md += gone_section(gone, "## No longer projected (ruled out / inactive: don't play these)")
    md += changes_section(moved)
    return "\n".join(md)


def main():
    season, week, players = load_week()
    lines_path = f"data/prop_lines/{season}_wk{week:02d}.csv"
    if not os.path.exists(lines_path):
        print("no lines logged this week; nothing to re-check"); return
    lines = pd.read_csv(lines_path, dtype={"player_id": str}).drop_duplicates(KEY, keep="last")
    lines = not_started(lines, kickoffs(season, week), pd.Timestamp.now(tz=ET))
    if lines.empty:
        print("every logged game has kicked off; nothing to re-check"); return
    out_path = f"{RECHECK_DIR}/{season}_wk{week:02d}.csv"
    rows, gone, moved = reprice(lines, players, load_previous_recheck(out_path), label, share_for=_share)
    save(rows, out_path)
    print(f"re-priced {len(rows)} lines · {len(gone)} players gone · " + " · ".join(f"{k} {len(v)}" for k, v in moved.items()))
    if not has_news(gone, moved):
        print("nothing changed enough to alert"); return
    md = alert_markdown(gone, moved)
    open(OUT_MD, "w").write(md)
    print(md)


if __name__ == "__main__":
    main()
