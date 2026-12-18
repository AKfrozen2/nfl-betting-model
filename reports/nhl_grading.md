## NHL grading
### NHL props
_533 graded · 5 void (didn't play) · market-adjusted side (% the bot showed) · pushes excluded_

|                       |   lines | hit_rate   |
|:----------------------|--------:|:-----------|
| ('assists', '<55%')   |      21 | 43%        |
| ('assists', '55–60%') |      27 | 63%        |
| ('assists', '60%+')   |      90 | 68%        |
| ('goals', '<55%')     |       1 | 0%         |
| ('goals', '55–60%')   |       2 | 0%         |
| ('goals', '60%+')     |     131 | 71%        |
| ('points', '<55%')    |      67 | 54%        |
| ('points', '55–60%')  |      35 | 57%        |
| ('points', '60%+')    |      24 | 75%        |
| ('saves', '<55%')     |       6 | 50%        |
| ('saves', '55–60%')   |       5 | 60%        |
| ('saves', '60%+')     |       4 | 25%        |
| ('sog', '<55%')       |      37 | 65%        |
| ('sog', '55–60%')     |      52 | 67%        |
| ('sog', '60%+')       |      31 | 55%        |

**Money test at your multipliers**

| version                 |   bets | hit   |   units | per bet   |
|:------------------------|-------:|:------|--------:|:----------|
| Market-adjusted (shown) |     10 | 60%   |     0.1 | +1.1%     |
| Model alone             |    108 | 66%   |    17.6 | +16.3%    |

**🏒 Thu Dec 17 NHL props:** 104–58 on the bot's side · edges 1–1, -0.4 units
❌ Zach Werenski assists 0.5 → 1  
✅ Jake Guentzel points 1.5 → 1  

### NHL game lines
_53 graded_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |      27 | 59%              |
| spread |      13 | 69%              |
| total  |      13 | 46%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       26 |     0.6509 |     12 |     2   | +16.9%    |
| since it started | shadow    |       26 |     0.6511 |      2 |     1.1 | +56.5%    |
| all logged lines | live      |       26 |     0.6509 |     12 |     2   | +16.9%    |
| all logged lines | shadow    |       26 |     0.6511 |      2 |     1.1 | +56.5%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

### 📒 NHL paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-17) | 8 | 4–4 | -0.5 | -6.6% |
|   · props | 2 | 1–1 | -0.4 | -21.0% |
|   · game lines | 6 | 3–3 | -0.1 | -1.8% |
| All graded | 32 | 19–13 | +5.1 | +16.1% |
|   · props | 10 | 6–4 | +0.1 | +1.1% |
|   · game lines | 22 | 13–9 | +5.0 | +22.9% |
| ⚠️ EV over +30% (not in totals) | 1 | 1–0 | +1.1 | +111.0% |

