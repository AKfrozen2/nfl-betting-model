# CLV & results report
_Updated 2026-12-15 16:16 UTC · 58 games with a closing snapshot._

**How to read:** `avg_clv_ev` > 0 means your Tuesday prices beat the closing line on average. Over 100+ bets, that is the strongest evidence of a real edge. `units`/`roi` need thousands of bets to mean much.

## Live picks (what v1.1 actually bets)
| mkt    |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:-------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| totals | 11.000 |            0.818 |          0.545 |        0.017 |   11.000 |  -3.309 | -0.301 |

## Shadow picks (EV ≥ 3%, all markets: is the model finding early value anywhere?)
| mkt     |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:--------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| h2h     | 16.000 |          nan     |          0.500 |        0.020 |   16.000 |  -0.615 | -0.038 |
| spreads |  7.000 |            1.000 |          0.571 |        0.024 |    7.000 |  -1.276 | -0.182 |
| totals  | 11.000 |            0.818 |          0.545 |        0.017 |   11.000 |  -3.309 | -0.301 |

## Baseline: every side logged (should average ≈ −vig; a sanity check on the CLV math)
| mkt     |    bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:--------|--------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| h2h     | 116.000 |          nan     |          0.328 |       -0.018 |  116.000 |  -6.421 | -0.055 |
| spreads | 116.000 |            0.082 |          0.328 |       -0.030 |  116.000 |  -6.325 | -0.055 |
| totals  | 116.000 |            0.155 |          0.336 |       -0.030 |  116.000 |  -6.649 | -0.057 |

## Live picks by week
|            |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:-----------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| (2026, 11) |  2.000 |            0.250 |          0.500 |       -0.000 |    2.000 |  -0.038 | -0.019 |
| (2026, 12) |  3.000 |            0.500 |          0.667 |       -0.008 |    3.000 |  -1.074 | -0.358 |
| (2026, 13) |  3.000 |            1.333 |          0.333 |        0.023 |    3.000 |   0.803 |  0.268 |
| (2026, 14) |  3.000 |            1.000 |          0.667 |        0.046 |    3.000 |  -3.000 | -1.000 |