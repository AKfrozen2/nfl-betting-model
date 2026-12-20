## NHL grading
### NHL props
_1070 graded · 13 void (didn't play) · market-adjusted side (% the bot showed) · pushes excluded_

|                       |   lines | hit_rate   |
|:----------------------|--------:|:-----------|
| ('assists', '<55%')   |      42 | 38%        |
| ('assists', '55–60%') |      52 | 63%        |
| ('assists', '60%+')   |     172 | 66%        |
| ('goals', '<55%')     |       2 | 50%        |
| ('goals', '55–60%')   |       4 | 25%        |
| ('goals', '60%+')     |     254 | 71%        |
| ('points', '<55%')    |     135 | 52%        |
| ('points', '55–60%')  |      79 | 65%        |
| ('points', '60%+')    |      50 | 74%        |
| ('saves', '<55%')     |      16 | 69%        |
| ('saves', '55–60%')   |       9 | 56%        |
| ('saves', '60%+')     |       6 | 33%        |
| ('sog', '<55%')       |      73 | 71%        |
| ('sog', '55–60%')     |     118 | 61%        |
| ('sog', '60%+')       |      58 | 59%        |

**Money test at your multipliers**

| version                 |   bets | hit   |   units | per bet   |
|:------------------------|-------:|:------|--------:|:----------|
| Market-adjusted (shown) |     16 | 50%   |    -2.1 | -12.9%    |
| Model alone             |    164 | 57%   |    -1.8 | -1.1%     |

**🏒 Sat Dec 19 NHL props:** 193–101 on the bot's side · edges 2–3, -1.2 units
❌ Michael DiPietro saves 27.5 → 34  
✅ Jacob Markstrom saves 23.5 → 30  
✅ Stuart Skinner saves 22.5 → 19  
❌ Anthony Cirelli goals 0.5 → 0  
❌ Anthony Stolarz saves 21.5 → 27  

### NHL game lines
_109 graded_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |      55 | 58%              |
| spread |      27 | 67%              |
| total  |      27 | 63%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       54 |     0.6407 |     22 |     2.2 | +10.1%    |
| since it started | shadow    |       54 |     0.6421 |      4 |     0.7 | +18.0%    |
| all logged lines | live      |       54 |     0.6407 |     22 |     2.2 | +10.1%    |
| all logged lines | shadow    |       54 |     0.6421 |      4 |     0.7 | +18.0%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nhl_goalie`:** NHL game lines with goalie quality: the goalie Underdog lists for saves is the starter, and each team's goals scale by the opposing goalie's save rate (live ignores goalies) · started 2026-12-18

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       48 |     0.6537 |     15 |     0.5 | +3.4%     |
| since it started | shadow    |       48 |     0.683  |     14 |    -6.1 | -43.9%    |
| all logged lines | live      |       48 |     0.6537 |     15 |     0.5 | +3.4%     |
| all logged lines | shadow    |       48 |     0.683  |     14 |    -6.1 | -43.9%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

### 📒 NHL paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-19) | 15 | 8–7 | +0.8 | +5.4% |
|   · props | 5 | 2–3 | -1.2 | -23.4% |
|   · game lines | 10 | 6–4 | +2.0 | +19.8% |
| All graded | 55 | 30–25 | +3.1 | +5.6% |
|   · props | 16 | 8–8 | -2.1 | -12.9% |
|   · game lines | 39 | 22–17 | +5.2 | +13.2% |
| ⚠️ EV over +30% (not in totals) | 2 | 1–1 | +0.1 | +5.5% |

