---
type: report
title: Large Load Tariff Whitepaper
publisher: Energy and Environmental Economics (E3)
year: 2026
url: https://www.ethree.com/wp-content/uploads/2026/05/E3_Large-Load-Tariff-Whitepaper-1.pdf
importance: recent
fulltext: true
pillars:
- demand-load-growth
- retail-affordability
tags:
- pillar/demand-load-growth
- pillar/retail-affordability
signal: 3
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[Energy and Environmental Economics]] (E3) (2026). *[[Large Load Tariff]] Whitepaper*.

[Source](https://www.ethree.com/wp-content/uploads/2026/05/E3_Large-Load-Tariff-Whitepaper-1.pdf)

## Summary

E3 asks what [[Large Load|large load]] tariffs mean for an actual annual bill. It says no earlier analysis had systematically applied these tariffs to one standard load profile. Using [[Halcyon]]'s tariff tracker to find source documents, it models a hypothetical 25 MW [[Data Center|data center]] connected at transmission level under [[Dominion Energy|Dominion]]'s GS-4 and [[Dominion Rate Schedule GS-5|GS-5]], [[Southern Company|Georgia Power]]'s PLL-18, [[Commonwealth Edison|ComEd]]'s Extra Large Load class and [[Oncor Electric Delivery|Oncor]]'s Transmission Service, for two load shapes with load factors of 89% and 85%.

Bills differ materially. E3's summary table runs from 5.44 cents/kWh for Oncor to 9.43 cents for Georgia Power, with GS-4 at 6.54, GS-5 at 7.96 and ComEd at 8.86. Structures differ as much as levels. Georgia Power's tariff has no separate [[Reservation Charge|demand charge]] and relies on tiered energy rates. GS-5 costs more than GS-4 mainly through higher transmission and distribution demand charges, and it is the only tariff studied with a minimum-demand requirement. ComEd and Oncor charge for delivery only, so E3 adds supply costs from historical market prices.

E3 argues that [[Minimum Billing Demand|minimum demand]] terms can make the ramp-up period expensive, while tariffs without them scale with [[Load Realization|realized load]], and that lower utility charges in deregulated markets may be offset by wholesale price volatility.

The paper then proposes a benchmarking framework built on bills, average charges, contract term and [[Load Ramp|ramp period]]. It deliberately leaves out exit costs, collateral and [[Interconnection|interconnection]] timelines as too varied to compare, and says the benchmark does not label any tariff good or bad.

Some published figures conflict. The text calls ComEd's bill the highest while the table shows Georgia Power's, and Oncor's total is lower than its own energy charge.

## Question

How do [[Large Load|large load]] tariffs translate into annual electricity costs for the same [[Data Center|data center]], and how can such different tariffs be compared consistently?

## Method

Bottom-up bill model for one hypothetical 25 MW [[Data Center|data center]] at transmission level under five tariffs in effect or recently approved, chosen with [[Halcyon]]'s [[Large Load Tariff]] Tracker. Two load shapes are used: baseline (89% [[Load Factor|load factor]]) and temperature-sensitive (85%). They were built from a large operator's published seasonal data, local temperature records and hourly telemetry from a different set of facilities. Bills include customer, demand and energy charges and riders. For Illinois and Texas, energy comes from three-year averages of [[PJM Interconnection|PJM]] [[ComEd Locational Deliverability Area|ComEd zone]] and [[ERCOT North Hub|ERCOT North]] day-ahead prices; Illinois capacity uses the most recent PJM auction prices. All 18 extracted pages were read; the charts did not extract.

## Findings

- For the same hypothetical 25 MW [[Data Center|data center]], E3's benchmarking table (May 2026) gives annual bills of 6.54 cents/kWh under [[Dominion Energy|Dominion]] GS-4, 7.96 under Dominion [[Dominion Rate Schedule GS-5|GS-5]], 9.43 under [[Southern Company|Georgia Power]] PLL-18, 8.86 under [[Commonwealth Edison|ComEd]] Extra [[Large Load]] and 5.44 under [[Oncor Electric Delivery|Oncor]] Transmission Service. These are modelled estimates. The Oncor figure looks doubtful, because the same table lists an energy charge of 6.67 cents/kWh for Oncor. (p. 16)
  > 6.54 ¢ 7.96 ¢ 9.43 ¢ 8.86 ¢ 5.44 ¢
- E3 finds that customer costs differ materially across large load tariffs for an identical load, driven by differences in demand charges, energy charges, minimum billing provisions and exposure to wholesale market prices. Site-specific costs outside the tariff may add to this. (p. 4)
  > differ materially across tariffs, driven by differences in demand charges, energy charges, minimum billing provisions, and exposure to wholesale market prices.
- E3 says large load tariffs often lock in assumed load through [[Contract Demand|contract demand]] or minimum billing, shift forecasting risk from utilities to customers through [[Minimum Billing Demand|take-or-pay]] structures, and link forecast [[Load Growth|load growth]] explicitly to infrastructure investment. (p. 6)
  > Shift forecasting risk from utilities to customers through take-or-pay structures
- The [[Virginia State Corporation Commission]] recently approved Dominion's GS-5 rate for very large loads, scheduled to take effect on January 1, 2027. It is structured like GS-4 but adds a higher qualifying demand, a longer minimum contract and minimum generation, transmission and distribution charges based on contracted capacity, to address the upfront cost of serving ultra-large customers. (p. 8)
  > The GS-5 tariff is scheduled to take effect on January 1, 2027.
- E3's tariff table sets Dominion's GS-5 apart from GS-4 on every term: a 25,000 kW qualifying threshold against 500 kW, 69 kV against 4 kV, a 14-year minimum contract against 1 year, plus minimum billing, a 75% minimum [[Capacity Factor|capacity factor]] and a four-year [[Load Ramp|ramp period]] that GS-4 does not have. Georgia Power's PLL-18 has a 500 kW threshold and a 5-year minimum contract. (p. 9)
  > 500 25,000 500 N/A N/A
- E3 models Dominion's GS-5 as costlier than GS-4 for the same load, mainly because of higher transmission and distribution demand charges. Average demand charges are $244/kW-year under GS-5 against $140 under GS-4, while energy charges are close, at 3.36 and 3.26 cents/kWh. (p. 12)
  > Dominion’s GS-5 rates are higher than GS-4 rates, driven primarily by higher transmission and distribution demand charges.
- Under Dominion's GS-5, billing demand in the ramp period follows the contracted demand schedule in the service agreement, not full [[Installed Capacity Rating|installed capacity]]. In E3's example, a 100 MW data center adding 25 MW of contracted capacity a year would be billed on 25 MW in year 1 and 50 MW in year 2. GS-5 is the only tariff of the five with a minimum-demand requirement. (p. 14)
  > billing demand would be based on the applicable contracted demand for each year (i.e., 25 MW in Year 1, 50 MW in Year 2, etc.)
- E3 argues that tariffs with minimum demand or contract capacity requirements can lead to high costs during ramp-up, while tariffs without such provisions scale directly with [[Load Realization|realized load]]. The extracted text gives no modelled ramp-year bill to size the effect. (p. 5)
  > Tariffs with minimum demand or contract capacity requirements can lead to high costs during ramp-up periods, while tariffs without such provisions scale directly with realized load.
- Georgia Power's PLL-18, the main rate option for large data centers in its territory, has no separate [[Reservation Charge|demand charge]]. It combines a monthly [[Fixed Customer Charge|customer charge]] with tiered energy rates that decline as kWh consumption and billing demand rise. E3 puts its average energy charge at 9.43 cents/kWh, the same as its modelled all-in bill. (p. 8)
  > Energy rates decline as total kWh consumption and billing demand increase, providing economies of scale for high-usage customers.
- E3 states that ComEd's tariff gives the highest annual bill because it is designed for distribution-connected data centers and includes distribution facilities charges. ComEd has no dedicated tariff for transmission-connected data centers, so E3 used its Extra Large Load class as a proxy; its average demand charge, $383/kW-year, is the highest of the five. The statement conflicts with E3's own Table 4, where Georgia Power (9.43 cents/kWh) is above ComEd (8.86). (p. 12)
  > The annual bill is highest under the ComEd tariff because the tariff is designed for distribution- connected data centers and includes distribution facilities charges.
- Oncor's tariff covers only transmission and distribution service, so large customers in its Texas territory buy supply separately. E3 estimates that supply from historical [[Electric Reliability Council of Texas|ERCOT]] day-ahead prices and finds Oncor's transmission charges small next to the energy cost, which averages 6.67 cents/kWh. Its average demand charge appears as $44/kW-year in Table 3 but $5.75 in Table 4. (p. 12)
  > Oncor’s transmission service charges are also small relative to the energy costs derived from ERCOT market prices.
- E3 says data centers in Illinois and Texas face wholesale-market risks that are largely avoided in [[Vertically Integrated Utility|vertically integrated utility]] territories, so lower utility charges in deregulated markets may be offset by price volatility (p. 5). In ERCOT it describes energy prices as relatively stable in 2025 but volatile in earlier years because of extreme weather, and future rates as uncertain. (p. 13)
  > Data centers in Illinois and Texas face wholesale-market risks that are largely avoided in vertically integrated utility service territories.
- E3 notes that [[PJM Interconnection|PJM]] capacity prices recently reached record levels, which it links to rapid [[Computational Load|data center load]] growth and delays in new generation. How far this reaches a customer's bill depends on how the retail supplier has contracted or hedged its capacity costs. (p. 13)
  > the specific impacts vary by how the retail supplier has contracted or hedged these capacity costs.
- In E3's model, a temperature-sensitive data center load shape (85% [[Load Factor|load factor]]) costs slightly less a year than a steady one (89%). Its [[Peak Demand|peak demand]] is higher, but it uses less energy in total, and the lower energy charges outweigh the higher demand-related costs. (p. 12)
  > Overall, the decrease in energy charges offsets the increase in demand-related costs.
- E3's framework leaves out exit costs and termination provisions, collateral requirements and [[Interconnection|interconnection]] timelines. E3 says these can materially influence project feasibility and customer risk, but vary too widely across utilities to benchmark consistently. (p. 14)
  > These include exit costs and termination provisions, collateral requirements, and interconnection timelines.

## Mental Models

- **Price the load shape, not the rate sheet:** Hold the customer constant (size, voltage, hourly shape) and compute the full annual bill under each tariff. Differences then come from tariff design and not from the customer, which is what lets E3 compare tariffs with different charges and terminology.
- **[[All-In Price|All-in cost]] per kWh from tariff parts:** Miner's check of E3's Table 3 against Table 4, not a formula printed in the paper: all-in cents/kWh is roughly energy charge + riders + [[Reservation Charge|demand charge]] in $/kW-year x 100 / (8,760 x [[Load Factor|load factor]]). At 89%, GS-4 gives 3.26 + 1.49 + 1.80 = 6.55 (E3: 6.54), [[Dominion Rate Schedule GS-5|GS-5]] gives 7.98 (7.96) and [[Commonwealth Edison|ComEd]] 8.86 (8.86). [[Oncor Electric Delivery|Oncor]] gives 8.15 with the $44 demand charge or 7.66 with $5.75, not the 5.44 shown.
- **Three questions about who holds the risk:** The paper's cases separate three exposures: billing on contracted demand while load is still ramping (GS-5), paying in line with realized use (tariffs without minimums), and buying supply at market prices (ComEd and Oncor). A low utility charge answers only part of the question.
- **Comparable, semi-comparable, left out:** E3 sorts tariff terms by how fairly they compare: bill-based metrics first, then a few semi-quantitative terms such as [[Minimum Stable Generation|minimum load]] factors, and last the terms it excludes as not comparable. Being excluded does not mean a term is unimportant.

## Limitations

- The published figures conflict in places. The text says [[Commonwealth Edison|ComEd]]'s bill is the highest, but Table 4 shows [[Southern Company|Georgia Power]]'s higher. [[Oncor Electric Delivery|Oncor]]'s 5.44 cents/kWh total is below its own 6.67 cents energy charge, and its [[Reservation Charge|demand charge]] is $44/kW-year in Table 3 and $5.75 in Table 4.
- Table 4 labels energy charges in $/kWh while showing cents, the text promises six key metrics and lists five, and the Georgia tariff is written both PLL-18 and [[PPL Corporation|PPL]]-18.
- Five tariffs from four utilities, chosen to be representative. E3 says a comparison across [[Halcyon]]'s full data set would yield different results.
- One hypothetical 25 MW site, which is exactly [[Dominion Rate Schedule GS-5|GS-5]]'s minimum size, at load factors of 85% and 89%. Ramp-up is discussed, but the extracted text shows no ramp-year bill.
- The ComEd result uses a delivery class meant for distribution-connected customers as a proxy. E3 notes that a transmission-connected [[Data Center|data center]] may take [[PJM Interconnection|PJM]] transmission service directly and negotiate some transmission-related rates.
- Illinois and Texas supply costs rest on three-year average historical day-ahead prices and, for Illinois, the most recent PJM [[Capacity Market|capacity auction]], not on contract or forward prices. The averaging years are not stated.
- E3 sponsored its own paper and proposes its own framework in it, and Halcyon supplied the tariff data from its tracker. Neither is an independent check on the results.
- The bill charts (Figures 1, 2, 4 and 5) did not extract, so annual bills in million dollars and the results for each load shape are not captured here.

## Implications

- E3's suggested uses: utilities can test tariff design against peers, [[Data Center|data center]] customers can compare sites, and regulators can review cost responsibility and risk allocation.
- Miner's inference: a tariff comparison should be run for the ramp years as well as for steady operation, because the [[Minimum Billing Demand|minimum demand]] terms E3 flags matter most before load arrives.
- Miner's inference: do not cite the [[Oncor Electric Delivery|Oncor]] bill or the overall ranking from this paper without checking it against the tariff sheets, since the published components do not add up to the published total.

## Concepts

- [[Large Load Tariff]]
- [[Minimum Billing Demand]]
- [[Contract Demand]]
- [[Load Ramp]]
- [[Load Factor]]
- [[Rate Design]]
- [[Delivery Charge]]
- [[Rate Rider]]
- Declining Block Rate
- [[Cost Causation]]
- [[Cost Shifting]]
- [[Electricity Restructuring]]
- [[Vertically Integrated Utility]]
- [[Capacity Market]]
- [[Data Center]]
