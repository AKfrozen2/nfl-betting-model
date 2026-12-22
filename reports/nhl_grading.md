## NHL grading: one page

### Projections vs. box scores
_Skaters who played, goalies who started. avg miss: lower is better. Goals, assists and points are small whole numbers, so their ranges can't land right on 80% / 90%._

| stat          |   players |   avg_projected |   avg_actual |   avg_miss | inside_80   | inside_90   |
|:--------------|----------:|----------------:|-------------:|-----------:|:------------|:------------|
| Shots on goal |      1848 |            1.55 |         1.61 |       1.01 | 93%         | 97%         |
| Goals         |      1848 |            0.18 |         0.17 |       0.28 | 97%         | 98%         |
| Assists       |      1848 |            0.3  |         0.29 |       0.41 | 97%         | 98%         |
| Points        |      1848 |            0.48 |         0.46 |       0.53 | 96%         | 98%         |
| Saves         |       102 |           23.61 |        24.55 |       5.91 | 79%         | 88%         |

### 📒 NHL paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-21) | 6 | 4–2 | +2.7 | +45.3% |
|   · props | 0 | – | – | – |
|   · game lines | 6 | 4–2 | +2.7 | +45.3% |
| All graded | 68 | 35–33 | +0.3 | +0.4% |
|   · props | 17 | 8–9 | -3.1 | -18.0% |
|   · game lines | 51 | 27–24 | +3.4 | +6.6% |
| ⚠️ EV over +30% (not in totals) | 2 | 1–1 | +0.1 | +5.5% |

### 🧪 Shadow tests
- `game_market50`: about even after 76 lines (error 0.642 vs 0.642 live)
- `nhl_goalie`: behind live after 76 lines (error 0.689 vs 0.672 live)
_Promoted only after a few hundred graded lines, and only if it is more accurate._

<details><summary>Appendix: every table and last night's lines</summary>

### NHL props
_1506 graded · 19 void (didn't play) · market-adjusted side (% the bot showed) · pushes excluded_

|                       |   lines | hit_rate   |
|:----------------------|--------:|:-----------|
| ('assists', '<55%')   |      59 | 39%        |
| ('assists', '55–60%') |      74 | 61%        |
| ('assists', '60%+')   |     240 | 69%        |
| ('goals', '<55%')     |       4 | 25%        |
| ('goals', '55–60%')   |       7 | 57%        |
| ('goals', '60%+')     |     355 | 71%        |
| ('points', '<55%')    |     196 | 52%        |
| ('points', '55–60%')  |     103 | 64%        |
| ('points', '60%+')    |      72 | 76%        |
| ('saves', '<55%')     |      21 | 67%        |
| ('saves', '55–60%')   |      12 | 58%        |
| ('saves', '60%+')     |       7 | 29%        |
| ('sog', '<55%')       |     108 | 62%        |
| ('sog', '55–60%')     |     170 | 58%        |
| ('sog', '60%+')       |      78 | 59%        |

**Money test at your multipliers**

| version                 |   bets | hit   |   units | per bet   |
|:------------------------|-------:|:------|--------:|:----------|
| Market-adjusted (shown) |     17 | 47%   |    -3.1 | -18.0%    |
| Model alone             |    212 | 58%   |     5   | +2.4%     |

**🏒 Mon Dec 21 NHL props:** 117–78 on the bot's side

### NHL game lines
_153 graded_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |      77 | 52%              |
| spread |      38 | 68%              |
| total  |      38 | 63%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       76 |     0.6416 |     30 |     1.3 | +4.3%     |
| since it started | shadow    |       76 |     0.6417 |      6 |     0.6 | +9.2%     |
| all logged lines | live      |       76 |     0.6416 |     30 |     1.3 | +4.3%     |
| all logged lines | shadow    |       76 |     0.6417 |      6 |     0.6 | +9.2%     |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nhl_goalie`:** NHL game lines with goalie quality: the goalie Underdog lists for saves is the starter, and each team's goals scale by the opposing goalie's save rate (live ignores goalies) · started 2026-12-18

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       76 |     0.6716 |     22 |      -3 | -13.8%    |
| since it started | shadow    |       76 |     0.6888 |     18 |      -6 | -33.4%    |
| all logged lines | live      |       76 |     0.6716 |     22 |      -3 | -13.8%    |
| all logged lines | shadow    |       76 |     0.6888 |     18 |      -6 | -33.4%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._


</details>
