## Your logged game lines
_275 graded (2 pushes). Break-even at -110 is 52.4%._

|                      |   lines | model_hit_rate   |
|:---------------------|--------:|:-----------------|
| ('ml', '<55%')       |       6 | 33%              |
| ('ml', '55–60%')     |      13 | 85%              |
| ('ml', '60%+')       |     110 | 69%              |
| ('spread', '<55%')   |      59 | 42%              |
| ('spread', '55–60%') |      15 | 20%              |
| ('spread', '60%+')   |       3 | 67%              |
| ('total', '<55%')    |      51 | 41%              |
| ('total', '55–60%')  |      13 | 46%              |
| ('total', '60%+')    |       3 | 33%              |

**Week 16:** ✅ HOU ML · ✅ PHI ML · ❌ HOU -6.5 · ❌ HOU@PHI over 35.5 · ✅ GB ML · ✅ CHI ML · ✅ GB +3.5 · ✅ GB@CHI over 48.5 · ✅ BUF ML · ✅ DEN ML · ❌ BUF -3.5 · ✅ BUF@DEN over 53.5 · ✅ LA ML · ✅ SEA ML · ✅ LA +3.5 · ❌ LA@SEA over 39.5 · ✅ CIN ML · ✅ IND ML · ❌ CIN -9.5 · ❌ CIN@IND over 53.5 · ❌ WAS ML · ❌ MIN ML · ❌ WAS +6.5 · ❌ WAS@MIN over 42.5 · ✅ NE ML · ✅ NYJ ML · ✅ NE +2.5 · ✅ NE@NYJ over 41.5 · ✅ CLE ML · ✅ BAL ML · ✅ CLE +3.5 · ❌ CLE@BAL over 42.5 · ✅ CAR ML · ✅ PIT ML · ❌ CAR -3.5 · ❌ CAR@PIT over 42.5

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       50 |     0.7036 |      5 |     0.7 | +14.2%    |
| since it started | shadow    |       50 |     0.7033 |      0 |     0   | –         |
| all logged lines | live      |      106 |     0.7119 |     14 |    -2.5 | -17.9%    |
| all logged lines | shadow    |      106 |     0.7057 |      0 |     0   | –         |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nfl_nfelo`:** NFL spreads: no edge when nfelo's spread (nfeloapp.com, before it mixes in the market) is on the other side of Underdog's number from our pick · started 2026-12-22

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |        9 |     0.7106 |      0 |       0 | –         |
| since it started | shadow    |        9 |     0.7106 |      0 |       0 | –         |
| all logged lines | live      |        9 |     0.7106 |      0 |       0 | –         |
| all logged lines | shadow    |        9 |     0.7106 |      0 |       0 | –         |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._
