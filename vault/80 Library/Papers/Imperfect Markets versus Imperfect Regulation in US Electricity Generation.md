---
type: paper
title: Imperfect Markets versus Imperfect Regulation in US Electricity Generation
authors:
- Steve Cicala
year: 2022
venue: American Economic Review
doi: 10.1257/aer.20172034
url: https://doi.org/10.1257/aer.20172034
importance: recent
fulltext: true
pillars:
- wholesale-design
- regional-markets
- regulation-institutions
- data-analytics
- grid-fundamentals
tags:
- pillar/wholesale-design
- pillar/regional-markets
- pillar/regulation-institutions
- pillar/data-analytics
- pillar/grid-fundamentals
signal: 5
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

Steve Cicala (2022). *Imperfect Markets versus Imperfect [[Frequency Regulation|Regulation]] in US Electricity Generation*. American Economic Review.

[doi:10.1257/aer.20172034](https://doi.org/10.1257/aer.20172034)

## Summary

Cicala asks whether wholesale markets, flaws included, beat the utility-run dispatch they replaced. The text mined here is the January 2017 NBER working paper, not the 2022 journal article named in the registry.

He builds an hourly record of demand and of unit costs, capacity and output for 98 US power control areas from 1999 to 2012. For each area and hour he measures two things: the extra cost of running units that are not the cheapest installed, and the gains from trading power with other areas. Market dispatch arrived in 15 separate events, so areas that switched can be compared with areas that had not.

A simple comparison is distorted by fuel prices, because the same trade is worth more when fuel is dear. He therefore trains a random forest on each area's dispatch in one year, predicts the next year's dispatch, prices it at actual costs, and compares the gap between observed and predicted outcomes across areas.

After the switch, traded volume rises about 10% and out-of-merit generation falls about 10%. Gains from trade rise about 20% and out-of-merit costs fall about 20%. Applied to $4.2 billion of trade surplus and $10 billion of out-of-merit cost a year in market areas, this gives about $3 billion a year. The method nets better coordination against market power and does not separate them. It covers short-run dispatch only: investment, retail prices and labour costs are outside it. Cicala reads his results as suggesting that the benefits of market dispatch have far outweighed market power losses.

## Question

Does replacing utility-run, command-and-control dispatch with wholesale market dispatch lower the cost of generating electricity, once market power and other market flaws are counted?

## Method

Read all 61 extracted pages of NBER Working Paper 23053 (January 2017), including the data appendix. Difference-in-differences on the staggered move to market dispatch across 98 power control areas, 1999-2012, with area and region-date-hour fixed effects. Outcomes are logs of trade volume, out-of-merit MWh, gains from trade and out-of-merit cost. The preferred version takes each outcome minus its value predicted from the previous year's dispatch rule, estimated by random forest. The result is an average effect on the areas that switched. Errors are block-bootstrapped or clustered by area-month.

## Findings

- Cicala estimates that the move to market dispatch in US control areas caused a roughly 20% rise in gains from trade across areas and a 20% fall in out-of-merit costs, worth about $3 billion a year in lower production costs, based on 1999-2012 data (p.42). This is an average effect on the areas that adopted markets, not on all areas (p.22). (p. 42)
  > I find that market-based dispatch has caused a roughly 20% increase in the gains from trade due to reallocated production across power control areas, while also reducing out of merit costs by 20%–a reduction in production costs of about $3B per year.
- The $3 billion a year is the estimated percentage effect multiplied by the base it applies to in market areas: over $4.2 billion a year of trade surplus, giving nearly $1 billion, plus about $10 billion a year of out-of-merit costs, which brings the total to about $3 billion (p.33). The split between fewer uneconomic units and more trade is about 2 to 1 (p.4). The paper does not state a dollar year. (p. 33)
  > With over $4.2B in trade surplus in market PCAs annually, applying the gains from trade treatment uniformly over the treated territories is worth nearly $1B/year.
- In the preferred specification, market dispatch raises the log of gains from trade by 0.191 (standard error 0.048). The simpler difference-in-differences versions give 0.312, 0.350 and 0.258, so the preferred estimate is lower (Table III, p.36). Cicala gives two possible reasons: a slightly smaller estimated shift in output, and fuel price changes that may distort the simpler versions (p.33). Log trade volume rises by 0.098 (standard error 0.029) (Table I, p.34). (p. 36)
  > Market Dispatch 0.312*** 0.350*** 0.258*** 0.191***
- The fall in out-of-merit costs depends on the specification. It is -0.179 log points (standard error 0.033) in the preferred model and -0.186 and -0.164 in the first two, but -0.009 and not significant when area-specific time trends are added without the predicted-dispatch correction (Table IV, p.36). For out-of-merit MWh, where the same trends also shrink the effect, Cicala suggests that the linear trend captures changes the predicted-dispatch method accounts for more finely (pp.31-32). (p. 36)
  > Market Dispatch –0.186*** –0.164*** –0.009 –0.179***
- Out-of-merit cost is the observed cost of generation minus the cost of producing the same MWh from the cheapest installed MW: C(Q) - C*(Q), for each [[Balancing Authority|control area]] and hour (pp.10-11). It is a gross figure, because running a dearer unit is often the right choice given maintenance, [[Transmission Congestion|congestion]] or start-up costs, and the constraint avoided may have cost more. (p. 11)
  > constraints can be measured by the incrementally higher cost unit that must be used:
- Gains from trade for an area with load L and own generation Q are measured as S = C*(L) - C*(Q) + c(Q) × (Q - L): the least cost of serving its load alone, minus the least cost of what it generated, plus net exports valued at its own marginal cost (eq.2, p.12). No trading partner needs to be known, but the formula assumes each area trades until its marginal cost equals the price of power elsewhere including transmission. (p. 12)
  > an importing area equates its marginal generation cost to the transmission-inclusive price of electricity generated elsewhere
- Fuel prices can make a market look better or worse with no change in behaviour. When fuel is dear the supply curve is steeper, so the same MWh traded shows a larger gain. Cicala's fix is to predict the quantities each unit would have run under last year's dispatch rule and then price those quantities at actual costs (pp.22-23, 33). (p. 33)
  > Higher fuel prices steepen the supply curve, yielding greater gains from trade compared to periods with lower prices.
- By 2012, 60 of the 98 US power control areas that operated in 1999 had moved to market dispatch, in 15 separate overnight events. The share of generating capacity dispatched by markets rose from about 10% to roughly 60% over the study period (p.8). About 40% of US electricity was still generated by plants dispatched by the local balancing authority (p.42). (p. 8)
  > As of 2012, 60 of the 98 PCAs operating in 1999 had adopted market dispatch,
- Roughly 90% of US generation was consumed inside the control area that produced it in the 1999-2012 data, measured hour by hour. Cicala notes that regulators usually report net flows between areas, which hides this (p.20). (p. 20)
  > roughly 90% of generation is effectively consumed in its local PCA
- The largest cuts in out-of-merit generation come in the low-demand seasons when utilities maintain large units and refuel nuclear plants, and trade volume rises at the same time. Cicala reads this as markets steering utilities away from covering outages with their own dearer units and towards cheaper power from other areas. Gains from trade are also large in summer, when the displaced units are dearer, and much smaller in winter (p.39). (p. 39)
  > This indicates that markets keep utilities from favoring their own higher-cost units during maintenance, and instead coordinate supply of lower-cost power across PCAs.
- Maintenance, congestion and deliberate withholding all look the same in this measure: a dearer unit runs in place of a cheaper one, and only intent differs. Cicala does not assign motives, so his estimate is the net of market power losses and coordination gains (p.11). He notes that [[Peak Demand|peak demand]] creates the chance to profit by taking a cheap unit offline, yet finds lower out-of-merit costs throughout the year on net, and says diligent market monitoring has made such withholding more difficult (p.39). (p. 11)
  > It should be clear that legitimate maintenance, congestion, etc. is observationally equivalent from a welfare perspective to the exertion of market power–they differ by intent only.
- The reported standard errors treat each area-month as an independent observation. Cicala says that if only the 98 control areas are independent, the reported standard errors roughly double (p.27). (p. 27)
  > If one believes that there are truly really only 98 (PCA) independent observations, the reported standard errors roughly double.
- The dataset holds over 530 million unit-hours for 1999-2012 (p.15). It joins hourly load from [[FERC Form 714]] with [[Environmental Protection Agency|EPA]] emissions monitoring data, [[Energy Information Administration|EIA]] monthly generation and fuel cost forms, [[Nuclear Regulatory Commission|NRC]] daily nuclear output, streamflow and wind speed records, and daily gas prices at 65 hubs (pp.15-16, 57, 60). Fossil fuel spending in it averaged about $72 billion a year (p.18). (p. 15)
  > generating unit level from 1999-2012 (over 530 million unit-hour observations)
- Hourly load by control area is hard to rebuild from FERC Form 714: there was no required format for hourly data until 2006, daylight saving is handled in different ways, and some years are missing (p.48). [[Midcontinent Independent System Operator|MISO]] stopped releasing load for its former control areas after it took over reporting in 2009, so those areas are estimated for 2009-2012 (p.50). The LASSO estimates miss by less than 5% on average when tested on held-out years (pp.48-49). (p. 48)
  > Until 2006, there was no required submission format for hourly load data
- EPA hourly emissions data reports [[Gross Load|gross generation]], so it must be scaled to net: hourly net output = hourly gross output × (EIA monthly [[Net Generation|net generation]] ÷ the month's total gross generation). Plant own use is typically about 6%. For [[Combined-Cycle Gas Turbine|combined cycle]] units the ratio can exceed 1, peaking near 1.4 for some, because the monitored data can leave out one of the two generation cycles (p.53). (p. 53)
  > usage (typically about 6%) must be subtracted to measure how much power is being sent to the grid.
- Cicala calls these short-run estimates and part of a larger story. They come from a grid built for reliability rather than large trade between regions, which caps the gains his method can detect. He expects that cap may relax over time if locational prices reveal profitable transmission investments (p.42). Effects on investment incentives are not measured (p.4). (p. 42)
  > These short-run estimates are based on responses to institutional changes imposed on a grid that was built for reliability rather than massive trans-regional exchange.

## Mental Models

- **Compare imperfect institutions with each other:** Evidence that a market has flaws does not show that it is worse than the alternative. The test is whether the market, with all its flaws, does better than the regulated dispatch it replaces (pp.3, 9-10).
- **Market dispatch and retail restructuring are two different changes:** Dispatch and transmission access changed through federal action, except in [[Electric Reliability Council of Texas|ERCOT]], while states ended [[Cost-of-Service Regulation|cost-of-service regulation]]. Every state that restructured ended up with market dispatch, but many areas joined markets and kept traditional [[Frequency Regulation|regulation]], including most of [[Midcontinent Independent System Operator|MISO]] and all of [[Southwest Power Pool|SPP]] (p.9). A study of one is not evidence on the other.
- **Predict the quantities, then price them:** To build a no-change case when prices move, model the decision (which units run) from last year's behaviour and apply this year's prices to the result. The effect is then how much worse last year's rule predicts behaviour after the policy change, compared with areas that had no change (pp.22-25).
- **The value of extra trade shows the size of the cost gap:** Gains from trade rose by more than trade volume. That implies the added trade replaced power that was much dearer than the power that took its place, because trade between areas with equal marginal costs would add no value (p.32).

## Limitations

- Version mismatch: the registry names the 2022 American Economic Review article, but the text is NBER Working Paper 23053 from January 2017, which had not been peer reviewed. The two versions were not compared, and the 5 percent cost cut in the registry note does not appear in this version.
- The data ends in 2012, before the southern expansion of [[Midcontinent Independent System Operator|MISO]] in December 2013 and other later changes the paper mentions.
- Areas without markets may be affected by their neighbours' markets, which breaks a key assumption. Cicala's example is [[Tennessee Valley Authority|TVA]] exporting more after [[PJM Interconnection|PJM]] grew, which would understate the effect (p.26).
- Costs cover fuel and emission allowances. Labour, operations and maintenance costs are left out, and start-up and ramping costs show up only as out-of-merit cost (pp.10-11, 26).
- The estimate is one average over markets with different rules and over different prior arrangements, such as power pools and bilateral markets (pp.4, 22).
- Reductions in out-of-merit costs begin one month before market dispatch in the event chart (p.33).
- Part of the data is estimated: missing load, small fossil units spread over the highest-load hours, and hydro and wind output shaped by streamflow and wind speed (pp.18, 48-57). Coal and oil cost data came under a non-disclosure agreement with [[Energy Information Administration|EIA]] (p.16).
- The paper measures generation cost, not the retail price customers pay (p.9).

## Implications

- When a region weighs joining or leaving an organised market, dispatch savings can be framed as a percentage applied to its own out-of-merit cost and trade surplus, not as a flat national dollar figure. Extending the estimate to areas that never joined a market needs a stronger assumption (p.22).
- Claims that market power cancels the benefits of markets need to be tested on net outcomes. In this sample the net effect was lower cost.
- Studies that compare trade gains before and after a market change should correct for fuel prices, since the uncorrected estimate here was larger.
- Anyone rebuilding hourly supply and demand from public data should plan for gaps in [[FERC Form 714|Form 714]] load, gross-to-net scaling of [[Environmental Protection Agency|EPA]] data and missing control-area load in [[Midcontinent Independent System Operator|MISO]] after 2009.

## Concepts

- [[Merit Order]]
- Out-of-Merit Cost
- Gains from Trade Across Balancing Areas
- Difference-in-Differences
- [[Organized Wholesale Market]]
- [[Balancing Authority]]
- [[Regional Transmission Organization]]
- [[Electricity Restructuring]]
- [[Vertically Integrated Utility]]
- [[Short-Run Marginal Cost]]
- [[Counterfactual Baseline]]
- [[Physical Withholding]]
- [[Transmission Congestion]]
- [[Locational Marginal Pricing]]
- [[Total Interchange]]
- [[FERC Form 714]]
- [[Continuous Emissions Monitoring System]]
- [[Power Plant Operations Report]]
- [[Imputed Demand]]
- [[Net-to-Gross Ratio]]
- [[Net Generation]]
- [[Heat Rate]]
