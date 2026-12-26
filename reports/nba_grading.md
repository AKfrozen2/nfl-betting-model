## NBA grading: one page

### Projections vs. box scores (players projected 18+ min)
_Targets: over median ≈ 50%, inside 80% range ≈ 80%, inside 90% range ≈ 90% (85% at least; old_90 = how it was cut before Dec 22) · avg miss: lower is better._

| stat   |   players | over_median   | inside_80   | inside_90   | old_90   |   avg_miss |
|:-------|----------:|:--------------|:------------|:------------|:---------|-----------:|
| PTS    |      2829 | 46%           | 81%         | 91%         | 89%      |        5   |
| REB    |      2829 | 49%           | 89%         | 93%         | 96%      |        2   |
| AST    |      2829 | 47%           | 91%         | 94%         | 96%      |        1.5 |
| 3PM    |      2829 | 48%           | 94%         | 96%         | 98%      |        1   |
| PRA    |      2829 | 47%           | 82%         | 91%         | 91%      |        6.4 |

### 📒 NBA paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-25) | 12 | 5–7 | -2.2 | -18.7% |
|   · props | 1 | 1–0 | +0.8 | +80.0% |
|   · game lines | 11 | 4–7 | -3.0 | -27.6% |
| All graded | 771 | 400–371 | -14.6 | -1.9% |
|   · props | 553 | 291–262 | -16.6 | -3.0% |
|   · game lines | 218 | 109–109 | +2.1 | +0.9% |
| ⚠️ EV over +30% (not in totals) | 49 | 25–24 | +9.9 | +20.3% |

### 🧪 Shadow tests
- `nba_star_out`: about even after 205 lines (error 0.683 vs 0.684 live)
- `nba_dvp`: behind live after 144 lines (error 0.713 vs 0.709 live)
- `game_market50`: about even after 152 lines (error 0.686 vs 0.685 live)
- `nba_defense`: ahead of live after 80 lines (error 0.673 vs 0.680 live)
_Promoted only after a few hundred graded lines, and only if it is more accurate._

<details><summary>Appendix: every table and last night's lines</summary>

### Your logged lines (model's side)
_6601 graded · 308 void (didn't play) · pushes excluded · units = 1 unit on the model's side at your multipliers_

| bucket   |   lines | model_hit   |   units |   priced |
|:---------|--------:|:------------|--------:|---------:|
| ⚪ <55%   |    2222 | 50%         | -241.46 |     2221 |
| 🟡 55–60% |    1850 | 53%         | -145.61 |     1848 |
| 🟢 60%+   |    2529 | 59%         | -124.01 |     2435 |

#### Model alone vs. market-adjusted (50/50 mix)
_Market-adjusted = half model, half Underdog's no-vig price, as a fixed yardstick (the line bot now uses the learned mix below). NBA props stay tracking only until one of these makes money over a few weeks._

**Model alone**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   3098 | 53%   | -178.96 | -5.8%     |
| EV > +5%  |   1987 | 54%   |  -75.73 | -3.8%     |
| EV > +10% |   1171 | 52%   |  -69.49 | -5.9%     |

**Market-adjusted**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   1162 | 55%   |  -20.29 | -1.7%     |
| EV > +5%  |    375 | 56%   |    5.72 | +1.5%     |
| EV > +10% |    130 | 59%   |    8.2  | +6.3%     |

#### How much the % trusts the model vs. Underdog (learned)
_Exponential weights over 6601 graded priced lines, recent lines count more; overall 77% market. Lower log loss = better forecasts._

| stat     |   lines | market   | model   | log loss model / market   |
|:---------|--------:|:---------|:--------|:--------------------------|
| assists  |    1217 | 75%      | 25%     | 0.671 / 0.663             |
| points   |    1007 | 80%      | 20%     | 0.700 / 0.688             |
| pra      |    1458 | 81%      | 19%     | 0.702 / 0.686             |
| ra       |      27 | 58%      | 42%     | 0.603 / 0.601             |
| rebounds |    1508 | 55%      | 45%     | 0.683 / 0.682             |
| steals   |      17 | 63%      | 37%     | 0.681 / 0.627             |
| stocks   |       8 | 58%      | 42%     | 0.647 / 0.638             |
| threes   |    1359 | 83%      | 17%     | 0.684 / 0.677             |


**🧪 Shadow `nba_star_out`:** NBA props when a teammate star has no Underdog line: 90% market instead of the learned mix · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      205 |     0.6844 |      3 |    -1.2 | -41.0%    |
| since it started | shadow    |      205 |     0.6834 |      0 |     0   | –         |
| all logged lines | live      |      518 |     0.674  |     12 |     3.2 | +26.9%    |
| all logged lines | shadow    |      518 |     0.6741 |      0 |     0   | –         |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nba_dvp`:** NBA defense vs. position: guards' assists and centers' points / PRA scaled by what this defense has allowed that position vs. our projections (live: team-wide defense only). Both before Underdog's price is mixed in · started 2026-12-22

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      144 |     0.7092 |     54 |    -6.7 | -12.4%    |
| since it started | shadow    |      144 |     0.713  |     58 |   -10.4 | -18.0%    |
| all logged lines | live      |      144 |     0.7092 |     54 |    -6.7 | -12.4%    |
| all logged lines | shadow    |      144 |     0.713  |     58 |   -10.4 | -18.0%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**Fri Dec 25 results:** model 116–101 · 🟢 52–38 · -17.67 units
✅ Grimes (LAL) u26.5 pra · 74% → 25  
✅ Bona (PHI) u5.5 reb · 74% → 2  
✅ Grimes (LAL) u18.5 pts · 74% → 18  
❌ Queta (BOS) u0.5 3pm · 73% → 1  
✅ Dosunmu (MIN) o1.5 3pm · 72% → 3  
❌ Ball (MIN) o3.5 3pm · 71% → 3  
✅ Antetokounmpo (MIA) u12.5 reb · 71% → 7  
❌ Anunoby (NY) o1.5 3pm · 70% → 0  
✅ George (BOS) u28.5 pra · 70% → 11  
✅ LaRavia (LAL) o0.5 3pm · 69% → 1  
✅ Lendeborg (GS) o3.5 ast · 69% → 8  
✅ Santos (GS) o0.5 3pm · 69% → 1  
❌ Pritchard (BOS) u23.5 pra · 69% → 27  
✅ Harper (SA) u1.5 3pm · 69% → 0  
❌ Maxey (PHI) u25.5 pts · 69% → 29  
✅ Hartenstein (OKC) u4.5 ast · 68% → 2  
✅ Harper (SA) u28.5 pra · 68% → 16  
✅ Maxey (PHI) u2.5 3pm · 68% → 2  
✅ George (BOS) u19.5 pts · 68% → 6  
✅ Harper (SA) u5.5 reb · 68% → 3  
❌ Walsh (BOS) u3.5 reb · 68% → 7  
❌ Sexton (LAL) u18.5 pra · 67% → 23  
❌ Tatum (BOS) u28.5 pts · 67% → 30  
❌ Maxey (PHI) u33.5 pra · 67% → 37  
✅ Tatum (BOS) u43.5 pra · 67% → 43  
❌ Podziemski (GS) o3.5 ast · 67% → 3  
✅ Harper (SA) u18.5 pts · 66% → 4  
✅ Jones (DEN) o0.5 3pm · 66% → 1  
✅ Braun (DEN) u1.5 3pm · 66% → 1  
✅ Wembanyama (SA) u2.5 3pm · 66% → 2  
❌ Stirtz (OKC) o1.5 3pm · 66% → 0  
✅ Braun (DEN) u4.5 reb · 66% → 3  
❌ Sexton (LAL) u13.5 pts · 65% → 14  
✅ Gilgeous-Alexander (OKC) u4.5 reb · 65% → 4  
❌ Wembanyama (SA) u12.5 reb · 65% → 13  
✅ Dosunmu (MIN) o3.5 ast · 65% → 4  
✅ Antetokounmpo (MIA) u43.5 pra · 65% → 29  
✅ Stirtz (OKC) o1.5 ast · 64% → 2  
✅ James (PHI) u7.5 ast · 64% → 6  
❌ Bridges (NY) o1.5 3pm · 64% → 0  
✅ Mamukelashvili (LAL) u4.5 reb · 64% → 1  
❌ Murray (DEN) u6.5 ast · 64% → 7  
✅ White (BOS) u5.5 ast · 64% → 2  
❌ Wembanyama (SA) u44.5 pra · 63% → 54  
❌ Maxey (PHI) u3.5 reb · 63% → 4  
❌ White (BOS) u23.5 pra · 63% → 28  
✅ Robinson (BOS) u7.5 reb · 63% → 6  
❌ Wembanyama (SA) u29.5 pts · 63% → 41  
❌ James (PHI) u6.5 reb · 63% → 12  
❌ Anunoby (NY) u2.5 ast · 63% → 3  
✅ Jokic (DEN) u1.5 3pm · 63% → 0  
✅ Lendeborg (GS) u19.5 pts · 63% → 15  
❌ James (PHI) u33.5 pra · 63% → 42  
✅ Anunoby (NY) o4.5 reb · 63% → 6  
❌ McDaniels (MIN) o5.5 reb · 63% → 5  
✅ Antetokounmpo (MIA) u5.5 ast · 62% → 1  
✅ Larsson (MIA) u3.5 reb · 62% → 1  
✅ McDaniels (MIN) u4.5 ast · 62% → 3  
✅ Adebayo (MIA) u1.5 3pm · 62% → 0  
✅ Gobert (MIN) o24.5 pra · 62% → 28  
✅ Ball (MIN) o4.5 reb · 62% → 6  
✅ Antetokounmpo (MIA) u26.5 pts · 62% → 21  
❌ Ball (MIN) o21.5 pts · 62% → 21  
✅ Murray (DEN) u4.5 reb · 62% → 3  
✅ Dosunmu (MIN) o26.5 pra · 62% → 29  
❌ Caruso (OKC) o14.5 pra · 62% → 14  
✅ Tatum (BOS) u8.5 reb · 62% → 4  
✅ Reaves (LAL) u40.5 pra · 62% → 38  
✅ Brown (PHI) u22.5 pts · 62% → 12  
❌ White (BOS) u14.5 pts · 62% → 20  
❌ Sexton (LAL) u1.5 3pm · 62% → 2  
❌ Queta (BOS) u7.5 reb · 62% → 9  
❌ Brunson (NY) u3.5 reb · 62% → 7  
✅ Johnson (DEN) u2.5 ast · 62% → 2  
❌ Jokic (DEN) u44.5 pra · 62% → 50  
❌ Pritchard (BOS) u14.5 pts · 61% → 19  
❌ Edgecombe (PHI) u5.5 reb · 61% → 6  
✅ Jokic (DEN) u24.5 pts · 61% → 22  
❌ Tatum (BOS) u3.5 3pm · 61% → 5  
❌ Grimes (LAL) u2.5 3pm · 61% → 3  
✅ Brown (PHI) u31.5 pra · 61% → 18  
✅ Castle (SA) u7.5 ast · 61% → 7  
✅ White (BOS) u2.5 3pm · 61% → 2  
❌ Brunson (NY) o5.5 ast · 61% → 5  
❌ Towns (NY) o3.5 ast · 61% → 2  
✅ Adebayo (MIA) u3.5 ast · 61% → 2  
❌ Queta (BOS) u19.5 pra · 60% → 27  
✅ Brown (PHI) u5.5 reb · 60% → 3  
❌ Pritchard (BOS) u2.5 3pm · 60% → 3  
✅ Edgecombe (PHI) o3.5 ast · 60% → 4  
❌ Johnson (DEN) u17.5 pra · 60% → 22  
❌ Antetokounmpo (MIA) u0.5 3pm · 60% → 2  
❌ Ball (MIN) o35.5 pra · 60% → 31  
❌ Harper (SA) u4.5 ast · 60% → 9  
❌ Gilgeous-Alexander (OKC) u41.5 pra · 60% → 49  
❌ Jokic (DEN) u10.5 reb · 59% → 14  
❌ Bridges (NY) o12.5 pts · 59% → 0  
❌ Gilgeous-Alexander (OKC) u31.5 pts · 59% → 38  
✅ Hart (NY) o20.5 pra · 59% → 30  
✅ Mitchell (MIA) u23.5 pra · 59% → 9  
✅ Reaves (LAL) u28.5 pts · 59% → 25  
❌ Jokic (DEN) u9.5 ast · 59% → 14  
✅ Thompson (MIA) u17.5 pra · 59% → 6  
❌ Castle (SA) o1.5 3pm · 59% → 1  
❌ Pritchard (BOS) u4.5 ast · 59% → 6  
❌ James (PHI) u19.5 pts · 59% → 24  
❌ Dosunmu (MIN) o18.5 pts · 58% → 18  
✅ Braun (DEN) u2.5 ast · 58% → 0  
✅ Podziemski (GS) o15.5 pts · 58% → 16  
✅ Hartenstein (OKC) u11.5 reb · 58% → 9  
❌ Edgecombe (PHI) u23.5 pra · 58% → 31  
✅ George (BOS) u4.5 reb · 58% → 3  
✅ Braun (DEN) u17.5 pra · 58% → 16  
✅ Vassell (SA) o1.5 3pm · 58% → 3  
❌ Ball (MIN) o7.5 ast · 58% → 4  
✅ Champagnie (SA) u17.5 pra · 58% → 14  
❌ Murray (DEN) u34.5 pra · 57% → 37  
❌ Hart (NY) o4.5 ast · 57% → 3  
❌ Thybulle (LAL) u1.5 3pm · 57% → 3  
❌ Anunoby (NY) o22.5 pra · 57% → 17  
✅ Gobert (MIN) o11.5 reb · 57% → 13  
❌ Tatum (BOS) u6.5 ast · 57% → 9  
✅ Johnson (DEN) o2.5 reb · 57% → 5  
❌ Johnson (DEN) u11.5 pts · 57% → 15  
✅ Castle (SA) u28.5 pra · 57% → 14  
❌ Mara (OKC) u8.5 reb · 57% → 10  
✅ Hartenstein (OKC) u25.5 pra · 57% → 19  
❌ Lyles (MIN) o1.5 3pm · 57% → 1  
❌ Podziemski (GS) o25.5 pra · 56% → 24  
✅ Podziemski (GS) o2.5 3pm · 56% → 3  
❌ Towns (NY) o12.5 reb · 56% → 11  
✅ George (BOS) u3.5 ast · 56% → 2  
✅ Santos (GS) o15.5 pra · 56% → 26  
❌ Towns (NY) o36.5 pra · 56% → 28  
❌ Sexton (LAL) u2.5 ast · 56% → 5  
✅ Bridges (NY) o3.5 reb · 56% → 6  
✅ Simons (PHI) o1.5 3pm · 56% → 3  
❌ White (BOS) u3.5 reb · 56% → 6  
✅ Champagnie (SA) u2.5 3pm · 56% → 2  
✅ Santos (GS) o3.5 reb · 56% → 6  
✅ Lendeborg (GS) u7.5 reb · 56% → 7  
✅ Podziemski (GS) u5.5 reb · 55% → 5  
✅ Adebayo (MIA) u8.5 reb · 55% → 7  
❌ LaRavia (LAL) o14.5 pra · 55% → 11  
❌ Williams (OKC) o15.5 pra · 55% → 11  
❌ Bridges (NY) o20.5 pra · 55% → 11  
✅ Grimes (LAL) u3.5 reb · 55% → 2  
✅ Curry (GS) u35.5 pra · 55% → 28  
✅ Reaves (LAL) u6.5 ast · 55% → 6  
✅ Curry (GS) u26.5 pts · 55% → 23  
❌ Williams (LAL) o1.5 3pm · 55% → 0  
❌ Reaves (LAL) u4.5 reb · 55% → 7  
✅ Thompson (MIA) u3.5 3pm · 55% → 0  
✅ Wade (PHI) o3.5 reb · 55% → 4  
✅ Lendeborg (GS) u30.5 pra · 55% → 30  
✅ Lyles (MIN) o5.5 reb · 55% → 6  
✅ Mitchell (MIA) u7.5 ast · 54% → 2  
✅ Santos (GS) o2.5 ast · 54% → 3  
❌ Anunoby (NY) o15.5 pts · 54% → 8  
✅ Kessler (LAL) o11.5 reb · 54% → 15  
✅ McDaniels (MIN) o1.5 3pm · 54% → 2  
❌ Towns (NY) o19.5 pts · 54% → 15  
✅ Mara (OKC) u2.5 ast · 54% → 0  
✅ Murray (DEN) o2.5 3pm · 54% → 5  
❌ McCain (OKC) u21.5 pra · 54% → 37  
❌ Mitchell (MIA) u2.5 reb · 53% → 3  
❌ George (BOS) o2.5 3pm · 53% → 2  
❌ Vassell (SA) u17.5 pra · 53% → 23  
✅ Adebayo (MIA) u29.5 pra · 53% → 19  
✅ Edgecombe (PHI) u1.5 3pm · 53% → 1  
✅ Brown (PHI) u1.5 3pm · 53% → 0  
❌ Grimes (LAL) u3.5 ast · 53% → 5  
✅ Castle (SA) u4.5 reb · 53% → 3  
✅ Harris (SA) o4.5 reb · 53% → 8  
✅ Champagnie (SA) o4.5 reb · 53% → 5  
❌ Williams (OKC) u4.5 reb · 52% → 6  
✅ Gilgeous-Alexander (OKC) o1.5 3pm · 52% → 2  
✅ Thompson (MIA) u12.5 pts · 52% → 2  
❌ Bridges (NY) u3.5 ast · 52% → 5  
✅ Caruso (OKC) o2.5 ast · 52% → 5  
❌ Curry (GS) o3.5 reb · 52% → 3  
✅ Brunson (NY) u2.5 3pm · 52% → 1  
❌ Caruso (OKC) o1.5 3pm · 52% → 0  
❌ Reaves (LAL) o2.5 3pm · 52% → 1  
✅ McCain (OKC) o15.5 pts · 52% → 31  
❌ Vassell (SA) u3.5 reb · 52% → 7  
✅ McDaniels (MIN) o28.5 pra · 52% → 30  
❌ Towns (NY) o1.5 3pm · 52% → 1  
✅ Pritchard (BOS) u2.5 reb · 52% → 2  
❌ McCain (OKC) u2.5 3pm · 52% → 5  
✅ Mara (OKC) o12.5 pts · 52% → 13  
❌ Maxey (PHI) o4.5 ast · 52% → 4  
❌ Wembanyama (SA) o2.5 ast · 52% → 0  
✅ Brunson (NY) o34.5 pra · 52% → 44  
✅ Hart (NY) o1.5 3pm · 51% → 3  
❌ Kessler (LAL) o27.5 pra · 51% → 23  
❌ Hart (NY) u7.5 reb · 51% → 10  
✅ Brown (PHI) u3.5 ast · 51% → 3  
❌ Johnson (DEN) o1.5 3pm · 51% → 1  
✅ Adebayo (MIA) u17.5 pts · 51% → 10  
❌ Vassell (SA) o2.5 ast · 51% → 1  
❌ Edgecombe (PHI) u12.5 pts · 51% → 21  
✅ Dosunmu (MIN) o4.5 reb · 51% → 7  
❌ Mitchell (MIA) o1.5 3pm · 51% → 1  
✅ Jones (DEN) o3.5 reb · 51% → 8  
❌ LaRavia (LAL) u4.5 reb · 51% → 5  
❌ James (PHI) u1.5 3pm · 51% → 2  
✅ Murray (DEN) o22.5 pts · 51% → 27  
✅ Curry (GS) u4.5 3pm · 51% → 4  
❌ Lendeborg (GS) o1.5 3pm · 51% → 1  
✅ Castle (SA) u15.5 pts · 50% → 4  
❌ Gilgeous-Alexander (OKC) u5.5 ast · 50% → 7  
❌ Brunson (NY) u25.5 pts · 50% → 32  
✅ Mara (OKC) u23.5 pra · 50% → 23  
✅ Williams (OKC) u1.5 3pm · 50% → 0  
❌ McDaniels (MIN) u18.5 pts · 50% → 22  
❌ Caruso (OKC) o3.5 reb · 50% → 2  

### NBA game lines
_560 graded · model's side on every line; edges are paper-traded below_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |     268 | 60%              |
| spread |     146 | 57%              |
| total  |     146 | 51%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      152 |     0.6852 |     79 |     7.9 | +10.0%    |
| since it started | shadow    |      152 |     0.6855 |     24 |     2.1 | +8.7%     |
| all logged lines | live      |      292 |     0.6872 |    161 |    10   | +6.2%     |
| all logged lines | shadow    |      292 |     0.6847 |     59 |     8.5 | +14.4%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nba_defense`:** NBA game lines counting team defense at full weight, adjusted for opponents faced, plus who's playing (live counts defense at half and ignores who's out) · started 2026-12-23

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       80 |     0.6797 |     32 |    -1.4 | -4.5%     |
| since it started | shadow    |       80 |     0.6734 |     24 |     1.9 | +8.0%     |
| all logged lines | live      |       80 |     0.6797 |     32 |    -1.4 | -4.5%     |
| all logged lines | shadow    |       80 |     0.6734 |     24 |     1.9 | +8.0%     |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._


</details>
