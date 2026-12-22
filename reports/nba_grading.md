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
✅ Tyler Kolek PRA 21.5: model under 92% → 16  
✅ Tyler Kolek AST 7.5: model under 87% → 2  
✅ Tyler Kolek REB 3.5: model under 85% → 1  
✅ Adem Bona REB 5.5: model under 82% → 3  
✅ Kelly Oubre Jr. 3PM 2.5: model under 77% → 1  
❌ Kevin Porter Jr. AST 3.5: model over 77% → 2  
✅ Precious Achiuwa REB 7.5: model under 77% → 2  
✅ Karl-Anthony Towns AST 3.5: model over 76% → 6  
✅ Isaiah Stewart REB 6.5: model under 76% → 5  
❌ Nikola Vucevic 3PM 1.5: model under 74% → 2  
✅ Ivica Zubac REB 11.5: model under 74% → 9  
✅ Pascal Siakam PRA 34.5: model under 74% → 29  
✅ Dominick Barlow REB 4.5: model under 73% → 2  
❌ Tyler Kolek 3PM 1.5: model under 72% → 3  
✅ Isaiah Stewart PRA 19.5: model under 72% → 17  
✅ Mikal Bridges 3PM 1.5: model over 72% → 2  
✅ Matisse Thybulle 3PM 1.5: model under 71% → 1  
✅ Ivica Zubac PRA 27.5: model under 71% → 17  
❌ Dejounte Murray 3PM 0.5: model over 71% → 0  
✅ Nikola Vucevic REB 8.5: model under 70% → 7  
❌ Sam Merrill PRA 14.5: model under 70% → 30  
✅ Kentavious Caldwell-Pope 3PM 0.5: model over 69% → 1  
✅ Derik Queen 3PM 0.5: model under 69% → 0  
✅ Donovan Mitchell PRA 34.5: model under 69% → 29  
❌ Kevin Porter Jr. REB 3.5: model over 69% → 3  
✅ Sam Merrill AST 2.5: model under 69% → 2  
✅ Ivica Zubac AST 2.5: model under 69% → 0  
✅ Cedric Coward PRA 33.5: model under 69% → 33  
✅ Mikal Bridges PRA 22.5: model over 69% → 25  
❌ Aaron Nesmith PTS 15.5: model under 69% → 23  
✅ Tyrese Maxey PTS 25.5: model under 69% → 18  
✅ Donovan Mitchell REB 4.5: model under 68% → 4  
✅ Tristan da Silva 3PM 3.5: model under 68% → 3  
✅ Karl-Anthony Towns 3PM 1.5: model over 68% → 2  
❌ Mikal Bridges PTS 14.5: model over 68% → 14  
❌ Aaron Nesmith PRA 21.5: model under 68% → 32  
❌ Evan Mobley 3PM 1.5: model under 68% → 4  
❌ Sam Merrill 3PM 2.5: model under 68% → 8  
✅ Giannis Antetokounmpo PRA 47.5: model under 68% → 37  
❌ Kevin Porter Jr. PRA 21.5: model over 67% → 17  
✅ Giannis Antetokounmpo REB 12.5: model under 67% → 9  
✅ Tyrese Maxey PRA 33.5: model under 67% → 22  
❌ Jalen Suggs PTS 17.5: model under 67% → 22  
✅ Karl-Anthony Towns PRA 40.5: model over 67% → 47  
✅ Kelly Oubre Jr. PTS 14.5: model under 67% → 11  
✅ James Harden PRA 29.5: model under 67% → 26  
❌ Dylan Harper 3PM 1.5: model under 67% → 2  
✅ Domantas Sabonis REB 11.5: model under 66% → 9  
❌ James Harden AST 6.5: model under 66% → 7  
✅ Zion Williamson 3PM 0.5: model under 66% → 0  
❌ Jarrett Allen PRA 22.5: model under 66% → 27  
❌ Josh Hart PRA 23.5: model over 66% → 21  
✅ Deni Avdija REB 7.5: model under 66% → 6  
✅ OG Anunoby 3PM 2.5: model over 66% → 3  
✅ Giannis Antetokounmpo PTS 29.5: model under 66% → 24  
✅ Jalen Suggs 3PM 2.5: model under 66% → 2  
✅ Cam Spencer PRA 28.5: model under 66% → 24  
✅ Jrue Holiday AST 3.5: model over 66% → 6  
✅ Deni Avdija PRA 38.5: model under 65% → 24  
❌ Dylan Harper AST 5.5: model under 65% → 7  
✅ Brandon Ingram REB 5.5: model under 65% → 3  
✅ Kris Murray PRA 9.5: model over 65% → 20  
✅ Pascal Siakam REB 5.5: model under 65% → 5  
❌ Pelle Larsson REB 3.5: model under 65% → 10  
❌ Davion Mitchell PRA 25.5: model under 65% → 26  
✅ Cam Spencer PTS 17.5: model under 65% → 14  
❌ Ayo Dosunmu 3PM 1.5: model over 65% → 1  
❌ Dylan Harper PRA 30.5: model under 65% → 42  
✅ Andrew Nembhard PRA 25.5: model under 65% → 23  
✅ Jrue Holiday REB 4.5: model under 65% → 3  
✅ Tyrese Maxey 3PM 2.5: model under 65% → 1  
✅ James Harden REB 4.5: model under 65% → 2  
❌ Jalen Suggs PRA 28.5: model under 65% → 35  
✅ Sam Merrill REB 2.5: model under 65% → 2  
✅ Josh Hart 3PM 1.5: model over 65% → 2  
❌ Jaylen Brown AST 2.5: model over 64% → 2  
✅ Mikal Bridges AST 3.5: model over 64% → 5  
✅ LeBron James REB 6.5: model under 64% → 5  
✅ Coby White PRA 29.5: model under 64% → 22  
✅ Cedric Coward PTS 20.5: model under 64% → 18  
✅ Deni Avdija PTS 24.5: model under 64% → 12  
❌ Danny Wolf AST 2.5: model under 64% → 3  
❌ Aaron Nesmith AST 2.5: model under 64% → 5  
✅ Brandon Miller AST 3.5: model under 64% → 3  
❌ Evan Mobley PRA 26.5: model under 64% → 37  
✅ Darius Acuff Jr. PRA 33.5: model under 64% → 24  
✅ Rui Hachimura 3PM 1.5: model over 64% → 4  
✅ Moussa Diabate REB 10.5: model under 64% → 7  
✅ Darius Acuff Jr. PTS 23.5: model under 64% → 17  
❌ Aaron Nesmith 3PM 2.5: model under 64% → 4  
✅ Donovan Mitchell PTS 24.5: model under 64% → 18  
✅ Moussa Diabate PRA 22.5: model under 64% → 14  
✅ Ryan Rollins 3PM 1.5: model over 64% → 2  
❌ Moussa Diabate AST 2.5: model under 64% → 4  
❌ Davion Mitchell AST 8.5: model under 64% → 9  
✅ Karl-Anthony Towns REB 12.5: model over 63% → 19  
✅ Grant Williams 3PM 1.5: model under 63% → 0  
✅ Bam Adebayo REB 9.5: model under 63% → 8  
❌ OG Anunoby PTS 19.5: model over 63% → 15  
❌ Jose Alvarado 3PM 1.5: model under 63% → 2  
❌ Nic Claxton REB 6.5: model under 63% → 9  
❌ Karl-Anthony Towns PTS 23.5: model over 63% → 22  
✅ Saddiq Bey PTS 14.5: model under 63% → 13  
✅ Kevin Porter Jr. 3PM 0.5: model over 63% → 1  
✅ Julius Randle AST 4.5: model under 63% → 1  
✅ Jrue Holiday 3PM 1.5: model over 63% → 3  
✅ Jeremiah Fears 3PM 1.5: model under 63% → 0  
✅ Donovan Clingan AST 2.5: model under 63% → 0  
✅ Ivica Zubac PTS 13.5: model under 63% → 8  
✅ Mikal Bridges REB 3.5: model over 63% → 6  
✅ Josh Giddey AST 7.5: model over 63% → 14  
✅ Bam Adebayo 3PM 1.5: model under 62% → 0  
✅ Grayson Allen AST 2.5: model over 62% → 4  
❌ OG Anunoby PRA 28.5: model over 62% → 23  
✅ Cam Spencer AST 7.5: model under 62% → 7  
✅ Miles Bridges REB 6.5: model under 62% → 4  
❌ Jarrett Allen REB 7.5: model under 62% → 11  
✅ Derik Queen PRA 21.5: model under 62% → 9  
✅ Brandon Miller PTS 19.5: model under 62% → 14  
❌ Devin Booker 3PM 2.5: model under 62% → 3  
❌ Dylan Harper PTS 19.5: model under 62% → 30  
✅ Brandon Ingram PRA 28.5: model under 62% → 9  
❌ Evan Mobley REB 7.5: model under 62% → 12  
✅ Isaac Okoro 3PM 1.5: model under 62% → 1  
✅ Julius Randle PRA 33.5: model under 62% → 16  
❌ Ayo Dosunmu AST 3.5: model over 62% → 1  
❌ Evan Mobley PTS 15.5: model under 61% → 22  
✅ Andrew Nembhard PTS 14.5: model under 61% → 12  
✅ Ryan Rollins PRA 21.5: model over 61% → 29  
✅ Toumani Camara PRA 20.5: model under 61% → 19  
❌ VJ Edgecombe REB 5.5: model under 61% → 7  
✅ Ja Morant REB 3.5: model under 61% → 1  
✅ Naz Reid 3PM 2.5: model under 61% → 2  
✅ Jake LaRavia 3PM 0.5: model over 61% → 1  
✅ Austin Reaves REB 4.5: model under 61% → 2  
✅ Jarrett Allen PTS 12.5: model under 61% → 11  
✅ Julius Randle PTS 22.5: model under 61% → 10  
✅ Brandon Miller PRA 27.5: model under 61% → 22  
❌ Donovan Mitchell AST 4.5: model under 61% → 7  
❌ Jonathan Kuminga PRA 22.5: model over 61% → 16  
✅ Coby White PTS 20.5: model under 60% → 18  
❌ Devin Booker PRA 36.5: model under 60% → 51  
❌ Josh Hart AST 5.5: model over 60% → 4  
❌ Rudy Gobert REB 11.5: model under 60% → 14  
❌ Jalen Green AST 3.5: model under 60% → 5  
❌ De'Andre Hunter REB 4.5: model under 60% → 5  
✅ Pascal Siakam AST 3.5: model under 60% → 2  
✅ Jeremiah Fears REB 4.5: model under 60% → 3  
✅ Kobe Sanders 3PM 1.5: model under 60% → 0  
❌ Norman Powell PTS 22.5: model under 60% → 40  
✅ Zach LaVine AST 2.5: model under 60% → 2  
❌ Dejounte Murray REB 4.5: model under 60% → 5  
❌ Klay Thompson 3PM 3.5: model under 60% → 4  
✅ Matas Buzelis REB 4.5: model over 60% → 8  
❌ Devin Booker REB 3.5: model under 60% → 4  
✅ Pelle Larsson 3PM 0.5: model over 60% → 2  
❌ OG Anunoby REB 5.5: model over 60% → 5  
✅ Cameron Johnson 3PM 1.5: model over 60% → 2  
❌ Jake LaRavia REB 4.5: model under 60% → 5  
✅ Keaton Wagler PRA 19.5: model under 60% → 14  
✅ Kel'el Ware PRA 29.5: model under 59% → 24  
✅ Danny Wolf PRA 14.5: model over 59% → 21  
✅ Kris Dunn AST 2.5: model over 59% → 7  
❌ Austin Reaves AST 5.5: model under 59% → 6  
❌ Pelle Larsson PRA 17.5: model under 59% → 32  
❌ Grayson Allen REB 3.5: model under 59% → 6  
❌ Brayden Burries REB 5.5: model over 59% → 5  
✅ Nikola Jokic 3PM 1.5: model under 59% → 1  
✅ Zach LaVine PTS 17.5: model under 59% → 7  
✅ James Harden PTS 17.5: model under 59% → 17  
✅ Max Strus 3PM 2.5: model under 59% → 1  
✅ LaMelo Ball AST 6.5: model over 59% → 7  
✅ Coby White REB 3.5: model under 59% → 0  
❌ Jaden McDaniels REB 5.5: model over 58% → 4  
✅ Bam Adebayo AST 3.5: model under 58% → 0  
✅ Donovan Clingan REB 10.5: model under 58% → 8  
✅ VJ Edgecombe AST 3.5: model over 58% → 5  
❌ Davion Mitchell PTS 13.5: model under 58% → 14  
❌ Norman Powell REB 2.5: model over 58% → 2  
✅ Austin Reaves PTS 23.5: model under 58% → 16  
✅ Zion Williamson AST 3.5: model under 58% → 0  
❌ LeBron James AST 6.5: model under 58% → 9  
❌ Quentin Grimes AST 2.5: model over 58% → 0  
✅ Jaylen Brown PRA 25.5: model over 58% → 30  
❌ Jalen Suggs AST 5.5: model under 58% → 11  
❌ Brayden Burries 3PM 1.5: model under 58% → 3  
❌ Desmond Bane REB 3.5: model over 58% → 2  
✅ Quentin Grimes REB 2.5: model over 58% → 3  
✅ De'Andre Hunter 3PM 1.5: model over 58% → 2  
✅ Kel'el Ware 3PM 1.5: model under 58% → 1  
❌ Anfernee Simons 3PM 1.5: model over 58% → 1  
✅ Giannis Antetokounmpo AST 5.5: model under 58% → 4  
✅ LaMelo Ball 3PM 3.5: model over 58% → 6  
✅ Josh Giddey REB 6.5: model over 58% → 10  
✅ Keaton Wagler 3PM 1.5: model under 58% → 0  
❌ Luka Doncic PTS 33.5: model under 58% → 39  
❌ Cedric Coward REB 7.5: model under 57% → 9  
❌ Klay Thompson PTS 13.5: model under 57% → 18  
❌ Luka Doncic PRA 47.5: model under 57% → 52  
✅ Toumani Camara PTS 13.5: model under 57% → 13  
❌ Luka Doncic 3PM 4.5: model under 57% → 5  
❌ Ayo Dosunmu PRA 26.5: model over 57% → 10  
✅ Bam Adebayo PRA 32.5: model under 57% → 32  
❌ Norman Powell PRA 27.5: model under 57% → 45  
✅ Anthony Black 3PM 1.5: model under 57% → 1  
✅ Isaac Okoro REB 3.5: model under 57% → 3  
❌ Toumani Camara REB 4.5: model under 57% → 5  
❌ Danny Wolf REB 5.5: model under 57% → 10  
✅ Coby White AST 4.5: model under 57% → 4  
✅ Nikola Jokic AST 8.5: model over 57% → 12  
❌ Christian Braun PRA 18.5: model over 57% → 9  
❌ Jamal Murray 3PM 2.5: model over 57% → 1  
❌ Klay Thompson PRA 17.5: model under 57% → 21  
❌ Miles Bridges PRA 24.5: model under 57% → 28  
❌ Patrick Williams 3PM 1.5: model under 57% → 3  
✅ Zach LaVine PRA 22.5: model under 57% → 10  
❌ James Harden 3PM 2.5: model under 57% → 3  
✅ Ryan Rollins PTS 13.5: model over 57% → 20  
✅ Austin Reaves 3PM 2.5: model under 57% → 0  
✅ Jalen Suggs REB 5.5: model under 57% → 2  
❌ Dean Wade REB 3.5: model over 57% → 1  
❌ Norman Powell AST 2.5: model under 57% → 3  
✅ Christian Braun 3PM 1.5: model under 57% → 0  
✅ Josh Giddey PRA 26.5: model over 57% → 38  
❌ Andrew Nembhard AST 7.5: model under 57% → 9  
✅ Saddiq Bey PRA 19.5: model under 57% → 18  
❌ Cedric Coward AST 3.5: model under 57% → 6  
❌ Wendell Carter Jr. 3PM 0.5: model over 57% → 0  
✅ Jeremiah Fears PTS 13.5: model over 56% → 16  
❌ Cam Spencer 3PM 2.5: model under 56% → 3  
❌ Donovan Clingan 3PM 0.5: model over 56% → 0  
✅ Yves Missi REB 5.5: model over 56% → 6  
✅ Donovan Clingan PRA 23.5: model under 56% → 21  
❌ Jaylen Wells REB 2.5: model over 56% → 2  
✅ Austin Reaves PRA 32.5: model under 56% → 24  
✅ Rui Hachimura REB 5.5: model under 56% → 4  
✅ Tre Jones PRA 19.5: model over 56% → 21  
✅ Julius Randle REB 6.5: model under 56% → 5  
✅ Brandon Ingram PTS 18.5: model under 56% → 6  
❌ Cedric Coward 3PM 2.5: model under 56% → 4  
✅ Donovan Mitchell 3PM 2.5: model under 56% → 2  
❌ Naz Reid PTS 16.5: model under 56% → 17  
❌ Nikola Vucevic PRA 19.5: model under 56% → 28  
✅ Keaton Wagler PTS 12.5: model under 56% → 7  
❌ Kel'el Ware PTS 13.5: model over 56% → 12  
❌ Aaron Nesmith REB 3.5: model under 56% → 4  
❌ Quentin Grimes 3PM 1.5: model over 56% → 0  
❌ Michael Porter Jr. REB 6.5: model under 56% → 10  
✅ Kel'el Ware REB 9.5: model over 56% → 10  
✅ Zach LaVine 3PM 2.5: model under 56% → 1  
✅ Josh Hart REB 7.5: model over 56% → 8  
❌ Jamal Murray AST 5.5: model over 56% → 5  
✅ Matas Buzelis 3PM 2.5: model under 56% → 2  
✅ Brandon Ingram 3PM 1.5: model under 56% → 1  
✅ Cam Spencer REB 3.5: model under 56% → 3  
✅ Anthony Black AST 4.5: model under 56% → 4  
✅ Max Strus PRA 17.5: model under 56% → 10  
✅ Derrick Jones Jr. REB 3.5: model over 56% → 11  
❌ Ryan Conwell 3PM 1.5: model over 55% → 1  
❌ Miles Bridges PTS 15.5: model under 55% → 23  
✅ Andrew Nembhard REB 2.5: model under 55% → 2  
❌ Quentin Grimes PRA 17.5: model over 55% → 6  
✅ Julius Randle 3PM 1.5: model under 55% → 1  
❌ Jaden McDaniels PTS 16.5: model over 55% → 13  
✅ Domantas Sabonis PRA 27.5: model under 55% → 20  
❌ Jrue Holiday PTS 13.5: model under 55% → 14  
❌ Naz Reid REB 8.5: model under 55% → 16  
❌ Michael Porter Jr. 3PM 2.5: model over 55% → 2  
✅ Luka Doncic AST 7.5: model under 55% → 7  
✅ Anthony Black PRA 23.5: model under 55% → 20  
✅ Ryan Rollins AST 4.5: model over 55% → 6  
❌ Bam Adebayo PTS 19.5: model under 55% → 24  
❌ Rudy Gobert PRA 23.5: model under 55% → 33  
❌ Josh Giddey 3PM 1.5: model under 55% → 2  
❌ Patrick Williams REB 3.5: model under 55% → 4  
❌ Naz Reid PRA 27.5: model under 55% → 36  
✅ Grayson Allen PRA 19.5: model over 55% → 32  
❌ Deni Avdija 3PM 1.5: model over 55% → 0  
❌ Keaton Wagler REB 3.5: model under 55% → 5  
✅ Darius Acuff Jr. 3PM 2.5: model under 55% → 2  
❌ Jaden McDaniels PRA 26.5: model over 55% → 17  
✅ Jeremiah Fears PRA 22.5: model over 55% → 24  
✅ Luka Doncic REB 6.5: model under 54% → 6  
✅ Matas Buzelis PRA 22.5: model over 54% → 26  
❌ Nic Claxton PRA 17.5: model under 54% → 29  
✅ Devin Booker AST 4.5: model over 54% → 7  
✅ Rui Hachimura PRA 19.5: model over 54% → 29  
✅ Jamal Murray REB 4.5: model under 54% → 3  
❌ Dejounte Murray PRA 22.5: model under 54% → 28  
✅ Tristan da Silva PTS 14.5: model under 54% → 13  
✅ VJ Edgecombe PTS 13.5: model under 54% → 9  
✅ Tristan da Silva REB 4.5: model under 54% → 4  
✅ Ryan Rollins REB 4.5: model under 54% → 3  
✅ Cameron Johnson AST 2.5: model under 54% → 1  
❌ Naz Reid AST 2.5: model under 54% → 3  
❌ Desmond Bane 3PM 3.5: model under 54% → 7  
✅ Jaylen Wells PRA 14.5: model under 54% → 9  
❌ Michael Porter Jr. PRA 26.5: model over 54% → 25  
❌ Walker Kessler PRA 24.5: model under 54% → 40  
✅ Grayson Allen 3PM 2.5: model over 54% → 5  
❌ Tre Jones AST 4.5: model over 54% → 4  
✅ Jonathan Kuminga REB 5.5: model over 54% → 6  
✅ Ja Morant PRA 29.5: model under 54% → 17  
❌ LeBron James 3PM 1.5: model under 54% → 5  
✅ Ja Morant 3PM 1.5: model under 54% → 1  
❌ Ayo Dosunmu PTS 18.5: model over 54% → 7  
✅ Nikola Jokic REB 11.5: model under 54% → 8  
✅ Jaylen Brown PTS 18.5: model over 54% → 25  
❌ Jonathan Kuminga PTS 15.5: model over 54% → 7  
❌ Pelle Larsson AST 2.5: model over 53% → 2  
✅ Jaylen Brown 3PM 1.5: model under 53% → 1  
✅ Brandon Ingram AST 3.5: model under 53% → 0  
✅ Darius Acuff Jr. AST 6.5: model under 53% → 6  
✅ Keaton Wagler AST 2.5: model under 53% → 2  
❌ LaMelo Ball REB 4.5: model over 53% → 4  
✅ Jake LaRavia PRA 12.5: model over 53% → 15  
❌ Tre Jones PTS 12.5: model over 53% → 12  
❌ Domantas Sabonis AST 3.5: model over 53% → 2  
❌ Jaylen Brown REB 4.5: model over 53% → 3  
✅ Andrew Nembhard 3PM 1.5: model over 53% → 2  
❌ Brook Lopez PRA 17.5: model over 53% → 13  
✅ VJ Edgecombe PRA 22.5: model under 53% → 21  
❌ Jamal Murray PRA 34.5: model over 53% → 23  
❌ Brook Lopez REB 4.5: model over 53% → 0  
✅ Jaden McDaniels 3PM 1.5: model under 53% → 1  
✅ Desmond Bane AST 3.5: model under 53% → 2  
❌ Michael Porter Jr. PTS 18.5: model over 53% → 11  
❌ Davion Mitchell REB 2.5: model under 53% → 3  
✅ Ja Morant PTS 19.5: model under 53% → 11  
❌ Brayden Burries PTS 14.5: model under 52% → 18  
✅ Kris Murray REB 3.5: model over 52% → 7  
✅ OG Anunoby AST 2.5: model over 52% → 3  
❌ Christian Braun AST 2.5: model over 52% → 1  
✅ Meleek Thomas 3PM 1.5: model under 52% → 1  
❌ Dejounte Murray AST 4.5: model under 52% → 5  
❌ Jaden McDaniels AST 3.5: model over 52% → 0  
✅ Evan Mobley AST 2.5: model over 52% → 3  
❌ Isaiah Stewart 3PM 0.5: model over 52% → 0  
✅ Zion Williamson REB 5.5: model under 52% → 3  
✅ Toumani Camara 3PM 2.5: model over 52% → 3  
❌ Matas Buzelis PTS 15.5: model over 52% → 14  
❌ Brandon Miller REB 4.5: model under 52% → 5  
✅ Ja Morant AST 6.5: model under 52% → 5  
❌ Jalen Green PRA 22.5: model under 52% → 25  
❌ Jalen Green PTS 15.5: model under 52% → 16  
✅ Deni Avdija AST 5.5: model over 52% → 6  
❌ LeBron James PRA 29.5: model under 52% → 35  
✅ Tristan da Silva PRA 20.5: model under 52% → 19  
✅ Miles Bridges 3PM 1.5: model over 52% → 3  
✅ Max Strus REB 4.5: model under 52% → 4  
❌ Zion Williamson PRA 30.5: model over 52% → 11  
✅ Davion Mitchell 3PM 1.5: model under 52% → 1  
❌ Zion Williamson PTS 21.5: model over 52% → 8  
✅ Jalen Green 3PM 1.5: model over 52% → 2  
✅ Desmond Bane PTS 19.5: model over 52% → 30  
✅ Anthony Black PTS 13.5: model under 52% → 11  
✅ Tre Jones REB 2.5: model over 51% → 5  
❌ Pascal Siakam PTS 19.5: model under 51% → 22  
✅ Cameron Johnson REB 3.5: model under 51% → 3  
❌ Jrue Holiday PRA 21.5: model under 51% → 23  
✅ Ayo Dosunmu REB 4.5: model under 51% → 2  
❌ LeBron James PTS 17.5: model under 51% → 21  
✅ Saddiq Bey 3PM 1.5: model over 51% → 3  
✅ Dylan Harper REB 4.5: model over 51% → 5  
❌ Jonathan Kuminga 3PM 1.5: model over 51% → 0  
❌ Jamal Murray PTS 24.5: model over 51% → 15  
✅ De'Andre Hunter PRA 19.5: model over 51% → 24  
❌ Wendell Carter Jr. REB 8.5: model over 51% → 7  
❌ Danny Wolf 3PM 1.5: model under 51% → 2  
❌ Nikola Jokic PRA 44.5: model over 51% → 33  
❌ Tyrese Maxey AST 4.5: model over 51% → 3  
❌ Pascal Siakam 3PM 1.5: model under 51% → 2  
✅ Brayden Burries PRA 24.5: model under 51% → 24  
❌ LaMelo Ball PTS 21.5: model under 51% → 39  
❌ Brook Lopez 3PM 1.5: model under 51% → 4  
✅ Anthony Black REB 4.5: model over 51% → 5  
❌ Jaylen Wells 3PM 1.5: model over 51% → 1  
❌ Rui Hachimura PTS 13.5: model under 51% → 23  
❌ Jalen Green REB 3.5: model under 51% → 4  
✅ Jeremiah Fears AST 4.5: model over 51% → 5  
✅ Devin Booker PTS 24.5: model over 51% → 40  
✅ Cameron Johnson PRA 18.5: model under 50% → 16  
❌ Kris Murray 3PM 0.5: model under 50% → 1  
❌ Max Strus AST 2.5: model over 50% → 1  
❌ Norman Powell 3PM 2.5: model under 50% → 3  
✅ Desmond Bane PRA 27.5: model over 50% → 34  
✅ Brandon Miller 3PM 2.5: model under 50% → 2  
❌ Brayden Burries AST 3.5: model over 50% → 1  
❌ Isaac Okoro PRA 14.5: model over 50% → 7  
✅ Wendell Carter Jr. PRA 22.5: model over 50% → 24  
❌ Christian Braun REB 4.5: model over 50% → 4  
✅ LaMelo Ball PRA 33.5: model over 50% → 50  
✅ Coby White 3PM 2.5: model under 50% → 2  
✅ Walker Kessler REB 10.5: model over 50% → 20  
❌ VJ Edgecombe 3PM 1.5: model over 50% → 0  
❌ De'Andre Hunter PTS 13.5: model under 50% → 18  
❌ Nikola Jokic PTS 24.5: model over 50% → 13  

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
