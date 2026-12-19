## NHL grading
### NHL props
_776 graded · 9 void (didn't play) · market-adjusted side (% the bot showed) · pushes excluded_

|                       |   lines | hit_rate   |
|:----------------------|--------:|:-----------|
| ('assists', '<55%')   |      31 | 42%        |
| ('assists', '55–60%') |      38 | 63%        |
| ('assists', '60%+')   |     128 | 65%        |
| ('goals', '<55%')     |       1 | 0%         |
| ('goals', '55–60%')   |       3 | 33%        |
| ('goals', '60%+')     |     189 | 70%        |
| ('points', '<55%')    |      90 | 52%        |
| ('points', '55–60%')  |      63 | 62%        |
| ('points', '60%+')    |      32 | 72%        |
| ('saves', '<55%')     |      11 | 64%        |
| ('saves', '55–60%')   |       6 | 67%        |
| ('saves', '60%+')     |       5 | 20%        |
| ('sog', '<55%')       |      50 | 68%        |
| ('sog', '55–60%')     |      84 | 62%        |
| ('sog', '60%+')       |      45 | 58%        |

**Money test at your multipliers**

| version                 |   bets | hit   |   units | per bet   |
|:------------------------|-------:|:------|--------:|:----------|
| Market-adjusted (shown) |     11 | 55%   |    -0.9 | -8.1%     |
| Model alone             |    145 | 59%   |     5.4 | +3.7%     |

**🏒 Fri Dec 18 NHL props:** 150–93 on the bot's side · edges 0–1, -1.0 units
❌ Scott Wedgewood saves 27.5 → 30  

### NHL game lines
_77 graded_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |      39 | 67%              |
| spread |      19 | 68%              |
| total  |      19 | 53%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       38 |     0.6535 |     17 |     2.2 | +12.8%    |
| since it started | shadow    |       38 |     0.6549 |      3 |     1.7 | +57.3%    |
| all logged lines | live      |       38 |     0.6535 |     17 |     2.2 | +12.8%    |
| all logged lines | shadow    |       38 |     0.6549 |      3 |     1.7 | +57.3%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nhl_goalie`:** NHL game lines with goalie quality: the goalie Underdog lists for saves is the starter, and each team's goals scale by the opposing goalie's save rate (live ignores goalies) · started 2026-12-18

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       20 |     0.671  |      6 |    -2.5 | -41.2%    |
| since it started | shadow    |       20 |     0.6671 |      4 |    -2.4 | -60.2%    |
| all logged lines | live      |       20 |     0.671  |      6 |    -2.5 | -41.2%    |
| all logged lines | shadow    |       20 |     0.6671 |      4 |    -2.4 | -60.2%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

### 📒 NHL paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-18) | 8 | 3–5 | -2.9 | -35.8% |
|   · props | 1 | 0–1 | -1.0 | -100.0% |
|   · game lines | 7 | 3–4 | -1.9 | -26.6% |
| All graded | 40 | 22–18 | +2.3 | +5.7% |
|   · props | 11 | 6–5 | -0.9 | -8.1% |
|   · game lines | 29 | 16–13 | +3.2 | +11.0% |
| ⚠️ EV over +30% (not in totals) | 2 | 1–1 | +0.1 | +5.5% |

