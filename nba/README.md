# NBA player projections (v1, in progress)

Projection-only (no odds). Data: sportsdataverse / hoopR box scores (GitHub-hosted, updated daily; not blocked like stats.nba.com).

**Model:** projected minutes (recent minutes; active players share 240, teammates absorb missing minutes, capped)
× per-minute rates (20-game halflife, light shrink to position) × game pace × opponent allowed rates (damped 50%),
anchored at half-strength to the team's projected totals (usage shifts when a star sits).
Outcomes are negative-binomial per stat, with a small median calibration.

**Backtest (holdout 2024-25 → 2026-27 to date, ~37k player-games with 20+ projected minutes):**

| Stat | Better than last-10 avg | Over median (target 50%) | Inside 80% range |
|---|---|---|---|
| Points | +4.5% | 49.7% | 81% |
| Rebounds | +3.6% | 49.4% | 88% |
| Assists | +4.0% | 48.4% | 90% |
| 3PM | +2.8% | 49.4% | 93% |
| PRA | +5.0% | 50.2% | 82% |

Next: daily GitHub Actions run (ESPN injury list → active players → today's projections → Discord + GitHub post),
line bot for NBA stats (pts, reb, ast, 3pm, pra, pr, pa, ra, stocks), and Underdog line logging + grading.
