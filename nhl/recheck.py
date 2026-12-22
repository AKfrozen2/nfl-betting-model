"""NHL pre-game re-check: after a later nhl/daily.py run (fresh rosters), re-price the lines already logged today.

Same layout and rule as the NBA/NFL re-checks (recheck_core): market-adjusted % (flat 50% market for NHL, as the bot
shows) against the +5% edge bar -> new edge / dropped below the bar / still an edge / short list of big moves.
NHL extra: goalies whose model start chance moved 15+ points since the morning (saves are priced "if he starts").
Writes /tmp/nhl_recheck.md only when there's news. Saves every re-priced line to data/nhl_lines_recheck/{date}.csv.
Paper trades are untouched: they always use the price when the line was logged.

usage: python nhl/recheck.py [/tmp/nhl_proj_before.csv] [--full]   (--full: compare with the logged price)
"""
import gzip, json, os, sys
from datetime import datetime, timezone

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from pricing import MARKET_WEIGHT  # noqa: E402
from recheck_core import changes_section, gone_section, has_news, load_previous_recheck, reprice  # noqa: E402

MT = "America/Denver"
RECHECK_DIR = "data/nhl_lines_recheck"
OUT_MD = "/tmp/nhl_recheck.md"
START_MOVE = 0.15
LABELS = {"sog": "SOG", "points": "PTS", "assists": "AST", "goals": "Goals", "saves": "Saves"}


def make_label(players):
    def label(r):
        if r.stat == "goals" and r.line == 0.5:
            return "Anytime goal"
        txt = f"{LABELS.get(r.stat, r.stat)} {r.line:g}"
        ps = (players.get(str(r.player_id)) or {}).get("p_start")
        return txt + (f" (start {ps:.0%})" if r.stat == "saves" and ps is not None else "")
    return label


def load_todays_players(day):
    cur = json.load(open("data/nhl/current.json"))
    if cur.get("date") != str(day):
        return None
    with gzip.open(cur["dist"], "rt") as f:
        return json.load(f)["players"]


def goalie_changes(before_path, day, lines):
    """Goalies with a logged saves line whose start chance moved a lot since the earlier run."""
    after_path = f"data/nhl/{day}_projections.csv"
    if not before_path or not os.path.exists(before_path) or not os.path.exists(after_path):
        return []
    logged = set(lines.loc[lines.stat == "saves", "player_id"].astype(str))
    b = pd.read_csv(before_path, dtype={"player_id": str}).dropna(subset=["p_start"]).set_index("player_id")
    a = pd.read_csv(after_path, dtype={"player_id": str}).dropna(subset=["p_start"]).set_index("player_id")
    out = []
    for pid in logged:
        was = float(b.p_start.get(pid, 0) or 0); now = float(a.p_start.get(pid, 0) or 0)
        if abs(now - was) >= START_MOVE:
            name = (a.name.get(pid) if pid in a.index else b.name.get(pid))
            team = (a.team.get(pid) if pid in a.index else b.team.get(pid))
            out.append(f"- **{name}** ({team}): start chance {was:.0%} → **{now:.0%}**")
    return out


def alert_markdown(goalies, gone, ch):
    now = pd.Timestamp.now(tz=MT)
    md = [f"# 🔁 NHL pre-game re-check · {now:%a %-I:%M%p} MT", "",
          "_Today's logged lines re-priced with fresh rosters, same market-adjusted % and +5% bar as the rundown. "
          "Saves are priced if he starts. Paper trades still use the price when you logged it._", ""]
    if goalies:
        md += ["## 🥅 Goalie start changes"] + goalies + [""]
    md += gone_section(gone, "## No longer projected (scratched / off the roster: don't play these)")
    md += changes_section(ch)
    return "\n".join(md)


def main(before_path=None, full=False):
    day = pd.Timestamp.now(tz=MT).date()
    lines_path = f"data/nhl_lines/{day}.csv"
    if not os.path.exists(lines_path):
        print("no NHL lines logged today; nothing to re-check"); return
    players = load_todays_players(day)
    if players is None:
        print("current.json isn't today's; skipping"); return
    lines = pd.read_csv(lines_path, dtype={"player_id": str}).drop_duplicates(["player_id", "stat", "line"], keep="last")
    out_path = f"{RECHECK_DIR}/{day}.csv"
    prev = {} if full else load_previous_recheck(out_path)
    rows, gone, ch = reprice(lines, players, prev, make_label(players), share_for=lambda s: 0.75 if s == "saves" else MARKET_WEIGHT)
    os.makedirs(RECHECK_DIR, exist_ok=True)
    pd.DataFrame(rows).assign(checked_at=datetime.now(timezone.utc).isoformat(timespec="seconds")).to_csv(out_path, index=False)
    goalies = goalie_changes(before_path, day, lines)
    print(f"re-priced {len(rows)} lines · {len(gone)} players gone · "
          + " · ".join(f"{k} {len(v)}" for k, v in ch.items()) + f" · {len(goalies)} goalie changes")
    if not (has_news(gone, ch) or goalies):
        print("nothing changed enough to alert"); return
    md = alert_markdown(goalies, gone, ch)
    open(OUT_MD, "w").write(md)
    print(md)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--full"]
    main(args[0] if args else None, full="--full" in sys.argv)
