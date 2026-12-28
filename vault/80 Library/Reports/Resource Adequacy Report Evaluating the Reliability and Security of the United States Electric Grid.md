---
type: report
title: Resource Adequacy Report Evaluating the Reliability and Security of the United States Electric Grid
publisher: US Department of Energy
year: 2025
url: https://www.energy.gov/sites/default/files/2025-07/DOE%20Final%20EO%20Report%20%28FINAL%20JULY%207%29.pdf
importance: core
fulltext: true
pillars:
- capacity-adequacy
- reliability-resilience
- regulation-institutions
- demand-load-growth
- regional-markets
tags:
- pillar/capacity-adequacy
- pillar/reliability-resilience
- pillar/regulation-institutions
- pillar/demand-load-growth
- pillar/regional-markets
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[US Department of Energy]] (2025). *[[Resource Adequacy]] Report: Evaluating the Reliability and Security of the United States Electric Grid*.

[Source](https://www.energy.gov/sites/default/files/2025-07/DOE%20Final%20EO%20Report%20%28FINAL%20JULY%207%29.pdf)

## Summary

[[Executive Order 14262]] told the [[US Department of Energy|Department of Energy]] to build a uniform way to find regions at risk of power shortages. This July 2025 report is the response. It takes [[North American Electric Reliability Corporation|NERC]]'s interregional transfer study model, covering 23 US subregions, and runs every hour of 12 weather years in [[PLEXOS]] for today's system and for 2030.

The 2030 cases share one demand assumption: 50 GW of new [[Computational Load|data center load]], picked as a midpoint of outside projections that run from about 35 to 108 GW, plus 51 GW of other growth. They also share one supply assumption, that only NERC Tier 1 projects are built: 209 GW, of which DOE counts 22 GW as firm. The Plant Closures case then removes 104 GW of announced retirements. The No Plant Closures case removes nothing.

With closures, average [[Loss of Load Hours|loss-of-load hours]] rise from 8.1 to 817 a year and unserved energy from 0.0005% to 0.0465% of load. Without closures the figures are still 269.9 hours and 0.0164%. [[PJM Interconnection|PJM]] is worst, at 430 hours with closures and 214 without, and [[Southwest Power Pool|SPP]] is second, at 380 and 48. [[Midcontinent Independent System Operator|MISO]], [[California Independent System Operator|CAISO]]+, the rest of the West and [[SERC Reliability Corporation|SERC]] (on its regional average) fail only when plants close. [[ISO New England|ISO-NE]] and NYISO pass, and no [[Data Center|data center]] growth was modeled there.

DOE measures the gap as perfect capacity, hypothetical power that never fails: 12.5 GW across PJM, SPP and SERC in the case without retirements, or 23 GW once the table's [[Electric Reliability Council of Texas|ERCOT]] line is included. It argues that the status quo is unsustainable and that the [[One-Day-in-Ten-Years Criterion|1-in-10]] criterion is antiquated. It also says the unserved energy stands for data center growth that could not be realized, not for outages that reliability coordinators would allow.

## Question

Which US regions would fall short of a duration and a magnitude reliability threshold by 2030, given announced plant retirements, mature capacity additions and [[Computational Load|data center load]] growth?

## Method

Zonal [[PLEXOS]] simulation of 23 US subregions, adapted from [[North American Electric Reliability Corporation|NERC]]'s Interregional Transfer Capability Study. It is deterministic: 8,760 hours in each of 12 weather years, seven synthetic (2007-2013) and five historical (2019-2023), with load, wind, solar and thermal outages aligned in time. Capacity, Tier 1 additions and retirements come from NERC's 2024 Long-Term Reliability Assessment, split to subregions with [[Annual Electric Generator Report|EIA-860]] plant data. Canadian import limits come from an XGBoost model at the 25th percentile. Four runs are reported: current system, 2030 with closures, 2030 without closures, and a required build tuned by hand with perfect capacity. A region passes at no more than 2.4 [[Loss of Load Hours|loss-of-load hours]] a year and 0.002% [[Normalized Expected Unserved Energy|normalized unserved energy]].

## Findings

- In [[US Department of Energy|DOE]]'s 2030 Plant Closures scenario, average annual [[Loss of Load Hours|loss-of-load hours]] rise from 8.1 in the current system to about 817, and in the worst of 12 weather years from 50 to 1,316. [[Normalized Expected Unserved Energy|Normalized unserved energy]] rises from 0.0005% to 0.0465% of load (Table 1). This is a modeled scenario result, not an outage forecast with a probability. (p. 12)
  > there is a hundredfold increase in annual LOLH from 8.1 hours per year in the current case to 817
- Keeping every plant open does not remove the modeled problem. With no retirements after 2024, DOE still finds 269.9 average loss-of-load hours and 0.0164% unserved energy in 2030, which it describes as a 34-fold rise in outage risk. Shortfalls persist in [[PJM Interconnection|PJM]], [[Southwest Power Pool|SPP]], [[Electric Reliability Council of Texas|ERCOT]] and [[SERC Reliability Corporation|SERC]], particularly in winter (Table 1; p.16). (p. 8)
  > Even assuming no retirements, the model found increased risk of outages in 2030 by a factor of 34.
- The supply side of the closures case sets 104 GW of announced retirements by 2030 (about 71 GW coal and 25 GW gas) against 209 GW of Tier 1 additions, of which DOE counts only 22 GW as firm baseload. The additions include 124 GW of solar, 32 GW of wind, 31 GW of four-hour batteries and 20 GW of gas (p.12). (p. 8)
  > The 104 GW of retirements are projected to be replaced by 209 GW of new generation by 2030; however, only 22 GW would come from firm baseload generation sources.
- New supply is limited to [[North American Electric Reliability Corporation|NERC]] Tier 1 projects, those very mature in the pipeline, for example with a signed [[Interconnection|interconnection]] agreement. The appendix says this leaves minimal capacity additions beyond 2026, so the 2030 cases count little supply from the later years of the decade. (p. 54)
  > This results in minimal capacity additions beyond 2026.
- DOE assumes 50 GW of additional [[Computational Load|data center load]] by 2030, a midpoint of outside projections it puts at 35 GW to 108 GW, and a further 51 GW of non-data-center growth. It spreads the 50 GW over regions with state-level growth ratios from S&P's forecast. (p. 9)
  > DOE adopted a national midpoint assumption of 50 GW by 2030
- The modeled average [[Coincident Peak|coincident peak]] grows from 774 GW today to 889 GW in 2030, 15% in total or 2.3% a year. Without data centers DOE gives 826 GW, or 1.1% a year. (p. 25)
  > the average year co-incident [[Peak Demand|peak load]] is projected to grow from a current average peak of 774 GW to 889 GW in 2030.
- DOE replaces a single [[One-Day-in-Ten-Years Criterion|1-in-10]] test with two limits per region: no more than 2.4 hours of lost load in a year, and normalized unserved energy (unserved MWh divided by total load) of no more than 0.002%. Its example is 100 MWh unserved out of 10,000,000 MWh, or 0.001%. It calls the 1-in-10 criterion antiquated because it does not capture the duration and magnitude of outages. (p. 11)
  > This antiquated criterion is not calculated uniformly and fails to adequately account for crucial factors such as the duration and magnitude of potential outages.
- Unserved energy in this study is not a prediction that operators would let the lights go out. DOE says it stands for the AI and [[Data Center|data center]] growth that could not be realized under the assumed builds, retirements and reserve requirements, and that it serves as an indicator of where more generation or transmission may help. (p. 21)
  > USE is not an indication that reliability coordinators would allow this level of [[Load Growth|load growth]] to jeopardize the reliability of the system. Rather, it represents the unrealizable AI and data center load growth
- PJM shows the largest modeled shortfall. Average loss-of-load hours go from 2.4 today to 430 in 2030 with closures and 214 without; normalized unserved energy with closures is 0.1473%, over 70 times the threshold, and the largest shortfall reaches 43% of hourly load (p.15). PJM's peak rises from about 162 to 187 GW, with roughly 15 GW from data centers. Its [[Installed Capacity Rating|nameplate capacity]] also rises, from 215 to 237 GW even with closures, but coal falls 13 GW while solar adds 25 GW and gas 4.5 GW (pp.34-36). (p. 34)
  > annual LOLH surging to over 430 hours per year and NUSE reaching 0.1473%— over 70 times the accepted threshold.
- SPP has the second largest modeled shortfall. Average loss-of-load hours go from 1.7 today to about 380 in 2030 with closures and 48 without; normalized unserved energy is 0.0911% and 0.0081%, over the 0.002% limit in both cases. DOE says the closures-case shortfalls concentrate in the northern subregion, which lacks the firm generation and import capacity for peak winter demand, and puts the need at 1,500 MW of perfect capacity (Table 12). (p. 39)
  > average annual LOLH reaching approximately 48 hours per year
- SERC as a whole passes both limits in 2030 without closures (1.2 average loss-of-load hours, 0.0004% unserved energy) and fails them with closures (8.1 hours, 0.0041%). The weak spot is SERC-East in winter, with 42 hours of outages in a single winter storm in the closures case, and DOE puts its need at 500 MW of perfect capacity (Table 10). (p. 37)
  > SERC-East experiencing increased unserved energy and loss of load hours during extreme cold events
- [[Midcontinent Independent System Operator|MISO]] shows a different [[Pattern Energy|pattern]] from PJM: retirements decide the result. It has no shortfall today or in 2030 without closures, although it leans on imports in its tightest year. With 32 GW of closures against 21 GW of additions it averages 37.8 loss-of-load hours and 0.0211% unserved energy. [[California Independent System Operator|CAISO]]+ (6.8 hours) and the rest of the West (17.8 hours) also fail only in the closures case (Tables 2, 14, 16). (p. 27)
  > In the current system model and the No Plant Closures cases, MISO did not experience shortfall events.
- In the current-system run ERCOT is the only region over the thresholds, at 3.8 average loss-of-load hours and 0.0032% unserved energy; every other region is under 2.4 hours and 0.002% on average. PJM, ERCOT and SPP lose load in the weather of winter storms Uri and [[Winter Storm Elliott|Elliott]], which DOE puts at more than 20 hours. DOE notes that ERCOT has since winterized its fleet and had no outages in Elliott. (p. 14)
  > Analysis of the current system shows all regions except ERCOT have less than 2.4 hours of average loss of load per year and less than 0.002% NUSE.
- ERCOT's modeled hours short rise from 3.8 a year today to 20 in 2030 without closures and 45 with them, although 55 GW of nameplate is added and only 4 GW closes. The additions are mostly solar (34.7 GW) and storage (16.5 GW), with 0.6 GW of gas. DOE blames data center growth and limited dispatchable additions, and says outages concentrate in winter (Tables 18 and 19). (p. 47)
  > the worst-case year reached 101 hours, driven by data center growth and limited dispatchable additions.
- [[ISO New England|ISO-NE]] has no modeled shortfall in any case and NYISO stays under both thresholds. DOE says this is partly because no additional AI or data center load was modeled in New England, and it makes the same point about New York. A pass here is therefore conditional on that input. (p. 30)
  > This finding is partly due to the absence of additional AI or data center load growth modeled in the region.
- Even without any retirements, DOE estimates 12.5 GW of perfect capacity (always available, with no outages) is needed by 2030 across PJM, SPP and SERC to reach 0.002% unserved energy. The table beside it adds 10.5 GW for ERCOT, for a total of 23 GW, against 4 GW for the current system. The figures were tuned by hand in 15 iterations, and DOE says they are not a minimum (p.26). (p. 16)
  > By 2030, without considering any generation retirements, an additional 12.5 GW of generating capacity is needed across PJM, SPP, and SERC to reduce shortfalls.
- The model treats each subregion as a copper plate that uses its own resources first and imports once its remaining margin is at or below 10% of load, with a $1,000/MWh wheeling charge to keep transfers last. An energy shortfall is recorded when the remaining capacity after transmission and [[Demand Response|demand response]] falls below the 6% or 3% kept for forecast error and [[Ancillary Service|ancillary services]], so a counted shortfall can begin before load strictly exceeds supply. (p. 19)
  > falls below the 6 percent or 3 percent needed for error forecasting and ancillary services, depending on the scenario, the model projects an energy shortfall.
- DOE acknowledges the limits of its data. It says the study could benefit greatly from the engineering assessments done at regional and utility level, that grid entities hold data that could make decisions more robust, and that a former reporting channel, [[Energy Information Administration|EIA]]-411, has been discontinued. It calls for stronger regional data exchange. (p. 2)
  > DOE acknowledges that the [[Resource Adequacy|resource adequacy]] analysis that was performed in support of this study could benefit greatly from the in-depth engineering assessments which occur at the regional and utility level.

## Mental Models

- **Split the shortfall into [[Load Growth|load growth]] and retirements:** Run the same future twice, once with announced closures and once with none. What remains without closures comes from load growing faster than usable supply; the difference between the runs is the effect of retirements. In this report [[Midcontinent Independent System Operator|MISO]], [[California Independent System Operator|CAISO]]+, the rest of the West and the [[SERC Reliability Corporation|SERC]] average fail only with closures, while [[PJM Interconnection|PJM]], [[Southwest Power Pool|SPP]] and [[Electric Reliability Council of Texas|ERCOT]] fail in both runs.
- **Judge adequacy on hours and on energy:** [[Loss of Load Hours|Loss-of-load hours]] say how long a system is short, and [[Normalized Expected Unserved Energy|normalized unserved energy]] (unserved MWh divided by total load) says how much is missing relative to its size. [[US Department of Energy|DOE]] sets a limit on each because a count of days alone hides the length and depth of an event.
- **Perfect capacity as a technology-neutral gap:** Add hypothetical MW with no outages and no profile until the target is met. The result measures the gap without choosing a technology or a cost. DOE says it can be read as missing supply or as the amount of [[Large Load|large load]] that will be unable to interconnect. Real plants have outages, so more [[Installed Capacity Rating|nameplate]] than this would be needed (the last step is this reader's inference).

## Limitations

- One load path and one build path are reported for 2030. The report says a sweep of [[Data Center|data center]] growth was performed, but shows results only for the 50 GW midpoint, so the sensitivity of the headline to the 35 to 108 GW range is not visible.
- Tier 1 additions leave minimal new capacity beyond 2026 (p.54), while load and announced retirements run to 2030. This makes the 2030 gap larger than it would be if later projects were counted (reader's inference).
- The No Plant Closures case is a comparison, not a plan: [[US Department of Energy|DOE]] says delaying or canceling some near-term retirements may not be feasible (p.19).
- [[Computational Load|Data center load]] may be counted twice in part. DOE says it is difficult to determine how much is already in [[North American Electric Reliability Corporation|NERC]]'s forecast, and sets the 2023 base to [[Electric Power Research Institute|EPRI]]'s low-growth case of 166 TWh (p.24).
- Some choices can hide risk instead: outage data ([[Generating Availability Data System|GADS]]) leaves out fuel supply interruptions, hydro energy budgets are not enforced, and each subregion has no internal transmission limits (p.18).
- The study is deterministic. It uses neither [[Expected Unserved Energy|expected unserved energy]] nor [[Loss of Load Expectation|loss of load expectation]], and gives no probability for the 12 weather years.
- [[Executive Order 14262|EO 14262]] asks for a methodology on reserve margins with resources accredited on historical performance (p.7). The report gives hourly shortfall metrics and prints no [[Planning Reserve Margin|reserve margin]] or accreditation value by resource type.
- The required-build case is described in two ways: with the same retirements as the closures case (p.12) and without any retirements (p.16 text and Figure 4). The regional tables do not settle which applies.
- Several printed figures look wrong. [[Electric Reliability Council of Texas|ERCOT]]'s 8 GW of data centers is called 62% of a US total of about 50 GW (p.47), and [[PJM Interconnection|PJM]]'s current need is 2.4 MW in the text but 2,400 MW in the table (p.16). In Table 8, PJM's average and worst-year unserved MWh are identical. In Table 18, ERCOT's worst-year percentage with closures is below its average.
- The page 16 bullet gives [[SERC Reliability Corporation|SERC]]-East 42 hours of shortfall in the no-closures case, while Table 10 shows a maximum of 14 hours for SERC without closures and 42 with them.
- The report makes a policy case under an executive order that builds on a declared energy emergency, and its executive summary goes beyond the model on prices, the AI race and national security. No cost or price modeling is presented.
- Charts (Figures 1 to 3, 8 and 9 among others) did not extract, so only numbers in text and tables were used. All 73 pages were read.

## Implications

- Quote the hundredfold figure only with its scenario: 2030, all 104 GW of announced retirements, Tier 1 additions only and 50 GW of new [[Computational Load|data center load]].
- Set the no-closures result (269.9 hours) beside the closures result (817.7) whenever this report is used to argue that delaying retirements would solve the problem.
- Read regions one by one: retirements decide the outcome in [[Midcontinent Independent System Operator|MISO]] and the West, while [[PJM Interconnection|PJM]], [[Southwest Power Pool|SPP]] and [[Electric Reliability Council of Texas|ERCOT]] fall short on [[Load Growth|load growth]] as well.
- Do not add [[Installed Capacity Rating|nameplate]] MW to judge adequacy. PJM and ERCOT gain nameplate capacity in the closures case and still fail.

## Concepts

- [[Resource Adequacy]]
- [[Loss of Load Hours]]
- [[Normalized Expected Unserved Energy]]
- [[Expected Unserved Energy]]
- [[One-Day-in-Ten-Years Criterion]]
- [[Loss of Load Expectation]]
- [[Deterministic Simulation]]
- [[Production Cost Model]]
- [[PLEXOS]]
- [[Planned Coal Retirement]]
- [[Data Center]]
- [[Load Growth]]
- [[Long-Term Load Forecast]]
- [[Demand Response]]
- [[Battery Energy Storage System]]
- [[Installed Capacity Rating]]
- Perfect Capacity
- Tier 1 Resource Addition
