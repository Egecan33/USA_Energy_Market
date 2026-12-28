---
type: paper
title: High resolution modeling and analysis of cryptocurrency mining's impact on power grids Carbon footprint
authors:
- Ali Menati
- Xiangtian Zheng
- Kiyeob Lee
- Ranyu Shi
- Pengwei Du
- Chanan Singh
- Le Xie
year: 2023
venue: Advances in Applied Energy
doi: 10.1016/j.adapen.2023.100136
url: https://doi.org/10.1016/j.adapen.2023.100136
importance: core
fulltext: true
pillars:
- demand-load-growth
- environmental-markets
- reliability-resilience
- wholesale-design
tags:
- pillar/demand-load-growth
- pillar/environmental-markets
- pillar/reliability-resilience
- pillar/wholesale-design
signal: 3
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

Ali Menati, Xiangtian Zheng, Kiyeob Lee, Ranyu Shi, Pengwei Du, Chanan Singh, Le Xie (2023). *High resolution modeling and analysis of cryptocurrency mining’s impact on power grids: Carbon footprint, reliability, and electricity price*. Advances in Applied Energy.

[doi:10.1016/j.adapen.2023.100136](https://doi.org/10.1016/j.adapen.2023.100136)

## Summary

The authors, mostly at Texas A&M with one co-author from [[Electric Reliability Council of Texas|ERCOT]], ask how cryptocurrency mining affects carbon emissions, reliability and prices on the Texas grid. They say most recent studies and reports relied on aggregated data, such as monthly or regional power use. They combine ERCOT measurements of twenty large flexible loads with a synthetic 2,000-bus Texas model.

In the real data, mining load moved strongly against prices and [[Net Load|net load]] from July 7 to 21, 2022, but hardly at all over the whole period from January 2021 to October 2022. The authors cannot tell whether miners were following [[Demand Response|demand response]] orders or reacting to prices.

In the simulations, mines at low-price locations could have a per-MWh footprint below 50% of the system average, while mines placed near wind and solar came out close to the average. The explanation offered is that local prices and local emissions both depend on which generators respond to added load, so price is a better guide than distance to renewables.

On reliability, 10 GW of inflexible mining leaves nearly 25 hours a year of lost load in the current system and nearly 200 in a future scenario with 20% more load and twice the renewables. Full flexibility, or possibly even partial flexibility, could offset the added risk.

On prices, constant mining load could raise prices significantly, while mines that run only below $40/MWh left them almost unchanged in the case shown. The authors conclude that policymakers should bring large miners into wholesale markets and require demand response from them.

## Question

How do the location and flexibility of cryptocurrency mining loads change their effect on carbon emissions, reliability and electricity prices in the Texas grid?

## Method

Correlations use [[Electric Reliability Council of Texas|ERCOT]] SCADA data for twenty large flexible loads at 5-minute intervals, aggregated by county. Carbon and price results come from alternating [[Security-Constrained Unit Commitment|unit commitment]] and [[Security-Constrained Economic Dispatch|economic dispatch]] on a calibrated synthetic 2,000-bus Texas grid for June 28 to August 27, 2020, with mines added at chosen buses either as constant load or as load that stops above $40/MWh. The carbon footprint of mining is the change in system-wide life-cycle emissions divided by mining energy. Reliability uses 10,000 Monte Carlo runs of random generator failures for the current system and two future scenarios.

## Findings

- In [[Electric Reliability Council of Texas|ERCOT]] data, total mining load had a correlation of -0.517 with the system-wide average [[Locational Marginal Pricing|LMP]] during July 7 to 21, 2022, but only -0.042 over January 1, 2021 to October 19, 2022. (p. 2)
  > Total mining load and system-wide -0.042 -0.517 average LMP
- Mining load had a correlation of -0.757 with system-wide [[Net Load|net load]] during July 7 to 21, 2022, against 0.0667 over the whole period from January 1, 2021 to October 19, 2022. Non-mining load in the same two weeks had correlations of 0.971 with net load and 0.378 with average LMP. (p. 2)
  > Total mining load and system-wide net 0.0667 -0.757
- The data do not show why miners cut load at peak times. The authors say it is hard to separate mandatory [[Demand Response|demand response]] orders from voluntary reactions to high prices, though they still treat the loads as proven to be highly flexible. (p. 1)
  > it is difficult to deduce whether the root cause is mandatory demand response orders or spontaneous responses to high LMP
- In the simulated Texas grid, mining added at low-LMP locations could have a [[Per-Unit Voltage|per-unit]] carbon footprint below 50% of the system average. The paper's summary table says the effect of flexibility on per-MWh emissions is not significant, which leaves location as the factor that matters for this result. (p. 2)
  > adding new cryptocurrency mining loads in low LMP locations, such as Loc-B, could potentially lead to a per-unit carbon footprint below 50% of the system average
- Being near wind or solar did not make simulated mines low-carbon. Loads placed at two sets of close-to-renewable buses had per-MWh footprints close to the system average, because prices at those buses were also close to the average. (p. 2)
  > new loads in close-to-renewable locations, such as Loc-A1 and Loc-A2, can lead to per-MWh carbon footprints close to the system average
- Local price can [[Signal Energy|signal]] local emissions. LMP at a bus is a weighted sum of the marginal costs of the generators that respond to added load there, and added emissions use the same weights. In the model, a generator's marginal cost is strongly correlated with its life-cycle emissions per MWh, so a low LMP points to a low added footprint. (p. 3)
  > the LMP at a bus serves as a reliable indicator of local per-unit carbon emission
- The paper measures a mine's carbon footprint as the difference in total system emissions with and without the mine. Emissions are each generator's output (MWh) times a life-cycle factor for its type, summed over all hours, and the result is divided by the mine's MWh to give a per-unit figure. This replaces the usual method of applying the average generation mix. (p. 7)
  > We define the carbon footprint of cryptocurrency mining loads Cm as the difference between the system-wide total carbon emission of the base system C and that of the system with mining loads
- With 10 GW of added inflexible mining load, the simulated current system has nearly 25 hours a year of lost load and 47 GWh a year of energy not served. The authors infer that at most 25 hours a year of halted mining would avoid the harm, without major economic loss. (p. 4)
  > for a system with 10 GW of added mining load, the [[Loss of Load Hours|LOLH]] and EENS are nearly 25 hours and 47 GWh per year, respectively
- In future scenario 2, with 20% more base load and 100% more renewable capacity than today's synthetic grid, lost-load hours with 10 GW of inflexible mining rise to nearly 200 a year. The authors call that critical for reliability, but for a miner it means stopping about 200 hours a year on average. (p. 4)
  > In a future scenario (Fig. 3-a.3), this number increases to nearly 200 hours
- Mining that can shut down could remove its own reliability cost in the simulations. The authors say full flexibility, and even partial flexibility, could potentially offset the harm from new mining load. The partial case tested is flexibility between 2 and 8 p.m. (p. 4)
  > complete or even partial flexibility, could potentially mitigate reliability incidents and completely offset the adverse impact of new mining loads
- Simulated mines that run only when the LMP at their bus is below $40/MWh leave county-level prices almost the same as with no mines, in the instance the paper shows. Constant mining load at the same locations changes prices significantly. (p. 5)
  > almost identical that there only is negligible difference in LMPs whereas there are significant changes in Fig. 4-b
- Over 61 simulated summer days in 2020, with 100 MW or 600 MW of mining added at selected locations, average hourly LMPs could rise significantly when the mines ran constantly and may not do so when they were price-responsive. The figure behind this shows price-responsive runs at 100 MW only; the 600 MW cases are all constant load. (p. 12)
  > LMPs could become significantly higher when constant mining loads are added to the synthetic Texas grid, however, LMPs may not become significantly higher when the loads are price-responsive
- The price disruption is not specific to crypto. The authors say any [[Load Growth|load growth]] would cause the same effect and that they single out mining because it is growing at an unprecedented pace. (p. 5)
  > any types of load growth will lead to the same disruptions
- Mining loads install large amounts of demand quickly, which makes it hard to finish conventional planning studies in time or to attract new generators to cover the load. The authors offer flexibility as the way to close the resulting generation gap. (p. 4)
  > it is difficult to perform conventional planning studies on time
- Citing outside sources, the paper says the US share of the global hash rate rose from nearly 4% to 37% between 2019 and 2022, and power use from 300 MW to 5.7 GW. Texas had more than 1.5 GW of mining operating and was expected to attract nearly 2 GW more a year, a figure cited to the Texas Blockchain Council. (p. 1)
  > increased notably from nearly 4 percent to 37 percent, and its power consumption increased from 300 MW to 5.7 GW
- The authors recommend that policymakers help large mining facilities take part in wholesale markets and require them to provide mandatory demand response. (p. 1)
  > policymakers to facilitate the participation of large mining facilities in wholesale markets and require them to provide mandatory demand response

## Mental Models

- **Ask which generators respond, not which are nearby:** In a meshed grid, the emissions from a new load depend on the generators that raise output to serve it, wherever they are. That is why mines next to wind and solar in this model came out near the system average, while mines at low-price buses could come out below half of it.
- **Count the hours a [[Load Flexibility|flexible load]] must be off:** The paper turns a reliability problem into an hours budget. Lost-load hours with 10 GW of inflexible mining (nearly 25 a year now, nearly 200 in the high-renewables scenario) become the average number of hours a miner would have to stop. The same number looks critical to a grid operator and small to a miner.
- **Two forms of load flexibility:** Price-responsive load stops when the local price passes a threshold set by the miner's break-even price or a [[Demand Response|demand response]] contract. Command-following load stops when the grid operator orders it, and depending on its obligation it may decide not to comply. The first protects the miner's margin, while the second depends on the terms of the obligation.

## Limitations

- The text read is the arXiv version of April 14, 2023, not the journal article in Advances in Applied Energy. All page numbers refer to the arXiv version.
- Carbon, price and reliability results come from a synthetic Texas grid, not from [[Electric Reliability Council of Texas|ERCOT]]'s network or market. The price and carbon runs cover one summer, June 28 to August 27, 2020. The paper excludes a small share of days with no feasible solution and cuts load by 4% on four days to get one.
- The dispatch model uses the same perfect forecast of load and renewables in both stages and commits generators as if mining never switches off. The commitment stage therefore already covers the full mining load, which may help keep prices calm in the price-responsive case.
- The $40/MWh response is described as a reaction to real-time [[Locational Marginal Pricing|LMP]], but Algorithm 1 as extracted sets mining load from the prices of the earlier commitment run. The two descriptions do not match. Load that follows operator commands is defined in the paper but not used in these dispatch runs.
- Reliability runs use generator failure and repair rates from the 1979 IEEE Reliability Test System and give renewable units no failure rate. The paper does not mention transmission outages in this test.
- The claim of no major economic loss counts hours off. The paper does not calculate miners' lost revenue, and it assumes the load is off in exactly the hours that matter.
- The size of the carbon effect is worded in different ways: the abstract says footprints vary by as much as 50% of the system average, while the body says they can fall below 50% of it. Values in Figures 2, 3 and 6 are not readable in the extracted text.
- One co-author works at ERCOT, which supplied the data. The county data are limited to twenty large flexible loads, and many sites were still expanding, so capacity was far above measured demand.

## Implications

- A carbon claim for a [[Large Load|large load]] should rest on how the system responds at its bus. Nearness to a wind or solar plant is not enough evidence in this model.
- A planning study for a [[Load Flexibility|flexible load]] should test which hours it can be off and who can order it off, because the reliability result depends on that and not on annual energy.
- The case for mandatory [[Demand Response|demand response]] rests on simulated full flexibility. The observed data show strong flexibility in one July fortnight and almost no correlation over the longer period.
- The reasoning may extend to other large loads only if they can stop as easily as miners. The paper itself models each mine as fully on or fully off.

## Concepts

- [[Cryptocurrency Mining Load]]
- [[Load Flexibility]]
- [[Demand Response]]
- [[Economic Demand Response]]
- [[Large Load]]
- [[Locational Marginal Pricing]]
- [[Transmission Congestion]]
- [[Loss of Load Hours]]
- [[Expected Unserved Energy]]
- [[Resource Adequacy]]
- [[Security-Constrained Unit Commitment]]
- [[Security-Constrained Economic Dispatch]]
- Locational Marginal Emissions
