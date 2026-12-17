## NBA grading
### Projections vs. box scores (players projected 18+ min)
_Targets: over median ≈ 50%, inside 80% range ≈ 80%, inside 90% range ≈ 90% (85% at least) · avg miss: lower is better._

| stat   |   players | over_median   | inside_80   | inside_90   |   avg_miss |
|:-------|----------:|:--------------|:------------|:------------|-----------:|
| PTS    |      1973 | 45%           | 81%         | 89%         |        5   |
| REB    |      1973 | 49%           | 88%         | 95%         |        2   |
| AST    |      1973 | 46%           | 91%         | 96%         |        1.5 |
| 3PM    |      1973 | 47%           | 94%         | 98%         |        1   |
| PRA    |      1973 | 46%           | 82%         | 91%         |        6.3 |

### Your logged lines (model's side)
_3989 graded · 192 void (didn't play) · pushes excluded · units = 1 unit on the model's side at your multipliers_

| bucket   |   lines | model_hit   |   units |   priced |
|:---------|--------:|:------------|--------:|---------:|
| ⚪ <55%   |    1354 | 50%         | -154.01 |     1353 |
| 🟡 55–60% |    1134 | 54%         |  -79.4  |     1132 |
| 🟢 60%+   |    1501 | 60%         |  -69.74 |     1409 |

#### Model alone vs. market-adjusted (50/50 mix)
_Market-adjusted = half model, half Underdog's no-vig price, as a fixed yardstick (the line bot now uses the learned mix below). NBA props stay tracking only until one of these makes money over a few weeks._

**Model alone**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   1836 | 54%   |  -85.36 | -4.6%     |
| EV > +5%  |   1168 | 56%   |    5.01 | +0.4%     |
| EV > +10% |    659 | 54%   |   -8.85 | -1.3%     |

**Market-adjusted**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |    670 | 57%   |    9.47 | +1.4%     |
| EV > +5%  |    219 | 53%   |   -5.45 | -2.5%     |
| EV > +10% |     77 | 57%   |    2.35 | +3.1%     |

#### How much the % trusts the model vs. Underdog (learned)
_Exponential weights over 3989 graded priced lines, recent lines count more; overall 74% market. Lower log loss = better forecasts._

| stat     |   lines | market   | model   | log loss model / market   |
|:---------|--------:|:---------|:--------|:--------------------------|
| assists  |     763 | 59%      | 41%     | 0.648 / 0.646             |
| points   |     599 | 51%      | 49%     | 0.687 / 0.689             |
| pra      |     880 | 85%      | 15%     | 0.706 / 0.686             |
| ra       |      27 | 57%      | 43%     | 0.603 / 0.601             |
| rebounds |     915 | 72%      | 29%     | 0.691 / 0.683             |
| steals   |      17 | 63%      | 37%     | 0.681 / 0.627             |
| stocks   |       8 | 57%      | 43%     | 0.647 / 0.638             |
| threes   |     780 | 68%      | 32%     | 0.685 / 0.681             |


**🧪 Shadow `nba_star_out`:** NBA props when a teammate star has no Underdog line: 90% market instead of the learned mix · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       15 |     0.6779 |      0 |     0   | –         |
| since it started | shadow    |       15 |     0.6867 |      0 |     0   | –         |
| all logged lines | live      |      328 |     0.668  |      9 |     4.2 | +47.2%    |
| all logged lines | shadow    |      328 |     0.6689 |      0 |     0   | –         |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**Wed Dec 16 results:** model 311–197 · 🟢 135–61 · +24.19 units
✅ Derik Queen PRA 21.5: model under 90% → 12  
✅ Mikal Bridges REB 6.5: model under 87% → 1  
✅ Santi Aldama PTS 11.5: model under 86% → 10  
❌ Caleb Martin PRA 14.5: model under 80% → 17  
✅ Derik Queen REB 6.5: model under 79% → 5  
❌ Jaren Jackson Jr. PRA 16.5: model over 78% → 14  
✅ Derik Queen AST 2.5: model under 76% → 1  
✅ Santi Aldama REB 4.5: model under 76% → 1  
❌ Sam Hauser REB 3.5: model under 76% → 4  
✅ Daniel Gafford REB 8.5: model under 76% → 7  
✅ Ivica Zubac REB 11.5: model under 75% → 8  
✅ Brice Sensabaugh PRA 15.5: model over 75% → 26  
✅ Jaren Jackson Jr. 3PM 0.5: model over 75% → 1  
✅ Alex Caruso REB 4.5: model under 75% → 3  
❌ Evan Mobley PRA 29.5: model under 74% → 38  
✅ Daniel Gafford PRA 24.5: model under 74% → 19  
✅ Bobby Portis 3PM 0.5: model over 73% → 2  
✅ Alex Caruso AST 3.5: model under 73% → 1  
✅ Zaccharie Risacher REB 4.5: model under 72% → 3  
✅ Gui Santos REB 4.5: model under 72% → 2  
✅ Kevin Porter Jr. AST 3.5: model over 72% → 6  
✅ Santi Aldama PRA 14.5: model under 72% → 11  
✅ Draymond Green AST 6.5: model under 72% → 5  
✅ Ivica Zubac PRA 27.5: model under 72% → 17  
✅ Mitchell Robinson REB 7.5: model under 71% → 5  
✅ Zaccharie Risacher 3PM 1.5: model under 71% → 1  
✅ Coby White PRA 29.5: model under 71% → 28  
✅ Bam Adebayo 3PM 0.5: model over 71% → 2  
✅ Jarrett Allen REB 8.5: model under 70% → 7  
✅ Giannis Antetokounmpo PRA 49.5: model under 70% → 35  
✅ Donovan Mitchell PRA 35.5: model under 70% → 28  
✅ Draymond Green REB 5.5: model under 70% → 2  
✅ Yves Missi REB 5.5: model under 70% → 1  
❌ Baylor Scheierman REB 4.5: model under 70% → 7  
❌ Cooper Flagg PRA 42.5: model under 69% → 55  
✅ Keaton Wagler AST 2.5: model under 69% → 2  
✅ Aaron Nesmith REB 4.5: model under 69% → 1  
❌ Evan Mobley 3PM 1.5: model under 69% → 3  
✅ Mikal Bridges PRA 24.5: model under 68% → 9  
❌ Isaac Okoro 3PM 1.5: model under 68% → 2  
✅ Jeremiah Fears 3PM 1.5: model under 68% → 1  
✅ Dillon Brooks 3PM 1.5: model over 68% → 2  
✅ Scottie Barnes PTS 26.5: model under 68% → 15  
❌ Jayson Tatum PTS 27.5: model under 68% → 36  
✅ Daniel Gafford PTS 13.5: model under 68% → 9  
❌ Brandon Miller AST 3.5: model under 68% → 6  
✅ Brandon Ingram PRA 30.5: model under 68% → 17  
❌ Shai Gilgeous-Alexander REB 4.5: model under 68% → 5  
❌ Caleb Martin REB 3.5: model under 68% → 4  
✅ Jayson Tatum AST 7.5: model under 68% → 6  
✅ Ivica Zubac AST 2.5: model under 68% → 2  
✅ Jared McCain REB 3.5: model under 68% → 1  
✅ Desmond Bane REB 4.5: model under 67% → 3  
❌ Baylor Scheierman PRA 13.5: model under 67% → 23  
❌ Aaron Nesmith 3PM 2.5: model under 67% → 3  
✅ Donovan Mitchell REB 4.5: model under 67% → 3  
❌ Giannis Antetokounmpo REB 12.5: model under 67% → 20  
✅ Pascal Siakam PRA 31.5: model under 67% → 18  
❌ Devin Booker AST 4.5: model over 67% → 4  
✅ Yaxel Lendeborg AST 4.5: model under 67% → 4  
❌ James Harden PRA 29.5: model under 67% → 37  
✅ Dejounte Murray REB 4.5: model under 67% → 4  
✅ AJ Dybantsa 3PM 1.5: model under 67% → 1  
❌ Brice Sensabaugh 3PM 1.5: model over 67% → 1  
✅ Kevin Porter Jr. PRA 18.5: model over 67% → 25  
✅ Zion Williamson AST 3.5: model under 67% → 2  
✅ James Harden REB 4.5: model under 67% → 4  
❌ James Harden AST 6.5: model under 67% → 7  
❌ Alex Sarr PRA 14.5: model over 66% → 14  
❌ Isaiah Jackson REB 4.5: model under 66% → 7  
✅ Yaxel Lendeborg PRA 31.5: model under 66% → 24  
✅ Kevin Huerter AST 2.5: model over 66% → 3  
✅ Jalen Suggs PTS 14.5: model under 66% → 11  
✅ Alex Caruso PRA 17.5: model under 66% → 8  
✅ Aaron Nesmith PTS 14.5: model under 66% → 13  
❌ Coby White PTS 20.5: model under 66% → 21  
❌ Jayson Tatum PRA 42.5: model under 66% → 49  
✅ Immanuel Quickley AST 7.5: model under 66% → 6  
❌ Alex Sarr 3PM 0.5: model over 66% → 0  
❌ Kyshawn George 3PM 1.5: model over 66% → 0  
✅ Dylan Harper 3PM 0.5: model over 66% → 1  
✅ Ajay Mitchell 3PM 1.5: model under 66% → 1  
✅ Ajay Mitchell PTS 18.5: model under 66% → 16  
✅ Isaac Okoro REB 3.5: model under 66% → 2  
✅ Caleb Martin AST 2.5: model under 66% → 2  
✅ Donovan Mitchell PTS 25.5: model under 66% → 18  
✅ Ajay Mitchell PRA 26.5: model under 65% → 24  
❌ Pelle Larsson REB 3.5: model under 65% → 4  
❌ Cooper Flagg AST 7.5: model under 65% → 13  
✅ Pascal Siakam PTS 22.5: model under 65% → 14  
✅ Devin Booker 3PM 1.5: model over 65% → 2  
❌ Jaren Jackson Jr. REB 3.5: model over 65% → 1  
❌ Evan Mobley REB 7.5: model under 65% → 12  
✅ Brandon Ingram PTS 20.5: model under 65% → 12  
❌ Rui Hachimura REB 5.5: model under 65% → 6  
✅ Scottie Barnes PRA 39.5: model under 65% → 22  
✅ Evan Mobley AST 3.5: model under 65% → 2  
✅ Aaron Nesmith PRA 20.5: model under 65% → 16  
✅ Noah Clowney REB 4.5: model under 65% → 3  
✅ Dejounte Murray 3PM 0.5: model over 65% → 1  
✅ Jalen Suggs PRA 24.5: model under 65% → 21  
✅ Alperen Sengun AST 7.5: model under 64% → 5  
❌ Jordan Goodwin PRA 17.5: model under 64% → 21  
✅ Brandon Ingram REB 5.5: model under 64% → 4  
✅ Brandin Podziemski REB 5.5: model under 64% → 4  
✅ Dejounte Murray PRA 21.5: model under 64% → 12  
✅ Devin Vassell 3PM 1.5: model over 64% → 2  
✅ Grayson Allen REB 3.5: model under 64% → 3  
❌ Mikel Brown Jr. PRA 22.5: model under 64% → 24  
❌ Keyonte George PTS 18.5: model over 64% → 17  
❌ Jabari Smith Jr. 3PM 1.5: model over 64% → 0  
✅ Pascal Siakam REB 5.5: model under 64% → 2  
❌ Jaylen Wells REB 3.5: model under 64% → 5  
✅ Victor Wembanyama 3PM 1.5: model over 64% → 2  
❌ Neemias Queta PRA 20.5: model under 64% → 35  
❌ Stephon Castle 3PM 1.5: model over 63% → 0  
❌ Marcus Smart 3PM 1.5: model under 63% → 2  
✅ Derrick Jones Jr. REB 4.5: model under 63% → 3  
✅ Victor Wembanyama AST 2.5: model over 63% → 3  
✅ Gui Santos AST 2.5: model under 63% → 2  
❌ Gui Santos PRA 15.5: model under 63% → 20  
✅ Scottie Barnes REB 7.5: model under 63% → 4  
✅ Shai Gilgeous-Alexander PRA 41.5: model under 63% → 37  
✅ Josh Giddey AST 9.5: model under 63% → 6  
❌ Marcus Smart AST 3.5: model under 63% → 5  
❌ Julius Randle PRA 32.5: model under 63% → 36  
❌ AJ Dybantsa PTS 16.5: model under 63% → 19  
❌ James Harden PTS 18.5: model under 63% → 26  
✅ Andrew Wiggins 3PM 1.5: model under 63% → 1  
✅ RJ Barrett PTS 15.5: model over 63% → 17  
✅ Devin Booker REB 2.5: model over 63% → 4  
✅ Aaron Nesmith AST 2.5: model under 63% → 2  
❌ Ajay Mitchell AST 4.5: model under 63% → 5  
❌ RJ Barrett PRA 23.5: model over 62% → 23  
❌ Julius Randle PTS 21.5: model under 62% → 28  
✅ Tristan da Silva REB 4.5: model under 62% → 1  
✅ Giannis Antetokounmpo PTS 28.5: model under 62% → 12  
✅ Amen Thompson REB 7.5: model under 62% → 4  
❌ Coby White REB 3.5: model under 62% → 5  
✅ Keegan Murray PTS 12.5: model under 62% → 0  
✅ Darius Acuff Jr. PRA 35.5: model under 62% → 20  
❌ Davion Mitchell AST 8.5: model under 62% → 10  
✅ Moussa Diabate REB 10.5: model under 62% → 10  
✅ Michael Porter Jr. AST 2.5: model under 62% → 1  
✅ Alex Sarr REB 4.5: model over 62% → 8  
✅ Kevin Durant REB 5.5: model under 62% → 1  
❌ Dennis Schroder AST 2.5: model over 62% → 2  
✅ Alperen Sengun REB 9.5: model under 62% → 6  
✅ Darius Garland PRA 29.5: model under 62% → 17  
❌ Dennis Schroder PRA 10.5: model over 62% → 9  
❌ Zion Williamson PRA 29.5: model under 62% → 35  
✅ Domantas Sabonis REB 11.5: model under 62% → 10  
✅ Kel'el Ware 3PM 1.5: model under 61% → 0  
❌ Draymond Green 3PM 0.5: model over 61% → 0  
✅ Immanuel Quickley PRA 27.5: model under 61% → 20  
✅ Yaxel Lendeborg REB 7.5: model under 61% → 5  
✅ Coby White AST 4.5: model under 61% → 2  
❌ Naz Reid AST 2.5: model under 61% → 3  
✅ Keegan Murray PRA 19.5: model under 61% → 0  
✅ Devin Vassell AST 3.5: model under 61% → 3  
❌ Cedric Coward PRA 33.5: model under 61% → 41  
✅ Pascal Siakam AST 3.5: model under 61% → 2  
✅ Dylan Harper PRA 28.5: model under 61% → 28  
✅ Gui Santos 3PM 0.5: model over 61% → 2  
✅ Cedric Coward AST 4.5: model under 61% → 4  
❌ Mikel Brown Jr. PTS 15.5: model under 61% → 21  
❌ Day'Ron Sharpe REB 8.5: model under 61% → 11  
✅ Jared McCain PRA 20.5: model under 61% → 18  
✅ Mikal Bridges AST 2.5: model over 61% → 3  
✅ Matas Buzelis 3PM 1.5: model over 61% → 3  
✅ Max Strus REB 4.5: model under 61% → 3  
✅ Stephon Castle AST 6.5: model over 61% → 8  
✅ Domantas Sabonis AST 4.5: model under 61% → 2  
✅ Naz Reid PRA 27.5: model under 61% → 16  
✅ Herbert Jones 3PM 0.5: model over 61% → 1  
✅ Zach LaVine REB 3.5: model under 61% → 3  
✅ Moussa Diabate PRA 22.5: model under 61% → 20  
✅ Jaylen Wells 3PM 1.5: model over 61% → 2  
✅ Tyrese Haliburton 3PM 2.5: model under 61% → 2  
❌ AJ Dybantsa PRA 26.5: model under 60% → 28  
✅ Draymond Green PRA 16.5: model under 60% → 7  
✅ Norman Powell PTS 21.5: model under 60% → 14  
❌ Grant Williams 3PM 1.5: model under 60% → 2  
✅ Daniss Jenkins AST 4.5: model over 60% → 5  
✅ Yaxel Lendeborg PTS 18.5: model under 60% → 15  
✅ Duncan Robinson 3PM 2.5: model over 60% → 3  
❌ Jeremiah Fears AST 4.5: model under 60% → 5  
❌ Keaton Wagler PRA 13.5: model under 60% → 19  
✅ Anthony Black PRA 24.5: model under 60% → 11  
✅ Immanuel Quickley PTS 16.5: model under 60% → 9  
✅ Jusuf Nurkic AST 5.5: model under 60% → 2  
✅ Darius Acuff Jr. PTS 24.5: model under 60% → 10  
✅ Michael Porter Jr. 3PM 2.5: model over 60% → 3  
✅ Rui Hachimura 3PM 1.5: model over 60% → 2  
❌ Naz Reid 3PM 1.5: model over 60% → 1  
✅ Ausar Thompson REB 7.5: model over 60% → 11  
✅ Zion Williamson REB 5.5: model under 60% → 5  
✅ Naz Reid REB 8.5: model under 60% → 6  
✅ Julius Randle REB 6.5: model under 60% → 5  
❌ Kevin Durant 3PM 1.5: model over 60% → 0  
❌ Neemias Queta REB 7.5: model under 60% → 11  
❌ Zion Williamson PTS 20.5: model under 60% → 28  
✅ Kevin Durant PTS 23.5: model under 60% → 21  
✅ Dejounte Murray AST 4.5: model under 60% → 1  
✅ Keegan Murray REB 5.5: model under 60% → 0  
✅ Brayden Burries 3PM 1.5: model under 60% → 1  
✅ Wendell Carter Jr. REB 8.5: model under 60% → 8  
✅ Danny Wolf AST 2.5: model under 60% → 2  
✅ Shai Gilgeous-Alexander PTS 30.5: model under 60% → 27  
✅ Jayson Tatum REB 8.5: model under 60% → 7  
❌ Donovan Mitchell AST 4.5: model under 60% → 7  
✅ De'Andre Hunter 3PM 1.5: model over 60% → 4  
✅ Duncan Robinson PRA 18.5: model over 60% → 24  
✅ Pelle Larsson 3PM 0.5: model over 60% → 2  
❌ Matas Buzelis PRA 24.5: model under 60% → 26  
❌ Cam Spencer PRA 28.5: model under 59% → 35  
❌ Tyrese Haliburton REB 2.5: model over 59% → 2  
✅ Fred VanVleet AST 5.5: model under 59% → 5  
❌ Day'Ron Sharpe PRA 22.5: model under 59% → 26  
❌ Ryan Rollins 3PM 1.5: model over 59% → 1  
✅ Desmond Bane PRA 28.5: model under 59% → 28  
✅ Immanuel Quickley 3PM 2.5: model under 59% → 1  
✅ Andrew Nembhard REB 2.5: model under 59% → 2  
❌ RJ Barrett REB 4.5: model over 59% → 4  
❌ Jared McCain PTS 15.5: model under 59% → 16  
✅ Brayden Burries AST 2.5: model over 59% → 6  
❌ Giannis Antetokounmpo AST 4.5: model over 59% → 3  
✅ Norman Powell AST 2.5: model under 59% → 2  
✅ Norman Powell PRA 26.5: model under 59% → 18  
❌ Davion Mitchell PRA 24.5: model under 59% → 32  
✅ Andrew Nembhard PRA 23.5: model under 59% → 16  
✅ Duncan Robinson PTS 13.5: model over 59% → 17  
❌ Donovan Mitchell 3PM 2.5: model under 59% → 3  
❌ Jarrett Allen PRA 21.5: model under 59% → 24  
✅ Alperen Sengun PRA 37.5: model under 59% → 26  
✅ Anthony Black REB 4.5: model under 59% → 3  
❌ Dylan Harper AST 4.5: model under 59% → 7  
❌ Cooper Flagg REB 6.5: model under 59% → 7  
✅ Domantas Sabonis PRA 28.5: model under 59% → 24  
❌ Cam Spencer REB 3.5: model under 59% → 4  
❌ Jalen Suggs 3PM 1.5: model over 59% → 1  
✅ Matas Buzelis REB 5.5: model under 59% → 3  
✅ Tristan da Silva PTS 14.5: model under 59% → 7  
✅ Josh Hart REB 7.5: model under 58% → 4  
❌ Julian Champagnie REB 5.5: model under 58% → 7  
❌ Sam Merrill PRA 12.5: model under 58% → 17  
❌ Jabari Smith Jr. REB 6.5: model under 58% → 10  
✅ Devin Booker PRA 32.5: model over 58% → 48  
❌ Keyonte George PRA 29.5: model over 58% → 21  
✅ Ja'Kobe Walter 3PM 1.5: model over 58% → 3  
✅ Tyrese Haliburton PTS 15.5: model under 58% → 13  
❌ James Harden 3PM 2.5: model under 58% → 4  
❌ Oso Ighodaro REB 4.5: model over 58% → 4  
✅ Dillon Brooks PRA 23.5: model over 58% → 32  
❌ Brandon Miller PRA 26.5: model under 58% → 42  
❌ Cedric Coward PTS 20.5: model under 58% → 27  
✅ Josh Giddey 3PM 1.5: model under 58% → 1  
✅ Danny Wolf REB 5.5: model under 58% → 4  
✅ Cooper Flagg 3PM 1.5: model under 58% → 1  
✅ Josh Giddey PRA 28.5: model under 58% → 25  
✅ Kevin Durant PRA 32.5: model under 58% → 25  
❌ Matas Buzelis PTS 16.5: model under 58% → 19  
✅ Kyrie Irving PTS 20.5: model under 58% → 5  
❌ Julius Randle 3PM 1.5: model under 58% → 2  
❌ Julian Champagnie PRA 16.5: model over 57% → 15  
❌ Bam Adebayo PRA 31.5: model under 57% → 36  
✅ Ryan Conwell 3PM 1.5: model over 57% → 4  
✅ Darius Garland PTS 19.5: model under 57% → 10  
✅ Tristan da Silva PRA 20.5: model under 57% → 8  
✅ Mikal Bridges PTS 14.5: model under 57% → 5  
✅ Brook Lopez 3PM 1.5: model under 57% → 1  
✅ Stephon Castle PTS 17.5: model over 57% → 21  
✅ Trey Murphy III AST 2.5: model over 57% → 3  
✅ Klay Thompson 3PM 3.5: model under 57% → 3  
✅ Klay Thompson PTS 13.5: model under 57% → 11  
✅ Marcus Smart PRA 13.5: model under 57% → 13  
✅ Andrew Nembhard PTS 13.5: model under 57% → 8  
❌ Davion Mitchell PTS 13.5: model under 57% → 16  
✅ Fred VanVleet PRA 20.5: model under 57% → 19  
❌ Baylor Scheierman 3PM 1.5: model under 57% → 2  
❌ Darius Acuff Jr. 3PM 2.5: model over 57% → 0  
❌ Jalen Smith REB 7.5: model under 57% → 8  
✅ Tyrese Haliburton PRA 25.5: model under 57% → 22  
✅ Jalen Brunson PTS 26.5: model under 57% → 25  
✅ Dillon Brooks PTS 17.5: model over 57% → 28  
✅ Devin Vassell REB 4.5: model under 57% → 2  
❌ Cam Spencer PTS 16.5: model under 57% → 20  
❌ Jeremiah Fears PRA 21.5: model under 57% → 22  
✅ Tyler Herro REB 4.5: model under 57% → 2  
✅ Klay Thompson PRA 17.5: model under 57% → 15  
✅ Kevin Durant AST 4.5: model under 57% → 3  
❌ Scottie Barnes 3PM 0.5: model over 57% → 0  
❌ Daniss Jenkins PRA 24.5: model over 57% → 24  
✅ Brandon Ingram 3PM 1.5: model under 57% → 1  
❌ Coby White 3PM 2.5: model under 57% → 3  
✅ Jalen Suggs REB 4.5: model under 56% → 3  
❌ Evan Mobley PTS 14.5: model under 56% → 24  
✅ Brandin Podziemski 3PM 2.5: model under 56% → 2  
✅ Caleb Martin 3PM 0.5: model over 56% → 2  
✅ Karl-Anthony Towns AST 3.5: model over 56% → 4  
❌ Lauri Markkanen PTS 18.5: model over 56% → 11  
✅ Norman Powell 3PM 2.5: model under 56% → 2  
❌ Anthony Davis PRA 34.5: model under 56% → 53  
❌ Brandin Podziemski PRA 24.5: model under 56% → 34  
✅ Anthony Black PTS 14.5: model under 56% → 7  
❌ Jalen Brunson PRA 36.5: model under 56% → 38  
❌ Desmond Bane PTS 20.5: model under 56% → 22  
✅ Kyrie Irving PRA 28.5: model under 56% → 11  
✅ Daniss Jenkins 3PM 2.5: model under 56% → 2  
✅ Grayson Allen AST 2.5: model over 56% → 5  
✅ Bam Adebayo AST 3.5: model under 56% → 1  
❌ Jalen Brunson AST 6.5: model under 56% → 12  
✅ Darius Garland 3PM 2.5: model under 56% → 2  
✅ Jalen Smith 3PM 1.5: model over 56% → 2  
✅ Stephon Castle PRA 30.5: model over 56% → 31  
❌ Dillon Brooks REB 3.5: model over 56% → 3  
❌ Cooper Flagg PTS 24.5: model under 56% → 35  
✅ Victor Wembanyama PTS 33.5: model under 56% → 26  
❌ Josh Hart 3PM 1.5: model under 56% → 5  
❌ Darius Acuff Jr. AST 6.5: model under 56% → 7  
✅ Ace Bailey PTS 13.5: model over 56% → 14  
✅ John Collins PRA 19.5: model over 56% → 22  
✅ Kevin Porter Jr. REB 3.5: model over 56% → 4  
❌ Scottie Barnes AST 5.5: model over 56% → 3  
✅ Trae Young 3PM 2.5: model under 56% → 0  
❌ Brandin Podziemski PTS 15.5: model under 56% → 26  
❌ Brandon Miller PTS 18.5: model under 56% → 23  
✅ Jared McCain 3PM 2.5: model under 56% → 2  
❌ Ace Bailey 3PM 1.5: model over 55% → 1  
✅ Zach LaVine PTS 17.5: model under 55% → 14  
❌ Mikel Brown Jr. AST 3.5: model over 55% → 1  
✅ Kel'el Ware PTS 13.5: model under 55% → 7  
❌ Brandon Miller REB 4.5: model under 55% → 13  
❌ Anthony Davis REB 10.5: model under 55% → 19  
✅ Tyler Herro 3PM 2.5: model over 55% → 3  
✅ Noah Clowney PRA 15.5: model under 55% → 6  
❌ Tyler Herro AST 4.5: model over 55% → 1  
❌ Lauri Markkanen PRA 26.5: model over 55% → 19  
✅ Alperen Sengun PTS 20.5: model under 55% → 15  
✅ Zach LaVine PRA 23.5: model under 55% → 19  
❌ Isaiah Stewart REB 4.5: model under 55% → 5  
✅ Oso Ighodaro AST 2.5: model over 55% → 5  
✅ Karl-Anthony Towns PRA 37.5: model under 55% → 31  
✅ Josh Giddey PTS 12.5: model under 55% → 9  
✅ Kevin Huerter 3PM 1.5: model under 55% → 1  
❌ Goga Bitadze REB 8.5: model under 55% → 9  
✅ Kyshawn George PRA 23.5: model under 55% → 12  
✅ Devin Booker PTS 24.5: model over 55% → 40  
✅ Pelle Larsson AST 2.5: model over 55% → 5  
❌ Davion Mitchell 3PM 1.5: model over 55% → 1  
❌ Pelle Larsson PRA 16.5: model under 55% → 17  
❌ Ace Bailey PRA 20.5: model over 55% → 16  
✅ Trey Murphy III PRA 23.5: model over 55% → 27  
❌ OG Anunoby PTS 17.5: model under 55% → 20  
✅ Ajay Mitchell REB 3.5: model under 55% → 3  
✅ Keegan Murray 3PM 1.5: model under 55% → 0  
❌ Keyonte George 3PM 2.5: model under 55% → 4  
✅ Karl-Anthony Towns PTS 20.5: model under 55% → 16  
✅ Desmond Bane AST 3.5: model under 54% → 3  
✅ Kyrie Irving AST 4.5: model under 54% → 4  
❌ Michael Porter Jr. PTS 18.5: model over 54% → 15  
✅ Darius Garland AST 6.5: model under 54% → 6  
❌ Mikel Brown Jr. 3PM 2.5: model under 54% → 5  
❌ Julius Randle AST 3.5: model over 54% → 3  
❌ Duncan Robinson AST 2.5: model under 54% → 4  
✅ Kyrie Irving 3PM 2.5: model under 54% → 1  
✅ Naz Reid PTS 15.5: model under 54% → 7  
❌ Jordan Goodwin AST 2.5: model under 54% → 7  
❌ Victor Wembanyama REB 12.5: model under 54% → 16  
❌ Tre Jones AST 4.5: model under 54% → 11  
❌ Zach LaVine 3PM 2.5: model under 54% → 4  
❌ Mikal Bridges 3PM 1.5: model over 54% → 1  
✅ Max Strus AST 2.5: model under 54% → 0  
✅ Ja'Kobe Walter PRA 14.5: model over 54% → 18  
❌ Cedric Coward REB 7.5: model under 54% → 10  
✅ Jalen Suggs AST 4.5: model over 54% → 7  
❌ De'Andre Hunter PRA 21.5: model under 54% → 22  
❌ Tre Jones PTS 12.5: model under 54% → 13  
✅ Jabari Smith Jr. PTS 14.5: model under 54% → 14  
✅ Shai Gilgeous-Alexander 3PM 1.5: model over 54% → 2  
✅ Dylan Harper PTS 17.5: model under 54% → 17  
✅ Brayden Burries PRA 20.5: model over 54% → 27  
❌ Jusuf Nurkic PRA 22.5: model over 54% → 13  
✅ Jayson Tatum 3PM 2.5: model over 54% → 4  
❌ Max Strus PRA 13.5: model over 54% → 6  
❌ Day'Ron Sharpe AST 3.5: model under 54% → 6  
❌ John Collins 3PM 1.5: model under 54% → 3  
❌ Desmond Bane 3PM 3.5: model under 54% → 7  
✅ Anthony Black AST 4.5: model under 54% → 1  
❌ Max Strus 3PM 1.5: model over 54% → 1  
✅ Zach LaVine AST 2.5: model under 54% → 2  
✅ Bam Adebayo REB 8.5: model under 54% → 5  
✅ Grayson Allen PRA 19.5: model under 54% → 15  
✅ Devin Vassell PTS 12.5: model over 54% → 13  
✅ Jakob Poeltl REB 7.5: model under 54% → 4  
❌ Josh Hart PRA 21.5: model under 54% → 24  
✅ Kel'el Ware REB 9.5: model under 54% → 9  
✅ Kyrie Irving REB 3.5: model under 54% → 2  
✅ Darius Acuff Jr. REB 3.5: model under 54% → 3  
❌ Josh Giddey REB 6.5: model under 54% → 10  
❌ Ace Bailey REB 4.5: model over 54% → 1  
❌ Tre Jones PRA 19.5: model under 54% → 24  
❌ Jeremiah Fears REB 3.5: model under 54% → 5  
❌ Anthony Davis PTS 20.5: model under 54% → 31  
✅ Jalen Green AST 2.5: model over 54% → 6  
✅ Daniss Jenkins REB 3.5: model over 54% → 5  
✅ OG Anunoby 3PM 2.5: model under 54% → 2  
❌ Bam Adebayo PTS 18.5: model under 54% → 30  
❌ De'Andre Hunter REB 4.5: model under 54% → 7  
✅ Karl-Anthony Towns REB 12.5: model under 53% → 11  
❌ Michael Porter Jr. PRA 27.5: model over 53% → 21  
✅ Kyshawn George PTS 14.5: model under 53% → 9  
✅ Ja'Kobe Walter REB 3.5: model under 53% → 2  
❌ Jalen Green PTS 14.5: model under 53% → 18  
❌ Cam Spencer AST 7.5: model under 53% → 11  
✅ Amen Thompson PRA 27.5: model under 53% → 19  
✅ Jalen Brunson 3PM 2.5: model under 53% → 1  
❌ OG Anunoby REB 5.5: model under 53% → 10  
❌ Kyshawn George AST 3.5: model over 53% → 1  
✅ Tyrese Haliburton AST 6.5: model over 53% → 7  
✅ De'Andre Hunter PTS 14.5: model under 53% → 14  
❌ Tristan da Silva 3PM 2.5: model over 53% → 1  
❌ Ryan Rollins REB 3.5: model over 53% → 3  
✅ Julian Champagnie 3PM 2.5: model under 53% → 2  
✅ Brook Lopez REB 4.5: model under 53% → 3  
✅ Brayden Burries REB 5.5: model under 53% → 3  
✅ Noah Clowney 3PM 1.5: model under 53% → 1  
✅ Kris Murray REB 3.5: model over 52% → 6  
✅ Ryan Rollins PRA 21.5: model over 52% → 23  
❌ Andrew Nembhard AST 6.5: model over 52% → 6  
❌ Zach Edey REB 7.5: model over 52% → 6  
❌ RJ Barrett 3PM 1.5: model under 52% → 2  
✅ Ausar Thompson PRA 25.5: model over 52% → 28  
✅ Danny Wolf PRA 16.5: model under 52% → 16  
✅ Lauri Markkanen REB 5.5: model over 52% → 6  
❌ OG Anunoby PRA 24.5: model under 52% → 32  
❌ Lauri Markkanen 3PM 2.5: model under 52% → 3  
✅ Sam Merrill 3PM 1.5: model over 52% → 4  
✅ Amen Thompson AST 3.5: model over 52% → 5  
❌ Fred VanVleet 3PM 2.5: model under 52% → 3  
✅ Ausar Thompson AST 5.5: model under 52% → 5  
❌ Bilal Coulibaly 3PM 0.5: model over 52% → 0  
✅ Trey Murphy III PTS 16.5: model over 52% → 19  
✅ Sam Hauser 3PM 1.5: model over 52% → 3  
❌ Jalen Green 3PM 1.5: model under 52% → 3  
❌ Grayson Allen PTS 12.5: model over 52% → 7  
❌ Daniss Jenkins PTS 16.5: model over 52% → 14  
✅ Michael Porter Jr. REB 6.5: model under 52% → 5  
❌ Jalen Smith PRA 21.5: model under 52% → 24  
✅ Pascal Siakam 3PM 1.5: model under 52% → 1  
✅ Trey Murphy III 3PM 2.5: model over 52% → 4  
❌ Anthony Davis AST 2.5: model under 52% → 3  
✅ Anthony Black 3PM 1.5: model under 52% → 0  
✅ Trae Young AST 7.5: model over 52% → 12  
✅ RJ Barrett AST 3.5: model under 52% → 2  
❌ Mikal Bridges REB 3.5: model over 52% → 1  
✅ Amen Thompson PTS 16.5: model under 52% → 10  
✅ Cam Spencer 3PM 2.5: model over 52% → 3  
✅ Landry Shamet 3PM 2.5: model over 52% → 4  
❌ Brandon Miller 3PM 2.5: model over 52% → 1  
✅ Mikal Bridges PTS 13.5: model under 52% → 5  
✅ Jalen Green REB 3.5: model under 52% → 2  
❌ Fred VanVleet REB 2.5: model under 51% → 3  
✅ Tyler Herro PRA 30.5: model under 51% → 18  
❌ Jusuf Nurkic REB 8.5: model over 51% → 5  
❌ Ryan Rollins PTS 13.5: model under 51% → 16  
❌ Tyler Herro PTS 20.5: model over 51% → 15  
✅ Keyonte George REB 3.5: model under 51% → 2  
❌ AJ Dybantsa REB 6.5: model over 51% → 5  
✅ Victor Wembanyama PRA 47.5: model under 51% → 45  
✅ Yaxel Lendeborg 3PM 1.5: model under 51% → 1  
✅ Bobby Portis REB 4.5: model under 51% → 4  
✅ Mikal Bridges PRA 20.5: model under 51% → 9  
✅ Brandon Ingram AST 3.5: model under 51% → 1  
❌ Grayson Allen 3PM 2.5: model over 51% → 1  
❌ Egor Demin 3PM 1.5: model under 51% → 4  
❌ AJ Dybantsa AST 2.5: model under 51% → 4  
✅ Danny Wolf 3PM 1.5: model over 51% → 2  
✅ Josh Hart AST 4.5: model under 51% → 2  
❌ Brandin Podziemski AST 3.5: model under 51% → 4  
❌ Jalen Green PRA 20.5: model under 51% → 26  
✅ Kyshawn George REB 4.5: model under 51% → 2  
❌ Andrew Wiggins REB 2.5: model over 51% → 2  
✅ Brice Sensabaugh REB 3.5: model over 51% → 13  
❌ Saddiq Bey REB 3.5: model under 51% → 5  
✅ Trae Young PTS 15.5: model over 51% → 17  
✅ Stephon Castle REB 5.5: model under 51% → 2  
✅ Jordan Goodwin REB 4.5: model over 51% → 8  
❌ Dylan Harper REB 4.5: model over 51% → 4  
✅ Immanuel Quickley REB 3.5: model over 51% → 5  
✅ Karl-Anthony Towns 3PM 1.5: model under 51% → 1  
✅ Trae Young PRA 25.5: model over 51% → 31  
❌ Andrew Nembhard 3PM 1.5: model over 51% → 0  
❌ Saddiq Bey 3PM 1.5: model under 50% → 2  
✅ Rui Hachimura PTS 12.5: model under 50% → 6  
✅ Egor Demin AST 2.5: model under 50% → 2  
❌ Jaxson Hayes REB 5.5: model over 50% → 2  
❌ Trey Murphy III REB 4.5: model under 50% → 5  
✅ Jordan Goodwin 3PM 1.5: model over 50% → 2  
❌ Cedric Coward 3PM 2.5: model over 50% → 2  
❌ Ryan Rollins AST 4.5: model over 50% → 4  
❌ Shai Gilgeous-Alexander AST 5.5: model over 50% → 5  
❌ Keyonte George AST 6.5: model over 50% → 2  
✅ Wendell Carter Jr. PRA 21.5: model under 50% → 19  
✅ Alex Caruso 3PM 1.5: model under 50% → 0  
❌ John Collins REB 5.5: model over 50% → 5  
✅ Jakob Poeltl PRA 19.5: model over 50% → 29  
✅ Devin Vassell PRA 20.5: model under 50% → 18  

### NBA game lines
_312 graded · model's side on every line; edges are paper-traded below_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |     144 | 59%              |
| spread |      84 | 56%              |
| total  |      84 | 51%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       28 |     0.6848 |     10 |     1.1 | +10.5%    |
| since it started | shadow    |       28 |     0.6872 |      6 |    -0.4 | -6.0%     |
| all logged lines | live      |      168 |     0.6886 |     92 |     3.2 | +3.5%     |
| all logged lines | shadow    |      168 |     0.6843 |     41 |     6.1 | +14.8%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

### 📒 NBA paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-16) | 15 | 7–8 | -2.5 | -16.7% |
|   · props | 2 | 1–1 | -0.5 | -26.5% |
|   · game lines | 13 | 6–7 | -2.0 | -15.2% |
| All graded | 635 | 327–308 | -19.1 | -3.0% |
|   · props | 521 | 271–250 | -19.7 | -3.8% |
|   · game lines | 114 | 56–58 | +0.6 | +0.5% |
| ⚠️ EV over +30% (not in totals) | 42 | 22–20 | +8.3 | +19.7% |

### 🎟️ Paper parlays (not in the totals above)

❌ **2026-12-16 8-leg @ 18.3x** (Rick's 8-leg parlay (not played)) → -1.0u · model said 4.2% · ❌ DET spread 6.5 · ❌ ORL spread 7.5 · ✅ CHA spread 7.5 · ✅ IND spread 7.5 · ❌ TOR ml · ✅ MEM spread 3.5 · ✅ MIN spread 6.5 · ✅ over total 223.5
❌ **2026-12-16 3-leg @ 2.34x** (Rick's 3-leg TOR same-game combo (not played)) → -1.0u · model said 55.9% · ✅ Jakob Poeltl points 10+ (24) · ❌ Scottie Barnes assists 4+ (3) · ✅ Immanuel Quickley threes 1+ (1)

