---
type: report
title: Interregional Transfer Capability Study Strengthening Reliability Through the Energy Transformation
publisher: North American Electric Reliability Corporation
year: 2024
url: https://www.nerc.com/initiatives/additional-initiatives/interregional-transfer-capability-study-itcs
importance: core
fulltext: true
pillars:
- transmission-interconnection
- reliability-resilience
- grid-fundamentals
- capacity-adequacy
tags:
- pillar/transmission-interconnection
- pillar/reliability-resilience
- pillar/grid-fundamentals
- pillar/capacity-adequacy
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[North American Electric Reliability Corporation]] (2024). *Interregional Transfer Capability Study: Strengthening Reliability Through the Energy Transformation*.

[Source](https://www.nerc.com/initiatives/additional-initiatives/interregional-transfer-capability-study-itcs)

## Summary

Congress ordered this study in the Fiscal Responsibility Act of 2023. [[North American Electric Reliability Corporation|NERC]] and its six Regional Entities first calculate how much power neighboring planning regions can exchange today (Part 1), then recommend prudent additions (Part 2) and discuss how to meet and maintain them (Part 3).

Part 1 uses power flow cases for summer 2024 and winter 2024/25. Total import capability ranges from 1 to 92 percent of [[Peak Demand|peak load]], changes with season and dispatch, and is limited between the Interconnections. Part 2 puts those limits into a simplified hourly model of 2033 and replays 12 past weather years. Shortfalls appear in every weather year and in 11 of 23 regions. [[Electric Reliability Council of Texas|ERCOT]] is worst, with 135 hours over the 12 years and a maximum of almost 19 GW under [[Winter Storm Uri]] conditions.

NERC then adds transfer capability in steps from the neighbors with the most surplus until the shortfall is gone or more capability stops helping. The result is 35 GW for ten regions, 14.1 GW of it for ERCOT. In ERCOT and California North some shortfall remains because the neighbors run short too.

The authors stress the limits. Costs, siting and local alternatives were not weighed, no probabilities were assigned, and planned projects were not counted. Results move with assumptions: a stricter 6 percent margin gives 58 GW in an exploratory case, and leaving retirements unreplaced spreads shortages across much of the West, where more lines between western regions would not help. NERC therefore calls the figures directional, says a uniform minimum requirement may be inefficient and ineffective, and asks for transmission and resources to be planned together.

## Question

How much power can neighboring US transmission planning regions transfer today, and what prudent additions to that capability would demonstrably strengthen reliability?

## Method

All 186 pages of extracted text were read. Part 1 calculates total transfer capability with steady-state power flow analysis of peak cases for summer 2024 and winter 2024/25, single contingencies and a voltage screening. Part 2 is a deterministic hourly [[Inframarginal Rent|energy margin]] analysis for 2024 and 2033 in a simplified pipe-and-bubble model that uses the Part 1 limits. It covers 23 US regions and 12 weather years: 2007 to 2013 from synthetic data and 2019 to 2023 from historical data. Load and resources come from [[North American Electric Reliability Corporation|NERC]]'s 2023 Long-Term Reliability Assessment, with retired capacity in 2033 replaced by an equal amount of accredited capacity. A region imports when its margin falls below 10 percent of load and counts as deficient when it cannot hold 3 percent after imports and [[Demand Response|demand response]]. Additions are allocated step by step to the neighbors with the most surplus. Sensitivities test [[Electric Reliability Council of Texas|ERCOT]] winterization, a 6 percent margin and a resource mix with Tier 1 additions only. These are model results under stated assumptions, not forecasts.

## Findings

- [[North American Electric Reliability Corporation|NERC]] recommends 35 GW of additional transfer capability across the United States to strengthen energy adequacy under extreme conditions. By importing region: [[Electric Reliability Council of Texas|ERCOT]] 14,100 MW, [[SERC Reliability Corporation|SERC]]-E 4,100, New York 3,700, [[Southwest Power Pool|SPP]]-S 3,700, [[Midcontinent Independent System Operator|MISO]]-E 3,000, [[PJM Interconnection|PJM]]-S 2,800, SERC-Florida 1,200, California North 1,100, New England 700 and MISO-S 600. (p. 13)
  > An additional 35 GW of transfer capability is recommended across the United States
- The recommendations rest on reliability alone. No cost-benefit, economic or financial modeling was used to decide what is prudent, and NERC calls the additions directional guidance, not mandatory construction directives or endorsements of specific projects. (p. 14)
  > no economic or financial modeling was used in determining prudent recommendations
- Total transfer capability is the scheduled base flow between two areas plus the extra transfer that can be added under a single contingency before a system limit is reached: TTC = Base Transfer Level + First Contingency Incremental Transfer Capability. It is not the same as the path limits some entities use, and it does not match the rating of a new line one to one. (p. 31)
  > In simple terms, TTC = BTL + FCITC.
- Total import capability in the 2024 summer and 2024/25 winter cases varies between 1% and 92% of [[Peak Demand|peak load]]. ERCOT's 820 MW of dc ties with SPP-S equal 1% of its 2033 peak, while Oregon reaches 92% of its peak in summer 2024. Capability is generally higher on the West Coast and in the Great Lakes and Mid-Atlantic areas, and lower in the Mountain States, Great Plains, Southeast and Northeast. NERC says transfer capability cannot be represented by a single number: these are stressed peak cases without redispatch or other operating measures, and higher transfers may be available under other conditions. (p. 10)
  > total import capability varying between 1% and 92% of peak load
- NERC says recent extreme weather reinforced the need for neighbors to exchange energy. In [[Winter Storm Uri]] ERCOT operators ordered [[Firm Load Shed|firm load shed]] for nearly three days, peaking at 20,000 MW, while the eastern part of the continent had surplus energy. In [[Winter Storm Elliott]] load shed in the Southeast exceeded 5,400 MW in total; transfers were limited by what neighbors had available but almost certainly reduced the load shed. (p. 22)
  > Firm load shed during this event was directly related to the transfer capability from TPRs with surplus energy into the TPRs with energy shortfalls
- The [[Inframarginal Rent|energy margin]] analysis tests each region's supply against load for every hour of 12 weather years, more than 105,000 hours, instead of only the expected peak. A region imports when its margin drops below 10% of load. If imports and [[Demand Response|demand response]] cannot hold a 3% margin, the model cuts load and counts a resource deficiency hour. (p. 106)
  > If a TPR’s energy margin drops to the minimum margin level after exhausting available imports and demand response, the model will decrease the load served
- Additions are sized in blocks of one third of a region's maximum deficiency and split among constrained interfaces by relative surplus, measured with a scarcity weighting factor. For SERC-E, a 5,849 MW deficiency gives blocks of 1,948 MW; after three rounds, with the last one prorated, the result is 1,600 MW from PJM-W, 300 MW from SERC-C and 2,200 MW from SERC-SE. (p. 109)
  > the model initially allocates transfer capability increases of one third (33.3%) of the maximum resource deficiency proportionally to interfaces
- Where neighbors have little surplus, an addition counts as prudent only if it cuts the maximum deficiency by at least 75% of the added capability, or cuts the deficiency by at least 100% of it in at least four hours. Only deficiencies above 300 MW lead to a recommendation, so SPP-N, with 155 MW, gets none. (p. 113)
  > Reduced the maximum resource deficiency by at least 75% of the additional transfer capability
- Modeled shortfalls spread between the two study years. With the 2024 system only ERCOT (10,699 MW), SERC-E (2,894 MW) and New York (1,242 MW) show a deficiency. In the 2033 case 11 of 23 regions do in at least one weather year. NERC attributes this mainly to [[Load Growth|load growth]], the changing resource mix and applying today's transfer capability to the future case. (p. 117)
  > 11 out of 23 TPRs are affected by resource deficiencies in at least one weather year
- ERCOT has the largest modeled shortfall in 2033: 135 deficiency hours and 1,074.7 GWh summed over 12 weather years (about 11 hours a year on average), with a maximum of 18,926 MW under Winter Storm Uri weather. A first block of 6,300 MW of added transfer capability brings this to 30 hours and 192.5 GWh, while additions were also being made in other regions. (p. 139)
  > Base N/A 1520 135 18,926 1,074.7 Iteration 1 6300 271 30 13,976 192.5
- What drives the need differs by region in the 2033 case. Summer events drive MISO-E (58 deficiency hours over the 12 weather years), New York (52), California North (17), New England (5) and MISO-S (4). Winter storms drive SPP-S (34, Uri) and PJM-S and SERC-E (20 and 9, Elliott). ERCOT and SERC-Florida (6) show both. (p. 13)
  > The import capability needed during extreme conditions varied significantly across the country
- More transfer capability stops helping when a whole area is short. ERCOT and California North still have deficiencies after additions of about 14 GW and 1 GW, because neighboring regions reach their own 3% minimum margin. In the ERCOT runs, 3 hours and a 7,828 MW maximum deficiency remain even after the full third iteration. (p. 17)
  > resource deficiencies remained even after increasing transfer capability by 14 GW and 1 GW, respectively
- Added capability can also cut a shortfall by more than its own size. In the SERC-E example the second 1,948 MW block lowered the maximum deficiency by 3,643 MW, or 187% of the addition. The report's reasons are that imports let batteries and [[Pumped Storage Hydropower|pumped storage]] charge before the critical hours and shorten the window that storage and demand response must cover. (p. 111)
  > a further reduction of 3,643 MW, or 187% of the transfer capability added in Iteration 2
- NERC finds that a uniform minimum transfer requirement may be inefficient and potentially ineffective. SERC-SE and SERC-C show no deficiency with import capability of 11% to 18% of peak load, while MISO-E and PJM-S show deficiencies with 25% to 44%. (p. 17)
  > the ITCS concludes that a one-size-fits-all requirement for a minimum amount of transfer capability may be inefficient and potentially ineffective
- Links between the Interconnections stand out because load and resources differ across them. ERCOT's recommended additions are 5,700 MW from Front Range and 4,300 MW from MISO-S, both entirely new connections, and 4,100 MW from SPP-S. The recommendations for New York and New England include 1,900 MW and 400 MW from Québec. (p. 124)
  > significant benefits of transfer capability across Interconnections, where geographic diversity in resource availability and load proved advantageous
- In both cases of saturation, surplus energy sat further away. When ERCOT's neighbors were at their 3% minimum in the model, average energy margins were 46% in SERC-SE and 45% in the Southwest; when California North's neighbors were exhausted, British Columbia had 57% and Alberta 46%. Such links were outside the recommendations, and NERC says their benefits must be balanced with costs and risks. (p. 124)
  > Transmission Planning Region Average Energy Margin SERC-SE 46% Southwest 45%
- The ERCOT result assumes that Texas's winterization mandate keeps thermal availability at no less than 85% of the winter rating in extreme cold. Without that assumption the 2033 maximum deficiency rises from 18,926 MW to 34,383 MW, and average deficiency hours from 11 to 19 a year. (p. 125)
  > ERCOT without 5,742 0 0 10,874 23,886 0 8,775 8,977 14,853 34,383
- Raising the minimum margin from 3% to 6% of load lifts cumulative US additions from 35 GW to 58 GW and brings five more regions into deficiency, with large parts of the [[Western Interconnection]] short at the same time. NERC made no recommendations from this case and calls it exploratory only. (p. 126)
  > increased from 35 GW of prudent additions to 58 GW in the case with a 6% minimum margin level
- The 2033 base case assumes retired capacity is replaced with an equal amount of accredited capacity. With only Tier 1 additions, meaning plants under construction or with high confidence to come online, maximum deficiencies reach 12,401 MW in Wasatch Front and 11,768 MW in California South, where the base case has none. NERC says more transfer capability between western regions would not fix this, since the shortages often coincide. (p. 127)
  > additional transfer capability between western TPRs will not improve energy margins as resource deficiency events often coincided across multiple TPRs
- Because the mandate asked only about transfer capability, the study did not compare it with local generation, storage or demand response. It lists these as alternatives, along with accepting the risk, but warns that new local resources could face the same fuel or weather constraints that caused the shortfall. (p. 25)
  > The relative merits of additional transfer capability versus local resource additions were not considered
- The 35 GW does not credit network changes planned after winter 2024/25, so projects under way could meet part of it. The report says [[Champlain Hudson Power Express]] is likely to address a significant portion of New York's need and [[New England Clean Energy Connect]] a significant portion of New England's. (p. 14)
  > Prudent additions do not account for any changes to the transmission network that are planned after winter 2024/25
- [[Grid-Enhancing Technology|Grid-enhancing technologies]] are typically cheaper and faster than new lines, but they do not fit every case. Dynamic line ratings can raise a line's rating by 10% to 30% in favorable weather, but may not suit summer events with high heat and low wind. Neither they nor advanced conductors would be effective where substation equipment is the limit, unless that is upgraded too. (p. 156)
  > During favorable weather conditions, [[Dynamic Line Rating|DLR]] can increase the transmission rating by 10-30%
- NERC names siting, permitting, and cost allocation and recovery as significant barriers to interregional lines. It recommends that policymakers consider mechanisms to address them and suggests a wide-area planning forum, since existing planning structures may be insufficient. (p. 21)
  > Siting, permitting, and cost allocation and recovery present significant barriers to interregional transmission
- At publication NERC did not intend to write a [[Mandatory Reliability Standard|reliability standard]] that sets a level of transfer capability, though it may consider standards for assessments and mitigation if events or risks warrant them. Two standards projects already under way (2022-03 and 2024-02) would require energy reliability assessments and corrective action plans. The law requires [[Federal Energy Regulatory Commission|FERC]] to post the study for comment and then report to Congress with any recommended statutory changes. (p. 158)
  > Currently, it is not NERC’s intent to create a reliability standard for entities to establish a certain transfer capability

## Mental Models

- **A bigger pipe needs surplus at the other end:** Transfer capability has value when one region is short while a neighbor has energy to spare. If both are short, more capability brings little; if both have surplus, its benefit is diminished. This is why the study wants transmission and resources planned together (pages 8, 21 and 123).
- **Every hour, not only the peak:** A [[Planning Reserve Margin|planning reserve margin]] compares supply and demand at expected peak. An hourly [[Inframarginal Rent|energy margin]] compares available supply with load in all hours of a weather year, including outages, renewable output and storage charging, for all regions at the same time. That shows who is short and who has surplus in the same hour (pages 103 and 104).
- **Two thresholds:** A region starts asking neighbors for help at a 10 percent margin and counts as deficient at 3 percent. The lower floor is kept because balancing authorities hold some reserves even while load is being shed (pages 105, 106 and 186).
- **Scarcity weighting instead of price:** The model ranks exporters by a factor that rises as a region's margin tightens, similar to [[Electric Reliability Council of Texas|ERCOT]]'s [[Operating Reserve Demand Curve|operating reserve demand curve]] but not a price. Power and new capability are steered toward the neighbor with the most relative surplus, not the cheapest energy (pages 104, 109 and 185).
- **Neighbor's neighbor:** When weather covers a wide area, the nearest regions run short together and the spare energy sits further away. Reaching past the adjacent region may offer more load and resource diversity, at possibly higher cost (pages 124 and 159).

## Limitations

- All 186 pages of extracted text were read, but maps and charts carry almost no values in the text, among them the transfer capability maps and the daily reserve charts behind the 3 and 10 percent margins.
- The study is deterministic. It uses 12 weather years with one outage [[Pattern Energy|pattern]] each and assigns no probabilities, so it gives no [[Loss of Load Expectation|loss of load expectation]] and should not be read as a [[Resource Adequacy|resource adequacy]] assessment (pages 25 and 160). Weather years 2014 to 2018 are not covered.
- A region without a deficiency in these 12 weather years is not shown to be robust against all weather (page 95).
- Part 1 used peak cases with thermal and voltage limits and known stability limits, but no short-circuit or stability analysis, which could be more restrictive. The cases were not dispatched for the extreme events used in Part 2 (pages 33 and 159).
- Part 2 uses a pipe-and-bubble model without power flow or line loadings, so it does not show how energy would actually flow (pages 26 and 29).
- Load and resources come from the 2023 Long-Term Reliability Assessment. Recent changes to load forecasts, renewable targets and retirement announcements are out of scope (page 7).
- Contracts between generators and load in another region are ignored, so a modeled deficiency does not mean an entity fails its resource adequacy obligations (page 97).
- The 35 GW adds up increases by importing region. [[Southwest Power Pool|SPP]]-S to [[Electric Reliability Council of Texas|ERCOT]] and [[Midcontinent Independent System Operator|MISO]]-S to ERCOT each appear in both directions, so the total should not be read as the size of new lines (miner's inference). [[North American Electric Reliability Corporation|NERC]] itself says transfer capability has no one-to-one link to facility ratings.
- The mandate asked for additions to transfer capability, so the design could not conclude that another remedy is better. NERC also sets reliability standards, and key inputs such as the margin levels were settled with an advisory group that included utilities and grid operators.
- Three figures in the report look inconsistent. Page 109 calls [[SERC Reliability Corporation|SERC]]-E's 5,849 MW a 2024 result, while Tables 7.1 and 7.4 show 2,894 MW for 2024 and 5,849 MW for 2033. Page 121 leaves 2012 out of New York's event years, while Table 7.4 shows 2,631 MW for that year. The SPP-S total on page 141 (10,145 MW) looks 1,230 MW too low against its own rows.

## Implications

- Quote the 35 GW with its conditions: modeled 2033 system, 12 weather years, 3 percent margin, no cost test, current transfer capability of 2024/25.
- About 18.7 GW of the 35 GW (53 percent) crosses between Interconnections, counting [[Electric Reliability Council of Texas|ERCOT]], Front Range to [[Southwest Power Pool|SPP]]-S, and Québec to New York and New England (miner's sum from Table 7.7). Those links need dc or similar equipment, because the report says traditional ac solutions cannot move energy between Interconnections.
- In the ERCOT runs most of the modeled energy shortfall disappears with the first 6,300 MW block: about 82 percent of the GWh (miner's calculation). Later blocks run into saturation, which suggests the first links matter more than the headline total.
- A percentage-of-peak rule could miss both kinds of outlier in this study: regions with low import capability and no shortfall, and regions with high capability that are still short.
- The Tier 1 sensitivity suggests that in the West, replacing retiring plants matters more for adequacy than lines between western regions.
- Winterization performance changes ERCOT's maximum shortfall by about 15 GW in this model, slightly more than the recommended additions of 14.1 GW (miner's comparison).

## Concepts

- Total Transfer Capability
- [[Interregional Transmission Planning]]
- Energy Adequacy
- Hourly [[Inframarginal Rent|Energy Margin]]
- Minimum Transfer Capability
- [[Resource Adequacy]]
- [[Direct Current Tie]]
- [[Interconnection]]
- [[High-Voltage Direct Current Transmission]]
- [[Correlated Failure]]
- [[Firm Load Shed]]
- [[N-1 Criterion]]
- [[Power Flow Model]]
- [[Weather-Synchronous Modeling]]
- [[Planning Reserve Margin]]
- [[Operating Reserve]]
- [[Operating Reserve Demand Curve]]
- [[Capacity Accreditation]]
- [[Interconnection Queue]]
- [[Load Growth]]
- [[Demand Response]]
- [[Battery Energy Storage System]]
- [[Pumped Storage Hydropower]]
- [[Dynamic Line Rating]]
- [[Grid-Enhancing Technology]]
- [[Advanced Conductor]]
- [[Reconductoring]]
- [[Remedial Action Scheme]]
- [[Phase-Angle Regulator]]
- [[Loop Flow]]
- [[Transmission Cost Allocation]]
- [[Market Seam]]
