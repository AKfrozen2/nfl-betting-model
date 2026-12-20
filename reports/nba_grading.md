## NBA grading
### Projections vs. box scores (players projected 18+ min)
_Targets: over median ≈ 50%, inside 80% range ≈ 80%, inside 90% range ≈ 90% (85% at least) · avg miss: lower is better._

| stat   |   players | over_median   | inside_80   | inside_90   |   avg_miss |
|:-------|----------:|:--------------|:------------|:------------|-----------:|
| PTS    |      2228 | 46%           | 82%         | 89%         |        5   |
| REB    |      2228 | 49%           | 88%         | 95%         |        2   |
| AST    |      2228 | 48%           | 91%         | 96%         |        1.5 |
| 3PM    |      2228 | 48%           | 94%         | 98%         |        1   |
| PRA    |      2228 | 47%           | 82%         | 91%         |        6.3 |

### Your logged lines (model's side)
_4801 graded · 221 void (didn't play) · pushes excluded · units = 1 unit on the model's side at your multipliers_

| bucket   |   lines | model_hit   |   units |   priced |
|:---------|--------:|:------------|--------:|---------:|
| ⚪ <55%   |    1627 | 50%         | -172.05 |     1626 |
| 🟡 55–60% |    1357 | 54%         |  -99.92 |     1355 |
| 🟢 60%+   |    1817 | 60%         |  -84.4  |     1725 |

#### Model alone vs. market-adjusted (50/50 mix)
_Market-adjusted = half model, half Underdog's no-vig price, as a fixed yardstick (the line bot now uses the learned mix below). NBA props stay tracking only until one of these makes money over a few weeks._

**Model alone**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   2226 | 53%   | -126.53 | -5.7%     |
| EV > +5%  |   1433 | 54%   |  -42.82 | -3.0%     |
| EV > +10% |    842 | 53%   |  -34.47 | -4.1%     |

**Market-adjusted**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |    833 | 56%   |    3.36 | +0.4%     |
| EV > +5%  |    280 | 55%   |    1.43 | +0.5%     |
| EV > +10% |     97 | 59%   |    4.5  | +4.6%     |

#### How much the % trusts the model vs. Underdog (learned)
_Exponential weights over 4801 graded priced lines, recent lines count more; overall 76% market. Lower log loss = better forecasts._

| stat     |   lines | market   | model   | log loss model / market   |
|:---------|--------:|:---------|:--------|:--------------------------|
| assists  |     910 | 70%      | 30%     | 0.658 / 0.652             |
| points   |     723 | 67%      | 33%     | 0.694 / 0.688             |
| pra      |    1061 | 81%      | 19%     | 0.705 / 0.687             |
| ra       |      27 | 58%      | 42%     | 0.603 / 0.601             |
| rebounds |    1097 | 64%      | 36%     | 0.687 / 0.682             |
| steals   |      17 | 63%      | 37%     | 0.681 / 0.627             |
| stocks   |       8 | 58%      | 42%     | 0.647 / 0.638             |
| threes   |     958 | 80%      | 20%     | 0.683 / 0.676             |


**🧪 Shadow `nba_star_out`:** NBA props when a teammate star has no Underdog line: 90% market instead of the learned mix · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      110 |     0.6809 |      3 |    -1.2 | -41.0%    |
| since it started | shadow    |      110 |     0.6788 |      0 |     0   | –         |
| all logged lines | live      |      423 |     0.6708 |     11 |     2.2 | +19.9%    |
| all logged lines | shadow    |      423 |     0.6708 |      0 |     0   | –         |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**Sat Dec 19 results:** model 91–61 · 🟢 37–30 · +0.99 units
❌ Kevin Porter Jr. AST 2.5: model over 86% → 1  
✅ Ryan Kalkbrenner REB 6.5: model under 78% → 6  
❌ Coby White PRA 30.5: model under 74% → 35  
❌ Coby White PTS 22.5: model under 74% → 30  
✅ Walker Kessler PRA 29.5: model under 73% → 25  
✅ Goga Bitadze PRA 20.5: model under 73% → 17  
❌ Austin Reaves AST 6.5: model under 71% → 8  
❌ Jalen Suggs PTS 15.5: model under 70% → 21  
❌ Jalen Suggs PRA 25.5: model under 70% → 33  
✅ Christian Anderson PRA 14.5: model under 70% → 6  
✅ Anthony Black PRA 24.5: model under 70% → 13  
❌ Austin Reaves PRA 36.5: model under 69% → 39  
❌ Onyeka Okongwu PRA 25.5: model over 68% → 20  
❌ Onyeka Okongwu 3PM 1.5: model over 68% → 1  
❌ Daniel Gafford 3PM 0.5: model under 68% → 1  
✅ Tristan da Silva REB 4.5: model under 68% → 4  
❌ Naz Reid PTS 17.5: model under 67% → 28  
❌ Naz Reid PRA 28.5: model under 67% → 39  
❌ Goga Bitadze REB 8.5: model under 67% → 12  
❌ Onyeka Okongwu PTS 14.5: model over 66% → 9  
✅ Moussa Diabate PRA 21.5: model under 66% → 18  
❌ Dyson Daniels PRA 26.5: model over 66% → 24  
✅ Naz Reid 3PM 2.5: model under 66% → 2  
✅ Coby White AST 4.5: model under 66% → 4  
❌ Austin Reaves PTS 25.5: model under 65% → 27  
❌ Deni Avdija REB 7.5: model under 65% → 12  
✅ Jalen Suggs AST 5.5: model under 65% → 3  
❌ Grayson Allen REB 3.5: model under 65% → 4  
✅ Norman Powell PTS 21.5: model under 65% → 16  
✅ Norman Powell PRA 26.5: model under 65% → 20  
✅ Isaac Okoro 3PM 1.5: model under 65% → 0  
✅ Tre Jones AST 3.5: model over 65% → 5  
✅ Onyeka Okongwu REB 7.5: model over 65% → 8  
❌ Desmond Bane PRA 27.5: model under 65% → 28  
✅ Anthony Black PTS 14.5: model under 64% → 4  
✅ Onyeka Okongwu AST 2.5: model over 64% → 3  
✅ Grayson Allen AST 3.5: model under 64% → 2  
✅ Deni Avdija PRA 38.5: model under 63% → 37  
❌ Tristan da Silva PRA 19.5: model under 63% → 23  
❌ Scoot Henderson PRA 19.5: model under 63% → 24  
✅ Naz Reid REB 8.5: model under 63% → 8  
❌ Anthony Black REB 4.5: model under 62% → 5  
❌ Santi Aldama REB 5.5: model under 62% → 8  
✅ Caleb Martin 3PM 1.5: model under 62% → 1  
✅ Coby White REB 3.5: model under 62% → 1  
✅ Anthony Black AST 4.5: model under 62% → 4  
✅ Nic Claxton REB 5.5: model under 62% → 4  
✅ Moussa Diabate REB 9.5: model under 62% → 9  
❌ Christian Braun 3PM 1.5: model under 62% → 2  
✅ Dyson Daniels REB 8.5: model over 62% → 9  
❌ Naz Reid AST 2.5: model under 61% → 3  
❌ Cameron Johnson PTS 12.5: model under 61% → 14  
❌ Donovan Clingan 3PM 0.5: model over 61% → 0  
✅ Sidy Cissoko 3PM 1.5: model under 61% → 0  
✅ Norman Powell AST 2.5: model under 61% → 0  
✅ Caleb Martin REB 4.5: model under 61% → 3  
✅ Luguentz Dort 3PM 1.5: model over 61% → 2  
✅ Kingston Flemings 3PM 0.5: model over 61% → 2  
✅ Grayson Allen PRA 21.5: model under 61% → 14  
✅ Matas Buzelis 3PM 1.5: model over 61% → 3  
✅ Ja Morant AST 5.5: model over 61% → 7  
❌ Deni Avdija AST 6.5: model under 61% → 9  
✅ Nikola Jokic 3PM 1.5: model under 61% → 1  
❌ Tristan da Silva PTS 13.5: model under 61% → 17  
✅ Deni Avdija PTS 24.5: model under 60% → 16  
✅ Nickeil Alexander-Walker PRA 30.5: model over 60% → 37  
❌ Desmond Bane PTS 19.5: model under 60% → 22  
✅ Donovan Clingan AST 2.5: model under 60% → 1  
❌ Desmond Bane 3PM 3.5: model under 60% → 5  
❌ Desmond Bane AST 3.5: model under 60% → 4  
✅ Ja Morant REB 3.5: model under 60% → 3  
✅ Jake LaRavia 3PM 0.5: model over 60% → 2  
✅ Dyson Daniels AST 6.5: model over 60% → 7  
❌ Kingston Flemings REB 3.5: model over 60% → 2  
✅ Nikola Jokic PTS 25.5: model under 59% → 18  
✅ Naji Marshall AST 3.5: model under 59% → 2  
❌ Jamal Murray PRA 35.5: model under 59% → 46  
✅ Nikola Jokic PRA 46.5: model under 59% → 29  
❌ Toumani Camara PRA 20.5: model under 59% → 28  
❌ Jalen Suggs REB 4.5: model under 59% → 9  
✅ Anthony Black 3PM 1.5: model under 59% → 0  
✅ Deni Avdija 3PM 1.5: model over 58% → 2  
✅ Luguentz Dort PRA 18.5: model under 58% → 10  
❌ Austin Reaves 3PM 2.5: model under 58% → 4  
✅ Josh Giddey 3PM 1.5: model under 58% → 0  
❌ Nickeil Alexander-Walker 3PM 3.5: model over 57% → 3  
❌ Matas Buzelis PTS 15.5: model under 57% → 19  
❌ Coby White 3PM 2.5: model under 57% → 6  
❌ Wendell Carter Jr. REB 7.5: model under 57% → 10  
✅ Caleb Martin AST 2.5: model over 57% → 5  
✅ Sidy Cissoko REB 3.5: model under 57% → 2  
✅ Nickeil Alexander-Walker PTS 23.5: model over 57% → 24  
✅ Grayson Allen PTS 14.5: model under 57% → 8  
✅ Josh Giddey PRA 27.5: model under 57% → 12  
✅ Matas Buzelis PRA 19.5: model over 56% → 22  
❌ Jamal Murray PTS 24.5: model under 56% → 29  
✅ Wendell Carter Jr. PRA 20.5: model under 56% → 19  
✅ Nickeil Alexander-Walker AST 3.5: model over 56% → 6  
❌ Toumani Camara PTS 13.5: model under 56% → 23  
✅ Norman Powell 3PM 2.5: model under 56% → 2  
✅ Cameron Johnson AST 2.5: model under 56% → 0  
✅ Josh Giddey AST 8.5: model under 56% → 6  
✅ Scoot Henderson 3PM 1.5: model over 56% → 2  
✅ Nickeil Alexander-Walker REB 3.5: model over 55% → 7  
✅ Desmond Bane REB 3.5: model under 55% → 2  
✅ Corey Kispert 3PM 2.5: model under 55% → 2  
❌ Cameron Johnson PRA 17.5: model under 55% → 19  
❌ Kingston Flemings AST 6.5: model over 55% → 6  
✅ Josh Giddey REB 6.5: model under 55% → 4  
✅ Donovan Clingan REB 10.5: model under 55% → 10  
✅ Cameron Johnson 3PM 1.5: model over 55% → 2  
✅ Zaccharie Risacher 3PM 1.5: model under 55% → 1  
❌ Nikola Jokic AST 8.5: model over 55% → 7  
✅ Toumani Camara 3PM 2.5: model over 54% → 7  
❌ Tristan da Silva 3PM 2.5: model under 54% → 3  
✅ Jalen Suggs 3PM 1.5: model over 54% → 2  
✅ Jamal Murray 3PM 2.5: model over 54% → 3  
✅ Toumani Camara REB 4.5: model under 54% → 3  
❌ Daniel Gafford PTS 13.5: model over 54% → 7  
✅ Caleb Martin PRA 14.5: model over 54% → 15  
✅ Santi Aldama PTS 11.5: model under 53% → 7  
❌ Kingston Flemings PRA 23.5: model over 53% → 20  
✅ Luguentz Dort REB 3.5: model over 53% → 4  
✅ Wendell Carter Jr. 3PM 0.5: model over 53% → 1  
✅ Santi Aldama 3PM 1.5: model under 53% → 1  
❌ Daniel Gafford REB 7.5: model over 53% → 5  
✅ Cooper Flagg 3PM 1.5: model over 53% → 2  
✅ Cooper Flagg AST 8.5: model under 53% → 8  
✅ Isaac Okoro PRA 13.5: model under 53% → 6  
✅ Scoot Henderson PTS 11.5: model over 53% → 18  
❌ Christian Braun AST 2.5: model under 52% → 4  
❌ Ja Morant PRA 29.5: model under 52% → 41  
❌ Ja Morant 3PM 1.5: model under 52% → 4  
❌ Zaccharie Risacher PRA 17.5: model under 52% → 22  
✅ Christian Braun PRA 18.5: model under 52% → 18  
✅ Josh Giddey PTS 11.5: model under 52% → 2  
❌ Norman Powell REB 2.5: model under 52% → 4  
❌ Ja Morant PTS 19.5: model under 52% → 31  
✅ Matas Buzelis REB 4.5: model under 52% → 3  
✅ Isaac Okoro REB 2.5: model over 52% → 4  
❌ Santi Aldama PRA 18.5: model under 52% → 19  
❌ Kingston Flemings PTS 12.5: model over 51% → 12  
✅ Jamal Murray AST 5.5: model over 51% → 10  
✅ Christian Braun PTS 11.5: model under 51% → 9  
✅ Christian Anderson 3PM 1.5: model under 51% → 0  
❌ Cooper Flagg PTS 29.5: model under 51% → 48  
❌ Grayson Allen 3PM 2.5: model over 50% → 0  
✅ Donovan Clingan PRA 23.5: model under 50% → 15  
❌ Cooper Flagg REB 7.5: model over 50% → 7  
✅ Daniel Gafford PRA 24.5: model under 50% → 12  
✅ Zaccharie Risacher REB 4.5: model over 50% → 5  
✅ Cooper Flagg PRA 45.5: model over 50% → 63  

### NBA game lines
_388 graded · model's side on every line; edges are paper-traded below_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |     182 | 58%              |
| spread |     103 | 57%              |
| total  |     103 | 54%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       66 |     0.6784 |     29 |     4.1 | +14.0%    |
| since it started | shadow    |       66 |     0.6825 |     13 |     1.8 | +13.8%    |
| all logged lines | live      |      206 |     0.6859 |    111 |     6.2 | +5.6%     |
| all logged lines | shadow    |      206 |     0.6834 |     48 |     8.2 | +17.1%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

### 📒 NBA paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-19) | 8 | 3–5 | -1.9 | -23.6% |
|   · props | 2 | 0–2 | -2.0 | -100.0% |
|   · game lines | 6 | 3–3 | +0.1 | +1.8% |
| All graded | 681 | 352–329 | -17.9 | -2.6% |
|   · props | 539 | 280–259 | -22.2 | -4.1% |
|   · game lines | 142 | 72–70 | +4.3 | +3.0% |
| ⚠️ EV over +30% (not in totals) | 45 | 24–21 | +12.0 | +26.7% |

### 🎟️ Paper parlays (not in the totals above)

❌ **2026-12-16 8-leg @ 18.3x** (Rick's 8-leg parlay (not played)) → -1.0u · model said 4.2% · ❌ DET spread 6.5 · ❌ ORL spread 7.5 · ✅ CHA spread 7.5 · ✅ IND spread 7.5 · ❌ TOR ml · ✅ MEM spread 3.5 · ✅ MIN spread 6.5 · ✅ over total 223.5
❌ **2026-12-16 3-leg @ 2.34x** (Rick's 3-leg TOR same-game combo (not played)) → -1.0u · model said 55.9% · ✅ Jakob Poeltl points 10+ (24) · ❌ Scottie Barnes assists 4+ (3) · ✅ Immanuel Quickley threes 1+ (1)
❌ **2026-12-18 8-leg @ 1173.48x** (8-leg sportsbook parlay (not played); multiplier = legs multiplied) → -1.0u · model said 0.1% · ✅ Karl-Anthony Towns points 20+ (23) · ❌ Lauri Markkanen points 20+ (13) · ✅ Norman Powell points 20+ (24) · ✅ Michael Porter Jr. points 20+ (24) · ❌ AJ Dybantsa assists 4+ (2) · ✅ Stephen Curry rebounds 4+ (7) · ❌ Peyton Watson rebounds 4+ (3) · ❌ Jalen Smith assists 4+ (0)
❌ **2026-12-18 6-leg @ 10.15x** (6-leg sportsbook favorites parlay (not played)) → -1.0u · model said 5.4% · ❌ OKC ml · ❌ NY spread -6.5 · ✅ DET ml · ✅ BOS ml · ❌ SA ml · ❌ NO ml
❌ **2026-12-18 4-leg @ 753.12x** (4-leg sportsbook long-shot parlay (not played)) → -1.0u · model said 0.3% · ❌ Jakob Poeltl assists 4+ (0) · ✅ Ausar Thompson rebounds 12+ (13) · ❌ Desmond Bane threes 6+ (2) · ✅ Luka Doncic threes 6+ (6)
❌ **2026-12-18 12-leg @ 32.71x** (12-leg sportsbook favorites props parlay (not played)) → -1.0u · model said 0.9% · ➖ Anthony Davis didn't play (void) · ❌ Stephen Curry points 20+ (19) · ❌ Isaiah Hartenstein rebounds 8+ (5) · ✅ Derrick White threes 2+ (3) · ❌ Donovan Mitchell assists 4+ (3) · ❌ Desmond Bane threes 3+ (2) · ✅ Zion Williamson points 20+ (20) · ✅ Ryan Conwell threes 2+ (3) · ✅ Fred VanVleet assists 4+ (7) · ❌ Bones Hyland threes 2+ (1) · ➖ Tyler Herro didn't play (void) · ✅ Victor Wembanyama rebounds 10+ (13)
❌ **2026-12-18 7-leg @ 120.59x** (7-leg sportsbook parlay with 50% boost (not played); 80.7x unboosted) → -1.0u · model said 0.4% · ❌ Keyonte George threes 2+ (0) · ❌ Neemias Queta double-double · ✅ LAL ml · ✅ HOU ml · ➖ Anthony Davis didn't play (void) · ❌ Aday Mara points 9+ (6) · ❌ CLE ml
❌ **2026-12-18 2-leg @ 2.06x** (2-leg sportsbook same-game parlay (not played)) → -1.0u · model said 38.6% · ❌ RJ Barrett threes 2+ (0) · ❌ Yaxel Lendeborg rebounds 6+ (2)
❌ **2026-12-18 1-leg @ 1.89x** (Sengun 16+ reb+ast single, sportsbook (not played)) → -1.0u · model said 43.0% · ❌ Alperen Sengun ra 16+ (12)
❌ **2026-12-18 1-leg @ 1.76x** (Lendeborg 12+ reb+ast single, sportsbook (not played)) → -1.0u · model said 50.0% · ❌ Yaxel Lendeborg ra 12+ (8)
✅ **2026-12-18 3-leg @ 4.09x** (3-leg same-game parlay, 50% boost (not played); 3.06x unboosted) → +3.1u · model said 19.0% · ✅ BKN spread 7.5 · ✅ Julius Randle points 20+ (24) · ✅ Mikel Brown Jr. points 15+ (20)
❌ **2026-12-18 11-leg @ 34.5x** (11-leg SGP+ (not played)) → -1.0u · model said 1.2% · ❌ OKC ml · ✅ Shai Gilgeous-Alexander assists 4+ (4) · ✅ MIA ml · ✅ Darius Garland assists 6+ (7) · ✅ Dejounte Murray assists 2+ (3) · ✅ PHX ml · ✅ Meleek Thomas points 8+ (16) · ❌ Peyton Watson rebounds 4+ (3) · ❌ NY ml · ✅ BOS ml · ❌ SA ml
❌ **2026-12-18 4-leg @ 5.21x** (4-leg sportsbook parlay (not played); JJJ not in projections, likely out) → -1.0u · model said 12.9% · ➖ Anthony Davis didn't play (void) · ✅ Jaren Jackson Jr. threes 1+ (1) · ❌ Darius Acuff Jr. points 22+ (20) · ❌ Walker Kessler rebounds 10+ (8)
❌ **2026-12-18 6-leg @ 17.47x** (6-leg reb+ast parlay, 50% boost (not played); 11.98x unboosted) → -1.0u · model said 4.6% · ❌ Isaiah Hartenstein ra 12+ (9) · ❌ Yaxel Lendeborg ra 12+ (8) · ✅ Julius Randle ra 9+ (12) · ✅ James Harden ra 9+ (14) · ❌ Alperen Sengun ra 15+ (12) · ❌ Zach LaVine rebounds 3+ (2)
❌ **2026-12-18 1-leg @ 1.28x** (Skams Lab card single (not played)) → -1.0u · model said 74.7% · ❌ Yaxel Lendeborg ra 10+ (8)
✅ **2026-12-18 1-leg @ 1.45x** (Skams Lab card single (not played)) → +0.4u · model said 69.5% · ✅ Miles Bridges points 12+ (26)
✅ **2026-12-18 1-leg @ 1.5x** (Skams Lab card single (not played)) → +0.5u · model said 63.7% · ✅ Tre Jones pa 13+ (19)
❌ **2026-12-18 1-leg @ 1.59x** (Skams Lab card single (not played)) → -1.0u · model said 66.9% · ❌ Aday Mara points 10+ (6)
❌ **2026-12-18 1-leg @ 1.83x** (Skams Lab card single (not played)) → -1.0u · model said 49.7% · ❌ Jabari Smith Jr. pr 20+ (19)
❌ **2026-12-18 1-leg @ 1.87x** (Skams Lab card single (not played)) → -1.0u · model said 55.1% · ❌ Brook Lopez points 10+ (9)
✅ **2026-12-18 1-leg @ 1.91x** (Skams Lab card single (not played)) → +0.9u · model said 40.5% · ✅ Tari Eason points 9+ (15)
✅ **2026-12-18 1-leg @ 3.8x** (Skams Lab card single (not played)) → +2.8u · model said 14.4% · ✅ Tari Eason points 13+ (15)
❌ **2026-12-18 1-leg @ 1.36x** (Skams Lab card single (not played)) → -1.0u · model said 68.8% · ❌ Isaiah Hartenstein rebounds 8+ (5)
❌ **2026-12-18 1-leg @ 1.38x** (Skams Lab card single (not played)) → -1.0u · model said 70.6% · ❌ LaMelo Ball threes 3+ (2)
✅ **2026-12-18 1-leg @ 1.18x** (Skams Lab card single (not played)) → +0.2u · model said 73.7% · ✅ Amen Thompson pra 20+ (25)
✅ **2026-12-18 1-leg @ 1.58x** (Skams Lab card single (not played)) → +0.6u · model said 54.2% · ✅ Amen Thompson pra 25+ (25)
❌ **2026-12-18 1-leg @ 3.9x** (Skams Lab card single (not played)) → -1.0u · model said 25.0% · ❌ Isaiah Hartenstein double-double
✅ **2026-12-18 1-leg @ 2.45x** (Mix: single (sportsbook price from slip p3)) → +1.5u · model said 50.5% · ✅ Stephen Curry rebounds 4+ (7)
❌ **2026-12-18 3-leg @ 8.13x** (Mix: steady 3-leg) → -1.0u · model said 17.9% · ✅ Stephen Curry rebounds 4+ (7) · ✅ DET ml · ❌ Isaiah Hartenstein ra 12+ (9)
❌ **2026-12-18 2-leg @ 39.68x** (Mix: upside 2-leg) → -1.0u · model said 4.1% · ❌ Jakob Poeltl assists 4+ (0) · ✅ Ausar Thompson rebounds 12+ (13)
❌ **2026-12-18 1-leg @ 6.2x** (Mix: single) → -1.0u · model said 22.8% · ❌ Jakob Poeltl assists 4+ (0)
✅ **2026-12-18 1-leg @ 6.4x** (Mix: single) → +5.4u · model said 18.2% · ✅ Ausar Thompson rebounds 12+ (13)
❌ **2026-12-18 1-leg @ 5.2x** (Mix: single) → -1.0u · model said 21.8% · ❌ Desmond Bane threes 6+ (2)
❌ **2026-12-18 1-leg @ 1.83x** (Mix: single) → -1.0u · model said 60.3% · ❌ Yaxel Lendeborg ra 12+ (8)
✅ **2026-12-18 1-leg @ 1.93x** (Mix: single) → +0.9u · model said 56.7% · ✅ DET ml
❌ **2026-12-18 1-leg @ 1.72x** (Mix: single) → -1.0u · model said 62.4% · ❌ Isaiah Hartenstein ra 12+ (9)
❌ **2026-12-18 1-leg @ 1.59x** (Mix: single) → -1.0u · model said 66.9% · ❌ Aday Mara points 10+ (6)
❌ **2026-12-18 1-leg @ 2.21x** (Mix: single) → -1.0u · model said 47.9% · ❌ Peyton Watson rebounds 4+ (3)
❌ **2026-12-18 2-leg @ 4.21x** (Mix: steady 2-leg) → -1.0u · model said 31.5% · ✅ Stephen Curry rebounds 4+ (7) · ❌ Isaiah Hartenstein ra 12+ (9)
❌ **2026-12-18 3-leg @ 7.53x** (Mix: steady 3-leg (alt)) → -1.0u · model said 19.2% · ✅ Stephen Curry rebounds 4+ (7) · ✅ DET ml · ❌ Aday Mara points 10+ (6)
❌ **2026-12-18 3-leg @ 206.3x** (Mix: upside 3-leg) → -1.0u · model said 0.9% · ❌ Jakob Poeltl assists 4+ (0) · ✅ Ausar Thompson rebounds 12+ (13) · ❌ Desmond Bane threes 6+ (2)
❌ **2026-12-19 6-leg @ 25.33x** (Outside slip: 6-leg SGP+ (POR@CHA, ORL@ATL, CHI@DAL)) → -1.0u · model said 2.5% · ✅ Coby White assists 4+ (4) · ✅ Jrue Holiday assists 4+ (6) · ❌ Anthony Black assists 6+ (4) · ✅ Kingston Flemings assists 6+ (6) · ✅ Cooper Flagg assists 8+ (8) · ✅ Cooper Flagg rebounds 7+ (7)
❌ **2026-12-19 6-leg @ 9.03x** (Outside slip: 6-leg SGP+ alt (POR@CHA, CHI@DAL, ORL@ATL)) → -1.0u · model said 6.7% · ✅ Coby White assists 4+ (4) · ✅ Jrue Holiday assists 3+ (6) · ✅ Cooper Flagg assists 8+ (8) · ✅ Cooper Flagg rebounds 6+ (7) · ✅ Kingston Flemings assists 5+ (6) · ❌ Anthony Black assists 5+ (4)
❌ **2026-12-19 1-leg @ 1.602x** (Skams: Holiday 10+ pts) → -1.0u · model said 68.0% · ❌ Jrue Holiday points 10+ (9)
✅ **2026-12-19 1-leg @ 2.0x** (Skams: Daniels 9+ reb) → +1.0u · model said 53.3% · ✅ Dyson Daniels rebounds 9+ (9)
✅ **2026-12-19 1-leg @ 1.98x** (Skams: Henderson 5+ RA) → +1.0u · model said 50.3% · ✅ Scoot Henderson ra 5+ (6)
✅ **2026-12-19 1-leg @ 1.885x** (Skams: Morant 2+ threes) → +0.9u · model said 43.6% · ✅ Ja Morant threes 2+ (4)
✅ **2026-12-19 1-leg @ 1.87x** (Skams: Aldama 8+ RA) → +0.9u · model said 46.9% · ✅ Santi Aldama ra 8+ (12)
✅ **2026-12-19 1-leg @ 2.18x** (Skams: Braun 3+ ast) → +1.2u · model said 44.8% · ✅ Christian Braun assists 3+ (4)
❌ **2026-12-19 1-leg @ 1.73x** (Skams: Holiday 2+ threes) → -1.0u · model said 62.1% · ❌ Jrue Holiday threes 2+ (1)
❌ **2026-12-19 1-leg @ 3.04x** (Skams: Holiday 3+ threes) → -1.0u · model said 38.4% · ❌ Jrue Holiday threes 3+ (1)
❌ **2026-12-19 1-leg @ 3.28x** (Skams: Okongwu 2+ blk) → -1.0u · model said 33.7% · ❌ Onyeka Okongwu blocks 2+ (0)
✅ **2026-12-19 1-leg @ 2.92x** (Skams: Marshall 2+ stl) → +1.9u · model said 38.9% · ✅ Naji Marshall steals 2+ (2)
❌ **2026-12-19 1-leg @ 10.2x** (Skams: Aldama double-double) → -1.0u · model said 5.0% · ❌ Santi Aldama double-double
✅ **2026-12-19 1-leg @ 1.236x** (Skams: Holiday 10+ PA) → +0.2u · model said 86.5% · ✅ Jrue Holiday pa 10+ (15)
✅ **2026-12-19 1-leg @ 1.203x** (Skams: WCJ 13+ PR) → +0.2u · model said 77.7% · ✅ Wendell Carter Jr. pr 13+ (17)
✅ **2026-12-19 1-leg @ 1.41x** (Skams: Mavs ML (priced at Underdog 1.41x)) → +0.4u · model said 66.9% · ✅ DAL ml
✅ **2026-12-19 15-leg @ 18.43x** (Outside slip: 15-leg SGP (POR@CHA)) → +17.4u · model said 0.0% · ✅ Coby White points 20+ (30) · ✅ Ja Morant points 20+ (31) · ✅ Naz Reid points 15+ (28) · ✅ Scoot Henderson points 15+ (18) · ✅ Brandon Miller points 15+ (18) · ✅ Toumani Camara points 10+ (23) · ✅ Jrue Holiday points 5+ (9) · ✅ Deni Avdija assists 6+ (9) · ✅ Ja Morant assists 4+ (7) · ✅ Jrue Holiday assists 2+ (6) · ✅ Grayson Allen assists 2+ (2) · ✅ Deni Avdija rebounds 8+ (12) · ✅ Naz Reid rebounds 8+ (8) · ✅ Donovan Clingan rebounds 8+ (10) · ✅ Moussa Diabate rebounds 6+ (9)

