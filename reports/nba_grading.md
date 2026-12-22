## NBA grading: one page

### Projections vs. box scores (players projected 18+ min)
_Targets: over median ≈ 50%, inside 80% range ≈ 80%, inside 90% range ≈ 90% (85% at least; old_90 = how it was cut before Dec 22) · avg miss: lower is better._

| stat   |   players | over_median   | inside_80   | inside_90   | old_90   |   avg_miss |
|:-------|----------:|:--------------|:------------|:------------|:---------|-----------:|
| PTS    |      2506 | 46%           | 82%         | 91%         | 89%      |        5   |
| REB    |      2506 | 49%           | 89%         | 93%         | 96%      |        2   |
| AST    |      2506 | 47%           | 91%         | 95%         | 96%      |        1.5 |
| 3PM    |      2506 | 48%           | 95%         | 96%         | 98%      |        1   |
| PRA    |      2506 | 47%           | 82%         | 91%         | 91%      |        6.3 |

### 📒 NBA paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-21) | 24 | 13–11 | -0.3 | -1.3% |
|   · props | 4 | 4–0 | +2.9 | +72.0% |
|   · game lines | 20 | 9–11 | -3.2 | -15.9% |
| All graded | 730 | 379–351 | -15.5 | -2.1% |
|   · props | 547 | 287–260 | -18.0 | -3.3% |
|   · game lines | 183 | 92–91 | +2.5 | +1.4% |
| ⚠️ EV over +30% (not in totals) | 47 | 24–23 | +10.0 | +21.3% |

### 🧪 Shadow tests
- `nba_star_out`: about even after 164 lines (error 0.686 vs 0.688 live)
- `game_market50`: about even after 106 lines (error 0.685 vs 0.683 live)
_Promoted only after a few hundred graded lines, and only if it is more accurate._

<details><summary>Appendix: every table and last night's lines</summary>

### Your logged lines (model's side)
_5629 graded · 276 void (didn't play) · pushes excluded · units = 1 unit on the model's side at your multipliers_

| bucket   |   lines | model_hit   |   units |   priced |
|:---------|--------:|:------------|--------:|---------:|
| ⚪ <55%   |    1893 | 50%         | -218.06 |     1892 |
| 🟡 55–60% |    1586 | 53%         | -131.47 |     1584 |
| 🟢 60%+   |    2150 | 60%         |  -94.54 |     2058 |

#### Model alone vs. market-adjusted (50/50 mix)
_Market-adjusted = half model, half Underdog's no-vig price, as a fixed yardstick (the line bot now uses the learned mix below). NBA props stay tracking only until one of these makes money over a few weeks._

**Model alone**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   2621 | 53%   | -155.43 | -5.9%     |
| EV > +5%  |   1691 | 54%   |  -46.56 | -2.8%     |
| EV > +10% |   1003 | 53%   |  -42.59 | -4.2%     |

**Market-adjusted**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |    993 | 56%   |   -5.38 | -0.5%     |
| EV > +5%  |    338 | 57%   |   10.01 | +3.0%     |
| EV > +10% |    119 | 61%   |   10.26 | +8.6%     |

#### How much the % trusts the model vs. Underdog (learned)
_Exponential weights over 5629 graded priced lines, recent lines count more; overall 76% market. Lower log loss = better forecasts._

| stat     |   lines | market   | model   | log loss model / market   |
|:---------|--------:|:---------|:--------|:--------------------------|
| assists  |    1052 | 66%      | 34%     | 0.663 / 0.658             |
| points   |     852 | 78%      | 22%     | 0.699 / 0.688             |
| pra      |    1241 | 82%      | 18%     | 0.704 / 0.686             |
| ra       |      27 | 58%      | 42%     | 0.603 / 0.601             |
| rebounds |    1288 | 61%      | 39%     | 0.686 / 0.682             |
| steals   |      17 | 63%      | 37%     | 0.681 / 0.627             |
| stocks   |       8 | 58%      | 42%     | 0.647 / 0.638             |
| threes   |    1144 | 79%      | 21%     | 0.682 / 0.676             |


**🧪 Shadow `nba_star_out`:** NBA props when a teammate star has no Underdog line: 90% market instead of the learned mix · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      164 |     0.6875 |      3 |    -1.2 | -41.0%    |
| since it started | shadow    |      164 |     0.6859 |      0 |     0   | –         |
| all logged lines | live      |      477 |     0.6742 |     11 |     2.2 | +19.9%    |
| all logged lines | shadow    |      477 |     0.6742 |      0 |     0   | –         |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**Mon Dec 21 results:** model 227–170 · 🟢 100–49 · -9.18 units
✅ Kolek (NY) u21.5 pra · 92% → 16  
✅ Kolek (NY) u7.5 ast · 87% → 2  
✅ Kolek (NY) u3.5 reb · 85% → 1  
✅ Bona (PHI) u5.5 reb · 82% → 3  
✅ Oubre (IND) u2.5 3pm · 77% → 1  
❌ Porter (ORL) o3.5 ast · 77% → 2  
✅ Achiuwa (SAC) u7.5 reb · 77% → 2  
✅ Towns (NY) o3.5 ast · 76% → 6  
✅ Stewart (MEM) u6.5 reb · 76% → 5  
❌ Vucevic (ORL) u1.5 3pm · 74% → 2  
✅ Zubac (IND) u11.5 reb · 74% → 9  
✅ Siakam (IND) u34.5 pra · 74% → 29  
✅ Barlow (PHI) u4.5 reb · 73% → 2  
❌ Kolek (NY) u1.5 3pm · 72% → 3  
✅ Stewart (MEM) u19.5 pra · 72% → 17  
✅ Bridges (NY) o1.5 3pm · 72% → 2  
✅ Thybulle (LAL) u1.5 3pm · 71% → 1  
✅ Zubac (IND) u27.5 pra · 71% → 17  
❌ Murray (PHX) o0.5 3pm · 71% → 0  
✅ Vucevic (ORL) u8.5 reb · 70% → 7  
❌ Merrill (CLE) u14.5 pra · 70% → 30  
✅ Caldwell-Pope (PHI) o0.5 3pm · 69% → 1  
✅ Queen (NO) u0.5 3pm · 69% → 0  
✅ Mitchell (CLE) u34.5 pra · 69% → 29  
❌ Porter (ORL) o3.5 reb · 69% → 3  
✅ Merrill (CLE) u2.5 ast · 69% → 2  
✅ Zubac (IND) u2.5 ast · 69% → 0  
✅ Coward (MEM) u33.5 pra · 69% → 33  
✅ Bridges (NY) o22.5 pra · 69% → 25  
❌ Nesmith (IND) u15.5 pts · 69% → 23  
✅ Maxey (PHI) u25.5 pts · 69% → 18  
✅ Mitchell (CLE) u4.5 reb · 68% → 4  
✅ Silva (ORL) u3.5 3pm · 68% → 3  
✅ Towns (NY) o1.5 3pm · 68% → 2  
❌ Bridges (NY) o14.5 pts · 68% → 14  
❌ Nesmith (IND) u21.5 pra · 68% → 32  
❌ Mobley (CLE) u1.5 3pm · 68% → 4  
❌ Merrill (CLE) u2.5 3pm · 68% → 8  
✅ Antetokounmpo (MIA) u47.5 pra · 68% → 37  
❌ Porter (ORL) o21.5 pra · 67% → 17  
✅ Antetokounmpo (MIA) u12.5 reb · 67% → 9  
✅ Maxey (PHI) u33.5 pra · 67% → 22  
❌ Suggs (ORL) u17.5 pts · 67% → 22  
✅ Towns (NY) o40.5 pra · 67% → 47  
✅ Oubre (IND) u14.5 pts · 67% → 11  
✅ Harden (CLE) u29.5 pra · 67% → 26  
❌ Harper (SA) u1.5 3pm · 67% → 2  
✅ Sabonis (SAC) u11.5 reb · 66% → 9  
❌ Harden (CLE) u6.5 ast · 66% → 7  
✅ Williamson (NO) u0.5 3pm · 66% → 0  
❌ Allen (CLE) u22.5 pra · 66% → 27  
❌ Hart (NY) o23.5 pra · 66% → 21  
✅ Avdija (POR) u7.5 reb · 66% → 6  
✅ Anunoby (NY) o2.5 3pm · 66% → 3  
✅ Suggs (ORL) u2.5 3pm · 66% → 2  
✅ Antetokounmpo (MIA) u29.5 pts · 66% → 24  
✅ Spencer (MEM) u28.5 pra · 66% → 24  
✅ Holiday (POR) o3.5 ast · 66% → 6  
✅ Avdija (POR) u38.5 pra · 65% → 24  
❌ Harper (SA) u5.5 ast · 65% → 7  
✅ Ingram (LAC) u5.5 reb · 65% → 3  
✅ Murray (MEM) o9.5 pra · 65% → 20  
✅ Siakam (IND) u5.5 reb · 65% → 5  
❌ Larsson (MIA) u3.5 reb · 65% → 10  
❌ Mitchell (MIA) u25.5 pra · 65% → 26  
✅ Spencer (MEM) u17.5 pts · 65% → 14  
❌ Dosunmu (MIN) o1.5 3pm · 65% → 1  
❌ Harper (SA) u30.5 pra · 65% → 42  
✅ Nembhard (IND) u25.5 pra · 65% → 23  
✅ Holiday (POR) u4.5 reb · 65% → 3  
✅ Maxey (PHI) u2.5 3pm · 65% → 1  
✅ Harden (CLE) u4.5 reb · 65% → 2  
❌ Suggs (ORL) u28.5 pra · 65% → 35  
✅ Merrill (CLE) u2.5 reb · 65% → 2  
✅ Hart (NY) o1.5 3pm · 65% → 2  
❌ Brown (PHI) o2.5 ast · 64% → 2  
✅ Bridges (NY) o3.5 ast · 64% → 5  
✅ James (PHI) u6.5 reb · 64% → 5  
✅ White (CHA) u29.5 pra · 64% → 22  
✅ Coward (MEM) u20.5 pts · 64% → 18  
✅ Avdija (POR) u24.5 pts · 64% → 12  
❌ Wolf (BKN) u2.5 ast · 64% → 3  
❌ Nesmith (IND) u2.5 ast · 64% → 5  
✅ Miller (CHA) u3.5 ast · 64% → 3  
❌ Mobley (CLE) u26.5 pra · 64% → 37  
✅ Acuff (SAC) u33.5 pra · 64% → 24  
✅ Hachimura (DEN) o1.5 3pm · 64% → 4  
✅ Diabate (CHA) u10.5 reb · 64% → 7  
✅ Acuff (SAC) u23.5 pts · 64% → 17  
❌ Nesmith (IND) u2.5 3pm · 64% → 4  
✅ Mitchell (CLE) u24.5 pts · 64% → 18  
✅ Diabate (CHA) u22.5 pra · 64% → 14  
✅ Rollins (MIL) o1.5 3pm · 64% → 2  
❌ Diabate (CHA) u2.5 ast · 64% → 4  
❌ Mitchell (MIA) u8.5 ast · 64% → 9  
✅ Towns (NY) o12.5 reb · 63% → 19  
✅ Williams (CHA) u1.5 3pm · 63% → 0  
✅ Adebayo (MIA) u9.5 reb · 63% → 8  
❌ Anunoby (NY) o19.5 pts · 63% → 15  
❌ Alvarado (NY) u1.5 3pm · 63% → 2  
❌ Claxton (CHI) u6.5 reb · 63% → 9  
❌ Towns (NY) o23.5 pts · 63% → 22  
✅ Bey (NO) u14.5 pts · 63% → 13  
✅ Randle (BKN) u4.5 ast · 63% → 1  
✅ Porter (ORL) o0.5 3pm · 63% → 1  
✅ Holiday (POR) o1.5 3pm · 63% → 3  
✅ Fears (NO) u1.5 3pm · 63% → 0  
✅ Clingan (POR) u2.5 ast · 63% → 0  
✅ Zubac (IND) u13.5 pts · 63% → 8  
✅ Bridges (NY) o3.5 reb · 63% → 6  
✅ Giddey (CHI) o7.5 ast · 63% → 14  
✅ Adebayo (MIA) u1.5 3pm · 62% → 0  
✅ Allen (CHA) o2.5 ast · 62% → 4  
❌ Anunoby (NY) o28.5 pra · 62% → 23  
✅ Spencer (MEM) u7.5 ast · 62% → 7  
✅ Bridges (PHX) u6.5 reb · 62% → 4  
❌ Allen (CLE) u7.5 reb · 62% → 11  
✅ Queen (NO) u21.5 pra · 62% → 9  
✅ Miller (CHA) u19.5 pts · 62% → 14  
❌ Booker (PHX) u2.5 3pm · 62% → 3  
✅ Ingram (LAC) u28.5 pra · 62% → 9  
❌ Harper (SA) u19.5 pts · 62% → 30  
❌ Mobley (CLE) u7.5 reb · 62% → 12  
✅ Okoro (CHI) u1.5 3pm · 62% → 1  
✅ Randle (BKN) u33.5 pra · 62% → 16  
❌ Dosunmu (MIN) o3.5 ast · 62% → 1  
❌ Mobley (CLE) u15.5 pts · 61% → 22  
✅ Nembhard (IND) u14.5 pts · 61% → 12  
✅ Rollins (MIL) o21.5 pra · 61% → 29  
✅ Camara (POR) u20.5 pra · 61% → 19  
❌ Edgecombe (PHI) u5.5 reb · 61% → 7  
✅ Morant (POR) u3.5 reb · 61% → 1  
✅ Reid (CHA) u2.5 3pm · 61% → 2  
✅ LaRavia (LAL) o0.5 3pm · 61% → 1  
✅ Reaves (LAL) u4.5 reb · 61% → 2  
✅ Allen (CLE) u12.5 pts · 61% → 11  
✅ Randle (BKN) u22.5 pts · 61% → 10  
✅ Miller (CHA) u27.5 pra · 61% → 22  
❌ Mitchell (CLE) u4.5 ast · 61% → 7  
❌ Kuminga (MIN) o22.5 pra · 61% → 16  
✅ White (CHA) u20.5 pts · 60% → 18  
❌ Booker (PHX) u36.5 pra · 60% → 51  
❌ Hart (NY) o5.5 ast · 60% → 4  
❌ Gobert (MIN) u11.5 reb · 60% → 14  
❌ Green (NO) u3.5 ast · 60% → 5  
❌ Hunter (SAC) u4.5 reb · 60% → 5  
✅ Fears (NO) u4.5 reb · 60% → 3  
✅ Siakam (IND) u3.5 ast · 60% → 2  
✅ Sanders (LAC) u1.5 3pm · 60% → 0  
❌ Powell (CHI) u22.5 pts · 60% → 40  
✅ LaVine (SAC) u2.5 ast · 60% → 2  
❌ Thompson (MIA) u3.5 3pm · 60% → 4  
❌ Murray (PHX) u4.5 reb · 60% → 5  
✅ Buzelis (CHI) o4.5 reb · 60% → 8  
❌ Booker (PHX) u3.5 reb · 60% → 4  
✅ Larsson (MIA) o0.5 3pm · 60% → 2  
❌ Anunoby (NY) o5.5 reb · 60% → 5  
✅ Johnson (DEN) o1.5 3pm · 60% → 2  
❌ LaRavia (LAL) u4.5 reb · 60% → 5  
✅ Wagler (LAC) u19.5 pra · 60% → 14  
✅ Ware (MIL) u29.5 pra · 59% → 24  
✅ Wolf (BKN) o14.5 pra · 59% → 21  
✅ Dunn (LAC) o2.5 ast · 59% → 7  
❌ Reaves (LAL) u5.5 ast · 59% → 6  
❌ Larsson (MIA) u17.5 pra · 59% → 32  
❌ Allen (CHA) u3.5 reb · 59% → 6  
❌ Burries (MIL) o5.5 reb · 59% → 5  
✅ Jokic (DEN) u1.5 3pm · 59% → 1  
✅ LaVine (SAC) u17.5 pts · 59% → 7  
✅ Harden (CLE) u17.5 pts · 59% → 17  
✅ Strus (LAC) u2.5 3pm · 59% → 1  
✅ Ball (MIN) o6.5 ast · 59% → 7  
✅ White (CHA) u3.5 reb · 59% → 0  
❌ McDaniels (MIN) o5.5 reb · 58% → 4  
✅ Adebayo (MIA) u3.5 ast · 58% → 0  
✅ Clingan (POR) u10.5 reb · 58% → 8  
✅ Edgecombe (PHI) o3.5 ast · 58% → 5  
❌ Mitchell (MIA) u13.5 pts · 58% → 14  
❌ Powell (CHI) o2.5 reb · 58% → 2  
✅ Williamson (NO) u3.5 ast · 58% → 0  
✅ Reaves (LAL) u23.5 pts · 58% → 16  
❌ James (PHI) u6.5 ast · 58% → 9  
❌ Grimes (LAL) o2.5 ast · 58% → 0  
✅ Brown (PHI) o25.5 pra · 58% → 30  
❌ Suggs (ORL) u5.5 ast · 58% → 11  
❌ Burries (MIL) u1.5 3pm · 58% → 3  
❌ Bane (ORL) o3.5 reb · 58% → 2  
✅ Grimes (LAL) o2.5 reb · 58% → 3  
✅ Hunter (SAC) o1.5 3pm · 58% → 2  
✅ Ware (MIL) u1.5 3pm · 58% → 1  
✅ Antetokounmpo (MIA) u5.5 ast · 58% → 4  
❌ Simons (PHI) o1.5 3pm · 58% → 1  
✅ Ball (MIN) o3.5 3pm · 58% → 6  
✅ Giddey (CHI) o6.5 reb · 58% → 10  
✅ Wagler (LAC) u1.5 3pm · 58% → 0  
❌ Doncic (LAL) u33.5 pts · 58% → 39  
❌ Coward (MEM) u7.5 reb · 57% → 9  
✅ Camara (POR) u13.5 pts · 57% → 13  
❌ Thompson (MIA) u13.5 pts · 57% → 18  
❌ Doncic (LAL) u4.5 3pm · 57% → 5  
❌ Doncic (LAL) u47.5 pra · 57% → 52  
❌ Dosunmu (MIN) o26.5 pra · 57% → 10  
✅ Adebayo (MIA) u32.5 pra · 57% → 32  
❌ Powell (CHI) u27.5 pra · 57% → 45  
✅ Black (ORL) u1.5 3pm · 57% → 1  
✅ Okoro (CHI) u3.5 reb · 57% → 3  
❌ Camara (POR) u4.5 reb · 57% → 5  
❌ Wolf (BKN) u5.5 reb · 57% → 10  
✅ White (CHA) u4.5 ast · 57% → 4  
✅ Jokic (DEN) o8.5 ast · 57% → 12  
❌ Braun (DEN) o18.5 pra · 57% → 9  
❌ Thompson (MIA) u17.5 pra · 57% → 21  
❌ Bridges (PHX) u24.5 pra · 57% → 28  
❌ Murray (DEN) o2.5 3pm · 57% → 1  
❌ Williams (CHI) u1.5 3pm · 57% → 3  
✅ LaVine (SAC) u22.5 pra · 57% → 10  
❌ Harden (CLE) u2.5 3pm · 57% → 3  
✅ Rollins (MIL) o13.5 pts · 57% → 20  
✅ Reaves (LAL) u2.5 3pm · 57% → 0  
✅ Suggs (ORL) u5.5 reb · 57% → 2  
❌ Wade (PHI) o3.5 reb · 57% → 1  
❌ Powell (CHI) u2.5 ast · 57% → 3  
✅ Braun (DEN) u1.5 3pm · 57% → 0  
✅ Giddey (CHI) o26.5 pra · 57% → 38  
✅ Bey (NO) u19.5 pra · 57% → 18  
❌ Nembhard (IND) u7.5 ast · 57% → 9  
❌ Coward (MEM) u3.5 ast · 57% → 6  
❌ Carter (ORL) o0.5 3pm · 57% → 0  
✅ Fears (NO) o13.5 pts · 56% → 16  
❌ Spencer (MEM) u2.5 3pm · 56% → 3  
❌ Clingan (POR) o0.5 3pm · 56% → 0  
✅ Missi (NO) o5.5 reb · 56% → 6  
✅ Clingan (POR) u23.5 pra · 56% → 21  
❌ Wells (MEM) o2.5 reb · 56% → 2  
✅ Reaves (LAL) u32.5 pra · 56% → 24  
✅ Hachimura (DEN) u5.5 reb · 56% → 4  
✅ Randle (BKN) u6.5 reb · 56% → 5  
✅ Jones (CHI) o19.5 pra · 56% → 21  
✅ Ingram (LAC) u18.5 pts · 56% → 6  
❌ Coward (MEM) u2.5 3pm · 56% → 4  
✅ Mitchell (CLE) u2.5 3pm · 56% → 2  
❌ Reid (CHA) u16.5 pts · 56% → 17  
❌ Vucevic (ORL) u19.5 pra · 56% → 28  
✅ Wagler (LAC) u12.5 pts · 56% → 7  
❌ Ware (MIL) o13.5 pts · 56% → 12  
❌ Nesmith (IND) u3.5 reb · 56% → 4  
❌ Grimes (LAL) o1.5 3pm · 56% → 0  
❌ Porter (NO) u6.5 reb · 56% → 10  
✅ Ware (MIL) o9.5 reb · 56% → 10  
✅ LaVine (SAC) u2.5 3pm · 56% → 1  
✅ Hart (NY) o7.5 reb · 56% → 8  
❌ Murray (DEN) o5.5 ast · 56% → 5  
✅ Buzelis (CHI) u2.5 3pm · 56% → 2  
✅ Ingram (LAC) u1.5 3pm · 56% → 1  
✅ Spencer (MEM) u3.5 reb · 56% → 3  
✅ Black (ORL) u4.5 ast · 56% → 4  
✅ Strus (LAC) u17.5 pra · 56% → 10  
✅ Jones (LAC) o3.5 reb · 56% → 11  
❌ Conwell (MIA) o1.5 3pm · 55% → 1  
❌ Bridges (PHX) u15.5 pts · 55% → 23  
✅ Nembhard (IND) u2.5 reb · 55% → 2  
❌ Grimes (LAL) o17.5 pra · 55% → 6  
✅ Randle (BKN) u1.5 3pm · 55% → 1  
❌ McDaniels (MIN) o16.5 pts · 55% → 13  
✅ Sabonis (SAC) u27.5 pra · 55% → 20  
❌ Holiday (POR) u13.5 pts · 55% → 14  
❌ Reid (CHA) u8.5 reb · 55% → 16  
❌ Porter (NO) o2.5 3pm · 55% → 2  
✅ Doncic (LAL) u7.5 ast · 55% → 7  
✅ Black (ORL) u23.5 pra · 55% → 20  
✅ Rollins (MIL) o4.5 ast · 55% → 6  
❌ Adebayo (MIA) u19.5 pts · 55% → 24  
❌ Gobert (MIN) u23.5 pra · 55% → 33  
❌ Giddey (CHI) u1.5 3pm · 55% → 2  
❌ Williams (CHI) u3.5 reb · 55% → 4  
❌ Reid (CHA) u27.5 pra · 55% → 36  
✅ Allen (CHA) o19.5 pra · 55% → 32  
❌ Avdija (POR) o1.5 3pm · 55% → 0  
❌ Wagler (LAC) u3.5 reb · 55% → 5  
✅ Acuff (SAC) u2.5 3pm · 55% → 2  
❌ McDaniels (MIN) o26.5 pra · 55% → 17  
✅ Fears (NO) o22.5 pra · 55% → 24  
✅ Doncic (LAL) u6.5 reb · 54% → 6  
✅ Buzelis (CHI) o22.5 pra · 54% → 26  
❌ Claxton (CHI) u17.5 pra · 54% → 29  
✅ Booker (PHX) o4.5 ast · 54% → 7  
✅ Hachimura (DEN) o19.5 pra · 54% → 29  
✅ Murray (DEN) u4.5 reb · 54% → 3  
❌ Murray (PHX) u22.5 pra · 54% → 28  
✅ Silva (ORL) u14.5 pts · 54% → 13  
✅ Edgecombe (PHI) u13.5 pts · 54% → 9  
✅ Silva (ORL) u4.5 reb · 54% → 4  
✅ Rollins (MIL) u4.5 reb · 54% → 3  
✅ Johnson (DEN) u2.5 ast · 54% → 1  
❌ Reid (CHA) u2.5 ast · 54% → 3  
❌ Bane (ORL) u3.5 3pm · 54% → 7  
✅ Wells (MEM) u14.5 pra · 54% → 9  
❌ Porter (NO) o26.5 pra · 54% → 25  
❌ Kessler (LAL) u24.5 pra · 54% → 40  
✅ Allen (CHA) o2.5 3pm · 54% → 5  
❌ Jones (CHI) o4.5 ast · 54% → 4  
✅ Kuminga (MIN) o5.5 reb · 54% → 6  
✅ Morant (POR) u29.5 pra · 54% → 17  
✅ Morant (POR) u1.5 3pm · 54% → 1  
❌ James (PHI) u1.5 3pm · 54% → 5  
❌ Dosunmu (MIN) o18.5 pts · 54% → 7  
✅ Jokic (DEN) u11.5 reb · 54% → 8  
✅ Brown (PHI) o18.5 pts · 54% → 25  
❌ Kuminga (MIN) o15.5 pts · 54% → 7  
❌ Larsson (MIA) o2.5 ast · 53% → 2  
✅ Brown (PHI) u1.5 3pm · 53% → 1  
✅ Ingram (LAC) u3.5 ast · 53% → 0  
✅ Acuff (SAC) u6.5 ast · 53% → 6  
✅ Wagler (LAC) u2.5 ast · 53% → 2  
❌ Ball (MIN) o4.5 reb · 53% → 4  
✅ LaRavia (LAL) o12.5 pra · 53% → 15  
❌ Jones (CHI) o12.5 pts · 53% → 12  
❌ Sabonis (SAC) o3.5 ast · 53% → 2  
❌ Brown (PHI) o4.5 reb · 53% → 3  
✅ Nembhard (IND) o1.5 3pm · 53% → 2  
❌ Lopez (LAC) o17.5 pra · 53% → 13  
✅ Edgecombe (PHI) u22.5 pra · 53% → 21  
❌ Murray (DEN) o34.5 pra · 53% → 23  
❌ Lopez (LAC) o4.5 reb · 53% → 0  
✅ McDaniels (MIN) u1.5 3pm · 53% → 1  
❌ Porter (NO) o18.5 pts · 53% → 11  
✅ Bane (ORL) u3.5 ast · 53% → 2  
❌ Mitchell (MIA) u2.5 reb · 53% → 3  
✅ Morant (POR) u19.5 pts · 53% → 11  
❌ Burries (MIL) u14.5 pts · 52% → 18  
✅ Murray (MEM) o3.5 reb · 52% → 7  
✅ Anunoby (NY) o2.5 ast · 52% → 3  
❌ Braun (DEN) o2.5 ast · 52% → 1  
✅ Thomas (CLE) u1.5 3pm · 52% → 1  
❌ Murray (PHX) u4.5 ast · 52% → 5  
❌ McDaniels (MIN) o3.5 ast · 52% → 0  
✅ Mobley (CLE) o2.5 ast · 52% → 3  
❌ Stewart (MEM) o0.5 3pm · 52% → 0  
✅ Williamson (NO) u5.5 reb · 52% → 3  
✅ Camara (POR) o2.5 3pm · 52% → 3  
❌ Buzelis (CHI) o15.5 pts · 52% → 14  
❌ Miller (CHA) u4.5 reb · 52% → 5  
✅ Morant (POR) u6.5 ast · 52% → 5  
❌ Green (NO) u22.5 pra · 52% → 25  
❌ Green (NO) u15.5 pts · 52% → 16  
✅ Avdija (POR) o5.5 ast · 52% → 6  
❌ James (PHI) u29.5 pra · 52% → 35  
✅ Silva (ORL) u20.5 pra · 52% → 19  
✅ Bridges (PHX) o1.5 3pm · 52% → 3  
❌ Williamson (NO) o30.5 pra · 52% → 11  
✅ Mitchell (MIA) u1.5 3pm · 52% → 1  
✅ Strus (LAC) u4.5 reb · 52% → 4  
❌ Williamson (NO) o21.5 pts · 52% → 8  
✅ Green (NO) o1.5 3pm · 52% → 2  
✅ Bane (ORL) o19.5 pts · 52% → 30  
✅ Black (ORL) u13.5 pts · 52% → 11  
✅ Jones (CHI) o2.5 reb · 51% → 5  
❌ Siakam (IND) u19.5 pts · 51% → 22  
✅ Johnson (DEN) u3.5 reb · 51% → 3  
❌ Holiday (POR) u21.5 pra · 51% → 23  
✅ Dosunmu (MIN) u4.5 reb · 51% → 2  
✅ Bey (NO) o1.5 3pm · 51% → 3  
❌ James (PHI) u17.5 pts · 51% → 21  
✅ Harper (SA) o4.5 reb · 51% → 5  
❌ Kuminga (MIN) o1.5 3pm · 51% → 0  
❌ Murray (DEN) o24.5 pts · 51% → 15  
❌ Carter (ORL) o8.5 reb · 51% → 7  
✅ Hunter (SAC) o19.5 pra · 51% → 24  
❌ Wolf (BKN) u1.5 3pm · 51% → 2  
❌ Jokic (DEN) o44.5 pra · 51% → 33  
❌ Maxey (PHI) o4.5 ast · 51% → 3  
❌ Siakam (IND) u1.5 3pm · 51% → 2  
✅ Burries (MIL) u24.5 pra · 51% → 24  
❌ Ball (MIN) u21.5 pts · 51% → 39  
❌ Lopez (LAC) u1.5 3pm · 51% → 4  
✅ Black (ORL) o4.5 reb · 51% → 5  
❌ Wells (MEM) o1.5 3pm · 51% → 1  
❌ Hachimura (DEN) u13.5 pts · 51% → 23  
❌ Green (NO) u3.5 reb · 51% → 4  
✅ Fears (NO) o4.5 ast · 51% → 5  
✅ Booker (PHX) o24.5 pts · 51% → 40  
❌ Murray (MEM) u0.5 3pm · 50% → 1  
✅ Johnson (DEN) u18.5 pra · 50% → 16  
❌ Strus (LAC) o2.5 ast · 50% → 1  
✅ Bane (ORL) o27.5 pra · 50% → 34  
❌ Powell (CHI) u2.5 3pm · 50% → 3  
✅ Miller (CHA) u2.5 3pm · 50% → 2  
❌ Burries (MIL) o3.5 ast · 50% → 1  
❌ Okoro (CHI) o14.5 pra · 50% → 7  
✅ Carter (ORL) o22.5 pra · 50% → 24  
❌ Braun (DEN) o4.5 reb · 50% → 4  
✅ Ball (MIN) o33.5 pra · 50% → 50  
✅ White (CHA) u2.5 3pm · 50% → 2  
✅ Kessler (LAL) o10.5 reb · 50% → 20  
❌ Edgecombe (PHI) o1.5 3pm · 50% → 0  
❌ Jokic (DEN) o24.5 pts · 50% → 13  
❌ Hunter (SAC) u13.5 pts · 50% → 18  

### NBA game lines
_468 graded · model's side on every line; edges are paper-traded below_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |     222 | 61%              |
| spread |     123 | 58%              |
| total  |     123 | 52%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      106 |     0.6835 |     56 |     6.8 | +12.1%    |
| since it started | shadow    |      106 |     0.6853 |     17 |     1.6 | +9.4%     |
| all logged lines | live      |      246 |     0.6869 |    138 |     8.9 | +6.5%     |
| all logged lines | shadow    |      246 |     0.6844 |     52 |     8   | +15.4%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._


</details>
