---
type: report
title: New York Control Area Installed Capacity Requirement for the Period May 2026 to April 2027 Technical Study Report
publisher: New York State Reliability Council
year: 2025
url: https://www.nysrc.org/documents/reports/nysrc-new-york-control-area-installed-capacity-requirement-reports/
importance: core
fulltext: true
pillars:
- capacity-adequacy
- regional-markets
- reliability-resilience
tags:
- pillar/capacity-adequacy
- pillar/regional-markets
- pillar/reliability-resilience
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[New York State Reliability Council]] (2025). *[[New York Control Area]] [[Installed Capacity Rating|Installed Capacity]] Requirement for the Period May 2026 to April 2027: Technical Study Report*.

[Source](https://www.nysrc.org/documents/reports/nysrc-new-york-control-area-installed-capacity-requirement-reports/)

## Summary

The [[New York State Reliability Council]] runs this study each year to set the statewide [[Planning Reserve Margin|Installed Reserve Margin]] (IRM). For May 2026 to April 2027 the calculated margin is 25.3 percent, against 24.4 percent in last year's base case. On December 5, 2025 the Executive Committee adopted a Special Sensitivity Case with 25.6 percent as the Final Base Case. It adds New York City and Long Island units that the base case leaves out and removes one wind farm. Most results in the report still describe the 25.3 percent case.

The margin is the one at which modeled loss of load meets 0.1 event-days per year. The study then picks a point on the curve that trades statewide against local capacity. At 25.3 percent, New York City needs capacity equal to 79.2 percent of its peak and Long Island 106.7 percent. NYISO sets the final local requirements separately.

The largest upward driver is a new model of winter fuel limits on fossil units in Zones F to K, followed by the fall [[Long-Term Load Forecast|load forecast]] and by modeling [[Behind-the-Meter Solar|behind-the-meter solar]] as supply. The largest downward driver is a smaller amount of Special Case Resources. The [[Champlain Hudson Power Express]] line, modeled for summer only, barely moves the statewide margin but shifts local needs strongly toward New York City.

Winter now holds 14 percent of loss of load events, up from none. The authors warn that the single-driver figures do not add up to the final result, and the last runs met a lower statistical confidence level than usual.

## Question

What statewide [[Planning Reserve Margin|installed reserve margin]], with matching minimum local requirements for New York City and Long Island, keeps New York at or below 0.1 loss of load event-days per year from May 2026 through April 2027?

## Method

Probabilistic simulation with GE-MARS across all 8,760 hours, for eleven New York zones and four neighboring areas (Ontario, New England, Quebec, [[PJM Interconnection|PJM]]). Inputs include a 31,648.2 MW summer peak forecast, seven [[Long-Term Load Forecast|load forecast]] uncertainty bins, 2020-2024 unit outage data and 2020-2024 wind and solar shapes. Capacity is added or removed until [[Loss of Load Expectation|loss of load expectation]] is 0.1 event-days per year. The Tan45 step picks the [[Planning Reserve Margin|IRM]] where the fitted curve of statewide against local capacity has a slope of minus one. Year-on-year drivers come from sequential single-parameter runs, and sensitivity cases change one assumption set each. All 36 pages were read; the appendices are a separate document.

## Findings

- The study calculates a New York [[Planning Reserve Margin|IRM]] of 25.3 percent for May 2026 through April 2027 under the original final base case assumptions. On December 5, 2025 the [[New York State Reliability Council|NYSRC]] Executive Committee adopted the Special Sensitivity Case, at 25.6 percent, as the Final Base Case. The previous year's base case and approved IRM was 24.4 percent. (p. 4)
  > On December 5, 2025 the Executive Committee decided to adopt the Special Sensitivity Case with the calculated [[New York Control Area|NYCA]] IRM of 25.6% as the Final Base Case.
- The IRM comes from (modeled [[Installed Capacity Rating|ICAP]] - capacity removed to reach the criterion) / summer peak forecast. For the 25.3 percent case that is (41,813.92 - 2,158.73) / 31,648.2 MW = 125.3 percent of peak. For the 25.6 percent case it is (42,404.70 - 2,654.58) / 31,648.2 MW = 125.6 percent, or about 39,750 MW of installed capacity (miner's arithmetic from the table). (p. 27)
  > NYCA 41,813.92 2,158.73 31,648.2 25.300
- The 25.3 percent case comes with minimum local requirements of 79.2 percent for New York City, up 3.6 points from last year's study, and 106.7 percent for Long Island, down 0.6. In the 25.6 percent case they are 79.85 and 107.50 percent. NYISO calculates the final local requirements with a separate method. (p. 4)
  > determined related MLCRs of 79.2% and 106.7% for New York City and Long Island, respectively
- The Tan45 method fits a second-order curve through pairs of statewide margin and local requirement that all meet 0.1 event-days per year. It takes the point where the slope is minus one, the bend of the curve, as the base case IRM and starting local requirements for New York City and Long Island. (p. 10)
  > Setting the derivative of the resulting set of equations to minus one yields the points at which the curves achieve the Tan45 inflection point.
- At the 25.3 percent base case the model shows 0.361 [[Loss of Load Hours|loss of load hours]] and 169.506 MWh of [[Expected Unserved Energy|expected unserved energy]] per year. The NYSRC has no criterion for either. The report says systems that plan to loss of load hours use limits of 3 to 8 hours per year, so it considers New York significantly more reliable. The 25.6 percent case shows 0.36 hours and 168.50 MWh. (p. 4)
  > the analysis also determined that the Hourly [[Loss of Load Expectation]] (LOLH) was 0.361 hours per year and the Expected Unserved Energy (EUE) was 169.506 MWh per year
- Winter holds 14.0 percent of modeled loss of load events in the 2026-2027 study, compared with none in the 2025-2026 study, while the annual target stays at 0.1 event-days. The report names two modeling changes behind the shift: winter fuel availability constraints and the [[Champlain Hudson Power Express]]. (p. 25)
  > 14.0% of LOLE events occurred in winter, compared to 0% in the 2025-2026 IRM Study.
- New winter fuel availability constraints derate fossil units in Load Zones F to K during winter peaks because gas or oil may be limited. They were the largest upward driver, at 1.37 points of IRM. A sensitivity case without them lowers the IRM by 1.8 points to 23.5 percent. (p. 31)
  > the IRM would drop by 1.8% to 23.5%
- Adding the 1,250 MW Champlain Hudson Power Express, modeled for summer months only, raises the statewide IRM by just 0.317 points. Its local effects are far larger: +8.474 points for New York City, -3.397 for Long Island and +5.272 for the [[G-J Locality]]. The report says it also worsens the effect of the winter fuel limits. (p. 5)
  > resulted in just a 0.317% increase in the IRM but caused significant shifts in the locational requirements
- The status of the new line and the Gowanus and Narrows barge units moves the result either way. With the line out and the barges in, the IRM falls 0.8 points to 24.5 percent. With both in service it rises 0.5 points to 25.8 percent. (p. 34)
  > Barges + No CHPE (Tan45) 24.50 76.01 108.73 -0.80
- The Special Sensitivity Case adds 512.9 MW in New York City and 204.4 MW on Long Island and removes the 126.5 MW Cassadaga Wind farm. It reflects, among other updates, possible changes after NYISO's third-quarter 2025 reliability assessment. The report says NYISO's process for choosing solutions was not finished, so the case does not reflect final decisions on those units. (p. 32)
  > do not reflect any final determinations by the NYISO for addressing such reliability needs
- Sixteen drivers raised the IRM by 6.29 points and twelve lowered it by 4.66. The parametric total is +1.52 points, but the final Tan45 result rose only 0.9. The authors chose not to scale the drivers to match, saying that would give a false sense of accuracy. (p. 5)
  > it was felt that ratioing the numbers would give a false sense of accuracy for the process
- Modeling [[Behind-the-Meter Solar|behind-the-meter solar]] explicitly as a supply resource raised the IRM by 1.11 points. The study represents it with 9,339 GWh of annual energy, using 2020-2024 shapes. (p. 15)
  > This methodology was adopted into the Preliminary Base Case (PBC) for the 2026-2027 IRM Study, increasing the IRM by 1.11% (Table 6-1).
- The statewide summer peak forecast is almost unchanged, at 31,648.2 MW against 31,649.7 MW in last year's study. The report says efficiency programs, behind-the-meter solar and other distributed resources largely offset vehicle and building [[Electrification|electrification]], [[Large Load|large load]] projects and economic growth. Zones F to K mostly rise and Zones A to E fall. (p. 13)
  > The aggregate NYCA [[Long-Term Load Forecast|load forecast]] is nearly identical to the forecast used in the previous IRM study, due to largely offsetting positive and negative [[Load Growth|load growth]] drivers.
- Special Case Resources, loads and small generators that curtail in emergencies, are modeled at 898 MW for July, 589 MW less than last year. The count leaves out resources that moved to the [[Distributed Energy Resource|distributed resource]] model. The updated enrollment cut the IRM by 1.57 points from last year. Including them at all still raises the IRM by 3.2 points compared with a case that has none. (p. 19)
  > 898 MW will be registered, with varying amounts during other months based on historical experience. This is 589 MW lower than that assumed for the 2025-2026 IRM Study.
- Including 2,828.3 MW of wind accounts for 6.8 points of the IRM. The report calls this effect relatively high and ties it directly to wind's low [[Capacity Factor|capacity factor]] in the summer peak period. (p. 17)
  > This relatively high IRM impact is a direct result of the wind facilities’ low capacity factor during the summer peak period.
- Without emergency help from neighbors, New York would need an IRM of 30.08 percent, 4.78 points more than the base case. The model caps that help by load level, at 1,470 MW in load bin 1, 2,600 MW in bin 2 and 3,500 MW in the others, and now assumes none from Hydro-Quebec in winter. (p. 33)
  > NYCA Isolated 30.08 82.88 111.33 4.78
- Two other sensitivity cases show what else sits inside the margin. Leaving out load forecast uncertainty lowers the IRM by about 5.6 points, within the 5.1 to 9.1 range of the previous five studies. Removing internal transmission limits lowers it by 2.21 points. (p. 14)
  > has an effect of increasing IRM requirements (compared to a case that does not include LFU) by 5.6% (Table 7-1, Case 3), as compared to a range of 5.1% to 9.1% in the previous five IRM studies
- The final runs met a lower statistical bar than usual. The Executive Committee allowed 90 percent confidence instead of 95 so the study could finish on time. The base case Tan45 used 3,000 replications and reached a standard error of 0.0299, or 94 percent, while an earlier run needed 8,750 to meet the usual goal. The causes are still being investigated. (p. 6)
  > The Final Base Case Tan45 was conducted with 3,000 replications, finishing with a standard error of 0.0299 and representing a 94% confidence level.
- The approved capacity implies an effective winter margin of 58.9 percent, or 60.0 percent in the special case, measured against a winter peak forecast of 24,522.6 MW. The figures are for information only. NYISO is evaluating, with stakeholders, a possible move to [[Seasonal Capacity Product|seasonal capacity]] requirements. (p. 26)
  > the NYISO is evaluating, in collaboration with its stakeholders, a potential transition to establishing seasonal ICAP requirements
- New York's required margin on an [[Unforced Capacity|unforced capacity]] basis fell to about 5 percent by 2012, held fairly steady through 2019, rose through 2021 and has since varied between 6 and 10 percent. The report says more wind and solar lowers the factor that translates installed into unforced requirements. (p. 6)
  > Since then, it has varied between 6% and 10%.

## Mental Models

- **A bigger margin is not always a tighter system:** The [[Planning Reserve Margin|IRM]] counts installed megawatts. Resources that add many megawatts but little output at the summer peak, such as wind, push the percentage up without a change in the reliability target. Read the IRM next to the [[Unforced Capacity|unforced capacity]] margin, which adjusts for availability (the advice is the miner's).
- **Statewide and local capacity trade off along a curve:** Many pairs of statewide margin and local requirement meet the same 0.1 event-days standard. The study chooses the bend of the curve by rule. An asset such as the new line into New York City can leave the statewide figure nearly unchanged while moving the local ones by several points.
- **A summer-only resource can move risk into winter:** A resource modeled only for summer lowers summer risk. The model then removes capacity for the whole year to get back to 0.1 event-days, so less is left in winter and a higher share of the events falls there. The report uses this to explain the effect of the [[Champlain Hudson Power Express]].
- **Drivers tested one at a time do not add up:** Each driver is measured in sequence, so its size depends on the order and on the adjustment method. In this study the drivers sum to +1.52 points while the full recalculation gives +0.9. Use single-driver figures to compare sizes, not to rebuild the total (the advice is the miner's).

## Limitations

- The report does not state the final approved [[Planning Reserve Margin|IRM]]. It says the Executive Committee adopted the 25.6 percent case as Final Base Case on December 5, 2025, and also that the committee will consider the base case and other factors that day in setting the final requirement.
- Local requirements, risk metrics, drivers and most of the text describe the 25.3 percent case. The adopted 25.6 percent case has only a table row, a [[Seasonal Capacity Product|seasonal capacity]] table and a short description.
- The [[Normalized Expected Unserved Energy|normalized unserved energy]] figure on page 4 looks doubtful. The report prints 0.000011 percent, but 169.506 MWh divided by 155,460 GWh is about 0.00011 percent by the miner's arithmetic. The printed figure is not used in the findings.
- Changes in the IRM are written as percentages in the report but are percentage points.
- The sensitivity cases other than the special case were run on the preliminary base case and converted, on the expectation that their relative effect stays the same.
- Outages of overhead transmission lines are not modeled, based on a 2015 study that found no material effect on the IRM. Limits on help from neighbors are estimates of their ability to assist, not real transmission constraints.
- Page 13 calls 31,648.2 MW a 2025 summer peak forecast, while Table 5-1 on the same page labels it the Fall 2026 forecast.
- Appendices A to D are a separate document and were not available. The load zone map and the chart of past margins are images and are missing from the text.
- Topology changes, energy limited resource modeling, voluntary curtailment limits, cable outage rates and the quality review were read but are mentioned only briefly or not at all.

## Implications

- Capacity price views for New York City should start from the local requirement, which moved far more than the statewide margin in this study.
- A large part of the year's change comes from how winter fuel and [[Behind-the-Meter Solar|behind-the-meter solar]] are modeled. The statewide peak forecast is flat, although the fall update of the [[Long-Term Load Forecast|load forecast]] is itself the second largest driver.
- Whether the barges and the other downstate units in the special case keep running matters for both the statewide and the local figures. Their status was still open when the study was finished.
- Comparisons with other regions should separate installed from unforced margins and check whether the region sets one annual margin or seasonal ones.

## Concepts

- [[Planning Reserve Margin]]
- [[Loss of Load Expectation]]
- [[Loss of Load Hours]]
- [[Expected Unserved Energy]]
- [[One-Day-in-Ten-Years Criterion]]
- [[Resource Adequacy]]
- [[Locational Capacity Requirement]]
- Tan45 Method
- [[Installed Capacity Rating]]
- [[Unforced Capacity]]
- [[Installed Capacity Spot Auction]]
- [[Equivalent Forced Outage Rate Demand]]
- [[Winter Risk Share]]
- Winter Fuel Availability Constraint
- Special Case Resource
- Emergency Assistance
- Load Forecast Uncertainty
- [[Behind-the-Meter Solar]]
- [[Distributed Energy Resource]]
- [[Onshore Wind Power]]
- [[High-Voltage Direct Current Transmission]]
- [[Long-Term Load Forecast]]
- [[Capability Period]]
