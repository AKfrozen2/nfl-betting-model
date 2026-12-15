## NBA grading
### Projections vs. box scores (players projected 18+ min)
_Targets: over median ≈ 50%, inside 80% range ≈ 80%, inside 90% range ≈ 90% (85% at least) · avg miss: lower is better._

| stat   |   players | over_median   | inside_80   | inside_90   |   avg_miss |
|:-------|----------:|:--------------|:------------|:------------|-----------:|
| PTS    |      1763 | 45%           | 81%         | 88%         |        5.1 |
| REB    |      1763 | 50%           | 87%         | 95%         |        2   |
| AST    |      1763 | 47%           | 91%         | 96%         |        1.5 |
| 3PM    |      1763 | 47%           | 94%         | 98%         |        1   |
| PRA    |      1763 | 46%           | 82%         | 90%         |        6.4 |

### Your logged lines (model's side)
_3385 graded · 158 void (didn't play) · pushes excluded · units = 1 unit on the model's side at your multipliers_

| bucket   |   lines | model_hit   |   units |   priced |
|:---------|--------:|:------------|--------:|---------:|
| ⚪ <55%   |    1159 | 49%         | -139.93 |     1158 |
| 🟡 55–60% |     960 | 53%         |  -80.76 |      958 |
| 🟢 60%+   |    1266 | 59%         |  -97.55 |     1179 |

#### Model alone vs. market-adjusted (50/50 mix)
_Market-adjusted = half model, half Underdog's no-vig price, as a fixed yardstick (the line bot now uses the learned mix below). NBA props stay tracking only until one of these makes money over a few weeks._

**Model alone**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   1543 | 52%   | -113.1  | -7.3%     |
| EV > +5%  |    987 | 54%   |  -24.73 | -2.5%     |
| EV > +10% |    545 | 52%   |  -27.67 | -5.1%     |

**Market-adjusted**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |    561 | 54%   |  -12.54 | -2.2%     |
| EV > +5%  |    187 | 51%   |  -13.07 | -7.0%     |
| EV > +10% |     63 | 51%   |   -5.46 | -8.7%     |

#### How much the % trusts the model vs. Underdog (learned)
_Exponential weights over 3385 graded priced lines, recent lines count more; overall 90% market. Lower log loss = better forecasts._

| stat     |   lines | market   | model   | log loss model / market   |
|:---------|--------:|:---------|:--------|:--------------------------|
| assists  |     654 | 75%      | 25%     | 0.653 / 0.645             |
| points   |     508 | 68%      | 32%     | 0.695 / 0.690             |
| pra      |     746 | 91%      | 9%      | 0.710 / 0.684             |
| ra       |      27 | 61%      | 39%     | 0.603 / 0.601             |
| rebounds |     774 | 84%      | 16%     | 0.699 / 0.684             |
| steals   |      17 | 67%      | 33%     | 0.681 / 0.627             |
| stocks   |       8 | 62%      | 38%     | 0.647 / 0.638             |
| threes   |     651 | 74%      | 26%     | 0.688 / 0.683             |


**🧪 Shadow `nba_star_out`:** NBA props when a teammate star has no Underdog line: 90% market instead of the learned mix · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| all logged lines | live      |      313 |     0.6674 |      6 |     3.7 | +61.5%    |
| all logged lines | shadow    |      313 |     0.668  |      0 |     0   | –         |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**Mon Dec 14 results:** model 235–234 · 🟢 126–97 · -78.18 units
❌ Marcus Smart REB 4.5: model under 95% → 5  
✅ P.J. Washington AST 3.5: model under 93% → 1  
❌ Marcus Smart PRA 16.5: model under 92% → 18  
✅ Lauri Markkanen AST 3.5: model under 92% → 0  
✅ Bobby Portis REB 8.5: model under 91% → 4  
✅ Jaylen Wells AST 3.5: model under 91% → 2  
✅ John Collins PRA 29.5: model under 90% → 11  
✅ Ja'Kobe Walter AST 3.5: model under 90% → 2  
✅ Ace Bailey AST 3.5: model under 89% → 2  
✅ Isaac Okoro AST 3.5: model under 89% → 2  
❌ Goga Bitadze AST 3.5: model under 87% → 4  
✅ Zach Edey AST 2.5: model under 87% → 2  
✅ Jakob Poeltl AST 3.5: model under 87% → 0  
✅ OG Anunoby AST 3.5: model under 86% → 3  
✅ Jalen Smith AST 3.5: model under 85% → 3  
❌ Tristan da Silva AST 3.5: model under 84% → 5  
✅ Dennis Schroder REB 3.5: model under 84% → 2  
✅ Matas Buzelis AST 3.5: model under 84% → 0  
❌ Kris Murray AST 3.5: model under 83% → 4  
❌ Derrick White PRA 27.5: model under 83% → 36  
✅ Naji Marshall PRA 19.5: model under 83% → 8  
❌ Tari Eason PRA 17.5: model under 83% → 26  
❌ Dillon Brooks AST 3.5: model under 83% → 4  
✅ Paul George PRA 32.5: model under 82% → 19  
✅ Collin Sexton REB 3.5: model under 82% → 1  
✅ Rudy Gobert AST 3.5: model under 81% → 2  
✅ Naz Reid AST 3.5: model under 81% → 3  
❌ Marcus Smart AST 3.5: model under 81% → 4  
✅ Moussa Diabate AST 3.5: model under 80% → 2  
❌ Derrick White PTS 17.5: model under 80% → 23  
✅ Wendell Carter Jr. AST 3.5: model under 79% → 0  
✅ Paul George PTS 21.5: model under 78% → 10  
✅ Dominick Barlow PRA 13.5: model under 77% → 8  
✅ Neemias Queta REB 8.5: model under 77% → 7  
❌ Tari Eason 3PM 1.5: model under 77% → 2  
✅ Josh Hart REB 8.5: model under 77% → 7  
❌ Scottie Barnes PTS 26.5: model under 75% → 29  
❌ Cooper Flagg AST 8.5: model under 75% → 11  
❌ Isaiah Joe PRA 23.5: model under 75% → 26  
✅ Gui Santos 3PM 1.5: model under 75% → 0  
✅ Marcus Smart 3PM 1.5: model under 75% → 1  
✅ Naji Marshall AST 3.5: model under 75% → 2  
❌ Tari Eason REB 5.5: model under 75% → 7  
✅ Danny Wolf AST 3.5: model under 75% → 0  
❌ Zaccharie Risacher PRA 15.5: model under 74% → 20  
✅ Immanuel Quickley PRA 28.5: model under 74% → 24  
✅ Jakob Poeltl REB 8.5: model under 74% → 1  
✅ Taylor Hendricks 3PM 0.5: model over 74% → 1  
❌ Isaiah Joe REB 3.5: model under 74% → 4  
✅ Isaiah Joe PTS 17.5: model under 73% → 15  
✅ Nickeil Alexander-Walker AST 2.5: model over 73% → 3  
❌ Scottie Barnes PRA 38.5: model under 73% → 41  
✅ Ausar Thompson AST 6.5: model under 72% → 6  
✅ Reed Sheppard 3PM 2.5: model under 72% → 0  
✅ Charles Bassey PRA 19.5: model under 72% → 8  
❌ Cooper Flagg PRA 43.5: model under 72% → 53  
❌ Paul George AST 4.5: model under 72% → 6  
✅ Dyson Daniels REB 7.5: model over 72% → 15  
✅ Goga Bitadze PRA 14.5: model over 72% → 27  
✅ Dominick Barlow REB 4.5: model under 71% → 2  
❌ Derrick White AST 5.5: model under 71% → 9  
❌ Jeremiah Fears 3PM 1.5: model under 71% → 2  
✅ Nickeil Alexander-Walker 3PM 2.5: model over 71% → 3  
✅ Goga Bitadze REB 10.5: model under 70% → 7  
❌ Zion Williamson PRA 31.5: model under 70% → 32  
❌ Coby White PRA 28.5: model under 70% → 29  
✅ Bobby Portis 3PM 0.5: model over 70% → 1  
✅ Darryn Peterson AST 4.5: model under 70% → 2  
✅ Paul George REB 5.5: model under 69% → 3  
❌ Ausar Thompson PRA 26.5: model under 69% → 27  
❌ Zaccharie Risacher 3PM 1.5: model under 69% → 2  
❌ AJ Dybantsa AST 3.5: model under 69% → 4  
❌ AJ Dybantsa 3PM 1.5: model under 69% → 3  
❌ Stephen Curry 3PM 4.5: model under 69% → 8  
❌ Jusuf Nurkic AST 5.5: model under 69% → 6  
✅ Dyson Daniels PRA 25.5: model over 69% → 33  
✅ Jakob Poeltl PRA 21.5: model under 69% → 11  
❌ Coby White PTS 20.5: model under 69% → 21  
✅ Darryn Peterson REB 4.5: model under 69% → 1  
❌ Rudy Gobert REB 11.5: model under 68% → 12  
✅ P.J. Washington PRA 23.5: model under 68% → 22  
❌ Stephen Curry PRA 31.5: model under 68% → 47  
✅ Zaccharie Risacher REB 4.5: model under 68% → 2  
❌ Cooper Flagg PTS 27.5: model under 68% → 35  
✅ Isaac Okoro 3PM 1.5: model under 68% → 0  
✅ Stephen Curry AST 4.5: model under 68% → 3  
✅ Charles Bassey REB 7.5: model under 68% → 2  
✅ Bam Adebayo 3PM 0.5: model over 67% → 2  
❌ Immanuel Quickley PTS 16.5: model under 67% → 17  
❌ Onyeka Okongwu PRA 26.5: model over 67% → 25  
❌ Stephen Curry PTS 24.5: model under 67% → 40  
✅ Yaxel Lendeborg AST 4.5: model under 67% → 3  
✅ Bilal Coulibaly REB 3.5: model under 67% → 1  
✅ Josh Hart PRA 22.5: model under 67% → 20  
❌ Moussa Diabate REB 10.5: model under 67% → 16  
✅ Tyrese Maxey 3PM 2.5: model under 67% → 1  
✅ Onyeka Okongwu PTS 14.5: model over 67% → 18  
❌ Daniel Gafford PRA 22.5: model under 67% → 28  
✅ Ryan Rollins REB 4.5: model under 67% → 3  
❌ Giannis Antetokounmpo REB 12.5: model under 66% → 13  
✅ Zion Williamson AST 3.5: model under 66% → 3  
✅ Grayson Allen AST 3.5: model under 66% → 2  
✅ P.J. Washington 3PM 2.5: model under 66% → 2  
❌ Daniel Gafford REB 7.5: model under 66% → 11  
✅ Reed Sheppard AST 2.5: model under 66% → 0  
✅ Jakob Poeltl PTS 11.5: model under 66% → 10  
❌ Grant Williams 3PM 1.5: model under 66% → 2  
✅ Yaxel Lendeborg PRA 30.5: model under 66% → 23  
❌ Keyonte George AST 6.5: model under 66% → 8  
❌ Klay Thompson AST 2.5: model under 66% → 3  
❌ Caleb Martin AST 2.5: model under 65% → 4  
❌ Derrick White 3PM 2.5: model under 65% → 3  
❌ Onyeka Okongwu AST 2.5: model over 65% → 2  
✅ Alex Sarr 3PM 0.5: model over 65% → 3  
✅ Ja'Kobe Walter PRA 16.5: model under 65% → 7  
✅ Ayo Dosunmu 3PM 1.5: model over 65% → 2  
❌ Coby White AST 4.5: model under 65% → 6  
✅ Scottie Barnes REB 6.5: model under 65% → 6  
❌ Draymond Green AST 5.5: model under 65% → 7  
❌ Zion Williamson PTS 21.5: model under 65% → 24  
✅ Jake LaRavia 3PM 0.5: model over 65% → 2  
✅ Coby White REB 3.5: model under 65% → 2  
✅ Grayson Allen REB 3.5: model under 65% → 0  
✅ Karl-Anthony Towns PTS 21.5: model under 65% → 17  
✅ Kyshawn George PTS 17.5: model under 65% → 5  
✅ Onyeka Okongwu 3PM 1.5: model over 65% → 4  
❌ Brayden Burries 3PM 1.5: model under 65% → 3  
✅ Cam Spencer PRA 29.5: model under 64% → 19  
❌ Kel'el Ware 3PM 1.5: model under 64% → 2  
❌ Derrick White REB 3.5: model under 64% → 4  
❌ Yaxel Lendeborg REB 7.5: model under 64% → 8  
✅ Zion Williamson REB 5.5: model under 64% → 5  
❌ Yves Missi REB 5.5: model under 64% → 8  
✅ LeBron James REB 6.5: model under 64% → 1  
✅ Karl-Anthony Towns PRA 37.5: model under 64% → 32  
✅ Ayo Dosunmu REB 4.5: model under 64% → 4  
✅ Karl-Anthony Towns AST 4.5: model under 64% → 2  
✅ Isaiah Joe 3PM 3.5: model under 64% → 3  
✅ Kel'el Ware PTS 13.5: model under 64% → 12  
❌ Duncan Robinson REB 2.5: model under 64% → 3  
✅ Duncan Robinson 3PM 3.5: model under 64% → 1  
❌ Morez Johnson Jr. REB 4.5: model under 64% → 8  
✅ Giannis Antetokounmpo PTS 29.5: model under 64% → 28  
✅ Tyrese Maxey PTS 23.5: model under 64% → 15  
✅ Ja'Kobe Walter REB 3.5: model under 64% → 3  
❌ Taylor Hendricks PRA 13.5: model over 64% → 8  
❌ Joel Embiid REB 8.5: model under 64% → 9  
✅ Tyrese Maxey REB 3.5: model under 64% → 3  
✅ Giannis Antetokounmpo 3PM 0.5: model under 63% → 0  
✅ P.J. Washington PTS 14.5: model under 63% → 14  
✅ John Collins REB 5.5: model under 63% → 1  
✅ Tyler Herro AST 5.5: model under 63% → 5  
✅ Cam Spencer PTS 17.5: model under 63% → 12  
❌ Daniel Gafford PTS 12.5: model under 63% → 16  
❌ Naz Reid REB 8.5: model under 63% → 9  
❌ Giannis Antetokounmpo PRA 46.5: model under 63% → 51  
❌ Nickeil Alexander-Walker PRA 29.5: model over 63% → 19  
❌ Dillon Brooks 3PM 1.5: model over 63% → 1  
❌ Keyonte George 3PM 2.5: model under 63% → 3  
❌ Dennis Schroder PRA 10.5: model over 63% → 8  
✅ Collin Sexton PRA 19.5: model under 63% → 14  
✅ Jeremiah Fears PRA 22.5: model under 62% → 20  
✅ Tyrese Maxey PRA 31.5: model under 62% → 20  
❌ Lauri Markkanen 3PM 2.5: model under 62% → 4  
✅ Kel'el Ware PRA 24.5: model under 62% → 23  
❌ Mikal Bridges PRA 19.5: model under 62% → 36  
✅ VJ Edgecombe REB 5.5: model under 62% → 3  
✅ Quentin Grimes 3PM 1.5: model over 62% → 5  
❌ Ace Bailey REB 3.5: model over 62% → 3  
✅ Danny Wolf REB 6.5: model under 62% → 3  
✅ Norman Powell AST 2.5: model under 62% → 2  
✅ AJ Dybantsa PRA 27.5: model under 62% → 23  
✅ Jalen Brunson AST 6.5: model under 62% → 3  
✅ Yaxel Lendeborg PTS 18.5: model under 62% → 12  
✅ Jalen Smith REB 7.5: model under 62% → 7  
❌ Immanuel Quickley REB 3.5: model under 62% → 5  
✅ Immanuel Quickley AST 6.5: model under 62% → 2  
✅ Darryn Peterson PRA 23.5: model under 61% → 4  
❌ Devin Booker AST 4.5: model over 61% → 2  
❌ Collin Sexton 3PM 1.5: model under 61% → 3  
✅ Matas Buzelis REB 5.5: model under 61% → 5  
✅ OG Anunoby 3PM 1.5: model over 61% → 4  
❌ Wendell Carter Jr. PRA 21.5: model over 61% → 14  
❌ Davion Mitchell PRA 25.5: model under 61% → 28  
✅ Alex Sarr PRA 15.5: model over 61% → 23  
✅ Daniss Jenkins REB 3.5: model under 61% → 2  
❌ Amen Thompson REB 6.5: model under 61% → 17  
❌ Mikel Brown Jr. PTS 15.5: model under 61% → 22  
❌ Ausar Thompson REB 7.5: model under 61% → 9  
❌ Davion Mitchell AST 8.5: model under 61% → 14  
❌ Onyeka Okongwu REB 8.5: model over 61% → 5  
❌ Wendell Carter Jr. REB 7.5: model over 61% → 7  
✅ Naz Reid PRA 27.5: model under 61% → 16  
❌ Cedric Coward PTS 19.5: model under 61% → 44  
❌ Julius Randle PTS 21.5: model under 61% → 25  
❌ Brandon Miller PRA 26.5: model under 61% → 31  
❌ Julius Randle 3PM 1.5: model under 61% → 3  
❌ Amen Thompson PRA 26.5: model under 61% → 49  
✅ Mikel Brown Jr. REB 2.5: model under 61% → 2  
❌ Norman Powell 3PM 2.5: model under 61% → 5  
❌ Walker Kessler REB 11.5: model over 61% → 10  
✅ Anfernee Simons 3PM 1.5: model over 61% → 2  
✅ Joel Embiid AST 4.5: model under 61% → 4  
❌ Klay Thompson 3PM 3.5: model under 61% → 4  
❌ P.J. Washington REB 6.5: model under 60% → 7  
✅ Kentavious Caldwell-Pope 3PM 1.5: model under 60% → 0  
❌ Jaylen Wells 3PM 1.5: model over 60% → 1  
✅ Davion Mitchell PTS 14.5: model under 60% → 10  
✅ Immanuel Quickley 3PM 2.5: model under 60% → 0  
❌ Jeremiah Fears AST 4.5: model under 60% → 5  
❌ Caleb Martin 3PM 0.5: model over 60% → 0  
✅ AJ Dybantsa PTS 16.5: model under 60% → 15  
❌ Josh Giddey PRA 27.5: model under 60% → 29  
❌ Jabari Smith Jr. 3PM 1.5: model over 60% → 1  
✅ Dennis Schroder AST 2.5: model over 60% → 4  
❌ Joel Embiid PRA 34.5: model under 60% → 39  
✅ Daniss Jenkins AST 5.5: model under 60% → 3  
✅ Duncan Robinson PRA 19.5: model under 60% → 15  
✅ Duncan Robinson AST 2.5: model under 60% → 2  
❌ Jaden McDaniels PTS 17.5: model under 60% → 21  
✅ Jalen Brunson 3PM 2.5: model under 60% → 1  
❌ Bam Adebayo PRA 32.5: model under 60% → 38  
✅ Josh Hart 3PM 1.5: model under 60% → 0  
❌ Jordan Goodwin REB 3.5: model over 60% → 3  
❌ Jaylen Wells PRA 14.5: model over 60% → 8  
❌ Daniss Jenkins PRA 24.5: model under 60% → 26  
✅ Matas Buzelis 3PM 2.5: model under 60% → 0  
❌ Jaden McDaniels PRA 26.5: model under 60% → 41  
✅ Kevin Huerter REB 3.5: model under 60% → 1  
✅ LeBron James AST 6.5: model under 60% → 6  
❌ Mikel Brown Jr. PRA 21.5: model under 60% → 32  
✅ Gui Santos REB 3.5: model under 60% → 2  
❌ Quentin Grimes PRA 24.5: model under 60% → 32  
✅ Tristan da Silva REB 3.5: model over 60% → 5  
✅ Coby White 3PM 2.5: model under 59% → 1  
❌ Nickeil Alexander-Walker PTS 22.5: model over 59% → 15  
❌ Collin Gillespie 3PM 2.5: model under 59% → 7  
✅ Kel'el Ware REB 9.5: model under 59% → 8  
✅ Cam Spencer REB 3.5: model under 59% → 1  
❌ Josh Giddey REB 6.5: model under 59% → 8  
❌ Isaiah Stewart REB 4.5: model under 59% → 8  
✅ Matas Buzelis PTS 16.5: model under 59% → 12  
✅ Darryn Peterson PTS 15.5: model under 59% → 1  
❌ Trae Young REB 2.5: model under 59% → 3  
❌ Julius Randle REB 6.5: model under 59% → 11  
❌ Josh Giddey 3PM 1.5: model under 59% → 2  
✅ Darryn Peterson 3PM 1.5: model under 59% → 0  
✅ Desmond Bane REB 4.5: model under 59% → 3  
✅ Brandon Miller REB 4.5: model under 59% → 4  
❌ Ryan Rollins PRA 21.5: model under 59% → 31  
❌ Nickeil Alexander-Walker REB 3.5: model over 59% → 1  
✅ Draymond Green REB 4.5: model under 59% → 4  
❌ Taylor Hendricks REB 3.5: model over 59% → 2  
❌ Naz Reid 3PM 1.5: model over 59% → 0  
❌ Kingston Flemings REB 3.5: model over 59% → 2  
✅ Tyler Herro PRA 31.5: model under 59% → 15  
✅ Naz Reid PTS 16.5: model under 58% → 4  
❌ Mikal Bridges 3PM 1.5: model under 58% → 6  
✅ Duncan Robinson PTS 14.5: model under 58% → 10  
❌ Jabari Smith Jr. PRA 21.5: model under 58% → 29  
❌ Pelle Larsson 3PM 0.5: model over 58% → 0  
❌ Bam Adebayo PTS 19.5: model under 58% → 30  
❌ Isaac Okoro PRA 13.5: model under 58% → 18  
✅ Brandin Podziemski 3PM 2.5: model under 58% → 1  
✅ Draymond Green 3PM 0.5: model over 58% → 1  
❌ Josh Hart AST 4.5: model under 58% → 9  
✅ Daniss Jenkins 3PM 1.5: model over 58% → 5  
❌ Quentin Grimes PTS 16.5: model under 58% → 19  
✅ Mikal Bridges REB 3.5: model under 58% → 3  
✅ Tristan da Silva PRA 18.5: model over 58% → 27  
❌ Moussa Diabate PRA 21.5: model under 58% → 28  
❌ Austin Reaves PTS 29.5: model under 58% → 31  
❌ Ayo Dosunmu AST 3.5: model over 58% → 2  
✅ Jalen Suggs 3PM 1.5: model over 58% → 3  
✅ Jalen Smith PRA 21.5: model under 58% → 14  
❌ Cedric Coward PRA 30.5: model under 58% → 56  
❌ Julius Randle PRA 31.5: model under 58% → 37  
❌ Ziaire Williams 3PM 1.5: model over 58% → 0  
✅ Keyonte George REB 3.5: model under 58% → 2  
✅ Tristan da Silva PTS 12.5: model over 58% → 17  
❌ Mikel Brown Jr. 3PM 2.5: model under 57% → 3  
✅ Collin Sexton PTS 13.5: model under 57% → 9  
❌ Walker Kessler PRA 28.5: model over 57% → 22  
❌ Rudy Gobert PRA 22.5: model under 57% → 23  
❌ Keyonte George PRA 29.5: model under 57% → 35  
❌ Daniss Jenkins PTS 15.5: model under 57% → 21  
❌ Bilal Coulibaly 3PM 0.5: model over 57% → 0  
❌ Karl-Anthony Towns REB 11.5: model under 57% → 13  
✅ Aaron Wiggins 3PM 2.5: model over 57% → 4  
❌ Brandon Miller PTS 18.5: model under 57% → 23  
❌ Ja'Kobe Walter 3PM 1.5: model over 57% → 0  
✅ Matas Buzelis PRA 23.5: model under 57% → 17  
✅ Devin Booker 3PM 1.5: model over 57% → 4  
❌ Ryan Rollins 3PM 1.5: model over 57% → 1  
✅ Ryan Rollins AST 4.5: model under 57% → 4  
❌ Lauri Markkanen PTS 18.5: model under 57% → 19  
❌ OG Anunoby PRA 23.5: model under 57% → 25  
✅ Pelle Larsson AST 2.5: model over 57% → 3  
✅ Lauri Markkanen REB 5.5: model under 57% → 5  
✅ Tyler Herro PTS 21.5: model under 57% → 8  
✅ Jalen Brunson PRA 33.5: model under 57% → 23  
✅ Tyler Herro REB 4.5: model under 57% → 2  
✅ Kevin Huerter 3PM 1.5: model under 57% → 0  
✅ Kevin Huerter AST 3.5: model under 57% → 3  
✅ Dyson Daniels AST 6.5: model over 57% → 11  
✅ Josh Giddey AST 8.5: model under 57% → 7  
✅ Cedric Coward REB 7.5: model under 57% → 6  
❌ Jaylen Wells PTS 10.5: model over 57% → 6  
❌ Joel Embiid 3PM 0.5: model over 57% → 0  
✅ Kyshawn George AST 3.5: model over 56% → 4  
❌ LeBron James 3PM 1.5: model under 56% → 2  
✅ John Collins 3PM 1.5: model under 56% → 0  
❌ Austin Reaves PRA 40.5: model under 56% → 44  
❌ Klay Thompson PTS 13.5: model under 56% → 14  
✅ Jalen Brunson PTS 24.5: model under 56% → 17  
✅ VJ Edgecombe PRA 22.5: model under 56% → 12  
❌ Desmond Bane PRA 27.5: model over 56% → 25  
❌ Amen Thompson AST 3.5: model under 56% → 6  
❌ Cooper Flagg 3PM 1.5: model under 56% → 2  
❌ Isaiah Joe AST 2.5: model under 56% → 7  
✅ Jeremiah Fears REB 3.5: model under 56% → 1  
❌ Walker Kessler PTS 13.5: model over 56% → 10  
✅ VJ Edgecombe AST 3.5: model over 56% → 4  
✅ Day'Ron Sharpe REB 8.5: model under 56% → 8  
❌ Ryan Rollins PTS 12.5: model under 56% → 24  
❌ Scottie Barnes 3PM 0.5: model over 56% → 0  
❌ Cooper Flagg REB 6.5: model under 56% → 7  
❌ Kingston Flemings 3PM 0.5: model over 56% → 0  
❌ Daniel Gafford AST 1.5: model over 56% → 1  
✅ Kevin Huerter PRA 17.5: model under 56% → 12  
✅ Zach Edey PTS 10.5: model under 56% → 10  
✅ John Collins PTS 13.5: model under 55% → 8  
❌ Norman Powell PRA 23.5: model under 55% → 39  
❌ Jalen Smith 3PM 1.5: model over 55% → 1  
❌ Klay Thompson PRA 17.5: model under 55% → 20  
❌ Amen Thompson PTS 15.5: model under 55% → 26  
✅ Grayson Allen PRA 19.5: model under 55% → 18  
❌ Jaden McDaniels 3PM 1.5: model under 55% → 2  
✅ Sandro Mamukelashvili 3PM 1.5: model under 55% → 0  
❌ Jaden McDaniels REB 5.5: model under 55% → 13  
✅ Kevin Durant 3PM 1.5: model over 55% → 2  
❌ Quentin Grimes REB 3.5: model under 55% → 8  
❌ Jaden McDaniels AST 3.5: model under 55% → 7  
✅ Lauri Markkanen PRA 25.5: model under 55% → 24  
❌ Grant Williams REB 2.5: model over 55% → 0  
✅ Desmond Bane AST 3.5: model over 55% → 4  
❌ Julius Randle AST 3.5: model over 55% → 1  
❌ Devin Booker PRA 33.5: model under 55% → 36  
❌ Norman Powell PTS 18.5: model under 55% → 34  
❌ Pelle Larsson REB 2.5: model over 55% → 2  
✅ Brandin Podziemski PTS 15.5: model under 55% → 4  
❌ AJ Dybantsa REB 6.5: model over 55% → 4  
❌ Tyler Herro 3PM 2.5: model over 55% → 2  
✅ Collin Gillespie AST 3.5: model over 55% → 4  
✅ Mikal Bridges AST 2.5: model over 55% → 3  
❌ Brayden Burries REB 5.5: model under 55% → 6  
❌ Jabari Smith Jr. PTS 13.5: model under 55% → 17  
✅ Karl-Anthony Towns 3PM 1.5: model under 55% → 0  
✅ Kyshawn George PRA 24.5: model under 55% → 18  
❌ Devin Booker PTS 24.5: model under 55% → 33  
❌ Draymond Green PRA 14.5: model under 55% → 21  
❌ Grayson Allen 3PM 2.5: model under 55% → 4  
❌ Austin Reaves AST 6.5: model under 54% → 10  
❌ Yaxel Lendeborg 3PM 1.5: model under 54% → 2  
❌ Kevin Durant REB 4.5: model under 54% → 9  
❌ Kingston Flemings AST 6.5: model over 54% → 6  
❌ Anthony Black 3PM 1.5: model under 54% → 5  
❌ Joel Embiid PTS 20.5: model under 54% → 26  
❌ Jalen Suggs AST 5.5: model under 54% → 7  
❌ Day'Ron Sharpe AST 3.5: model under 54% → 4  
❌ Jonathan Kuminga PRA 22.5: model over 54% → 11  
❌ Aaron Wiggins AST 2.5: model over 54% → 2  
❌ Anthony Davis REB 10.5: model under 54% → 13  
❌ Jordan Goodwin PRA 13.5: model over 54% → 6  
✅ Trae Young AST 8.5: model under 54% → 6  
✅ Tristan da Silva 3PM 2.5: model over 54% → 3  
❌ Ayo Dosunmu PRA 24.5: model over 54% → 24  
❌ Giannis Antetokounmpo AST 5.5: model under 54% → 10  
✅ Ayo Dosunmu PTS 16.5: model over 54% → 18  
❌ Miles Bridges PRA 22.5: model under 54% → 29  
✅ Trae Young 3PM 2.5: model under 54% → 2  
❌ Danny Wolf 3PM 1.5: model over 54% → 0  
❌ Collin Gillespie REB 3.5: model under 54% → 4  
❌ Miles Bridges 3PM 1.5: model under 54% → 2  
✅ Jonathan Kuminga REB 5.5: model under 54% → 3  
✅ Brayden Burries AST 2.5: model over 54% → 4  
❌ Kris Murray 3PM 0.5: model over 53% → 0  
✅ Cedric Coward AST 3.5: model over 53% → 6  
✅ Trae Young PTS 15.5: model over 53% → 17  
❌ Miles Bridges AST 2.5: model over 53% → 2  
❌ Kevin Durant AST 3.5: model over 53% → 3  
❌ Cedric Coward 3PM 2.5: model under 53% → 4  
❌ Danny Wolf PRA 17.5: model over 53% → 3  
❌ Davion Mitchell REB 2.5: model under 53% → 4  
❌ Aaron Wiggins PRA 23.5: model over 53% → 21  
❌ Anfernee Simons PRA 12.5: model over 53% → 10  
❌ Jalen Suggs REB 4.5: model under 53% → 10  
❌ Ace Bailey 3PM 1.5: model under 53% → 3  
✅ Anthony Black AST 4.5: model over 53% → 8  
✅ Paul George 3PM 2.5: model under 53% → 2  
✅ Dillon Brooks PRA 23.5: model under 53% → 22  
✅ VJ Edgecombe 3PM 1.5: model under 53% → 1  
✅ Brandin Podziemski PRA 23.5: model under 53% → 15  
❌ Scottie Barnes AST 5.5: model under 53% → 6  
❌ Jabari Smith Jr. REB 5.5: model under 53% → 8  
✅ Pelle Larsson PRA 16.5: model under 53% → 12  
✅ Bam Adebayo AST 3.5: model under 53% → 1  
✅ Jordan Goodwin 3PM 1.5: model under 52% → 0  
❌ Desmond Bane PTS 20.5: model over 52% → 18  
✅ Kyshawn George 3PM 2.5: model under 52% → 0  
✅ Jalen Smith PTS 11.5: model under 52% → 4  
❌ Jusuf Nurkic REB 8.5: model under 52% → 9  
✅ Cam Spencer AST 7.5: model under 52% → 6  
✅ Aaron Wiggins REB 4.5: model under 52% → 1  
❌ OG Anunoby PTS 15.5: model under 52% → 17  
✅ Bam Adebayo REB 8.5: model under 52% → 7  
❌ Brandin Podziemski AST 3.5: model under 52% → 5  
❌ Brandin Podziemski REB 4.5: model under 52% → 6  
❌ Jusuf Nurkic PRA 21.5: model over 52% → 17  
❌ Matisse Thybulle 3PM 1.5: model over 52% → 1  
❌ Cam Spencer 3PM 2.5: model under 52% → 3  
❌ Kris Murray PRA 12.5: model under 52% → 13  
✅ Davion Mitchell 3PM 1.5: model over 52% → 2  
✅ Aaron Wiggins PTS 16.5: model over 52% → 18  
✅ Sandro Mamukelashvili REB 4.5: model under 52% → 3  
❌ Tyrese Maxey AST 4.5: model over 52% → 2  
❌ Collin Sexton AST 2.5: model under 52% → 4  
✅ Anthony Black PTS 13.5: model over 52% → 26  
✅ Dillon Brooks REB 3.5: model under 52% → 2  
❌ Kevin Durant PRA 28.5: model under 52% → 39  
❌ Anthony Davis PTS 20.5: model under 52% → 25  
❌ Norman Powell REB 2.5: model under 52% → 3  
❌ Anthony Davis AST 2.5: model over 52% → 1  
❌ Austin Reaves 3PM 2.5: model over 52% → 1  
✅ Dillon Brooks PTS 17.5: model under 52% → 16  
❌ Desmond Bane 3PM 3.5: model under 51% → 4  
✅ LeBron James PRA 28.5: model under 51% → 21  
✅ VJ Edgecombe PTS 12.5: model under 51% → 5  
✅ Grayson Allen PTS 12.5: model over 51% → 16  
❌ Zach Edey PRA 18.5: model over 51% → 18  
✅ Zach Edey REB 7.5: model under 51% → 6  
✅ Keyonte George PTS 18.5: model over 51% → 25  
❌ Miles Bridges PTS 13.5: model under 51% → 19  
✅ Kingston Flemings PRA 21.5: model over 51% → 26  
✅ OG Anunoby REB 4.5: model over 51% → 5  
✅ Alex Sarr REB 5.5: model under 51% → 4  
✅ Quentin Grimes AST 3.5: model over 51% → 5  
❌ Jonathan Kuminga AST 2.5: model over 51% → 1  
✅ Jalen Brunson REB 2.5: model over 51% → 3  
✅ Brandon Miller 3PM 2.5: model under 51% → 2  
❌ Brandon Miller AST 2.5: model under 51% → 4  
❌ Brayden Burries PRA 19.5: model under 51% → 31  
✅ Jonathan Kuminga 3PM 1.5: model under 51% → 1  
✅ Kris Murray REB 3.5: model over 51% → 5  
✅ Miles Bridges REB 5.5: model over 51% → 8  
✅ Isaac Okoro REB 2.5: model over 51% → 4  
❌ Anthony Davis PRA 33.5: model under 51% → 39  
✅ Naji Marshall 3PM 0.5: model under 51% → 0  
✅ Jake LaRavia REB 4.5: model over 51% → 8  
❌ Kyshawn George REB 4.5: model under 50% → 9  
✅ Day'Ron Sharpe PRA 21.5: model under 50% → 17  
✅ Kevin Durant PTS 19.5: model over 50% → 27  
❌ Trae Young PRA 26.5: model over 50% → 26  
❌ Mikel Brown Jr. AST 3.5: model under 50% → 8  
✅ Anthony Black PRA 23.5: model over 50% → 37  
❌ LeBron James PTS 16.5: model over 50% → 14  
✅ Austin Reaves REB 4.5: model under 50% → 3  
❌ Anthony Black REB 4.5: model over 50% → 3  
❌ Walker Kessler AST 2.5: model over 50% → 2  

### NBA game lines (tracking only)
_256 graded · the team model isn't a betting signal yet_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |     116 | 56%              |
| spread |      70 | 54%              |
| total  |      70 | 49%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| all logged lines | live      |      140 |     0.6894 |     82 |     2.1 | +2.6%     |
| all logged lines | shadow    |      140 |     0.6838 |     35 |     6.4 | +18.4%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

