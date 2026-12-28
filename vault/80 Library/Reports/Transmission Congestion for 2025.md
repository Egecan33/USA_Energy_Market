---
type: report
title: Transmission Congestion for 2025
publisher: Grid Strategies
year: 2026
url: https://gridstrategiesllc.com/project/transmission-congestion-in-the-u-s/
importance: core
fulltext: true
pillars:
- transmission-interconnection
- grid-fundamentals
- wholesale-design
- trading-risk
tags:
- pillar/transmission-interconnection
- pillar/grid-fundamentals
- pillar/wholesale-design
- pillar/trading-risk
signal: 3
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[Grid Strategies]] (2026). *[[Transmission Congestion]] for 2025*.

[Source](https://gridstrategiesllc.com/project/transmission-congestion-in-the-u-s/)

## Summary

The report adds up the [[Transmission Congestion|congestion]] costs that market monitors publish for the seven US [[Organized Wholesale Market|organized markets]] and scales the total by [[Peak Demand|peak load]] to cover the rest of the country. The result for 2025 is $17.1 billion, against $12.3 billion in 2024. Adjusted for inflation, the yearly average rose from roughly $9.2 billion in 2016-2020 to $16.1 billion in 2021-2025. The authors read this as a trend of the 2020s and not one bad year.

They name three drivers for 2025: slow growth of the transmission grid, extreme weather and higher natural gas prices. [[PJM Interconnection|PJM]] had the largest total, $3.17 billion, with a July peak as summer heat pushed demand beyond the transfer capability from low-cost generation in the west. In [[Midcontinent Independent System Operator|MISO]], higher gas prices and simultaneous outages raised costs. In [[Electric Reliability Council of Texas|ERCOT]], [[Load Growth|load growth]] in the West zone raised congestion, and in New York City line outages did.

For remedies, the report calls for more regional and interregional lines, noting that only 411 miles of new high-capacity transmission were completed in 2025 against a need it puts at about 5,000 miles a year. As faster measures it proposes batteries and advanced transmission technologies such as dynamic line ratings, [[Topology Optimization|topology optimization]] and high-performance conductors, with cost and savings examples from [[PPL Corporation|PPL]] and MISO.

The appendices define the metric. [[Congestion Revenue|Congestion rent]] is the price difference between two points multiplied by the power flowing between them. It is the figure market monitors commonly report, but it is not the production cost of congestion, it is not the value of building a given line, and hedges can return part of it to customers. Congestion between regions is not counted at all.

## Question

How large were US [[Transmission Congestion|transmission congestion]] costs in 2025, what drove them, and which measures would reduce them?

## Method

All 21 pages read. The authors take annual [[Transmission Congestion|congestion]] costs from the [[Independent Market Monitor|market monitor]] reports of [[Electric Reliability Council of Texas|ERCOT]], [[ISO New England|ISO-NE]], [[Midcontinent Independent System Operator|MISO]], NYISO, [[PJM Interconnection|PJM]], [[Southwest Power Pool|SPP]] and [[California Independent System Operator|CAISO]] for 2016-2025 (Table C1). They estimate a national total by scaling the [[Regional Transmission Organization|RTO]] sum according to the [[Peak Demand|peak load]] of those regions compared with total US load (Table C2). NYISO figures cover the [[Day-Ahead Market|day-ahead market]] only, and CAISO is a proxy that combines day-ahead congestion with real-time congestion imbalance offset charges. Causes and remedies come from the monitors' reports, a draft [[US Department of Energy|Department of Energy]] needs study, laboratory studies and industry reports, not from new modelling.

## Findings

- US [[Transmission Congestion|congestion]] costs are estimated at $17,092 million in 2025, up from $12,295 million in 2024. The seven [[Regional Transmission Organization|RTOs]] reported $11,582 million of that; the rest comes from scaling RTO costs by [[Peak Demand|peak load]] to the whole country. About a third of the national figure is therefore extrapolated (miner's arithmetic). (p. 3)
  > In 2025, U.S. grid congestion costs are estimated to exceed $17 billion, up from $12 billion in
- Adjusted for inflation, average annual congestion costs rose from roughly $9.2 billion in 2016-2020 to $16.1 billion in 2021-2025. The report calls this almost doubling; the two figures imply an increase of about 75% (miner's arithmetic). The year-by-year tables appear to be in nominal dollars, because their simple averages are lower ($7.1 billion and $15.0 billion). (p. 3)
  > average annual congestion costs rose from roughly $9.2 billion for 2016-2020 to $16.1 billion for 2021-2025, almost doubling.
- By market, 2025 against 2024 in $ million: [[PJM Interconnection|PJM]] 3,174 (1,754), [[Electric Reliability Council of Texas|ERCOT]] 2,499 (1,900), [[Southwest Power Pool|SPP]] 2,192 (1,800), [[Midcontinent Independent System Operator|MISO]] 2,054 (1,800), [[California Independent System Operator|CAISO]] 923 (734), NYISO 681 (306) and [[ISO New England|ISO-NE]] 60 (37). The highest RTO total in the series is still 2022, at $13,374 million, which the report links largely to the surge in gas prices after the start of the war in Ukraine. (p. 19)
  > PJM 1,024 698 1,310 583 529 995 2,500 1,068 1,754 3,174
- Congestion cost is defined as a rent: the price difference between two locations multiplied by the power flowing between them. In the worked example a 2,000 MW line links a $10/MWh node to a $50/MWh node, so the cost is ($50 - $10) x 2,000 MWh = $80,000. If the line is doubled to 4,000 MW it no longer binds, both nodes price at $10/MWh and the cost falls to zero. (p. 16)
  > The congestion cost equals the price difference between the two nodes multiplied by the flow on the constrained line, which in this case is $80,000.
- The report itself limits what the number means. High congestion costs do not always become higher costs for load, because [[Financial Transmission Right|financial transmission rights]] and [[Auction Revenue Right|auction revenue rights]] can hedge consumers and redistribute the rents. Congestion rents are also not a direct measure of the value of expanding a specific line, and they are not the production cost of congestion. Congestion between regions is not included in the national estimate, because [[Independent Market Monitor|market monitor]] data covers congestion inside regions only. (p. 18)
  > Furthermore, high observed congestion costs do not always translate directly into higher costs borne by load.
- The report argues that lines between regions are worth most. Citing [[Lawrence Berkeley National Laboratory]] and a draft [[US Department of Energy|Department of Energy]] study, it puts the potential value of links across the interconnections at or above $30/MWh, against $17-18/MWh for the highest valued link inside a region (New York City to the rest of New York). Roughly half of all congestion is concentrated in 5% of hours, which the report says suits interregional lines. It adds that [[Federal Energy Regulatory Commission|FERC]] Orders 1000 and 1920 require regional planning but leave [[Interregional Transmission Planning|interregional planning]] secondary. (p. 9)
  > the most valuable connections. Cross-interconnect connections have potential value at or above $30/MWh, versus just $17-$18/MWh for the highest valued intraregional links
- SPP's expansion into the [[Western Interconnection]], completed in April 2026, made a missing link visible. The new West area and the existing East area are joined by two systems with a combined capacity of 310 MW. Since launch the West area has had significant congestion, and two emergency energy declarations followed from the inability to move energy between the two. The report expects the new price transparency to help track that cost. (p. 11)
  > two systems with a combined capacity of 310 MWs
- In PJM the 2025 increase came largely from summer heat, not winter storms. Heat waves in late June and mid to late July pushed demand past the transfer capability from low-cost generation in the west to eastern load centers such as [[Dominion Energy|Dominion]]. PJM dispatched out of merit and declared maximum generation conditions across ten days in June and July. Congestion peaked at $608.9 million in July. (p. 6)
  > This heat-driven stress drove congestion prices in PJM to a peak of $608.9 million in July.
- In MISO, gas rose 58% at [[Henry Hub]] and 53% at Chicago Citygates in 2025, and gas units set the marginal price most of the time. Real-time congestion costs grew 23% to $2.2 billion and day-ahead congestion 27% to $1.6 billion. MISO's market monitor notes that congestion costs tend to scale with gas prices, because higher-cost gas generation is needed in constrained areas. The [[All-In Price|all-in price]] of electricity in MISO rose 67% to an average of $53/MWh. (p. 6)
  > a result, real-time congestion costs grew 23% year-over-year to $2.2 billion,15 while dayahead congestion rose 27% to $1.6 billion.
- Outages were a separate cause. The report says simultaneous transmission and generation outages drove $625 million, or 28%, of the year-over-year increase in MISO congestion, although 28% matches the $2.2 billion total rather than the increase (see limitations). In New York City, day-ahead congestion rose 195%, from $52 million in 2024 to over $150 million in 2025, largely because of two major line outages. The report says most RTOs lack robust workflows to reduce the economic impact of outages. (p. 7)
  > In New York City, day-ahead congestion costs surged by 195% from $52 million in 2024 to over $150 million in 2025
- In ERCOT, congestion prices in the West zone rose 27% from 2024 to 2025 and average load there grew over 12%, largely from cryptomining and [[Permian Basin|Permian]] oil and gas. System-wide real-time congestion costs rose 32%, ending a three-year decline. ERCOT and the Texas commission have approved a [[765-Kilovolt Transmission|765 kV]] backbone plan of nearly $33 billion, not expected online until the early 2030s. (p. 5)
  > and pushed real-time congestion costs up 32% year-over-year across all of ERCOT.
- Batteries relieve local constraints but not regional shortfalls. ERCOT constraint violations fell to 64 constraint-hours in 2025, a record low (previous low: 271 in 2016), in part because battery capacity grew around 80% to 17 GW. Total ERCOT congestion still rose in the same year. (p. 12)
  > Batteries are effective at relieving local constraints but cannot solve the problem of congestion caused by region-wide transmission shortfalls.
- Only 411 miles of new high-capacity transmission were completed in the US in 2025, against about 5,000 miles a year that [[Grid Strategies]] says are needed to serve growing demand. Both figures trace back to the firm's own work. (p. 8)
  > In 2025, 411 miles of new, high-capacity transmission were completed in the U.S., far short of the approximately 5,000 miles of new, high-capacity transmission needed each year
- MISO's market monitor estimates that consistent use of ambient-adjusted and emergency line ratings could have avoided over $300 million of congestion in 2025, roughly 15% of real-time congestion costs, with about two-thirds of the savings in 23 facilities. [[FERC Order 881]] requires ambient-adjusted ratings, but MISO filed in March 2025 for an extension to 2028, citing software delays. (p. 13)
  > could have avoided over $300 million in congestion costs in 2025, representing roughly 15% of the overall real-time congestion costs.
- Topology changes can be cheap and concentrated. MISO's Economic Reconfiguration Request process produced $95 million of market benefits between January and August 2026 with only 5 reconfigurations. FERC approved a similar SPP process on August 19, 2026. (p. 13)
  > process achieved $95 million in market benefits between January and August with only 5 implemented reconfigurations.
- A central cost example is [[PPL Corporation|PPL]]'s 2022 [[Dynamic Line Rating|dynamic line rating]] project: under $1 million and less than a year, against $20 million for [[Reconductoring|reconductoring]] and $40-60 million for a rebuild, with $20-60 million of congestion saved a year. It also cites a [[The Brattle Group|Brattle]] report saying that [[Grid-Enhancing Technology|grid-enhancing technologies]] can free more than 20% of capacity on existing lines and cut congestion costs in half. (p. 12)
  > Electric Utilities deployed DLR for less than $1 million, compared to $20 million for reconductoring and $40–$60 million for rebuilding transmission.
- The Southeast has no [[Organized Wholesale Market|organized market]] and no public wholesale price data, so its congestion can only be modelled. The report cites production cost modelling by LBNL and the [[National Laboratory of the Rockies]]: the links of the [[Southeastern Regional Transmission Planning|SERTP]] region to its neighbors averaged $8.14/MWh and the FRCC-SERTP link $7.98/MWh, with 2022 the highest year because of elevated gas prices. These are model results, not market prices. (p. 10)
  > region’s links to its neighbors averaged $8.14/MWh

## Mental Models

- **[[Congestion Revenue|Congestion rent]] = price gap x flow:** The reported cost grows with the price gap between two places and with the power that crosses the constraint. The report says higher gas prices widen the gap between low-cost and high-cost areas. It follows (miner's inference) that a rise in [[Transmission Congestion|congestion cost]] alone does not prove that the grid became tighter.
- **Local fix against regional shortfall:** Batteries act on local constraints. [[Electric Reliability Council of Texas|ERCOT]] shows the limit: constraint violations fell to a record low while total congestion rose. The report says batteries are not a substitute for broader transmission expansion, and that advanced transmission technologies can relieve congestion quickly or act as a bridge while larger projects are built.
- **Fix the few facilities first:** Benefits are concentrated. In [[Midcontinent Independent System Operator|MISO]], about two-thirds of the estimated savings from better line ratings sit in 23 facilities, and 5 reconfigurations produced $95 million. Targeted deployment can capture most of the value without a system-wide programme.

## Limitations

- About a third of the 2025 total is not observed. It comes from scaling [[Regional Transmission Organization|RTO]] costs by [[Peak Demand|peak load]] to regions with no public [[Transmission Congestion|congestion]] data. The report argues non-RTO regions may have even higher relative costs but does not show it.
- Interregional congestion is excluded, NYISO covers day-ahead congestion only and [[California Independent System Operator|CAISO]] is a proxy, so markets are not fully comparable.
- Two statements in the key findings do not match Table C2. The text says costs never exceeded $8 billion before 2021, but the table shows $8,776 million in 2018. It says the last five years were all over $12 billion, but the table shows $11,521 million in 2023. The conclusion's wording (five years above $10 billion) does fit.
- The caption of Figure 1 says 2025 was slightly higher than 2024, while the table shows an increase from $12,295 million to $17,092 million, about 39% (miner's arithmetic).
- [[Midcontinent Independent System Operator|MISO]] figures need care. The text describes $625 million as 28% of the year-over-year increase, but it matches about 28% of the $2.2 billion total. The text gives $2.2 billion for real-time congestion and Table C1 gives $2,054 million.
- The key findings say high congestion is not a temporary effect of weather or high gas prices, yet extreme weather and gas prices are two of the three drivers named for 2025.
- The report was prepared for the [[Connected Grid Initiative]] by a consulting firm that says it helps advance grid integration solutions. It argues for transmission and grid technology, and some of its evidence is its own earlier work.
- There is no measurement of how much of the 2025 increase each driver caused.

## Implications

- Use the [[Regional Transmission Organization|RTO]] table for market comparisons and call the national total an estimate, scaled by [[Peak Demand|peak load]].
- Before using a rise in [[Transmission Congestion|congestion cost]] as a case for a new line, separate gas prices and outages from a lasting lack of capacity.
- Do not read congestion cost as customer cost: rights holders receive part of it back, and the report does not say how much.
- Line ratings and reconfiguration are the near-term levers in the report, with [[Midcontinent Independent System Operator|MISO]]'s own [[Independent Market Monitor|market monitor]] as the source for the largest savings estimate.

## Concepts

- [[Transmission Congestion]]
- [[Congestion Revenue]]
- [[Grid-Enhancing Technology]]
- [[Dynamic Line Rating]]
- [[Topology Optimization]]
- [[Reconductoring]]
- [[Interregional Transmission Planning]]
- [[Financial Transmission Right]]
- [[Auction Revenue Right]]
- [[Battery Energy Storage System]]
