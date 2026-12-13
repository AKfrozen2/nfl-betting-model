## NBA grading
### Projections vs. box scores (players projected 18+ min)
_Targets: over median ≈ 50%, inside 80% range ≈ 80%, inside 90% range ≈ 90% (85% at least) · avg miss: lower is better._

| stat   |   players | over_median   | inside_80   | inside_90   |   avg_miss |
|:-------|----------:|:--------------|:------------|:------------|-----------:|
| PTS    |      1520 | 44%           | 82%         | 89%         |        5   |
| REB    |      1520 | 50%           | 88%         | 95%         |        2   |
| AST    |      1520 | 46%           | 90%         | 96%         |        1.5 |
| 3PM    |      1520 | 47%           | 94%         | 98%         |        1   |
| PRA    |      1520 | 45%           | 82%         | 91%         |        6.3 |

### Your logged lines (model's side)
_2666 graded · 114 void (didn't play) · pushes excluded · units = 1 unit on the model's side at your multipliers_

| bucket   |   lines | model_hit   |   units |   priced |
|:---------|--------:|:------------|--------:|---------:|
| ⚪ <55%   |     950 | 51%         |  -90.53 |      949 |
| 🟡 55–60% |     767 | 54%         |  -51.92 |      765 |
| 🟢 60%+   |     949 | 59%         |  -69.01 |      891 |

#### Model alone vs. market-adjusted (50/50 mix)
_Market-adjusted = half model, half Underdog's no-vig price, as a fixed yardstick (the line bot now uses the learned mix below). NBA props stay tracking only until one of these makes money over a few weeks._

**Model alone**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   1191 | 53%   |  -68.72 | -5.8%     |
| EV > +5%  |    746 | 56%   |    2.06 | +0.3%     |
| EV > +10% |    403 | 53%   |  -13.34 | -3.3%     |

**Market-adjusted**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |    416 | 55%   |   -6.88 | -1.7%     |
| EV > +5%  |    123 | 58%   |    7.43 | +6.0%     |
| EV > +10% |     38 | 58%   |    1.53 | +4.0%     |

#### How much the % trusts the model vs. Underdog (learned)
_Exponential weights over 2666 graded priced lines, recent lines count more; overall 79% market. Lower log loss = better forecasts._

| stat     |   lines | market   | model   | log loss model / market   |
|:---------|--------:|:---------|:--------|:--------------------------|
| assists  |     510 | 60%      | 40%     | 0.651 / 0.649             |
| points   |     403 | 62%      | 38%     | 0.693 / 0.689             |
| pra      |     594 | 81%      | 19%     | 0.698 / 0.682             |
| ra       |      27 | 57%      | 43%     | 0.603 / 0.601             |
| rebounds |     609 | 70%      | 30%     | 0.694 / 0.687             |
| steals   |      17 | 64%      | 36%     | 0.681 / 0.627             |
| stocks   |       8 | 58%      | 42%     | 0.647 / 0.638             |
| threes   |     498 | 77%      | 23%     | 0.687 / 0.679             |


**Sat Dec 12 results:** model 212–175 · 🟢 86–53 · -29.69 units
✅ Corey Kispert AST 3.5: model under 94% → 1  
✅ Jaylen Wells AST 3.5: model under 92% → 3  
❌ Myron Gardner REB 4.5: model under 91% → 7  
✅ Jarrett Allen AST 3.5: model under 90% → 0  
✅ Zach Edey AST 2.5: model under 89% → 2  
❌ Alex Sarr AST 3.5: model under 88% → 4  
✅ Kris Murray AST 3.5: model under 86% → 3  
✅ Wendell Carter Jr. AST 3.5: model under 86% → 1  
✅ Taylor Hendricks AST 2.5: model under 86% → 0  
✅ Lauri Markkanen AST 3.5: model under 85% → 2  
❌ Peyton Watson AST 3.5: model under 84% → 4  
✅ Corey Kispert PTS 14.5: model under 84% → 10  
❌ Rudy Gobert AST 3.5: model under 83% → 6  
✅ Toumani Camara AST 3.5: model under 83% → 2  
✅ OG Anunoby AST 3.5: model under 83% → 1  
✅ Dominick Barlow REB 5.5: model under 82% → 2  
❌ Cameron Johnson AST 3.5: model under 81% → 8  
❌ Sidy Cissoko AST 3.5: model under 81% → 5  
✅ Charles Bassey REB 8.5: model under 78% → 7  
❌ Bones Hyland PTS 19.5: model under 77% → 28  
✅ Grant Williams PRA 14.5: model under 77% → 10  
✅ Gui Santos REB 4.5: model under 75% → 1  
✅ Joel Embiid AST 5.5: model under 75% → 5  
✅ Donovan Clingan PRA 34.5: model under 74% → 25  
✅ Bilal Coulibaly REB 3.5: model under 74% → 2  
✅ Coby White PRA 29.5: model under 73% → 26  
✅ Anthony Black 3PM 0.5: model over 73% → 2  
✅ Gui Santos PRA 16.5: model under 72% → 11  
❌ Giannis Antetokounmpo REB 12.5: model under 72% → 16  
✅ Aaron Gordon 3PM 1.5: model under 72% → 1  
✅ Kentavious Caldwell-Pope 3PM 0.5: model over 71% → 3  
✅ DeMar DeRozan AST 1.5: model over 70% → 4  
✅ Stephen Curry PRA 33.5: model under 70% → 30  
✅ Dillon Brooks AST 2.5: model under 69% → 1  
✅ Coby White PTS 20.5: model under 69% → 16  
✅ DeMar DeRozan REB 2.5: model under 69% → 1  
✅ Evan Mobley 3PM 1.5: model under 68% → 1  
✅ Stephen Curry PTS 25.5: model under 68% → 24  
❌ Bones Hyland PRA 24.5: model under 68% → 39  
✅ Jusuf Nurkic PRA 20.5: model over 68% → 32  
❌ Stephen Curry REB 3.5: model under 68% → 4  
✅ Brayden Burries 3PM 0.5: model over 68% → 2  
✅ Andrew Wiggins REB 3.5: model under 67% → 0  
❌ Giannis Antetokounmpo PRA 45.5: model under 67% → 46  
❌ Donovan Clingan 3PM 0.5: model over 67% → 0  
✅ AJ Dybantsa 3PM 1.5: model under 67% → 0  
✅ James Harden PRA 30.5: model under 67% → 28  
❌ Brayden Burries REB 4.5: model over 66% → 1  
❌ Gui Santos AST 2.5: model under 66% → 4  
✅ Klay Thompson AST 2.5: model under 66% → 0  
✅ Ousmane Dieng 3PM 1.5: model under 66% → 0  
❌ Goga Bitadze REB 7.5: model under 66% → 11  
❌ Dennis Schroder AST 2.5: model over 66% → 2  
✅ Peyton Watson REB 4.5: model under 66% → 4  
❌ Brandin Podziemski REB 5.5: model under 66% → 6  
✅ Jaylen Wells 3PM 1.5: model over 65% → 2  
✅ Klay Thompson PRA 18.5: model under 65% → 16  
✅ Donovan Mitchell REB 4.5: model under 65% → 4  
❌ Keyonte George PTS 18.5: model over 64% → 12  
✅ Alex Sarr 3PM 0.5: model over 64% → 1  
❌ Joel Embiid REB 8.5: model under 64% → 11  
✅ Brandon Miller AST 3.5: model under 64% → 1  
✅ Kel'el Ware 3PM 1.5: model under 64% → 1  
✅ Jarrett Allen REB 8.5: model under 64% → 3  
✅ Collin Gillespie 3PM 2.5: model under 64% → 2  
✅ OG Anunoby 3PM 1.5: model over 64% → 7  
❌ Ousmane Dieng AST 3.5: model under 64% → 5  
✅ Jarrett Allen PRA 24.5: model under 64% → 7  
✅ Tyrese Maxey 3PM 2.5: model under 64% → 0  
❌ Brandon Miller PRA 27.5: model under 64% → 35  
✅ Jordan Goodwin REB 4.5: model under 64% → 2  
❌ Jordan Goodwin 3PM 1.5: model under 64% → 2  
❌ Jamal Murray PRA 35.5: model under 64% → 40  
❌ Grayson Allen REB 3.5: model under 64% → 5  
✅ Stephen Curry 3PM 4.5: model under 64% → 3  
✅ Jalen Suggs AST 3.5: model over 63% → 4  
✅ Stephen Curry AST 4.5: model under 63% → 2  
✅ Moussa Diabate REB 10.5: model under 63% → 10  
✅ Coby White REB 3.5: model under 63% → 2  
✅ Miles Bridges REB 6.5: model under 63% → 6  
✅ Giannis Antetokounmpo PTS 27.5: model under 63% → 23  
✅ Franz Wagner 3PM 1.5: model under 63% → 0  
❌ Jamal Murray PTS 25.5: model under 63% → 31  
✅ Yaxel Lendeborg REB 7.5: model under 63% → 7  
✅ Joel Embiid PRA 35.5: model under 63% → 30  
❌ Coby White AST 4.5: model under 63% → 8  
❌ Christian Braun 3PM 1.5: model under 63% → 3  
✅ Tristan da Silva PRA 14.5: model over 63% → 20  
✅ LeBron James REB 6.5: model under 63% → 4  
❌ Goga Bitadze PRA 15.5: model under 63% → 19  
❌ James Harden AST 6.5: model under 63% → 9  
✅ Grant Williams 3PM 1.5: model under 63% → 0  
❌ Tyrese Maxey PTS 23.5: model under 63% → 29  
❌ Brandon Miller PTS 19.5: model under 62% → 25  
✅ Aaron Wiggins PRA 21.5: model under 62% → 20  
❌ Grant Williams REB 3.5: model under 62% → 4  
✅ Nickeil Alexander-Walker 3PM 2.5: model over 62% → 3  
✅ Nikola Jokic PTS 25.5: model under 62% → 19  
✅ Nikola Jokic PRA 46.5: model under 62% → 34  
✅ Aaron Wiggins AST 2.5: model under 62% → 1  
✅ Peyton Watson 3PM 1.5: model under 62% → 0  
❌ Bones Hyland AST 4.5: model under 62% → 6  
✅ Nikola Jokic 3PM 1.5: model under 62% → 0  
❌ Jamal Murray REB 4.5: model under 62% → 5  
✅ AJ Dybantsa PTS 17.5: model under 62% → 12  
✅ Jalen Brunson PRA 36.5: model under 62% → 33  
✅ Franz Wagner PRA 38.5: model under 62% → 26  
✅ James Harden REB 4.5: model under 62% → 3  
✅ VJ Edgecombe REB 5.5: model under 62% → 5  
❌ Bobby Portis 3PM 1.5: model under 62% → 4  
❌ Rudy Gobert PRA 23.5: model under 62% → 27  
✅ Anthony Black PRA 17.5: model over 62% → 24  
❌ Deni Avdija 3PM 2.5: model under 61% → 3  
✅ Peyton Watson PRA 18.5: model under 61% → 15  
✅ Desmond Bane AST 2.5: model over 61% → 4  
❌ Jalen Suggs REB 4.5: model under 61% → 5  
❌ Evan Mobley REB 7.5: model under 61% → 10  
❌ Naz Reid REB 8.5: model under 61% → 14  
❌ Gui Santos 3PM 0.5: model over 61% → 0  
✅ Naz Reid 3PM 2.5: model under 61% → 2  
❌ Donovan Mitchell PRA 33.5: model under 61% → 46  
❌ Ace Bailey 3PM 1.5: model over 61% → 0  
✅ Naz Reid PRA 28.5: model under 61% → 23  
❌ Nikola Jokic AST 9.5: model under 61% → 10  
✅ Devin Booker PTS 25.5: model under 61% → 22  
❌ Tyrese Maxey PRA 31.5: model under 61% → 32  
❌ Cam Spencer PRA 28.5: model under 61% → 36  
✅ Andrew Wiggins 3PM 1.5: model under 61% → 1  
❌ Kyshawn George AST 4.5: model under 61% → 5  
✅ James Harden PTS 18.5: model under 61% → 16  
❌ Julian Strawther 3PM 1.5: model under 61% → 2  
✅ Kel'el Ware PRA 25.5: model under 61% → 22  
❌ Davion Mitchell PTS 13.5: model under 60% → 15  
✅ Devin Booker REB 3.5: model under 60% → 0  
❌ Giannis Antetokounmpo AST 5.5: model under 60% → 7  
❌ Yaxel Lendeborg PRA 29.5: model under 60% → 43  
❌ Ayo Dosunmu PTS 19.5: model under 60% → 23  
❌ Ayo Dosunmu AST 4.5: model under 60% → 8  
✅ Isaiah Stewart PRA 16.5: model under 60% → 14  
✅ Ayo Dosunmu REB 4.5: model under 60% → 2  
❌ Ryan Rollins 3PM 1.5: model over 60% → 1  
✅ Joel Embiid PTS 22.5: model under 60% → 14  
❌ Klay Thompson PTS 13.5: model under 60% → 15  
❌ Brandon Miller REB 4.5: model under 60% → 9  
✅ Anfernee Simons 3PM 1.5: model over 60% → 3  
✅ Alex Sarr PRA 15.5: model over 60% → 21  
❌ Keyonte George AST 7.5: model under 60% → 8  
❌ Scoot Henderson AST 2.5: model over 60% → 2  
✅ Naz Reid PTS 17.5: model under 60% → 8  
✅ Ace Bailey AST 2.5: model under 60% → 0  
❌ Wendell Carter Jr. REB 8.5: model under 60% → 10  
✅ AJ Dybantsa PRA 27.5: model under 60% → 23  
✅ Landry Shamet REB 2.5: model under 59% → 2  
❌ Jaime Jaquez Jr. 3PM 1.5: model under 59% → 3  
❌ Christian Braun PRA 19.5: model under 59% → 23  
✅ Franz Wagner PTS 24.5: model under 59% → 18  
✅ Moussa Diabate PRA 22.5: model under 59% → 22  
✅ Jalen Brunson PTS 26.5: model under 59% → 24  
❌ Mikal Bridges PRA 19.5: model under 59% → 27  
❌ Miles Bridges 3PM 1.5: model under 59% → 2  
✅ Franz Wagner AST 6.5: model under 59% → 6  
✅ Devin Booker PRA 33.5: model under 59% → 25  
✅ Anthony Davis PTS 23.5: model under 59% → 12  
❌ Cam Spencer PTS 16.5: model under 59% → 25  
✅ Davion Mitchell PRA 23.5: model under 59% → 23  
✅ Isaiah Stewart REB 4.5: model under 59% → 4  
❌ Ayo Dosunmu 3PM 2.5: model under 59% → 4  
❌ Aaron Gordon AST 2.5: model under 59% → 3  
✅ Christian Braun REB 4.5: model under 59% → 2  
✅ Jaden McDaniels PRA 27.5: model under 59% → 19  
❌ Miles Bridges PRA 22.5: model under 59% → 34  
✅ Bones Hyland 3PM 2.5: model over 59% → 7  
❌ Desmond Bane 3PM 3.5: model under 59% → 4  
✅ Rudy Gobert REB 10.5: model under 59% → 9  
✅ Onyeka Okongwu 3PM 1.5: model over 58% → 2  
✅ Grayson Allen AST 3.5: model under 58% → 1  
✅ Darryn Peterson REB 4.5: model under 58% → 1  
❌ Karl-Anthony Towns AST 3.5: model over 58% → 1  
❌ Will Riley 3PM 0.5: model under 58% → 2  
✅ Kyshawn George PRA 25.5: model under 58% → 24  
✅ Bam Adebayo PTS 18.5: model under 58% → 11  
✅ Kel'el Ware PTS 13.5: model under 58% → 13  
✅ Evan Mobley AST 2.5: model over 58% → 4  
❌ Nickeil Alexander-Walker AST 2.5: model over 58% → 2  
✅ Naz Reid AST 2.5: model under 58% → 1  
❌ Jaylen Wells PRA 15.5: model over 58% → 15  
✅ Dillon Brooks 3PM 1.5: model over 58% → 3  
❌ Kingston Flemings PRA 16.5: model under 58% → 37  
❌ Joel Embiid 3PM 0.5: model over 58% → 0  
✅ LeBron James AST 6.5: model under 58% → 5  
✅ Nikola Jokic REB 11.5: model under 58% → 5  
❌ Bam Adebayo REB 8.5: model under 58% → 14  
✅ Cameron Johnson REB 2.5: model over 58% → 5  
❌ Donovan Mitchell 3PM 2.5: model under 58% → 6  
❌ Jalen Johnson AST 5.5: model over 58% → 2  
✅ Scoot Henderson 3PM 1.5: model over 58% → 5  
❌ Ayo Dosunmu PRA 27.5: model under 58% → 33  
✅ Jaden McDaniels PTS 17.5: model under 58% → 11  
❌ Keyonte George PRA 30.5: model over 58% → 22  
✅ Aaron Wiggins PTS 14.5: model under 57% → 12  
❌ Anthony Davis REB 10.5: model under 57% → 11  
❌ Mikal Bridges REB 3.5: model under 57% → 7  
✅ Cam Spencer REB 3.5: model under 57% → 3  
❌ Cameron Johnson PRA 17.5: model under 57% → 26  
✅ Klay Thompson 3PM 3.5: model under 57% → 3  
✅ Lauri Markkanen REB 6.5: model under 57% → 4  
✅ Jalen Johnson 3PM 1.5: model under 57% → 0  
✅ Anthony Davis PRA 36.5: model under 57% → 25  
✅ Karl-Anthony Towns PRA 37.5: model under 57% → 31  
❌ Nate Ament REB 3.5: model under 57% → 4  
❌ Mikal Bridges 3PM 1.5: model under 57% → 4  
❌ LeBron James 3PM 1.5: model under 57% → 3  
✅ Aaron Gordon PRA 18.5: model under 57% → 12  
✅ Deni Avdija PTS 25.5: model under 57% → 25  
❌ Ryan Rollins REB 3.5: model over 57% → 2  
✅ Jalen Brunson AST 6.5: model under 57% → 6  
✅ Coby White 3PM 2.5: model under 57% → 2  
✅ OG Anunoby REB 4.5: model over 57% → 8  
❌ Ja Morant PRA 28.5: model over 57% → 28  
❌ James Harden 3PM 2.5: model under 56% → 3  
✅ Mikal Bridges AST 2.5: model over 56% → 4  
✅ Franz Wagner REB 6.5: model under 56% → 2  
❌ Donovan Mitchell PTS 23.5: model under 56% → 38  
✅ Sidy Cissoko 3PM 1.5: model under 56% → 0  
✅ Moussa Diabate AST 2.5: model under 56% → 1  
✅ Taylor Hendricks REB 4.5: model under 56% → 2  
✅ Karl-Anthony Towns PTS 20.5: model under 56% → 15  
✅ Ja Morant PTS 18.5: model over 56% → 20  
✅ Grayson Allen PRA 20.5: model under 56% → 16  
✅ LeBron James PRA 30.5: model under 56% → 25  
❌ Devin Booker AST 4.5: model over 56% → 3  
❌ Brayden Burries PRA 19.5: model over 56% → 19  
✅ Josh Hart PRA 21.5: model under 56% → 8  
✅ Christian Braun AST 2.5: model under 56% → 2  
✅ Anthony Black REB 3.5: model over 56% → 8  
❌ Lauri Markkanen PTS 19.5: model over 56% → 9  
✅ Jusuf Nurkic REB 8.5: model over 56% → 11  
✅ Onyeka Okongwu PRA 24.5: model over 56% → 30  
❌ Deni Avdija PRA 39.5: model under 56% → 44  
❌ Onyeka Okongwu REB 7.5: model over 56% → 5  
✅ Davion Mitchell AST 7.5: model under 56% → 7  
❌ Toumani Camara REB 4.5: model over 55% → 4  
✅ Anthony Black AST 3.5: model over 55% → 6  
✅ VJ Edgecombe AST 3.5: model over 55% → 6  
❌ Cedric Coward REB 7.5: model under 55% → 11  
✅ Ace Bailey REB 5.5: model under 55% → 3  
✅ VJ Edgecombe PRA 22.5: model under 55% → 20  
❌ Lauri Markkanen PRA 27.5: model over 55% → 15  
✅ Jalen Brunson 3PM 2.5: model under 55% → 2  
✅ Darryn Peterson AST 4.5: model under 55% → 4  
✅ Jaime Jaquez Jr. PTS 13.5: model over 55% → 22  
✅ Tyler Herro 3PM 2.5: model over 55% → 3  
❌ Aaron Wiggins REB 3.5: model under 55% → 7  
❌ Tyrese Maxey AST 4.5: model over 55% → 2  
❌ Jusuf Nurkic AST 5.5: model under 55% → 6  
❌ Brandin Podziemski 3PM 2.5: model under 55% → 4  
❌ Cedric Coward PRA 29.5: model under 55% → 43  
❌ Jonathan Kuminga 3PM 1.5: model under 55% → 5  
❌ Kyshawn George REB 4.5: model under 55% → 7  
✅ AJ Green 3PM 1.5: model over 55% → 2  
❌ Scoot Henderson PTS 14.5: model under 55% → 19  
✅ Ja Morant REB 3.5: model under 55% → 1  
✅ Josh Hart 3PM 1.5: model under 55% → 0  
❌ Yaxel Lendeborg PTS 17.5: model under 55% → 27  
✅ Toumani Camara PRA 19.5: model over 55% → 26  
✅ Donovan Mitchell AST 4.5: model under 55% → 4  
✅ Bam Adebayo AST 3.5: model under 55% → 2  
✅ Jalen Brunson REB 2.5: model over 55% → 3  
✅ Alex Sarr REB 5.5: model under 55% → 4  
✅ Jamal Murray AST 5.5: model under 54% → 4  
❌ Tristan da Silva 3PM 2.5: model under 54% → 5  
❌ Robert Williams III REB 6.5: model over 54% → 2  
❌ Davion Mitchell 3PM 1.5: model over 54% → 1  
✅ Brayden Burries AST 2.5: model over 54% → 4  
❌ Brandin Podziemski PRA 24.5: model under 54% → 36  
❌ Jaden McDaniels AST 3.5: model under 54% → 4  
✅ Collin Gillespie REB 3.5: model under 54% → 3  
✅ Taylor Hendricks 3PM 1.5: model under 54% → 0  
❌ Cam Spencer AST 7.5: model under 54% → 8  
❌ Deni Avdija REB 7.5: model under 54% → 8  
✅ Aaron Gordon REB 4.5: model under 54% → 4  
✅ Cameron Johnson 3PM 1.5: model over 54% → 2  
✅ Donovan Clingan REB 11.5: model over 54% → 12  
❌ Darryn Peterson PTS 15.5: model over 54% → 11  
❌ Tyler Herro AST 4.5: model over 54% → 4  
✅ Toumani Camara 3PM 2.5: model over 54% → 4  
❌ Evan Mobley PRA 24.5: model under 54% → 39  
✅ Ryan Conwell 3PM 1.5: model over 54% → 4  
❌ Kingston Flemings AST 4.5: model under 54% → 17  
✅ Jaime Jaquez Jr. PRA 22.5: model over 54% → 25  
✅ Aaron Wiggins 3PM 2.5: model under 54% → 2  
✅ Kel'el Ware REB 9.5: model under 54% → 9  
❌ Jonathan Kuminga PTS 15.5: model under 54% → 25  
❌ Deni Avdija AST 6.5: model under 54% → 11  
❌ Bobby Portis REB 4.5: model under 54% → 7  
❌ Ace Bailey PTS 14.5: model over 54% → 8  
❌ Jaime Jaquez Jr. REB 4.5: model over 54% → 0  
✅ Bam Adebayo PRA 29.5: model under 54% → 27  
❌ Collin Gillespie AST 3.5: model under 54% → 8  
✅ Trae Young AST 8.5: model under 54% → 4  
❌ Dillon Brooks PRA 22.5: model under 54% → 33  
❌ Zach Edey PRA 18.5: model under 54% → 29  
❌ Jalen Johnson PRA 36.5: model over 53% → 6  
✅ Trae Young 3PM 2.5: model under 53% → 2  
❌ Cameron Johnson PTS 11.5: model under 53% → 13  
✅ Bilal Coulibaly 3PM 0.5: model over 53% → 1  
❌ Devin Booker 3PM 1.5: model over 53% → 1  
❌ Tyler Herro PRA 30.5: model over 53% → 22  
❌ Lauri Markkanen 3PM 2.5: model over 53% → 0  
❌ Scoot Henderson PRA 20.5: model under 53% → 24  
❌ Jonathan Kuminga AST 2.5: model over 53% → 2  
✅ Ryan Rollins PRA 22.5: model under 53% → 9  
✅ Brandin Podziemski PTS 14.5: model over 53% → 24  
❌ Anthony Davis AST 2.5: model over 53% → 2  
✅ Ryan Rollins PTS 13.5: model under 53% → 5  
❌ Zach Edey REB 7.5: model under 53% → 8  
✅ Jarrett Allen PTS 12.5: model under 53% → 4  
✅ LeBron James PTS 17.5: model under 53% → 16  
❌ Ace Bailey PRA 22.5: model over 53% → 11  
❌ Keyonte George REB 3.5: model over 53% → 2  
✅ Jaden McDaniels 3PM 1.5: model under 53% → 1  
✅ Wendell Carter Jr. PRA 21.5: model under 53% → 17  
❌ Darryn Peterson 3PM 1.5: model over 53% → 1  
❌ Yaxel Lendeborg AST 3.5: model under 53% → 9  
✅ Wendell Carter Jr. PTS 11.5: model under 53% → 6  
✅ Brayden Burries PTS 11.5: model over 52% → 14  
✅ Sam Merrill AST 1.5: model over 52% → 2  
✅ Ja Morant AST 6.5: model over 52% → 7  
✅ Dyson Daniels REB 8.5: model under 52% → 4  
❌ AJ Dybantsa AST 2.5: model over 52% → 1  
❌ Sam Merrill 3PM 1.5: model over 52% → 0  
✅ Landry Shamet 3PM 2.5: model under 52% → 1  
✅ Josh Hart AST 4.5: model under 52% → 1  
❌ Collin Gillespie PRA 16.5: model under 52% → 17  
❌ Jusuf Nurkic 3PM 0.5: model under 52% → 1  
✅ Miles Bridges AST 2.5: model under 52% → 2  
❌ Cedric Coward 3PM 2.5: model under 52% → 6  
❌ Yaxel Lendeborg 3PM 1.5: model under 52% → 3  
❌ Dillon Brooks REB 3.5: model under 52% → 4  
✅ Trae Young PRA 27.5: model under 52% → 21  
✅ Kyshawn George 3PM 2.5: model under 52% → 2  
✅ Evan Mobley PTS 13.5: model over 52% → 25  
❌ Jaime Jaquez Jr. AST 3.5: model over 52% → 3  
✅ Nickeil Alexander-Walker PRA 26.5: model over 52% → 29  
❌ Keyonte George 3PM 2.5: model over 52% → 0  
❌ Darryn Peterson PRA 24.5: model over 52% → 16  
❌ OG Anunoby PTS 16.5: model under 51% → 21  
✅ DeMar DeRozan PRA 15.5: model under 51% → 14  
❌ Dillon Brooks PTS 16.5: model under 51% → 28  
❌ Dyson Daniels PRA 25.5: model over 51% → 9  
❌ Taylor Hendricks PRA 15.5: model over 51% → 8  
❌ Desmond Bane REB 3.5: model under 51% → 4  
✅ Kyshawn George PTS 15.5: model under 51% → 12  
❌ Karl-Anthony Towns 3PM 1.5: model over 51% → 0  
❌ Jonathan Kuminga PRA 23.5: model under 51% → 33  
❌ Corey Kispert 3PM 1.5: model under 51% → 2  
❌ Ja Morant 3PM 1.5: model under 51% → 2  
✅ Jalen Suggs 3PM 1.5: model over 51% → 5  
❌ Nickeil Alexander-Walker PTS 20.5: model under 51% → 24  
✅ Cedric Coward AST 3.5: model over 51% → 7  
❌ Cedric Coward PTS 17.5: model under 51% → 25  
❌ Tristan da Silva REB 3.5: model over 51% → 3  
❌ Jonathan Kuminga REB 5.5: model under 51% → 6  
✅ VJ Edgecombe 3PM 1.5: model under 51% → 0  
❌ Karl-Anthony Towns REB 11.5: model under 51% → 15  
✅ Brandon Miller 3PM 2.5: model over 51% → 4  
❌ Desmond Bane PRA 24.5: model under 51% → 28  
✅ Josh Hart REB 6.5: model under 51% → 5  
❌ Dyson Daniels AST 5.5: model over 51% → 3  
✅ Jaden McDaniels REB 5.5: model under 51% → 4  
❌ Desmond Bane PTS 17.5: model under 51% → 20  
✅ Ryan Rollins AST 4.5: model under 51% → 2  
❌ Tyler Herro PTS 21.5: model over 50% → 17  
❌ Sidy Cissoko REB 3.5: model under 50% → 7  
❌ Jalen Suggs PRA 18.5: model under 50% → 31  
✅ Tyler Herro REB 4.5: model under 50% → 1  
❌ Jalen Johnson REB 9.5: model over 50% → 1  
❌ Grayson Allen 3PM 2.5: model over 50% → 2  
❌ Jalen Johnson PTS 21.5: model over 50% → 3  
❌ Trae Young PTS 16.5: model over 50% → 16  
✅ Zuby Ejiofor REB 3.5: model over 50% → 8  
❌ VJ Edgecombe PTS 12.5: model over 50% → 9  
✅ OG Anunoby PRA 23.5: model over 50% → 30  
✅ Brandin Podziemski AST 3.5: model over 50% → 6  
✅ AJ Dybantsa REB 6.5: model over 50% → 10  
❌ Jamal Murray 3PM 2.5: model under 50% → 5  
❌ Cam Spencer 3PM 2.5: model under 50% → 5  

### NBA game lines (tracking only)
_188 graded · the team model isn't a betting signal yet_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |      82 | 48%              |
| spread |      53 | 55%              |
| total  |      53 | 43%              |

