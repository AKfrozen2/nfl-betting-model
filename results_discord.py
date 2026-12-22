"""Build Discord-ready results reports. Usage: python3 results_discord.py nfl  -> writes /tmp/nfl_results.md
(NBA and NHL morning posts come from nightly.py.)
Standard library only."""
import os, re, sys, datetime as dt


def read(p):
    return open(p).read().strip() if os.path.exists(p) else ""


def nfl():
    parts = []
    for p in ["reports/winners_report.md", "reports/game_lines_report.md", "reports/prop_lines_report.md", "reports/paper_trades.md", "reports/projection_accuracy.md"]:
        t = read(p)
        if t: parts.append(t)
    clv = read("reports/clv_report.md")
    if clv and "No graded picks" not in clv:
        parts.append(re.sub(r"^# .*\n", "", clv))           # drop its own title; keep its ## sections
    if not parts: return None
    return "# 📊 NFL results\n_Graded " + dt.date.today().strftime("%a %b %-d") + "_\n\n" + "\n\n".join(parts) + "\n"


if __name__ == "__main__":
    sport = sys.argv[1]
    md = {"nfl": nfl}[sport]()
    if md is None:
        print("nothing graded yet; skipping"); sys.exit(0)
    open(f"/tmp/{sport}_results.md", "w").write(md); print(md[:400])
