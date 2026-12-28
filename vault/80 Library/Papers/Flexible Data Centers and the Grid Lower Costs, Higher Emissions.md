---
type: paper
title: Flexible Data Centers and the Grid Lower Costs, Higher Emissions
authors:
- Christopher R. Knittel
- Juan Ramon L. Senga
- Shen Wang
year: 2025
venue: National Bureau of Economic Research
doi: 10.3386/w34065
url: https://doi.org/10.3386/w34065
importance: recent
fulltext: true
pillars:
- storage-flexibility
- demand-load-growth
- generation
- data-analytics
tags:
- pillar/storage-flexibility
- pillar/demand-load-growth
- pillar/generation
- pillar/data-analytics
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

Christopher R. Knittel, Juan Ramon L. Senga, Shen Wang (2025). *Flexible Data Centers and the Grid: Lower Costs, Higher Emissions?*. National Bureau of Economic Research.

[doi:10.3386/w34065](https://doi.org/10.3386/w34065)

## Summary

Knittel, Senga and Wang ask what happens to a power system when data centers can move work across hours. They add shiftable [[Computational Load|data center load]] to GenX, a least-cost [[Capacity Expansion Model|capacity expansion model]], and run it for 2030 in the Mid-Atlantic, Texas and [[Western Electricity Coordinating Council|WECC]]. Scenarios vary how far load can move (1 to 24 hours) and how much of the shiftable load, capped at 20% of the total, is flexible (1% to 100%). The baseline is flat data center load.

[[Load Flexibility|Flexible load]] moves out of peak hours and flattens [[Net Load|net load]]. That has two effects. It raises the value of wind and solar, and it lets inflexible baseload plants run more steadily. Total system cost falls in every scenario, by up to 4% in the Mid-Atlantic, 5% in Texas and 2% in WECC. The share of load that can move matters more than how far it can move, and returns diminish.

Emissions depend on which effect wins. In Texas, where renewables supply about 54% of generation, flexibility adds wind, retires coal and nuclear, and cuts CO2 by up to 40% against an inflexible system. In the Mid-Atlantic and WECC, coal that survives runs more evenly and emissions rise by up to 3%. When the authors raise renewable costs in Texas to 1.3 times the base, the benefit reverses there too, with emissions up by as much as 5%.

The authors conclude that flexibility should be paired with clean energy policy. The model is stylized: one representative year, a central planner with [[Perfect Foresight|perfect foresight]], no cost of shifting and no limits on new building. It is a working paper that has not been peer reviewed.

## Question

How does the [[Temporal Flexibility|temporal flexibility]] of [[Computational Load|data center load]] change power system operations, investment, retirements, cost and CO2 emissions in the Mid-Atlantic, Texas and [[Western Electricity Coordinating Council|WECC]] under projected 2030 load?

## Method

Scenario modeling, not measurement. The authors modify GenX, a mixed integer linear [[Capacity Expansion Model|capacity expansion model]] that minimizes annual system cost over a representative year with [[Perfect Foresight|perfect foresight]]. [[Computational Load|Data center load]] follows [[Electric Power Research Institute|EPRI]]'s High Growth case for 2030 and is flat by hour. The three regions together host 82% of projected 2030 US [[Data Center|data center]] demand (p.4). Shiftable load is treated like storage, limited by a shifting horizon (1 to 24 hours) and a flexible share (1% to 100% of a shiftable part equal to 20% of load). Results are compared with a no-flexibility run and, for emissions, with a run without data center growth. Inputs come through PowerGenome: [[National Laboratory of the Rockies|NREL]] ATB 2022 costs, [[Energy Information Administration|EIA]] Form 860 plants, NREL load profiles, [[Annual Energy Outlook|AEO]] 2022 fuel costs for 2030 and [[Environmental Protection Agency|EPA]] zones and transfer limits. [[Inflation Reduction Act]] credits are included, and coal, nuclear and hydro cannot be added. Mid-Atlantic net imports are fixed at 2022 hourly values. The working paper and its supplement were read in full (35 pages). Several tables and all charts have no readable values in the extracted text.

## Findings

- In the modeled 2030 systems, [[Flexible Data Center|data center flexibility]] lowers total annual system cost in every scenario: by up to 4% in the Mid-Atlantic, 5% in Texas and 2% in [[Western Electricity Coordinating Council|WECC]], compared with the same [[Computational Load|data center load]] without flexibility. The figure covers investment, operation, fuel and startup costs net of tax credits, but no cost for shifting the computing work itself. (p. 14)
  > with reductions of up to 4% in the Mid-Atlantic, 5% in Texas, and 2% in WECC compared to a no flexibility scenario.
- The share of data center load that can move limits the modeled savings more than the number of hours it can move. In Texas a 2% cost cut is out of reach if only 10% of the load is flexible, whatever the horizon. It needs a flexible share of between 21% and 49%, and each added share yields less. (p. 14)
  > To achieve that 2% reduction, the share of flexible workload has to be increased to a value between 21 to 49%.
- Where the modeled savings come from differs by region. In the Mid-Atlantic they come from less investment in new gas and the retirement of part of the coal fleet, which avoid fuel and fixed O&M costs, while variable O&M rises because the remaining coal plants run more. In Texas they come from lower fuel and variable O&M spending on thermal plants, which requires more investment in new wind. WECC is similar to Texas, but the added investment is mainly in solar. (p. 14)
  > the savings come from a reduction of investments in new natural gas
- In the Texas runs, flexible data centers cut annual CO2 emissions by up to 40% compared with an inflexible system. A flexible Texas system can even emit less than one with neither [[Data Center|data center]] growth nor flexibility. In the Mid-Atlantic, more flexibility raises emissions. (p. 11)
  > In Texas, emissions fall significantly by up to 40%. But in the Mid-Atlantic, we observe a counterintuitive result: greater data center flexibility leads to higher CO2 emissions.
- In the Mid-Atlantic and WECC runs, system-wide emissions rise by as much as 3% with data center flexibility even though costs still fall. Renewable penetration is lower there, and the coal units that survive retirement can run more evenly. (p. 5)
  > renewable penetration is lower, coal units that survive retirements can run more uniformly, and system-wide emissions rise by as much as 3%, even though costs still fall.
- The Mid-Atlantic result comes from two effects in sequence. Load first moves to hours with high wind and solar output, which cuts thermal generation. Once that renewable potential is used up, further load moves to hours when cheap thermal plants are available, above all baseload coal. (p. 11)
  > once VRE potential is exhausted, the second effect emerges with additional load shifted to hours when cheap thermal generation is available, particularly baseload coal
- With full flexibility, average hourly coal utilization in the modeled Mid-Atlantic rises from 50% to 59%. Coal runs at 68% to 78% utilization for 4,526 hours of the year (52%), against 898 hours (10%) without flexibility. (p. 11)
  > With full flexibility, average hourly coal utilization in the Mid-Atlantic rises from 50% to 59%.
- A counterfactual ties the emissions result to renewable costs. When investment and fixed O&M costs of renewables in Texas are set to 1.3 times the base, their share falls to 21%, coal is not retired, and data center flexibility raises emissions by up to 5% against an inflexible system. (p. 11)
  > Data center flexibility increases emissions relative to an inflexible system by up to 5% at renewables that cost 1.3 times the base prices
- Before any flexibility, projected 2030 data center growth raises modeled annual CO2 emissions by 47 Mmt (20%) in the Mid-Atlantic, 55 Mmt (58%) in Texas and 46 Mmt (24%) in WECC. The comparison is a system in which data centers keep their earlier share of load (2022 in the Figure 7 caption, 2023 in the supplement). (p. 10)
  > increases annual CO2 emissions by 47 Mmt (20%), 55 Mmt (58%), and 46 Mmt (24%) for the Mid-Atlantic, Texas, and WECC regions, respectively.
- The regional split follows the modeled generation mix. Renewables supply about 54% of generation in Texas (39% wind, 15% solar), 22% in the Mid-Atlantic and 33% in WECC. Support for renewables dominates in Texas and gas generation rises there as a fast-ramping complement to wind. Support for baseload is stronger in the other two regions, where the need for flexible gas falls. (p. 9)
  > renewable generation of around 54% (39% wind, 15% solar) of total mix, compared to 22% (10% wind and 12% solar) in the Mid-Atlantic and 33% (14% wind and 19% solar) in WECC.
- The best hours to shift into differ by region. On modeled summer days, load moves from night to midday in the Mid-Atlantic and WECC, but often away from midday in Texas, where high cooling demand and limited baseload put the [[Net Load|net load]] peak at midday. In winter all regions shift from early morning and early night toward midday. (p. 6)
  > load is frequently shifted away from the midday in Texas
- At high flexibility in Texas (at least 80% of the shiftable load and a 24-hour horizon), modeled retirements of existing nuclear and coal capacity approach or exceed 80% and 90%. Retirement decisions in the Mid-Atlantic and WECC are largely insensitive to flexibility, although coal retirements increase in the first and gas retirements in the second. (p. 25)
  > nuclear and coal retirements approach or exceed 80% and 90%, respectively.
- Flexibility changes what the model builds. In Texas, new wind rises from about 46 GW to over 58 GW and solar from 19 GW to 22.5 GW. In the Mid-Atlantic, new solar reaches over 52 GW while new gas drops from over 14 GW to below 6 GW. The model has no limit on how much can be built by the model year. (p. 27)
  > natural gas investment drops from over 14 GW to below 6 GW, indicating that flexible demand can substitute for peaking gas capacity
- Flexible data center load competes with batteries in the model, because both move energy across hours. New Mid-Atlantic batteries never exceed 2 GW and decline once the flexible share passes 60%. New battery capacity is negligible in Texas and zero in WECC in all flexibility scenarios. (p. 27)
  > This decline can be attributed to functional competition between batteries and flexible data center loads, as both serve similar roles in providing [[Temporal Flexibility|temporal flexibility]] to the power system.
- The model treats a flexible data center like storage. With $Y_t$ the net demand still owed at hour $t$, $D_t$ demand deferred, $S_t$ shifted demand served, $L_t$ scheduled load, $C$ site capacity, $s$ the flexible share and $h$ the horizon in hours: $Y_t=Y_{t-1}-S_t+D_t$. Demand owed at $t$ must be served within $h$ hours, and advanced demand (negative $Y_t$) must be offset by deferrals within $h$ hours. Deferral is capped by $D_t\le sL_t$ and catch-up by [[Effective Spare Capacity|spare capacity]], $S_t\le C-L_t+D_t$. (p. 17)
  > data centers that can shift load temporally are modeled similarly to storage assets that can ”store” demand from each hour and must be deployed elsewhere within the shifting horizon.
- Data center load in the model is scaled from [[Electric Power Research Institute|EPRI]] state shares. For Texas Zone 1, 418.2 TWh of 2030 demand less a 4.59% data center share leaves 399 TWh of other load. Dividing by (100% - 25.28%), the high growth data center share, gives 534 TWh in total and 135 TWh of data center load, spread evenly over 8,760 hours. (p. 23)
  > There is a high growth forecast of 25.28% of Texas 2030 load will come from Data Centers
- The authors argue that policymakers should consider ways to incentivize or require flexible data center operation, such as [[Dynamic Pricing|dynamic pricing]] or [[Demand Response|demand response]] programs, and should pair them with clean energy policies such as [[Carbon Price|carbon pricing]], investment incentives or [[Renewable Portfolio Standard|renewable portfolio standards]]. Without adequate clean generation, they write, flexibility can raise emissions by reinforcing coal. (p. 15)
  > coupling it with strong clean energy policies such as carbon pricing, investment incentives, or renewable portfolio standards, to ensure emissions reductions accompany cost savings.

## Mental Models

- **Flexibility amplifies the existing mix:** Shifted load goes to the cheapest hours. Where those hours are filled by wind and solar, flexibility displaces thermal generation. Where cheap coal fills them, flexibility gives coal a steadier run. The emissions effect belongs to the surrounding resource mix and investment environment, not to flexibility itself.
- **[[Load Flexibility|Flexible load]] as a battery:** A [[Data Center|data center]] that defers work stores demand and must release it within the shifting horizon, limited by spare site capacity. The model therefore finds it competing with batteries and peaking gas.
- **Width before length:** In these runs the share of load that can move limits savings more than how many hours it can move. A long horizon cannot make up for a small flexible share. The label is the miner's, the result is the authors'.

## Limitations

- All results are model outputs for a stylized 2030 system. The authors describe a representative year in which a single central entity decides investment, dispatch and data shifting. Decentralized decisions are left to other work.
- Data centers shift freely within the horizon, with no ramping need, no disruption and no modeled cost of shifting, so the savings are before any cost to the [[Data Center|data center]].
- Wind, solar and load series are deterministic and dispatch has [[Perfect Foresight|perfect foresight]]. The paper calls flexibility a low-cost reliability resource, but it reports no reliability metric.
- New capacity has no build limits and is assumed ready by the model year, which matters for results such as over 58 GW of new Texas wind.
- Inputs are dated for a 2025 paper: costs from [[National Laboratory of the Rockies|NREL]] ATB 2022, fuel prices from [[Annual Energy Outlook|AEO]] 2022 and tax credits from the [[Inflation Reduction Act]]. No run without those credits is reported.
- Mid-Atlantic net imports are fixed at 2022 hourly values, and transmission is a pipeline flow model limited only by line capacity.
- This is an NBER working paper that has not been peer reviewed. It was funded by the Future Energy Systems Center of the MIT Energy Initiative, and the authors declare no competing interests.
- Heatmaps, charts and several supplementary tables (load by zone, existing plants, costs, heat rates, fuel prices) are not readable in the extracted text, so only figures stated in the prose are captured.

## Implications

- Read emissions claims for [[Load Flexibility|flexible load]] by region and generation mix. In these runs the same flexibility cuts CO2 by up to 40% in Texas and raises it in the Mid-Atlantic.
- For cost savings, ask first what share of the load can move, since a longer shifting window did not replace a larger flexible share in the model.
- Batteries, new peaking gas and flexible data centers fill overlapping roles in the model, so a plan that counts all three may overstate the need for some of them. This is the miner's inference from the displacement result.
- The authors want flexibility incentives paired with policies that speed up renewable deployment or lower clean energy costs.

## Concepts

- [[Flexible Data Center]]
- [[Temporal Flexibility]]
- [[Load Flexibility]]
- [[Capacity Expansion Model]]
- [[GenX]]
- [[Net Load]]
- [[Data Center]]
- [[Data Center Utilization]]
- [[Planned Coal Retirement]]
- [[Battery Energy Storage System]]
- [[Peaking Power Plant]]
- [[Perfect Foresight]]
- [[Demand Response]]
- [[Dynamic Pricing]]
- [[Carbon Price]]
- [[Renewable Portfolio Standard]]
