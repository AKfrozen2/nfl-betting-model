## NBA grading
### Projections vs. box scores (players projected 18+ min)
_Targets: over median ≈ 50%, inside 80% range ≈ 80%, inside 90% range ≈ 90% (85% at least) · avg miss: lower is better._

| stat   |   players | over_median   | inside_80   | inside_90   |   avg_miss |
|:-------|----------:|:--------------|:------------|:------------|-----------:|
| PTS    |      1409 | 44%           | 82%         | 89%         |        5   |
| REB    |      1409 | 50%           | 88%         | 95%         |        1.9 |
| AST    |      1409 | 46%           | 90%         | 96%         |        1.5 |
| 3PM    |      1409 | 47%           | 94%         | 98%         |        1   |
| PRA    |      1409 | 45%           | 82%         | 91%         |        6.3 |

### Your logged lines (model's side)
_2279 graded · 105 void (didn't play) · pushes excluded · units = 1 unit on the model's side at your multipliers_

| bucket   |   lines | model_hit   |   units |   priced |
|:---------|--------:|:------------|--------:|---------:|
| ⚪ <55%   |     817 | 52%         |  -57.31 |      816 |
| 🟡 55–60% |     652 | 53%         |  -56.14 |      650 |
| 🟢 60%+   |     810 | 59%         |  -68.32 |      764 |

#### Model alone vs. market-adjusted (50/50 mix)
_Market-adjusted = half model, half Underdog's no-vig price, as a fixed yardstick (the line bot now uses the learned mix below). NBA props stay tracking only until one of these makes money over a few weeks._

**Model alone**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   1023 | 52%   |  -69.95 | -6.8%     |
| EV > +5%  |    646 | 54%   |  -16.24 | -2.5%     |
| EV > +10% |    362 | 52%   |  -19.08 | -5.3%     |

**Market-adjusted**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |    375 | 54%   |  -12.4  | -3.3%     |
| EV > +5%  |    110 | 56%   |    4.65 | +4.2%     |
| EV > +10% |     34 | 56%   |    0.45 | +1.3%     |

#### How much the % trusts the model vs. Underdog (learned)
_Exponential weights over 2279 graded priced lines, recent lines count more; overall 85% market. Lower log loss = better forecasts._

| stat     |   lines | market   | model   | log loss model / market   |
|:---------|--------:|:---------|:--------|:--------------------------|
| assists  |     429 | 55%      | 45%     | 0.641 / 0.641             |
| points   |     348 | 69%      | 31%     | 0.695 / 0.688             |
| pra      |     512 | 86%      | 14%     | 0.703 / 0.681             |
| ra       |      27 | 59%      | 41%     | 0.603 / 0.601             |
| rebounds |     524 | 72%      | 28%     | 0.694 / 0.686             |
| steals   |      17 | 66%      | 34%     | 0.681 / 0.627             |
| stocks   |       8 | 60%      | 40%     | 0.647 / 0.638             |
| threes   |     414 | 81%      | 19%     | 0.694 / 0.682             |


**Thu Dec 10 results:** model 333–285 · 🟢 162–107 · -63.84 units
✅ Goga Bitadze AST 3.5: model under 95% → 0  
✅ P.J. Washington AST 3.5: model under 94% → 0  
✅ Noah Clowney AST 3.5: model under 93% → 1  
✅ Isaac Okoro AST 3.5: model under 91% → 2  
✅ Brook Lopez AST 3.5: model under 91% → 1  
✅ Jabari Smith Jr. AST 3.5: model under 90% → 1  
✅ Daniel Gafford AST 3.5: model under 89% → 1  
✅ Alex Sarr AST 3.5: model under 89% → 2  
✅ Ziaire Williams AST 3.5: model under 89% → 0  
✅ Landry Shamet AST 3.5: model under 88% → 1  
✅ Anfernee Simons REB 3.5: model under 88% → 3  
✅ Derik Queen AST 3.5: model under 87% → 1  
✅ Jalen Smith AST 3.5: model under 87% → 1  
❌ Matas Buzelis AST 3.5: model under 87% → 5  
✅ Kenrich Williams AST 3.5: model under 87% → 1  
✅ Goga Bitadze PRA 19.5: model under 87% → 15  
✅ Jarrett Allen AST 3.5: model under 87% → 1  
✅ Aday Mara AST 3.5: model under 86% → 2  
✅ Ivica Zubac AST 3.5: model under 85% → 1  
✅ Wendell Carter Jr. AST 3.5: model under 85% → 0  
✅ Dillon Brooks AST 3.5: model under 85% → 2  
✅ Kyshawn George PRA 34.5: model under 84% → 27  
✅ Collin Sexton REB 3.5: model under 84% → 3  
✅ Ja'Kobe Walter AST 3.5: model under 84% → 3  
❌ Aaron Nesmith AST 3.5: model under 81% → 4  
✅ Naz Reid AST 3.5: model under 80% → 2  
✅ Toumani Camara AST 3.5: model under 80% → 3  
✅ Jake LaRavia AST 3.5: model under 79% → 3  
✅ Dennis Schroder REB 3.5: model under 79% → 0  
❌ Dominick Barlow PRA 14.5: model under 79% → 19  
✅ Peyton Watson AST 3.5: model under 79% → 1  
✅ Sidy Cissoko AST 3.5: model under 77% → 3  
✅ Dominick Barlow REB 5.5: model under 77% → 5  
✅ Jaylon Tyson AST 3.5: model under 77% → 2  
✅ Cameron Johnson AST 3.5: model under 77% → 0  
❌ Aaron Gordon AST 3.5: model under 76% → 5  
❌ Kyrie Irving AST 5.5: model under 76% → 6  
✅ Ace Bailey AST 3.5: model under 76% → 1  
✅ Joel Embiid PRA 44.5: model under 75% → 24  
✅ Marcus Smart 3PM 1.5: model under 75% → 0  
✅ Kevin Huerter AST 2.5: model over 74% → 3  
✅ Brayden Burries AST 1.5: model over 73% → 2  
✅ Dejounte Murray 3PM 0.5: model over 73% → 1  
❌ Donovan Clingan 3PM 0.5: model over 73% → 0  
❌ Coby White PRA 26.5: model under 72% → 35  
❌ Brandon Ingram PRA 29.5: model under 72% → 30  
✅ Kevin Huerter PRA 16.5: model over 72% → 19  
❌ Walker Kessler AST 3.5: model under 72% → 4  
✅ Bilal Coulibaly REB 3.5: model under 72% → 2  
❌ Coby White PTS 19.5: model under 71% → 21  
❌ Klay Thompson REB 2.5: model under 71% → 4  
✅ Kentavious Caldwell-Pope 3PM 0.5: model over 71% → 1  
❌ Ivica Zubac PRA 25.5: model under 71% → 28  
❌ Ivica Zubac REB 10.5: model under 71% → 13  
✅ Jalen Brunson PTS 27.5: model under 70% → 22  
✅ Pascal Siakam REB 6.5: model under 70% → 6  
❌ Tre Johnson 3PM 1.5: model under 70% → 3  
✅ Brandon Ingram REB 5.5: model under 70% → 4  
✅ Ace Bailey PTS 12.5: model over 70% → 14  
✅ Jusuf Nurkic PRA 20.5: model over 70% → 25  
✅ Jalen Brunson PRA 36.5: model under 70% → 28  
✅ Robert Williams III REB 5.5: model over 69% → 10  
❌ Coby White REB 3.5: model under 69% → 5  
❌ Dejounte Murray PRA 19.5: model over 69% → 16  
✅ Ausar Thompson REB 7.5: model over 69% → 11  
✅ Duncan Robinson PRA 17.5: model over 69% → 19  
✅ Stephen Curry PRA 32.5: model under 69% → 30  
✅ Daniss Jenkins AST 4.5: model over 68% → 6  
❌ Kel'el Ware 3PM 1.5: model under 68% → 3  
❌ Yaxel Lendeborg PRA 30.5: model under 68% → 42  
✅ Kel'el Ware REB 10.5: model under 68% → 10  
✅ Kyrie Irving PRA 30.5: model under 68% → 28  
✅ Caleb Martin AST 2.5: model under 68% → 2  
✅ Giannis Antetokounmpo REB 12.5: model under 68% → 4  
❌ Aaron Nesmith REB 4.5: model under 68% → 6  
✅ Aaron Gordon 3PM 1.5: model under 68% → 0  
✅ Grayson Allen REB 3.5: model under 68% → 2  
✅ Scottie Barnes 3PM 1.5: model under 68% → 0  
❌ Mikel Brown Jr. PRA 22.5: model under 68% → 35  
✅ Josh Hart REB 7.5: model under 67% → 2  
❌ Shai Gilgeous-Alexander REB 4.5: model under 67% → 9  
❌ Karl-Anthony Towns PRA 36.5: model under 67% → 49  
❌ Kyshawn George REB 5.5: model under 67% → 8  
❌ Andrew Nembhard AST 5.5: model over 67% → 4  
✅ Jusuf Nurkic REB 7.5: model over 67% → 11  
❌ Dennis Schroder AST 2.5: model over 67% → 2  
❌ Daniss Jenkins REB 3.5: model over 67% → 1  
✅ Stephen Curry PTS 24.5: model under 67% → 23  
✅ Deni Avdija 3PM 1.5: model over 67% → 3  
❌ Cooper Flagg PRA 38.5: model under 66% → 43  
❌ Donovan Clingan PRA 25.5: model over 66% → 19  
✅ Brayden Burries 3PM 0.5: model over 66% → 1  
✅ Kyrie Irving PTS 21.5: model under 66% → 18  
❌ Ace Bailey PRA 20.5: model over 66% → 17  
✅ Ajay Mitchell 3PM 1.5: model under 66% → 1  
❌ Jake LaRavia 3PM 0.5: model over 66% → 0  
❌ Mikel Brown Jr. PTS 15.5: model under 66% → 29  
✅ Zaccharie Risacher PRA 14.5: model under 66% → 5  
❌ Mikel Brown Jr. AST 4.5: model under 66% → 5  
✅ Jalen Green PRA 19.5: model over 66% → 20  
✅ Kel'el Ware PRA 25.5: model under 66% → 20  
✅ Stephen Curry REB 3.5: model under 66% → 1  
❌ Fred VanVleet AST 5.5: model under 66% → 6  
✅ Kevin Durant REB 5.5: model under 66% → 3  
✅ AJ Dybantsa AST 3.5: model under 66% → 2  
✅ Jaden McDaniels PRA 29.5: model under 66% → 19  
❌ Karl-Anthony Towns PTS 20.5: model under 66% → 33  
❌ Ja Morant PRA 28.5: model over 65% → 15  
✅ Noah Clowney REB 4.5: model under 65% → 3  
✅ Cooper Flagg PTS 25.5: model under 65% → 25  
✅ Franz Wagner PRA 40.5: model under 65% → 33  
✅ Keyonte George PRA 29.5: model over 65% → 43  
✅ AJ Dybantsa PTS 18.5: model under 65% → 16  
✅ Jaden McDaniels REB 6.5: model under 65% → 5  
✅ Keyonte George AST 5.5: model over 65% → 13  
✅ Duncan Robinson 3PM 2.5: model over 65% → 3  
❌ Mikal Bridges PRA 18.5: model under 65% → 26  
❌ Alex Sarr 3PM 0.5: model over 65% → 0  
✅ Walker Kessler PRA 26.5: model over 65% → 28  
❌ Yaxel Lendeborg REB 7.5: model under 65% → 9  
❌ Jalen Smith REB 7.5: model under 65% → 9  
✅ Terrence Shannon Jr. REB 3.5: model under 65% → 0  
✅ Brayden Burries PRA 16.5: model over 65% → 23  
✅ AJ Dybantsa 3PM 1.5: model under 65% → 0  
❌ Scoot Henderson 3PM 1.5: model over 65% → 1  
❌ Isaiah Hartenstein REB 11.5: model under 65% → 12  
✅ Jaime Jaquez Jr. AST 2.5: model over 65% → 5  
✅ Pelle Larsson REB 3.5: model under 65% → 1  
✅ Keyonte George PTS 19.5: model over 64% → 26  
❌ Derrick Jones Jr. 3PM 0.5: model over 64% → 0  
❌ Stephen Curry AST 4.5: model under 64% → 6  
✅ Marcus Smart PRA 11.5: model under 64% → 9  
❌ Goga Bitadze REB 6.5: model under 64% → 9  
✅ Ace Bailey 3PM 1.5: model over 64% → 2  
❌ Mikal Bridges REB 3.5: model under 64% → 4  
✅ Daniss Jenkins PRA 24.5: model over 64% → 27  
❌ Ajay Mitchell PTS 17.5: model under 64% → 25  
❌ Ajay Mitchell PRA 25.5: model under 64% → 32  
❌ Julius Randle PRA 34.5: model under 64% → 42  
✅ Jabari Smith Jr. REB 6.5: model under 64% → 5  
✅ Jalen Brunson AST 6.5: model under 64% → 5  
✅ Zaccharie Risacher REB 4.5: model under 64% → 1  
❌ Matisse Thybulle PRA 14.5: model under 64% → 18  
✅ Anthony Davis PTS 25.5: model under 64% → 15  
✅ Matas Buzelis REB 5.5: model under 64% → 2  
❌ Kelly Oubre Jr. REB 4.5: model under 64% → 7  
❌ Grant Williams 3PM 1.5: model under 64% → 3  
❌ Yaxel Lendeborg PTS 18.5: model under 64% → 25  
❌ Michael Porter Jr. REB 7.5: model under 64% → 13  
❌ Bam Adebayo REB 9.5: model under 64% → 11  
✅ Daniss Jenkins 3PM 1.5: model over 64% → 4  
✅ Scottie Barnes AST 5.5: model over 64% → 11  
✅ Grant Williams REB 3.5: model under 64% → 0  
✅ Darryn Peterson AST 3.5: model over 64% → 5  
❌ Landry Shamet PRA 15.5: model under 64% → 23  
✅ Kevin Huerter REB 3.5: model over 63% → 7  
✅ Jamal Murray REB 4.5: model under 63% → 2  
✅ Kenrich Williams REB 3.5: model over 63% → 5  
❌ Keon Ellis 3PM 0.5: model over 63% → 0  
❌ Ja Morant PTS 18.5: model over 63% → 12  
✅ Franz Wagner PTS 26.5: model under 63% → 21  
✅ Derik Queen REB 5.5: model under 63% → 5  
✅ Matas Buzelis 3PM 2.5: model under 63% → 2  
✅ Josh Hart PRA 21.5: model under 63% → 18  
✅ Giannis Antetokounmpo 3PM 0.5: model under 63% → 0  
❌ Keegan Murray PRA 19.5: model under 63% → 26  
✅ Pascal Siakam PTS 22.5: model under 63% → 20  
❌ Derik Queen PRA 16.5: model under 63% → 20  
❌ Bam Adebayo 3PM 1.5: model under 63% → 3  
✅ Ajay Mitchell AST 4.5: model under 63% → 4  
✅ Brandon Miller PRA 25.5: model under 63% → 19  
❌ Aday Mara REB 8.5: model under 63% → 12  
✅ Joel Embiid REB 9.5: model under 63% → 8  
❌ Jaime Jaquez Jr. 3PM 1.5: model under 63% → 2  
✅ Pascal Siakam PRA 31.5: model under 63% → 29  
❌ Sam Merrill 3PM 1.5: model over 63% → 0  
✅ Brandon Miller PTS 18.5: model under 63% → 11  
✅ Caleb Martin REB 3.5: model under 63% → 3  
✅ AJ Dybantsa PRA 28.5: model under 63% → 28  
❌ Ja Morant AST 6.5: model over 62% → 0  
✅ Kel'el Ware PTS 13.5: model under 62% → 9  
✅ Terrence Shannon Jr. AST 3.5: model under 62% → 2  
❌ Pelle Larsson 3PM 0.5: model over 62% → 0  
✅ Jeremiah Fears 3PM 1.5: model under 62% → 0  
❌ Moussa Diabate AST 2.5: model under 62% → 3  
✅ Klay Thompson PTS 14.5: model under 62% → 12  
❌ Toumani Camara REB 4.5: model over 62% → 4  
✅ Dillon Brooks 3PM 1.5: model over 62% → 5  
❌ Darryn Peterson PTS 15.5: model over 62% → 6  
❌ Ayo Dosunmu REB 4.5: model under 62% → 5  
❌ Brandon Ingram 3PM 1.5: model under 62% → 2  
✅ Duncan Robinson PTS 13.5: model over 62% → 15  
❌ Rudy Gobert REB 10.5: model under 62% → 13  
✅ Collin Sexton 3PM 1.5: model under 62% → 1  
✅ Franz Wagner 3PM 1.5: model under 62% → 0  
✅ Toumani Camara PRA 19.5: model over 62% → 24  
✅ Tyrese Maxey 3PM 2.5: model under 62% → 0  
❌ Dejounte Murray REB 3.5: model over 62% → 2  
✅ P.J. Washington PRA 21.5: model under 62% → 20  
✅ Giannis Antetokounmpo PRA 45.5: model under 62% → 32  
❌ Darius Acuff Jr. PRA 34.5: model under 62% → 44  
❌ Norman Powell 3PM 1.5: model over 62% → 1  
✅ Day'Ron Sharpe PRA 24.5: model under 62% → 18  
✅ Devin Booker 3PM 2.5: model under 62% → 1  
❌ Jalen Green PTS 13.5: model over 62% → 12  
✅ Fred VanVleet PRA 20.5: model under 62% → 17  
❌ Kelly Oubre Jr. 3PM 1.5: model under 62% → 2  
✅ Karl-Anthony Towns REB 11.5: model under 62% → 10  
❌ John Collins REB 5.5: model over 62% → 4  
✅ Christian Braun 3PM 1.5: model under 62% → 1  
✅ Cooper Flagg 3PM 1.5: model under 62% → 0  
❌ Bones Hyland PRA 22.5: model under 62% → 25  
❌ Julius Randle PTS 22.5: model under 62% → 32  
✅ Bam Adebayo PTS 20.5: model under 62% → 20  
✅ Terrence Shannon Jr. PRA 22.5: model under 62% → 15  
❌ Anthony Davis REB 11.5: model under 61% → 14  
✅ Isaac Okoro 3PM 0.5: model over 61% → 1  
❌ Darius Garland 3PM 2.5: model under 61% → 3  
❌ Ryan Rollins 3PM 1.5: model over 61% → 0  
❌ Darius Acuff Jr. PTS 24.5: model under 61% → 29  
❌ Donovan Clingan REB 11.5: model over 61% → 10  
❌ Dennis Schroder PRA 11.5: model over 61% → 3  
❌ Coby White 3PM 2.5: model under 61% → 4  
❌ Josh Giddey 3PM 1.5: model under 61% → 3  
✅ Giannis Antetokounmpo PTS 28.5: model under 61% → 21  
✅ Amen Thompson PTS 16.5: model under 61% → 12  
❌ Naz Reid PTS 16.5: model under 61% → 22  
✅ Tyrese Haliburton PTS 16.5: model under 61% → 14  
❌ Zion Williamson AST 3.5: model under 61% → 6  
❌ Alperen Sengun PRA 36.5: model under 61% → 42  
✅ Shai Gilgeous-Alexander PTS 30.5: model under 61% → 25  
❌ Bones Hyland PTS 15.5: model under 61% → 21  
✅ Mikal Bridges 3PM 1.5: model under 61% → 1  
❌ Keegan Murray 3PM 1.5: model under 61% → 2  
✅ Moussa Diabate REB 9.5: model under 61% → 9  
❌ Dejounte Murray AST 4.5: model over 61% → 2  
❌ Darius Acuff Jr. REB 3.5: model under 61% → 8  
✅ Zaccharie Risacher 3PM 0.5: model over 61% → 1  
❌ Nikola Jokic 3PM 1.5: model under 61% → 2  
✅ Nikola Jokic PRA 46.5: model under 61% → 29  
✅ Shai Gilgeous-Alexander PRA 40.5: model under 61% → 36  
❌ Alperen Sengun AST 6.5: model under 61% → 11  
❌ Josh Giddey REB 6.5: model under 61% → 8  
✅ Kyshawn George AST 4.5: model under 60% → 2  
✅ P.J. Washington REB 6.5: model under 60% → 5  
❌ Jalen Smith PRA 21.5: model under 60% → 24  
❌ Aday Mara PRA 21.5: model under 60% → 24  
❌ Amen Thompson REB 6.5: model under 60% → 8  
✅ Jaylon Tyson PRA 13.5: model over 60% → 15  
✅ Anthony Davis PRA 38.5: model under 60% → 36  
✅ Quentin Grimes 3PM 1.5: model over 60% → 2  
✅ Brayden Burries REB 4.5: model over 60% → 8  
❌ Collin Sexton PRA 18.5: model under 60% → 21  
❌ Julian Strawther 3PM 1.5: model under 60% → 3  
✅ Walker Kessler REB 11.5: model over 60% → 12  
❌ Jalen Suggs REB 4.5: model under 60% → 6  
✅ Amen Thompson PRA 26.5: model under 60% → 21  
✅ Toumani Camara PTS 12.5: model over 60% → 17  
✅ Davion Mitchell PRA 25.5: model under 60% → 15  
❌ Isaiah Hartenstein PRA 23.5: model under 60% → 24  
✅ Davion Mitchell AST 8.5: model under 60% → 5  
✅ Christian Braun PRA 19.5: model under 60% → 18  
✅ Christian Braun PTS 12.5: model under 60% → 10  
✅ Jared McCain 3PM 2.5: model under 60% → 2  
❌ Rudy Gobert PRA 22.5: model under 60% → 25  
❌ Mikal Bridges PTS 11.5: model under 60% → 20  
✅ Yves Missi REB 5.5: model under 60% → 5  
✅ Bones Hyland AST 4.5: model under 60% → 1  
❌ Desmond Bane 3PM 3.5: model under 60% → 5  
❌ Naz Reid PRA 26.5: model under 60% → 32  
✅ Scottie Barnes PTS 27.5: model under 60% → 27  
✅ Jalen Green AST 2.5: model over 60% → 4  
✅ Toumani Camara 3PM 2.5: model over 60% → 4  
✅ Jeremiah Fears REB 4.5: model under 60% → 2  
❌ Anfernee Simons 3PM 1.5: model over 60% → 0  
✅ Jaden McDaniels PTS 18.5: model under 60% → 7  
❌ Darryn Peterson PRA 24.5: model over 60% → 16  
✅ Tyrese Haliburton 3PM 2.5: model under 60% → 2  
❌ Collin Sexton PTS 13.5: model under 60% → 16  
❌ Day'Ron Sharpe REB 8.5: model under 60% → 13  
❌ Wendell Carter Jr. REB 8.5: model under 60% → 11  
✅ Ryan Rollins REB 4.5: model under 60% → 1  
❌ Joel Embiid 3PM 0.5: model over 60% → 0  
✅ Jalen Brunson 3PM 2.5: model under 59% → 1  
❌ Franz Wagner AST 6.5: model under 59% → 7  
✅ Jeremiah Fears AST 5.5: model under 59% → 2  
❌ AJ Dybantsa REB 7.5: model under 59% → 10  
✅ Cameron Johnson REB 3.5: model under 59% → 1  
❌ Jalen Smith PTS 12.5: model under 59% → 14  
✅ Miles Bridges REB 6.5: model under 59% → 3  
❌ Darius Garland AST 6.5: model under 59% → 7  
✅ Naz Reid 3PM 1.5: model over 59% → 4  
✅ Pelle Larsson PRA 17.5: model under 59% → 12  
✅ Donovan Mitchell AST 5.5: model under 59% → 3  
❌ Tyrese Maxey AST 4.5: model over 59% → 4  
✅ Jalen Green 3PM 1.5: model over 59% → 2  
❌ Zion Williamson PRA 31.5: model under 59% → 42  
✅ Aaron Gordon PRA 19.5: model under 59% → 10  
✅ Fred VanVleet 3PM 2.5: model under 59% → 2  
❌ Darryn Peterson 3PM 1.5: model over 59% → 0  
✅ Brook Lopez 3PM 1.5: model under 59% → 0  
❌ Domantas Sabonis REB 11.5: model under 59% → 13  
❌ Brandon Ingram AST 3.5: model under 59% → 8  
❌ Immanuel Quickley AST 7.5: model under 59% → 11  
❌ Darius Garland PRA 26.5: model under 59% → 30  
✅ Christian Braun REB 4.5: model under 59% → 4  
❌ Rui Hachimura REB 4.5: model under 59% → 11  
❌ Rudy Gobert AST 1.5: model over 59% → 1  
✅ Anthony Black 3PM 1.5: model under 59% → 1  
✅ Obi Toppin 3PM 1.5: model under 59% → 1  
❌ Mikel Brown Jr. 3PM 2.5: model under 59% → 5  
❌ Landry Shamet 3PM 2.5: model under 59% → 4  
✅ Julius Randle REB 6.5: model under 59% → 6  
✅ Nikola Jokic PTS 24.5: model under 58% → 18  
✅ Matas Buzelis PRA 22.5: model under 58% → 17  
❌ VJ Edgecombe AST 3.5: model over 58% → 3  
✅ Jamal Murray PRA 33.5: model under 58% → 26  
❌ Jakob Poeltl REB 8.5: model under 58% → 9  
❌ Josh Hart AST 4.5: model under 58% → 5  
❌ Tari Eason REB 4.5: model under 58% → 6  
✅ Terrence Shannon Jr. PTS 15.5: model under 58% → 13  
✅ Ayo Dosunmu AST 4.5: model under 58% → 2  
❌ Alperen Sengun PTS 20.5: model under 58% → 21  
❌ Austin Reaves PRA 39.5: model under 58% → 44  
❌ Jared McCain PTS 14.5: model under 58% → 20  
❌ Marcus Smart AST 2.5: model under 58% → 3  
✅ Tre Jones AST 4.5: model under 58% → 1  
❌ Austin Reaves PTS 28.5: model under 58% → 34  
❌ Pelle Larsson AST 2.5: model over 58% → 1  
❌ Cooper Flagg REB 6.5: model under 58% → 8  
✅ Ausar Thompson PRA 26.5: model over 58% → 30  
✅ Domantas Sabonis PRA 30.5: model under 58% → 19  
❌ Daniel Gafford REB 6.5: model under 58% → 9  
✅ Desmond Bane PTS 19.5: model under 58% → 19  
❌ Brandon Ingram PTS 17.5: model under 58% → 18  
✅ Pascal Siakam AST 3.5: model under 58% → 3  
✅ Saddiq Bey 3PM 1.5: model over 58% → 3  
✅ Sidy Cissoko PRA 13.5: model over 58% → 19  
❌ Ziaire Williams 3PM 1.5: model over 58% → 1  
❌ Alex Caruso REB 3.5: model under 58% → 4  
✅ Bones Hyland 3PM 2.5: model over 58% → 6  
❌ Saddiq Bey PRA 19.5: model over 58% → 18  
✅ Jabari Smith Jr. 3PM 1.5: model over 58% → 5  
✅ Michael Porter Jr. AST 2.5: model under 58% → 2  
❌ Yaxel Lendeborg AST 3.5: model under 58% → 8  
✅ Kyrie Irving 3PM 2.5: model under 58% → 0  
❌ Trey Murphy III AST 2.5: model over 58% → 2  
✅ Matas Buzelis PTS 15.5: model under 57% → 10  
❌ Ayo Dosunmu PRA 27.5: model under 57% → 28  
✅ Anthony Black REB 3.5: model over 57% → 4  
❌ Kevin Durant PTS 20.5: model under 57% → 33  
✅ Julius Randle AST 4.5: model under 57% → 4  
❌ Klay Thompson 3PM 3.5: model under 57% → 4  
✅ Keyonte George REB 3.5: model over 57% → 4  
❌ Charles Bassey REB 6.5: model under 57% → 9  
✅ Franz Wagner REB 6.5: model under 57% → 5  
❌ Aaron Nesmith PRA 18.5: model under 57% → 20  
✅ Nikola Jokic AST 9.5: model under 57% → 7  
❌ Kevin Durant PRA 29.5: model under 57% → 44  
❌ Naz Reid REB 7.5: model under 57% → 8  
❌ Kyshawn George PTS 16.5: model under 57% → 17  
❌ Isaiah Joe REB 3.5: model under 57% → 5  
✅ Desmond Bane AST 3.5: model under 57% → 2  
❌ Brandin Podziemski 3PM 2.5: model under 57% → 3  
❌ Davion Mitchell 3PM 1.5: model over 57% → 1  
❌ Jabari Smith Jr. PRA 21.5: model under 57% → 23  
✅ Giannis Antetokounmpo AST 4.5: model over 57% → 7  
✅ Julius Randle 3PM 1.5: model under 57% → 1  
✅ Josh Hart 3PM 1.5: model under 57% → 1  
❌ Darius Acuff Jr. AST 6.5: model under 56% → 7  
✅ Isaiah Hartenstein AST 3.5: model under 56% → 2  
✅ Joel Embiid PTS 23.5: model under 56% → 14  
❌ Daniel Gafford PRA 18.5: model under 56% → 32  
✅ Desmond Bane PRA 26.5: model under 56% → 23  
❌ Sidy Cissoko REB 3.5: model over 56% → 2  
✅ Nikola Jokic REB 11.5: model under 56% → 4  
❌ Nic Claxton REB 4.5: model under 56% → 6  
❌ Quentin Grimes PRA 22.5: model under 56% → 29  
❌ Michael Porter Jr. PRA 31.5: model under 56% → 36  
❌ Jaden McDaniels AST 3.5: model under 56% → 7  
✅ Jakob Poeltl AST 2.5: model under 56% → 0  
❌ Coby White AST 3.5: model under 56% → 9  
❌ Saddiq Bey REB 4.5: model under 56% → 5  
✅ Michael Porter Jr. 3PM 3.5: model under 56% → 3  
❌ Isaiah Joe AST 2.5: model under 56% → 8  
❌ Donovan Mitchell REB 4.5: model under 56% → 5  
✅ Alex Caruso PRA 16.5: model under 56% → 11  
❌ Danny Wolf REB 5.5: model under 56% → 12  
❌ Jaylon Tyson 3PM 1.5: model under 56% → 2  
✅ Ja'Kobe Walter 3PM 2.5: model under 56% → 1  
❌ Scottie Barnes PRA 40.5: model under 56% → 44  
❌ Bones Hyland REB 2.5: model under 56% → 3  
❌ Trey Murphy III PRA 25.5: model under 56% → 29  
✅ Quentin Grimes REB 3.5: model under 56% → 2  
❌ Precious Achiuwa REB 5.5: model under 56% → 7  
✅ Jalen Suggs PRA 20.5: model under 56% → 12  
❌ Trae Young 3PM 2.5: model under 56% → 5  
❌ Jaylon Tyson REB 3.5: model over 56% → 3  
❌ Devin Booker AST 5.5: model under 56% → 7  
✅ Ryan Rollins PRA 23.5: model under 56% → 7  
✅ Cameron Johnson 3PM 1.5: model over 56% → 3  
✅ Caleb Martin 3PM 0.5: model over 56% → 1  
✅ Keyonte George 3PM 2.5: model over 56% → 4  
❌ Darius Acuff Jr. 3PM 2.5: model under 56% → 4  
✅ Jaime Jaquez Jr. PTS 12.5: model over 56% → 20  
✅ Kyle Kuzma AST 2.5: model under 56% → 2  
✅ Cameron Johnson PRA 17.5: model under 56% → 14  
✅ Rui Hachimura 3PM 1.5: model over 56% → 3  
❌ Ja Morant 3PM 1.5: model over 56% → 0  
❌ Brandin Podziemski PTS 15.5: model under 56% → 23  
✅ John Collins PRA 21.5: model over 56% → 23  
✅ Peyton Watson REB 4.5: model under 56% → 4  
✅ Tyrese Haliburton PRA 26.5: model under 56% → 24  
✅ Ajay Mitchell REB 3.5: model under 56% → 3  
❌ Tyler Herro REB 4.5: model under 55% → 5  
✅ Anthony Black AST 3.5: model over 55% → 6  
❌ Sidy Cissoko 3PM 1.5: model under 55% → 4  
✅ Joel Embiid AST 4.5: model under 55% → 2  
✅ Collin Gillespie 3PM 2.5: model under 55% → 1  
❌ Wendell Carter Jr. 3PM 0.5: model over 55% → 0  
✅ Ayo Dosunmu 3PM 2.5: model under 55% → 1  
✅ LeBron James 3PM 1.5: model under 55% → 1  
❌ Christian Braun AST 2.5: model under 55% → 4  
✅ Aaron Gordon PTS 11.5: model under 55% → 2  
❌ Jonathan Kuminga AST 2.5: model over 55% → 2  
❌ Tyler Herro PRA 30.5: model under 55% → 37  
✅ Domantas Sabonis AST 4.5: model under 55% → 1  
❌ Darius Garland PTS 17.5: model under 55% → 22  
❌ Zion Williamson PTS 21.5: model under 55% → 31  
❌ Ayo Dosunmu PTS 18.5: model under 55% → 21  
❌ Trey Murphy III REB 4.5: model under 55% → 5  
❌ Tyrese Haliburton AST 7.5: model under 55% → 8  
✅ Miles Bridges PTS 13.5: model under 55% → 11  
❌ Oso Ighodaro REB 4.5: model over 55% → 4  
✅ Austin Reaves AST 5.5: model over 55% → 7  
✅ Ausar Thompson AST 5.5: model over 55% → 7  
✅ Tyrese Haliburton REB 3.5: model under 55% → 2  
✅ Davion Mitchell PTS 13.5: model under 55% → 7  
❌ P.J. Washington PTS 12.5: model under 55% → 15  
❌ Scoot Henderson PRA 21.5: model over 55% → 15  
❌ Alperen Sengun REB 8.5: model under 55% → 10  
❌ Trae Young AST 8.5: model under 55% → 12  
✅ Jonathan Kuminga PTS 16.5: model under 55% → 9  
✅ Jalen Smith 3PM 1.5: model over 55% → 3  
❌ Deni Avdija AST 6.5: model over 55% → 4  
❌ Jusuf Nurkic AST 5.5: model under 55% → 6  
❌ Egor Demin 3PM 1.5: model over 55% → 0  
✅ Peyton Watson 3PM 1.5: model under 55% → 0  
❌ Trey Murphy III PTS 17.5: model under 55% → 22  
✅ Shai Gilgeous-Alexander 3PM 1.5: model over 55% → 3  
❌ Darryn Peterson REB 4.5: model under 54% → 5  
❌ Karl-Anthony Towns 3PM 1.5: model under 54% → 3  
✅ Zion Williamson REB 5.5: model under 54% → 5  
✅ Jonathan Kuminga PRA 25.5: model under 54% → 15  
✅ Devin Booker PRA 32.5: model under 54% → 29  
❌ Davion Mitchell REB 2.5: model under 54% → 3  
❌ Kyle Kuzma PRA 18.5: model over 54% → 14  
❌ Jared McCain PRA 18.5: model under 54% → 22  
❌ Jake LaRavia PRA 14.5: model over 54% → 9  
✅ Miles Bridges PRA 22.5: model under 54% → 16  
❌ Egor Demin AST 2.5: model over 54% → 2  
❌ VJ Edgecombe PRA 22.5: model over 54% → 13  
✅ Grayson Allen AST 2.5: model over 54% → 3  
❌ Moussa Diabate PRA 19.5: model under 54% → 27  
❌ Jamal Murray AST 5.5: model under 54% → 7  
❌ Noah Clowney 3PM 1.5: model under 54% → 2  
❌ Pascal Siakam 3PM 1.5: model under 54% → 4  
❌ Tyrese Maxey REB 3.5: model under 54% → 4  
❌ LeBron James REB 6.5: model under 54% → 8  
✅ Jaime Jaquez Jr. PRA 20.5: model over 54% → 32  
❌ Ziaire Williams REB 2.5: model over 54% → 2  
❌ Fred VanVleet REB 2.5: model under 54% → 3  
✅ Kyle Kuzma REB 4.5: model under 54% → 2  
❌ Tristan da Silva REB 3.5: model over 54% → 1  
❌ Rui Hachimura PTS 12.5: model under 54% → 16  
✅ Deni Avdija PTS 24.5: model over 54% → 27  
❌ Kyshawn George 3PM 2.5: model under 54% → 3  
✅ Aday Mara PTS 10.5: model under 54% → 10  
✅ LeBron James AST 6.5: model under 54% → 4  
❌ Jarrett Allen PRA 23.5: model over 54% → 12  
✅ Collin Gillespie PRA 17.5: model under 54% → 6  
❌ Brandin Podziemski PRA 23.5: model under 54% → 37  
❌ Alex Caruso 3PM 1.5: model over 54% → 1  
✅ Tyrese Maxey PTS 22.5: model under 54% → 19  
❌ Jabari Smith Jr. PTS 13.5: model under 54% → 17  
❌ Shai Gilgeous-Alexander AST 5.5: model over 54% → 2  
✅ Jamal Murray PTS 22.5: model under 54% → 17  
❌ LeBron James PTS 17.5: model over 53% → 12  
✅ Jeremiah Fears PRA 25.5: model under 53% → 8  
✅ De'Andre Hunter REB 4.5: model under 53% → 4  
✅ Brook Lopez REB 4.5: model under 53% → 2  
❌ Dennis Schroder 3PM 0.5: model over 53% → 0  
✅ Andrew Nembhard PTS 13.5: model under 53% → 4  
❌ Quentin Grimes PTS 14.5: model under 53% → 24  
✅ Devin Booker PTS 23.5: model under 53% → 19  
✅ Grayson Allen PTS 11.5: model over 53% → 15  
❌ Peyton Watson PRA 18.5: model over 53% → 7  
✅ Tristan da Silva 3PM 2.5: model under 53% → 1  
❌ Jalen Suggs 3PM 1.5: model over 53% → 1  
✅ Michael Porter Jr. PTS 21.5: model under 53% → 21  
❌ Tyler Herro AST 4.5: model under 53% → 7  
✅ Deni Avdija PRA 39.5: model over 53% → 40  
❌ Brandin Podziemski REB 4.5: model under 53% → 7  
❌ Max Strus 3PM 1.5: model over 53% → 1  
✅ Grayson Allen 3PM 2.5: model under 53% → 2  
❌ Trae Young PRA 27.5: model under 53% → 43  
✅ Collin Sexton AST 2.5: model under 53% → 2  
✅ Max Strus REB 3.5: model over 53% → 4  
❌ Ja'Kobe Walter PRA 16.5: model over 53% → 11  
❌ Cooper Flagg AST 5.5: model under 53% → 10  
❌ Miles Bridges AST 2.5: model over 53% → 2  
✅ Obi Toppin REB 3.5: model over 52% → 5  
✅ Isaiah Joe 3PM 3.5: model under 52% → 2  
❌ Jamal Murray 3PM 2.5: model over 52% → 1  
❌ James Harden REB 4.5: model under 52% → 5  
❌ Jaime Jaquez Jr. REB 4.5: model under 52% → 7  
❌ Bam Adebayo AST 3.5: model under 52% → 6  
✅ Kenrich Williams 3PM 1.5: model over 52% → 2  
✅ Austin Reaves REB 4.5: model under 52% → 3  
✅ Aaron Nesmith 3PM 1.5: model over 52% → 2  
✅ Norman Powell PTS 17.5: model under 52% → 14  
❌ Isaiah Joe PRA 22.5: model under 52% → 25  
✅ Brandon Miller REB 3.5: model over 52% → 5  
✅ Max Strus AST 2.5: model under 52% → 1  
❌ Matisse Thybulle 3PM 1.5: model over 52% → 1  
❌ LeBron James PRA 30.5: model over 52% → 24  
❌ Kevin Huerter 3PM 1.5: model over 52% → 1  
❌ Brandin Podziemski AST 3.5: model under 52% → 7  
❌ Kyrie Irving REB 3.5: model under 52% → 4  
✅ De'Andre Hunter PRA 20.5: model over 52% → 30  
✅ Isaiah Joe PTS 16.5: model under 52% → 12  
✅ Max Strus PRA 14.5: model under 52% → 10  
❌ Trey Murphy III 3PM 2.5: model under 52% → 5  
✅ Ryan Rollins AST 4.5: model under 52% → 2  
✅ Kyle Kuzma 3PM 1.5: model under 52% → 1  
❌ Jakob Poeltl PRA 21.5: model over 52% → 19  
✅ Immanuel Quickley 3PM 2.5: model over 52% → 3  
✅ Deni Avdija REB 7.5: model over 52% → 9  
❌ Josh Giddey PRA 24.5: model under 52% → 30  
❌ Tre Jones PRA 17.5: model under 52% → 21  
❌ Wendell Carter Jr. PTS 11.5: model under 52% → 18  
✅ Donovan Mitchell PTS 25.5: model under 52% → 20  
✅ Dillon Brooks REB 3.5: model under 52% → 3  
✅ Danny Wolf 3PM 1.5: model over 52% → 6  
✅ Alex Sarr REB 5.5: model under 52% → 5  
✅ Reed Sheppard 3PM 1.5: model over 52% → 4  
❌ De'Andre Hunter PTS 14.5: model under 52% → 25  
❌ Wendell Carter Jr. PRA 21.5: model under 52% → 29  
✅ Yaxel Lendeborg 3PM 1.5: model under 51% → 0  
✅ Terrence Shannon Jr. 3PM 1.5: model over 51% → 3  
❌ Dillon Brooks PRA 21.5: model under 51% → 38  
❌ Stephen Curry 3PM 3.5: model under 51% → 6  
❌ Immanuel Quickley PTS 16.5: model over 51% → 16  
✅ Bam Adebayo PRA 29.5: model over 51% → 37  
❌ Brandon Miller 3PM 2.5: model under 51% → 3  
❌ Scottie Barnes REB 6.5: model over 51% → 6  
❌ Austin Reaves 3PM 2.5: model over 51% → 0  
✅ Andrew Nembhard PRA 22.5: model under 51% → 12  
✅ Immanuel Quickley REB 3.5: model over 51% → 7  
❌ Tyler Herro PTS 20.5: model under 51% → 25  
✅ Amen Thompson AST 3.5: model under 51% → 1  
✅ Jarrett Allen REB 8.5: model under 51% → 4  
❌ Mikal Bridges AST 2.5: model over 51% → 2  
✅ John Collins PTS 14.5: model over 51% → 18  
✅ Scoot Henderson AST 3.5: model under 51% → 3  
✅ Aaron Gordon REB 4.5: model under 51% → 3  
❌ Anthony Black PRA 20.5: model over 51% → 15  
✅ Grayson Allen PRA 17.5: model over 51% → 20  
❌ Jake LaRavia REB 4.5: model over 51% → 4  
✅ Collin Gillespie REB 3.5: model under 51% → 0  
✅ Jonathan Kuminga 3PM 1.5: model under 51% → 1  
❌ Andrew Nembhard 3PM 1.5: model over 51% → 0  
❌ Jalen Suggs AST 4.5: model over 51% → 3  
❌ James Harden 3PM 2.5: model over 51% → 2  
✅ De'Andre Hunter 3PM 1.5: model over 51% → 3  
❌ James Harden PRA 29.5: model over 51% → 29  
✅ James Harden AST 6.5: model under 51% → 4  
❌ Desmond Bane REB 3.5: model over 51% → 2  
❌ Danny Wolf PRA 17.5: model under 51% → 38  
✅ Kevin Durant AST 3.5: model over 51% → 8  
✅ Brook Lopez PRA 16.5: model under 51% → 10  
✅ Miles Bridges 3PM 1.5: model under 51% → 1  
✅ Jalen Brunson REB 2.5: model under 51% → 1  
✅ Donovan Clingan AST 2.5: model over 51% → 3  
✅ Anthony Davis AST 2.5: model over 51% → 7  
❌ Daniss Jenkins PTS 17.5: model under 51% → 20  
✅ VJ Edgecombe REB 5.5: model under 51% → 3  
❌ Trae Young PTS 16.5: model under 51% → 26  
✅ Kevin Durant 3PM 1.5: model over 51% → 5  
✅ James Harden PTS 18.5: model over 51% → 20  
❌ John Collins 3PM 1.5: model under 51% → 4  
✅ Ja'Kobe Walter REB 3.5: model under 51% → 3  
❌ Norman Powell PRA 21.5: model over 51% → 17  
❌ Anthony Black PTS 12.5: model over 50% → 5  
✅ VJ Edgecombe 3PM 1.5: model under 50% → 1  
❌ Scoot Henderson PTS 15.5: model over 50% → 9  
✅ Jonathan Kuminga REB 5.5: model under 50% → 4  
✅ Quentin Grimes AST 3.5: model under 50% → 3  
❌ Josh Giddey AST 7.5: model over 50% → 4  
✅ Duncan Robinson AST 2.5: model under 50% → 2  
✅ Donovan Mitchell PRA 34.5: model under 50% → 28  
❌ Brandon Miller AST 2.5: model under 50% → 3  
❌ Jaden McDaniels 3PM 1.5: model over 50% → 0  
✅ Tyler Herro 3PM 2.5: model over 50% → 5  
✅ Keegan Murray REB 4.5: model over 50% → 9  
✅ Alex Caruso AST 2.5: model under 50% → 2  
✅ Karl-Anthony Towns AST 3.5: model over 50% → 6  
✅ Jeremiah Fears PTS 15.5: model under 50% → 4  
✅ Ryan Rollins PTS 13.5: model under 50% → 4  
❌ Immanuel Quickley PRA 27.5: model under 50% → 34  
✅ Dillon Brooks PTS 15.5: model over 50% → 33  
✅ Derrick Jones Jr. REB 3.5: model over 50% → 6  
❌ Ace Bailey REB 5.5: model over 50% → 2  
❌ Day'Ron Sharpe AST 3.5: model over 50% → 3  
❌ Tyrese Maxey PRA 30.5: model over 50% → 27  
✅ P.J. Washington 3PM 1.5: model over 50% → 3  
✅ Donovan Mitchell 3PM 2.5: model under 50% → 2  
❌ Collin Gillespie AST 3.5: model over 50% → 3  

### NBA game lines (tracking only)
_156 graded · the team model isn't a betting signal yet_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |      66 | 47%              |
| spread |      45 | 58%              |
| total  |      45 | 44%              |

