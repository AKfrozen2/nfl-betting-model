## NBA grading
### Projections vs. box scores (players projected 18+ min)
_Targets: over median ≈ 50%, inside 80% range ≈ 80%, inside 90% range ≈ 90% (85% at least) · avg miss: lower is better._

| stat   |   players | over_median   | inside_80   | inside_90   |   avg_miss |
|:-------|----------:|:--------------|:------------|:------------|-----------:|
| PTS    |      2017 | 46%           | 82%         | 89%         |        5   |
| REB    |      2017 | 50%           | 88%         | 95%         |        2   |
| AST    |      2017 | 46%           | 91%         | 97%         |        1.5 |
| 3PM    |      2017 | 48%           | 94%         | 98%         |        1   |
| PRA    |      2017 | 46%           | 82%         | 91%         |        6.3 |

### Your logged lines (model's side)
_4125 graded · 192 void (didn't play) · pushes excluded · units = 1 unit on the model's side at your multipliers_

| bucket   |   lines | model_hit   |   units |   priced |
|:---------|--------:|:------------|--------:|---------:|
| ⚪ <55%   |    1385 | 50%         | -158.4  |     1384 |
| 🟡 55–60% |    1172 | 54%         |  -78.74 |     1170 |
| 🟢 60%+   |    1568 | 60%         |  -69.4  |     1476 |

#### Model alone vs. market-adjusted (50/50 mix)
_Market-adjusted = half model, half Underdog's no-vig price, as a fixed yardstick (the line bot now uses the learned mix below). NBA props stay tracking only until one of these makes money over a few weeks._

**Model alone**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   1904 | 54%   |  -83.02 | -4.4%     |
| EV > +5%  |   1219 | 56%   |    4.17 | +0.3%     |
| EV > +10% |    691 | 54%   |   -8.35 | -1.2%     |

**Market-adjusted**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |    697 | 57%   |   13.17 | +1.9%     |
| EV > +5%  |    229 | 54%   |   -4.88 | -2.1%     |
| EV > +10% |     79 | 57%   |    2.18 | +2.8%     |

#### How much the % trusts the model vs. Underdog (learned)
_Exponential weights over 4125 graded priced lines, recent lines count more; overall 72% market. Lower log loss = better forecasts._

| stat     |   lines | market   | model   | log loss model / market   |
|:---------|--------:|:---------|:--------|:--------------------------|
| assists  |     787 | 58%      | 42%     | 0.648 / 0.646             |
| points   |     619 | 53%      | 47%     | 0.688 / 0.688             |
| pra      |     910 | 83%      | 17%     | 0.705 / 0.686             |
| ra       |      27 | 56%      | 44%     | 0.603 / 0.601             |
| rebounds |     946 | 64%      | 36%     | 0.686 / 0.681             |
| steals   |      17 | 62%      | 38%     | 0.681 / 0.627             |
| stocks   |       8 | 57%      | 43%     | 0.647 / 0.638             |
| threes   |     811 | 73%      | 27%     | 0.687 / 0.681             |


**🧪 Shadow `nba_star_out`:** NBA props when a teammate star has no Underdog line: 90% market instead of the learned mix · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       37 |     0.6718 |      0 |       0 | –         |
| since it started | shadow    |       37 |     0.6717 |      0 |       0 | –         |
| all logged lines | live      |      350 |     0.6679 |     10 |       5 | +49.8%    |
| all logged lines | shadow    |      350 |     0.6684 |      0 |       0 | –         |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**Thu Dec 17 results:** model 79–57 · 🟢 42–25 · -5.29 units
✅ Scoot Henderson REB 4.5: model under 81% → 1  
✅ Ivica Zubac REB 11.5: model under 77% → 10  
❌ Ivica Zubac PRA 27.5: model under 76% → 28  
✅ Caleb Martin AST 3.5: model under 74% → 3  
❌ Ivica Zubac PTS 14.5: model under 74% → 16  
✅ Toumani Camara REB 6.5: model under 74% → 6  
✅ Ivica Zubac AST 2.5: model under 74% → 2  
✅ Pascal Siakam PRA 31.5: model under 73% → 22  
✅ Morez Johnson Jr. PRA 18.5: model under 73% → 6  
✅ Aaron Nesmith REB 4.5: model under 72% → 2  
✅ Deni Avdija PTS 29.5: model under 70% → 22  
✅ Toumani Camara PRA 24.5: model under 70% → 24  
✅ Pascal Siakam PTS 22.5: model under 70% → 18  
❌ Aaron Nesmith PRA 20.5: model under 70% → 25  
✅ Obi Toppin REB 4.5: model under 70% → 1  
✅ Nickeil Alexander-Walker AST 2.5: model over 70% → 4  
✅ Aaron Nesmith AST 2.5: model under 69% → 1  
✅ Pascal Siakam AST 3.5: model under 69% → 3  
✅ Andrew Nembhard PRA 24.5: model under 69% → 24  
❌ Andrew Nembhard AST 7.5: model under 69% → 9  
✅ Christian Braun PRA 20.5: model under 68% → 12  
✅ Morez Johnson Jr. REB 6.5: model under 67% → 2  
✅ Naji Marshall AST 3.5: model under 67% → 1  
❌ Nikola Jokic PRA 46.5: model under 67% → 49  
✅ Andrew Nembhard PTS 14.5: model under 67% → 10  
❌ Jamal Murray REB 4.5: model under 67% → 5  
✅ Caleb Martin REB 4.5: model under 67% → 3  
✅ Pascal Siakam REB 5.5: model under 67% → 1  
✅ Cameron Johnson PRA 18.5: model under 67% → 12  
❌ Caleb Martin 3PM 0.5: model over 66% → 0  
✅ Caleb Martin PRA 15.5: model under 66% → 8  
✅ Nikola Jokic REB 11.5: model under 66% → 11  
❌ Tyrese Maxey 3PM 2.5: model under 65% → 5  
✅ Kelly Oubre Jr. REB 4.5: model under 65% → 3  
❌ Donovan Clingan 3PM 0.5: model over 65% → 0  
❌ Naji Marshall REB 3.5: model under 65% → 4  
❌ Nikola Jokic 3PM 1.5: model under 64% → 2  
✅ Cameron Johnson REB 3.5: model under 64% → 3  
❌ Kingston Flemings PTS 12.5: model under 64% → 19  
✅ Donovan Clingan PRA 29.5: model under 64% → 21  
❌ Nikola Jokic PTS 24.5: model under 63% → 29  
❌ Zaccharie Risacher 3PM 1.5: model under 63% → 2  
✅ Christian Braun 3PM 1.5: model under 63% → 0  
❌ VJ Edgecombe PTS 14.5: model under 63% → 16  
❌ Ja Morant PRA 34.5: model under 63% → 39  
❌ Obi Toppin 3PM 1.5: model under 62% → 3  
❌ Anfernee Simons 3PM 1.5: model over 62% → 0  
✅ Joel Embiid PTS 17.5: model over 62% → 30  
❌ Jamal Murray PRA 33.5: model under 62% → 48  
✅ Obi Toppin PRA 16.5: model under 62% → 12  
✅ Ja Morant PTS 17.5: model over 62% → 21  
❌ Naji Marshall PRA 18.5: model under 62% → 20  
✅ Christian Braun REB 4.5: model under 62% → 3  
✅ Christian Braun PTS 12.5: model under 62% → 6  
✅ Onyeka Okongwu 3PM 1.5: model over 62% → 3  
❌ Onyeka Okongwu AST 2.5: model over 62% → 2  
✅ Zaccharie Risacher PRA 16.5: model under 61% → 16  
✅ Kelly Oubre Jr. PRA 18.5: model under 61% → 12  
❌ Cooper Flagg PRA 42.5: model under 61% → 45  
✅ Cameron Johnson AST 2.5: model under 61% → 1  
✅ Tyrese Maxey REB 3.5: model under 61% → 2  
❌ Kingston Flemings PRA 23.5: model under 61% → 28  
❌ Tyrese Maxey PRA 31.5: model under 60% → 37  
✅ Deni Avdija 3PM 2.5: model under 60% → 1  
✅ Scoot Henderson 3PM 1.5: model over 60% → 2  
✅ Joel Embiid REB 8.5: model under 60% → 3  
❌ Jamal Murray AST 5.5: model under 60% → 10  
❌ Cooper Flagg AST 7.5: model under 60% → 13  
✅ Robert Williams III REB 5.5: model over 60% → 7  
❌ Christian Braun AST 2.5: model under 60% → 3  
❌ Jamal Murray PTS 23.5: model under 60% → 33  
✅ Kentavious Caldwell-Pope 3PM 1.5: model under 59% → 0  
✅ Cooper Flagg PTS 27.5: model under 59% → 19  
✅ Onyeka Okongwu REB 7.5: model over 59% → 8  
❌ Sidy Cissoko 3PM 1.5: model under 59% → 2  
✅ VJ Edgecombe REB 5.5: model under 59% → 5  
✅ Onyeka Okongwu PTS 14.5: model over 59% → 17  
✅ Joel Embiid AST 4.5: model under 58% → 1  
❌ Tyrese Maxey PTS 22.5: model under 58% → 31  
✅ Deni Avdija PRA 39.5: model under 58% → 39  
❌ Deni Avdija REB 7.5: model under 58% → 10  
❌ Toumani Camara PTS 14.5: model under 58% → 18  
❌ Daniel Gafford PRA 22.5: model under 58% → 26  
❌ Dyson Daniels AST 7.5: model under 58% → 8  
✅ VJ Edgecombe AST 4.5: model under 57% → 4  
✅ Scoot Henderson PTS 14.5: model under 57% → 6  
✅ LeBron James PTS 15.5: model over 57% → 21  
✅ Naji Marshall 3PM 0.5: model over 57% → 1  
✅ Pascal Siakam 3PM 1.5: model under 56% → 1  
✅ Kelly Oubre Jr. 3PM 1.5: model under 56% → 0  
✅ Zaccharie Risacher REB 4.5: model under 56% → 3  
❌ Donovan Clingan AST 2.5: model under 56% → 3  
✅ Aaron Wiggins PTS 16.5: model under 56% → 2  
✅ Dyson Daniels PRA 26.5: model over 56% → 31  
❌ Daniel Gafford PTS 12.5: model under 56% → 18  
✅ Toumani Camara 3PM 2.5: model over 56% → 6  
✅ Joel Embiid 3PM 0.5: model over 56% → 1  
✅ LeBron James AST 5.5: model over 56% → 6  
✅ Onyeka Okongwu PRA 26.5: model over 56% → 27  
✅ Dyson Daniels 3PM 0.5: model under 56% → 0  
❌ Nikola Jokic AST 8.5: model under 56% → 9  
❌ Daniel Gafford REB 7.5: model under 55% → 8  
✅ Scoot Henderson AST 2.5: model over 55% → 4  
❌ Deni Avdija AST 6.5: model under 55% → 7  
❌ Luguentz Dort REB 3.5: model under 55% → 5  
✅ Cooper Flagg 3PM 1.5: model under 55% → 1  
❌ Aaron Wiggins REB 3.5: model over 54% → 0  
❌ Luguentz Dort 3PM 1.5: model over 54% → 0  
✅ Dyson Daniels REB 8.5: model over 54% → 11  
❌ Andrew Nembhard 3PM 1.5: model under 54% → 2  
❌ Joel Embiid PRA 33.5: model under 54% → 34  
❌ LeBron James 3PM 1.5: model under 54% → 3  
❌ Tyrese Maxey AST 4.5: model over 54% → 4  
✅ Donovan Clingan REB 11.5: model under 53% → 9  
✅ Aaron Nesmith 3PM 1.5: model over 53% → 3  
❌ Kingston Flemings AST 6.5: model over 53% → 3  
✅ Scoot Henderson PRA 19.5: model under 52% → 11  
❌ Nickeil Alexander-Walker 3PM 3.5: model under 52% → 5  
❌ Aaron Wiggins 3PM 2.5: model over 52% → 0  
✅ Aaron Wiggins PRA 22.5: model under 52% → 3  
✅ Cameron Johnson 3PM 1.5: model over 52% → 2  
❌ Aaron Wiggins AST 2.5: model over 52% → 1  
✅ Nickeil Alexander-Walker PRA 29.5: model over 51% → 40  
✅ Kingston Flemings REB 3.5: model over 51% → 6  
✅ VJ Edgecombe PRA 21.5: model over 51% → 25  
❌ Ja Morant 3PM 1.5: model over 51% → 1  
✅ Cooper Flagg REB 6.5: model over 51% → 13  
✅ Ja Morant AST 6.5: model over 51% → 13  
❌ Jamal Murray 3PM 2.5: model under 51% → 4  
❌ Sidy Cissoko REB 3.5: model under 51% → 4  
❌ Nickeil Alexander-Walker PTS 22.5: model under 51% → 32  
❌ VJ Edgecombe 3PM 1.5: model under 50% → 3  
❌ LeBron James REB 5.5: model under 50% → 7  
✅ LeBron James PRA 28.5: model over 50% → 34  
❌ Nickeil Alexander-Walker REB 3.5: model under 50% → 4  
✅ Kingston Flemings 3PM 0.5: model over 50% → 2  

### NBA game lines
_324 graded · model's side on every line; edges are paper-traded below_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |     150 | 58%              |
| spread |      87 | 55%              |
| total  |      87 | 52%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       34 |     0.6881 |     12 |     0.9 | +7.2%     |
| since it started | shadow    |       34 |     0.6883 |      7 |     0.5 | +6.4%     |
| all logged lines | live      |      174 |     0.6891 |     94 |     3   | +3.2%     |
| all logged lines | shadow    |      174 |     0.6846 |     42 |     6.9 | +16.4%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

### 📒 NBA paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-17) | 6 | 2–4 | -2.4 | -40.3% |
|   · props | 3 | 1–2 | -1.2 | -41.0% |
|   · game lines | 3 | 1–2 | -1.2 | -39.7% |
| All graded | 641 | 329–312 | -21.5 | -3.4% |
|   · props | 524 | 272–252 | -21.0 | -4.0% |
|   · game lines | 117 | 57–60 | -0.6 | -0.5% |
| ⚠️ EV over +30% (not in totals) | 43 | 22–21 | +7.3 | +16.9% |

### 🎟️ Paper parlays (not in the totals above)

❌ **2026-12-16 8-leg @ 18.3x** (Rick's 8-leg parlay (not played)) → -1.0u · model said 4.2% · ❌ DET spread 6.5 · ❌ ORL spread 7.5 · ✅ CHA spread 7.5 · ✅ IND spread 7.5 · ❌ TOR ml · ✅ MEM spread 3.5 · ✅ MIN spread 6.5 · ✅ over total 223.5
❌ **2026-12-16 3-leg @ 2.34x** (Rick's 3-leg TOR same-game combo (not played)) → -1.0u · model said 55.9% · ✅ Jakob Poeltl points 10+ (24) · ❌ Scottie Barnes assists 4+ (3) · ✅ Immanuel Quickley threes 1+ (1)
⏳ 2026-12-18 8-leg @ 1173.48x: waiting on scores
⏳ 2026-12-18 6-leg @ 10.15x: waiting on scores
⏳ 2026-12-18 4-leg @ 753.12x: waiting on scores
⏳ 2026-12-18 12-leg @ 32.71x: waiting on scores
⏳ 2026-12-18 7-leg @ 120.59x: waiting on scores
⏳ 2026-12-18 2-leg @ 2.06x: waiting on scores
⏳ 2026-12-18 1-leg @ 1.89x: waiting on scores
⏳ 2026-12-18 1-leg @ 1.76x: waiting on scores
⏳ 2026-12-18 3-leg @ 4.09x: waiting on scores
⏳ 2026-12-18 11-leg @ 34.5x: waiting on scores
⏳ 2026-12-18 4-leg @ 5.21x: waiting on scores
⏳ 2026-12-18 6-leg @ 17.47x: waiting on scores
⏳ 2026-12-18 1-leg @ 1.28x: waiting on scores
⏳ 2026-12-18 1-leg @ 1.45x: waiting on scores
⏳ 2026-12-18 1-leg @ 1.5x: waiting on scores
⏳ 2026-12-18 1-leg @ 1.59x: waiting on scores
⏳ 2026-12-18 1-leg @ 1.83x: waiting on scores
⏳ 2026-12-18 1-leg @ 1.87x: waiting on scores
⏳ 2026-12-18 1-leg @ 1.91x: waiting on scores
⏳ 2026-12-18 1-leg @ 3.8x: waiting on scores
⏳ 2026-12-18 1-leg @ 1.36x: waiting on scores
⏳ 2026-12-18 1-leg @ 1.38x: waiting on scores
⏳ 2026-12-18 1-leg @ 1.18x: waiting on scores
⏳ 2026-12-18 1-leg @ 1.58x: waiting on scores
⏳ 2026-12-18 1-leg @ 3.9x: waiting on scores
⏳ 2026-12-18 1-leg @ 2.45x: waiting on scores
⏳ 2026-12-18 3-leg @ 8.13x: waiting on scores
⏳ 2026-12-18 2-leg @ 39.68x: waiting on scores
⏳ 2026-12-18 1-leg @ 6.2x: waiting on scores
⏳ 2026-12-18 1-leg @ 6.4x: waiting on scores
⏳ 2026-12-18 1-leg @ 5.2x: waiting on scores
⏳ 2026-12-18 1-leg @ 1.83x: waiting on scores
⏳ 2026-12-18 1-leg @ 1.93x: waiting on scores
⏳ 2026-12-18 1-leg @ 1.72x: waiting on scores
⏳ 2026-12-18 1-leg @ 1.59x: waiting on scores
⏳ 2026-12-18 1-leg @ 2.21x: waiting on scores
⏳ 2026-12-18 2-leg @ 4.21x: waiting on scores
⏳ 2026-12-18 3-leg @ 7.53x: waiting on scores
⏳ 2026-12-18 3-leg @ 206.3x: waiting on scores

