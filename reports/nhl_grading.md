## NHL grading
### NHL props
_371 graded · 4 void (didn't play) · market-adjusted side (% the bot showed) · pushes excluded_

|                       |   lines | hit_rate   |
|:----------------------|--------:|:-----------|
| ('assists', '<55%')   |      17 | 35%        |
| ('assists', '55–60%') |      20 | 60%        |
| ('assists', '60%+')   |      61 | 70%        |
| ('goals', '<55%')     |       1 | 0%         |
| ('goals', '55–60%')   |       1 | 0%         |
| ('goals', '60%+')     |      92 | 71%        |
| ('points', '<55%')    |      45 | 51%        |
| ('points', '55–60%')  |      21 | 57%        |
| ('points', '60%+')    |      20 | 75%        |
| ('saves', '<55%')     |       4 | 50%        |
| ('saves', '55–60%')   |       5 | 60%        |
| ('saves', '60%+')     |       4 | 25%        |
| ('sog', '<55%')       |      23 | 65%        |
| ('sog', '55–60%')     |      40 | 68%        |
| ('sog', '60%+')       |      17 | 53%        |

**Money test at your multipliers**

| version                 |   bets | hit   |   units | per bet   |
|:------------------------|-------:|:------|--------:|:----------|
| Market-adjusted (shown) |      8 | 62%   |     0.5 | +6.6%     |
| Model alone             |     75 | 67%   |    14.3 | +19.1%    |

**🏒 Wed Dec 16 NHL props:** 98–45 on the bot's side · edges 3–2, -0.2 units
❌ Dylan Garand saves 24.5 → 26  
✅ Jack Eichel points 1.5 → 0  
❌ Leo Carlsson assists 0.5 → 1  
✅ Leo Carlsson points 1.5 → 1  
✅ Cutter Gauthier points 1.5 → 1  

### NHL game lines
_40 graded_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |      20 | 60%              |
| spread |      10 | 60%              |
| total  |      10 | 50%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       20 |     0.6673 |      9 |     1.7 | +19.4%    |
| since it started | shadow    |       20 |     0.6658 |      1 |     0.4 | +42.0%    |
| all logged lines | live      |       20 |     0.6673 |      9 |     1.7 | +19.4%    |
| all logged lines | shadow    |       20 |     0.6658 |      1 |     0.4 | +42.0%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

### 📒 NHL paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-16) | 11 | 6–5 | +0.6 | +5.0% |
|   · props | 5 | 3–2 | -0.2 | -4.8% |
|   · game lines | 6 | 3–3 | +0.8 | +13.2% |
| All graded | 24 | 15–9 | +5.7 | +23.7% |
|   · props | 8 | 5–3 | +0.5 | +6.6% |
|   · game lines | 16 | 10–6 | +5.1 | +32.2% |
| ⚠️ EV over +30% (not in totals) | 1 | 1–0 | +1.1 | +111.0% |

