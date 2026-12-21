## NBA grading
### Projections vs. box scores (players projected 18+ min)
_Targets: over median ≈ 50%, inside 80% range ≈ 80%, inside 90% range ≈ 90% (85% at least) · avg miss: lower is better._

| stat   |   players | over_median   | inside_80   | inside_90   |   avg_miss |
|:-------|----------:|:--------------|:------------|:------------|-----------:|
| PTS    |      2372 | 46%           | 82%         | 89%         |        5   |
| REB    |      2372 | 50%           | 88%         | 95%         |        2   |
| AST    |      2372 | 47%           | 91%         | 96%         |        1.5 |
| 3PM    |      2372 | 49%           | 94%         | 98%         |        1   |
| PRA    |      2372 | 47%           | 82%         | 91%         |        6.3 |

### Your logged lines (model's side)
_5232 graded · 232 void (didn't play) · pushes excluded · units = 1 unit on the model's side at your multipliers_

| bucket   |   lines | model_hit   |   units |   priced |
|:---------|--------:|:------------|--------:|---------:|
| ⚪ <55%   |    1765 | 50%         | -202.59 |     1764 |
| 🟡 55–60% |    1466 | 53%         | -119.32 |     1464 |
| 🟢 60%+   |    2001 | 59%         | -112.98 |     1909 |

#### Model alone vs. market-adjusted (50/50 mix)
_Market-adjusted = half model, half Underdog's no-vig price, as a fixed yardstick (the line bot now uses the learned mix below). NBA props stay tracking only until one of these makes money over a few weeks._

**Model alone**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   2429 | 52%   | -169.5  | -7.0%     |
| EV > +5%  |   1571 | 53%   |  -68.44 | -4.4%     |
| EV > +10% |    925 | 52%   |  -52.49 | -5.7%     |

**Market-adjusted**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |    919 | 55%   |  -15.15 | -1.6%     |
| EV > +5%  |    309 | 55%   |   -0.87 | -0.3%     |
| EV > +10% |    107 | 58%   |    3.85 | +3.6%     |

#### How much the % trusts the model vs. Underdog (learned)
_Exponential weights over 5232 graded priced lines, recent lines count more; overall 81% market. Lower log loss = better forecasts._

| stat     |   lines | market   | model   | log loss model / market   |
|:---------|--------:|:---------|:--------|:--------------------------|
| assists  |     986 | 67%      | 33%     | 0.660 / 0.656             |
| points   |     790 | 79%      | 21%     | 0.701 / 0.689             |
| pra      |    1152 | 86%      | 14%     | 0.708 / 0.687             |
| ra       |      27 | 59%      | 41%     | 0.603 / 0.601             |
| rebounds |    1198 | 70%      | 30%     | 0.689 / 0.682             |
| steals   |      17 | 65%      | 35%     | 0.681 / 0.627             |
| stocks   |       8 | 60%      | 40%     | 0.647 / 0.638             |
| threes   |    1054 | 84%      | 16%     | 0.684 / 0.675             |


**🧪 Shadow `nba_star_out`:** NBA props when a teammate star has no Underdog line: 90% market instead of the learned mix · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      110 |     0.6809 |      3 |    -1.2 | -41.0%    |
| since it started | shadow    |      110 |     0.6788 |      0 |     0   | –         |
| all logged lines | live      |      423 |     0.6708 |     10 |     1.5 | +14.6%    |
| all logged lines | shadow    |      423 |     0.6708 |      0 |     0   | –         |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**Sun Dec 20 results:** model 209–222 · 🟢 96–88 · -78.52 units
✅ Kobe Sanders PRA 17.5: model under 94% → 11  
✅ Jamal Shead REB 3.5: model under 87% → 0  
✅ Kobe Sanders REB 3.5: model under 84% → 0  
❌ Max Strus PRA 19.5: model under 81% → 32  
✅ Kobe Sanders AST 2.5: model under 80% → 2  
❌ Ryan Dunn REB 5.5: model under 77% → 6  
✅ Max Strus AST 3.5: model under 75% → 2  
✅ Shai Gilgeous-Alexander PRA 34.5: model over 75% → 46  
✅ Brandon Ingram PRA 29.5: model under 75% → 27  
✅ Bennett Stirtz 3PM 1.5: model over 74% → 3  
✅ Max Strus REB 5.5: model under 74% → 5  
❌ Brandon Ingram PTS 20.5: model under 74% → 22  
❌ Yaxel Lendeborg PRA 32.5: model under 74% → 36  
✅ Kenrich Williams PRA 14.5: model over 73% → 18  
✅ Ryan Dunn PRA 12.5: model under 73% → 10  
❌ Paul George PRA 26.5: model under 73% → 36  
✅ Jordan Goodwin PRA 18.5: model under 73% → 16  
❌ Ivica Zubac PRA 28.5: model under 73% → 30  
❌ Andrew Nembhard REB 3.5: model under 72% → 5  
❌ Brice Sensabaugh 3PM 1.5: model over 72% → 1  
❌ Ivica Zubac REB 11.5: model under 72% → 13  
✅ Kel'el Ware 3PM 0.5: model over 71% → 2  
✅ Alperen Sengun AST 7.5: model under 71% → 7  
✅ Precious Achiuwa REB 7.5: model under 71% → 5  
✅ Ryan Conwell REB 2.5: model under 71% → 0  
❌ Max Strus 3PM 2.5: model under 70% → 7  
❌ Ivica Zubac PTS 14.5: model under 70% → 16  
❌ Darius Garland PRA 30.5: model under 70% → 34  
✅ Marcus Smart 3PM 1.5: model under 70% → 0  
❌ Carter Bryant REB 4.5: model under 70% → 7  
❌ Charles Bassey REB 7.5: model under 70% → 13  
❌ Jusuf Nurkic PRA 20.5: model over 69% → 18  
✅ Brandon Ingram REB 5.5: model under 69% → 3  
❌ Zion Williamson 3PM 0.5: model under 69% → 1  
❌ Yaxel Lendeborg PTS 19.5: model under 69% → 26  
❌ Aday Mara REB 7.5: model over 69% → 7  
❌ Derrick White PRA 22.5: model under 69% → 28  
✅ Ivica Zubac AST 2.5: model under 69% → 1  
✅ AJ Dybantsa PRA 29.5: model under 69% → 25  
❌ Paul George PTS 17.5: model under 69% → 30  
❌ Brice Sensabaugh PTS 12.5: model over 69% → 9  
❌ Darius Garland AST 7.5: model under 69% → 13  
✅ Shai Gilgeous-Alexander AST 5.5: model over 68% → 6  
✅ Aaron Nesmith REB 4.5: model under 68% → 4  
✅ Ace Bailey PTS 12.5: model over 68% → 24  
❌ Derrick White 3PM 2.5: model under 68% → 3  
❌ Jayson Tatum PRA 41.5: model under 68% → 48  
✅ Kyshawn George REB 5.5: model under 68% → 3  
✅ Immanuel Quickley PRA 24.5: model over 68% → 26  
✅ Kobe Sanders 3PM 1.5: model under 68% → 1  
✅ Jamal Shead PRA 19.5: model under 68% → 16  
✅ Yaxel Lendeborg REB 7.5: model under 68% → 6  
✅ Kel'el Ware PRA 29.5: model under 67% → 28  
✅ Jeremiah Fears 3PM 0.5: model over 67% → 2  
❌ Aday Mara PRA 22.5: model over 67% → 21  
❌ Aaron Nesmith PRA 21.5: model under 67% → 22  
✅ Ace Bailey PRA 19.5: model over 67% → 28  
❌ Stephen Curry PRA 34.5: model under 67% → 39  
✅ Jordan Goodwin REB 5.5: model under 67% → 2  
✅ Alex Sarr 3PM 0.5: model over 67% → 2  
✅ Jamal Shead 3PM 1.5: model under 67% → 1  
✅ Onyeka Okongwu 3PM 1.5: model over 67% → 6  
❌ Mikel Brown Jr. PRA 24.5: model under 67% → 32  
❌ Alex Sarr REB 6.5: model under 67% → 9  
✅ AJ Dybantsa PTS 18.5: model under 66% → 10  
✅ Julius Randle PTS 23.5: model under 66% → 15  
❌ Jayson Tatum PTS 26.5: model under 66% → 35  
✅ Darius Garland PTS 20.5: model under 66% → 18  
✅ Allen Graves 3PM 1.5: model under 66% → 0  
❌ Cedric Coward PTS 21.5: model under 66% → 31  
❌ Evan Mobley REB 8.5: model under 66% → 9  
✅ Keyonte George AST 5.5: model over 66% → 12  
✅ Julius Randle PRA 34.5: model under 66% → 31  
✅ Dylan Harper 3PM 1.5: model under 66% → 0  
❌ Pascal Siakam PRA 31.5: model under 66% → 32  
✅ Tari Eason 3PM 0.5: model over 65% → 3  
❌ Evan Mobley 3PM 1.5: model under 65% → 2  
❌ Mikel Brown Jr. PTS 17.5: model under 65% → 20  
❌ Trey Murphy III AST 2.5: model over 65% → 2  
✅ Brandin Podziemski REB 5.5: model under 65% → 5  
❌ Ryan Dunn AST 1.5: model under 65% → 2  
✅ Brandin Podziemski AST 4.5: model under 65% → 3  
❌ Pelle Larsson REB 3.5: model under 65% → 4  
❌ Alperen Sengun PRA 37.5: model under 65% → 43  
❌ Pascal Siakam PTS 22.5: model under 65% → 24  
❌ Obi Toppin REB 4.5: model under 65% → 7  
✅ Yaxel Lendeborg AST 4.5: model under 65% → 4  
❌ Kingston Flemings 3PM 0.5: model over 65% → 0  
❌ Jalen Green AST 3.5: model under 65% → 5  
✅ Lauri Markkanen PTS 17.5: model over 64% → 20  
❌ Giannis Antetokounmpo 3PM 0.5: model under 64% → 1  
❌ Cedric Coward PRA 32.5: model under 64% → 40  
✅ Aaron Nesmith AST 2.5: model under 64% → 2  
❌ Brice Sensabaugh PRA 19.5: model over 64% → 11  
✅ Giannis Antetokounmpo REB 12.5: model under 64% → 10  
✅ Peyton Watson 3PM 1.5: model under 64% → 0  
✅ Day'Ron Sharpe REB 9.5: model under 64% → 6  
✅ Sam Merrill 3PM 2.5: model under 64% → 2  
❌ Svi Mykhailiuk 3PM 1.5: model over 64% → 1  
❌ Shai Gilgeous-Alexander 3PM 1.5: model over 64% → 0  
✅ Keyonte George PRA 28.5: model over 64% → 39  
❌ Zach LaVine REB 3.5: model under 64% → 4  
✅ Bobby Portis 3PM 1.5: model under 64% → 1  
❌ Isaiah Hartenstein AST 3.5: model over 64% → 3  
✅ Devin Vassell 3PM 1.5: model over 64% → 3  
❌ Devin Booker PRA 37.5: model under 64% → 49  
✅ Paul George AST 3.5: model under 63% → 2  
❌ Darius Garland REB 2.5: model under 63% → 3  
✅ Derik Queen AST 2.5: model under 63% → 1  
❌ Aaron Nesmith PTS 14.5: model under 63% → 16  
✅ Stephon Castle 3PM 1.5: model over 63% → 2  
✅ Kelly Oubre Jr. REB 4.5: model under 63% → 1  
❌ Alperen Sengun PTS 21.5: model under 63% → 26  
❌ Herbert Jones 3PM 0.5: model over 63% → 0  
❌ Victor Wembanyama AST 2.5: model over 63% → 1  
❌ Darius Acuff Jr. AST 7.5: model under 63% → 13  
✅ Brandin Podziemski PTS 17.5: model under 63% → 15  
❌ Derrick White PTS 13.5: model under 63% → 16  
❌ Derrick White REB 3.5: model under 63% → 5  
✅ Lauri Markkanen PRA 25.5: model over 63% → 31  
❌ Stephen Curry PTS 25.5: model under 63% → 31  
✅ Ace Bailey 3PM 1.5: model over 63% → 5  
✅ Cam Spencer PRA 28.5: model under 63% → 24  
❌ Darius Acuff Jr. PRA 35.5: model under 62% → 41  
❌ Giannis Antetokounmpo PTS 28.5: model under 62% → 33  
❌ Miles Bridges PTS 16.5: model under 62% → 19  
✅ AJ Dybantsa 3PM 1.5: model under 62% → 0  
✅ Pascal Siakam REB 5.5: model under 62% → 5  
✅ Brandin Podziemski PRA 26.5: model under 62% → 23  
❌ Davion Mitchell AST 8.5: model under 62% → 9  
❌ Devin Booker PTS 28.5: model under 62% → 35  
✅ Donovan Mitchell REB 4.5: model under 62% → 2  
❌ Brandon Ingram 3PM 1.5: model under 62% → 3  
❌ Zuby Ejiofor REB 4.5: model over 62% → 1  
❌ Mikel Brown Jr. REB 2.5: model under 62% → 8  
✅ RJ Barrett AST 3.5: model over 62% → 4  
✅ Klay Thompson PTS 14.5: model under 62% → 11  
❌ Giannis Antetokounmpo PRA 45.5: model under 62% → 49  
✅ Jabari Smith Jr. REB 6.5: model under 62% → 4  
✅ Derik Queen PRA 19.5: model under 62% → 19  
✅ Miles Bridges REB 6.5: model under 62% → 6  
✅ Kyshawn George PRA 25.5: model under 62% → 22  
✅ Pascal Siakam AST 3.5: model under 62% → 3  
✅ Jared McCain PRA 21.5: model over 62% → 28  
✅ Kevin Durant PTS 22.5: model under 62% → 21  
❌ Julius Randle AST 4.5: model under 62% → 8  
✅ Mikel Brown Jr. AST 4.5: model under 61% → 4  
✅ Kyshawn George AST 4.5: model under 61% → 1  
✅ Luguentz Dort 3PM 1.5: model over 61% → 3  
✅ Immanuel Quickley REB 4.5: model under 61% → 1  
✅ Cam Spencer PTS 17.5: model under 61% → 11  
✅ Pelle Larsson 3PM 0.5: model over 61% → 1  
❌ Devin Booker REB 3.5: model under 61% → 9  
✅ Klay Thompson PRA 18.5: model under 61% → 14  
✅ Fred VanVleet 3PM 1.5: model over 61% → 6  
✅ Stephen Curry REB 3.5: model under 61% → 2  
❌ Miles Bridges PRA 25.5: model under 61% → 26  
✅ Ryan Rollins 3PM 1.5: model over 61% → 4  
❌ Trey Murphy III PRA 24.5: model over 61% → 24  
✅ Jeremiah Fears REB 4.5: model under 61% → 3  
❌ Trae Young REB 2.5: model under 61% → 3  
✅ Paul George REB 4.5: model under 61% → 4  
❌ Derrick White AST 4.5: model under 61% → 7  
❌ Devin Vassell AST 3.5: model under 61% → 5  
✅ De'Andre Hunter 3PM 1.5: model over 61% → 3  
✅ Shai Gilgeous-Alexander REB 3.5: model over 61% → 6  
✅ Kelly Oubre Jr. PTS 13.5: model under 61% → 12  
❌ Darius Acuff Jr. PTS 24.5: model under 61% → 25  
❌ Ausar Thompson AST 5.5: model under 61% → 7  
❌ Andrew Nembhard PRA 24.5: model under 61% → 36  
❌ Domantas Sabonis REB 11.5: model under 61% → 15  
❌ James Harden PRA 30.5: model under 61% → 34  
❌ Daniss Jenkins 3PM 2.5: model under 60% → 4  
✅ Dylan Harper PTS 19.5: model under 60% → 13  
❌ Ryan Rollins PTS 15.5: model under 60% → 24  
✅ Zion Williamson AST 3.5: model under 60% → 3  
✅ Dylan Harper PRA 29.5: model under 60% → 27  
❌ Bam Adebayo 3PM 1.5: model under 60% → 2  
✅ Keyonte George PTS 19.5: model over 60% → 21  
❌ Aday Mara PTS 12.5: model over 60% → 12  
✅ Cam Spencer AST 7.5: model under 60% → 7  
❌ Stephen Curry AST 4.5: model under 60% → 6  
❌ Derik Queen REB 6.5: model under 60% → 10  
❌ Evan Mobley AST 2.5: model over 60% → 1  
❌ Yves Missi REB 6.5: model under 60% → 9  
✅ Peyton Watson PRA 14.5: model over 60% → 20  
✅ Aaron Nesmith 3PM 1.5: model over 60% → 3  
❌ Ryan Conwell 3PM 1.5: model over 60% → 1  
❌ Stephen Curry 3PM 4.5: model under 60% → 6  
✅ Evan Mobley PTS 16.5: model under 60% → 13  
✅ Carter Bryant 3PM 1.5: model under 60% → 1  
❌ James Harden PTS 19.5: model under 60% → 22  
✅ Jaylen Wells AST 1.5: model under 59% → 0  
❌ Kenrich Williams REB 4.5: model over 59% → 2  
✅ Payton Pritchard PTS 13.5: model under 59% → 12  
❌ Kyshawn George 3PM 2.5: model under 59% → 3  
❌ Cam Spencer REB 3.5: model under 59% → 6  
✅ Darius Garland 3PM 2.5: model under 59% → 1  
❌ Alex Sarr PRA 19.5: model under 59% → 22  
✅ James Harden REB 4.5: model under 59% → 4  
✅ Trey Murphy III 3PM 2.5: model over 59% → 5  
❌ Jalen Green PRA 22.5: model under 59% → 25  
✅ Evan Mobley PRA 27.5: model under 59% → 23  
✅ Kenrich Williams 3PM 1.5: model over 59% → 2  
✅ Donovan Mitchell PRA 34.5: model under 59% → 34  
✅ Devin Booker 3PM 2.5: model under 59% → 1  
✅ Onyeka Okongwu PRA 25.5: model over 59% → 43  
✅ Kevin Durant PRA 30.5: model under 59% → 24  
✅ Jalen Green PTS 15.5: model under 59% → 15  
❌ Allen Graves REB 5.5: model under 59% → 6  
✅ Devin Booker AST 4.5: model over 59% → 5  
❌ Duncan Robinson AST 2.5: model under 59% → 6  
✅ Onyeka Okongwu AST 2.5: model over 59% → 5  
❌ James Harden AST 6.5: model under 58% → 8  
❌ Egor Demin PRA 14.5: model under 58% → 27  
❌ Donovan Mitchell PTS 25.5: model under 58% → 28  
✅ Brandon Ingram AST 3.5: model under 58% → 2  
✅ Jared McCain 3PM 2.5: model over 58% → 5  
❌ Ryan Rollins PRA 24.5: model under 58% → 36  
✅ Jared McCain PTS 16.5: model over 58% → 25  
❌ Kris Murray PRA 12.5: model under 58% → 15  
❌ Paul George 3PM 2.5: model under 58% → 6  
✅ Isaiah Hartenstein PRA 25.5: model over 58% → 29  
❌ Bobby Portis REB 4.5: model under 58% → 9  
❌ Alperen Sengun REB 8.5: model under 58% → 10  
✅ Cedric Coward REB 7.5: model under 58% → 6  
✅ Payton Pritchard 3PM 1.5: model over 58% → 2  
❌ Isaiah Joe 3PM 2.5: model over 58% → 0  
✅ Victor Wembanyama 3PM 2.5: model under 58% → 0  
❌ Brook Lopez 3PM 1.5: model under 58% → 3  
✅ Immanuel Quickley PTS 19.5: model under 58% → 18  
❌ Brice Sensabaugh REB 3.5: model over 58% → 2  
✅ Onyeka Okongwu REB 7.5: model over 58% → 10  
❌ Andrew Nembhard AST 7.5: model under 57% → 10  
❌ Bam Adebayo PRA 32.5: model under 57% → 47  
❌ Zach LaVine AST 2.5: model under 57% → 3  
❌ Amen Thompson REB 6.5: model under 57% → 8  
✅ Bam Adebayo AST 3.5: model under 57% → 2  
❌ Julius Randle REB 6.5: model under 57% → 8  
✅ Onyeka Okongwu PTS 14.5: model over 57% → 28  
❌ Jusuf Nurkic REB 8.5: model over 57% → 8  
✅ Klay Thompson 3PM 3.5: model under 57% → 3  
❌ Trae Young 3PM 2.5: model under 57% → 5  
✅ Ausar Thompson REB 8.5: model under 57% → 8  
❌ Giannis Antetokounmpo AST 5.5: model under 57% → 6  
✅ Dejounte Murray AST 4.5: model over 57% → 5  
✅ Davion Mitchell PRA 24.5: model under 57% → 22  
❌ Andrew Nembhard PTS 13.5: model under 57% → 21  
❌ Devin Vassell REB 4.5: model under 57% → 6  
❌ Dyson Daniels PRA 26.5: model over 57% → 19  
❌ Corey Kispert REB 3.5: model over 57% → 2  
❌ Kel'el Ware PTS 14.5: model under 57% → 20  
❌ Duncan Robinson REB 2.5: model under 57% → 3  
❌ Michael Porter Jr. REB 6.5: model under 57% → 11  
❌ Michael Porter Jr. 3PM 2.5: model over 57% → 0  
❌ Domantas Sabonis AST 3.5: model over 57% → 3  
✅ Shai Gilgeous-Alexander PTS 30.5: model over 57% → 34  
❌ Jeremiah Fears PTS 12.5: model over 57% → 12  
✅ Darius Acuff Jr. REB 3.5: model under 56% → 3  
❌ Brook Lopez REB 4.5: model under 56% → 8  
❌ T.J. McConnell PRA 15.5: model under 56% → 21  
✅ Jared McCain AST 2.5: model under 56% → 1  
✅ Tari Eason REB 5.5: model under 56% → 3  
✅ Lauri Markkanen 3PM 2.5: model over 56% → 3  
✅ Zach Edey PTS 10.5: model under 56% → 6  
❌ Pelle Larsson AST 2.5: model over 56% → 0  
❌ Kyshawn George PTS 15.5: model under 56% → 18  
❌ Stephon Castle PRA 30.5: model over 56% → 29  
❌ Jaylen Wells 3PM 1.5: model over 56% → 1  
✅ Payton Pritchard PRA 19.5: model under 56% → 18  
✅ Ryan Rollins AST 4.5: model over 56% → 5  
❌ Kyle Kuzma PTS 12.5: model over 56% → 7  
✅ Jarrett Allen PRA 22.5: model under 56% → 16  
❌ Stephon Castle PTS 17.5: model over 56% → 16  
✅ Isaiah Hartenstein REB 11.5: model over 56% → 16  
✅ Allen Graves PRA 15.5: model under 56% → 11  
✅ Duncan Robinson 3PM 2.5: model over 56% → 5  
❌ Trey Murphy III REB 4.5: model over 56% → 0  
❌ Isaiah Stewart REB 4.5: model under 56% → 5  
✅ Danny Wolf REB 5.5: model under 56% → 3  
✅ Jabari Smith Jr. PRA 21.5: model under 56% → 11  
❌ Alperen Sengun 3PM 0.5: model under 55% → 2  
✅ Isaiah Joe REB 2.5: model over 55% → 4  
✅ Dejounte Murray 3PM 1.5: model under 55% → 1  
❌ Nickeil Alexander-Walker 3PM 3.5: model over 55% → 3  
✅ Kevin Durant REB 4.5: model under 55% → 1  
❌ Zach LaVine PRA 23.5: model under 55% → 26  
❌ John Collins 3PM 1.5: model under 55% → 3  
✅ Isaiah Joe PRA 20.5: model under 55% → 11  
❌ Anthony Davis PTS 22.5: model under 55% → 23  
✅ Kyle Kuzma AST 2.5: model over 55% → 4  
❌ Trae Young PRA 28.5: model under 55% → 33  
❌ Domantas Sabonis PRA 28.5: model under 55% → 38  
❌ Bam Adebayo PTS 19.5: model under 55% → 30  
❌ Brandin Podziemski 3PM 2.5: model under 55% → 3  
✅ Day'Ron Sharpe PRA 22.5: model under 55% → 19  
✅ Davion Mitchell PTS 13.5: model under 55% → 9  
✅ Lauri Markkanen REB 5.5: model over 55% → 9  
❌ Cedric Coward 3PM 2.5: model under 55% → 7  
❌ RJ Barrett 3PM 1.5: model over 55% → 0  
✅ Jordan Goodwin AST 2.5: model under 55% → 2  
❌ Kingston Flemings PRA 23.5: model under 54% → 28  
❌ Davion Mitchell 3PM 1.5: model over 54% → 0  
✅ Michael Porter Jr. PRA 25.5: model over 54% → 26  
❌ Julius Randle 3PM 1.5: model under 54% → 2  
✅ Anthony Davis REB 10.5: model under 54% → 9  
✅ RJ Barrett REB 5.5: model over 54% → 9  
✅ Zach Edey PRA 19.5: model under 54% → 17  
❌ Fred VanVleet PRA 18.5: model under 54% → 28  
✅ Noah Clowney 3PM 1.5: model under 54% → 0  
✅ Jarrett Allen REB 7.5: model under 54% → 5  
✅ Amen Thompson AST 3.5: model under 54% → 1  
❌ Kingston Flemings PTS 12.5: model under 54% → 14  
❌ Dylan Harper AST 4.5: model under 54% → 7  
✅ Jabari Smith Jr. PTS 13.5: model under 54% → 6  
❌ Julian Champagnie REB 5.5: model under 54% → 9  
✅ Isaiah Joe PTS 14.5: model under 54% → 6  
❌ Ace Bailey REB 4.5: model over 54% → 4  
❌ Trey Murphy III PTS 19.5: model under 54% → 22  
❌ Dyson Daniels REB 8.5: model over 54% → 6  
❌ Yaxel Lendeborg 3PM 1.5: model under 54% → 2  
✅ Amen Thompson PTS 15.5: model under 54% → 4  
❌ Jabari Smith Jr. 3PM 1.5: model over 54% → 0  
✅ Anthony Davis PRA 35.5: model under 54% → 35  
✅ Cedric Coward AST 3.5: model under 54% → 3  
✅ Devin Vassell PRA 19.5: model over 54% → 32  
✅ Amen Thompson PRA 25.5: model under 54% → 13  
❌ Isaiah Stewart 3PM 0.5: model over 54% → 0  
❌ RJ Barrett PRA 31.5: model over 54% → 29  
❌ Jeremiah Fears PRA 21.5: model over 54% → 17  
✅ Ryan Conwell PRA 12.5: model under 54% → 3  
❌ Daniss Jenkins AST 4.5: model over 54% → 4  
❌ Obi Toppin 3PM 1.5: model under 54% → 4  
❌ Donovan Mitchell 3PM 2.5: model under 54% → 5  
❌ Michael Porter Jr. PTS 17.5: model over 54% → 12  
❌ Kris Murray AST 1.5: model over 53% → 1  
❌ Daniss Jenkins PTS 15.5: model under 53% → 23  
✅ Tari Eason PRA 15.5: model over 53% → 18  
✅ Ryan Rollins REB 3.5: model over 53% → 7  
❌ Zach LaVine PTS 17.5: model under 53% → 19  
❌ Oso Ighodaro REB 4.5: model under 53% → 7  
✅ Kingston Flemings REB 3.5: model over 53% → 6  
✅ De'Andre Hunter REB 4.5: model under 53% → 4  
✅ Dyson Daniels AST 6.5: model over 53% → 7  
❌ Ausar Thompson PRA 24.5: model under 53% → 27  
✅ Dejounte Murray REB 4.5: model under 53% → 3  
✅ Pelle Larsson PRA 16.5: model under 53% → 12  
✅ Stephon Castle AST 7.5: model over 53% → 9  
❌ Zach LaVine 3PM 2.5: model under 53% → 3  
❌ AJ Dybantsa REB 6.5: model under 53% → 9  
✅ Victor Wembanyama PTS 31.5: model under 53% → 27  
✅ Daniss Jenkins REB 3.5: model under 53% → 1  
❌ Kyle Kuzma 3PM 1.5: model over 53% → 1  
✅ Payton Pritchard REB 2.5: model under 53% → 2  
✅ Duncan Robinson PRA 17.5: model over 53% → 24  
✅ Kelly Oubre Jr. 3PM 1.5: model under 53% → 1  
❌ Kyle Kuzma PRA 20.5: model over 53% → 15  
❌ Jayson Tatum REB 7.5: model under 53% → 9  
❌ Dejounte Murray PTS 14.5: model under 52% → 15  
✅ Dylan Harper REB 4.5: model over 52% → 7  
❌ Trae Young AST 8.5: model under 52% → 9  
✅ Donovan Mitchell AST 4.5: model under 52% → 4  
❌ Nickeil Alexander-Walker PTS 22.5: model over 52% → 22  
✅ Kyle Kuzma REB 4.5: model under 52% → 4  
❌ Noah Clowney REB 3.5: model over 52% → 1  
✅ Marcus Smart AST 2.5: model under 52% → 2  
✅ Cam Spencer 3PM 2.5: model under 52% → 1  
✅ Oso Ighodaro AST 2.5: model under 52% → 2  
❌ Meleek Thomas 3PM 1.5: model over 52% → 1  
❌ Julian Champagnie PRA 18.5: model under 52% → 34  
✅ Andrew Nembhard 3PM 1.5: model over 52% → 3  
✅ Miles Bridges 3PM 1.5: model over 52% → 2  
❌ Bam Adebayo REB 8.5: model under 52% → 15  
❌ Miles Bridges AST 2.5: model over 52% → 1  
✅ James Harden 3PM 2.5: model under 52% → 2  
❌ Jalen Green 3PM 1.5: model under 52% → 3  
✅ RJ Barrett PTS 22.5: model under 52% → 16  
❌ Ryan Dunn 3PM 0.5: model over 52% → 0  
❌ Corey Kispert PTS 13.5: model over 52% → 9  
✅ Mikel Brown Jr. 3PM 2.5: model over 52% → 4  
✅ Zion Williamson REB 5.5: model under 52% → 4  
❌ Jordan Goodwin 3PM 1.5: model under 52% → 4  
✅ Anthony Davis AST 2.5: model over 52% → 3  
❌ Nickeil Alexander-Walker AST 3.5: model over 52% → 2  
❌ Keyonte George 3PM 2.5: model over 52% → 2  
❌ Nickeil Alexander-Walker REB 3.5: model over 52% → 3  
✅ Kel'el Ware REB 9.5: model under 52% → 6  
❌ Danny Wolf 3PM 1.5: model over 52% → 1  
✅ Immanuel Quickley AST 7.5: model under 52% → 7  
❌ Jaylen Wells PRA 14.5: model over 52% → 11  
✅ Corey Kispert 3PM 2.5: model under 52% → 1  
❌ Daniss Jenkins PRA 23.5: model under 52% → 28  
❌ Kevin Durant AST 3.5: model over 52% → 2  
✅ Payton Pritchard AST 3.5: model over 52% → 4  
✅ Egor Demin 3PM 1.5: model over 52% → 5  
✅ Fred VanVleet AST 4.5: model under 51% → 3  
❌ Julian Champagnie 3PM 2.5: model under 51% → 4  
❌ Day'Ron Sharpe AST 3.5: model over 51% → 2  
✅ AJ Dybantsa AST 2.5: model over 51% → 6  
❌ Dejounte Murray PRA 23.5: model over 51% → 23  
❌ John Collins REB 5.5: model under 51% → 10  
❌ De'Andre Hunter PTS 14.5: model under 51% → 18  
❌ Victor Wembanyama PRA 46.5: model over 51% → 40  
✅ Jeremiah Fears AST 4.5: model under 51% → 2  
❌ Immanuel Quickley 3PM 2.5: model under 51% → 4  
✅ Kevin Durant 3PM 1.5: model under 51% → 1  
❌ Brayden Burries AST 3.5: model under 51% → 4  
❌ Nickeil Alexander-Walker PRA 30.5: model over 51% → 27  
❌ Jusuf Nurkic AST 5.5: model under 51% → 6  
❌ Jaxson Hayes REB 5.5: model under 51% → 7  
❌ Kris Murray REB 3.5: model under 51% → 6  
❌ Darius Acuff Jr. 3PM 2.5: model over 51% → 2  
❌ Isaiah Joe AST 2.5: model over 51% → 1  
❌ Kingston Flemings AST 6.5: model under 51% → 8  
✅ Stephon Castle REB 5.5: model under 51% → 4  
✅ Jayson Tatum AST 5.5: model under 51% → 4  
✅ Peyton Watson REB 3.5: model under 51% → 3  
❌ Pascal Siakam 3PM 1.5: model under 51% → 2  
❌ Zion Williamson PRA 29.5: model over 50% → 24  
❌ Davion Mitchell REB 2.5: model under 50% → 4  
❌ T.J. McConnell AST 4.5: model under 50% → 6  
✅ Victor Wembanyama REB 12.5: model under 50% → 12  
❌ Zach Edey REB 7.5: model under 50% → 8  
❌ Kris Murray 3PM 0.5: model under 50% → 2  
✅ Egor Demin AST 2.5: model over 50% → 4  
❌ Zion Williamson PTS 20.5: model over 50% → 17  
❌ Duncan Robinson PTS 13.5: model under 50% → 15  
✅ Reed Sheppard 3PM 1.5: model over 50% → 2  
❌ Luguentz Dort REB 3.5: model under 50% → 5  
✅ Trae Young PTS 16.5: model over 50% → 21  
❌ Jayson Tatum 3PM 2.5: model under 50% → 4  

### NBA game lines
_428 graded · model's side on every line; edges are paper-traded below_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |     202 | 60%              |
| spread |     113 | 58%              |
| total  |     113 | 54%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       86 |     0.6788 |     42 |     6   | +14.2%    |
| since it started | shadow    |       86 |     0.683  |     16 |     2.6 | +16.3%    |
| all logged lines | live      |      226 |     0.6853 |    124 |     8.1 | +6.5%     |
| all logged lines | shadow    |      226 |     0.6835 |     51 |     9   | +17.7%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

### 📒 NBA paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-20) | 25 | 14–11 | +2.7 | +10.8% |
|   · props | 4 | 3–1 | +1.4 | +33.8% |
|   · game lines | 21 | 11–10 | +1.4 | +6.4% |
| All graded | 706 | 366–340 | -15.2 | -2.1% |
|   · props | 543 | 283–260 | -20.9 | -3.8% |
|   · game lines | 163 | 83–80 | +5.7 | +3.5% |
| ⚠️ EV over +30% (not in totals) | 46 | 24–22 | +11.0 | +24.0% |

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
⏳ 2026-12-21 5-leg @ 16.32x: waiting on scores

