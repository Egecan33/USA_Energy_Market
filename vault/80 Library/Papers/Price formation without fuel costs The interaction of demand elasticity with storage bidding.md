---
type: paper
title: Price formation without fuel costs The interaction of demand elasticity with storage bidding
authors:
- Tom Brown
- Fabian Neumann
- Iegor Riepin
year: 2025
venue: Energy Economics
doi: 10.1016/j.eneco.2025.108483
url: https://doi.org/10.1016/j.eneco.2025.108483
importance: recent
fulltext: true
pillars:
- wholesale-design
- storage-flexibility
- data-analytics
tags:
- pillar/wholesale-design
- pillar/storage-flexibility
- pillar/data-analytics
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

Tom Brown, Fabian Neumann, Iegor Riepin (2025). *[[Price Formation|Price formation]] without fuel costs: The interaction of demand elasticity with storage bidding*. Energy Economics.

[doi:10.1016/j.eneco.2025.108483](https://doi.org/10.1016/j.eneco.2025.108483)

## Summary

Many studies conclude that energy-only markets break down at very high wind and solar shares: prices sit at zero most of the time, then spike, and cost recovery hangs on a few hours. Brown, Neumann and Riepin argue that much of this is an artefact of modelling demand as perfectly inelastic.

Their theory says that storage takes over the role of fuel. The value of the stored medium sets what storage will pay to charge and what it asks to discharge, and scarcity prices set by consumers give that medium its value. If demand slopes smoothly, a long-term [[Capacity Expansion Model|capacity expansion model]] and a short-term dispatch model with the same capacities give identical prices. With a step-shaped demand curve, storage fixed costs leak into long-term prices and the two can diverge.

They test this for Germany, Spain and the UK with 70 years of weather, using only [[Onshore Wind Power|onshore wind]], solar, batteries and hydrogen storage. In the German case, moving from inelastic demand to an elasticity of about -5% cuts zero-price hours from 89% to 31% and hours above €400/MWh from 8.5% to 3.9%. Prices also vary less between weather years. A simple rule, bidding hydrogen storage at a constant value with 96 hours of foresight, runs the elastic German case on 35 unseen weather years with a welfare loss of just 0.1% against [[Perfect Foresight|perfect foresight]]. Results for Spain and the UK are reported as consistent.

The result is not free of stress. Demand is cut by 20% for one to two days roughly every other year, and 5% less capacity still doubles average prices in the German case. The authors conclude that the [[Energy-Only Market|energy-only market]] can still play a key role, but that it may not be enough on its own for a low-cost renewable system, so investment support may still be advisable.

## Question

Do energy-only markets lose workable [[Price Formation|price formation]] when wind, solar and storage replace fuel-burning plants, or do those results come from modelling demand as perfectly inelastic?

## Method

Read all 41 pages, including appendices. The text is arXiv version 2 (February 2025), a preprint submitted to Energy Economics, not a verified copy of the published article. The paper derives [[Price Formation|price formation]] from the optimality conditions of a welfare-maximising model, then runs [[PyPSA]] for Germany, Spain and the UK, one country at a time, with hourly weather for 1951 to 2020 and average demand of about 100 MW. Technologies are [[Onshore Wind Power|onshore wind]], solar, batteries and hydrogen storage, with costs mostly from Danish Energy Agency projections for 2030 (2020 euros, 7% discount rate). It compares long-term models that choose capacities with short-term models that hold them fixed; inelastic demand up to a €2,000/MWh [[Value of Lost Load|value of lost load]] with a three-segment demand curve whose elasticity is -5% at €100/MWh, a level taken from empirical work on the German market; capacity shifts of plus or minus 5%; and [[Perfect Foresight|perfect foresight]] with a 96-hour rolling horizon on 35 weather years not used to size the system. These are simulations, not estimates from market outcomes.

## Findings

- With zero-cost wind and solar, storage and sloped demand, four things can set the price. Wind and solar set it at zero only when their output exceeds both peak regular demand and storage charging capacity. Storage charging sets it when output exceeds demand but not charging capacity. Storage discharging sets it when demand exceeds output but not discharge capacity. When demand exceeds both, consumers' willingness to pay sets it. That last case, [[Scarcity Pricing|scarcity pricing]], matters because it helps give stored energy its opportunity cost. (p. 3)
  > VRE availability, either the demand (1), storage (2) and (4) or wind and solar
- How storage bids: it pays up to charging efficiency times the value of the stored medium, and offers to discharge at that value divided by discharging efficiency (equations 4 and 6). In the paper's example, hydrogen worth €100/MWh means an electrolyser with 70% efficiency bids €70/MWh for electricity and a hydrogen turbine with 50% efficiency offers at €200/MWh. The 70% is illustrative; the simulations assume 62.2% for electrolysis (Table S1). (p. 6)
  > the electrolysis with efficiency 70% bids 70 e/MWh for consum-
- With storage present, a long-term [[Capacity Expansion Model|capacity expansion model]] and a short-term dispatch model with the same capacities give identical hourly prices if the aggregate demand curve is strictly decreasing, so that each demand level maps to one price. This holds even at very low elasticity. With a step-shaped curve, such as fixed demand up to a [[Value of Lost Load|value of lost load]], storage fixed costs can enter long-term prices but not short-term ones, and the two can diverge. A strictly rising supply curve would also be sufficient. (p. 5)
  > a smooth elastic demand curve with a different price for each demand, prices will be identical.
- In the German model with 70 weather years, moving from inelastic demand (up to €2,000/MWh) to a demand curve with -5% elasticity cuts the share of zero-price hours from 89% to 31%, and the share of hours above €400/MWh from 8.5% to 3.9%. (p. 7)
  > price hours reduces from 89% to 31%, and the fraction of hours
- Price duration curves from models with perfectly inelastic demand are not stable. As the sample grows from 1 to 70 weather years they become more extreme, because high prices cluster in the worst wind years and prices collapse elsewhere. The authors therefore call the strong price splits in earlier studies modelling artefacts that should not be taken at face value. They add that modelling flexible demand as virtual storage does not fix this; smoothly sloped demand curves are needed. (p. 7)
  > models with perfectly inelastic demand are not robust enough
- System cost [[Per-Unit Voltage|per unit]] of electricity supplied is 9.3% lower with elastic demand in the German 70-year model, as more demand curtailment replaces some storage capacity. The text sets 46 MW of firm capacity against 70 MW in the inelastic case. Table S4 suggests these use different baselines: the 9.3% matches demand that is inelastic up to €2,000/MWh (€100.30 to €91.02/MWh), where firm capacity is 57 MW, while 70 MW belongs to the case with no price limit. Average load served is also higher in the elastic case (105.94 against 99.95 MW). (p. 8)
  > case is also 9.3% lower than in the inelastic case, as higher
- Elastic demand softens capacity errors but does not remove them. In the German 70-year dispatch model, average prices rise 104% with 5% less capacity and fall 63% with 5% more (€98.02/MWh to €199.60 and €35.85, Table S4). With demand inelastic up to €2,000/MWh, the same shifts move the average from €96.37/MWh to €570.98 and €8.67. The authors read the elastic response as an incentive for entry or exit back towards equilibrium. (p. 8)
  > by 104% with 5% less capacity and go down by 63% with 5%
- The price of smoother prices is regular demand reduction. In the elastic case, demand falls by 20% for one to two days roughly every other year during dark, windless spells, and the 70-year sample contains two events lasting 10 days. The authors say this can be a problem for some consumers when reductions last more than a few hours. (p. 8)
  > are reductions of 20% lasting 1-2 days roughly every other year
- Forcing reserve hydrogen turbine capacity into the system outside the market leaves the main findings unchanged in a 20-year German sensitivity with a linear demand curve. Elastic prices stay stable and match between the two models. With inelastic demand, short-term prices rise drastically above long-term prices as reserve capacity grows. Some high-price episodes disappear, but total welfare is lower because the setup is outside the model's equilibrium. (p. 20)
  > Overall, our findings remain unchanged with reserve capacity procured outside the market.
- Annual revenues by technology vary less from year to year with elastic demand in the German 70-year model. Wind and solar also have a natural volume-price hedge: high output lowers prices and low output raises them, which keeps their revenues in an even tighter range. The authors argue that steadier prices would reduce risk for investors. (p. 24)
  > Wind and solar revenues benefit from a natural volume-price hedge: higher availability lowers prices while lower availability raises them
- Limited foresight costs little welfare but raises prices. On 35 unseen German weather years with elastic demand, a 96-hour horizon and a constant hydrogen value lift the average price from €95.4 to €126.2/MWh compared with [[Perfect Foresight|perfect foresight]], while total welfare falls 0.1%. A 48-hour horizon does only slightly worse; going from 48 to 96 hours lowers average prices by around 4%. The text also reports peak curtailment up 23.2% and load served down 0.8%, but in Table S5 those two match the 48-hour run; the 96-hour column implies about 15% and 0.7% (own calculation). (p. 9)
  > 95.4 e/MWh to 126.2 e/MWh. This reflects the cost of lacking
- Bidding storage at a constant value steadies prices even when demand is inelastic. It leaves two main non-extreme price levels, one for charging and one for discharging, besides zero and load-shedding hours. In the German inelastic case on unseen years, the average price is €338.29/MWh with perfect foresight and €131.32 with 96-hour foresight and constant bids (Table S5). The authors note that the constant value was imposed from outside, inspired by the elastic case, and did not arise in the inelastic model. (p. 9)
  > constant MSV acts to regularise prices, resulting in two main
- Cost recovery is exact in the long-term model, following its zero-profit rule. With 96-hour foresight on unseen weather years and elastic demand, all assets exceed or come close to full recovery in the German case, the lowest being the electrolyser at 97.2%. With 5% too much capacity, recovery falls to between 67% and 82%; with 5% too little, profits run from 14% to 190%. (p. 9)
  > recovery. The lowest cost recovery is 97.2% for the electrolyzer.
- Letting demand shift between nearby hours weakens the result. With cross-price effects over four hours, peak prices rise, jumps in price increase, and hydrogen turbine capacity grows 20%, from 46 to 56 MW, in the German case. Prices in the long-term and short-term models then match in the vast majority of hours but not all. Larger shifting terms intensify the spikes. The authors say realistic values for these terms are unclear, while the main text describes the effect on results as limited. (p. 15)
  > the capacity of hydrogen turbine increases by 20% to 56 MWel. compared to the 46 MWel. without cross-elasticity.
- The authors' policy reading is qualified. Their results suggest the [[Energy-Only Market|energy-only market]] remains functional at high wind and solar shares, but it may not be sufficient on its own for a low-cost renewable system, because investors still face weather, price and policy risk. Investment subsidies, contracts for difference or [[Feed-In Tariff|feed-in tariffs]] may still be advisable. The tension between allowing scarcity prices and paying dispatchable plants through capacity markets is also present in their scenarios, as it is today. (p. 10)
  > However, it may not be sufficient on its own to attain a low-cost

## Mental Models

- **The stored medium is the fuel:** Treat the [[Value of Stored Energy|value of stored energy]] as a fuel price. Storage offers like a generator at that value divided by discharge efficiency, and buys like a consumer at that value times charging efficiency. Zero-fuel systems then still have a supply curve with non-zero steps. The authors draw the parallel with water values in hydro systems and with fossil fuels, whose prices also mix production and opportunity costs.
- **Slope somewhere removes the jump:** Steps on both the demand and the supply side leave prices undetermined between zero and the cap. A slope on either side, even a small one, gives each quantity its own price.
- **Three stress tests for a price forecast:** Before trusting a modelled price duration curve, lengthen the weather sample, fix the capacities and rerun dispatch only, and shift capacity by 5% each way. The paper's inelastic cases change shape under all three; its elastic cases keep their shape better, though average prices still move a lot when capacity shifts.

## Limitations

- The system is stylised: one country at a time, only wind, solar, batteries and hydrogen in the main runs, the same demand curve in every hour and about 100 MW of average demand. The results are not forecasts for real markets.
- The -5% elasticity comes from studies of recent German demand, which the introduction describes as industrial consumers, and is applied to a future system and to Spain and the UK. The paper tests -2.5% and -10%, but does not establish which value will hold.
- The authors call a constant storage value a strong assumption: real operators would adjust bids to their fill level and forecasts, and a flat price would not let storage recover its costs through arbitrage. They also assume perfect forecasts within the 96-hour window.
- Even in the elastic case, 5% less capacity doubles average prices and some demand reductions last for days, so stable here means more stable than the inelastic case.
- Some figures in the text do not line up with the appendix tables. The 9.3% cost saving and the 70 MW firm capacity use different inelastic cases (Table S4), and several figures reported with the 96-hour results match the 48-hour columns (Table S5).
- The authors say the modelled spread of prices is comparable to that of the last 19 years, but note that those historical prices do not yield full cost recovery, because aspects such as renewable subsidies are not included.
- The text read is the February 2025 preprint; differences from the published article were not checked. The authors declare no competing interests; the model framework, [[PyPSA]], is partly their own work.

## Implications

- When a study shows mostly zero prices with rare extreme spikes, check whether demand has a slope before using its revenue or storage value results.
- Prices taken from a long-term [[Capacity Expansion Model|capacity expansion model]] should be treated with care unless a dispatch run with fixed capacities reproduces them.
- Storage bids based on an average [[Value of Stored Energy|value of stored energy]] can be a workable starting point for long-duration dispatch in a model, with the cost of limited foresight reported alongside.
- The paper supports keeping energy prices as the [[Signal Energy|signal]] for dispatch and investment. It does not show that capacity payments or revenue support are unnecessary.

## Concepts

- [[Energy-Only Market]]
- [[Price Formation]]
- [[Scarcity Pricing]]
- [[Value of Lost Load]]
- Price Elasticity of Demand
- Price Duration Curve
- [[Value of Stored Energy]]
- [[Long-Duration Energy Storage]]
- [[Energy Arbitrage]]
- [[Round-Trip Efficiency]]
- [[Capacity Expansion Model]]
- [[Perfect Foresight]]
- [[Shadow Price]]
- [[Merit Order]]
- [[Load Flexibility]]
- [[Market Value of Renewable Generation]]
- [[Missing Money]]
- [[Resource Adequacy]]
- [[Capacity Market]]
- [[Capacity Mechanism]]
- [[Contract for Differences]]
