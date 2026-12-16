## NHL grading
### NHL props
_228 graded · 1 void (didn't play) · market-adjusted side (% the bot showed) · pushes excluded_

|                       |   lines | hit_rate   |
|:----------------------|--------:|:-----------|
| ('assists', '<55%')   |       9 | 33%        |
| ('assists', '55–60%') |      15 | 67%        |
| ('assists', '60%+')   |      36 | 64%        |
| ('goals', '55–60%')   |       1 | 0%         |
| ('goals', '60%+')     |      56 | 64%        |
| ('points', '<55%')    |      31 | 48%        |
| ('points', '55–60%')  |      18 | 50%        |
| ('points', '60%+')    |      10 | 60%        |
| ('saves', '<55%')     |       3 | 33%        |
| ('saves', '55–60%')   |       5 | 60%        |
| ('saves', '60%+')     |       3 | 33%        |
| ('sog', '<55%')       |       8 | 75%        |
| ('sog', '55–60%')     |      22 | 77%        |
| ('sog', '60%+')       |      11 | 45%        |

**Money test at your multipliers**

| version                 |   bets | hit   |   units | per bet   |
|:------------------------|-------:|:------|--------:|:----------|
| Market-adjusted (shown) |      3 | 67%   |     0.8 | +25.7%    |
| Model alone             |     47 | 70%   |    13.1 | +27.9%    |

**🏒 Tue Dec 15 NHL props:** 135–93 on the bot's side · edges 2–1, +0.8 units
✅ Jacob Markstrom saves 21.5 → 32  
❌ Pyotr Kochetkov saves 20.5 → 15  
✅ Jet Greaves saves 28.5 → 9  

### NHL game lines
_24 graded_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |      12 | 50%              |
| spread |       6 | 83%              |
| total  |       6 | 17%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       12 |     0.6106 |      6 |     0.9 | +14.8%    |
| since it started | shadow    |       12 |     0.6168 |      1 |     0.4 | +42.0%    |
| all logged lines | live      |       12 |     0.6106 |      6 |     0.9 | +14.8%    |
| all logged lines | shadow    |       12 |     0.6168 |      1 |     0.4 | +42.0%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

### 📒 NHL paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-15) | 13 | 9–4 | +5.1 | +39.5% |
|   · props | 3 | 2–1 | +0.8 | +25.7% |
|   · game lines | 10 | 7–3 | +4.4 | +43.6% |
| All graded | 13 | 9–4 | +5.1 | +39.5% |
|   · props | 3 | 2–1 | +0.8 | +25.7% |
|   · game lines | 10 | 7–3 | +4.4 | +43.6% |
| ⚠️ EV over +30% (not in totals) | 1 | 1–0 | +1.1 | +111.0% |

