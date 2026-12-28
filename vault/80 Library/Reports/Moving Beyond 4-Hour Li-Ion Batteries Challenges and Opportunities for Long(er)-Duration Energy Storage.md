---
type: report
title: Moving Beyond 4-Hour Li-Ion Batteries Challenges and Opportunities for Long(er)-Duration Energy Storage
publisher: National Renewable Energy Laboratory (now National Laboratory of the Rockies)
year: 2023
url: https://docs.nlr.gov/docs/fy23osti/85878.pdf
importance: core
fulltext: true
pillars:
- storage-flexibility
- capacity-adequacy
- generation
tags:
- pillar/storage-flexibility
- pillar/capacity-adequacy
- pillar/generation
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[National Laboratory of the Rockies|National Renewable Energy Laboratory]] (now National Laboratory of the Rockies) (2023). *Moving Beyond 4-Hour Li-Ion Batteries: Challenges and Opportunities for Long(er)-Duration Energy Storage*.

[Source](https://docs.nlr.gov/docs/fy23osti/85878.pdf)

## Summary

This 2023 [[National Laboratory of the Rockies|NREL]] report explains why most new US storage lasts four hours or less and what could change that. About 9 GW was added from 2010 to 2022, more than 90% of it at 4 hours or less, and lithium-ion supplied about 99% of recent additions.

The first cause is the rule in several markets that a 4-hour battery earns full [[Capacity Accreditation|capacity credit]], so a longer one earns no more. The second is [[Energy Arbitrage|energy arbitrage]]: in NREL's price simulations a 4-hour device already captures more than 60% of what a 40-hour device could. Combined, a 4-hour battery gets an estimated 84% to 88% of the value available to a much longer one, and a fifth hour is worth less than most estimates of what it costs.

The report then asks what would shift this. Adding 4-hour storage widens the remaining [[Net Load|net peak]] and lowers the credit of the next battery, but solar narrows summer peaks again. Winter is different. Winter peaks are longer, often overnight, and solar does not help. Solar growth, weather and electric heating may move more regions to net winter peaks. Transmission relief and backup power could add value for longer durations, though both are hard to monetize.

On technology, other storage types can win at long durations through cheaper energy storage materials and longer life, even with higher power-related costs and lower efficiency. They must still beat lithium-ion, whose own costs are projected to fall: under NREL's moderate case a 7-hour battery in 2030 costs about what a 4-hour battery cost in 2023. The authors see a role for policy in reaching scale.

## Question

Why has US grid storage settled at about four hours of duration, and what changes in value or cost would make longer durations economic in the relatively near term?

## Method

Policy and engineering-economic analysis by [[National Laboratory of the Rockies|NREL]] staff, building on the Storage Futures Study. It combines [[Monthly Electric Generator Inventory|EIA-860M]] deployment data (units of 1 MW and above, as of June 2023), price-taker arbitrage simulations on historical market prices (85% [[Round-Trip Efficiency|round-trip efficiency]], [[Perfect Foresight|perfect foresight]]), assumed capacity values of $80 and $150/kW-year, illustrative [[Net Load|net load]] simulations for California and [[Electric Reliability Council of Texas|ERCOT]], published [[Effective Load Carrying Capability|ELCC]] results from [[PJM Interconnection|PJM]], [[Idaho Power]] and Astrape, and breakeven cost curves based on the 2023 Annual Technology Baseline. It is a synthesis with worked illustrations, not a capacity expansion study.

## Findings

- About 9 GW of utility-scale storage was added in the United States from 2010 to 2022, and more than 90% of it has a duration of 4 hours or less. In 2021 and 2022 about 40% of [[Installed Capacity Rating|installed capacity]] was exactly 4 hours and less than 6% was longer. The data leave out units below 1 MW, [[Behind-the-Meter Storage|behind-the-meter storage]] and the roughly 23 GW of older [[Pumped Storage Hydropower|pumped storage]], most of which has 8 hours or more (p.12). (p. 7)
  > in 2021 and 2022, about 40% of storage capacity installed was exactly 4 hours of duration, and less than 6% had durations of greater than 4 hours
- Under a 4-hour capacity rule, credit rises in a straight line up to 4 hours and then stops: a 2-hour battery gets half the credit of a 4-hour battery, and a 6-hour battery gets no more. As of the 2023 report, [[California Independent System Operator|CAISO]] (through the [[California Public Utilities Commission]]), [[Midcontinent Independent System Operator|MISO]], NYISO and [[Southwest Power Pool|SPP]] used 4 hours as the minimum for full credit, and [[ISO New England]] used 2. (p. 15)
  > a 2-hour battery would receive half the credit of a 4-hour battery, but a 6-hour battery receives no more value or revenue (for providing capacity) than a 4-hour battery in this example
- Most arbitrage value comes from the first hours, because the first hour uses the widest price spread and each further hour a much smaller one. In simulations on historical prices, a 4-hour device captured more than 60% of the value of a 40-hour device even in the market least favorable to short durations. Adding capacity value, [[National Laboratory of the Rockies|NREL]] estimates that a 4-hour battery under a 4-hour rule gets 84% to 88% of the value of a much longer device, assuming capacity worth $80 to $150/kW-year and time-shifting worth $60 to $120/kW-year. (p. 17)
  > a 4-hour device captured more than 60% of the value that could be obtained by a 40-hour device
- Before capacity became the main use, new storage mostly served [[Ancillary Service|ancillary services]]. Much of the 2010 to 2019 build targeted regulating reserves, often with 1 hour or less. The [[Battery Energy Storage System|battery storage]] deployed by 2022 already exceeds the entire US regulating reserve requirement of about 9 GW, so NREL says reserve markets can saturate and that new projects have shifted to capacity. (p. 14)
  > the amount of battery storage listed in Table 1 now exceeds the entire regulating reserve requirements in the United States of about 9 GW
- Under the 4-hour rule a fifth hour earns only leftover arbitrage value, which is less than most estimates of the annualized cost of adding lithium-ion capacity at 2023 costs. As an example, NREL says that at a 9% [[Fixed Charge Rate|fixed charge rate]], an extra $10/kW-year pays for a capital cost of only about $110/kWh, below most estimates for battery modules. (p. 19)
  > value for a fifth hour of storage (using historical market data) is less than most estimates for the annualized cost of adding Li-ion battery capacity, at least at current costs
- Replacing a fixed rule with [[Effective Load Carrying Capability|ELCC]]-based accreditation does not raise what longer storage is worth. It can only lower the credit of 4-hour storage, which makes longer durations relatively more competitive. NREL calls the effect somewhat limited, because the capacity value of 4-hour storage in summer-peaking systems can be very close to 100% even with ELCC. (p. 21)
  > ELCC methods does not increase the absolute value of longer durations—its impact on value is to (potentially) decrease the value of 4-hour storage
- Storage erodes its own [[Capacity Accreditation|capacity credit]] by flattening the peak it serves. In a simulation with 2013 California load and weather, about 4,500 MW of 4-hour storage (about 8% of annual peak) leaves a [[Net Load|net peak]] about 6 hours long, so a further 4-hour unit would be derated by one-third. Solar works the other way by narrowing the net peak. (p. 22)
  > storage has clipped the peak, and the remaining peak period (net peak) is about 6 hours long
- The report also gives the case for 4-hour storage in summer. It cites [[PJM Interconnection|PJM]]'s December 2022 ELCC study, in which growing solar lowers the rating of solar but raises that of 4-hour storage to close to 100% by 2030 (PJM's projection under an assumed resource mix, not an outcome). It also says 4-hour storage with enough power could have avoided California's August 2020 rotating outages, which lasted 2.5 and 1.5 hours (p.23). (p. 24)
  > an increase in 4-hour storage ELCC over time (blue) due to this narrowing peak, actually reaching close to 100% by 2030
- Winter net peaks are longer than summer ones. With 2,500 MW of simulated storage on 2022 [[Electric Reliability Council of Texas|ERCOT]] data, the summer net peak (July 20-21) stays about 4 to 5 hours long, while the winter one (December 22-23) widens to about 8 hours, and high overnight demand leaves little chance to recharge. (p. 26)
  > the net peak in the winter has widened to about 8 hours long, as there is little opportunity to recharge in the overnight period where demand is still very high
- In the ERCOT ELCC study by Astrape that the report cites, the winter credit of an additional 4-hour battery drops to about 75% once storage serves about 3% to 4% of net [[Peak Demand|peak demand]]. The summer credit first falls and then recovers as solar narrows the peak. (p. 28)
  > by the time storage is serving about 3%–4% of net peak demand, the value of an incremental 4-hour device is about 75%
- Solar both protects and undermines 4-hour storage. It keeps summer net peaks short, but by cutting the summer peak it also speeds the shift to net winter peaks in much of the country, which NREL says will likely lower the capacity value of 4-hour storage and encourage longer durations. The timing of the shift is uncertain (p.10). (p. 30)
  > this solar deployment will also accelerate the shift to net winter peaks in much of the country. This then will likely drive the decline in capacity value of 4-hour storage and incentivize longer durations.
- Some regions are already [[Winter Peaking|winter peaking]] or close to it before solar is counted, usually mild climates with electric heating, including the Northwest and several regions in the Southeast. In ERCOT in 2022 the summer peak was about 8% above the winter peak, yet solar produced a net winter peak overall (p.25). NREL simulations for New York show [[Electrification|electrification]] could lead to a winter peak in the coming decade (p.30). (p. 28)
  > several regions in the Southeast are now considered winter peaking, particularly regions with historically mild winters that rely on a greater fraction of electric heating
- Relieving [[Transmission Congestion|transmission congestion]] and providing backup power could favor longer durations, but revenue is hard to secure. Market prices may miss part of the transmission value, and storage that relieves congestion can shrink the price difference it would earn from. Recovering costs as a regulated transmission asset rules out other market revenue. Resilience is not an established market product. (p. 32)
  > the addition of storage to relieve congestion may inherently reduce congestion prices, reducing the economic incentive for storage to be deployed for this purpose
- Lithium-ion is itself the main rival to new long-duration technologies. Under the moderate case of NREL's 2023 Annual Technology Baseline, a 4-hour battery at the time of writing costs about the same as a 7-hour battery is projected to cost in 2030, so 4-hour lithium-ion could simply be replaced by longer lithium-ion. (p. 35)
  > the cost of a 4-hour battery today is about the same as the estimated cost of a 7-hour battery in 2030
- Whether another technology matches lithium-ion depends on power-related cost, energy-related cost, lifetime and efficiency. In NREL's 8-hour, 2030 example, a 30-year life cuts annualized cost by about 32% against a 15-year life, while each 1% loss of efficiency cuts time-shifting value by roughly 2%. Longer-lived technology can therefore cost more up front and still reach parity, assuming equal financing risk and similar operating costs. Being the cheapest at some duration does not by itself make a technology viable, because storage also competes with non-storage options (p.38). (p. 39)
  > The 30-year life reduces the annualized cost by about 32% compared to a 15-year life.
- The report cites NREL's Storage Futures Study, which identified economic opportunities for hundreds of gigawatts of 6 to 10 hour storage even without new carbon policies, and says the potential could be greater once decarbonization is considered. It still sees significant uncertainty about the role of longer durations and about which technologies can compete with lithium-ion. (p. 7)
  > Storage Futures Study identified economic opportunities for hundreds of gigawatts of 6–10 hour storage even without new policies targeted at reducing carbon emissions
- NREL concludes that longer-duration storage needs changed incentives, above all in wholesale markets: update marginal capacity credits as storage grows, and settle how services usually paid through regulated returns can be combined with market revenue. It also says continued support could help new technologies reach the scale that cost parity depends on. (p. 40)
  > Achieving economic deployments of longer-duration storage will require changes to current incentive structures, particularly in wholesale market regions.

## Mental Models

- **Value the next hour, not the whole battery:** Compare what one more hour of duration earns with what it costs per year. Under a 4-hour capacity rule the first four hours earn capacity and arbitrage, while the fifth earns only leftover arbitrage. Total value can look high while the extra hour does not pay.
- **Storage widens the peak, solar narrows it, winter lengthens it:** The credit of a 4-hour battery depends on how long the [[Net Load|net peak]] lasts. Each battery flattens and widens the peak. Solar trims the summer peak and gives credit back. Winter peaks run overnight, where solar cannot help and recharge time is short, so credit falls faster there.
- **Four tests for an extra storage revenue stream:** [[National Laboratory of the Rockies|NREL]] says an added service helps longer storage only if it does not double-count a service already sold, can be turned into money under current rules, favors longer duration, and can be provided where the storage can be sited. Fast [[Operating Reserve|operating reserve]] products fail the third test, and distribution services may fail the fourth.
- **Power cost, energy cost, life and efficiency:** Total cost per kW = power-related cost + energy-related cost per kWh x hours. A technology with dear power equipment but cheap storage material gets relatively better as duration grows. Longer life raises the capital cost it can bear, lower efficiency reduces it, and very low efficiency can also hurt [[Capacity Accreditation|capacity credit]]: an 8-hour device at 40% [[Round-Trip Efficiency|round-trip efficiency]] needs 20 hours to recharge.

## Limitations

- All 40 pages were read. Curves in the figures did not extract, so only values stated in the text are used.
- The capacity and arbitrage values ($80 to $150 and $60 to $120/kW-year) are assumptions for illustration. A footnote warns that a comparable figure, about $90/kW-year for a new gas [[Peaking Power Plant|peaker]] in [[Midcontinent Independent System Operator|MISO]] and [[PJM Interconnection|PJM]] in 2020, is above many past capacity prices. The arbitrage model assumes the battery does not affect prices.
- The [[Net Load|net load]] examples use single peak days (California with 2013 load and weather, [[Electric Reliability Council of Texas|ERCOT]] in 2022) and are not full reliability studies.
- The focus is on the relatively near term. The report sets aside deep decarbonization and very large renewable shares, where the case for longer storage could differ.
- Market rules, [[Effective Load Carrying Capability|ELCC]] figures and costs date from 2023 or earlier; the report itself says rules are likely to evolve.
- [[National Laboratory of the Rockies|NREL]] is a [[US Department of Energy]] laboratory, and DOE offices, including the Water Power Technologies Office, funded the work. The closing call for continued support of new storage technologies should be read with that in mind.
- Footnote 65 gives a 9.6% [[Fixed Charge Rate|fixed charge rate]] for a 30-year life, the same figure as for 15 years in footnote 63, while Figure 17 labels the 30-year cases 7%. The footnote looks like a copying error.

## Implications

- For any market, check the duration needed for full [[Capacity Accreditation|capacity credit]] and whether that credit is fixed or changes with the resource mix before assuming that extra hours pay.
- Follow winter [[Net Load|net peak]] length and overnight recharge time, since these matter more for 4-hour credit than annual peak size.
- Long-duration projects need a comparison with longer lithium-ion systems at future prices, not only with today's 4-hour batteries.
- Treat resilience and transmission revenue as project-specific until a market product or a regulated mechanism pays for it.

## Concepts

- [[Storage Duration]]
- [[Battery Energy Storage System]]
- [[Long-Duration Energy Storage]]
- Four-Hour Capacity Rule
- [[Capacity Accreditation]]
- [[Effective Load Carrying Capability]]
- [[Marginal Capacity Accreditation]]
- [[Energy Arbitrage]]
- [[Revenue Stacking]]
- [[Net Load]]
- [[Winter Peaking]]
- [[Electrification]]
- [[Pumped Storage Hydropower]]
- [[Round-Trip Efficiency]]
- [[Levelized Cost of Storage]]
- [[Frequency Regulation]]
- [[Resource Adequacy]]
- [[Compressed Air Energy Storage]]
