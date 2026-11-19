# Player props backtest, 2013–2026 (20,000 sims)
_Run 2026-11-19. Walk-forward: every player-game projected using only earlier data (2012 = warm-up). ~536k player-stat projections. Baseline = the player's recent per-game average._

| Prop | 2013–17 | 2018–21 | 2022–26 | All | Went over median | Inside 80% range |
|---|---|---|---|---|---|---|
| QB pass yds | +8% | +6% | +8% | **+8%** | 53% | 86% |
| QB completions | +9% | +9% | +11% | **+10%** | 43% (+7% pushes) | 82% |
| QB rush yds | −12% | −11% | −5% | **−9%** | 42% | 87% |
| RB rush yds | +1% | +4% | +3% | +3% | 44% | 75% |
| RB carries | +4% | +6% | +5% | +5% | 44% (+7% pushes) | 72% |
| RB rec yds | +1% | +2% | +1% | +1% | 46% | 78% |
| WR rec yds | +0% | +1% | +2% | +1% | 49% | 79% |
| WR receptions | −1% | −0% | +1% | −0% | 39% (+17% pushes) | 83% |
| TE rec yds | +0% | +1% | +1% | +0% | 48% | 79% |

_% = how much smaller the model's average miss is vs. the recent-average baseline. Targets: 50% over median (excluding pushes), 80% inside range._

**Anytime TD calibration (all 14 seasons):** 5%→6%, 15%→15%, 25%→25%, 34%→35%, 44%→45%, 54%→56%, 64%→62%. Excellent.

## Takeaways
- **Trust:** QB passing yards and completions (better than recent avg in **all 14 seasons**, +5% to +11%), RB carries, and anytime-TD %.
- **Ignore:** QB rushing yards. Worse than a recent average in every era.
- **Shade down:** RB rushing yards (projects ~2 yds high; only 44% go over the median) and RB carries. RB ranges are too narrow (72–75% vs 80%).
- **WR/TE yardage:** essentially equal to a recent average (better in 11 of 14 seasons, but only by −1% to +3%). Medians and ranges are well calibrated, so the value is the P(over) at a given line, not beating recent form.
- Receptions' low "over median" is whole-number pushes, not bias (average miss ≈ 0). Half-point lines avoid it.
- Opponent/game-script adjustments are real but modest (e.g. Chase rec yds 92 vs. DEN's pass D, 104 vs. TEN's).
