# CLV & results report
_Updated 2026-11-25 17:48 UTC · 29 games with a closing snapshot._

**How to read:** `avg_clv_ev` > 0 means your Tuesday prices beat the closing line on average. Over 100+ bets, that is the strongest evidence of a real edge. `units`/`roi` need thousands of bets to mean much.

## Live picks (what v1.1 actually bets)
| mkt    |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:-------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| totals |  5.000 |            0.200 |          0.200 |       -0.016 |    2.000 |  -0.038 | -0.019 |

## Shadow picks (EV ≥ 3%, all markets: is the model finding early value anywhere?)
| mkt     |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:--------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| h2h     |  6.000 |          nan     |          0.500 |        0.017 |    2.000 |  -2.000 | -1.000 |
| spreads |  3.000 |            0.583 |          0.667 |        0.003 |    1.000 |  -1.000 | -1.000 |
| totals  |  5.000 |            0.200 |          0.200 |       -0.016 |    2.000 |  -0.038 | -0.019 |

## Baseline: every side logged (should average ≈ −vig; a sanity check on the CLV math)
| mkt     |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:--------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| h2h     | 58.000 |          nan     |          0.190 |       -0.022 |   26.000 |  -2.416 | -0.093 |
| spreads | 58.000 |            0.069 |          0.207 |       -0.029 |   26.000 |  -1.290 | -0.050 |
| totals  | 58.000 |            0.172 |          0.190 |       -0.030 |   26.000 |  -1.816 | -0.070 |

## Live picks by week
|            |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |     roi |
|:-----------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|--------:|
| (2026, 11) |  2.000 |            0.250 |          0.500 |       -0.000 |    2.000 |  -0.038 |  -0.019 |
| (2026, 12) |  3.000 |            0.167 |          0.000 |       -0.027 |    0.000 |   0.000 | nan     |