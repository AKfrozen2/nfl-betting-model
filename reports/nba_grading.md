## NBA grading
### Projections vs. box scores (players projected 18+ min)
_Targets: over median ≈ 50%, inside 80% range ≈ 80%, inside 90% range ≈ 90% (85% at least) · avg miss: lower is better._

| stat   |   players | over_median   | inside_80   | inside_90   |   avg_miss |
|:-------|----------:|:--------------|:------------|:------------|-----------:|
| PTS    |      1789 | 45%           | 81%         | 89%         |        5   |
| REB    |      1789 | 50%           | 87%         | 95%         |        2   |
| AST    |      1789 | 47%           | 91%         | 96%         |        1.5 |
| 3PM    |      1789 | 47%           | 94%         | 98%         |        1   |
| PRA    |      1789 | 46%           | 82%         | 90%         |        6.4 |

### Your logged lines (model's side)
_3481 graded · 163 void (didn't play) · pushes excluded · units = 1 unit on the model's side at your multipliers_

| bucket   |   lines | model_hit   |   units |   priced |
|:---------|--------:|:------------|--------:|---------:|
| ⚪ <55%   |    1189 | 49%         | -149.63 |     1188 |
| 🟡 55–60% |     987 | 53%         |  -79.69 |      985 |
| 🟢 60%+   |    1305 | 59%         |  -98.02 |     1213 |

#### Model alone vs. market-adjusted (50/50 mix)
_Market-adjusted = half model, half Underdog's no-vig price, as a fixed yardstick (the line bot now uses the learned mix below). NBA props stay tracking only until one of these makes money over a few weeks._

**Model alone**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   1591 | 52%   | -117.28 | -7.4%     |
| EV > +5%  |   1016 | 54%   |  -24.55 | -2.4%     |
| EV > +10% |    566 | 52%   |  -28.49 | -5.0%     |

**Market-adjusted**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |    580 | 55%   |   -9.53 | -1.6%     |
| EV > +5%  |    190 | 51%   |  -14.14 | -7.4%     |
| EV > +10% |     63 | 51%   |   -5.46 | -8.7%     |

#### How much the % trusts the model vs. Underdog (learned)
_Exponential weights over 3481 graded priced lines, recent lines count more; overall 89% market. Lower log loss = better forecasts._

| stat     |   lines | market   | model   | log loss model / market   |
|:---------|--------:|:---------|:--------|:--------------------------|
| assists  |     675 | 76%      | 24%     | 0.649 / 0.640             |
| points   |     521 | 64%      | 36%     | 0.693 / 0.689             |
| pra      |     767 | 90%      | 10%     | 0.710 / 0.684             |
| ra       |      27 | 61%      | 39%     | 0.603 / 0.601             |
| rebounds |     794 | 86%      | 15%     | 0.700 / 0.684             |
| steals   |      17 | 67%      | 33%     | 0.681 / 0.627             |
| stocks   |       8 | 61%      | 39%     | 0.647 / 0.638             |
| threes   |     672 | 71%      | 29%     | 0.687 / 0.683             |


**🧪 Shadow `nba_star_out`:** NBA props when a teammate star has no Underdog line: 90% market instead of the learned mix · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| all logged lines | live      |      313 |     0.6674 |      6 |     3.7 | +61.5%    |
| all logged lines | shadow    |      313 |     0.668  |      0 |     0   | –         |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**Tue Dec 15 results:** model 53–43 · 🟢 26–13 · -9.10 units
✅ Meleek Thomas AST 3.5: model under 90% → 1  
✅ Sam Merrill AST 3.5: model under 89% → 2  
✅ DeMar DeRozan AST 4.5: model under 89% → 1  
✅ Peyton Watson AST 3.5: model under 84% → 0  
✅ Toumani Camara AST 3.5: model under 82% → 2  
✅ Cameron Johnson AST 3.5: model under 81% → 2  
✅ Julian Champagnie AST 3.5: model under 78% → 2  
✅ Sidy Cissoko AST 3.5: model under 76% → 0  
✅ Stephon Castle 3PM 1.5: model over 71% → 3  
❌ Evan Mobley 3PM 1.5: model under 69% → 2  
❌ Devin Vassell PRA 19.5: model over 68% → 18  
✅ Jamal Murray PTS 25.5: model under 66% → 20  
✅ Nikola Jokic PRA 45.5: model under 65% → 41  
❌ James Harden AST 6.5: model under 65% → 9  
❌ Julian Champagnie REB 4.5: model over 65% → 4  
✅ Nikola Jokic 3PM 1.5: model under 64% → 1  
✅ Jamal Murray REB 4.5: model under 64% → 2  
✅ Stephon Castle PRA 31.5: model over 64% → 43  
✅ Stephon Castle PTS 17.5: model over 64% → 23  
❌ Julian Champagnie PRA 17.5: model over 64% → 12  
✅ Jamal Murray PRA 34.5: model under 64% → 24  
✅ Peyton Watson 3PM 1.5: model under 64% → 0  
❌ Donovan Mitchell PRA 34.5: model under 64% → 36  
❌ Nikola Jokic PTS 24.5: model under 63% → 30  
✅ Devin Vassell PTS 12.5: model over 63% → 16  
✅ Nikola Jokic REB 11.5: model under 63% → 5  
❌ Evan Mobley AST 3.5: model under 63% → 4  
✅ Peyton Watson REB 4.5: model under 63% → 2  
✅ Scoot Henderson 3PM 1.5: model over 63% → 2  
✅ Christian Braun 3PM 1.5: model under 62% → 1  
❌ Aaron Gordon 3PM 0.5: model over 62% → 0  
❌ Christian Braun REB 4.5: model under 62% → 7  
✅ Julian Strawther 3PM 1.5: model under 62% → 0  
✅ Aaron Gordon AST 2.5: model under 62% → 2  
❌ Donovan Mitchell REB 4.5: model under 61% → 6  
✅ Stephon Castle AST 7.5: model over 61% → 14  
❌ James Harden PRA 28.5: model under 61% → 38  
❌ James Harden REB 4.5: model under 61% → 5  
✅ Jamal Murray AST 5.5: model under 60% → 2  
✅ Evan Mobley PRA 26.5: model under 60% → 24  
❌ Scoot Henderson AST 2.5: model over 60% → 2  
✅ Evan Mobley PTS 15.5: model under 60% → 12  
✅ Donovan Mitchell PTS 24.5: model under 60% → 23  
✅ Stephon Castle REB 5.5: model over 59% → 6  
✅ Toumani Camara 3PM 2.5: model over 59% → 3  
❌ Donovan Mitchell AST 4.5: model under 58% → 7  
❌ Ja Morant AST 6.5: model over 58% → 4  
❌ Julian Champagnie 3PM 2.5: model over 58% → 1  
✅ Victor Wembanyama PTS 31.5: model over 58% → 39  
❌ Victor Wembanyama AST 3.5: model over 57% → 1  
❌ Evan Mobley REB 7.5: model under 57% → 8  
✅ Christian Braun PRA 18.5: model under 57% → 17  
✅ Nikola Jokic AST 8.5: model under 57% → 6  
❌ James Harden 3PM 2.5: model under 57% → 3  
✅ Victor Wembanyama PRA 49.5: model over 57% → 52  
❌ Meleek Thomas PRA 13.5: model under 57% → 16  
✅ Deni Avdija 3PM 2.5: model under 56% → 1  
✅ Donovan Mitchell 3PM 2.5: model under 56% → 2  
❌ Jarrett Allen PRA 21.5: model under 56% → 29  
✅ Donovan Clingan REB 12.5: model under 56% → 8  
✅ Cameron Johnson REB 2.5: model over 56% → 3  
❌ Aaron Gordon REB 4.5: model under 56% → 8  
✅ Ja Morant PRA 29.5: model over 56% → 32  
❌ Ja Morant REB 3.5: model under 56% → 7  
✅ Deni Avdija REB 7.5: model under 55% → 3  
✅ Ja Morant PTS 19.5: model over 55% → 21  
✅ Sidy Cissoko 3PM 1.5: model under 55% → 1  
❌ Jarrett Allen REB 7.5: model under 55% → 12  
❌ Ja Morant 3PM 1.5: model over 55% → 1  
❌ DeMar DeRozan PRA 14.5: model under 55% → 22  
✅ Cameron Johnson PRA 16.5: model under 54% → 14  
❌ Toumani Camara REB 4.5: model over 54% → 4  
✅ Scoot Henderson REB 2.5: model over 54% → 4  
❌ Devin Vassell REB 4.5: model over 54% → 2  
✅ Deni Avdija PRA 39.5: model under 54% → 34  
✅ Scoot Henderson PTS 14.5: model under 54% → 11  
✅ Scoot Henderson PRA 20.5: model under 53% → 17  
❌ James Harden PTS 16.5: model under 53% → 24  
❌ Devin Vassell AST 3.5: model over 53% → 0  
❌ Cameron Johnson 3PM 1.5: model over 53% → 1  
❌ Deni Avdija PTS 24.5: model under 52% → 25  
❌ Sam Merrill 3PM 1.5: model under 52% → 4  
✅ Donovan Clingan PRA 27.5: model under 52% → 24  
❌ Deni Avdija AST 6.5: model over 52% → 6  
❌ Donovan Clingan AST 2.5: model under 52% → 3  
❌ Devin Vassell 3PM 2.5: model over 52% → 2  
✅ Peyton Watson PRA 16.5: model under 52% → 12  
✅ Sidy Cissoko REB 3.5: model over 51% → 5  
❌ Toumani Camara PRA 20.5: model over 51% → 19  
❌ Donovan Clingan PTS 12.5: model under 51% → 13  
❌ Victor Wembanyama REB 13.5: model over 51% → 12  
✅ Meleek Thomas 3PM 1.5: model over 51% → 2  
❌ Victor Wembanyama 3PM 2.5: model over 51% → 2  
❌ Toumani Camara PTS 13.5: model over 51% → 13  
❌ Aaron Gordon PRA 16.5: model under 50% → 18  
✅ Jamal Murray 3PM 2.5: model under 50% → 2  

### NBA game lines
_264 graded · model's side on every line; edges are paper-traded below_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |     120 | 57%              |
| spread |      72 | 54%              |
| total  |      72 | 50%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |        4 |     0.6314 |      1 |     0.9 | +90.0%    |
| since it started | shadow    |        4 |     0.6622 |      1 |     0.9 | +90.0%    |
| all logged lines | live      |      144 |     0.6878 |     83 |     3   | +3.7%     |
| all logged lines | shadow    |      144 |     0.6832 |     36 |     7.3 | +20.4%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

### 📒 NBA paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-15) | 1 | 1–0 | +0.9 | +90.0% |
|   · props | 0 | – | – | – |
|   · game lines | 1 | 1–0 | +0.9 | +90.0% |
| All graded | 620 | 320–300 | -16.6 | -2.7% |
|   · props | 519 | 270–249 | -19.2 | -3.7% |
|   · game lines | 101 | 50–51 | +2.6 | +2.6% |
| ⚠️ EV over +30% (not in totals) | 42 | 22–20 | +8.3 | +19.7% |

### 🎟️ Paper parlays (not in the totals above)

⏳ 2026-12-16 8-leg @ 18.3x: waiting on scores
⏳ 2026-12-16 3-leg @ 2.34x: waiting on scores

