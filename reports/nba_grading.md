## NBA grading
### Projections vs. box scores (players projected 18+ min)
_Targets: over median ≈ 50%, inside 80% range ≈ 80%, inside 90% range ≈ 90% (85% at least) · avg miss: lower is better._

| stat   |   players | over_median   | inside_80   | inside_90   |   avg_miss |
|:-------|----------:|:--------------|:------------|:------------|-----------:|
| PTS    |      1601 | 44%           | 82%         | 89%         |        5   |
| REB    |      1601 | 51%           | 87%         | 95%         |        2   |
| AST    |      1601 | 46%           | 91%         | 96%         |        1.5 |
| 3PM    |      1601 | 47%           | 94%         | 98%         |        1   |
| PRA    |      1601 | 45%           | 82%         | 91%         |        6.3 |

### Your logged lines (model's side)
_2916 graded · 139 void (didn't play) · pushes excluded · units = 1 unit on the model's side at your multipliers_

| bucket   |   lines | model_hit   |   units |   priced |
|:---------|--------:|:------------|--------:|---------:|
| ⚪ <55%   |    1037 | 50%         | -110.68 |     1036 |
| 🟡 55–60% |     836 | 54%         |  -53.78 |      834 |
| 🟢 60%+   |    1043 | 59%         |  -75.6  |      975 |

#### Model alone vs. market-adjusted (50/50 mix)
_Market-adjusted = half model, half Underdog's no-vig price, as a fixed yardstick (the line bot now uses the learned mix below). NBA props stay tracking only until one of these makes money over a few weeks._

**Model alone**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   1301 | 53%   |  -79.16 | -6.1%     |
| EV > +5%  |    817 | 55%   |   -4.29 | -0.5%     |
| EV > +10% |    439 | 52%   |  -18.19 | -4.1%     |

**Market-adjusted**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |    453 | 55%   |   -5.48 | -1.2%     |
| EV > +5%  |    133 | 55%   |    0.86 | +0.6%     |
| EV > +10% |     43 | 51%   |   -3.47 | -8.1%     |

#### How much the % trusts the model vs. Underdog (learned)
_Exponential weights over 2916 graded priced lines, recent lines count more; overall 81% market. Lower log loss = better forecasts._

| stat     |   lines | market   | model   | log loss model / market   |
|:---------|--------:|:---------|:--------|:--------------------------|
| assists  |     559 | 61%      | 39%     | 0.649 / 0.647             |
| points   |     440 | 57%      | 43%     | 0.691 / 0.690             |
| pra      |     645 | 81%      | 19%     | 0.699 / 0.683             |
| ra       |      27 | 58%      | 42%     | 0.603 / 0.601             |
| rebounds |     666 | 82%      | 18%     | 0.699 / 0.685             |
| steals   |      17 | 64%      | 36%     | 0.681 / 0.627             |
| stocks   |       8 | 58%      | 42%     | 0.647 / 0.638             |
| threes   |     554 | 75%      | 25%     | 0.684 / 0.678             |


**Sun Dec 13 results:** model 134–116 · 🟢 57–37 · -28.60 units
✅ Allen Graves AST 2.5: model under 91% → 0  
✅ Brook Lopez AST 3.5: model under 90% → 2  
✅ Yves Missi AST 2.5: model under 90% → 2  
✅ Jabari Smith Jr. AST 3.5: model under 90% → 1  
✅ Ivica Zubac AST 3.5: model under 89% → 3  
✅ Isaac Okoro AST 3.5: model under 88% → 2  
❌ Tolu Smith REB 6.5: model under 88% → 8  
❌ Jalen Smith AST 3.5: model under 86% → 4  
✅ Aaron Nesmith AST 3.5: model under 85% → 3  
✅ Herbert Jones AST 3.5: model under 84% → 1  
✅ Keaton Wagler AST 3.5: model under 83% → 3  
✅ Matas Buzelis AST 3.5: model under 83% → 2  
✅ Nic Claxton AST 3.5: model under 81% → 0  
✅ Derrick White PRA 29.5: model under 80% → 26  
❌ Saddiq Bey PRA 14.5: model over 76% → 12  
❌ Ivica Zubac REB 11.5: model under 76% → 16  
❌ Day'Ron Sharpe 3PM 0.5: model under 75% → 1  
❌ Danny Wolf AST 3.5: model under 74% → 4  
✅ Tari Eason REB 5.5: model under 73% → 4  
✅ Zion Williamson 3PM 0.5: model under 72% → 0  
✅ Patrick Williams REB 3.5: model under 72% → 0  
✅ Scottie Barnes 3PM 1.5: model under 71% → 0  
❌ Brandon Ingram PRA 30.5: model under 71% → 34  
✅ Tari Eason PRA 15.5: model under 71% → 15  
❌ Brandon Ingram AST 4.5: model under 70% → 6  
✅ Jordan Walsh REB 3.5: model under 70% → 3  
❌ Isaac Okoro 3PM 1.5: model under 70% → 3  
✅ Domantas Sabonis 3PM 0.5: model under 70% → 0  
❌ Brandon Ingram PTS 20.5: model under 68% → 22  
❌ Ivica Zubac PRA 24.5: model under 68% → 47  
✅ Zion Williamson PRA 33.5: model under 68% → 29  
❌ Aaron Nesmith REB 4.5: model under 68% → 6  
❌ Jeremiah Fears 3PM 1.5: model under 67% → 2  
❌ Jakob Poeltl REB 8.5: model under 67% → 13  
✅ Zach LaVine 3PM 1.5: model over 67% → 3  
❌ Kevin Huerter PRA 17.5: model over 66% → 13  
✅ Ajay Mitchell 3PM 0.5: model over 66% → 1  
✅ Shai Gilgeous-Alexander REB 4.5: model under 66% → 1  
✅ Duncan Robinson 3PM 2.5: model over 66% → 3  
✅ Derrick Jones Jr. 3PM 0.5: model over 66% → 4  
❌ Derik Queen REB 5.5: model under 66% → 10  
❌ Daniss Jenkins AST 4.5: model over 66% → 4  
✅ Zach LaVine PRA 19.5: model over 65% → 31  
✅ Kevin Durant REB 5.5: model under 65% → 3  
✅ Zion Williamson PTS 23.5: model under 65% → 23  
✅ Jordan Walsh PRA 9.5: model under 65% → 9  
✅ Herbert Jones 3PM 0.5: model over 65% → 1  
✅ Daniss Jenkins 3PM 1.5: model over 65% → 5  
✅ Stephon Castle PRA 37.5: model under 65% → 29  
✅ Darius Acuff Jr. AST 7.5: model under 65% → 5  
✅ Kenrich Williams REB 3.5: model over 64% → 6  
✅ Daniss Jenkins PRA 23.5: model over 64% → 29  
✅ Stephon Castle PTS 22.5: model under 64% → 17  
✅ Devin Vassell PTS 15.5: model under 64% → 12  
❌ Mikel Brown Jr. REB 2.5: model under 64% → 5  
✅ Pascal Siakam PRA 29.5: model under 64% → 27  
❌ Fred VanVleet AST 5.5: model under 64% → 7  
❌ De'Andre Hunter AST 1.5: model over 64% → 1  
❌ Darius Acuff Jr. PRA 36.5: model under 64% → 46  
✅ Ja'Kobe Walter 3PM 1.5: model over 63% → 3  
✅ Keaton Wagler 3PM 0.5: model over 63% → 1  
✅ Devin Vassell REB 3.5: model over 63% → 5  
❌ Yves Missi PRA 12.5: model under 63% → 20  
❌ Rui Hachimura REB 5.5: model under 63% → 8  
✅ Allen Graves 3PM 1.5: model under 63% → 0  
❌ Brandon Ingram REB 5.5: model under 63% → 6  
✅ Zion Williamson AST 3.5: model under 63% → 3  
✅ Zach LaVine PTS 14.5: model over 63% → 20  
❌ Kevin Huerter REB 3.5: model over 63% → 1  
❌ Derrick White PTS 15.5: model under 63% → 22  
✅ Jalen Green PRA 21.5: model under 62% → 9  
❌ Matas Buzelis REB 5.5: model under 62% → 8  
✅ Alperen Sengun PRA 38.5: model under 62% → 37  
❌ Aaron Nesmith PRA 18.5: model under 62% → 41  
✅ Matas Buzelis 3PM 1.5: model over 62% → 3  
✅ Alperen Sengun REB 9.5: model under 62% → 8  
❌ Jakob Poeltl PRA 21.5: model under 62% → 28  
❌ Amen Thompson PRA 27.5: model under 62% → 39  
✅ Devin Vassell PRA 23.5: model under 61% → 18  
✅ Ajay Mitchell PTS 17.5: model under 61% → 14  
✅ Pascal Siakam PTS 20.5: model under 61% → 19  
❌ Isaiah Jackson REB 4.5: model under 61% → 6  
✅ Scottie Barnes PTS 24.5: model under 61% → 24  
❌ RJ Barrett PRA 24.5: model over 61% → 23  
✅ Isaiah Joe PRA 24.5: model under 61% → 12  
✅ Pascal Siakam REB 5.5: model under 61% → 5  
✅ Shai Gilgeous-Alexander PRA 40.5: model under 61% → 37  
❌ Daniss Jenkins REB 3.5: model over 60% → 2  
❌ Amen Thompson PTS 16.5: model under 60% → 31  
❌ RJ Barrett REB 4.5: model over 60% → 2  
✅ Domantas Sabonis PRA 31.5: model under 60% → 14  
❌ Shai Gilgeous-Alexander PTS 30.5: model under 60% → 32  
✅ Derrick Jones Jr. REB 4.5: model under 60% → 3  
❌ Jabari Smith Jr. 3PM 1.5: model over 60% → 0  
❌ De'Andre Hunter PRA 19.5: model over 60% → 17  
✅ Jalen Green REB 3.5: model under 60% → 3  
✅ Buddy Hield REB 3.5: model under 60% → 3  
❌ Jared McCain 3PM 2.5: model under 59% → 4  
✅ Jalen Green PTS 14.5: model under 59% → 4  
❌ Amen Thompson REB 6.5: model under 59% → 7  
✅ Danny Wolf PRA 16.5: model over 59% → 18  
✅ Rui Hachimura 3PM 1.5: model over 59% → 2  
✅ Jayson Tatum 3PM 2.5: model over 59% → 5  
✅ Alperen Sengun PTS 21.5: model under 59% → 18  
❌ Darius Acuff Jr. PTS 24.5: model under 59% → 36  
❌ Derrick White 3PM 2.5: model under 59% → 3  
✅ Julian Champagnie PTS 12.5: model under 59% → 2  
❌ RJ Barrett PTS 16.5: model over 59% → 16  
❌ Darius Garland PRA 27.5: model under 59% → 39  
✅ Ajay Mitchell PRA 24.5: model under 58% → 22  
❌ Ausar Thompson PRA 25.5: model over 58% → 19  
✅ Isaiah Joe PTS 17.5: model under 58% → 5  
❌ Jalen Smith 3PM 1.5: model over 58% → 0  
✅ Brook Lopez 3PM 1.5: model under 58% → 0  
✅ Max Strus REB 3.5: model over 58% → 9  
✅ Marcus Smart 3PM 0.5: model over 58% → 1  
❌ Jayson Tatum REB 7.5: model over 58% → 6  
❌ Andrew Nembhard REB 2.5: model under 58% → 3  
✅ Duncan Robinson PRA 19.5: model over 58% → 23  
❌ Andrew Nembhard AST 6.5: model under 58% → 10  
✅ Brandon Ingram 3PM 1.5: model under 58% → 1  
❌ Saddiq Bey REB 3.5: model over 58% → 3  
❌ Darius Garland PTS 18.5: model under 58% → 28  
❌ Andrew Nembhard PRA 21.5: model under 57% → 24  
✅ Stephon Castle 3PM 2.5: model under 57% → 1  
✅ Daniss Jenkins PTS 15.5: model over 57% → 23  
✅ Zion Williamson REB 5.5: model under 57% → 3  
❌ Tari Eason 3PM 0.5: model over 57% → 0  
✅ De'Andre Hunter 3PM 1.5: model over 57% → 3  
✅ Devin Vassell 3PM 2.5: model under 57% → 2  
✅ Isaiah Joe REB 3.5: model under 57% → 3  
✅ Darius Garland 3PM 2.5: model under 57% → 1  
✅ Fred VanVleet 3PM 2.5: model under 57% → 1  
❌ Immanuel Quickley PRA 26.5: model under 57% → 28  
✅ Danny Wolf 3PM 1.5: model over 57% → 2  
❌ Alperen Sengun AST 6.5: model under 57% → 11  
✅ Josh Giddey 3PM 1.5: model under 57% → 1  
❌ Darius Garland AST 6.5: model under 57% → 7  
❌ Julius Randle 3PM 1.5: model under 57% → 2  
✅ John Collins REB 5.5: model over 57% → 9  
✅ Julius Randle REB 5.5: model over 57% → 8  
❌ Pascal Siakam 3PM 1.5: model under 56% → 2  
✅ Duncan Robinson PTS 14.5: model over 56% → 18  
✅ Andrew Nembhard PTS 12.5: model under 56% → 11  
❌ Saddiq Bey 3PM 1.5: model over 56% → 1  
✅ Julius Randle AST 4.5: model under 56% → 4  
✅ Jeremiah Fears PRA 23.5: model under 56% → 21  
✅ John Collins PTS 13.5: model over 56% → 19  
❌ Scottie Barnes REB 6.5: model under 56% → 14  
❌ Yves Missi REB 5.5: model under 56% → 10  
❌ Alex Caruso REB 3.5: model under 56% → 7  
✅ Scottie Barnes AST 5.5: model over 56% → 6  
❌ Brook Lopez PTS 9.5: model over 56% → 0  
✅ Kevin Durant AST 3.5: model over 56% → 6  
✅ Derrick White REB 3.5: model under 56% → 0  
✅ Josh Giddey PRA 28.5: model under 56% → 23  
✅ Day'Ron Sharpe PRA 20.5: model over 56% → 23  
❌ Kevin Durant 3PM 1.5: model over 55% → 1  
✅ Domantas Sabonis REB 11.5: model under 55% → 7  
✅ Josh Giddey REB 6.5: model under 55% → 3  
❌ Andrew Nembhard 3PM 1.5: model under 55% → 3  
❌ Mikel Brown Jr. 3PM 2.5: model under 55% → 4  
❌ Kevin Huerter AST 3.5: model over 55% → 2  
✅ Domantas Sabonis AST 4.5: model under 55% → 1  
❌ Ausar Thompson REB 8.5: model over 55% → 8  
✅ Allen Graves REB 4.5: model under 55% → 3  
❌ Jakob Poeltl PTS 10.5: model under 55% → 14  
❌ Max Strus PRA 13.5: model over 55% → 13  
✅ Immanuel Quickley PTS 15.5: model under 55% → 12  
❌ Immanuel Quickley AST 6.5: model under 55% → 11  
✅ De'Andre Hunter PTS 15.5: model under 55% → 14  
❌ Jayson Tatum PTS 26.5: model under 55% → 36  
❌ Matas Buzelis PRA 23.5: model under 55% → 28  
❌ Shai Gilgeous-Alexander 3PM 1.5: model over 55% → 0  
❌ Max Strus 3PM 1.5: model over 54% → 1  
❌ Day'Ron Sharpe REB 8.5: model under 54% → 9  
✅ Devin Vassell AST 3.5: model under 54% → 1  
❌ Matas Buzelis PTS 16.5: model under 54% → 18  
✅ Jalen Green 3PM 1.5: model under 54% → 0  
❌ Alex Caruso 3PM 1.5: model over 54% → 1  
❌ Zach LaVine AST 2.5: model under 54% → 3  
❌ Darius Acuff Jr. REB 3.5: model under 54% → 5  
❌ Keaton Wagler REB 2.5: model over 54% → 2  
✅ Fred VanVleet PRA 19.5: model under 54% → 11  
❌ Tre Jones AST 4.5: model under 54% → 5  
✅ Julian Champagnie REB 5.5: model under 54% → 4  
❌ Buddy Hield PRA 17.5: model under 54% → 18  
✅ Jabari Smith Jr. PRA 21.5: model under 54% → 19  
❌ Ausar Thompson AST 5.5: model over 54% → 2  
❌ Josh Giddey AST 8.5: model under 53% → 11  
❌ Jalen Smith PRA 20.5: model over 53% → 18  
✅ Mikel Brown Jr. AST 3.5: model over 53% → 4  
✅ Jeremiah Fears PTS 14.5: model under 53% → 12  
❌ Noah Clowney 3PM 1.5: model under 53% → 2  
✅ Jeremiah Fears AST 4.5: model under 53% → 4  
❌ Noah Clowney REB 3.5: model over 53% → 3  
✅ Pascal Siakam AST 2.5: model over 53% → 3  
✅ Stephon Castle REB 5.5: model over 53% → 6  
❌ Jayson Tatum PRA 41.5: model under 53% → 53  
❌ Immanuel Quickley REB 3.5: model under 53% → 5  
❌ Kevin Durant PRA 29.5: model under 53% → 35  
✅ Max Strus AST 2.5: model under 53% → 1  
❌ Day'Ron Sharpe AST 3.5: model over 53% → 1  
❌ Derrick White AST 4.5: model over 53% → 4  
❌ Buddy Hield 3PM 2.5: model under 52% → 4  
❌ Rui Hachimura PTS 12.5: model under 52% → 14  
✅ Ja'Kobe Walter PRA 14.5: model over 52% → 28  
✅ Jordan Walsh 3PM 0.5: model over 52% → 1  
✅ Kevin Huerter 3PM 1.5: model over 52% → 2  
✅ Amen Thompson AST 3.5: model under 52% → 1  
✅ Isaiah Joe 3PM 3.5: model under 52% → 1  
❌ Kenrich Williams 3PM 1.5: model over 52% → 1  
❌ Aaron Nesmith 3PM 1.5: model under 52% → 6  
❌ Kevin Durant PTS 20.5: model under 52% → 26  
❌ Jared McCain PRA 18.5: model under 52% → 22  
❌ Julian Champagnie 3PM 2.5: model over 52% → 0  
✅ Jalen Green AST 2.5: model under 52% → 2  
✅ RJ Barrett 3PM 1.5: model over 52% → 2  
❌ Julius Randle PRA 30.5: model under 52% → 38  
❌ Brook Lopez REB 4.5: model over 52% → 2  
❌ Alex Caruso AST 2.5: model under 52% → 4  
❌ RJ Barrett AST 3.5: model under 52% → 5  
❌ Ajay Mitchell AST 3.5: model over 52% → 3  
✅ Duncan Robinson AST 2.5: model under 51% → 2  
✅ Shai Gilgeous-Alexander AST 5.5: model under 51% → 4  
✅ Jared McCain PTS 13.5: model over 51% → 17  
✅ Jabari Smith Jr. PTS 13.5: model under 51% → 9  
✅ Immanuel Quickley 3PM 2.5: model under 51% → 1  
✅ John Collins 3PM 1.5: model over 51% → 2  
✅ Josh Giddey PTS 12.5: model under 51% → 9  
❌ Scottie Barnes PRA 34.5: model under 51% → 44  
❌ Reed Sheppard 3PM 1.5: model over 51% → 0  
❌ Stephon Castle AST 7.5: model over 51% → 6  
✅ De'Andre Hunter REB 4.5: model under 51% → 2  
❌ Jabari Smith Jr. REB 5.5: model under 51% → 9  
✅ Jayson Tatum AST 6.5: model over 51% → 11  
✅ Jeremiah Fears REB 3.5: model over 51% → 5  
✅ Aday Mara PRA 19.5: model over 51% → 33  
✅ Tre Jones PRA 19.5: model under 51% → 16  
✅ Jalen Smith REB 6.5: model over 51% → 10  
❌ Mikel Brown Jr. PRA 19.5: model under 51% → 27  
❌ Mikel Brown Jr. PTS 13.5: model under 51% → 18  
❌ Aday Mara REB 7.5: model under 51% → 12  
✅ Tre Jones PTS 12.5: model under 51% → 11  
✅ Isaiah Joe AST 2.5: model over 50% → 4  
❌ Julius Randle PTS 19.5: model under 50% → 26  
❌ Nic Claxton REB 4.5: model under 50% → 5  
❌ Danny Wolf REB 5.5: model under 50% → 6  
✅ Keaton Wagler PRA 13.5: model under 50% → 12  
❌ Darius Acuff Jr. 3PM 2.5: model under 50% → 7  

### NBA game lines (tracking only)
_212 graded · the team model isn't a betting signal yet_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |      94 | 50%              |
| spread |      59 | 51%              |
| total  |      59 | 44%              |

