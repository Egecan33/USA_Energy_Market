---
type: report
title: Rethinking Load Growth Assessing the Potential for Integration of Large Flexible Loads in US Power Systems
publisher: Nicholas Institute for Energy, Environment & Sustainability, Duke University
year: 2025
url: https://nicholasinstitute.duke.edu/publications/rethinking-load-growth
importance: core
fulltext: true
pillars:
- demand-load-growth
- storage-flexibility
- capacity-adequacy
tags:
- pillar/demand-load-growth
- pillar/storage-flexibility
- pillar/capacity-adequacy
signal: 5
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[Nicholas Institute for Energy, Environment & Sustainability]], [[Duke Energy|Duke]] University (2025). *Rethinking [[Load Growth]]: Assessing the Potential for Integration of Large Flexible Loads in US Power Systems*.

[Source](https://nicholasinstitute.duke.edu/publications/rethinking-load-growth)

## Summary

The authors ask how much new load the existing US power system could serve if that load can be cut back briefly at peak times. They take hourly demand for 2016 to 2024 in 22 balancing authorities covering 95 percent of US [[Peak Demand|peak load]], add a constant block of new load, and count as curtailment every megawatt-hour that would push demand above the highest seasonal peak already seen in that area. They then solve for the load addition that matches a chosen average annual curtailment rate, and call the result [[Curtailment-Enabled Headroom|curtailment-enabled headroom]].

The answer is 76 GW at 0.25 percent curtailment, 98 GW at 0.5 percent, 126 GW at 1 percent and 215 GW at 5 percent. At 0.25 percent the new load is curtailed in about 85 hours a year on average, usually only in part, and events last 1.7 hours on average. [[PJM Interconnection|PJM]], [[Midcontinent Independent System Operator|MISO]], [[Electric Reliability Council of Texas|ERCOT]], [[Southwest Power Pool|SPP]] and [[Southern Company]] have the most room. Areas with a low [[Load Factor|load factor]] in the season where curtailment concentrates tend to have more [[System Headroom|headroom]] relative to their peak.

The background sections argue that flexible connection could speed [[Interconnection|interconnection]] and spread fixed grid costs over more sales, and that [[AI Training Workload|AI training]] is more deferrable than conventional [[Data Center|data center]] work, although data centers have historically taken little part in [[Demand Response|demand response]].

The authors set firm limits on the result. It ignores transmission constraints, generator ramping and start limits, and shifts in when shortfalls occur. They say it cannot be taken as an accurate estimate of the load that can be added, and that it does not mean the country can avoid building new peaking capacity or grid. They also list reasons the estimate may be too low, including that installed reserve margins are not counted.

## Question

How many gigawatts of new load could each large US [[Balancing Authority|balancing authority]] add without exceeding the seasonal peaks its planners already serve, if the new load accepts a small amount of curtailment?

## Method

Read all 43 pages. Data: [[Hourly and Daily Balancing Authority Operations Report|EIA-930]] hourly demand from January 2016 to December 2024 for 22 balancing authorities (seven [[Regional Transmission Organization|RTO]]/[[Independent System Operator|ISOs]], eight non-RTO Southeastern and seven non-RTO Western), cleaned for missing values and outliers. For each hour t, curtailment is max(0, Demand_t + L - Threshold_t), where L is a constant load addition and the threshold is the highest summer or winter peak across all years. Annual curtailment is divided by L x 8,760 hours, averaged over the nine years, and a goal-seek finds the L that meets a limit of 0.25, 0.5, 1 or 5 percent. [[System Headroom|Headroom]] is then regressed on seasonal [[Load Factor|load factor]]. There is no power flow, dispatch, or loss-of-load modeling.

## Findings

- Across 22 balancing authorities, the study estimates that 76 GW of new constant load could be added at a 0.25% average annual curtailment rate, 98 GW at 0.5%, 126 GW at 1.0% and 215 GW at 5.0%. The rate is measured in energy: curtailed MWh divided by the new load's maximum annual consumption. The authors equate 76 GW with 10% of current aggregate US [[Peak Demand|peak demand]]. (p. 24)
  > 76 GW of [[System Headroom|headroom]] is available at an expected load curtailment rate of 0.25%
- The authors state that the analysis does not show that the United States can fully meet near- and medium-term demand without new peaking capacity or grid expansion. They present [[Load Flexibility|flexible load]] as a complement that can connect new loads faster and lower the cost of capacity expansion. (p. 7)
  > This analysis should not be interpreted to suggest the United States can fully meet its nearand medium-term electricity demands without building new peaking capacity
- At 0.5% annual curtailment, the largest estimated headroom is in [[PJM Interconnection|PJM]] (18 GW), [[Midcontinent Independent System Operator|MISO]] (15 GW), [[Electric Reliability Council of Texas|ERCOT]] (10 GW), [[Southwest Power Pool|SPP]] (10 GW) and [[Southern Company]] (8 GW). At the stricter 0.25% limit, Figure 1 shows about 13.3 GW in PJM, 11.6 GW in MISO, 7.7 GW in SPP, 6.5 GW in ERCOT and 6.4 GW in Southern Company. (p. 24)
  > PJM at 18 GW, MISO at 15 GW, ERCOT at 10 GW, SPP at 10 GW, and Southern Company at 8 GW
- Curtailment is defined hour by hour as the amount by which existing demand plus a constant new load exceeds a seasonal threshold: max(0, Demand + L - Threshold). The threshold is the highest summer or winter peak each [[Balancing Authority|balancing authority]] recorded in 2016 to 2024. Headroom is the L whose curtailed energy, averaged over the nine years, equals the chosen share of L x 8,760 hours. (p. 20)
  > total annual curtailed megawatt-hours divided by the new load’s maximum potential annual consumption
- Curtailment touches more hours than the energy rate suggests, because most cuts are partial. The average is 85 hours a year at the 0.25% limit (about 1% of hours), 177 at 0.5%, 366 at 1.0% and 1,848 at 5.0% (about 21% of hours). The authors describe these hours as comparable to existing US [[Demand Response|demand response]] programs. (p. 24)
  > the average required load curtailment times are 85 hours under the 0.25% curtailment rate
- On average, 88% of curtailment hours leave at least half of the new load running, 60% leave at least three quarters, and 29% leave at least 90%. (p. 24)
  > 88% of these hours retain at least 50% of the new load
- Curtailment events are short on average: 1.7 hours at the 0.25% limit, 2.1 hours at 0.5%, 2.5 hours at 1.0% and 4.5 hours at 5.0%, averaged across balancing authorities and counting every event regardless of size. (p. 24)
  > 1.7 hours for the 0.25% limit, 2.1 hours for the 0.5% limit, 2.5 hours for the 1.0% limit
- Aggregate load factors for 2016 to 2024 ranged from 43% to 61% across the 22 balancing authorities, with an average and median of 53%. Seasonal load factors averaged 59% in winter and 63% in summer. [[Arizona Public Service]] and [[Salt River Project]] had the lowest aggregate load factors. (p. 22)
  > between 43% to 61% (Figures 5 and 6), with an average and median value of 53%
- Balancing authorities with a higher [[Load Factor|load factor]] in the season where curtailment concentrates tend to have less headroom as a share of peak. The fit strengthens with the limit: R-squared is 0.48 at 0.5% curtailment and 0.86 at 5%. [[California Independent System Operator|CAISO]], with a 76% seasonal load factor, could take less relative load than [[PacifiCorp]] West or Arizona Public Service. (p. 26)
  > BAs with higher seasonal load factors tended to have less headroom
- The season of curtailment varies widely. At the 1% limit, 92% of CAISO's curtailment hours fall in winter and 1% in summer, while for Arizona Public Service 92% fall in summer and 0.2% in winter, with the rest in shoulder months. (p. 25)
  > The winter-summer split ranged from 92% to 1% for CAISO
- Transmission is outside the analysis. The authors warn that a flexible load could stay under the aggregate system peak and still overload the grid locally, which could require network upgrades. A [[Power Flow Model|power flow simulation]] would be needed to test this, so the results do not show that the identified volumes could be connected without network expansion. (p. 28)
  > yet still cause localized grid overloads as a result of insufficient transmission capacity in specific areas
- The authors say the results cannot be taken as an accurate estimate of addable load, because transmission, ramping and ramp-feasible reserves are left out. They also argue that parts of the method understate headroom: installed reserve margins are not credited, removed outlier peaks may have been real, and a new load that is not constant would need less curtailment than modeled. Even if overstated, they say, the potential warrants further research. (p. 27)
  > the results cannot be taken as an accurate estimate of the load that can be added to the system
- Peak load may be a weakening proxy for shortage risk. As renewable penetration rises in some markets, the hours with the highest [[Loss of Load Expectation|loss-of-load expectation]] are beginning to move away from peak-load hours, so a peak-based test may understate or misrepresent the challenge of adding [[Large Load|large loads]]. (p. 29)
  > analyses focused solely on peak load may understate or misrepresent the operational challenges
- Assuming that a new load takes [[Firm Transportation|firm service]] at 100% of its maximum draw at all times, including system peaks, makes major upgrades far more likely. A load that can cut its grid draw in stressed hours may connect while deferring or avoiding some of them. For loads that pay for firm service, curtailment would be temporary and end once the network upgrades are finished. (p. 9)
  > it may be able to connect while deferring—or even avoiding—the need for certain upgrades
- New load that stays off the peak can lower unit costs, because fixed grid costs are spread over more energy, while inflexible load that raises the peak can trigger new capacity and cost disputes. As one example of cost allocation, the report cites [[Commonwealth Edison]]'s figure that large loads paid 8.2% of their [[Interconnection|interconnection]] costs, with the other 91.8% socialized across general customers. (p. 12)
  > large loads have paid 8.2% of their interconnection costs while the remaining 91.8% is socialized
- Demand response had 33 GW of registered capacity in wholesale [[Regional Transmission Organization|RTO]]/[[Independent System Operator|ISO]] programs and 31 GW in retail programs in 2023, and the two figures may overlap. As a share of peak demand, RTO/ISO participation ranged from 10.1% in MISO to 1.4% in SPP. Growth stalled in the mid-2010s, and the authors think [[Load Growth|load growth]] and higher capacity prices are likely to reverse that. (p. 12)
  > 33 GW of registered capacity in wholesale RTO/ISO programs and 31 GW in retail programs as of 2023
- Data centers have historically taken little part in demand response. The report attributes this to service-level agreements that penalize disruption, multi-tenant [[Co-Location|colocation]] sites that are hard to coordinate, program incentives too small to cover costs, and program designs made for traditional industrial customers. (p. 13)
  > data centers have historically exhibited low participation rates in demand response programs
- The case for AI flexibility rests on training being deferrable, which the authors call a central hypothesis. It has a counterweight: if fewer models are developed, more computing shifts to inference, which is delay-intolerant and variable. The report cites [[Electric Power Research Institute|EPRI]] figures that training is 30% of a model's annual footprint and inference 60%. (p. 16)
  > will shift toward inferencing tasks, which is delay-intolerant and variable

## Mental Models

- **[[Curtailment-Enabled Headroom|Curtailment-enabled headroom]]:** Treat the highest peak planners already serve as a ceiling, lay a constant block of new load under it, and ask how large the block can be if it gives way in the few hours that breach the ceiling. The result depends on the shape of demand and on how much energy the new load can give up.
- **[[Load Factor|Load factor]] as a [[System Headroom|headroom]] [[Signal Energy|signal]]:** A system built for a sharp seasonal peak sits partly idle for the rest of the year, so a lower load factor in the busiest season points to more room for [[Load Flexibility|flexible load]]. Areas with steady high use have less. The relationship is loose at low curtailment limits and tighter at 5% (page 26).
- **Energy curtailed is not hours curtailed:** A 0.25% energy limit corresponds to about 85 hours, or 1% of the year, because most cuts are partial. Compare program limits in the same unit: the interruptible programs cited on page 20 cap interruptions at 180 hours (2% of the year) or 10 events a month, while this study caps energy.
- **Three kinds of [[Flexible Data Center|data center flexibility]]:** The report separates [[Temporal Flexibility|temporal flexibility]] (delaying work), [[Spatial Flexibility|spatial flexibility]] (moving work between sites) and other temporary load reduction, such as slowing processors, consolidating servers or shifting cooling. On-site power is a further route (pages 15, 16 and 18).

## Limitations

- No transmission or distribution constraints are modeled, so the figures are not [[Interconnection|interconnection]] capacity at any location (pages 7 and 28).
- Generator minimum run times, start-up times, ramping and [[Demand Response|load response]] speed are ignored. The authors note that fast drops of [[Large Load|large loads]] could themselves cause local stability or voltage problems (page 28).
- [[Peak Demand|Peak demand]] stands in for [[Resource Adequacy|resource adequacy]]. There is no loss-of-load modeling, and existing generation is assumed able to serve the highest seasonal peak seen in 2016 to 2024.
- Limits hold as nine-year averages. The averaging smooths out year-specific anomalies, so curtailment in a single extreme year can exceed the stated rate (inferred from the method on page 21).
- New load is assumed constant in every hour and existing demand patterns unchanged. Because the baseline is historical demand, growth expected from other customers is not subtracted from the [[System Headroom|headroom]] (inferred from the method).
- Each [[Balancing Authority|balancing authority]] is analyzed separately and the results are added up, so transfers between areas are not tested.
- The formulas in Appendix C and the per-area charts in Appendix A are images. The averaging step is taken from the method text on pages 20 and 21.
- The report names no outside funder and thanks only research assistants. Several examples of flexible data centers in Table 3 come from company or program publications and are not tested by the authors.

## Implications

- Quote the estimate with its three qualifiers: average annual curtailment rate, constant new load, and no transmission limits.
- For a specific project, use the balancing-authority figure only as a screen. The binding question is the local network, which needs a power flow study.
- Tariff and [[Interconnection|interconnection]] terms for [[Load Flexibility|flexible load]] should state hours, depth and duration, since the study shows these differ sharply from the headline energy rate.
- Areas with a low [[Load Factor|load factor]] in the season where curtailment concentrates, such as [[Arizona Public Service]], look better on this test relative to their peak than [[California Independent System Operator|CAISO]] does.
- [[Behind-the-Meter Generation|On-site generation]] or storage counts as curtailment here if it reduces grid draw, so the test concerns grid demand and not computing output (page 19).

## Concepts

- [[Curtailment-Enabled Headroom]]
- [[Load Flexibility]]
- [[Load Factor]]
- [[Large Load]]
- [[Large Load Interconnection]]
- [[Flexible Data Center]]
- [[Demand Response]]
- [[Controllable Load Resource]]
- [[Temporal Flexibility]]
- [[Spatial Flexibility]]
- [[AI Training Workload]]
- [[AI Inference Workload]]
- [[Energy Resource Interconnection Service]]
- [[Co-Location]]
- [[Network Upgrade]]
- [[Loss of Load Expectation]]
- [[Planning Reserve Margin]]
- [[Balancing Authority]]
- [[Hourly and Daily Balancing Authority Operations Report]]
- [[Cost Shifting]]
- [[Load Growth]]
- Load Duration Curve
