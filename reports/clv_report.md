# CLV & results report
_Updated 2026-12-01 16:46 UTC · 29 games with a closing snapshot._

**How to read:** `avg_clv_ev` > 0 means your Tuesday prices beat the closing line on average. Over 100+ bets, that is the strongest evidence of a real edge. `units`/`roi` need thousands of bets to mean much.

## Live picks (what v1.1 actually bets)
| mkt    |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:-------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| totals |  5.000 |            0.400 |          0.400 |       -0.005 |    5.000 |  -1.113 | -0.223 |

## Shadow picks (EV ≥ 3%, all markets: is the model finding early value anywhere?)
| mkt     |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:--------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| h2h     |  6.000 |          nan     |          0.667 |        0.053 |    6.000 |   0.591 |  0.098 |
| spreads |  3.000 |            1.500 |          0.667 |        0.062 |    3.000 |   0.831 |  0.277 |
| totals  |  5.000 |            0.400 |          0.400 |       -0.005 |    5.000 |  -1.113 | -0.223 |

## Baseline: every side logged (should average ≈ −vig; a sanity check on the CLV math)
| mkt     |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:--------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| h2h     | 58.000 |          nan     |          0.328 |       -0.016 |   58.000 |  -4.256 | -0.073 |
| spreads | 58.000 |            0.069 |          0.328 |       -0.029 |   58.000 |  -4.073 | -0.070 |
| totals  | 58.000 |            0.172 |          0.310 |       -0.030 |   58.000 |  -3.342 | -0.058 |

## Live picks by week
|            |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:-----------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| (2026, 11) |  2.000 |            0.250 |          0.000 |       -0.000 |    2.000 |  -0.038 | -0.019 |
| (2026, 12) |  3.000 |            0.500 |          0.667 |       -0.008 |    3.000 |  -1.074 | -0.358 |