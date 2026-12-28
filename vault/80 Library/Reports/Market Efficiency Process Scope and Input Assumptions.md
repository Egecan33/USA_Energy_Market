---
type: report
title: Market Efficiency Process Scope and Input Assumptions
publisher: PJM Interconnection
year: 2026
url: https://www.pjm.com/planning/rtep-development/market-efficiency
importance: core
fulltext: true
pillars:
- transmission-interconnection
- data-analytics
- regional-markets
tags:
- pillar/transmission-interconnection
- pillar/data-analytics
- pillar/regional-markets
signal: 3
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[PJM Interconnection]] (2026). *Market Efficiency Process Scope and Input Assumptions*.

[Source](https://www.pjm.com/planning/rtep-development/market-efficiency)

## Summary

This June 2026 [[PJM Interconnection|PJM]] paper sets out the scope and inputs of Market Efficiency analysis, the economic side of its [[Regional Transmission Planning|regional transmission planning]], for the 2026/2027 cycle. It describes method and inputs and evaluates no project.

The analysis asks whether reliability projects would bring an economic benefit if accelerated or modified, whether new projects may bring economic benefits, and whether economic projects already in the plan remain cost-beneficial. PJM simulates hourly security-constrained commitment and dispatch with and without a project for 2027, 2031, 2034 and 2037, then extrapolates benefits beyond 2037. A 2041 run may be used to check the extrapolation.

The main tool is [[PROMOD]] V from [[Hitachi Energy]], started from the vendor's fall 2025 base case with fuel and emission updates consistent with its spring 2026 release. PJM adjusts key parts: the power flow case, generation additions and retirements, and the [[Long-Term Load Forecast|load forecast]]. Fuel and allowance prices are Hitachi forecasts. Load comes from PJM's 2026 Load Forecast Report, rising from 160,451 MW of peak in 2027 to 241,416 MW in 2041. Where modeled generation does not meet the reserve requirement in a year, additional generation is modeled.

A project can be recommended if the present value of 15 years of benefits exceeds that of its annual costs by a ratio of at least 1.25:1. Annual cost is capital cost times a 12.08% carrying charge, and the discount rate is 7.28%. Sensitivities on load, fuel and generation are meant to reduce the risk of wrongly including or excluding projects. They were still to be determined when the paper was written.

## Question

What does [[PJM Interconnection|PJM]]'s Market Efficiency analysis cover in the 2026/2027 cycle, and which model, inputs and financial parameters does it use to judge whether a transmission project is worth its cost?

## Method

A methods and assumptions paper by [[PJM Interconnection|PJM]]'s Market Simulation department, not a study with results. All 9 extracted pages were read. PJM describes a [[Production Cost Model|production cost simulation]] in [[PROMOD]] V (hourly security-constrained commitment and dispatch) run with and without a transmission project for 2027, 2031, 2034 and 2037, followed by a 15-year benefit-to-cost test. Inputs come from [[Hitachi Energy]]'s Simulation Ready Data, PJM's 2026 [[Long-Term Load Forecast|Load Forecast]] Report, PJM's 2025 [[Effective Load Carrying Capability|ELCC]] and [[Reserve Requirement Study|reserve requirement study]], and transmission owners' [[Transmission Formula Rate|formula rate]] sheets.

## Findings

- [[PJM Interconnection|PJM]]'s Market Efficiency analysis has four objectives within [[Regional Transmission Planning|regional transmission planning]]: find reliability-based projects that bring an economic benefit if accelerated or modified; identify new projects that may bring economic benefits; review economic projects already in the [[Regional Transmission Expansion Plan|RTEP]] so that they continue to be cost-beneficial; and identify benefits from modifying reliability projects already in the RTEP so that they relieve economic constraints. (p. 4)
  > Review costs and benefits of economic-based transmission projects included in the Regional Transmission Expansion Plan (RTEP) to ensure that they continue to be cost-beneficial.
- PJM measures the economic benefit of a transmission upgrade as a difference between two simulations of a future year: one with the proposed enhancement or expansion and one without it. The software models hourly security-constrained commitment and dispatch of generation. The paper does not say which cost or payment metric is compared. (p. 4)
  > Economic benefits of transmission upgrades are determined by comparing results of simulations with and without the proposed transmission enhancement or expansion.
- For the 2026/2027 Market Efficiency cycle PJM simulates 2027, 2031, 2034 and 2037. Annual benefits after 2037 are extrapolated from those four results, not simulated. PJM says it may run 2041 to validate the extrapolation. (p. 4)
  > A forecast of annual benefits for years beyond 2037 will be based on an extrapolation of the years 2027, 2031, 2034 and 2037 simulation results.
- The primary software PJM uses to determine potential Market Efficiency benefits is [[PROMOD]] V from [[Hitachi Energy]], a production-costing application that simulates hourly commitment and dispatch to meet load while respecting transmission security limits. (p. 4)
  > The primary analytical software used by PJM to determine potential Market Efficiency benefits is PROMOD V from Hitachi Energy.
- PJM's 2026/2027 model starts from Hitachi Energy's Simulation Ready Data: the fall 2025 base case, with fuel and emission updates consistent with the spring 2026 release. PJM then tailors key parts, including the power flow case, generation (additional queued units and announced retirements) and the most recent [[Long-Term Load Forecast|load forecast]]. (p. 4)
  > PJM does tailor key aspects of the base release for RTEP Market Efficiency evaluation.
- Fuel prices in PJM's Market Efficiency model are Hitachi Energy forecasts. Gas and oil prices combine [[New York Mercantile Exchange|NYMEX]] forward prices with a fundamental forecasting model. Coal comes from a separate model using factors such as mining costs, transportation routes [[And Pricing|and pricing]], and coal quality, and is forecast for each plant on a delivered basis. (p. 4)
  > For gas and oil, the prices are derived from a combination of NYMEX forward prices and a fundamental forecasting model.
- Location enters fuel prices differently by fuel in PJM's model. The gas price is a commodity cost, and basis adders capture transportation to the different PJM zones. Oil is a burner-tip price that is the same across the whole PJM region. Coal is priced plant by plant. (p. 5)
  > PROMOD uses basis adders to capture the gas transportation costs of the commodity to the different PJM zones.
- PJM's load input for the 2026/2027 Market Efficiency cycle, from its 2026 Load Forecast Report, has a peak of 160,451 MW in 2027, 191,017 MW in 2031, 211,882 MW in 2034, 228,100 MW in 2037 and 241,416 MW in 2041. From 2027 to 2037 that is a 42% rise (miner's arithmetic). (p. 5)
  > Peak (MW) 160,451 191,017 211,882 228,100 241,416
- The annual energy PJM feeds into the model rises from 898,163 GWh in 2027 to 1,479,300 GWh in 2037 and 1,580,537 GWh in 2041. Energy grows 65% from 2027 to 2037 against 42% for peak, so the implied [[Load Factor|load factor]] goes from about 64% to about 74% (miner's arithmetic; the paper does not comment on it). (p. 5)
  > Energy (GWh) 898,163 1,170,946 1,348,192 1,479,300 1,580,537
- PJM assumes 8,147 MW of [[Demand Response|demand response]] resources in 2027, 9,733 MW in 2031, 10,762 MW in 2034, 11,501 MW in 2037 and 12,024 MW in 2041, consistent with its 2026 Load Forecast Report. That is about 5% of the [[Peak Demand|peak load]] input in every study year (miner's arithmetic). (p. 6)
  > Demand Response Resources (MW) 8,147 9,733 10,762 11,501 12,024
- PJM's Market Efficiency model includes the capacity in the current 2031 and 2034 RTEP cases and adds generation in any year when the reserve requirement is not met. The paper does not state the type, location or amount of the added generation. (p. 6)
  > Additional generation is modeled in any year that the reserve requirement is not met.
- PJM derives the [[Unforced Capacity|UCAP]] requirement in the model from its 2026 load forecast and the [[Forecast Pool Requirement]] values of the Eleven-Year [[Reserve Requirement Study]] posted in 2025, for 2026/2027 through 2035/2036. It extrapolates the requirement for study years beyond 2036. (p. 6)
  > on the Forecast Pool Requirement (FPR) values from the Eleven-Year Reserve Requirement Study posted in 2025 and extrapolated for the study years beyond 2036.
- PJM converts modeled generation to UCAP with its published preliminary [[Effective Load Carrying Capability|ELCC]] class ratings for 2027/28 to 2035/36 and holds the 2035/2036 ratings constant for study years beyond 2036. The class of each existing unit is informed by the 2028/29 [[Reliability Pricing Model|RPM]] Existing Resource List. (p. 6)
  > The ELCC Class Ratings for 2035/2036 are assumed to remain constant for study years beyond 2036.
- The spring 2026 Hitachi Energy forecast used by PJM has Maryland, Delaware, New Jersey and Virginia participating in the [[Regional Greenhouse Gas Initiative]]. The model assigns effluents to generators by trading program and location. RGGI CO2 prices appear only as a chart, without printed values. (p. 7)
  > The spring 2026 forecast has Maryland, Delaware, New Jersey and Virginia participating in the Regional Greenhouse Gas Initiative (RGGI).
- The PROMOD database models CO2, NOx and SO2. Hitachi Energy's proprietary Emission Forecast Model simulates emission control decisions and three allowance prices (annual NOx, seasonal NOx and SO2) at the same time, reflecting the [[Cross-State Air Pollution Rule]]. The CO2 forecast rests on analysis associated with regional legislative proposals. Unit release rates draw on sources such as [[Continuous Emissions Monitoring System|EPA CEMS]] data. (p. 7)
  > Hitachi Energy uses a proprietary Emission Forecast Model (EFM) to simulate emission control decisions and simultaneously results in the three [[Cap-and-Invest|cap-and-trade]] market price forecasts (NOx Annual, NOx Seasonal, SO2).
- A [[Market Efficiency Project|Market Efficiency project]] can be recommended for PJM's RTEP if its benefit-to-cost ratio exceeds a threshold of at least 1.25:1. The ratio compares the present value of annual benefits over 15 years, starting with the RTEP year, with the present value of annual costs over the same period. (p. 9)
  > If the benefit-to-cost ratio exceeds a threshold of at least 1.25:1, then the project can be recommended for inclusion in the PJM RTEP.
- For the 2026/2027 analysis PJM uses an annual carrying charge rate of 12.08% and a discount rate of 7.28%, developed from transmission owners' [[Transmission Formula Rate|formula rate]] sheets. Annual cost is total capital cost times the carrying charge rate. If benefits were level each year, clearing 1.25:1 would therefore take annual benefits above about 15.1% of capital cost (12.08% x 1.25, miner's arithmetic). (p. 9)
  > The annual carrying charge rate and discount rate for this year’s analysis will be 12.08% and 7.28%, respectively.
- PJM considers sensitivities in project selection, consistent with Schedule 6 of its Operating Agreement, to reduce the chance of inappropriately including or excluding Market Efficiency projects. It typically varies the load forecast, fuel cost and generation expansion. (p. 9)
  > in order to mitigate the potential for inappropriately including or excluding Market Efficiency projects.
- PJM says recent large load forecast changes and policies that shift generation portfolios make it important for Market Efficiency sensitivities to draw on its other reliability planning processes. The load, fuel, [[Demand Resource|demand resource]] and generating capacity sensitivities had not been set in this paper; PJM would determine them before opening the 2026/2027 Long-Term Window. (p. 9)
  > With the advent of recent large load forecast changes and policies that are driving generation portfolio shifts, it is important that the sensitivities consider input from other PJM Reliability Planning processes.

## Mental Models

- **With and without, nothing else moved:** [[PJM Interconnection|PJM]] values a transmission upgrade as the difference between two simulations of the same year, one with the project and one without (p. 4). The miner's inference: the benefit depends on the shared inputs, so changing the load, fuel or generation case changes the value of the same line.
- **Four points, then a line:** Four simulated years (2027, 2031, 2034, 2037) stand for the whole benefit stream, and later years are extrapolated (p. 4). The miner's inference: when reading a stated project benefit, separate the simulated years from the extrapolated ones.
- **Turn the ratio into an annual hurdle:** Annual cost is capital cost times the carrying charge (p. 9). Multiplying that charge by the required ratio gives the level annual benefit a project must exceed per dollar of capital: 12.08% x 1.25 is about 15.1%. This is the miner's shortcut, and it holds only if benefits are the same every year.

## Limitations

- The paper gives assumptions, not results. It names no project, benefit figure or congested facility.
- It does not define the benefit metric, for example production cost against load payments, or how costs are allocated.
- Fuel, [[Unforced Capacity|UCAP]], CO2, NOx and SO2 assumptions (Figures 1 to 5) are charts whose lines did not extract. No price or capacity value is quoted from them here.
- Many inputs come from a single vendor, [[Hitachi Energy]], including the fuel forecasts and a proprietary emission model that the paper does not test or compare.
- The author works for [[PJM Interconnection|PJM]], which runs the process described. The paper cites no outside review of the model or its inputs.
- The amount and location of generation added to meet the reserve requirement are not stated, although they could affect modeled [[Transmission Congestion|congestion]] (miner's inference).

## Implications

- Miner's inference: because generation is added until the reserve requirement is met, the benefits come from a system that is adequate by assumption. The paper does not say whether any value for avoided shortage is counted.
- Miner's inference: a project's result is exposed to [[PJM Interconnection|PJM]]'s [[Long-Term Load Forecast|load forecast]], since peak input rises 42% and energy 65% between the first and the last regular study year.
- Miner's inference: a party that wants to reproduce PJM's result needs [[Hitachi Energy]]'s data and PJM's own changes to the power flow, generation and load, not [[PROMOD]] alone.

## Concepts

- [[Market Efficiency Project]]
- [[Production Cost Model]]
- [[PROMOD]]
- [[Transmission Benefit-Cost Ratio]]
- [[Regional Transmission Expansion Plan]]
- [[Long-Term Load Forecast]]
- [[Forecast Pool Requirement]]
- [[Reserve Requirement Study]]
- [[ELCC Class Rating]]
- [[Unforced Capacity]]
- [[Demand Response]]
- [[Natural Gas Basis]]
- [[Emission Allowance]]
- [[Transmission Formula Rate]]
- [[Power Flow Model]]
