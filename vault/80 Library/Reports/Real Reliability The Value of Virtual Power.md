---
type: report
title: Real Reliability The Value of Virtual Power
publisher: The Brattle Group
year: 2023
url: https://www.brattle.com/insights-events/publications/real-reliability-the-value-of-virtual-power/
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

[[The Brattle Group]] (2023). *Real Reliability: The Value of Virtual Power*.

[Source](https://www.brattle.com/insights-events/publications/real-reliability-the-value-of-virtual-power/)

## Summary

[[The Brattle Group|Brattle]], in a report prepared for [[Google]], asks whether a [[Virtual Power Plant|virtual power plant]] (VPP) made of home devices can replace a gas [[Peaking Power Plant|peaker]] or a [[Battery Energy Storage System|utility-scale battery]] as a source of [[Resource Adequacy|resource adequacy]], and at what net cost. It models one illustrative mid-size utility in 2030 with 1.7 million residential customers, 50% renewable generation and a need for 400 MW, about 7% of gross peak. Every option must be available in the 63 hours that make up the top 400 MW of net [[Peak Demand|peak demand]], in summer and winter, including one summer day with seven consecutive hours.

The VPP combines smart thermostats, smart water heating, managed home EV charging and [[Demand Response|demand response]] from home batteries. Dispatch is limited by event caps, opt-outs and the load actually available. The authors subtract each option's energy, [[Ancillary Service|ancillary service]], grid deferral, emissions and resilience value from its [[All-In Price|all-in cost]]. The annualized net cost comes to $43 million for gas, $29 million for the battery and $2 million for the VPP, in 2022 dollars.

Without the societal items (emissions and resilience), the VPP's net cost is roughly 40% of the peaker's and 60% of the battery's. Scaled to 60 GW, a level [[RMI]] says could be deployed by 2030, that implies $15 billion to $35 billion less cost over ten years, undiscounted, plus over $20 billion in societal benefits.

The authors say competitiveness will vary by market and with future cost declines. They close with barriers (standards, uncertain adoption, wholesale rules, retail rates, utility incentives, planning that ignores the full value) and three near-term steps: a local potential study followed by procurement targets, a pilot that also tests utility incentives, and a review of cost-effectiveness rules.

## Question

Can a [[Virtual Power Plant|VPP]] built from commercially available residential [[Load Flexibility|load flexibility]] provide the same [[Resource Adequacy|resource adequacy]] as a gas [[Peaking Power Plant|peaker]] or a [[Battery Energy Storage System|utility-scale battery]], and what is its net cost by comparison?

## Method

All 36 pages of Volume I, the summary report, were read. The study simulates an illustrative U.S. utility in 2030 with public data ([[National Laboratory of the Rockies|NREL]], [[Energy Information Administration|EIA]], [[US Department of Energy|DOE]]). It sizes each option to cover the top 400 MW of [[Net Load|net load]], takes all-in costs from public sources, market studies and expert interviews, and simulates energy, [[Ancillary Service|ancillary service]] and other value with [[The Brattle Group|Brattle]]'s LoadFlex and bSTORE models. [[Virtual Power Plant|VPP]] dispatch limits are based on observed performance in actual deployments. Eight sensitivity cases vary [[Carbon Price|carbon price]], T&D cost, technology cost, renewables, battery configuration and ancillary value. Detailed assumptions are in Volume II, a technical appendix that is not part of this text.

## Findings

- Modeled annualized net cost of providing 400 MW of [[Resource Adequacy|resource adequacy]] at [[The Brattle Group|Brattle]]'s illustrative utility in 2030 (2022 dollars, base case): $43 million for a gas [[Peaking Power Plant|peaker]], $29 million for a [[Battery Energy Storage System|utility-scale battery]] and $2 million for a residential [[Virtual Power Plant|VPP]]. These figures are net of both power system value and societal value (emissions and resilience). (p. 25)
  > $43M Distribution Transmission $29M [[Ancillary Service|Ancillary Services]] Energy $2M CapEx, Fuel, O&M,
- Counting only utility system costs and benefits, and leaving out emissions and resilience, the modeled VPP provides resource adequacy at roughly 40% of the net cost of a gas peaker and 60% of the net cost of a battery. (p. 26)
  > 40% of the net cost of a gas peaker, and 60% of the net cost of a battery.
- Brattle extrapolates its one-utility result to 60 GW of VPPs, a level it says [[RMI]] considers deployable in the U.S. by 2030. The net utility cost would be $15 billion to $35 billion lower than the alternatives over ten years. This is an undiscounted sum in real 2022 dollars and assumes 60 GW is procured for ten years at the base case cost per kW. (p. 26)
  > GW VPP deployment could meet future resource adequacy needs at a net cost that is $15 billion to $35 billion lower
- Societal benefits come on top of the utility savings: the modeled VPP adds about $37 per kW-year from emissions and resilience, which Brattle scales to over $20 billion over ten years for 60 GW. Emissions are valued at a [[Social Cost of Carbon|social cost of carbon]] of $100 per metric ton. (p. 26)
  > incremental societal value of approximately $37/kW-yr.
- The test applied to all three resources is a proxy: each must be available to serve all load in the utility's top 400 MW of net [[Peak Demand|peak demand]]. That means 63 hours of the year across summer and winter, and seven consecutive hours on one summer peak day. (p. 16)
  > at the required level for 63 hours of the year, spanning both
- Brattle's illustrative utility has 1.7 million residential customers, a 5,700 MW gross peak, a 3,600 MW peak net of expected wind and solar, and power that is 50% renewable by 2030 (one quarter solar, three quarters [[Onshore Wind Power|onshore wind]]). The authors call the choice conservative because it needs performance during many hours in both summer and winter. (p. 15)
  > 5,700 MW gross peak demand, 3,600 MW peak demand net
- The modeled VPP stacks controllable peak demand from smart thermostats (204 MW), smart water heating (114 MW), managed home EV charging (79 MW) and home batteries (26 MW). The sum exceeds 400 MW on purpose, so that enough is available in every hour required for resource adequacy. (p. 20)
  > 204 MW 114 MW 79 MW 26 MW
- Participation is an assumption, called achievable by the authors: 30% of eligible customers for smart thermostats and water heating, 40% for [[Managed Charging|managed EV charging]] and 20% for [[Behind-the-Meter Storage|home battery]] [[Demand Response|demand response]]. Eligibility is 67% of residential customers for thermostats in summer (35% in winter), 50% for water heating, 15% for EV charging and 1% for batteries. (p. 20)
  > 30% 30% 40% 20%
- Modeled utility cost per VPP participant has two parts. The incentive is $25 per season for thermostats, $30 a year for water heating, $100 a year for EV charging and $500 a year for batteries. Marketing, the control system and other implementation add $43, $55, $80 and $140 a year respectively (2022 dollars). (p. 20)
  > $43 $55 $80 $140
- The conventional options are also sized above or beyond a simple 400 MW. Brattle builds 440 MW of gas peaker for an expected 10% [[Forced Outage Rate|forced outage rate]], and models a portfolio of 4-hour and 6-hour batteries because on some days more than 4 hours of discharge is needed. (p. 22)
  > 440 MW of gas peaker capacity needs to be built in order to account for
- In the simulations the utility-scale battery slightly increases greenhouse gas emissions, mainly because of roundtrip losses. The VPP lowers them by reducing overall electricity use, primarily through the [[Energy Efficiency|energy efficiency]] effect of smart thermostats (p.24). (p. 23)
  > In our simulations batteries slightly increase
- Only the VPP is credited with transmission and distribution deferral and with resilience, because the peaker and the utility-scale battery are not distributed resources. In markets with higher T&D costs or higher emissions costs, this extra value can outweigh the VPP's cost and make its net cost to society negative. (p. 27)
  > In markets with higher T&D costs or higher GHG emissions costs, the
- Brattle limits its own result: the economic competitiveness of battery storage and VPPs will vary from one market to the next and depends on how costs decline. (p. 27)
  > VPPs will vary from one market to the next, and also will depend on the
- Adoption forecasts cited for the U.S. from the report's undated 'present' to 2030: residential [[Behind-the-Meter Solar|rooftop solar]] 27 GW to 83 GW, behind-the-meter batteries 2 GW to 27 GW, light-duty electric vehicles 3 million to 26 million, and homes with smart thermostats 10% to 34%. (p. 10)
  > 27 GW 83 GW 2 GW 27 GW
- The U.S. added about 110 GW of capacity for resource adequacy in 2012 to 2021, over $120 billion at an assumed $1,100 per kW in 2022 dollars. The gas part of this includes combined cycles built for both resource adequacy and energy value, so it is not a pure reliability cost. (p. 8)
  > $120 billion estimate assumes 110 GW at an average installed cost of approximately
- Among the barriers Brattle lists is a utility regulatory model that does not financially incentivize VPPs. Its suggested answers are performance incentive mechanisms and shared savings, and it counts at least 12 states with utility financial incentives for demand reduction. (p. 31)
  > At least 12 states with utility financial

## Mental Models

- **Net cost of [[Resource Adequacy|resource adequacy]]:** Hold the reliability service constant, then compare what is left to pay. Net cost = (capital, fuel, O&M and program costs) minus system value (energy, T&D deferral, [[Ancillary Service|ancillary services]]) minus societal value (emissions reduction, resilience). Dropping the last group gives the utility's view. The size of the gap between options depends on which groups are counted, so state it with every ratio.
- **Test the hours, not the megawatts:** The study asks each option to serve every hour in the top 400 MW of [[Net Load|net load]]. The binding facts are then the 63 hours, the two seasons and the seven-hour day. They explain why the gas unit is oversized for outages, why some batteries need six hours, and why the [[Virtual Power Plant|VPP]] stacks more than 400 MW of controllable demand.
- **A VPP does not have to generate:** [[The Brattle Group|Brattle]] argues that dispatchable [[Demand Response|demand response]] from thermostats, water heaters and EVs can provide many of the same benefits as distributed generation by reducing or shifting load. In its model, home batteries are the smallest piece.

## Limitations

- The report was prepared by [[The Brattle Group|Brattle]] for [[Google]], whose staff supplied project management, insights and data. The report says it reflects the authors' analyses and opinions.
- The result is a simulation of one illustrative utility in 2030, not a measured outcome of a 400 MW [[Virtual Power Plant|VPP]]. The $15 billion to $35 billion figure multiplies that one result to 60 GW, so it assumes the same cost per kW everywhere.
- The adequacy test is a proxy (availability in the top 400 MW of [[Net Load|net load]]), not a loss-of-load or accreditation study.
- The VPP cost counts what the utility would incur. The summary volume does not say how the customer's own cost for a thermostat, water heater, EV charger or battery is treated.
- Participation of 20% to 40% of eligible customers is assumed. None of the listed sensitivity cases tests lower participation.
- Volume II with the modeling assumptions was not available. The sensitivity chart shows ranges for each option without readable values, and the component bars behind the $43 million, $29 million and $2 million are not readable either.
- The $43 million, $29 million and $2 million labels were matched to gas, battery and VPP by their column order on page 25.
- Several benefits are named but not modeled: more renewables deployment, flexible scaling, better integration of [[Electrification|electrification]], faster grid connection, customer satisfaction and visibility behind the meter.
- Costs are in 2022 dollars and the report dates from May 2023, so later changes in turbine, battery and program costs are not reflected.

## Implications

- Resource plans that compare a [[Virtual Power Plant|VPP]] with a [[Peaking Power Plant|peaker]] need the same hours test and an explicit list of the values counted. The ratio changes when emissions, resilience and T&D deferral are left out.
- Regulators are advised to start with a jurisdiction-specific potential study and then set VPP procurement targets, with pilots that test utility financial incentives and not only the technology.
- The authors say cost-effectiveness methods often count only part of the value VPPs can create, and that evaluations should cover energy savings, load shifting, peak clipping, real-time flexibility and exports to the grid.
- Reading the societal figure back: $37 per kW-year times 60 GW times ten years is about $22 billion, which matches the report's 'over $20 billion' (our arithmetic).

## Concepts

- [[Virtual Power Plant]]
- [[Resource Adequacy]]
- Net Cost of Resource Adequacy
- [[Peaking Power Plant]]
- [[Battery Energy Storage System]]
- [[Demand Response]]
- [[Distributed Energy Resource]]
- [[Behind-the-Meter Storage]]
- [[Behind-the-Meter Solar]]
- [[Electric Vehicle Charging Load]]
- [[Net Load]]
- T&D Investment Deferral
- [[Social Cost of Carbon]]
- [[Storage Duration]]
- [[Forced Outage Rate]]
- [[Round-Trip Efficiency]]
- [[Performance-Based Regulation]]
