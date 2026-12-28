---
type: report
title: EPA's Power Sector Modeling Platform Using IPM 2025 Reference Case
publisher: U.S. Environmental Protection Agency
year: 2026
url: https://www.epa.gov/power-sector-modeling/2025-reference-case
importance: core
fulltext: true
pillars:
- data-analytics
- demand-load-growth
- generation
- federal-policy-tax
- environmental-markets
tags:
- pillar/data-analytics
- pillar/demand-load-growth
- pillar/generation
- pillar/federal-policy-tax
- pillar/environmental-markets
signal: 3
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

U.S. [[Environmental Protection Agency]] (2026). *EPA's Power Sector Modeling Platform Using IPM: 2025 Reference Case*.

[Source](https://www.epa.gov/power-sector-modeling/2025-reference-case)

## Summary

This document lists what [[Environmental Protection Agency|EPA]] changed in its Integrated Planning Model reference case since the 2023 version. It contains inputs, not model results.

Demand is rebuilt from several sources. EPA starts from the [[Annual Energy Outlook]] 2025, scales it by region to [[North American Electric Reliability Corporation|NERC]]'s 2024 demand, then swaps two pieces. Electric vehicle load is replaced with a case that assumes the vehicle rules are repealed. [[Computational Load|Data center load]] is replaced with EPA's own estimate, built on [[Electric Power Research Institute|EPRI]]'s state figures and grown in line with market forecasts. Load rises from 4,845 TWh in 2028 to 6,181 TWh in 2035 and 7,815 TWh in 2055.

Policy inputs reflect the [[One Big Beautiful Bill Act]]. For one class of planned units, solar counts only up to the end of 2027 and wind up to the end of 2028, while batteries have no cutoff. The earlier cost adder for future carbon rules on new fossil plants is gone.

On supply, EPA carries 1,182 GW of existing units and about 90 GW of planned units. A new [[Combined-Cycle Gas Turbine|combined cycle]] plant costs $714 to $758 per kW in 2030, in 2022 dollars, before regional factors. Extra charges apply once builds pass set volumes. Batteries count fully toward reserve margins up to regional limits, then for little or nothing.

The inputs are of mixed age. Natural gas assumptions date from the end of 2021, reserve margins from NERC's 2022 assessment and most renewable costs from [[National Laboratory of the Rockies|NREL]]'s 2023 data. EPA does not state its data center load separately, so one of its two major demand updates cannot be checked from this document.

## Question

Which assumptions on demand, policy, existing units, new plant cost and finance changed between [[Environmental Protection Agency|EPA]]'s 2023 and 2025 power sector reference cases?

## Method

Documentation of inputs to the Integrated Planning Model, a power sector planning model with 67 US regions in the load table and seven run years from 2028 to 2055. Data come from [[Energy Information Administration|EIA]], [[North American Electric Reliability Corporation|NERC]], [[Federal Energy Regulatory Commission|FERC]], [[Electric Power Research Institute|EPRI]], [[National Laboratory of the Rockies|NREL]] and [[Environmental Protection Agency|EPA]]. All 21 pages were read. The full 2023 documentation and the five large tables posted separately were not supplied. Growth rates, shares and regional sums marked as our arithmetic were computed from the tables.

## Findings

- [[Environmental Protection Agency|EPA]]'s 2025 Reference Case assumes US [[Net Energy for Load|net energy for load]] of 4,845 TWh in 2028, 5,266 in 2030, 6,181 in 2035 and 7,815 in 2055. That is 28 percent growth from 2028 to 2035 and 26 percent over the next 20 years (our arithmetic). These are model inputs, not results. (p. 2)
  > 2028 4,845 2030 5,266 2035 6,181
- The load path is built by substitution. EPA scales the [[Annual Energy Outlook|AEO]] 2025 estimate for 2024 to [[North American Electric Reliability Corporation|NERC]]'s 2024 demand in each region and grows it at AEO rates. It then removes the electric vehicle and [[Computational Load|data center load]] embedded in the AEO, scaled the same way, and adds its own projections for both. (p. 2)
  > the amount of [[Data Center|data center]] demand embedded in the AEO was removed and replaced by the Agency’s estimate of data center demand.
- EPA's data center estimate starts from [[Electric Power Research Institute|EPRI]]'s state-level estimate of historical demand and grows it in line with 'current market forecasts', which it does not name. It applies a load shape from a [[PJM Interconnection|PJM]] 2024 [[Long-Term Load Forecast|load forecast]] supplement to reflect high expected utilization. The document does not give the resulting data center TWh or MW. (p. 2)
  > and grew this demand consistent with current market forecasts.
- EPA names two major demand updates that pull in opposite directions: repeal of its vehicle rules, which reduced transportation electricity demand, and higher data center demand. For vehicles it uses the 'No Action Case' from its analysis of those rules. It does not publish the size of either change. (p. 2)
  > EPA incorporated two major updates within the demand projections for this model release, namely repeal of the EPA vehicle rules (which reduced the demand for electricity from the transportation sector) and higher levels of data center demand
- Growth is concentrated. The PJM [[Dominion Energy|Dominion]] region rises from 160 TWh in 2028 to 212 in 2030 and 305 in 2035, then stays between 314 and 327 through 2055. It supplies about 11 percent of the national increase from 2028 to 2035 (our arithmetic), more than any other model region. (p. 3)
  > PJM_Dom 160 212 305 324 320 314 327
- National summer [[Peak Demand|peak demand]] is assumed at 885 GW in 2028, 1,075 GW in 2035 and 1,371 GW in 2055. Winter peaks are lower in every run year, at 789, 970 and 1,237 GW. The figures add up regional peaks that need not occur at the same time. (p. 4)
  > 2035 970 848 1,075 908
- Which planned renewable units count as committed depends partly on cutoffs EPA ties to the [[One Big Beautiful Bill Act]] and technology lead times: December 31, 2027 for solar and December 31, 2028 for onshore and [[Offshore Wind Power|offshore wind]]. The cutoffs apply to a subset of units with status code T. [[Battery Energy Storage System|Battery storage]] has no cutoff. (p. 7)
  > Solar PV and Solar Thermal – December 31, 2027 [[Onshore Wind Power|Onshore Wind]] and Offshore Wind – December 31, 2028 Battery Storage – no year cutoff.
- Planned and committed units total 89,777 MW with online years from 2025 to 2028. Solar is 41,967 MW, energy storage 22,064 MW, onshore wind 14,234 MW and offshore wind 3,714 MW. Gas is 7,782 MW, from [[Combined-Cycle Gas Turbine|combined cycle]] and combustion turbines. The existing fleet through 2024 is 1,182,002 MW. (p. 11)
  > Subtotal 7,782 Grand Total 89,777
- Scheduled retirements are limited to those in the April 2025 [[Energy Information Administration|EIA]] Form 860M with a retirement year of 2030 or earlier. Retirements announced through other public sources are left out, so later closures must come from the model's own economics (the last step is our inference). (p. 1)
  > retirements with a retirement year of 2030 or earlier in EIA Form 860M are included.
- Existing coal steam units must run at a [[Capacity Factor|capacity factor]] of at least 10 percent, and existing oil and gas steam units and coal-to-gas conversions at 2 percent, in regions without capacity markets. This is a constraint set by EPA, not a forecast of how the units will run. (p. 1)
  > Minimum capacity factor requirements of 10% are applied to existing coal steam units, and 2%
- EPA no longer adds a cost to new non-peaking fossil units for future CO2 emissions. The 2023 case had carried that adder. The [[Carbon Oxide Sequestration Credit|45Q]] [[Carbon Capture and Storage|carbon capture]] credit is modeled only in the 2030 and 2035 run years. (p. 2)
  > Cost adders for new non-peaking fossil units associated with future CO2 emissions are no longer applied.
- Natural gas inputs are older than the demand inputs. EPA uses gas assumptions as of the end of 2021, with [[Liquefied Natural Gas|LNG]] exports from AEO 2023, while load starts from AEO 2025. (p. 2)
  > Natural gas assumptions as of the end of 2021 (with LNG export assumptions from AEO
- Overnight capital costs for units in the 2030 vintage, in 2022 dollars per kW, are $758 for single-shaft and $714 for multi-shaft combined cycle, $670 for an industrial frame [[Combustion Turbine|combustion turbine]] and $2,130 for combined cycle with 95 percent carbon capture. Combined cycle is first available in 2030, combustion turbines in 2028 and new nuclear in 2035, at $6,299 per kW for a large reactor and $7,544 for a small modular one. (p. 12)
  > Capital (2022$/kW) 758 714 2,130 670
- Building a lot at once costs more in the model. For combined cycle and combustion turbines together there is no adder up to 91,596 MW in the 2028 run year. The next step, up to 157,013 MW, adds $308 per kW, and anything beyond adds $979. In 2030 the first two limits fall to 44,253 and 76,962 MW, with adders of $294 and $933 (2022 dollars). (p. 13)
  > Adder ($/kW) - 308 979 - 294 933 - 273 867
- Solar cost splices two [[National Laboratory of the Rockies|NREL]] cases: the 2028 cost comes from the advanced case of the 2023 Annual Technology Baseline, costs from 2035 come from the moderate case, and 2030 is interpolated. Solar falls from $1,065 per kW in 2028 to $856 in 2035, onshore wind from $1,206 to $1,102, and a four-hour battery from $960 to $823 (2022 dollars). (p. 14)
  > The capital costs for solar PV units in 2028 are from the ATB 2023 advanced case, and the capital costs starting in 2035 are from the ATB 2023 moderate case.
- New batteries earn [[Capacity Accreditation|capacity credit]] in blocks. In every region the first two blocks count 100 percent toward the [[Planning Reserve Margin|reserve margin]]. The third counts zero, except in four US regions at 5 to 9 percent. In the largest [[Electric Reliability Council of Texas|ERCOT]] region 5,226 MW plus 17,036 MW count in full and the next 4,285 MW count for nothing. (p. 17)
  > ERC_REST 5,226 17,036 4,285 NA 100% 100% 0% 0%
- State offshore wind mandates enter later than the laws require in several cases. Connecticut's 2,000 MW by 2030, Massachusetts's 4,000 MW by 2027 and Virginia's 5,200 MW by the end of 2032 all carry a model implementation year of 2035. New York's 9,000 MW by 2035 keeps its date. (p. 4)
  > Connecticut House Bill 7156 2,000 MW of offshore wind capacity by 2030 2035
- EPA caps fossil generation in nine states, and some limits fall steeply. Illinois drops from 127,323 GWh in 2045 to 14,707 in 2050, and California from 136,468 GWh in 2035 to 44,954 in 2045. (p. 5)
  > Illinois - - - 123,742 127,323 14,707 15,479
- New investment is annualized with real capital charge rates that blend 60 percent utility and 40 percent merchant finance. The blended rate is 8.39 percent for combined cycle, 8.17 for wind and solar, and 11.12 for energy storage. For combined cycle alone, a merchant developer's rate is 9.70 percent against 7.52 for a utility. Storage has a 15-year book life, against 30 years for combined cycle, solar and wind. Depreciation for solar, wind and storage is now 12-year straight line. (p. 19)
  > Advanced Combined Cycle 8.39%

## Mental Models

- **Swap one component of a public forecast:** [[Environmental Protection Agency|EPA]] keeps the [[Annual Energy Outlook|AEO]] total but replaces two parts. In symbols, for each region: load = r x (AEO total - AEO vehicles - AEO data centers) + EPA vehicles + EPA data centers, where r is [[North American Electric Reliability Corporation|NERC]] 2024 demand divided by AEO 2024 demand. The formula is our restatement of the steps on page 2. The method keeps everything else comparable, but the result is only as good as the replacement parts, and those are not published here.
- **Turn scarcity into steps:** Capital cost rises after set volumes, and battery [[Capacity Accreditation|capacity credit]] drops after set volumes. The document does not say why; our inference is that the blocks stand in for limits such as equipment supply or a crowded battery market. When a result stops right at one of these volumes, check whether it has hit a block edge (our advice, based on Tables 4-13 and 4-31).
- **A legal date and a modeled date are different things:** Several [[Offshore Wind Power|offshore wind]] mandates appear with their statutory year and a later implementation year side by side. Before reading a reference case as current law, compare those two columns.
- **Check the age of each input, not the age of the release:** A 2025 reference case can combine a 2025 [[Long-Term Load Forecast|load forecast]], 2023 technology costs, 2022 reserve margins, 2021 gas assumptions and 2019 emissions data. Relative results depend on inputs that were set at different times.

## Limitations

- The document lists changes to inputs. It contains no model outputs, such as prices, builds, emissions or generation mix, so nothing here shows what the reference case projects beyond the assumed load.
- It is incremental to the 2023 documentation, which was not supplied. How the capital cost steps, storage blocks and minimum capacity factors work in the model is not explained here, and region codes are not defined.
- [[Data Center|Data center]] and electric vehicle loads are not shown separately, and the market forecasts behind the data center growth are not named.
- Reserve margins come from [[North American Electric Reliability Corporation|NERC]]'s 2022 Long-Term Reliability Assessment, natural gas assumptions from the end of 2021, and emission control settings from 2021 [[Energy Information Administration|EIA]] and 2019 emissions data.
- Page 1 says the vehicle load reflects rules on the books, while page 2 says it reflects repeal of the vehicle rules through a No Action Case. The two statements are not reconciled.
- The conventional technology cost table on page 12 is titled '[[Environmental Protection Agency|EPA]] 2023 Reference Case' although it sits in the 2025 document. Its [[Combined-Cycle Gas Turbine|combined cycle]] and coal values match the 2025-labeled table on page 18.
- The wind example on page 16 prints a capital cost of $2,302,278 for 1,876 MW. At $1,227 per kW that is about $2.3 billion, so the figure appears to be in thousands of dollars (our arithmetic).
- The mercury rates on page 6 are printed in lbs per [[Million British Thermal Units|MMBtu]], including 0.57 for biomass, which looks doubtful beside the other pollutant rates in the same table. They were not used.
- Costs are overnight costs in 2022 dollars before regional factors, and capital charge rates are real. They should not be compared directly with nominal contract prices.
- Five large tables, including load curves, regional [[Peak Demand|peak demand]] and wind profiles, are posted separately and were not read.

## Implications

- A user of any result from this case should ask how it changes with a different [[Data Center|data center]] path, because that assumption is one of two major demand updates and its size is not disclosed (inference).
- New gas plants look cheap to build in this case until the first volume step, so the model's response to [[Load Growth|load growth]] depends on both the base cost and the step limits (inference from Tables 4-12 and 4-13).
- Finance assumptions affect technology ranking alongside capital cost: storage carries a higher annual charge per dollar invested than [[Combined-Cycle Gas Turbine|combined cycle]], wind or solar (inference from Table 10-9).
- Anyone comparing this case with the 2023 one should separate four changes: load, tax credit rules, the removed CO2 cost adder and technology costs.

## Concepts

- [[Capacity Expansion Model]]
- [[Annual Energy Outlook]]
- [[Net Energy for Load]]
- [[Long-Term Load Forecast]]
- [[Peak Demand]]
- [[Data Center]]
- [[Data Center Utilization]]
- [[Electric Vehicle Charging Load]]
- [[Overnight Capital Cost]]
- Short-Term Capital Cost Adder
- Capital Charge Rate
- [[Weighted Average Cost of Capital]]
- [[Combined-Cycle Gas Turbine]]
- [[Combustion Turbine]]
- [[Small Modular Reactor]]
- [[Onshore Wind Power]]
- [[Offshore Wind Power]]
- [[Battery Energy Storage System]]
- [[Carbon Capture and Storage]]
- [[Capacity Accreditation]]
- [[Capacity Factor]]
- [[Capacity Market]]
- [[Planning Reserve Margin]]
- [[Planned Coal Retirement]]
- [[Monthly Electric Generator Inventory]]
- [[Annual Electric Generator Report]]
- [[Renewable Portfolio Standard]]
- [[Clean Energy Standard]]
- [[Natural Gas Basis]]
