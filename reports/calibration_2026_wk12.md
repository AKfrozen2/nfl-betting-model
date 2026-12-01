# Calibration check: model vs. Underdog lines (through NFL Week 12 / NBA Nov 30)

_Run Dec 1, 2026. Every logged line with both sides priced, graded against box scores. Your entry legs (alt lines) excluded.
Probabilities scored on games they weren't fit on (leave-one-game-out)._

## NFL props: 460 lines, 25 games

| Approach | Brier (lower = better) | Log loss |
|---|---|---|
| Always 42% (base rate) | 0.244 | 0.682 |
| **Raw model** | **0.230** | 0.657 |
| Underdog's lines (no-vig) | 0.233 | 0.656 |
| Model, recalibrated | 0.232 | 0.657 |
| Model + market blend | 0.233 | 0.660 |

- The raw model is **as accurate as Underdog's lines**, and recalibrating doesn't improve it out-of-sample. **No calibration applied.**
- At the extremes the model is better calibrated than the market (model 71% bucket hit 72%; Underdog had those at 54%).
- The "under lean" was mostly right: overs hit only 42%.

**Betting the model's +EV side at your multipliers:**

| Model's EV | Lines | Won | ROI | 90% range |
|---|---|---|---|---|
| 0–5% | 89 | 63% | +1% | −14% to +15% |
| 5–15% | 95 | 58% | +4% | −12% to +19% |
| 15–30% | 69 | 67% | **+33%** | +11% to +54% |
| **30%+** | 28 | 46% | **−12%** | −40% to +19% |
| All +EV | 281 | 60% | +8% | 0% to +18% |

By batch: Thanksgiving–Friday +24%, Sunday +5%, Week 11 too few priced lines to judge.
By stat (EV 5%+): TDs (mostly "no") +41%, receptions +23%, rush yds +6%, rec yds −1%, pass yds +1%.

## NBA: 223 lines, Nov 25 + Nov 30

| Approach | Brier | Log loss |
|---|---|---|
| Raw model | 0.229 | 0.648 |
| **Underdog's lines** | **0.226** | **0.642** |

- Model's +EV side: 107 bets, 48% won, **−11% ROI** (90% range −26% to +5%).
- Cause: **minutes.** Per minute the model is right (actual/projected 1.00–1.05), but players in the projection pool played **94% of their projected minutes** (639 player-games; starters 88% in 20+ point blowouts). The rest goes to deep bench and garbage time. The earlier 3-week replay missed this because it knew who actually played.

## What changed
1. **NBA:** the projected pool now shares 228 team minutes instead of 240 (and the team-total anchor uses the same share). Projections for 18+ minute players drop 3–4%, matching the measured gap.
2. **Line bot:** EV over +30% shows ⚠️ "too big to trust: check news / role change" instead of ✅. NBA replies carry a note that the model hasn't beaten the lines yet.
3. **Line bot:** spreads and totals with two prices now show the better side (and log both prices).
4. **NFL props:** a starting QB with little history gets a typical starter's carry share (blended in over his first 4 games) instead of 0. Fixes Uiagalelei-type projections.
5. **Data:** any nflverse file that's missing or half-uploaded now falls back to CSV automatically (every loader, not just the schedule).

**Caveat:** two weeks of lines, and several strategies looked at. The NFL edge (+8% overall) is promising, not proven. The 90% range still touches zero.

## Role changes: faster carry share (added Dec 1)

Carry share now uses a 1.5-game half-life (was 4). Targets stay at 4: receivers' week-to-week targets are noisy, and a faster memory didn't help.

**Backtest: predicting next game's carries (RB/WR/TE, 45,749 player-games)**

| Carry-share memory | Error, all (fit / held-out) | Error, role shifts (fit / held-out) |
|---|---|---|
| 4 games (old) | 0.92 / 0.86 | 5.52 / 5.67 |
| 2 games | 0.89 / 0.84 | 4.73 / 4.61 |
| **1.5 games (new)** | **0.89 / 0.83** | **4.58 / 4.50** |

_Fit 2019–24, held out 2025–26. Role shift = recent usage differs from usual by 5+ touches (about 1% of games, where the big misses come from)._

**Week 12 replay, same lines, old vs new** (absolute ROI is inflated because the replay knows who played; only the comparison counts):

| Lines | Log loss old → new | Model's side won (old → new) |
|---|---|---|
| Rushing yards (72) | 0.610 → 0.579 | 71% → 81% |
| Anytime TD (130) | 0.539 → 0.532 | 87% → 88% |
| Lines the change moved 3+ pts (64) | 0.672 → 0.628 | 67% → 81% |

Example: Emmett Johnson's expected carries before Week 12 went from 7 to 11 (he got 17).
