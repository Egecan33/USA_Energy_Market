---
type: report
title: 2026 PJM Effective Load Carrying Capability and Reserve Requirement Study (ELCC RRS)
publisher: PJM Interconnection
year: 2026
url: https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf
importance: core
fulltext: true
pillars:
- capacity-adequacy
- reliability-resilience
- regional-markets
- storage-flexibility
tags:
- pillar/capacity-adequacy
- pillar/reliability-resilience
- pillar/regional-markets
- pillar/storage-flexibility
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[PJM Interconnection]] (2026). *2026 PJM [[Effective Load Carrying Capability]] and [[Reserve Requirement Study]] (ELCC/RRS)*.

[Source](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf)

## Summary

[[PJM Interconnection|PJM]]'s annual study turns a [[Loss of Load Expectation|one-day-in-ten-years]] reliability criterion into the numbers its capacity auctions use. For 2028/2029 it reports an [[Planning Reserve Margin|Installed Reserve Margin]] (IRM) of 20.0% and a [[Forecast Pool Requirement]] (FPR) of 0.9401; for 2029/2030, 20.4% and 0.9232. PJM staff recommended these values and the [[PJM Board of Managers|PJM Board]] approved them. Results for other delivery years are informational.

The model simulates supply and demand hour by hour without internal transmission constraints. It combines 416 load scenarios, built from 32 weather years, with 100 resource performance draws each. A median [[Peak Demand|peak load]] is adjusted until loss of load averages 0.1 days a year. The IRM follows from that solved load, less an administratively set 1.5% for help from neighbors. A second set of runs adds 100 MW of each resource class and compares the drop in unserved energy with the drop from 100 MW of perfect capacity; the ratio is the [[ELCC Class Rating|class rating]].

Winter holds 90.2% of [[Expected Unserved Energy|expected unserved energy]] in 2028/2029 and 96.3% in 2029/2030. The reason PJM gives is the outage [[Pattern Energy|pattern]] of very cold days, above all January 7, 2014, not higher winter load. Ratings move with the winter share: wind gains from it, while gas and storage lose. In 2029/2030, 4-hour storage is rated 57%, gas combustion turbines 59% and nuclear 96%.

The informational projection shows accredited capacity falling short of the requirement in every year from 2028/2029, by 30,738 MW in 2036/2037, under a vendor's forecast of additions and retirements. Sensitivities show how much rests on single assumptions: holding new [[Large Load|large loads]] flat through 2029/2030 lifts the 4-hour storage rating from 57% to 66%.

## Question

How much installed and accredited capacity does [[PJM Interconnection|PJM]] need in each [[Delivery Year|delivery year]] to keep loss of load at one day in ten years, and how much does each resource class contribute to that?

## Method

Probabilistic hourly simulation of the [[PJM Interconnection|PJM]] footprint in PJM's own loss-of-load model. Load side: hourly shapes from the 2026 PJM [[Long-Term Load Forecast|Load Forecast]] using weather from June 1993 to May 2025, each year shifted by up to six days either way (32 x 13 = 416 scenarios), with a random daily error (standard deviation 1.1%). Resource side: outages, derates and variable output drawn from historical days since June 2012 in the same temperature-humidity bin, 100 draws per load scenario; storage and [[Demand Response|demand response]] are dispatched after other resources. All scenarios have equal weight. Class ratings come from marginal 100 MW runs against perfect capacity. Portfolios for 2028/2029 and 2029/2030 use auction-related notices and announced deactivations; later years use a vendor's forecast.

## Findings

- [[PJM Interconnection|PJM]] staff recommended and the [[PJM Board of Managers|PJM Board]] approved an [[Forecast Pool Requirement|FPR]] of 0.9401 for the 2028/2029 [[Delivery Year]] and 0.9232 for 2029/2030, with IRMs of 20.0% and 20.4%. For comparison, Table 4 (p.11) lists 17.8% for the 2025/2026 [[Base Residual Auction]], 19.1% for 2026/2027 (18.6% at its [[Incremental Auction|third incremental auction]]) and 20.0% for 2027/2028. (p. 5)
  > FPR values equal to 0.9401 for the 2028/2029 Delivery Year and 0.9232 for the 2029/2030 Delivery Year
- The FPR restates the [[Planning Reserve Margin|reserve margin]] in accredited terms: FPR = (1 + IRM) x pool-wide average [[Capacity Accreditation Factor|Accredited UCAP Factor]], so 1.200 x 0.7834 = 0.9401 for 2028/2029 and 1.204 x 0.7668 = 0.9232 for 2029/2030. The factor is total [[Accredited Unforced Capacity|accredited UCAP]] divided by total [[Installed Capacity Rating|ICAP]] in the portfolio (p.42). The IRM itself is total ICAP divided by the 50/50 solved [[Peak Demand|peak load]], minus 1, minus the [[Capacity Benefit of Ties]] (p.38); the 2028/2029 inputs are 196,871 MW, 162,063 MW and 1.5% (p.43). (p. 15)
  > FPR = (1 + IRM) * (Pool-wide Average Accredited UCAP Factor)
- PJM warns against reading the FPR on its own: it can rise simply because the resource mix earns more accreditation. The FPR rose 0.0141 from 2027/2028 to 2028/2029, yet PJM's illustrative 2028/2029 supply balance barely moves when the new parameters replace the old ones, from -1,390 MW to -1,421 MW of accredited capacity (Table 1, p.8). (p. 7)
  > an increased FPR does not necessarily mean the supply/demand balance in the system is tighter if Total Accredited UCAP is increasing commensurately
- The projection shows enough capacity to meet the criterion only in 2027/2028 (a 1,059 MW [[Unforced Capacity|UCAP]] surplus). The UCAP shortfall is 1,416 MW in 2028/2029, 2,693 MW in 2029/2030, 11,560 MW in 2030/2031 and 30,738 MW in 2036/2037, while the [[50 50 Peak Forecast|median peak forecast]] grows from 165,567 MW (2028/2029) to 222,106 MW (2036/2037) and the IRM reaches 26.4%. Years from 2030/2031 rest on a vendor's forecast of additions and retirements and are informational. A footnote adds that actual auction surplus can be lower than shown, because offers are capped at [[Capacity Interconnection Right|Capacity Interconnection Rights]] (p.13). (p. 14)
  > For the rest of the Delivery Years, the ICAP Surplus and UCAP Surplus values are negative given the consistently increasing Forecasted Peak Load Values as well as the consistently increasing IRM values.
- The 2028/2029 IRM equals the 2027/2028 value of 20.0% because two changes cancel. The new load shapes, with lower extreme winter loads relative to the annual peak, cut the IRM by 0.4 points. The new resource portfolio adds about 0.4 points back, because it drops highly accredited coal and gas and adds solar and 4-hour storage with relatively low accreditation. PJM notes that the size of each step depends on the order in which the changes are added. The rise to 20.4% for 2029/2030 comes from the load side: that year's load shapes have higher extreme winter loads relative to the annual peak (p.7). (p. 6)
  > excludes announced deactivations from resources with relatively high accreditation (coal and gas) while the additions are from resources with relatively low accreditation (solar and 4-hr storage)
- A [[ELCC Class Rating|class rating]] is a ratio of marginal benefits. PJM reruns the model with 100 MW more of a class and with 100 MW of perfect capacity (no outages), then divides the two reductions in [[Expected Unserved Energy|expected unserved energy]], both measured from the one-in-ten case. In 2028/2029, 4-hour storage cuts unserved energy by 24.36 MWh a year against 40.99 for perfect capacity, which gives 59%; [[Onshore Wind Power|onshore wind]] cuts it by 14.08, which gives 34%. (p. 43)
  > The ratings for each [[Effective Load Carrying Capability|ELCC]] Class are calculated by dividing the corresponding EUE reduction by the EUE reduction generated by adding an incremental quantity of Perfect Capacity
- Class ratings move by several points from year to year (Table 3, for 2027/2028, 2028/2029 and 2029/2030): gas [[Combined-Cycle Gas Turbine|combined cycle]] 74%, 78%, 75%; gas [[Combustion Turbine|combustion turbine]] 61%, 67%, 59%; [[Dual-Fuel Capability|dual-fuel]] combustion turbine 77%, 79%, 76%; coal 83%, 85%, 84%; nuclear 95%, 96%, 96%; 4-hour storage 58%, 59%, 57%; onshore wind 41%, 34%, 37%; [[Single-Axis Tracking|tracking solar]] 8%, 10%, 7%; demand resources 92%, 91%, 90%. PJM links most changes to the [[Winter Risk Share|winter risk share]] and attributes the lower 2029/2030 gas combustion turbine rating to changes in class membership (p.54). (p. 10)
  > Gas Combined Cycle 74% 78% (+4%) 75% (-3%) Gas Combustion Turbine 61% 67% (+6%) 59% (-8%)
- Modeled risk sits mostly in winter. Winter's share of [[Loss of Load Expectation|loss-of-load expectation]] is 60.5% in 2028/2029 and 77.9% in 2029/2030; of [[Loss of Load Hours|loss-of-load hours]], 76.6% and 89.4%; and of expected unserved energy, 90.2% and 96.3%. Annual unserved energy at the criterion is 1,793.5 MWh and 2,183.7 MWh. PJM's winter season here is November through April (p.19). (p. 44)
  > 1,793.5 9.8% 90.2% 2,183.7 3.7% 96.3%
- A few historical days carry much of the result. The outage [[Pattern Energy|pattern]] of January 7, 2014 (the [[2014 Polar Vortex|Polar Vortex]]) accounts for 38.4% of modeled loss-of-load hours in 2028/2029 and 45.1% in 2029/2030; December 24, 2022 adds 12.9% and 14.4%. The 2014 pattern can only be drawn on days in the coldest weather bin, which holds 18 days since 1993 and seven usable performance days since 2012, each with a one-in-seven chance. The 2014 pattern matters because of its high volume of forced outages, not because it is drawn often. (p. 50)
  > The fact that the contribution of the 2014-01-07 in the 2028/2029 run is 38.4% means that the loss of load events that the model identifies for 2028/2029 are driven by the few times the 2014-01-07 performance pattern is simulated
- PJM explains the winter tilt mainly by supply, not load. On modeled days in the coldest bin, availability of Unlimited Resources (the class group that includes gas, coal and nuclear) at 7 a.m. ranges from 77% to 97%, against 92% to 98% at 6 p.m. on days in the hottest bin. In PJM's illustrative 2029/2030 comparison, a winter hour with a lower load (174,847 MW) has a deeper deficit before storage and [[Demand Response|demand response]] (-38,240 MW) than a summer hour with a load of 184,838 MW (-23,674 MW) (p.49). (p. 46)
  > The availability rates at 7 a.m., to be used in days in the coldest bin, range from 77% to 97%
- Winter shortfalls in the model are longer and larger than summer ones. The longest modeled winter event lasts 18 hours in 2028/2029 against 6 in summer (17 against 5 in 2029/2030), and the largest day of unserved energy is about 8 times the summer maximum in 2028/2029 (264,585 MWh against 33,740 MWh) and about 11 times in 2029/2030. These are maxima across simulated scenarios, not expected events. PJM says the difference affects accreditation, especially for limited-duration resources. (p. 52)
  > the maximum duration of an event in winter is three times worse than in summer (18 hours vs 6 hours in 2028/2029, 17 hours vs 5 hours in 2029/2030)
- Accreditation does not depend only on output during loss-of-load hours. About 15.8% (2028/2029) and 17.5% (2029/2030) of it comes from other hours on energy-constrained days, when extra supply lets storage recharge or delays its use. PJM shows that a class rating can be approximated as 0.8420 x performance in loss-of-load hours + 0.1580 x performance in those other hours for 2028/2029. For 4-hour storage that is 71.57% and -5.39%, which gives 59%: the negative second term is recharging (p.57). (p. 55)
  > only 84.20% (in 2028/2029) and 82.51% (in 2029/2030) of the accreditation that a class or resource receives depends on modeled performance during the loss of load hours
- PJM's informational runs to 2042/2043 show storage ratings dropping through the whole period, wind ratings falling significantly as risk shifts to cold days with weak wind, demand response falling until 2036, and solar staying low and stable. Gas ratings dip first and then recover, most of all combustion turbines. The winter share of loss-of-load hours rises until 2032 and then gradually declines, while a fall risk that was negligible until 2032 grows (p.62; the seasons there are three months each, unlike the six-month winter and summer used for 2028/2029 and 2029/2030). Coal ratings fall throughout, and nuclear, steam and diesel ratings fall after 2036, because planned and maintenance outages meet the growing fall risk (p.68). The extension beyond 2036/2037 was run because of requirements under PJM's proposed [[Reliability Backstop Procurement]] (p.60). (p. 66)
  > the ratings for the storage classes drop consistently throughout the study period due to increasing winter risk
- The timing of [[Large Load|large load]] additions moves the results. In the 2029/2030 base case, new large loads are added during the delivery year, so winter carries more of them than the preceding summer. Holding them constant through the year lowers the IRM from 20.4% to 19.5% and raises the 4-hour storage rating from 57% to 66%, while winter's share of unserved energy falls from 96.3% to 89.3%. The FPR rises from 0.9232 to 0.9360 because accreditation improves. This is a sensitivity, not a PJM parameter. (p. 83)
  > Capacity Storage Resource (4-hr) 57% 66% +9%
- One extreme winter has a similar weight. Removing the 1993/1994 weather year from the 2029/2030 load scenarios lowers the IRM from 20.4% to 19.5%, cuts annual unserved energy at the criterion from 2,183.7 to 1,406.2 MWh and lifts the 4-hour storage rating from 57% to 66% and gas combustion turbines from 59% to 64%, while [[Offshore Wind Power|offshore wind]] falls from 65% to 58% (pp.83-84). (p. 83)
  > the IRM decreases due to removing load scenarios that drive risk in the base 2029/30 case
- PJM reran two auctions with only the resources that cleared or sat in a [[Fixed Resource Requirement|fixed resource requirement]] plan. For 2027/2028 this removes about 6,000 MW of ICAP and lowers the IRM from 20.0% to 19.4%, with the FPR nearly unchanged (0.9260 to 0.9268). For 2028/2029 it removes about 3,700 MW and lowers the IRM to 19.5% and the FPR from 0.9401 to 0.9345 (p.86). In both cases winter risk rises and storage ratings fall by one to three points. (p. 85)
  > the updated resource portfolio resulted in a decrease of generation in the model of ~6,000 MW ICAP with about 52% of that from Unlimited Resources and 44% from Variable Resources

## Mental Models

- **Solve for the load, not the capacity:** [[PJM Interconnection|PJM]] fixes the resource portfolio and searches for the median [[Peak Demand|peak load]] it can serve at 0.1 loss-of-load days a year. The [[Planning Reserve Margin|reserve margin]] is then read off as portfolio [[Installed Capacity Rating|ICAP]] over solved load, minus 1, minus the 1.5% ties benefit. So the IRM describes a given portfolio against a given load shape; change either one and the margin changes.
- **Read IRM, [[Forecast Pool Requirement|FPR]] and accreditation together:** When resources earn lower ratings, the FPR falls too, so requirement and accredited supply move in the same direction. PJM's tightness measure is total [[Accredited Unforced Capacity|accredited UCAP]] minus the requirement (peak load x FPR). Only that difference shows whether the system got tighter; the FPR alone does not.
- **Marginal rating against perfect capacity:** Rating = reduction in unserved energy from 100 MW of the class / reduction from 100 MW with no outages. A resource scores high if it is available in the hours that still fall short after everything else has run. Its score therefore depends on the rest of the portfolio, and it can change without any change in the resource itself.
- **Two ways to earn accreditation:** Output during [[Loss of Load Hours|loss-of-load hours]] cuts unserved energy directly. Output in the hours before cuts it indirectly, because it lets storage recharge or stay in reserve. PJM's example is a multi-day [[2014 Polar Vortex|polar vortex]]: power at 2 to 5 a.m. refills storage for the second day. Storage and [[Demand Response|demand response]] cannot charge other storage in the model, so they earn less from those hours.
- **Rare draw, large effect:** PJM separates how often a historical outage [[Pattern Energy|pattern]] is drawn from how much loss of load it causes. The worst cold day (2014-01-07) and the worst hot day (2012-07-18) are expected to be drawn about equally often (2.57 against 2.7 times), yet they produce 38.4% and 1.8% of 2028/2029 loss-of-load hours.

## Limitations

- All 91 pages were read. Figures 1 to 42 are images that did not extract, so class ratings by year after 2029/2030, seasonal shares by year and the indicative ratings for longer-duration storage and hybrids are described in words only.
- The model has no internal transmission constraints and does not model neighboring areas; their help is a fixed 1.5% of [[Peak Demand|peak load]]. [[PJM Interconnection|PJM]] says the [[Planning Reserve Margin|IRM]] would be 1.5 points higher with that value at zero (p.37).
- Outage behavior in extreme cold rests on seven historical days since June 2012. PJM merged several sparse weather bins to get even that sample (p.20).
- Performance is drawn from history since 2012. The report does not discuss whether plants have since changed their cold-weather preparation, or any adjustment for that.
- Results after 2029/2030 depend on an unnamed vendor's forecast of additions and retirements (the portfolios are available from PJM on request, p.17) and are informational only.
- PJM is the author, the market operator and the user of these parameters. The report is a primary source for the parameters, not an outside test of the method.
- The text has internal mismatches: 416 load scenarios in the body but 403 in the Appendix I pseudo-code; a 2028/2029 [[Dual-Fuel Capability|dual-fuel]] [[Combustion Turbine|combustion turbine]] rating of 79% in Tables 3 and 25 but 76% in Table 33; and a 'five-year' outage window for limited-duration resources dated October 2019 to September 2025 (p.26).

## Implications

- Use 0.9401 and 0.9232 as the requirement multipliers for the 2028/2029 and 2029/2030 auctions, applied to the forecast [[Peak Demand|peak load]].
- Model storage revenue in [[PJM Interconnection|PJM]] with a rating that can fall over time; PJM's own informational path points down for all storage durations.
- Track how PJM phases new [[Large Load|large loads]] within a [[Delivery Year|delivery year]], since the sensitivity shows a nine-point swing in the 4-hour storage rating.
- Do not compare [[Forecast Pool Requirement|FPR]] values between years without also comparing the [[Pool-Wide Accredited UCAP Factor|pool-wide accredited UCAP factor]] and the peak [[Long-Term Load Forecast|load forecast]].
- Treat the projected deficits after 2029/2030 as one vendor-based scenario with a rising load forecast, not as a prediction of auction results.

## Concepts

- [[Reserve Requirement Study]]
- [[Effective Load Carrying Capability]]
- [[ELCC Class Rating]]
- [[Marginal Capacity Accreditation]]
- [[Planning Reserve Margin]]
- [[Forecast Pool Requirement]]
- [[Pool-Wide Accredited UCAP Factor]]
- [[Accredited Unforced Capacity]]
- [[Capacity Benefit of Ties]]
- [[Loss of Load Expectation]]
- [[Loss of Load Hours]]
- [[Expected Unserved Energy]]
- [[One-Day-in-Ten-Years Criterion]]
- [[Winter Risk Share]]
- [[Correlated Failure]]
- [[Base Residual Auction]]
- [[Capacity Interconnection Right]]
- [[Equivalent Forced Outage Rate Demand]]
- [[Large Load]]
- [[Demand Response]]
- Perfect Capacity
- Energy-Constrained Hours
- Resource Performance Adjustment
