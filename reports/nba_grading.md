## NBA grading: one page

### Projections vs. box scores (players projected 18+ min)
_Targets: over median ≈ 50%, inside 80% range ≈ 80%, inside 90% range ≈ 90% (85% at least; old_90 = how it was cut before Dec 22) · avg miss: lower is better._

| stat   |   players | over_median   | inside_80   | inside_90   | old_90   |   avg_miss |
|:-------|----------:|:--------------|:------------|:------------|:---------|-----------:|
| PTS    |      3168 | 46%           | 81%         | 90%         | 89%      |        5   |
| REB    |      3168 | 49%           | 89%         | 93%         | 96%      |        2   |
| AST    |      3168 | 47%           | 91%         | 94%         | 96%      |        1.5 |
| 3PM    |      3168 | 48%           | 94%         | 95%         | 98%      |        1   |
| PRA    |      3168 | 47%           | 82%         | 91%         | 91%      |        6.4 |

### 📒 NBA paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-30) | 18 | 8–10 | -3.2 | -17.7% |
|   · props | 8 | 6–2 | +3.2 | +39.8% |
|   · game lines | 10 | 2–8 | -6.4 | -63.7% |
| All graded | 810 | 419–391 | -17.3 | -2.1% |
|   · props | 569 | 300–269 | -15.5 | -2.7% |
|   · game lines | 241 | 119–122 | -1.8 | -0.8% |
| ⚠️ EV over +30% (not in totals) | 53 | 28–25 | +14.2 | +26.7% |

### 🧪 Shadow tests
- `nba_star_out`: about even after 252 lines (error 0.682 vs 0.682 live)
- `nba_dvp`: about even after 231 lines (error 0.705 vs 0.703 live)
- `game_market50`: about even after 178 lines (error 0.686 vs 0.686 live)
- `nba_defense`: ahead of live after 132 lines (error 0.658 vs 0.662 live)
_Promoted only after a few hundred graded lines, and only if it is more accurate._

<details><summary>Appendix: every table and last night's lines</summary>

### Your logged lines (model's side)
_7223 graded · 333 void (didn't play) · pushes excluded · units = 1 unit on the model's side at your multipliers_

| bucket   |   lines | model_hit   |   units |   priced |
|:---------|--------:|:------------|--------:|---------:|
| ⚪ <55%   |    2451 | 50%         | -253.69 |     2450 |
| 🟡 55–60% |    2026 | 53%         | -154.49 |     2024 |
| 🟢 60%+   |    2746 | 59%         | -135.13 |     2650 |

#### Model alone vs. market-adjusted (50/50 mix)
_Market-adjusted = half model, half Underdog's no-vig price, as a fixed yardstick (the line bot now uses the learned mix below). NBA props stay tracking only until one of these makes money over a few weeks._

**Model alone**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   3375 | 53%   | -191.38 | -5.7%     |
| EV > +5%  |   2159 | 53%   |  -86.8  | -4.0%     |
| EV > +10% |   1290 | 52%   |  -78.84 | -6.1%     |

**Market-adjusted**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   1274 | 54%   |  -35.59 | -2.8%     |
| EV > +5%  |    412 | 56%   |    6.87 | +1.7%     |
| EV > +10% |    151 | 57%   |    4.04 | +2.7%     |

#### How much the % trusts the model vs. Underdog (learned)
_Exponential weights over 7223 graded priced lines, recent lines count more; overall 77% market. Lower log loss = better forecasts._

| stat     |   lines | market   | model   | log loss model / market   |
|:---------|--------:|:---------|:--------|:--------------------------|
| assists  |    1316 | 79%      | 21%     | 0.674 / 0.664             |
| points   |    1094 | 80%      | 19%     | 0.700 / 0.688             |
| pra      |    1604 | 80%      | 20%     | 0.703 / 0.687             |
| ra       |      27 | 58%      | 42%     | 0.603 / 0.601             |
| rebounds |    1652 | 57%      | 43%     | 0.685 / 0.683             |
| steals   |      17 | 62%      | 38%     | 0.681 / 0.627             |
| stocks   |       8 | 58%      | 42%     | 0.647 / 0.638             |
| threes   |    1505 | 79%      | 21%     | 0.681 / 0.674             |


**🧪 Shadow `nba_star_out`:** NBA props when a teammate star has no Underdog line: 90% market instead of the learned mix · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      252 |     0.6824 |      5 |    -1   | -20.6%    |
| since it started | shadow    |      252 |     0.6823 |      0 |     0   | –         |
| all logged lines | live      |      565 |     0.6739 |     13 |     2.4 | +18.4%    |
| all logged lines | shadow    |      565 |     0.6744 |      0 |     0   | –         |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nba_dvp`:** NBA defense vs. position: guards' assists and centers' points / PRA scaled by what this defense has allowed that position vs. our projections (live: team-wide defense only). Both before Underdog's price is mixed in · started 2026-12-22

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      231 |     0.7032 |     89 |    -1.9 | -2.2%     |
| since it started | shadow    |      231 |     0.7049 |     93 |    -9.3 | -10.0%    |
| all logged lines | live      |      231 |     0.7032 |     89 |    -1.9 | -2.2%     |
| all logged lines | shadow    |      231 |     0.7049 |     93 |    -9.3 | -10.0%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**Wed Dec 30 results:** model 132–126 · 🟢 54–48 · -35.25 units
✅ Alvarado (NY) u3.5 reb · 90% → 2  
✅ Smart (HOU) u15.5 pra · 89% → 15  
✅ Maluach (PHX) u0.5 3pm · 89% → 0  
✅ Thompson (HOU) u9.5 reb · 87% → 7  
❌ Shead (TOR) u3.5 reb · 86% → 5  
❌ Brown (PHI) u44.5 pra · 85% → 45  
✅ Bassey (GS) u11.5 reb · 84% → 11  
❌ Maxey (PHI) u44.5 pra · 82% → 47  
✅ Bona (PHI) u14.5 pra · 82% → 8  
✅ Santos (GS) o14.5 pra · 81% → 24  
❌ Murray-Boyles (TOR) u26.5 pra · 79% → 28  
✅ Smart (HOU) u3.5 ast · 79% → 2  
✅ Lendeborg (GS) o14.5 pts · 77% → 19  
✅ Dybantsa (WSH) o6.5 reb · 76% → 7  
❌ Murray-Boyles (TOR) u15.5 pts · 76% → 16  
❌ Young (WSH) o30.5 pra · 76% → 27  
✅ Williams (GS) u1.5 3pm · 75% → 1  
✅ Thompson (HOU) u19.5 pts · 75% → 15  
❌ Smart (HOU) u2.5 reb · 75% → 3  
✅ Podziemski (GS) o14.5 pts · 75% → 26  
✅ Bona (PHI) u6.5 reb · 75% → 6  
❌ Shead (TOR) u19.5 pra · 74% → 32  
✅ Smith (HOU) u6.5 reb · 73% → 2  
✅ Young (WSH) o8.5 ast · 73% → 9  
❌ Smart (HOU) u1.5 3pm · 73% → 2  
✅ Murray-Boyles (TOR) u7.5 reb · 72% → 7  
❌ Maxey (PHI) u29.5 pts · 71% → 34  
✅ Edgecombe (PHI) u29.5 pra · 71% → 14  
❌ Poeltl (TOR) u8.5 reb · 70% → 9  
❌ Barrett (TOR) u23.5 pts · 70% → 35  
❌ Young (WSH) o19.5 pts · 70% → 17  
❌ Poeltl (TOR) u23.5 pra · 69% → 30  
✅ Sarr (WSH) o23.5 pra · 69% → 29  
✅ Thomas (UTAH) u17.5 pra · 69% → 5  
❌ Shamet (NY) o1.5 3pm · 69% → 0  
✅ Queen (NO) u0.5 3pm · 69% → 0  
✅ Santos (GS) o2.5 ast · 69% → 3  
❌ Sheppard (HOU) u2.5 ast · 69% → 5  
❌ George (UTAH) u8.5 ast · 69% → 11  
❌ Smith (HOU) u22.5 pra · 69% → 33  
✅ Reed (DET) u0.5 3pm · 68% → 0  
✅ Hield (CHI) o1.5 3pm · 68% → 2  
✅ Podziemski (GS) o2.5 3pm · 68% → 6  
❌ Barrett (TOR) u33.5 pra · 68% → 46  
❌ Thompson (HOU) u4.5 ast · 68% → 5  
✅ Anunoby (NY) u2.5 ast · 67% → 2  
❌ George (BOS) u3.5 3pm · 67% → 4  
✅ Wilson (CHI) o3.5 reb · 67% → 5  
✅ Kennard (PHX) o0.5 3pm · 67% → 3  
❌ Sengun (HOU) u9.5 reb · 67% → 10  
✅ Sarr (WSH) o13.5 pts · 66% → 24  
✅ Queta (BOS) u2.5 ast · 66% → 0  
✅ Bridges (NY) u2.5 3pm · 66% → 2  
✅ Coulibaly (WSH) o0.5 3pm · 66% → 1  
❌ Lendeborg (GS) o4.5 ast · 66% → 2  
❌ Sarr (WSH) o7.5 reb · 66% → 4  
❌ Dybantsa (WSH) o30.5 pra · 66% → 28  
✅ Queta (BOS) u22.5 pra · 65% → 16  
✅ Reed (DET) u2.5 ast · 65% → 2  
❌ Poeltl (TOR) u12.5 pts · 65% → 19  
❌ Smith (HOU) u14.5 pts · 65% → 28  
✅ Williamson (NO) u0.5 3pm · 65% → 0  
❌ Wilson (CHI) o17.5 pra · 64% → 9  
❌ Coulibaly (WSH) o3.5 reb · 64% → 2  
✅ Maluach (PHX) u17.5 pra · 64% → 10  
✅ Jenkins (DET) u17.5 pts · 64% → 15  
✅ White (BOS) u2.5 3pm · 63% → 1  
❌ Hart (NY) u5.5 ast · 63% → 6  
✅ Murray (PHX) u1.5 3pm · 63% → 1  
✅ Bailey (UTAH) u5.5 reb · 63% → 4  
❌ Lendeborg (GS) o1.5 3pm · 63% → 1  
❌ Markkanen (UTAH) u3.5 3pm · 63% → 5  
✅ Murray (PHX) u4.5 reb · 63% → 1  
❌ Pritchard (BOS) u23.5 pra · 62% → 35  
✅ Queen (NO) o5.5 reb · 62% → 10  
✅ Fears (NO) u1.5 3pm · 62% → 0  
✅ Walter (TOR) u16.5 pra · 62% → 14  
❌ Walter (TOR) u3.5 reb · 62% → 4  
❌ Claxton (CHI) u6.5 reb · 62% → 12  
✅ Brunson (NY) u27.5 pts · 62% → 23  
✅ Lendeborg (GS) o6.5 reb · 62% → 7  
✅ Battle (TOR) o1.5 3pm · 62% → 2  
❌ Anunoby (NY) u2.5 3pm · 62% → 3  
❌ Barrett (TOR) u4.5 ast · 62% → 6  
✅ Bassey (GS) u22.5 pra · 61% → 21  
❌ Anunoby (NY) u5.5 reb · 61% → 8  
❌ Santos (GS) u14.5 pts · 61% → 16  
❌ Booker (PHX) u29.5 pts · 61% → 36  
❌ Dybantsa (WSH) o19.5 pts · 61% → 19  
❌ Walsh (BOS) u3.5 reb · 61% → 4  
✅ Shead (TOR) o0.5 3pm · 61% → 1  
✅ Maxey (PHI) u2.5 3pm · 61% → 1  
❌ Joe (DET) u3.5 ast · 61% → 4  
✅ Towns (NY) u13.5 reb · 61% → 13  
❌ Young (WSH) o2.5 3pm · 61% → 2  
❌ Richard (GS) o0.5 3pm · 61% → 0  
❌ Williamson (NO) o2.5 ast · 61% → 0  
✅ Brunson (NY) u36.5 pra · 60% → 33  
✅ Murray (PHX) u14.5 pts · 60% → 9  
❌ Podziemski (GS) o4.5 reb · 60% → 4  
❌ George (BOS) u26.5 pra · 60% → 33  
✅ Brunson (NY) u2.5 3pm · 60% → 1  
✅ Buzelis (CHI) o1.5 3pm · 60% → 3  
❌ Maluach (PHX) u7.5 reb · 60% → 8  
❌ Booker (PHX) u37.5 pra · 60% → 43  
❌ Jenkins (DET) u2.5 3pm · 60% → 3  
✅ Dybantsa (WSH) u1.5 3pm · 60% → 0  
✅ George (UTAH) u2.5 3pm · 59% → 2  
❌ George (UTAH) u31.5 pra · 59% → 34  
✅ Joe (DET) u3.5 3pm · 59% → 1  
❌ Murray-Boyles (TOR) u2.5 ast · 59% → 5  
❌ Towns (NY) u38.5 pra · 59% → 41  
❌ Markkanen (UTAH) u29.5 pra · 59% → 33  
❌ Fears (NO) o23.5 pra · 59% → 14  
✅ Giddey (CHI) u1.5 3pm · 59% → 1  
✅ Sensabaugh (UTAH) o1.5 3pm · 58% → 3  
❌ Queen (NO) u2.5 ast · 58% → 6  
✅ Tatum (BOS) u40.5 pra · 58% → 40  
✅ Bridges (PHX) u6.5 reb · 58% → 6  
❌ Pritchard (BOS) u2.5 3pm · 58% → 5  
❌ Anunoby (NY) u23.5 pra · 58% → 35  
❌ Bailey (UTAH) o1.5 3pm · 58% → 0  
❌ Podziemski (GS) o4.5 ast · 58% → 2  
✅ Bridges (NY) u14.5 pts · 58% → 14  
✅ Booker (PHX) u3.5 reb · 58% → 1  
✅ Robinson (DET) u3.5 3pm · 58% → 3  
✅ Mykhailiuk (UTAH) o1.5 3pm · 58% → 7  
✅ Hart (NY) u7.5 reb · 58% → 7  
❌ Booker (PHX) u2.5 3pm · 58% → 5  
❌ Green (NO) o2.5 ast · 57% → 1  
❌ Joe (DET) u16.5 pts · 57% → 20  
✅ Thompson (DET) u8.5 reb · 57% → 6  
✅ Johnson (WSH) o1.5 3pm · 57% → 2  
✅ Jones (CHI) o17.5 pra · 57% → 21  
❌ Markkanen (UTAH) u6.5 reb · 57% → 8  
✅ White (BOS) u22.5 pra · 57% → 10  
✅ Bridges (NY) u21.5 pra · 57% → 15  
✅ Jackson (UTAH) u4.5 reb · 57% → 4  
❌ Giddey (CHI) o7.5 ast · 57% → 6  
❌ Sensabaugh (UTAH) u3.5 reb · 57% → 4  
❌ Joe (DET) u22.5 pra · 57% → 28  
❌ Markkanen (UTAH) u20.5 pts · 57% → 24  
✅ Goodwin (PHX) u2.5 ast · 57% → 1  
✅ Brunson (NY) u6.5 ast · 57% → 6  
✅ Queen (NO) o17.5 pra · 57% → 31  
✅ Towns (NY) u20.5 pts · 57% → 20  
✅ Queta (BOS) u7.5 reb · 57% → 5  
❌ Fears (NO) o4.5 ast · 57% → 3  
❌ Green (NO) u16.5 pts · 56% → 19  
✅ Reed (DET) u7.5 reb · 56% → 5  
✅ Bridges (NY) u3.5 ast · 56% → 0  
✅ Murray (PHX) u22.5 pra · 56% → 13  
✅ Thomas (UTAH) u2.5 ast · 56% → 0  
❌ George (BOS) u4.5 reb · 56% → 5  
❌ Powell (CHI) u2.5 3pm · 56% → 3  
✅ Sarr (WSH) o1.5 3pm · 56% → 2  
✅ Scheierman (BOS) o3.5 reb · 56% → 8  
❌ Jenkins (DET) u3.5 reb · 56% → 4  
❌ Barrett (TOR) u1.5 3pm · 56% → 2  
❌ Maxey (PHI) u3.5 reb · 56% → 5  
❌ Walter (TOR) o1.5 3pm · 56% → 1  
❌ Wilson (CHI) o1.5 3pm · 56% → 0  
✅ Brown (PHI) o19.5 pts · 55% → 36  
❌ Gillespie (PHX) u2.5 3pm · 55% → 3  
❌ Sengun (HOU) u6.5 ast · 55% → 9  
✅ Podziemski (GS) o29.5 pra · 55% → 32  
❌ Tatum (BOS) u6.5 ast · 55% → 10  
✅ Goodwin (PHX) u15.5 pra · 55% → 11  
❌ Giddey (CHI) o24.5 pra · 55% → 19  
✅ Edgecombe (PHI) u5.5 reb · 55% → 4  
❌ Anunoby (NY) u15.5 pts · 55% → 25  
✅ Barrett (TOR) u5.5 reb · 55% → 5  
❌ Carrington (WSH) u2.5 ast · 55% → 3  
❌ Brown (PHI) o3.5 ast · 55% → 3  
✅ Pritchard (BOS) u4.5 ast · 55% → 3  
❌ Dunn (PHX) u4.5 reb · 55% → 5  
✅ White (BOS) u3.5 reb · 55% → 3  
❌ Dybantsa (WSH) o3.5 ast · 55% → 2  
✅ Murray (PHX) u4.5 ast · 55% → 3  
❌ Tatum (BOS) o2.5 3pm · 55% → 2  
❌ George (UTAH) u3.5 reb · 55% → 4  
❌ Bridges (PHX) u16.5 pts · 54% → 33  
✅ Tatum (BOS) u7.5 reb · 54% → 6  
✅ Scheierman (BOS) u1.5 3pm · 54% → 1  
✅ Bailey (UTAH) u21.5 pra · 54% → 21  
❌ Brown (PHI) u5.5 reb · 54% → 6  
❌ Bridges (PHX) u25.5 pra · 54% → 45  
✅ Ighodaro (PHX) u2.5 ast · 54% → 0  
✅ Smith (HOU) o1.5 3pm · 54% → 4  
❌ Thompson (HOU) u24.5 pra · 54% → 27  
✅ Thompson (DET) u25.5 pra · 54% → 21  
✅ George (BOS) u3.5 ast · 54% → 3  
✅ Towns (NY) o3.5 ast · 54% → 8  
✅ Towns (NY) u1.5 3pm · 54% → 1  
❌ Brown (PHI) u1.5 3pm · 54% → 3  
✅ Buzelis (CHI) o20.5 pra · 54% → 24  
❌ Jenkins (DET) u5.5 ast · 54% → 7  
✅ Williams (GS) u3.5 ast · 54% → 3  
✅ Huerter (DET) u3.5 reb · 54% → 0  
✅ Green (NO) o1.5 3pm · 53% → 2  
❌ Goodwin (PHX) u4.5 reb · 53% → 7  
❌ Hart (NY) u1.5 3pm · 53% → 3  
✅ Williams (GS) u2.5 reb · 53% → 2  
✅ Booker (PHX) o4.5 ast · 53% → 6  
✅ Edgecombe (PHI) u14.5 pts · 53% → 8  
✅ Buzelis (CHI) o4.5 reb · 53% → 7  
✅ Hauser (BOS) o1.5 3pm · 53% → 2  
✅ Reed (DET) u21.5 pra · 53% → 9  
✅ Santos (GS) o4.5 reb · 53% → 5  
❌ Williamson (NO) o5.5 reb · 53% → 5  
❌ Huerter (DET) o3.5 ast · 53% → 2  
❌ Jones (CHI) u4.5 ast · 53% → 5  
✅ Green (NO) o21.5 pra · 53% → 22  
✅ Robinson (DET) u14.5 pts · 53% → 11  
❌ Gillespie (PHX) u17.5 pra · 53% → 25  
✅ Bridges (PHX) o1.5 3pm · 53% → 6  
✅ Jackson (UTAH) u19.5 pra · 52% → 14  
❌ Claxton (CHI) u17.5 pra · 52% → 22  
✅ Carrington (WSH) u1.5 3pm · 52% → 0  
❌ Bailey (UTAH) o13.5 pts · 52% → 12  
❌ Gillespie (PHX) u10.5 pts · 52% → 19  
❌ Huerter (DET) u1.5 3pm · 52% → 2  
❌ Hart (NY) u21.5 pra · 52% → 28  
❌ Fears (NO) o15.5 pts · 52% → 8  
✅ Williamson (NO) u22.5 pts · 52% → 17  
✅ Giddey (CHI) u6.5 reb · 52% → 5  
✅ Bridges (NY) u3.5 reb · 52% → 1  
❌ Edgecombe (PHI) o1.5 3pm · 52% → 0  
✅ Dunn (PHX) o0.5 3pm · 52% → 1  
✅ Graves (TOR) u4.5 reb · 52% → 2  
✅ Powell (CHI) u23.5 pra · 52% → 17  
❌ Lendeborg (GS) o34.5 pra · 51% → 28  
✅ Thompson (DET) u5.5 ast · 51% → 5  
❌ Sengun (HOU) o19.5 pts · 51% → 17  
✅ Niang (GS) o1.5 3pm · 51% → 2  
❌ White (BOS) o4.5 ast · 51% → 2  
✅ Battle (TOR) o3.5 reb · 51% → 5  
❌ Maxey (PHI) u5.5 ast · 51% → 8  
❌ Battle (TOR) o14.5 pra · 51% → 14  
❌ Robinson (BOS) u6.5 reb · 51% → 7  
✅ Robinson (DET) u2.5 ast · 51% → 0  
❌ Green (NO) o3.5 reb · 51% → 2  
✅ Williamson (NO) u31.5 pra · 51% → 22  
❌ Sengun (HOU) u34.5 pra · 51% → 36  
❌ Sheppard (HOU) u1.5 3pm · 51% → 3  
❌ Ighodaro (PHX) o12.5 pra · 51% → 10  
❌ Edgecombe (PHI) o4.5 ast · 51% → 2  
❌ Gillespie (PHX) u3.5 ast · 51% → 4  
❌ George (UTAH) u18.5 pts · 51% → 19  
❌ Goodwin (PHX) o1.5 3pm · 51% → 1  
❌ Bridges (PHX) u2.5 ast · 50% → 6  
✅ Jenkins (DET) o23.5 pra · 50% → 26  
❌ Williams (GS) u19.5 pra · 50% → 23  
❌ Robinson (DET) o19.5 pra · 50% → 12  
❌ Ighodaro (PHX) u4.5 reb · 50% → 6  
✅ Fears (NO) u4.5 reb · 50% → 3  
✅ Santos (GS) o1.5 3pm · 50% → 2  
✅ Johnson (WSH) o15.5 pra · 50% → 20  

### NBA game lines
_612 graded · model's side on every line; edges are paper-traded below_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |     294 | 61%              |
| spread |     159 | 57%              |
| total  |     159 | 51%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      178 |     0.6861 |     97 |     6.7 | +6.9%     |
| since it started | shadow    |      178 |     0.6857 |     32 |     1.5 | +4.8%     |
| all logged lines | live      |      318 |     0.6876 |    179 |     8.8 | +4.9%     |
| all logged lines | shadow    |      318 |     0.6849 |     67 |     8   | +11.9%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nba_defense`:** NBA game lines counting team defense at full weight, adjusted for opponents faced, plus who's playing (live counts defense at half and ignores who's out) · started 2026-12-23

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      132 |     0.6624 |     59 |    -1.1 | -1.8%     |
| since it started | shadow    |      132 |     0.6582 |     39 |     5.9 | +15.1%    |
| all logged lines | live      |      132 |     0.6624 |     59 |    -1.1 | -1.8%     |
| all logged lines | shadow    |      132 |     0.6582 |     39 |     5.9 | +15.1%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._


</details>
