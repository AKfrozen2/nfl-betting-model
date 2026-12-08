# CLV & results report
_Updated 2026-12-08 16:00 UTC · 43 games with a closing snapshot._

**How to read:** `avg_clv_ev` > 0 means your Tuesday prices beat the closing line on average. Over 100+ bets, that is the strongest evidence of a real edge. `units`/`roi` need thousands of bets to mean much.

## Live picks (what v1.1 actually bets)
| mkt    |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:-------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| totals |  8.000 |            0.750 |          0.500 |        0.005 |    8.000 |  -0.309 | -0.039 |

## Shadow picks (EV ≥ 3%, all markets: is the model finding early value anywhere?)
| mkt     |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:--------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| h2h     | 10.000 |          nan     |          0.600 |        0.036 |   10.000 |   3.660 |  0.366 |
| spreads |  4.000 |            1.500 |          0.750 |        0.064 |    4.000 |   1.724 |  0.431 |
| totals  |  8.000 |            0.750 |          0.500 |        0.005 |    8.000 |  -0.309 | -0.039 |

## Baseline: every side logged (should average ≈ −vig; a sanity check on the CLV math)
| mkt     |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:--------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| h2h     | 86.000 |          nan     |          0.349 |       -0.016 |   86.000 |  -2.012 | -0.023 |
| spreads | 86.000 |            0.081 |          0.337 |       -0.029 |   86.000 |  -5.103 | -0.059 |
| totals  | 86.000 |            0.180 |          0.372 |       -0.030 |   86.000 |  -4.503 | -0.052 |

## Live picks by week
|            |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:-----------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| (2026, 11) |  2.000 |            0.250 |          0.500 |       -0.000 |    2.000 |  -0.038 | -0.019 |
| (2026, 12) |  3.000 |            0.500 |          0.667 |       -0.008 |    3.000 |  -1.074 | -0.358 |
| (2026, 13) |  3.000 |            1.333 |          0.333 |        0.023 |    3.000 |   0.803 |  0.268 |