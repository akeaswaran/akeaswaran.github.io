---
title: Evaluating College Football's Competitive Environment
description: Adapting the seminal study on expected goals and future performance to college football.
pubDatetime: 2027-01-01T17:00:00-05:00
modDatetime: 2027-01-02T10:00:00-05:00
permalink: /cfb-parity-mls/
ogImage: ../../assets/images/cfb-mls-parity/2026-12-31/2026-budget-gini-vs-predictiveness.png
tags: ["CFB", "CFB Analytics"]
---

<small class="caption">This piece can also be read at <a href="https://www.fromtherumbleseat.com/general/37893/evaluating-college-footballs-competitive-environment"><i>From the Rumble Seat</i></a>.</small>

Today's regulatory environment in college football is far, _far_ different than the one I began watching the sport in ~2013, but two things have seemingly remained clear: television eyeballs equal money and money equals power. The Big Ten (B1G) and Southeastern Conference (SEC) [both now clear \$1B in total revenues](https://www.usatoday.com/story/sports/college/2026/05/22/power-4-conference-money-comparison-big-ten-sec-acc-big-12-pac-12-brett-yormark/90204563007/) on the backs of their first-tier media rights deals, allowing them to distribute a minimum of \$76M and \$70M to each full member school, respectively. In comparison, the Atlantic Coast Conference (ACC) and Big 12 distributed just over half that amount to their members: \$43M and \$38M, respectively. Conference commissioners Greg Sankey (SEC) and Tony Pettiti (B1G) were able to use this revenue gap to their extreme benefit, pushing through another round of expansion to the College Football Playoff (CFP) (which only recently grew from four teams to 12 teams) to 24 teams. 

Despite the financial dominance of these two conferences, freedom of player movement -- enabled in recent years by the NCAA's waning legal authority and supercharged by newly-won compensation mechanisms (NIL and now _House v. NCAA_ mandated salaries) -- has prevented them from hoarding high school recruits and experienced college talent. Put a different way, water can now find its level, despite the financial resources intrinsic to these programs (though the recent passage of the Protect College Sports Act (PCSA) in Congress might have something to say about that in the future).

The concept of budgetary and competitive parity (or lack thereof) naturally leads us to the regulatory environments of European football (spend generally allowed proportional to revenues, previously uncapped) versus American soccer (hard uniform salary cap). In 2022, my friends at [American Soccer Analysis (ASA)](https://americansocceranalysis.com) replicated [this blog post from 11tegen11 in 2015](http://web.archive.org/web/20181112175811/http://www.11tegen11.com/2015/01/05/the-best-predictor-for-future-performance-is-expected-goals/) that proved that expected goals (xG) was the best predictor of future performance and cemented its use (in aggregate) as a forward-looking team performance metric. While [their version of the same study](https://www.americansocceranalysis.com/home/2022/7/19/the-replication-project-is-xg-the-best-predictor-of-future-results) substantiated the original's findings, they found one truly remarkable result:

<img src="https://images.squarespace-cdn.com/content/v1/5352fb7ce4b0bf79997bfc81/e3ee023d-35da-4cb2-994f-5d86e66bf605/image2.png?format=1500w" width="100%" />

Major League Soccer (MLS) is just different (in how predictable its results are). ASA took an extended deep dive into _why_ MLS is different [in a second post](https://www.americansocceranalysis.com/home/2022/7/20/europe-money-and-the-problem-with-disparity):

<blockquote>
The prevailing theory behind what’s going on is that MLS just isn’t as good as the Big 5 European Leagues. The story goes that xG is a better predictor in Europe because Europe represents some notion of a  ‘truer’ version of ‘football’-- Perhaps a more structured, solid version of the sport is played in the Old World. In MLS, stuff just kind of breaks down more into chaotic scrambles.
</blockquote>

But as it turns out, differences in league quality and luck do not cleanly account for MLS' significant difference in predictive power. They go on to suggest that budget disparity in Europe is the real culprit:

<blockquote>
MLSPA [the MLS Players Association] published salary information suggests the top team in MLS spends roughly 60% more than the median team on wages and twice as much as the lowest spenders. In Europe, while these figures are less transparent, we estimate the biggest spenders spend let’s say 4X that of the median and 20X more than the most frugal teams...Might this inequality have more to say than actual quality? Earlier, we connected the talent notion to the supposition that Europe represents a truer version of the sport, which implies that MLS is the outlier. What if we have this backwards? What if the inequality of Europe is the confounding factor distorting things in the other direction? What if the history of all hitherto existing soccer is the history of class struggle, and the real spectre haunting Europe is disparity so rampant that leagues are entirely too predictable, resulting in an inflated sense of how predictive these metrics truly are?
</blockquote>

They go onto to justify disparity affecting league predictability by looking at games between opponents of similar strength...

![alt text](https://images.squarespace-cdn.com/content/v1/5352fb7ce4b0bf79997bfc81/43581ea1-a235-473e-a386-87eb57241a34/image2.png?format=1500w)

...which makes it quite clear that European leagues' lack of true cost controls encourage a completely different competitive environment from MLS.

Given that I am on holiday break and not supposed to be thinking about soccer (sorry!), I figured it would be fun to apply the same methodology to figure out: 

- which metric(s) are most predictive of future team performance
- how (total and conference) wins and NIL budgets are distributed and what that says about the parity of college football and each conference
- what the competitive environment (defined by its predictability and budgetary/wins disparity) of modern college football looks like

---

## Predictiveness

To evaluate predictiveness of metrics, I followed the same procedures as [Sander IJtsma from 11tegen11](http://web.archive.org/web/20181112175811/http://www.11tegen11.com/2015/01/05/the-best-predictor-for-future-performance-is-expected-goals/): 

<blockquote>
The data set consists of the 2012/13 and 2013/14 seasons for the top-5 leagues in Europe, and the 2013/14 Eredivisie. I’ve selected the following metrics, with clear definitions found at the bottom of this post.

- Points per Game
- Goal Ratio
- Total Shots Ratio
- Shots on Target Ratio
- Expected Goals Ratio

All of these metrics are tested for their correlation to future performance in terms of future points per game and future goal ratio. This is done for each match round of the season.

For example, after 8 match rounds played, all twelve metrics are computed over match days 1 to 8 and compared to points per game and goal ratio from match round 9 to the end of the season. This is done by fitting a linear model and noting the correlation in terms of R squared. This process is repeated for each metric at every match round, to obtain R-squared values for each metric at each point in the season.
</blockquote>

In our case, I used FBS versus FBS regular season games from 2014 to 2026, ignoring the 2020 season (because COVID made everything weird) and picked the following metrics based on my prior knowledge about college football and on a whim to test out some ideas borrowed from soccer:

- **EPA/Play Margin**: Team EPA/Play - Opponent EPA/Play
- **Total EPA Margin**: Team Total EPA - Opponent Total EPA
- **Pts/Game Margin**: (Team Total Points / Games) - (Opponent Total Points / Games)
- **Pts Ratio**: Team Total Points / (Team Total Points + Opponent Total Points)
- **Yds/Play Margin**: (Team Total Yards / Games) - (Opponent Total Yards / Games)
- **Win %**: Team Total Wins / Games
- **EPA Success % Margin**: (Team Plays with EPA > 0 / Team Total Plays) - (Opponent Plays with EPA > 0 / Opponent Total Plays)
- **EPA Success Ratio**: Team Plays with EPA > 0 / (Team Plays EPA > 0 + Opponent Plays EPA > 0)
- **Success % Margin**: Team Successful[^1] Plays / (Team Successful Plays + Opponent Successful Plays)
- **Success Ratio**: (Team Successful Plays / Team Total Plays) - (Opponent Successful Plays / Opponent Total Plays)

After some futzing around with point differential and points per game differential, I chose **Win %** across the remaining games in the season to represent future performance. Instead of simulating 1000 team-seasons like ASA did, I chose to do 50 (mostly arbitrarily, because 1000 took too long to run on my computer). To the results!

![Predictiveness - Metrics Summary](@/assets/images/cfb-mls-parity/overall/2026-12-30/summary.png)

Across the course of a season[^2], all of these metrics grade out to be incredibly poorly predictive overall, but I was surprised to see Points per Game (PPG) Margin at the top of the chart. I'm still looking for a bug in my code (surely, the score isn't [the most important analytic](https://www.lagalaxy.com/news/bruce-arena-provided-vintage-bruce-quote-when-describing-use-analytics-soccer)), but naively this makes sense: if you are consistently outscoring your opponents early in the year, you are probably a better team. If you are a better team, you are more likely to win more games in the future.

...but this does _feel_ wrong! As someone that helps run a [college football analytics site](https://gameonpaper.com) that prides itself on its emphasis on EPA/Play, I have some personal stake in its primacy! However, as best as I can find, EPA and EPA/play are most frequently cited as _descriptive_ measures of team quality rather than _prescriptive_/_predictive_ measures. Most analyses comparing EPA to wins answer the question: "did the team that gained more EPA win the game?", which is a _slightly_ different question compared to "does a team that gains more EPA win future games?" Some examples:

- [Open Source Football](https://opensourcefootball.com): [Exploring Rolling Averages of EPA](https://opensourcefootball.com/posts/2020-12-29-exploring-rolling-averages-of-epa/), [Adjusting EPA for Strength of Opponent](https://opensourcefootball.com/posts/2020-08-20-adjusting-epa-for-strenght-of-opponent/)
- My own work at [From the Rumble Seat](https://fromtherumbleseat.com): [The Case for EPA](https://www.fromtherumbleseat.com/2024/7/2/24190524/analytics-week-the-case-for-epa-georgia-tech-college-football-analytics-cfb-statsbomb-advanced-stats), [Luck and Variance](https://www.fromtherumbleseat.com/2024/7/3/24191383/analytics-week-luck-and-variance-georgia-tech-college-football-analytics-statsbomb-advanced-stats)

Nevertheless, this relationship between PPG Margin and Future Win % holds across conferences, but the _strength_ of that relationship can be different depending on the conference:

![PPG Margin - Conf Strength](@/assets/images/cfb-mls-parity/overall/2026-12-30/conference.png)

If we filter our dataset down to conference play (which makes for a comparison closer to ASA's), we see the same results[^3]:

![Predictiveness - Conf Play Summary](@/assets/images/cfb-mls-parity/2026-12-31/predictiveness-conf-play.png)

![PPG Margin - Conf Play](@/assets/images/cfb-mls-parity/2026-12-31/conference-only.png)

We can also bin this relationship by Power 4 (or 5) versus Group of 6 (or 5), where P4 conferences are generally more predictable than G6 ones.

![PPG Margin - Grouping Strength](@/assets/images/cfb-mls-parity/overall/2026-12-30/grouping.png)

## Disparity

### Wins

I'd be remiss here not to mention [prior work using Gini coefficients to evaluate parity in college football](https://www.frogsowar.com/2018/6/14/17343184/win-equality-an-economic-survey-of-college-football-parity-in-the-modern-era) from the old SBNation blog [_Frogs o' War_](https://www.frogsowar.com). This is from 2018 (prior to TCU's more recent success, which peaked with a 2022 NCG appearance), but it starts from a similar place:

<blockquote>
Depending on what you read, college football either currently suffers from an an astounding lack of parity, or enjoys a period of unprecedented parity....Without assuming too much of a historical deterministic attitude, when it comes to college football success - money, recruits, coaching - the way things are is because of the ways things have been.
</blockquote>

But after evaluating Gini coefficients and wins distributions, the conclusion is simple:

<blockquote>
[College football parity]’s not as big a problem as the internet would have you believe - in fact, in terms of wins inequality, the college football landscape is downright Scandinavian. At the top, though, not much has been shared. 
</blockquote>

Does this finding still hold up in 2026? The devil is in the details:  

![2001-2026 Gini Trends](@/assets/images/cfb-mls-parity/2026-12-31/2001-2026-gini-trends.png)

While there is some uncertainty within the 2005 to 2017 window, it seems clear that, as least since the start of the CFP era (2014), disparity in CFB has dropped (and thus, parity has increased). This makes sense given the factors we discussed before: compensation and freedom of player movement have allowed players to find better fits if they're not getting playing time at a power school AND schools have also had older players via the extra COVID year of eligibility. 

![2001-2026 Gini Trends - P4/G6](@/assets/images/cfb-mls-parity/2026-12-31/2001-2026-gini-trends-grouping.png)

The Power 4 conferences have also generally have more parity than the Group of 6 conferences. While there might be more to dig into with the Power 4's relative competitive balance (unbalanced schedules? divisions? playing Power 4 non-conference games?), the Group of 6 mark here makes sense to me: there are generally only a handful of clearly/nationally "good" teams in those conferences that beat up on the dregs of the group and punch up into the P4. Hopefully more of them will get a shot in an even-more-expanded playoff field starting in 2027 (though the aforementioned lack of autobids makes that unlikely).

### NIL Budgets

Thanks to recent reporting from [The Athletic](https://www.nytimes.com/athletic/interactive/college-football-nil-spending-budgets/), we can now discuss and compare college football budgets with a bit more certainty (at least at the Power 4 level). Let's first take a look at the overall distribution of NIL budgets:

![2026 NIL Budgets - by conference](@/assets/images/cfb-mls-parity/2026-12-31/2026-nil-conference.png)

The SEC and B1G have proper stratification within their ranks, while the ACC and Big 12 are led by one big spender each. With the notable exception of LSU (hi Lane!), each of the teams that have outspent the rest of their conferences have made the 12-team College Football Playoff (since 2024). ASA briefly discussed the spending differences between top and bottom teams in Europe, benchmarking that top teams spent 4x the median teams and 10x the bottom teams. With this budget data in hand, we can assess individual conferences the same way:

| Conference | Minimum Spend ($, millions) | Median Spend ($, millions) | Maximum Spend ($, millions) | Max/Min Ratio | Max/Median Ratio |
|------------|:---------------------:|:--------------------:|:---------------------:|:-------------:|:----------------:|
| ACC        |          10.5         |         22.00        |          47.0         |    4.48x   |     2.14x     |
| Big 12     |          15.0         |         19.75        |          40.0         |    2.67x   |     2.03x     |
| Big Ten    |          18.0         |         25.50        |          51.5         |    2.86x   |     2.02x     |
| SEC        |          23.5         |         33.25        |          50.0         |    2.13x   |     1.50x     |

Naturally, this brings us to looking at the Gini coefficient for budgets in each conference:

![2026 NIL Budgets - Gini](@/assets/images/cfb-mls-parity/2026-12-31/2026-nil-gini-conference.png)

The depth of the B1G (and the SEC) results in more financial parity, which is fascinating to juxtapose against the (relatively) predictable nature of the conference. 

## Competitive Environment

By putting our tools for predictability and disparity together, we can be a bit more educated about how competition is structured in modern college football.

First, we can ~~steal from~~ borrow from ASA's design to determine if the disparity of a conference has an effect on its predictability:

![Gini vs Conf Wins Corr](@/assets/images/cfb-mls-parity/2026-12-31/gini-conf-wins.png)

Within the bounds of conference play, the stratification of a conference boosts how predictable it is, but the fit is murkier for college football than it is for soccer.

Then, how much does relative opponent quality matter for predictability? We can define team quality using Net Adjusted EPA/Play from GameOnPaper.com, tier the teams much like ASA did, then look at the same set of metrics from our initial tests. But given that there would be far more teams in each of ASA's three quality tiers if we applied the same tiering method to college football (EX: 34 in the top tier), it makes more sense to compare matchups by the _quartiles_ of both teams:

![Metrics - Relative Opponent Quality](@/assets/images/cfb-mls-parity/2026-12-31/quality.png)

The results here are inconclusive compared to European soccer, suggesting that the old adage about "any team can win on any given Saturday" may have _some_ merit to it. 

What if we run the same analysis based on budget tiers? [The Athletic](https://www.nytimes.com/athletic/interactive/college-football-nil-spending-budgets-records-tracker/) found that Power 5 college football teams with the higher NIL budget (by $5M+) generally won more games in 2026. Here's a breakdown by tier:

| **Budget gap** | **Win % of higher-budget team** | **Record** |
|:--------------:|:--------------------------------------------:|:----------:|
| At least \$20M  |                      77%                     |    33-10   |
| \$15M to \$20M   |                      74%                     |    26-9    |
| \$10M to \$15M   |                      68%                     |    25-12   |
| \$5M to \$10M    |                      51%                     |    47-45   |
| **Overall**      |                    **63%**                       |    **131-76**  |

With this in mind, do these budgetary differences actually induce differences in predictability? _Not so fast, my friend_:

![Metrics - NIL Budget Tier](@/assets/images/cfb-mls-parity/2026-12-31/budget.png)

It's quite striking that increasing the budgetary gap between teams doesn't clearly increase predictiveness across the board, especially when you consider that a simple linear model predicting single-game winners based on budgetary differences between teams picked the right winner ~60% of the time. But under the hood, even that model has quite a poor fit: only 6% of the variance in wins could be explained via budget gaps.

Additionally, we know from _[Soccernomics](https://bookshop.org/p/books/soccernomics-2026-world-cup-edition-why-european-men-and-american-women-usually-win-and-american-men-don-t-yet-simon-kuper/9aff59d84e97e72b?ean=9781645030775&next=t)_[^4] that in Europe, player wage spending explains somewhere between 70 to 90% of the variance in final standings. Is there a similar relationship in college football? Not exactly: in conference play, NIL spending only accounts for 9% of the variance in win %. 

Finally, if we swap in budget disparity in place of conference wins disparity, the relationship between stratification and predictiveness becomes wholly unclear:

![2026 - NIL Budget Disparity vs Predictiveness](@/assets/images/cfb-mls-parity/2026-12-31/2026-budget-gini-vs-predictiveness.png)

But with all of these budget related findings, we have to remember: we're working with an incredibly small sample size of games and only one season of budgetary data. 

---

With all of this data in hand, what did we learn about (major) college football itself?

1. Despite its deterministic nature (with yards building into points), college football at the FBS level is a wildly unpredictable sport.
2. Despite conference realignment and NIL budget disparities between schools within the same conference, parity in college football has generally increased since the start of the College Football Playoff. 
3. The more stratified a conference is (by wins), the more predictable it tends to be. _However_, the same does _not_ hold true for _budgetary_ stratification.
4. While budget disparities can pick winners accurately, they can't predict future performance as a whole. 

But the passage of the PCSA makes right now an inflection point for competitive balance analysis in the sport. Player spending will be capped[^5] and player freedom of movement has been re-restricted, creating contavening effects:

1. If player movement is reduced, then teams can hoard talent. Parity should decrease and team performances should become more predictable.
2. BUT if player spending is reduced, then teams can't afford to hoard talent. Parity should _increase_ and team performances should become _less_ predictable.

As it stands, college football is...statistical noise -- an enigma -- [a random number generator we make narrative of](https://xkcd.com/904/). Compared to college football, soccer's competitive structure is more akin to baseball's regular season: more games means more opportunities for wheat to clearly separate itself from chaff. But college football itself is more like baseball's postseason: the pressure cooker of a smaller sample size and unbalanced scheduling mean that one wrong bounce (of a very oddly-shaped ball) has a massive effect on outcomes. It's why the games aren't actually played on paper ([as much as maybe we'd want them to be](https://gameonpaper.com/cfb)).

<small>All of the code for this post can be found <a href="https://github.com/akeaswaran/cfb-pbp-analysis/blob/clean/parity">here</a>.</small>

---

#### Footnotes

[^1]: An offensive play is “successful” if the offense gains 50% of the needed yardage on first down, 70% on second, and 100% on 3rd and 4th down. Based on [@ESPN_BillC](https://bsky.app/profile/espnbillc.bsky.social)'s definitions from FootballOutsiders (RIP) and _[Football Study Hall](https://www.amazon.com/clp/1484989961?lv=shuf&channelId=590)_.

[^2]: The spikes near the end are due to teams playing different numbers of FBS games.

[^3]: The spikes near the end are due to different lengths of conference schedules.

[^4]: Summarized in part in [this interview series at Forbes](https://www.forbes.com/sites/zachslaton/2012/06/04/the-author-the-economist-an-interview-with-soccernomics-authors-part-1/).

[^5]: In theory, it already was -- but how much you believe that depends on how much you expect anyone in college football to follow the rules.