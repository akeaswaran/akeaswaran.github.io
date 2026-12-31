---
title: Evaluating College Football's Competitive Environment
description: Adapting the seminal study on expected goals and future performance to college football.
pubDatetime: 2026-12-30T14:37:15.899311+00:00
modDatetime: 2026-12-30T14:37:15.899311+00:00
permalink: /cfb-parity-mls/
tags: ["CFB", "CFB Analytics"]
draft: true
---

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
- how (total and conference) wins are distributed and what that says about the parity of college football and each conference
- what the competitive environment (defined by its predictability and disparity) of modern college football looks like

---

# Methodology

Methods:
- Based on methods established by https://www.americansocceranalysis.com/home/2022/7/19/the-replication-project-is-xg-the-best-predictor-of-future-results and http://web.archive.org/web/20181112175811/http://www.11tegen11.com/2015/01/05/the-best-predictor-for-future-performance-is-expected-goals/, I ran the same study for CFB on a number of metrics.
- Aggregate past performance to predicting remaining schedule (show example text from 11tegen11)
- randomly shuffled team-season games to minimize ordering effects

# Predictiveness

![Predictiveness - Metrics Summary](@/assets/images/cfb-mls-parity/overall/2026-12-30/summary.png)

All of these metrics grade out to be incredibly poorly predictive overall, but I was surprised to see Points per Game (PPG) Margin at the top of the chart. I'm still looking for a bug in my code (surely, the score isn't [the most important analytic](https://www.lagalaxy.com/news/bruce-arena-provided-vintage-bruce-quote-when-describing-use-analytics-soccer)), but naively this makes sense: if you are consistently outscoring your opponents early in the year, you are probably a better team. If you are a better team, you are more likely to win more games in the future.

...but this does _feel_ wrong! As someone that helps run a [college football analytics site](https://gameonpaper.com) that prides itself on its emphasis on EPA/Play, I have some personal stake in its primacy! However, as best as I can find, EPA and EPA/play are most frequently cited as _descriptive_ measures of team quality rather than _prescriptive_/_predictive_ measures. Most analyses comparing EPA to wins answer the question: "did the team that gained more EPA win the game?", which is a _slightly_ different question compared to "does a team that gains more EPA win future games?" Some examples:

- [Open Source Football](https://opensourcefootball.com): [Exploring Rolling Averages of EPA](https://opensourcefootball.com/posts/2020-12-29-exploring-rolling-averages-of-epa/), [Adjusting EPA for Strength of Opponent](https://opensourcefootball.com/posts/2020-08-20-adjusting-epa-for-strenght-of-opponent/)
- My own work at [From the Rumble Seat](https://fromtherumbleseat.com): [The Case for EPA](https://www.fromtherumbleseat.com/2024/7/2/24190524/analytics-week-the-case-for-epa-georgia-tech-college-football-analytics-cfb-statsbomb-advanced-stats), [Luck and Variance](https://www.fromtherumbleseat.com/2024/7/3/24191383/analytics-week-luck-and-variance-georgia-tech-college-football-analytics-statsbomb-advanced-stats)

Nevertheless, this relationship between PPG Margin and Future Win % holds across conferences, but the _strength_ of that relationship can be different depending on the conference:

![PPG Margin - Conf Strength](@/assets/images/cfb-mls-parity/overall/2026-12-30/conference.png)

You can see the same relationship if we limit just to conference games / future conference win %:



We can also bin this relationship by Power 4 (or 5) versus Group of 6 (or 5):

![PPG Margin - Grouping Strength](@/assets/images/cfb-mls-parity/overall/2026-12-30/grouping.png)



# Disparity

I'd be remiss here not to mention [prior work using Gini coefficients to evaluate parity in college football](https://www.frogsowar.com/2018/6/14/17343184/win-equality-an-economic-survey-of-college-football-parity-in-the-modern-era) from the old SBNation blog [_Frogs o' War_](https://www.frogsowar.com). This is from 2018 (prior to TCU's more recent success, which peaked with a 2022 NCG appearance), but it starts from a similar place:

<blockquote>
Depending on what you read, college football either currently suffers from an an astounding lack of parity, or enjoys a period of unprecedented parity....Without assuming too much of a historical deterministic attitude, when it comes to college football success - money, recruits, coaching - the way things are is because of the ways things have been.
</blockquote>

But after evaluating Gini coefficients and wins distributions, the conclusion is simple:

<blockquote>
[College football parity]’s not as big a problem as the internet would have you believe - in fact, in terms of wins inequality, the college football landscape is downright Scandinavian. At the top, though, not much has been shared. 
</blockquote>

Does this finding still hold up in 2026? The devil is in the details:  

(overall chart)


While there is some uncertainty in the previous work's 2005 to 2017 window, it seems clear now that, as least since the start of the CFP era (2014), disparity in CFB has dropped (and thus, parity has increased). This makes sense given the factors we discussed before: compensation and freedom of player movement have allowed players to find better fits if they're not getting playing time at a power school AND schools have also had older players via the extra COVID year of eligibility. 


(by grouping)

The Power 4 conferences have also generally have more parity than the Group of 6 conferences. While there might be more to dig into with the Power 4's relative competitive balance (unbalanced schedules? divisions? playing Power 4 non-conference games?), the Group of 6 mark here makes sense to me: there are generally only a handful of clearly/nationally "good" teams in those conferences that beat up on the dregs of the group and punch up into the P4. Hopefully more of them will get a shot in an even-more-expanded playoff field starting in 2027 (though the aforementioned lack of autobids makes that unlikely).

# Competitive Environment

By putting our tools for predictability and disparity together, we can be a bit more educated about how competition is structured in modern college football.

First, we can ~~steal from~~ borrow from ASA's design to determine if the disparity of a conference has an effect on its predictability:

(gini vs corr)

Within the bounds of conference play, we can say with some certainty that the stratification of a conference boosts how predictable it is.

Then, how much does relative opponent quality matter for predictability? We can define opponent quality by using Net Adjusted EPA/Play from GameOnPaper.com, tier it much like ASA did (sawing off the top and bottom quartiles, then declaring the middle "Mid"), then look at the same set of metrics from our initial tests:

(quality graphic)

We can see that in general, games between equal opponents are less predictable than games between unequal opponents, but the difference here is far more marginal than the same difference in European soccer.


Given that there are more teams in each quality tier in college football (34 in the top tier) versus soccer (six in the top tier), it might make sense to compare strength quartiles against each other directly instead of shoving middle teams all together:

(quality graphic redux)

---

After all of that, what did we learn about the competitive environment of college football?

- Insert NIL parity conclusion here
- PCSA + NIL + transfer considerations moving forward