## NBA grading
### Projections vs. box scores (players projected 18+ min)
_Targets: over median ≈ 50%, inside 80% range ≈ 80%, inside 90% range ≈ 90% (85% at least) · avg miss: lower is better._

| stat   |   players | over_median   | inside_80   | inside_90   |   avg_miss |
|:-------|----------:|:--------------|:------------|:------------|-----------:|
| PTS    |      2171 | 46%           | 82%         | 89%         |        5   |
| REB    |      2171 | 49%           | 88%         | 95%         |        2   |
| AST    |      2171 | 47%           | 91%         | 96%         |        1.5 |
| 3PM    |      2171 | 49%           | 94%         | 98%         |        1   |
| PRA    |      2171 | 47%           | 82%         | 91%         |        6.3 |

### Your logged lines (model's side)
_4649 graded · 213 void (didn't play) · pushes excluded · units = 1 unit on the model's side at your multipliers_

| bucket   |   lines | model_hit   |   units |   priced |
|:---------|--------:|:------------|--------:|---------:|
| ⚪ <55%   |    1583 | 50%         | -177.07 |     1582 |
| 🟡 55–60% |    1316 | 53%         | -102.48 |     1314 |
| 🟢 60%+   |    1750 | 60%         |  -77.81 |     1658 |

#### Model alone vs. market-adjusted (50/50 mix)
_Market-adjusted = half model, half Underdog's no-vig price, as a fixed yardstick (the line bot now uses the learned mix below). NBA props stay tracking only until one of these makes money over a few weeks._

**Model alone**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   2153 | 53%   | -119.13 | -5.5%     |
| EV > +5%  |   1385 | 54%   |  -34.36 | -2.5%     |
| EV > +10% |    809 | 53%   |  -26.78 | -3.3%     |

**Market-adjusted**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |    800 | 57%   |    9.31 | +1.2%     |
| EV > +5%  |    267 | 56%   |    5.55 | +2.1%     |
| EV > +10% |     95 | 60%   |    6.5  | +6.8%     |

#### How much the % trusts the model vs. Underdog (learned)
_Exponential weights over 4649 graded priced lines, recent lines count more; overall 73% market. Lower log loss = better forecasts._

| stat     |   lines | market   | model   | log loss model / market   |
|:---------|--------:|:---------|:--------|:--------------------------|
| assists  |     885 | 68%      | 32%     | 0.657 / 0.652             |
| points   |     698 | 59%      | 41%     | 0.690 / 0.688             |
| pra      |    1025 | 80%      | 20%     | 0.704 / 0.687             |
| ra       |      27 | 57%      | 43%     | 0.603 / 0.601             |
| rebounds |    1066 | 65%      | 35%     | 0.687 / 0.682             |
| steals   |      17 | 63%      | 37%     | 0.681 / 0.627             |
| stocks   |       8 | 57%      | 43%     | 0.647 / 0.638             |
| threes   |     923 | 76%      | 24%     | 0.684 / 0.678             |


**🧪 Shadow `nba_star_out`:** NBA props when a teammate star has no Underdog line: 90% market instead of the learned mix · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       84 |     0.6809 |      2 |    -0.2 | -11.5%    |
| since it started | shadow    |       84 |     0.6818 |      0 |     0   | –         |
| all logged lines | live      |      397 |     0.6702 |     11 |     3.9 | +35.4%    |
| all logged lines | shadow    |      397 |     0.671  |      0 |     0   | –         |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**Fri Dec 18 results:** model 278–246 · 🟢 106–76 · -50.82 units
✅ Derik Queen PRA 24.5: model under 98% → 11  
✅ Kobe Sanders PRA 14.5: model under 93% → 8  
✅ Ryan Conwell PRA 19.5: model under 91% → 14  
✅ Kobe Sanders REB 3.5: model under 90% → 2  
✅ Derik Queen REB 6.5: model under 88% → 5  
✅ Ryan Conwell REB 3.5: model under 87% → 2  
✅ Marcus Smart REB 3.5: model under 86% → 0  
❌ Precious Achiuwa PRA 24.5: model under 86% → 34  
✅ Kobe Sanders AST 2.5: model under 86% → 0  
❌ Klay Thompson REB 3.5: model under 85% → 4  
✅ Derik Queen AST 2.5: model under 84% → 2  
✅ Yves Missi REB 5.5: model under 81% → 4  
❌ Keaton Wagler PRA 18.5: model under 80% → 25  
✅ Klay Thompson PTS 17.5: model under 80% → 14  
❌ Keaton Wagler PTS 12.5: model under 78% → 20  
❌ Dennis Schroder 3PM 1.5: model under 76% → 2  
✅ Dennis Schroder PRA 18.5: model under 75% → 13  
❌ Jakob Poeltl AST 1.5: model over 75% → 0  
✅ Ryan Conwell PTS 11.5: model under 74% → 9  
❌ Jalen Suggs PRA 25.5: model under 74% → 59  
✅ Tre Jones REB 3.5: model under 74% → 3  
❌ Marcus Smart 3PM 1.5: model under 74% → 4  
❌ Charles Bassey AST 1.5: model under 74% → 4  
✅ Tolu Smith REB 3.5: model over 73% → 5  
✅ Ja'Kobe Walter AST 1.5: model over 73% → 3  
❌ Dillon Brooks 3PM 1.5: model over 73% → 0  
✅ Kobe Sanders 3PM 1.5: model under 73% → 0  
✅ Carter Bryant 3PM 0.5: model over 73% → 1  
❌ Keaton Wagler 3PM 1.5: model under 72% → 3  
✅ Ja'Kobe Walter 3PM 1.5: model over 72% → 3  
✅ Klay Thompson PRA 19.5: model under 71% → 19  
✅ Dennis Schroder PTS 10.5: model under 70% → 6  
✅ Zion Williamson 3PM 0.5: model under 70% → 0  
✅ Charles Bassey REB 7.5: model under 70% → 4  
❌ Keaton Wagler REB 3.5: model under 70% → 4  
✅ Matisse Thybulle 3PM 1.5: model under 70% → 0  
✅ Brice Sensabaugh 3PM 1.5: model over 70% → 3  
✅ Kevin Huerter PRA 14.5: model over 70% → 25  
❌ Bennett Stirtz 3PM 1.5: model over 69% → 1  
❌ Jalen Suggs PTS 14.5: model under 69% → 45  
❌ Maxime Raynaud PRA 16.5: model over 69% → 12  
✅ Zion Williamson PRA 33.5: model under 69% → 29  
❌ Walker Kessler AST 2.5: model under 69% → 3  
✅ Quentin Grimes AST 3.5: model under 69% → 3  
✅ Brice Sensabaugh PRA 17.5: model over 68% → 24  
✅ Jalen Brunson 3PM 1.5: model over 68% → 2  
✅ Jeremiah Fears 3PM 1.5: model under 68% → 0  
❌ Kevin Porter Jr. AST 3.5: model over 68% → 1  
✅ Kevin Huerter AST 2.5: model over 67% → 6  
❌ Austin Reaves PRA 34.5: model under 67% → 50  
❌ AJ Dybantsa 3PM 1.5: model under 67% → 3  
❌ Ryan Conwell 3PM 2.5: model under 67% → 3  
❌ Giannis Antetokounmpo PRA 46.5: model under 67% → 50  
❌ Brandin Podziemski REB 5.5: model under 67% → 6  
✅ Dylan Harper 3PM 0.5: model over 67% → 1  
❌ James Harden AST 6.5: model under 67% → 7  
✅ Anthony Black PRA 24.5: model under 67% → 19  
✅ Ja'Kobe Walter PRA 17.5: model over 67% → 27  
❌ Kevin Huerter REB 2.5: model over 66% → 2  
✅ Brandon Ingram AST 4.5: model under 66% → 3  
✅ Allen Graves AST 1.5: model under 66% → 1  
✅ Ayo Dosunmu 3PM 1.5: model over 66% → 2  
❌ Jaxson Hayes PRA 13.5: model over 66% → 6  
✅ Dejounte Murray REB 4.5: model under 66% → 4  
✅ Jusuf Nurkic PRA 19.5: model over 66% → 29  
❌ Austin Reaves AST 5.5: model under 66% → 8  
✅ Evan Mobley REB 8.5: model under 66% → 6  
❌ AJ Dybantsa PTS 17.5: model under 66% → 18  
✅ Keaton Wagler AST 2.5: model under 66% → 1  
✅ Victor Wembanyama AST 2.5: model over 66% → 3  
❌ Evan Mobley 3PM 0.5: model over 66% → 0  
❌ Darius Acuff Jr. AST 7.5: model under 66% → 11  
✅ Tristan da Silva PRA 20.5: model under 66% → 17  
✅ Dejounte Murray 3PM 0.5: model over 65% → 1  
❌ Jalen Suggs AST 5.5: model under 65% → 7  
✅ Isaac Okoro 3PM 0.5: model over 65% → 3  
✅ Ryan Rollins 3PM 1.5: model over 65% → 3  
❌ Stephen Curry REB 3.5: model under 65% → 7  
✅ Yaxel Lendeborg REB 7.5: model under 65% → 2  
❌ Stephen Curry PRA 32.5: model under 65% → 33  
❌ Austin Reaves PTS 24.5: model under 65% → 35  
✅ Emanuel Sharp 3PM 1.5: model under 65% → 1  
❌ Oso Ighodaro PRA 12.5: model over 65% → 5  
✅ Zion Williamson AST 3.5: model under 65% → 3  
✅ Pelle Larsson REB 3.5: model under 65% → 3  
❌ Bones Hyland 3PM 2.5: model over 65% → 1  
✅ Stephen Curry PTS 25.5: model under 65% → 19  
✅ Shai Gilgeous-Alexander REB 4.5: model under 65% → 2  
✅ Zion Williamson PTS 23.5: model under 65% → 20  
❌ Austin Reaves 3PM 2.5: model under 65% → 6  
✅ Charles Bassey PRA 17.5: model under 65% → 16  
✅ Max Strus PRA 16.5: model under 65% → 12  
❌ Fred VanVleet AST 5.5: model under 64% → 7  
❌ Rudy Gobert AST 1.5: model over 64% → 1  
❌ Marcus Smart PRA 11.5: model under 64% → 25  
❌ Dennis Schroder AST 4.5: model under 64% → 6  
✅ Sam Hauser 3PM 1.5: model over 64% → 3  
❌ Mikel Brown Jr. PTS 16.5: model under 64% → 20  
✅ Alex Sarr 3PM 0.5: model over 64% → 3  
✅ Ja'Kobe Walter PTS 11.5: model over 64% → 16  
✅ Evan Mobley PTS 16.5: model under 64% → 12  
❌ Julius Randle REB 6.5: model under 64% → 9  
❌ Mikel Brown Jr. PRA 22.5: model under 64% → 26  
✅ Brandon Ingram PRA 29.5: model under 64% → 12  
❌ Giannis Antetokounmpo PTS 27.5: model under 64% → 30  
✅ Peyton Watson 3PM 0.5: model over 64% → 2  
✅ Michael Porter Jr. AST 1.5: model over 64% → 3  
❌ Austin Reaves REB 4.5: model under 64% → 7  
✅ Kyshawn George 3PM 1.5: model over 64% → 2  
❌ Jakob Poeltl PRA 23.5: model over 64% → 13  
❌ Bam Adebayo REB 9.5: model under 63% → 10  
✅ Jusuf Nurkic REB 7.5: model over 63% → 12  
✅ Ayo Dosunmu AST 3.5: model over 63% → 4  
❌ Jakob Poeltl PTS 12.5: model over 63% → 8  
❌ Miles Bridges AST 2.5: model over 63% → 2  
✅ Evan Mobley PRA 27.5: model under 63% → 22  
✅ Victor Wembanyama 3PM 1.5: model over 63% → 3  
✅ Grayson Allen 3PM 2.5: model over 63% → 5  
❌ Devin Vassell 3PM 1.5: model over 63% → 0  
✅ Jaxson Hayes REB 4.5: model over 63% → 5  
✅ Yaxel Lendeborg PTS 18.5: model under 63% → 6  
✅ Yaxel Lendeborg PRA 29.5: model under 63% → 14  
✅ John Collins PRA 18.5: model over 63% → 29  
✅ Isaiah Joe 3PM 2.5: model over 63% → 3  
✅ Donovan Mitchell REB 4.5: model under 63% → 3  
✅ Jabari Smith Jr. REB 6.5: model under 63% → 6  
❌ Pelle Larsson PRA 17.5: model under 63% → 24  
❌ Anthony Black REB 4.5: model under 63% → 5  
✅ Brandon Ingram REB 5.5: model under 62% → 4  
✅ Daniss Jenkins AST 4.5: model over 62% → 5  
✅ Tre Jones AST 3.5: model over 62% → 4  
✅ Dylan Harper PTS 14.5: model over 62% → 25  
✅ Jake LaRavia REB 4.5: model under 62% → 2  
❌ Day'Ron Sharpe REB 8.5: model under 62% → 13  
❌ Jalen Suggs REB 4.5: model under 62% → 7  
✅ Jeremiah Fears PRA 23.5: model under 62% → 20  
❌ Moussa Diabate PRA 20.5: model over 62% → 11  
❌ Maxime Raynaud REB 5.5: model over 62% → 4  
✅ Ace Bailey PTS 12.5: model over 62% → 18  
❌ Immanuel Quickley AST 7.5: model over 62% → 6  
❌ RJ Barrett PTS 21.5: model over 62% → 19  
✅ De'Andre Hunter 3PM 1.5: model over 62% → 2  
❌ Julius Randle PTS 21.5: model under 62% → 24  
❌ Oso Ighodaro AST 2.5: model over 62% → 0  
❌ Jalen Green AST 3.5: model under 62% → 4  
✅ Ajay Mitchell 3PM 1.5: model under 62% → 1  
❌ James Harden REB 4.5: model under 62% → 7  
✅ De'Andre Hunter AST 1.5: model over 62% → 3  
✅ Allen Graves 3PM 1.5: model under 62% → 1  
❌ Julius Randle PRA 31.5: model under 62% → 36  
❌ Jaylen Wells PRA 13.5: model over 62% → 4  
❌ Keyonte George PTS 18.5: model over 62% → 9  
❌ Isaiah Joe PTS 13.5: model over 61% → 13  
✅ AJ Dybantsa REB 7.5: model under 61% → 6  
❌ Isaiah Joe PRA 19.5: model over 61% → 16  
✅ Svi Mykhailiuk 3PM 1.5: model over 61% → 2  
❌ Devin Vassell AST 2.5: model over 61% → 2  
❌ Alperen Sengun PRA 35.5: model under 61% → 37  
✅ Stephon Castle 3PM 1.5: model over 61% → 2  
✅ Darius Acuff Jr. PRA 36.5: model under 61% → 34  
✅ Anthony Black PTS 14.5: model under 61% → 9  
❌ RJ Barrett 3PM 1.5: model over 61% → 0  
✅ Brandon Ingram PTS 19.5: model under 61% → 5  
✅ Herbert Jones 3PM 0.5: model over 61% → 1  
✅ Dejounte Murray PRA 21.5: model under 61% → 16  
❌ Luka Doncic AST 7.5: model under 61% → 11  
✅ Norman Powell AST 2.5: model under 61% → 1  
❌ Domantas Sabonis REB 11.5: model under 61% → 19  
✅ Bam Adebayo PRA 32.5: model under 61% → 32  
✅ Isaiah Jackson REB 4.5: model under 60% → 0  
❌ Jayson Tatum PTS 28.5: model under 60% → 35  
❌ Trey Murphy III AST 2.5: model over 60% → 2  
✅ Desmond Bane PTS 20.5: model under 60% → 12  
✅ Donovan Mitchell 3PM 2.5: model under 60% → 2  
✅ Nic Claxton REB 5.5: model under 60% → 4  
❌ Alperen Sengun PTS 20.5: model under 60% → 25  
✅ Desmond Bane PRA 27.5: model under 60% → 21  
✅ Darius Acuff Jr. PTS 25.5: model under 60% → 20  
✅ Victor Wembanyama PTS 34.5: model under 60% → 28  
✅ Jordan Goodwin REB 5.5: model under 60% → 3  
❌ Cam Spencer REB 3.5: model under 60% → 5  
✅ Brandin Podziemski 3PM 2.5: model under 60% → 2  
✅ Michael Porter Jr. 3PM 2.5: model over 60% → 4  
❌ Paul George PTS 18.5: model under 60% → 23  
✅ Ace Bailey PRA 19.5: model over 60% → 26  
✅ Tari Eason 3PM 0.5: model over 60% → 3  
✅ Josh Giddey 3PM 1.5: model under 60% → 1  
✅ Cedric Coward PRA 32.5: model under 60% → 16  
❌ Bam Adebayo AST 3.5: model under 60% → 4  
❌ Norman Powell 3PM 2.5: model under 60% → 4  
❌ Alperen Sengun AST 6.5: model under 60% → 7  
✅ Matas Buzelis 3PM 1.5: model over 60% → 3  
❌ Anthony Black AST 4.5: model under 60% → 5  
❌ RJ Barrett PRA 33.5: model over 60% → 33  
❌ Klay Thompson 3PM 3.5: model under 60% → 4  
❌ James Harden 3PM 2.5: model under 59% → 3  
❌ Danny Wolf REB 5.5: model under 59% → 7  
✅ Cedric Coward PTS 20.5: model under 59% → 11  
✅ Miles Bridges 3PM 1.5: model over 59% → 3  
✅ Shai Gilgeous-Alexander 3PM 1.5: model over 59% → 2  
❌ Trey Murphy III PRA 23.5: model over 59% → 20  
❌ Goga Bitadze PRA 20.5: model under 59% → 24  
❌ Jalen Brunson REB 2.5: model over 59% → 1  
✅ Alperen Sengun REB 8.5: model under 59% → 5  
❌ LaMelo Ball 3PM 3.5: model over 59% → 2  
✅ Immanuel Quickley PRA 30.5: model over 59% → 37  
❌ Brice Sensabaugh REB 3.5: model over 59% → 1  
✅ Karl-Anthony Towns AST 3.5: model over 59% → 4  
❌ Zion Williamson REB 5.5: model under 59% → 6  
❌ Luka Doncic PRA 46.5: model under 59% → 60  
❌ Derrick White 3PM 2.5: model under 59% → 3  
✅ Max Strus REB 4.5: model under 59% → 2  
✅ Amen Thompson REB 6.5: model under 59% → 5  
✅ Walker Kessler REB 11.5: model under 59% → 8  
✅ Shai Gilgeous-Alexander PTS 31.5: model under 59% → 20  
✅ Jaden McDaniels REB 5.5: model over 59% → 8  
✅ Dejounte Murray AST 4.5: model under 59% → 3  
❌ Desmond Bane AST 3.5: model under 59% → 4  
✅ Ryan Rollins AST 4.5: model over 59% → 7  
❌ Tari Eason REB 4.5: model under 59% → 7  
❌ Devin Vassell REB 3.5: model over 59% → 3  
❌ Giannis Antetokounmpo AST 5.5: model under 59% → 6  
✅ Devin Booker AST 5.5: model over 59% → 6  
✅ Darius Garland PRA 28.5: model under 58% → 25  
✅ Ace Bailey 3PM 1.5: model over 58% → 3  
✅ Fred VanVleet PRA 19.5: model under 58% → 19  
✅ Jeremiah Fears PTS 14.5: model under 58% → 8  
❌ Lauri Markkanen PTS 17.5: model over 58% → 13  
✅ Tristan da Silva PTS 13.5: model under 58% → 12  
❌ Giannis Antetokounmpo REB 11.5: model under 58% → 14  
❌ Kel'el Ware PRA 29.5: model under 58% → 36  
✅ Derrick White PRA 23.5: model under 58% → 22  
✅ Jayson Tatum 3PM 2.5: model over 58% → 7  
✅ Donovan Mitchell AST 4.5: model under 58% → 3  
✅ Brandon Miller REB 4.5: model over 58% → 5  
❌ Bones Hyland PTS 14.5: model over 58% → 8  
✅ Bam Adebayo PTS 19.5: model under 58% → 18  
❌ Marcus Smart AST 2.5: model under 58% → 3  
✅ Ajay Mitchell AST 3.5: model over 58% → 4  
❌ Julius Randle 3PM 1.5: model under 58% → 3  
✅ Christian Anderson 3PM 1.5: model over 58% → 4  
❌ Norman Powell PRA 24.5: model under 58% → 26  
✅ Isaiah Joe AST 2.5: model over 58% → 3  
❌ Jordan Goodwin 3PM 1.5: model over 58% → 0  
❌ Ryan Conwell AST 1.5: model under 58% → 3  
❌ Jaylen Wells 3PM 1.5: model over 58% → 0  
✅ Saddiq Bey AST 1.5: model over 58% → 2  
✅ Trae Young 3PM 2.5: model under 58% → 2  
✅ Fred VanVleet 3PM 2.5: model under 58% → 1  
❌ Luka Doncic PTS 32.5: model under 58% → 42  
❌ Derrick White REB 3.5: model under 57% → 6  
❌ Aday Mara REB 7.5: model over 57% → 4  
✅ Dylan Harper PRA 24.5: model over 57% → 32  
❌ Cam Spencer PTS 16.5: model under 57% → 25  
❌ Donovan Mitchell PRA 31.5: model under 57% → 32  
❌ Jabari Smith Jr. 3PM 1.5: model over 57% → 1  
✅ Isaiah Stewart REB 4.5: model under 57% → 4  
❌ Kris Murray AST 1.5: model over 57% → 0  
❌ Stephon Castle PTS 17.5: model over 57% → 15  
❌ Quentin Grimes REB 2.5: model over 57% → 2  
❌ Goga Bitadze REB 8.5: model under 57% → 12  
✅ Miles Bridges PRA 23.5: model over 57% → 33  
❌ Oso Ighodaro REB 4.5: model over 57% → 3  
❌ Kyshawn George PRA 23.5: model under 57% → 30  
✅ James Harden PRA 27.5: model under 57% → 27  
✅ Rudy Gobert PRA 20.5: model over 57% → 24  
✅ Cedric Coward REB 7.5: model under 57% → 5  
❌ Luka Doncic REB 6.5: model under 57% → 7  
✅ Ausar Thompson REB 7.5: model over 57% → 13  
✅ James Harden PTS 17.5: model under 57% → 13  
✅ Duncan Robinson 3PM 3.5: model under 57% → 3  
❌ Jeremiah Fears AST 4.5: model under 57% → 5  
❌ Brook Lopez 3PM 1.5: model under 57% → 3  
❌ Kevin Porter Jr. PRA 19.5: model over 56% → 6  
✅ RJ Barrett AST 4.5: model over 56% → 6  
❌ Jayson Tatum REB 7.5: model over 56% → 6  
❌ Devin Vassell PRA 19.5: model over 56% → 13  
✅ Jarrett Allen PRA 21.5: model under 56% → 21  
✅ Jonathan Kuminga PRA 23.5: model over 56% → 28  
❌ Isaiah Hartenstein REB 9.5: model over 56% → 5  
❌ Jalen Brunson PTS 26.5: model under 56% → 28  
✅ Jordan Goodwin PRA 17.5: model under 56% → 10  
❌ Devin Booker REB 3.5: model under 56% → 7  
✅ Shai Gilgeous-Alexander PRA 40.5: model under 56% → 26  
❌ Domantas Sabonis PRA 28.5: model under 56% → 44  
✅ Kevin Durant PTS 21.5: model under 56% → 16  
❌ Daniss Jenkins PRA 24.5: model over 56% → 21  
❌ Klay Thompson AST 1.5: model over 56% → 1  
✅ Jaylen Wells AST 1.5: model under 56% → 0  
✅ Michael Porter Jr. PRA 27.5: model over 56% → 33  
❌ Mikal Bridges AST 3.5: model under 56% → 4  
✅ Kel'el Ware 3PM 1.5: model under 56% → 1  
✅ Brandon Ingram 3PM 1.5: model under 56% → 0  
❌ Trey Murphy III PTS 16.5: model over 56% → 13  
❌ Jakob Poeltl REB 8.5: model over 56% → 5  
✅ Jalen Smith REB 7.5: model under 56% → 5  
✅ Quentin Grimes PRA 18.5: model under 56% → 14  
❌ Aday Mara PRA 21.5: model over 56% → 11  
✅ OG Anunoby PTS 17.5: model under 56% → 10  
❌ Karl-Anthony Towns PTS 20.5: model under 56% → 23  
❌ Desmond Bane REB 3.5: model under 56% → 5  
❌ Jordan Goodwin AST 2.5: model over 56% → 1  
❌ LaMelo Ball REB 4.5: model over 56% → 3  
❌ Jake LaRavia PRA 12.5: model under 56% → 16  
❌ Duncan Robinson PRA 19.5: model over 56% → 14  
✅ Grayson Allen REB 3.5: model under 56% → 1  
✅ Jalen Brunson PRA 36.5: model under 56% → 33  
✅ Julian Champagnie REB 5.5: model under 55% → 5  
❌ Lauri Markkanen REB 5.5: model over 55% → 4  
✅ Anthony Black 3PM 1.5: model under 55% → 1  
✅ Rudy Gobert REB 9.5: model over 55% → 10  
❌ Daniss Jenkins 3PM 2.5: model under 55% → 3  
✅ Jalen Suggs 3PM 1.5: model over 55% → 3  
❌ Kevin Huerter 3PM 1.5: model under 55% → 3  
❌ Meleek Thomas 3PM 1.5: model under 55% → 3  
✅ Noah Clowney 3PM 1.5: model under 55% → 1  
✅ Walker Kessler PRA 24.5: model under 55% → 23  
✅ Immanuel Quickley PTS 18.5: model over 55% → 30  
✅ Immanuel Quickley 3PM 2.5: model over 55% → 4  
❌ Kyshawn George PTS 14.5: model under 55% → 18  
❌ Isaiah Stewart 3PM 0.5: model over 55% → 0  
❌ Dillon Brooks REB 3.5: model over 55% → 0  
❌ Matas Buzelis REB 4.5: model over 55% → 2  
✅ Evan Mobley AST 2.5: model over 55% → 4  
❌ Devin Vassell PTS 12.5: model over 55% → 8  
✅ Jaden McDaniels PRA 26.5: model over 55% → 36  
✅ Darius Garland 3PM 2.5: model under 55% → 2  
✅ Fred VanVleet PTS 11.5: model under 55% → 9  
❌ Domantas Sabonis AST 3.5: model over 55% → 3  
❌ Brandon Miller AST 3.5: model under 55% → 4  
✅ Desmond Bane 3PM 3.5: model under 55% → 2  
❌ Ace Bailey REB 4.5: model over 55% → 3  
❌ Kevin Durant AST 3.5: model over 55% → 3  
✅ Jarrett Allen REB 7.5: model under 55% → 7  
❌ Day'Ron Sharpe PRA 21.5: model under 55% → 26  
✅ Kenrich Williams REB 4.5: model under 55% → 4  
❌ Amen Thompson PTS 15.5: model under 55% → 16  
❌ Donovan Mitchell PTS 22.5: model under 55% → 26  
✅ OG Anunoby PRA 25.5: model under 55% → 14  
❌ Dillon Brooks PRA 25.5: model over 55% → 8  
❌ Bilal Coulibaly REB 2.5: model under 55% → 4  
✅ Yaxel Lendeborg 3PM 1.5: model under 55% → 0  
✅ Dillon Brooks AST 2.5: model under 55% → 2  
✅ Derrick White PTS 14.5: model under 55% → 11  
✅ Josh Hart REB 6.5: model over 55% → 7  
❌ Jalen Green PTS 15.5: model under 55% → 23  
✅ Amen Thompson PRA 25.5: model under 55% → 25  
❌ Jalen Green PRA 22.5: model under 55% → 32  
✅ Max Strus 3PM 1.5: model over 55% → 2  
✅ Miles Bridges PTS 14.5: model over 54% → 26  
✅ Darius Garland PTS 18.5: model under 54% → 16  
❌ Shai Gilgeous-Alexander AST 5.5: model over 54% → 4  
✅ Jaden McDaniels PTS 16.5: model over 54% → 24  
✅ Mikal Bridges 3PM 1.5: model over 54% → 4  
❌ Duncan Robinson PTS 14.5: model over 54% → 11  
❌ Stephon Castle PRA 31.5: model over 54% → 29  
❌ Darius Acuff Jr. 3PM 2.5: model over 54% → 1  
❌ Isaiah Hartenstein PRA 21.5: model over 54% → 20  
❌ Ayo Dosunmu PRA 27.5: model over 54% → 24  
❌ Allen Graves PRA 16.5: model under 54% → 22  
✅ Stephon Castle AST 7.5: model over 54% → 10  
✅ Max Strus AST 2.5: model under 54% → 2  
✅ Jaden McDaniels AST 3.5: model over 54% → 4  
❌ Jalen Smith PTS 11.5: model under 54% → 13  
❌ Ja'Kobe Walter REB 4.5: model under 54% → 8  
✅ Pelle Larsson AST 2.5: model over 54% → 3  
✅ Kevin Durant REB 4.5: model under 54% → 1  
✅ Julian Champagnie PRA 17.5: model over 54% → 19  
❌ Day'Ron Sharpe AST 3.5: model under 54% → 4  
✅ Jared McCain PRA 18.5: model over 54% → 29  
✅ Cam Spencer AST 7.5: model under 54% → 3  
✅ Grayson Allen PRA 21.5: model over 54% → 33  
✅ Jonathan Kuminga REB 5.5: model over 54% → 7  
✅ Jake LaRavia 3PM 0.5: model over 54% → 2  
✅ Kenrich Williams PRA 14.5: model over 54% → 19  
✅ Neemias Queta REB 7.5: model under 54% → 5  
❌ Allen Graves REB 5.5: model under 54% → 9  
✅ Miles Bridges REB 6.5: model under 54% → 5  
❌ Ryan Rollins REB 4.5: model under 54% → 5  
✅ Jusuf Nurkic AST 4.5: model over 54% → 8  
❌ Noah Clowney REB 3.5: model under 54% → 7  
✅ Grayson Allen PTS 14.5: model over 54% → 28  
❌ Jalen Smith 3PM 1.5: model over 54% → 1  
❌ Karl-Anthony Towns PRA 37.5: model under 54% → 42  
✅ Derrick White AST 4.5: model over 54% → 5  
❌ Kevin Durant 3PM 1.5: model over 54% → 0  
✅ Ajay Mitchell PRA 24.5: model under 53% → 18  
✅ Kevin Durant PRA 29.5: model under 53% → 20  
✅ Jonathan Kuminga PTS 15.5: model over 53% → 20  
✅ Trey Murphy III 3PM 2.5: model over 53% → 3  
❌ Julian Champagnie 3PM 2.5: model under 53% → 4  
✅ Zach LaVine AST 2.5: model under 53% → 0  
✅ Peyton Watson REB 3.5: model under 53% → 3  
❌ Cam Spencer PRA 26.5: model under 53% → 33  
❌ Kyshawn George REB 4.5: model under 53% → 6  
✅ Ajay Mitchell REB 3.5: model under 53% → 2  
❌ Dillon Brooks PTS 19.5: model over 53% → 6  
✅ Brandon Miller PRA 30.5: model under 53% → 16  
✅ Cedric Coward 3PM 2.5: model under 53% → 1  
❌ Mikal Bridges PRA 20.5: model under 53% → 27  
❌ Trey Lyles REB 5.5: model over 53% → 4  
✅ Alex Sarr REB 5.5: model under 53% → 5  
✅ Ajay Mitchell PTS 16.5: model under 53% → 12  
❌ Trae Young PTS 15.5: model over 53% → 13  
✅ Jabari Smith Jr. PTS 13.5: model under 53% → 13  
❌ De'Andre Hunter PTS 14.5: model over 53% → 12  
✅ Michael Porter Jr. PTS 19.5: model over 53% → 24  
✅ Naz Reid PRA 29.5: model under 53% → 28  
❌ Daniss Jenkins REB 3.5: model over 53% → 1  
❌ Brandin Podziemski AST 3.5: model under 53% → 4  
❌ Amen Thompson AST 3.5: model under 53% → 4  
✅ OG Anunoby 3PM 2.5: model under 53% → 1  
❌ AJ Dybantsa PRA 24.5: model under 53% → 26  
✅ Josh Giddey AST 7.5: model over 53% → 10  
✅ Devin Booker PTS 26.5: model over 53% → 34  
❌ Josh Hart PRA 20.5: model over 53% → 20  
❌ Jeremiah Fears REB 3.5: model under 53% → 7  
✅ Trae Young AST 7.5: model over 53% → 10  
✅ Sam Merrill 3PM 1.5: model over 53% → 2  
❌ Brandin Podziemski PRA 23.5: model under 53% → 24  
❌ Cedric Coward AST 3.5: model over 53% → 0  
✅ Keyonte George AST 6.5: model under 53% → 5  
✅ Mitchell Robinson REB 6.5: model over 53% → 7  
✅ Brandon Miller 3PM 3.5: model under 53% → 1  
❌ Isaiah Hartenstein AST 3.5: model under 53% → 4  
✅ Darius Acuff Jr. REB 3.5: model under 53% → 3  
❌ Josh Giddey REB 6.5: model under 53% → 10  
❌ Zach LaVine 3PM 2.5: model under 52% → 5  
❌ Darius Garland AST 6.5: model under 52% → 7  
❌ Tristan da Silva REB 3.5: model under 52% → 4  
✅ Alex Sarr PRA 16.5: model over 52% → 25  
✅ Bones Hyland PRA 24.5: model under 52% → 15  
✅ Mikal Bridges REB 3.5: model over 52% → 5  
✅ Devin Booker PRA 36.5: model over 52% → 47  
❌ Victor Wembanyama REB 12.5: model under 52% → 13  
✅ Ryan Rollins PRA 24.5: model over 52% → 31  
❌ Ryan Rollins PTS 15.5: model under 52% → 19  
✅ Brandon Miller PTS 21.5: model under 52% → 7  
✅ Tre Jones PRA 17.5: model over 52% → 22  
❌ Jaden McDaniels 3PM 1.5: model under 52% → 2  
✅ Luka Doncic 3PM 3.5: model over 52% → 6  
✅ Lauri Markkanen 3PM 2.5: model over 52% → 3  
✅ Moussa Diabate REB 10.5: model under 52% → 4  
❌ Brook Lopez AST 1.5: model under 52% → 2  
❌ Danny Wolf 3PM 1.5: model over 52% → 1  
❌ Herbert Jones AST 1.5: model over 52% → 0  
✅ Jalen Smith PRA 20.5: model under 52% → 18  
✅ Jabari Smith Jr. AST 1.5: model under 52% → 1  
❌ Grayson Allen AST 3.5: model under 52% → 4  
✅ Neemias Queta PRA 20.5: model under 52% → 10  
❌ Paul George AST 3.5: model over 52% → 1  
❌ LaMelo Ball PTS 21.5: model under 52% → 28  
✅ Naz Reid PTS 17.5: model under 52% → 14  
✅ Matas Buzelis PTS 14.5: model under 52% → 12  
❌ Victor Wembanyama PRA 46.5: model over 51% → 44  
❌ Mitchell Robinson PRA 13.5: model over 51% → 11  
❌ Devin Booker 3PM 2.5: model under 51% → 6  
✅ Ausar Thompson PRA 25.5: model over 51% → 35  
❌ Mikel Brown Jr. 3PM 2.5: model under 51% → 4  
❌ Jalen Green REB 3.5: model under 51% → 5  
❌ Naz Reid AST 2.5: model under 51% → 6  
✅ RJ Barrett REB 6.5: model over 51% → 8  
❌ Naz Reid 3PM 2.5: model under 51% → 3  
❌ Kel'el Ware REB 10.5: model over 51% → 8  
✅ Josh Hart AST 4.5: model over 51% → 8  
✅ Ryan Kalkbrenner REB 4.5: model over 51% → 13  
✅ Paul George REB 4.5: model under 51% → 1  
❌ De'Andre Hunter PRA 21.5: model over 51% → 21  
✅ Duncan Robinson AST 2.5: model under 51% → 2  
✅ Grant Williams 3PM 1.5: model over 51% → 3  
✅ Dylan Harper AST 4.5: model under 51% → 4  
❌ Karl-Anthony Towns REB 12.5: model under 51% → 15  
✅ Trey Murphy III REB 4.5: model over 51% → 5  
✅ LaMelo Ball PRA 33.5: model over 51% → 39  
❌ De'Andre Hunter REB 4.5: model under 51% → 6  
✅ Paul George 3PM 2.5: model over 51% → 5  
✅ Josh Hart 3PM 1.5: model under 51% → 1  
❌ Tristan da Silva 3PM 2.5: model under 51% → 3  
❌ Kenrich Williams 3PM 1.5: model over 51% → 1  
✅ Michael Porter Jr. REB 6.5: model under 51% → 6  
❌ John Collins REB 5.5: model under 51% → 13  
❌ Kel'el Ware PTS 14.5: model under 51% → 27  
❌ Jalen Green 3PM 1.5: model under 51% → 2  
❌ Mikel Brown Jr. AST 3.5: model under 51% → 4  
✅ Jared McCain PTS 14.5: model over 51% → 23  
✅ Jayson Tatum AST 6.5: model over 51% → 11  
✅ Carter Bryant REB 3.5: model under 51% → 0  
✅ Quentin Grimes 3PM 1.5: model over 51% → 3  
❌ Daniss Jenkins PTS 16.5: model over 51% → 15  
❌ Saddiq Bey 3PM 1.5: model under 51% → 2  
✅ Stephon Castle REB 5.5: model under 51% → 4  
✅ Jake LaRavia AST 1.5: model over 51% → 3  
❌ Julius Randle AST 3.5: model over 51% → 3  
❌ Stephen Curry AST 3.5: model under 51% → 7  
❌ Brandin Podziemski PTS 14.5: model over 51% → 14  
✅ Cam Spencer 3PM 2.5: model under 51% → 2  
❌ AJ Dybantsa AST 2.5: model over 51% → 2  
❌ Naz Reid REB 8.5: model over 51% → 8  
✅ Trae Young PRA 26.5: model under 51% → 25  
✅ Zach LaVine PTS 17.5: model over 50% → 24  
❌ Karl-Anthony Towns 3PM 1.5: model under 50% → 2  
❌ Ayo Dosunmu REB 4.5: model over 50% → 4  
❌ Precious Achiuwa REB 5.5: model under 50% → 11  
❌ Norman Powell PTS 17.5: model under 50% → 24  
❌ Jared McCain 3PM 2.5: model under 50% → 4  
❌ Kris Murray 3PM 0.5: model over 50% → 0  
❌ Brook Lopez PRA 16.5: model over 50% → 13  
✅ Brook Lopez REB 4.5: model under 50% → 2  
✅ Jonathan Kuminga 3PM 1.5: model over 50% → 3  
❌ Keyonte George 3PM 2.5: model over 50% → 0  
✅ John Collins 3PM 1.5: model under 50% → 1  
❌ Ausar Thompson AST 5.5: model over 50% → 4  
✅ Kyshawn George AST 3.5: model over 50% → 6  
✅ Stephen Curry 3PM 3.5: model under 50% → 2  
❌ Josh Giddey PRA 25.5: model under 50% → 33  
✅ Immanuel Quickley REB 4.5: model under 50% → 1  
✅ Kris Murray REB 3.5: model under 50% → 2  
❌ Matas Buzelis PRA 21.5: model over 50% → 15  
❌ Zach LaVine PRA 23.5: model under 50% → 26  
❌ Jalen Brunson AST 6.5: model over 50% → 4  
✅ Zach Edey REB 7.5: model under 50% → 6  
❌ Ayo Dosunmu PTS 19.5: model over 50% → 16  
✅ LaMelo Ball AST 7.5: model over 50% → 8  
❌ OG Anunoby REB 5.5: model over 50% → 2  

### NBA game lines
_372 graded · model's side on every line; edges are paper-traded below_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |     174 | 58%              |
| spread |      99 | 58%              |
| total  |      99 | 54%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       58 |     0.6765 |     25 |     4.4 | +17.7%    |
| since it started | shadow    |       58 |     0.6822 |     11 |     2   | +18.2%    |
| all logged lines | live      |      198 |     0.6856 |    107 |     6.6 | +6.1%     |
| all logged lines | shadow    |      198 |     0.6833 |     46 |     8.4 | +18.3%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

### 📒 NBA paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-18) | 32 | 20–12 | +5.6 | +17.4% |
|   · props | 13 | 8–5 | +0.8 | +5.9% |
|   · game lines | 19 | 12–7 | +4.8 | +25.2% |
| All graded | 673 | 349–324 | -16.0 | -2.4% |
|   · props | 537 | 280–257 | -20.2 | -3.8% |
|   · game lines | 136 | 69–67 | +4.2 | +3.1% |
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
⏳ 2026-12-19 6-leg @ 25.33x: waiting on scores
⏳ 2026-12-19 6-leg @ 9.03x: waiting on scores
⏳ 2026-12-19 1-leg @ 1.602x: waiting on scores
⏳ 2026-12-19 1-leg @ 2.0x: waiting on scores
⏳ 2026-12-19 1-leg @ 1.98x: waiting on scores
⏳ 2026-12-19 1-leg @ 1.885x: waiting on scores
⏳ 2026-12-19 1-leg @ 1.87x: waiting on scores
⏳ 2026-12-19 1-leg @ 2.18x: waiting on scores
⏳ 2026-12-19 1-leg @ 1.73x: waiting on scores
⏳ 2026-12-19 1-leg @ 3.04x: waiting on scores
⏳ 2026-12-19 1-leg @ 3.28x: waiting on scores
⏳ 2026-12-19 1-leg @ 2.92x: waiting on scores
⏳ 2026-12-19 1-leg @ 10.2x: waiting on scores
⏳ 2026-12-19 1-leg @ 1.236x: waiting on scores
⏳ 2026-12-19 1-leg @ 1.203x: waiting on scores
⏳ 2026-12-19 1-leg @ 1.41x: waiting on scores
⏳ 2026-12-19 15-leg @ 18.43x: waiting on scores

