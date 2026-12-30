# CLV & results report
_Updated 2026-12-30 20:23 UTC · 86 games with a closing snapshot._

**How to read:** `avg_clv_ev` > 0 means your Tuesday prices beat the closing line on average. Over 100+ bets, that is the strongest evidence of a real edge. `units`/`roi` need thousands of bets to mean much.

## Live picks (what v1.1 actually bets)
| mkt    |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:-------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| totals | 18.000 |            0.500 |          0.333 |       -0.005 |   18.000 |  -4.520 | -0.251 |

## Shadow picks (EV ≥ 3%, all markets: is the model finding early value anywhere?)
| mkt     |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:--------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| h2h     | 18.000 |          nan     |          0.500 |        0.028 |   18.000 |  -2.615 | -0.145 |
| spreads |  9.000 |            0.833 |          0.556 |        0.011 |    9.000 |  -3.276 | -0.364 |
| totals  | 18.000 |            0.500 |          0.333 |       -0.005 |   18.000 |  -4.520 | -0.251 |

## Baseline: every side logged (should average ≈ −vig; a sanity check on the CLV math)
| mkt     |    bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:--------|--------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| h2h     | 172.000 |          nan     |          0.320 |       -0.020 |  172.000 |  -5.417 | -0.031 |
| spreads | 172.000 |            0.078 |          0.297 |       -0.030 |  172.000 |  -9.407 | -0.055 |
| totals  | 172.000 |            0.151 |          0.331 |       -0.030 |  172.000 |  -7.720 | -0.045 |

## Live picks by week
|            |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:-----------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| (2026, 11) |  2.000 |            0.250 |          0.000 |       -0.000 |    2.000 |  -0.038 | -0.019 |
| (2026, 12) |  3.000 |            0.500 |          0.667 |       -0.008 |    3.000 |  -1.074 | -0.358 |
| (2026, 13) |  3.000 |            1.333 |          0.333 |        0.024 |    3.000 |   0.803 |  0.268 |
| (2026, 14) |  3.000 |            1.000 |          0.667 |        0.046 |    3.000 |  -3.000 | -1.000 |
| (2026, 15) |  3.000 |            0.667 |          0.333 |       -0.010 |    3.000 |  -1.091 | -0.364 |
| (2026, 16) |  4.000 |           -0.500 |          0.000 |       -0.059 |    4.000 |  -0.120 | -0.030 |