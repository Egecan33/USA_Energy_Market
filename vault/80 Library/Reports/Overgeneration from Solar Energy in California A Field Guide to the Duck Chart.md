---
type: report
title: Overgeneration from Solar Energy in California A Field Guide to the Duck Chart
publisher: National Renewable Energy Laboratory
year: 2015
url: https://docs.nlr.gov/docs/fy16osti/65023.pdf
importance: core
fulltext: true
pillars:
- grid-fundamentals
- storage-flexibility
- generation
tags:
- pillar/grid-fundamentals
- pillar/storage-flexibility
- pillar/generation
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[National Laboratory of the Rockies|National Renewable Energy Laboratory]] (2015). *Overgeneration from Solar Energy in California: A Field Guide to the Duck Chart*.

[Source](https://docs.nlr.gov/docs/fy16osti/65023.pdf)

## Summary

The California grid operator's 2013 duck chart shows midday [[Net Load|net load]] (demand minus wind and solar) falling deeply on a spring day as solar grows. [[National Laboratory of the Rockies|NREL]] asks how much solar energy would actually go unused, and what would change that.

The authors simulate a full year of California operation, adding solar step by step to a system with 11% wind. The base case is deliberately conservative: no net exports, no new storage, a quarter of generation in certain zones from local thermal or hydro plants, and wind and solar capped at 60% of load at any moment. With 11% solar, only 0.2% of wind and solar output is curtailed over the year, although 5% is lost on the worst day. Losses then climb quickly for each added unit. At about 20% solar the curtailment rate of the added solar could exceed 30%, which raises its cost. In the 11% case about 95% of the loss occurs when the 60% limit would be exceeded, and ramp rates matter little.

The remedies fall into two groups. Fattening the duck means letting more solar in by lowering the minimum output of conventional plants, partly by having solar, storage and demand provide reserves and stability services. Flattening it means moving demand or storing energy. With 1,290 MW of mandated storage, no local generation rule and an 80% limit, 25% solar is reached with about 20% marginal curtailment. More [[Demand Response|demand response]] and a 90% limit help only modestly, because nuclear, geothermal, hydro and [[Combined Heat and Power|combined heat and power]] plants set a floor.

The authors conclude that grid operators will need visibility and control of [[Behind-the-Meter Solar|distributed solar]], storage and load, and that new market mechanisms are likely to be required.

## Question

How much solar energy would California have to curtail as solar grows beyond 11% of annual demand, and how far can changes in grid operation, storage and [[Demand Response|demand response]] reduce it?

## Method

Hourly [[Production Cost Model|production cost simulation]] of one year with the [[PLEXOS]] model, covering the [[Western Interconnection]] with more detail for all of California, including utilities outside [[California Independent System Operator|CAISO]]. Data combine the [[Western Electricity Coordinating Council|WECC]] TEPPC 2024 Common Case and CAISO's 2014 long-term procurement dataset, following [[National Laboratory of the Rockies|NREL]]'s California 2030 Low Carbon Grid Study. Seven solar levels from 11% to 37% of annual demand (before curtailment) are run with about 11% wind. The base case has a 60% cap on instantaneous wind and solar. Variants add mandated storage with an 80% cap and no local generation rule, then more [[Demand Response|demand response]] with a 90% cap. Extra curtailment of other renewables (concentrating solar, wind, hydro and geothermal) is assigned to the added solar. All 46 pages were read.

## Findings

- [[Net Load|Net load]] is demand minus wind and solar output, and the duck's belly is the midday period when solar is highest. Reading the [[California Independent System Operator|CAISO]] chart for about 1 to 2 p.m. on March 31, 2020, the authors estimate demand near 22,000 MW and solar near 10,000 MW, which leaves about 12,000 MW for other sources, so solar covers perhaps 45% of demand in that hour. (p. 9)
  > appears to be about 22,000 megawatts (MW), while PV is generating about 10,000 MW, leaving about 12,000 MW to be met with other resources
- The duck chart is mostly an illustration. It shows one day of the year, does not say how much solar would be curtailed, and does not reflect any measure that would reduce the problem. (p. 7)
  > The duck chart is largely illustrative in nature, representing only one day of the year
- Overgeneration comes from plants that cannot be turned down further. Slow-starting plants run at minimum output to be ready for the morning and late afternoon ramps, must-take and must-run plants keep producing, and long-term contracts and self-scheduling add to the floor. The report calls this the minimum generation problem. (p. 10)
  > the technical and economic limits of thermal and hydro power plants to reduce output or turn off
- With 11% wind and 11% solar in the conservative base case, about 5% of potential wind and solar energy is curtailed on March 29, the worst day of the simulated year, but only about 0.2% over the whole year. On most days there is little or no curtailment. (p. 21)
  > the entire year, about 0.2% of VG is curtailed
- In the base scenario at 11% solar, about 95% of curtailment happens when potential wind and solar output would exceed 60% of load. The authors added this limit themselves, based on stability concerns in CAISO's duck chart fact sheet; CAISO's own planning model did not include it. (p. 22)
  > the vast majority (about 95%) of all curtailment occurs during periods where the potential VG penetration would exceed 60%
- Ramp rates were not the main limit in this model. The steepest hourly upward ramp rose from 6,721 MW without added wind and solar to 7,379 MW with 11% solar, only 5 hours of the year went above the old maximum, and the [[Duck Curve|duck curve]] day itself peaked at 3,142 MW an hour. The authors say the existing system appears to be flexible enough for these ramps. (p. 22)
  > only 5 hours of the year demonstrate [[Net Load Ramp|net load ramp]] rates that exceed this value
- Total and marginal curtailment differ widely. Raising solar from 11% to 15% of annual demand in the base case lifts total annual curtailment from 0.2% to 0.9%, but 5.5% of the added energy is lost. On March 29 total curtailment rises from 5% to about 13%, while about 65% of the added solar is curtailed. (p. 26)
  > the total curtailment increases from 0.2% to 0.9%, while the marginal curtailment is 5.5%
- Under business-as-usual types of assumptions, solar at only 20% of annual energy could bring marginal curtailment above 30%. The authors see this as a significant limit on solar's competitiveness once it reaches perhaps 15% to 20% of annual demand. (p. 4)
  > solar penetrations as low as 20% of annual energy could lead to marginal curtailment rates that exceed 30%
- Curtailment raises the cost of solar because the same plant delivers less energy. The authors say marginal rates, not averages, set the cost and value of the next unit of solar and may drive investment decisions, while which plants are actually curtailed depends on local grid conditions, supplier contracts, tax credits and other regulatory issues. (p. 29)
  > marginal rates determine the cost and value of adding the next unit of solar to the grid
- In the 15% solar scenario on March 29, curtailment would disappear if the system could run at a minimum of about 5,400 MW of conventional generation instead of about 12,600 MW. This is the fattening route. (p. 30)
  > If the system were able to operate at a lower minimum generation level (about 5,400 MW), curtailment would be eliminated
- The flattening route for the same day would need as much as 7,200 MW of extra demand or storage charging to use all the solar, if minimum generation stayed at 12,600 MW. (p. 31)
  > As much as 7,200 MW of additional demand or storage charging would be required to eliminate all curtailment in this case
- Adding 1,290 MW of storage, based on California's 1,325 MW mandate for 2020, avoids only a relatively modest amount of curtailment by shifting load on the key March day at 15% solar. The authors say its benefit could be larger if it also provides stability services, so that fewer thermal plants need to run partly loaded. (p. 34)
  > The amount of avoided curtailment in Figure 21 is relatively modest
- With the mandated storage, no local generation rule and an 80% cap on instantaneous wind and solar, solar reaches 25% of annual energy at a marginal curtailment rate of about 20%, with total renewables approaching 50%. The curves shift about 8 percentage points compared with the base case. This assumes operators can see and control many [[Behind-the-Meter Solar|distributed solar]] and storage systems. (p. 37)
  > a solar penetration of 25% is achieved with a marginal curtailment rate of about 20%
- More [[Demand Response|demand response]] and a 90% cap bring only a modest further gain, because nuclear, geothermal, hydro and must-run [[Combined Heat and Power|combined heat and power]] plants keep wind and solar well below 90%. In the report's examples about 25% solar appears possible with about 5% annual curtailment. (p. 40)
  > total penetration of about 25% solar on an annual basis appears possible with about 5% annual curtailment
- Demand response helped little on the duck curve day because the model's shiftable demand is largely heating and cooling, and there is little need for either at midday in March. It had a larger effect on the July peak day, when no solar was curtailed anyway. (p. 39)
  > there is little need for either cooling or heating in the middle of the day
- The mix of renewables matters. When solar is at 25%, additional wind or other renewables such as geothermal have significantly lower marginal curtailment than more solar. The authors call for a wider analysis of portfolios to find the most cost-effective mix. (p. 41)
  > additional wind (or non-VG renewables such as geothermal) has significantly lower levels of marginal curtailment than PV
- The authors conclude that without solar and other distributed resources providing grid services, excessive curtailment could occur well below 20% solar. They also expect that [[Time-of-Use Rate|time-of-use pricing]] with fixed periods will likely be insufficient, because solar output changes by the day and hour. (p. 42)
  > Simple historical methods, such as time-of-use pricing with fixed price intervals will likely be insufficient
- Earlier studies cited in the report show the same [[Pattern Energy|pattern]]. In a 2014 study by E3 of a 50% renewable standard with about 26% solar, about 8.9% of available renewable energy was curtailed, but marginal [[Renewable Curtailment|solar curtailment]] was as high as 65%. In a 2015 Union of Concerned Scientists study, non-fossil flexibility cut curtailment by more than 75% against an inflexible case. (p. 15)
  > the marginal curtailment (reflecting the curtailment rate of the last unit of PV added to the system) is as high as 65%

## Mental Models

- **Fatten the duck or flatten the duck:** Fattening lets the grid absorb a deeper midday drop, by lowering the minimum output of conventional plants and letting renewables, storage and demand supply reserves and stability. Flattening fills the drop with shifted demand or storage charging. Storage and [[Demand Response|demand response]] can do both, and the authors expect the greatest effect when the approaches are combined.
- **Marginal versus average curtailment:** Ask what share of the next plant's output is lost, not what share of all output is lost. In the report's 11% to 15% solar step, the yearly average stays under 1% while the added solar loses 5.5% over the year and about 65% on the worst day. The next investment faces the marginal number.
- **The floor decides the surplus:** Surplus appears when demand minus wind and solar falls to the lowest level conventional plants can or may run at. That level comes partly from the plants themselves and partly from stability rules, contracts and scheduling. In the report's example, lowering it from about 12,600 MW to 5,400 MW would remove all curtailment on the key day.
- **Remove one limit and find the next:** Moving to an 80% cap, with new storage and no local generation rule, helps a lot. Going on to 90% with more demand response adds only a modest gain, because must-run plants are then the binding limit. Find out which constraint is active before paying to relax one.

## Limitations

- Results depend on the assumed 60%, 80% and 90% limits on instantaneous wind and solar. They are scenario inputs, not measured technical limits, and the authors say there was little direct US experience at very high levels.
- The base case is described as the most conservative: no net exports, no storage beyond 2015, very little [[Demand Response|demand response]], and local generation rules. It is not a forecast of what California would do.
- The model does not include fixed scheduling contracts, and one Diablo Canyon unit was out for maintenance on the key day. The authors say this partly explains why the minimum generation level is below [[California Independent System Operator|CAISO]]'s own estimate of about 15,000 MW.
- The solar cost figures use the [[US Department of Energy]]'s goal of 6 cents per kWh, not observed costs. The report does not estimate the cost of the flexibility measures.
- The study uses hourly dispatch for one weather year and does not enforce a downward reserve requirement, an assumption the authors say needs more analysis.
- The conclusion says over 25% solar is possible even without considering large-scale storage, but the improved cases include 1,290 MW of mandated storage. The storage addition is also given as 1,285 MW in one figure caption.
- The work was funded by the US Department of Energy's Solar Energy Technologies Office and its Office of Strategic Programs. Most curtailment curves are charts whose values did not extract, so only figures stated in the text are used.

## Implications

- When someone cites an average curtailment rate, ask for the marginal rate for the next project.
- Do not use the duck chart alone as evidence of lost energy or of a ramping shortage. Look for the modeled or measured yearly curtailment.
- Check what sets the minimum generation level in a region (must-run plants, stability rules, contracts, imports) before choosing between storage, [[Demand Response|demand response]] and rule changes.
- Compare the 2015 assumptions with actual California data on exports, storage and curtailment before using the percentages for today's grid.

## Concepts

- [[Duck Curve]]
- [[Net Load]]
- [[Net Load Ramp]]
- Overgeneration
- [[Renewable Curtailment]]
- Marginal Curtailment
- Minimum Generation Constraint
- Instantaneous Renewable Penetration Limit
- [[Production Cost Model]]
- [[Levelized Cost of Energy]]
- [[Battery Energy Storage System]]
- [[Pumped Storage Hydropower]]
- [[Demand Response]]
- [[Load Flexibility]]
- [[Distributed Energy Resource]]
- [[Primary Frequency Response]]
- [[Ancillary Service]]
- [[Operating Reserve]]
- [[Renewable Portfolio Standard]]
- [[Time-of-Use Rate]]
- [[Negative Pricing]]
