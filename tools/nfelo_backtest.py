"""NFL spreads: do our picks do better when nfelo agrees? Uses only nfelo's published pre-game numbers (output_data/historic_projected_spreads.csv,
github.com/greerreNFL/nfelo; its licence allows reading and republishing the outputs, not running the software).
Our model is refit before each season on earlier games. usage: python tools/nfelo_backtest.py historic_projected_spreads.csv"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np, pandas as pd
from nflmodel import MARGIN_X, TOTAL_X, Model

if __name__ == "__main__":
    m = Model().load(); g = m.games[m.games.result.notna() & m.games.spread_line.notna()].dropna(subset=MARGIN_X + TOTAL_X)
    out = []
    for s in range(2022, m.season + 1):
        d = g[g.season == s]
        for k in range(1, 23, 4):                                # refit every four weeks, on games already played
            w = d[(d.week >= k) & (d.week < k + 4)]
            if len(w):
                m.fit(before=w.gameday.min()); out.append(w.assign(ours=m.mm.raw(w), blend=m.mm.predict(w)))
    d = pd.concat(out)[["game_id", "season", "week", "result", "spread_line", "ours", "blend"]]
    n = pd.read_csv(sys.argv[1]); n["game_id"] = n.game_id.str.replace("OAK", "LV").str.replace("LAR", "LA")
    n = n.drop_duplicates("game_id", keep="last").assign(nf=-n.home_line_pre_regression, nf_pub=-n.home_closing_line_rounded_nfelo, open=-n.home_line_open)
    a = d.merge(n[["game_id", "nf", "nf_pub", "open"]], on="game_id", how="left"); print(len(a), "games;", a.nf.isna().sum(), "without an nfelo number", a.groupby("season").size().to_dict())
    a = a.dropna(subset=["nf"]); a["avg"] = (a.ours + a.nf) / 2
    print("\naverage miss, points:", {c: round((a[c] - a.result).abs().mean(), 2) for c in ("spread_line", "open", "ours", "nf", "nf_pub", "avg", "blend")})
    X = np.c_[np.ones(len(a)), a.spread_line, a.ours - a.spread_line, a.nf - a.spread_line]; b, *_ = np.linalg.lstsq(X, a.result, rcond=None)
    r = a.result - X @ b; se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * r.var()); print("extra info beyond the line (1 = all of it):", "ours %.2f ±%.2f, nfelo %.2f ±%.2f" % (b[2], 1.96 * se[2], b[3], 1.96 * se[3]))

    def ats(q, side, line):
        x = (q.result - q[line]) * side; w, l_ = (x > 0).sum(), (x < 0).sum()
        return f"{w}-{l_} {w / max(w + l_, 1):.1%} (±{98 / np.sqrt(max(w + l_, 1)):.0f})"
    for line in ("spread_line", "open"):
        print(f"\nagainst the {'closing' if line == 'spread_line' else 'opening'} line; 52.4% breaks even at -110")
        for th in (0, 1.5, 3):
            q = a[(a.ours - a[line]).abs() > th].dropna(subset=[line]); s = np.sign(q.ours - q[line]); y = np.sign(q.nf - q[line])
            print(f"our gap > {th}: all {ats(q, s, line)} | nfelo agrees {ats(q[s == y], s[s == y], line)} | disagrees {ats(q[s == -y], s[s == -y], line)} | nfelo right on the line {(y == 0).sum()}")
        for th in (0, 1.5, 3):
            q = a[(a.nf - a[line]).abs() > th].dropna(subset=[line]); print(f"nfelo alone, gap > {th}: {ats(q, np.sign(q.nf - q[line]), line)}")
        q = a[((a.ours - a[line]).abs() > 1.5)].dropna(subset=[line]); s = np.sign(q.ours - q[line]); y = np.sign(q.nf - q[line])
        print("agree, by season:", {int(k): ats(v, s[v.index], line) for k, v in q[s == y].groupby("season")})
        print("disagree, by season:", {int(k): ats(v, s[v.index], line) for k, v in q[s == -y].groupby("season")})
