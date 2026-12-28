---
type: report
title: Energy and Ancillary Services Value Stacking in ERCOT
publisher: Charles River Associates
year: 2025
url: https://www.crai.com/insights-events/publications/energy-and-ancillary-services-value-stacking-in-ercot/
importance: recent
fulltext: true
pillars:
- storage-flexibility
- generation
- regional-markets
tags:
- pillar/storage-flexibility
- pillar/generation
- pillar/regional-markets
signal: 3
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[Charles River Associates]] (2025). *Energy and [[Ancillary Service|Ancillary Services]] [[Revenue Stacking|Value Stacking]] in [[Electric Reliability Council of Texas|ERCOT]]*.

[Source](https://www.crai.com/insights-events/publications/energy-and-ancillary-services-value-stacking-in-ercot/)

## Summary

[[Charles River Associates]] runs its own optimization model, ESOP, on historical [[Electric Reliability Council of Texas|ERCOT]] prices to ask which flexible resource would have earned most. It compares six blocks of about 275 MW: reciprocating engines ([[Reciprocating Internal Combustion Engine|RICE]]), an [[Aeroderivative Gas Turbine|aeroderivative]] turbine plant and a frame turbine, against 4-hour and 8-hour lithium-ion batteries and a 20-hour flow battery. Each chooses between energy, responsive reserve and [[Frequency Regulation|regulation]]. February 2021 is left out of the core result because [[Winter Storm Uri]] made prices unrepresentative.

The headline is that revenue and value point different ways. CRA says batteries generate more revenue, roughly a third of it from [[Ancillary Service|ancillary services]], while gas earns around 90% from energy. After fuel, operating, fixed and capital costs and subsidies, the three gas options net $8.8 to $38.8 million over the period in [[ERCOT West Load Zone|ERCOT West]], with RICE best, and the batteries lose $42 to $235 million.

Three sample weeks show that price shape matters. In the Uri week, gas earned slightly more, provided it had [[Firm Fuel|firm fuel]], and batteries relied on ancillary services because charging was so expensive. In a volatile week in July 2022 the 20-hour battery came first. In a calm week in May 2023 every technology lost money after fixed costs.

CRA adds that small engine blocks limit outage exposure and allow finer market offers, that short batteries are often nearly empty, and that more batteries could depress ancillary prices as happened in Australia. It concludes that flexible gas fits systems that need firm energy through long stress, and batteries fit systems that value flexibility amid renewable output that is misaligned with demand. The model assumes [[Perfect Foresight|perfect foresight]], and the published cost table does not match the stated fixed cost inputs (see limitations).

## Question

How would flexible gas units and batteries of different duration have performed in [[Electric Reliability Council of Texas|ERCOT]]'s energy and [[Ancillary Service|ancillary services]] markets in 2021-2023, in total and under different price conditions?

## Method

Simulated historical dispatch with CRA's proprietary Energy Storage and [[Ancillary Service]] Optimization model. Inputs are 15-minute power prices for [[ERCOT West Load Zone|ERCOT West]] and South, historical responsive reserve and [[Frequency Regulation|regulation]] prices, and spot and forward gas prices for 2021-2023, excluding February 2021 from the core totals. Six technologies of about 275 MW each are compared on revenue, operating cost, fixed cost, annualized capital cost and subsidy, then again in three sample weeks. The model has [[Perfect Foresight|perfect foresight]] of prices. Published tables show ERCOT West with spot gas. All 27 pages of text were read; most exhibits are charts whose values are not in the text.

## Findings

- Net value over 2021-2023, excluding February 2021, in [[ERCOT West Load Zone|ERCOT West]] with spot gas, per block of about 275 MW: 4-hour battery -$41.9 million, 8-hour battery -$234.9 million, 20-hour flow battery -$160.0 million, [[Reciprocating Internal Combustion Engine|RICE]] +$38.8 million, frame turbine +$16.6 to 16.7 million, [[Aeroderivative Gas Turbine|aeroderivative]] +$8.8 million. CRA says using [[Electric Reliability Council of Texas|ERCOT]] South or forward gas prices gives totals several million dollars lower. These are model outputs after subsidies, not results from real plants, and they rest on fixed cost lines that do not match CRA's stated inputs (see limitations). (p. 12)
  > [[Generator Net Revenue|Net Revenue]] -41.91 -234.92 -160.00 38.75 16.59 8.79
- CRA says batteries generated higher revenue. In its own table this holds for the 8-hour and 20-hour batteries (about $290 and $288 million) but not for the 4-hour battery (about $254 million), which is below RICE (about $265 million). After fuel, variable costs and charging, all three batteries lead, with about $229 to $257 million against $153 to $173 million for gas. Totals and margins are the miner's sums of the lines in Exhibit 9. (p. 11)
  > Overall, the [[Battery Energy Storage System|battery storage]] technologies were projected to generate higher levels of revenue.
- CRA puts [[Ancillary Service|ancillary services]] at roughly 33% of battery revenue, against about 10% for gas, with 60-65% of battery revenue from [[Energy Arbitrage|energy arbitrage]]. The lines in Exhibit 9 give somewhat more: about 42% for the 4-hour, 35% for the 8-hour and 36% for the 20-hour battery, and 10-13% for gas (miner's arithmetic). (p. 26)
  > roughly 33% of the storage technologies’ revenue was projected to come from the ancillary service market compared to ~10% for gas technologies
- Results swing by year. In ERCOT West all six options had negative net value in 2021 even without February. In 2023 all three gas options ($37 to $44 million) and the 4-hour battery ($14 million) were positive, while the 8-hour (-$49 million) and 20-hour (-$24 million) batteries were not. (p. 12)
  > 2023 14.26 -49.12 -24.46 44.09 39.45 37.13
- Input costs per kW: capital of $1,250 for RICE, $1,428 for aeroderivative, $867 for frame, $1,706 for the 4-hour battery, $3,070 for the 8-hour and $4,697 for the 20-hour flow battery. Fixed operating cost is $15, $9.89 and $26.99 per kW-year for the gas types and $43.00, $76.86 and $15.64 for the batteries. No cost year or source is given. (p. 7)
  > $/kW 1,250 1,428 867 1,706 3,070 4,697
- Batteries are assumed to receive a 40% [[Investment Tax Credit]], which includes the 10% [[Energy Community Bonus|energy community bonus]], and gas plants $120/kW from the [[Texas Energy Fund]] (the input table shows $80-120). CRA says neither is certain. In Exhibit 9 subsidies are worth $33 to $91 million to the batteries and $9 million to each gas option. Removing them would leave RICE and frame positive and aeroderivative about at zero (miner's arithmetic). (p. 6)
  > battery technologies were assumed to receive a subsidy equivalent to 40% of their capital costs via the Investment Tax Credit (ITC)
- The model knows future prices. CRA says a real operator would be unlikely to realize the full value and offers the results as a relative comparison. It does not say whether the error is larger for batteries or for gas. (p. 11)
  > the ESOP model assumes [[Perfect Foresight|perfect foresight]] of market prices in terms of facility operations
- February 2021 is left out of the core totals because prices sat at the $9,000/MWh cap for several consecutive days and market reforms followed. In the separate Uri week, gas units earned more revenue and slightly more net value than batteries, about 90% of it from energy. That result assumes a steady fuel supply (pp.2, 11, 20). (p. 20)
  > to achieve this in the real world, these technologies would need access to a [[Firm Fuel|firm fuel supply]]
- Long stretches of high prices weaken batteries, since any charging happens at extreme prices. In the Uri week batteries drew 70-80% of revenue from ancillary services and did little charging, while the 20-hour battery slowly discharged over several days. (p. 20)
  > the battery technologies garnered most of their revenue (70-80%) from ancillary services
- In a sample week of July 2022, with hot-weather price spikes and lower prices between them, the 20-hour battery had the highest value after all costs, ahead of the gas units and the shorter batteries. All technologies earned most of their revenue from energy that week (pp.19, 21-22). (p. 22)
  > the 20-Hour battery generated the most value, followed by natural gas resources, and then the rest of the battery technologies
- In a calm week of May 2023 all six technologies lost money once fixed and capital costs were counted. Price differences and ancillary prices were too small for batteries, and gas units lost less because of lower fixed and capital costs. (p. 23)
  > there can be durations of net loss for all technologies when fixed costs are taken into account
- Small units limit exposure to a single failure. Losing one unit costs a 275 MW plant of eleven engines about 9% of its capacity, a plant of six aeroderivatives about 17%, and a single-frame plant all of it. ERCOT's bidding block is given as 25 MW, so small units can also be split between energy and ancillary services. (p. 24)
  > would diminish the effective capacity of a 275 MW RICE facility by only 9%
- In the simulated dispatch, batteries were often close to empty: at or below one hour of full discharge in roughly 1 in 3 hours of the year for the 4-hour battery, 1 in 5 for the 8-hour and 1 in 20 for the 20-hour. CRA uses this to argue that short batteries cannot sustain supply through long shortages, and that even a 20-hour battery cannot contribute significant energy for more than a day. (p. 25)
  > 4-hour batteries were at or below one hour of full discharge in roughly 1 in 3 hours of the year
- ERCOT added nearly 6 GW of storage since 2021, against 3 GW of new gas. Gas was about 5% of a 317 GW queue for 2024-2028, with nearly all the rest solar, wind or storage. CRA cautions that it is uncertain how much of the queue will be built (pp.4-5). (p. 4)
  > nearly 6 GW of new storage capacity added since 2021, compared to 3 GW of new gas
- CRA uses Australia as a warning. It says the first large battery, at Hornsdale, cut the cost of frequency control from $470 to $40/MWh (currency not stated). With nearly 2 GW of batteries able to compete for a market of about 600 MW, new projects moved to longer duration and energy arbitrage. CRA sees a risk that ERCOT ancillary markets become oversupplied in the same way (pp.5, 26). (p. 26)
  > ancillary service markets are at risk of over supply as more batteries are brought online
- In California, battery capacity grew from under 1 GW in 2020 to over 10 GW in 2024. CRA says peak-hour gas generation in a typical April fell from 9-10 GW in earlier years to 5 GW in 2024, and credits the battery expansion. (p. 6)
  > In 2024, however, that value was reduced by half, to 5 GW.
- CRA says [[Capacity Accreditation|capacity accreditation]] is moving in favor of gas: market operators are lowering credit for renewables and for batteries of four hours or less as their share grows, while gas turbines and engines keep a high and steady value. No accreditation value is modeled in the results. (p. 25)
  > The trend in these reassessments has been declining capacity accreditation for renewable technologies and shorter duration (4-hour and less) battery systems
- CRA closes with a longer-term case for gas: engines and turbines able to burn ammonia or hydrogen could serve data centers and carbon targets on demand, while batteries lose energy in each cycle and depend on surplus renewable output to charge cheaply. It gives no cost or supply figures for such fuels. (p. 26)
  > New gas turbines and engines that are capable of burning carbon free fuels (such as ammonia) or hydrogen offer an alternative energy source

## Mental Models

- **Net value stack:** Net value = energy revenue + reserve revenue + [[Frequency Regulation|regulation up]] and down revenue + subsidy - fuel - variable operating cost - charging cost - fixed operating cost - capital cost. Exhibit 9 fills in each line in millions of dollars for a block of about 275 MW. Highest revenue and highest value can belong to different assets.
- **Price shape picks the winner:** Spiky prices with cheap hours in between suit storage, above all [[Long-Duration Energy Storage|long-duration storage]]. Sustained high prices suit fueled units, because storage has no cheap hours in which to recharge. Flat prices do not cover anyone's fixed costs. CRA shows one sample week of each.
- **From [[Ancillary Service|ancillary services]] to arbitrage:** Early batteries earn from fast-response services. Those markets are small, so added batteries drive down the price, and later projects move to longer duration and [[Energy Arbitrage|energy arbitrage]]. CRA describes this for Australia and sees it as a risk for [[Electric Reliability Council of Texas|ERCOT]].
- **Many small units instead of one large one:** Dividing a plant into small units lowers the share lost in one outage, keeps units efficient at partial plant output, allows staggered maintenance and lets the owner split capacity between markets. The frame turbine gives this up for a lower capital cost per kW.

## Limitations

- Miner's check, not CRA's: over the 35 months modeled, the fixed operating cost lines in Exhibit 9 equal exactly four times the per kW-year inputs in Exhibit 5 for all three batteries and [[Reciprocating Internal Combustion Engine|RICE]] (4-hour battery: $43.00/kW-year on 275 MW gives about $34.5 million, but the table shows $138.0 million). The frame line is about 3.6 times its input and the [[Aeroderivative Gas Turbine|aeroderivative]] line about 7 times. The paper does not explain this.
- Miner's arithmetic on the same point: with Exhibit 5 inputs applied as annual costs, the 4-hour battery would net about +$62 million, against about +$75 million for RICE, +$77 million for frame and +$59 million for aeroderivative. The 8-hour (about -$50 million) and 20-hour (about -$122 million) batteries would stay negative. The gap between the 4-hour battery and gas depends on which figures are right.
- The subsidy lines for batteries equal about 20% of their capital cost lines, not the 40% stated, while the gas subsidy is annualized at the same rate as RICE capital. The capital charge rate implied for batteries is about 12%, against about 9% for gas, with no explanation (miner's arithmetic).
- [[Perfect Foresight|Perfect foresight]] overstates what an operator could earn, and three historical years are a weak guide to future prices in a market where CRA itself shows storage growing fast.
- Only responsive reserve and [[Frequency Regulation|regulation]] are modeled as [[Ancillary Service|ancillary services]]. [[Cycle Aging|Battery degradation]] is not mentioned; the 4-hour and 8-hour batteries are limited to 200 cycles a year.
- CRA consults for utilities, market operators, large customers and investors. The paper names no sponsor and recommends engines and other flexible gas for systems that need firm energy. Its model is proprietary. The closing note says the views are the authors' own and do not represent those of CRA (p.27), so "CRA" in this extraction means the paper's authors.
- The sample-week values, price series and state-of-charge results are charts that did not extract, so those findings rest on CRA's wording. In Exhibit 1 coal is labeled 14% of Texas capacity, but 18,764 MW is about 11% of the listed total.

## Implications

- Read the ranking as a result of cost and subsidy assumptions, and rebuild it with checked fixed costs before using it to choose between a 4-hour battery and a [[Peaking Power Plant|peaker]].
- Do not use the ancillary [[Revenue Share Agreement|revenue share]] from 2021-2023 as a forecast. CRA itself warns of oversupply as batteries grow.
- Gas value in a long scarcity event depends on fuel being available, so [[Firm Fuel|firm fuel]] or on-site fuel is part of the comparison.
- The July 2022 week shows a 20-hour battery can lead in volatile conditions even though it loses money over the full period.

## Concepts

- [[Revenue Stacking]]
- [[Battery Energy Storage System]]
- [[Energy Arbitrage]]
- [[Ancillary Service]]
- [[Ancillary Service Saturation]]
- [[Responsive Reserve Service]]
- [[Regulation Up and Regulation Down]]
- [[Reciprocating Internal Combustion Engine]]
- [[Aeroderivative Gas Turbine]]
- [[Combustion Turbine]]
- [[Long-Duration Energy Storage]]
- [[Storage Duration]]
- [[State of Charge]]
- [[Perfect Foresight]]
- [[Co-Optimization]]
- [[Investment Tax Credit]]
- [[Firm Fuel]]
- [[Capacity Accreditation]]
- [[Merchant Storage]]
