---
type: report
title: Planning Year 2026-2027 Loss of Load Expectation Study Report
publisher: Midcontinent Independent System Operator
year: 2026
url: https://www.misoenergy.org/planning/resource-adequacy2/resource-adequacy/
importance: core
fulltext: true
pillars:
- capacity-adequacy
- regional-markets
- reliability-resilience
- storage-flexibility
tags:
- pillar/capacity-adequacy
- pillar/regional-markets
- pillar/reliability-resilience
- pillar/storage-flexibility
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[Midcontinent Independent System Operator]] (2026). *Planning Year 2026-2027 [[Loss of Load Expectation]] Study Report*.

[Source](https://www.misoenergy.org/planning/resource-adequacy2/resource-adequacy/)

## Summary

[[Midcontinent Independent System Operator|MISO]] runs this study each year to set the seasonal planning reserve margins and zonal Local Reliability Requirements used in its [[Planning Resource Auction]]. For Planning Year 2026-2027 the margins, on an [[Unforced Capacity|unforced capacity]] basis, are 7.9 percent in summer, 11.6 in fall, 18.9 in winter and 23.4 in spring. The same system on an [[Installed Capacity Rating|installed capacity]] basis needs 15.0, 22.1, 42.2 and 42.0 percent.

The model is first solved to one day in ten years for the whole year. Summer still carries most of the risk (0.076 of about 0.1 day), but winter now shows 0.014 where the prior year's annual run had all of it in summer. MISO names higher load forecasts and new solar as the main drivers, with solar pushing risk later in the day and into winter. Refreshed cold weather outage profiles remove 11.3 GW of winter unforced capacity. Working the other way, better modeling of storage and [[Demand Response|demand response]] dispatch cut requirements by about 1.5 percent.

The report also discloses a third-party software error that made earlier [[Loss of Load Expectation|LOLE]] calculations deviate from the Tariff definition, with material effects on market outcomes. [[Federal Energy Regulatory Commission|FERC]] has since approved a revised definition, which matches the software.

The outyear runs project higher margins: 12.5 percent in summer and 21.2 in winter for 2029-2030, then slightly lower values for 2031-2032. By then no risk falls between 10:00 and 18:00, and MISO attributes morning risk in fall, winter and spring to four-hour storage that is already depleted. These runs include 29.8 GW of installed capacity from the expedited study process and assume 13.5 to 22.5 GW of additional retirements.

## Question

How much capacity above forecast peak does [[Midcontinent Independent System Operator|MISO]] need in each season, system-wide and in each of its ten Local Resource Zones, to meet the one day in ten years loss of load standard in Planning Year 2026-2027 and in two later years?

## Method

Read all 79 pages. [[Midcontinent Independent System Operator|MISO]] uses PowerGEM's SERVM, a sequential Monte Carlo model that steps through each hour with generation, load, forced outages, [[Refinery Turnaround|planned maintenance]], weather and economic uncertainty and external support. Load shapes cover 30 weather years (1995 to 2024) and come from a neural network trained on 2020 to 2024 load, scaled to forecasts submitted by load-serving entities. Forced outage rates use 2020 to 2024 data. Capacity is added or removed until the annual [[Loss of Load Expectation|LOLE]] is 0.1 day, then until each season reaches at least 0.01. A separate power flow transfer analysis sets zonal import and export limits.

## Findings

- [[Midcontinent Independent System Operator|MISO]]'s Planning Reserve Margins for Planning Year 2026-2027, on an [[Unforced Capacity|unforced capacity]] (UCAP) basis, are 7.9 percent in summer, 11.6 percent in fall, 18.9 percent in winter and 23.4 percent in spring. The formula is (UCAP + firm external support + adjustment to reach the [[Loss of Load Expectation|LOLE]] target - [[Peak Demand|peak demand]]) / peak demand. Summer: (135,743 + 1,088 - 1,440 - 125,531) / 125,531 MW = 7.9 percent. (p. 8)
  > a [[Planning Reserve Margin]] of 7.9 percent for the Summer season and 18.9 percent for the Winter season
- On an [[Installed Capacity Rating|installed capacity]] (ICAP) basis the 2026-2027 margins are 15.0 percent in summer, 22.1 percent in fall, 42.2 percent in winter and 42.0 percent in spring. The winter gap to the 18.9 percent UCAP figure is the largest: the UCAP table applies forced outage rates and subtracts 11,320 MW of winter cold weather outage impacts, a line the ICAP table does not have. (p. 79)
  > MISO PRM ICAP 15.0% 22.1% 42.2% 42.0%
- Part of MISO's annual loss of load risk moved from summer to winter. When the model is solved to 0.1 day per year, Planning Year 2026-2027 shows LOLE of 0.076 in summer, 0.014 in winter, 0.009 in spring and none in fall, against 0.1 in summer and zero elsewhere the year before. Summer remains dominant: the [[Heatmap|heatmap]] puts 92 percent of annual [[Expected Unserved Energy|expected unserved energy]] in July. (p. 1)
  > The LOLE study indicated a partial shift in annual risk from the Summer to the Winter season, a new development
- Modeled shortfalls became larger even though [[Loss of Load Hours|loss of load hours]] stayed fairly stable. Expected unserved energy rose from 626 to 984 MWh in summer, 18.9 to 22.1 in fall, 24.4 to 53.9 in winter and 12.8 to 17.8 in spring, comparing the Planning Year 2025-2026 and 2026-2027 models after calibration. (p. 6)
  > 626.161 983.783 18.936 22.066 24.378 53.921 12.807 17.793
- MISO's named drivers pull in different directions. Member forecasts raise peak demand by 2 to 3 GW in all seasons and new solar shifts risk hours, while updated dispatch modeling of storage and [[Demand Response|demand response]] cut capacity requirements by about 1.5 percent, particularly in summer. (p. 4)
  > to a ~1.5% reduction in capacity requirements, particularly in Summer.
- MISO reads the calibration adjustment as a sign that the system had less excess capacity outside summer than a year earlier. The capacity removed to reach the seasonal criteria fell from 9,590 to 7,550 MW in fall, 6,110 to 1,440 in winter and 10,000 to 1,820 in spring, but rose from 960 to 1,440 MW in summer. MISO notes that last year's annual adjustment would have been 2,740 MW with the new storage and demand response software. (p. 6)
  > This indicates that the system had less excess capacity in non-summer seasons than the prior year.
- Extra thermal outages in extreme cold reduce system UCAP by 11.3 GW in winter, 7.9 GW in spring and 830 MW in fall, with no summer effect. MISO models them by zone and resource class, on top of ordinary forced outages, from 2020 to 2024 outage and weather data, and values them with an average [[Effective Load Carrying Capability|ELCC]] analysis. The impact is larger than in the prior study because the newer data show stronger correlation between cold and forced outages. (p. 34)
  > occurring in the Winter (11.3 GW) and Spring (7.9 GW) seasons, with minimal effects on the Fall season (830 MW).
- Forced outage rates differ widely by plant class. For winter 2026-2027 the 2020 to 2024 class averages are 47.18 percent for combustion turbines of 50 MW or less, 28.59 percent for diesel engines, 13.71 percent for gas steam units and 4.67 percent for [[Combined-Cycle Gas Turbine|combined cycle]] units, against a system-wide weighted average of 10.85 percent. (p. 17)
  > 47.18 33.67 49.76 55.87 15.25
- Added solar lowers the measured capacity value of both wind and solar in summer by moving risk later in the day. Wind and solar ELCC also fell in fall and spring; in winter solar fell while wind rose slightly, because risk moved mainly to evening hours. MISO uses the wind ELCC for accreditation, but the solar ELCC only for calculating [[Resource Adequacy|resource adequacy]] requirements. (p. 9)
  > shifted risk hours slightly later in the day to the point where both wind and solar resources had a lower capability of producing energy.
- MISO reports that a third-party software error made its past LOLE calculations deviate from the Tariff definition, over multiple periods and with material effects on market outcomes. [[Federal Energy Regulatory Commission|FERC]] approved a revised definition on October 24, 2025: the average number of days with supply interruption, whether for one hour or several in a day. The new definition matches what the software calculates. (p. 14)
  > This error persisted over multiple periods and had material impacts on market outcomes.
- MISO solves the model in two steps: first to an annual LOLE of 0.1 day (one day in ten years), then, for any season below 0.01 day, by removing more capacity until that season reaches 0.01 (one day in 100 years). In 2026-2027 fall and spring fell short of 0.01 in the annual run, so their margins rest on the seasonal minimum. (p. 35)
  > and then solving to the minimum seasonal LOLE criteria of 0.01 LOLE, or 1 day in 100 years, for seasons that did not meet that threshold in the annual simulation.
- Modeled as islands, MISO's zones split by season. Zones 4 (Illinois), 5 (Missouri), 8 (Arkansas), 9 (Louisiana and Texas) and 10 (Mississippi) carry most of their LOLE in winter, with 0.100 day in Zone 8. Zones 1, 2, 3, 6 and 7 carry most of theirs in summer, as does MISO as a whole. (p. 11)
  > [[Local Resource Zone|LRZ]] 8 0.01 0.01 0.100 0.01
- Each zone's Local [[Reliability Requirement]] (LRR) assumes no help from other zones or neighbors. For summer 2026 it runs from 109.9 percent of zonal peak in Zone 2 to 138.9 percent in Zone 10, against 107.9 percent for MISO as a whole, and it reaches 166.8 percent in Zone 8 in spring. For the auction, the LRR is reduced by the zone's Capacity Import Limit to give the Local Clearing Requirement. (p. 10)
  > modeled as if they were an island, without the benefit of support from other LRZs and neighboring external systems.
- Winter import limits are tightest in the southern zones: 3,154 MW for Zone 10, 3,547 MW for Zone 8 and 3,690 MW for Zone 9, against 9,712 MW for Zone 3. Zone 10 also has the lowest export limit, 1,602 MW in winter. The Zone 10 import limit is set by the Perryville to Baxter Wilson 500 kV line on loss of the Grand Gulf generator. MISO said the values could be updated in March 2026. (p. 44)
  > Perryville - Baxter Wilson 500 kV Grand Gulf Generator None 413 MWx2 3154 3154
- Based on the 2025-2026 auction, MISO became a small net firm exporter of capacity, by 73 MW in summer, 121 in fall, 560 in winter and 603 in spring, largely because firm imports from [[PJM Interconnection|PJM]] fell. The model still counts on non-firm imports, drawn from the last five years: the median is 2,867 MW in summer and 1,349 MW in winter. (p. 33)
  > became a net firm exporter which differed from the prior year’s study and was largely driven by reductions in firm imports from the PJM region.
- MISO projects higher margins for Planning Year 2029-2030: 12.5 percent in summer, 17.1 in fall, 21.2 in winter and 32.7 in spring, with summer peak demand of 137.2 GW, up 9.3 percent from 2026-2027. For 2031-2032 it projects 12.3, 16.7, 21.0 and 32.1 percent with a 139.8 GW peak. Winter LOLE rises to 0.040 day in 2029-2030, close to summer's 0.047. (p. 7)
  > Summer (12.5%), Fall (17.1%), Winter (21.2%), and Spring (32.7%)
- In the 2029-2030 and 2031-2032 models no risk occurs between 10:00 and 18:00. MISO attributes fall, winter and spring morning risk to four-hour storage that was depleted the day before or earlier the same day, before solar output rises, and evening risk to low solar output and too few charging opportunities during the day. (p. 67)
  > The Fall, Winter, & Spring morning risk is due to 4-hour storage being depleted from the day before or earlier in the same day before solar begins to increase
- The outyear results rest on two supply assumptions. MISO added 29,759 MW of installed capacity from the [[Expedited Resource Addition Study]] process as of February 10, 2026 (22,197 MW thermal and 5,151 MW [[Battery Energy Storage System|battery storage]]), and removed high-certainty retirements reported in the [[Organization of MISO States|OMS]]-MISO survey: 13.5 GW of additional retirements for 2029-2030 and 22.5 GW for 2031-2032. (p. 71)
  > additional retirements of 13.5 ICAP GW in outyear four and 22.5 ICAP GW of retirements in outyear six.

## Mental Models

- **A [[Planning Reserve Margin|reserve margin]] is an answer to a calibration question:** The margin is the capacity left after [[Midcontinent Independent System Operator|MISO]] adds or removes megawatts until modeled risk hits the target, divided by peak. It moves when load, fleet, weather data or dispatch logic change, even if nothing is built. Compare margins only after asking what changed in the model.
- **Solar and storage move the risk hour:** In MISO's results, more solar clears daytime risk and pushes it to later evening hours and other seasons. With more four-hour storage, risk also appears on mornings when batteries are already empty. The capacity value of each resource depends on where the remaining risk hours sit.
- **From zonal need to local clearing requirement:** Treat the zone as an island to find its Local [[Reliability Requirement]], then subtract what it can import (the Capacity Import Limit, which equals Zonal Import Ability plus controllable exports). What remains is the zone's Local Clearing Requirement for that season.
- **[[Installed Capacity Rating|ICAP]] and [[Unforced Capacity|UCAP]] margins describe the same system:** Unforced capacity is installed capacity times one minus the [[Forced Outage Rate|forced outage rate]], with MISO's cold weather outage impact also taken out. An 18.9 percent winter UCAP margin and a 42.2 percent ICAP margin are the same requirement in two units, so never compare one basis with the other.

## Limitations

- The margins are inputs, not final obligations: [[Midcontinent Independent System Operator|MISO]] says the effective requirement for each season of the auction depends on updated peak forecasts from load-serving entities, reviewed after November 1, 2025.
- The system-wide margin analysis assumes no internal transmission limitations; deliverability enters only through the separate zonal requirements and transfer limits.
- [[Load Growth|Load growth]] comes from forecasts submitted by load-serving entities. The report does not test them against an independent forecast or a [[Data Center|data center]] scenario, and it models economic load uncertainty with a standard deviation of 0.65 percent.
- MISO softened its load regression for extreme cold mornings because the earlier slope predicted unreasonably high load in some hours. The change reduces modeled risk in those hours, so the winter result depends partly on that judgment.
- Outyear figures for years two, three and five are interpolated and years seven to ten extrapolated with constant margins; only years one, four and six were modeled.
- Transmission outage schedules are not included in the transfer analysis, partly because outage information is limited.
- Several exhibits are images that did not survive text extraction, including the table comparing margins with the prior year (ES-1) and the wind and solar [[Effective Load Carrying Capability|ELCC]] chart (Figure 1-1), so those values are not given here.
- The author is the grid operator whose earlier [[Loss of Load Expectation|LOLE]] results carried the disclosed software error and which runs the auction that uses these results; the report describes its own corrective steps.

## Implications

- Capacity positions in [[Midcontinent Independent System Operator|MISO]] should be judged season by season: spring and winter carry higher margins than summer.
- Zones 4, 5, 8, 9 and 10 deserve a winter view of adequacy even though the MISO-wide number still looks summer-driven.
- If four-hour storage grows as the outyear models assume, whether batteries can recharge before the next morning may matter as much as their evening duration.
- When citing these margins, name the basis ([[Unforced Capacity|UCAP]] or [[Installed Capacity Rating|ICAP]]), the season and the planning year.

## Concepts

- [[Planning Reserve Margin]]
- [[Planning Reserve Margin Requirement]]
- [[Planning Resource Auction]]
- [[Loss of Load Expectation]]
- [[Loss of Load Hours]]
- [[Expected Unserved Energy]]
- [[Normalized Expected Unserved Energy]]
- [[One-Day-in-Ten-Years Criterion]]
- Minimum Seasonal LOLE Criterion
- [[Winter Risk Share]]
- [[Unforced Capacity]]
- [[Installed Capacity Rating]]
- [[Equivalent Forced Outage Rate Demand]]
- [[Forced Outage Rate]]
- [[Correlated Failure]]
- [[Effective Load Carrying Capability]]
- [[Capacity Accreditation]]
- [[Local Resource Zone]]
- Local [[Reliability Requirement]]
- Capacity Import Limit
- [[Expedited Resource Addition Study]]
- [[Battery Energy Storage System]]
- [[Storage Duration]]
- [[State of Charge]]
- [[Demand Response]]
- [[Net Load]]
- [[Load Growth]]
- [[Total Interchange]]
- [[Combined-Cycle Gas Turbine]]
- [[Resource Adequacy]]
