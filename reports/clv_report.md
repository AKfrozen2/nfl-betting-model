# CLV & results report
_Updated 2026-11-24 19:14 UTC · 13 games with a closing snapshot._

**How to read:** `avg_clv_ev` > 0 means your Tuesday prices beat the closing line on average. Over 100+ bets, that is the strongest evidence of a real edge. `units`/`roi` need thousands of bets to mean much.

## Live picks (what v1.1 actually bets)
| mkt    |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:-------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| totals |  2.000 |            0.250 |          0.500 |       -0.000 |    2.000 |  -0.038 | -0.019 |

## Shadow picks (EV ≥ 3%, all markets: is the model finding early value anywhere?)
| mkt     |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:--------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| h2h     |  2.000 |          nan     |          0.500 |        0.032 |    2.000 |  -2.000 | -1.000 |
| spreads |  1.000 |            1.000 |          1.000 |        0.019 |    1.000 |  -1.000 | -1.000 |
| totals  |  2.000 |            0.250 |          0.500 |       -0.000 |    2.000 |  -0.038 | -0.019 |

## Baseline: every side logged (should average ≈ −vig; a sanity check on the CLV math)
| mkt     |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:--------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| h2h     | 26.000 |          nan     |          0.192 |       -0.024 |   26.000 |  -2.416 | -0.093 |
| spreads | 26.000 |            0.173 |          0.308 |       -0.029 |   26.000 |  -1.290 | -0.050 |
| totals  | 26.000 |            0.096 |          0.308 |       -0.029 |   26.000 |  -1.816 | -0.070 |

## Live picks by week
|            |   bets |   avg_points_clv |   beat_close_% |   avg_clv_ev |   graded |   units |    roi |
|:-----------|-------:|-----------------:|---------------:|-------------:|---------:|--------:|-------:|
| (2026, 11) |  2.000 |            0.250 |          0.500 |       -0.000 |    2.000 |  -0.038 | -0.019 |