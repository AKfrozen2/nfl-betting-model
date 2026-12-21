## NHL grading
### NHL props
_1311 graded · 15 void (didn't play) · market-adjusted side (% the bot showed) · pushes excluded_

|                       |   lines | hit_rate   |
|:----------------------|--------:|:-----------|
| ('assists', '<55%')   |      51 | 37%        |
| ('assists', '55–60%') |      67 | 60%        |
| ('assists', '60%+')   |     207 | 68%        |
| ('goals', '<55%')     |       4 | 25%        |
| ('goals', '55–60%')   |       7 | 57%        |
| ('goals', '60%+')     |     307 | 72%        |
| ('points', '<55%')    |     168 | 52%        |
| ('points', '55–60%')  |      90 | 62%        |
| ('points', '60%+')    |      65 | 75%        |
| ('saves', '<55%')     |      19 | 74%        |
| ('saves', '55–60%')   |      11 | 55%        |
| ('saves', '60%+')     |       7 | 29%        |
| ('sog', '<55%')       |      95 | 66%        |
| ('sog', '55–60%')     |     143 | 60%        |
| ('sog', '60%+')       |      70 | 59%        |

**Money test at your multipliers**

| version                 |   bets | hit   |   units | per bet   |
|:------------------------|-------:|:------|--------:|:----------|
| Market-adjusted (shown) |     17 | 47%   |    -3.1 | -18.0%    |
| Model alone             |    193 | 55%   |    -8.7 | -4.5%     |

**🏒 Sun Dec 20 NHL props:** 151–90 on the bot's side · edges 0–1, -1.0 units
❌ Jeremy Swayman saves 23.5 → 26  

### NHL game lines
_133 graded_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |      67 | 57%              |
| spread |      33 | 67%              |
| total  |      33 | 64%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       66 |     0.648  |     26 |    -0.3 | -1.2%     |
| since it started | shadow    |       66 |     0.6454 |      5 |    -0.3 | -5.6%     |
| all logged lines | live      |       66 |     0.648  |     26 |    -0.3 | -1.2%     |
| all logged lines | shadow    |       66 |     0.6454 |      5 |    -0.3 | -5.6%     |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nhl_goalie`:** NHL game lines with goalie quality: the goalie Underdog lists for saves is the starter, and each team's goals scale by the opposing goalie's save rate (live ignores goalies) · started 2026-12-18

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       68 |     0.674  |     21 |    -4   | -19.1%    |
| since it started | shadow    |       68 |     0.6924 |     16 |    -8.1 | -50.9%    |
| all logged lines | live      |       68 |     0.674  |     21 |    -4   | -19.1%    |
| all logged lines | shadow    |       68 |     0.6924 |     16 |    -8.1 | -50.9%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

### 📒 NHL paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-20) | 7 | 1–6 | -5.5 | -79.0% |
|   · props | 1 | 0–1 | -1.0 | -100.0% |
|   · game lines | 6 | 1–5 | -4.5 | -75.5% |
| All graded | 62 | 31–31 | -2.4 | -3.9% |
|   · props | 17 | 8–9 | -3.1 | -18.0% |
|   · game lines | 45 | 23–22 | +0.6 | +1.4% |
| ⚠️ EV over +30% (not in totals) | 2 | 1–1 | +0.1 | +5.5% |

