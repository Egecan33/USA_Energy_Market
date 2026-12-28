---
type: concept
title: Spark Spread
aliases:
- clean spark spread
- spark spreads
pillars:
- data-analytics
- generation
- grid-fundamentals
- trading-risk
tags:
- pillar/data-analytics
- pillar/generation
- pillar/grid-fundamentals
- pillar/trading-risk
status: draft
created: '2026-11-02'
updated: '2026-12-28'
as_of: '2026-12-28'
sources:
- https://www.eia.gov/todayinenergy/detail.php?id=9911
- https://www.eia.gov/todayinenergy/prices.php
- https://www.eia.gov/electricity/annual/html/epa_08_02.html
- https://www.eia.gov/todayinenergy/detail.php?id=67705
- https://www.eia.gov/todayinenergy/detail.php?id=66785
- https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf
- https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf
- https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf
- https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf
- https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf
- https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
- https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf
- https://www.pjm.com/-/media/DotCom/documents/manuals/m15.pdf
- https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-98
---

> The power price minus the cost of gas burned at a stated [[Heat Rate|heat rate]], the gross margin of a gas plant.

A spark spread answers one question: if a gas plant buys fuel at today's price and sells power at today's price, what is left per MWh? The [[Energy Information Administration|EIA]] calls it a common metric for estimating the profitability of gas-fired generators ([Feb 8, 2013](https://www.eia.gov/todayinenergy/detail.php?id=9911)). It matters because gas plants often set the power price. They were 67.3% of marginal resources in [[PJM Interconnection|PJM]]'s [[Real-Time Market|real-time market]] in H1 2026 ([PJM IMM Q2 2026 §3, PDF p.3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)). The spread shows whether running one pays, before any capacity revenue. It is a formula with a chosen heat rate, not an observed price. Two sources can publish different spark spreads for the same hub and day and both be right.

A **clean** spark spread also subtracts the cost of carbon allowances. The coal version is the [[Dark Spread|dark spread]].

## How It Works

1. **Pick a power price.** A hub or zone, day-ahead or real-time, all hours or peak hours.
2. **Pick a gas price** the plant could actually pay. A New York plant does not burn gas at the [[Henry Hub]] price. The gap is [[Natural Gas Basis|gas basis]].
3. **Pick a [[Heat Rate|heat rate]].** This is the amount of fuel per MWh, and the choice that differs most between publishers.
4. **Subtract.** Positive means fuel is covered. Whether the plant profits depends on the costs left out.

The three choices are the content of the number. A spread quoted without them cannot be compared with another.

## How It Is Calculated

**The basic spread**, as [[Energy Information Administration|EIA]] defines it ([Feb 8, 2013](https://www.eia.gov/todayinenergy/detail.php?id=9911)):

$$
SS = P - HR \cdot G
$$

- $SS$: spark spread in USD/MWh.
- $P$: power price in USD/MWh.
- $HR$: [[Heat Rate|heat rate]] in [[Million British Thermal Units|MMBtu]]/MWh. Divide Btu/kWh by 1,000, so 7,000 Btu/kWh is 7.0.
- $G$: gas price in USD/MMBtu.

**The spread a plant sees** adds delivery, operating cost and carbon:

$$
SS_{net} = P - HR\,(G + b + e\,A) - V
$$

- $b$: [[Natural Gas Basis|gas basis]] and transport to the plant, in USD/MMBtu, if $G$ is a [[Trading Hub|hub price]].
- $V$: variable operating and maintenance cost in USD/MWh.
- $e$: carbon content of gas in short tons of CO2 per MMBtu. The federal reporting factor is 53.06 kg/MMBtu ([40 CFR 98, Table C-1](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-98)), which is 0.0585 short tons.
- $A$: allowance price in USD per [[Short Ton|short ton]], zero where no carbon program applies.

**The break-even heat rate** turns the formula around. The [[Implied Heat Rate|implied heat rate]] is the heat rate at which the spread is zero:

$$
IHR = \frac{P}{G}
$$

A plant with a heat rate below $IHR$ covers its fuel. Efficiency follows from 3,412 Btu per kWh: $\eta = 3{,}412 / HR$ with $HR$ in Btu/kWh, so 7,000 is 48.7% efficient.

**Where a rule defines it.** I found no tariff that defines a spark spread. It is a market convention, and the closest rules are about cost. [[PJM Interconnection|PJM]]'s cost manual builds a gas unit's offer from "incremental heat rate (adjusted by the performance factor) times the fuel cost", plus operating costs, maintenance adders, emissions allowances and other items ([Manual 15 rev. 50, §2.3, PDF p.26](https://www.pjm.com/-/media/DotCom/documents/manuals/m15.pdf)). A plant whose spread is above those adders is in the money at its cost-based offer.

**The heat rates in use**, as of 2026-12-28:

| Publisher | Heat rate, Btu/kWh | Carbon included? | Source |
|---|---:|---|---|
| EIA daily prices page | 7,000 | No | [EIA](https://www.eia.gov/todayinenergy/detail.php?id=9911) |
| EIA article on [[Midcontinent Independent System Operator\|MISO]] | 8,365 | No | [May 20, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67705) |
| [[Monitoring Analytics\|PJM market monitor]], spark spread | 7,000 | No | [Q2 2026 §7, PDF p.3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf) |
| PJM market monitor, new plant [[Generator Net Revenue\|net revenue]] | 6,369 | In [[Regional Greenhouse Gas Initiative\|RGGI]] states | [same, Table 7-3, PDF p.6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf) |
| [[ISO New England\|ISO-NE]] internal monitor | 7,800 typical, 6,451 new | Yes | [2025 report, pp.104-107](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf) |
| US [[Combined-Cycle Gas Turbine\|combined-cycle]] fleet, tested at full load, 2025 | 7,535 | n/a | [EIA Table 8.2](https://www.eia.gov/electricity/annual/html/epa_08_02.html) |
| US gas turbines, same table | 10,975 | n/a | [EIA Table 8.2](https://www.eia.gov/electricity/annual/html/epa_08_02.html) |

## Why It Matters

- **It drives dispatch.** A gas unit earns its margin in the hours when its own net spread is positive. It stays off when the spread is negative for long enough that restarting costs less than running at a loss.
- **It is one of two income streams for a merchant gas plant.** The other is the [[Capacity Market|capacity market]]. Both feed [[Generator Net Revenue|net revenue]].
- **It moves with location.** In [[PJM Interconnection|PJM]], peak-hour spreads in H1 2026 rose 33% at [[PJM Western Hub]] to \$36.73/MWh and 55% in BGE to \$57.29, and fell 32% in [[Commonwealth Edison|ComEd]] to \$12.68 ([PJM IMM Q2 2026 §7, Table 7-1, PDF p.4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)).
- **It is volatile.** The standard deviation at Western Hub in the same half-year was \$110.0, three times the mean (Table 7-2). That is why a plant is worth more than its average spread: it can switch off when the spread is negative. The option view is in [[Spread Option]] and the [[Trading and Risk Management Field Guide]].

## Worked Example

All results below were computed in Python for this note.

**1. The published identity.** [[Energy Information Administration|EIA]]'s page dated December 23, 2026 shows Mid-Atlantic gas at \$1.22 and power at \$28.17 ([daily prices](https://www.eia.gov/todayinenergy/prices.php)). At 7.0: $28.17 - 7.0 \times 1.22 = \$19.63$, the spread on the page. All ten regional rows reproduce within \$0.03.

**2. The [[Heat Rate|heat rate]] can change the sign.** The Houston row shows gas at \$2.01 and power at \$14.50.

| Heat rate, [[Million British Thermal Units\|MMBtu]]/MWh | Fuel cost | Spread |
|---|---:|---:|
| 7.0 (EIA convention) | \$14.07 | +\$0.43 |
| 7.535 (tested US fleet average) | \$15.15 | −\$0.65 |

EIA prints \$0.40. The [[Implied Heat Rate|implied heat rate]] is $14.50/2.01 = 7.21$, so a unit better than 7.21 covered its fuel that day and the average [[Combined-Cycle Gas Turbine|combined cycle]] did not.

**3. Rebuilding a clean spread.** [[ISO New England|ISO-NE]]'s monitor reports for 2025 an on-peak day-ahead price of \$80.69, gas at \$6.27 and [[RGGI Allowance|RGGI allowances]] averaging \$22.38 per [[Short Ton|short ton]] ([2025 report, pp.104-107](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf)).

- Carbon per MMBtu: $0.0585 \times 22.38 = \$1.31$.
- Fuel plus carbon: $6.27 + 1.31 = \$7.58$/MMBtu.

| Heat rate, MMBtu/MWh | Clean spread, computed | Clean spread, published | Fuel-only spread |
|---|---:|---:|---:|
| 6.451 (new unit) | \$31.80 | \$31.79 | \$40.24 |
| 7.0 | \$27.64 | \$27.63 | \$36.80 |
| 7.8 (typical unit) | \$21.57 | \$21.57 | \$31.78 |
| 10.0 | \$4.90 | \$4.89 | \$17.99 |

The published spreads were not used to get the \$1.31, so the match is a real check. Carbon takes $7.8 \times 1.309 = \$10.21$ from the typical unit's \$31.78, about a third, and \$10.21/MWh is also the [[Regional Greenhouse Gas Initiative|RGGI]] cost the report states (pp.17, 103). Plants in Massachusetts pay a second state carbon cost of \$3.56/MWh (p.17), which the published clean spread leaves out.

**4. From hub spread to plant margin.** Illustrative: power \$40, hub gas \$3.00, a unit at 7.535, \$0.50 of [[Natural Gas Basis|gas basis]], \$2 of variable operating cost and the same \$1.31 of carbon.

| Step | Spread, USD/MWh |
|---|---:|
| Hub spread at the 7.0 convention | 19.00 |
| At the unit's own heat rate | 17.39 |
| With delivered gas | 13.63 |
| After variable operating cost | 11.63 |
| After carbon | 1.76 |

Nothing about the market changed between the first row and the last. Start-up costs, minimum run times and fixed costs are still to come. In one [[Midcontinent Independent System Operator|MISO]] test in this repository, start-up, no-load and minimum-run limits cut a day's margin by 57% ([[Trading and Risk Management Field Guide]]).

## What Practitioners Say

- **It is half of what a gas plant earns on.** [[Paul Segal]], CEO of [[LS Power]], says [[PJM Interconnection|PJM]] had "very low capacity prices" and "modest to low spark spreads" from 2022 through 2025, and that these two things drive a gas plant's gross margin ([[Energy Gang 2026-03-17 A power producer’s view of keeping the lights on. What does rising electricity (Transcript)#^t001421|Energy Gang 14:21]], [[Energy Gang 2026-03-17 A power producer’s view of keeping the lights on. What does rising electricity (Transcript)#^t001532|15:32]]). The monitor's 2025 figure for [[PJM Western Hub|Western Hub]], \$33.78 against \$25.18 in 2024, says the last of those years was already recovering ([PJM IMM 2025 SOM §7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf)).
- **Nobody builds on one price.** Segal adds that investors take a view on capacity, energy and spark spreads together, not on "one singular price point" ([[Energy Gang 2026-03-17 A power producer’s view of keeping the lights on. What does rising electricity (Transcript)#^t002211|Energy Gang 22:11]]).
- **The same spread is a barrier for [[Electrification|electrification]].** On industrial heat, [[Catalyst with Shayle Kann]]'s host calls the gap between electricity and gas prices the unit-economics challenge in North America, partly offset by a [[Heat Pump|heat pump]]'s efficiency ([[Catalyst with Shayle Kann 2025-06-19 The story of steam (Transcript)#^t002445|Catalyst with Shayle Kann 24:45]]). That use drops the [[Heat Rate|heat rate]], so it is a price ratio more than a plant margin.

## Where It Shows Up

- **[[Energy Information Administration|EIA]] daily prices page.** Ten regional pairs of hubs, such as [[Algonquin Citygate]] with Massachusetts Hub and [[Tetco M3]] with [[PJM Western Hub]], at 7,000 [[Heat Rate|Btu/kWh]] and day-ahead prices ([EIA](https://www.eia.gov/todayinenergy/prices.php)).
- **[[Monitoring Analytics|PJM market monitor]], section 7**, quarterly. Peak-hour averages and standard deviations for four zones or hubs, plus the dark and [[Quark Spread|quark]] versions. The gas points are named: Texas Eastern M3 for Western Hub, Chicago [[Citygate|City Gate]] for [[Commonwealth Edison|ComEd]] ([Q2 2026 §7, PDF pp.3-5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)).
- **[[ISO New England|ISO-NE]] internal monitor's annual report**, clean spreads at six heat rates.
- **As an [[Implied Heat Rate|implied heat rate]]** in the [[New York Independent System Operator|NYISO]], [[Southwest Power Pool|SPP]] and [[Electric Reliability Council of Texas|ERCOT]] monitors' reports.
- **In contracts.** A [[Tolling Agreement|toll]] hands the spread to the offtaker for a fixed fee, and a [[Spread Option|spread option]] pays it when positive.

## Common Misconceptions

- **"The spark spread is the plant's profit."** [[Energy Information Administration|EIA]] lists what its version leaves out: pipeline costs, fuel finance charges, operation and maintenance, taxes and fixed costs. Step 4 above shows how much that can be.
- **"7,000 [[Heat Rate|Btu/kWh]] is the average plant."** EIA chose it for a fairly new, efficient [[Combined-Cycle Gas Turbine|combined cycle]]. The tested 2025 fleet average is 7,535, and the figure at part load is worse.
- **"A wider spread means gas got cheaper."** [[Transmission Congestion|Congestion]], scarcity and [[Transmission Constraint Penalty Factor|penalty factors]] raise it from the power side. [[ISO New England|ISO-NE]]'s gas price doubled from 2024 to 2025 and the clean spread at 7.8 still rose, from \$13.19 to \$21.57.
- **"Published averages show the bad days."** EIA's page does not report negative spreads. An average of its series is biased upward.

## Source Conflicts and Limits

- **[[Energy Information Administration|EIA]] uses two heat rates.** Its daily page and its [PJM article of Dec 8, 2025](https://www.eia.gov/todayinenergy/detail.php?id=66785) use 7,000. Its [MISO article of May 20, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67705) uses 8,365. At \$3 gas the choice alone is worth \$4.10/MWh, so the two articles' spreads cannot be set side by side. For a real fleet I trust the tested 7,535 over either.
- **[[PJM Interconnection|PJM]]'s level depends on who averages.** EIA put PJM's spread at \$28 for January to November 2025. The monitor's 2025 averages run from \$20.22 in [[Public Service Enterprise Group|PSEG]] to \$44.52 in BGE. The monitor uses peak hours and named zones. EIA gives one regional figure and points to an earlier method article that I did not open.
- **Day-ahead or real-time in PJM's table is not stated.** It says "zonal hourly [[Locational Marginal Pricing|LMPs]]". A nearby figure uses real-time prices, so I read the table as real-time, unconfirmed.
- **[[ISO New England|ISO-NE]]'s 2025 spread is not on the same basis as 2024.** The 2025 price includes the new Forecast Energy Requirement price. On the LMP alone, \$75.67, every 2025 spread is \$5.02 lower, and the typical unit's is \$16.55. See [[Day-Ahead Market]].
- **"[[Implied Heat Rate|Implied heat rate]]" has at least three definitions.** With power at \$40, gas at \$3, \$3 of operating cost and \$0.78 of carbon: [[Electric Reliability Council of Texas|ERCOT]]'s monitor divides price by fuel and gets 13.3 ([2025 SOM, PDF pp.25-26](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)); [[Southwest Power Pool|SPP]]'s text takes operating cost out first, 12.3 ([2025 SOM, PDF pp.57-58](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)); NYISO's removes operating cost and adds carbon to fuel, 9.8 ([2025 SOM, PDF p.211](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)). SPP's own numeric example, \$24 over \$3 giving 8, leaves the operating cost in, against its text.
- **What a high implied heat rate means is disputed.** ERCOT's monitor reads it as a sign of a less competitive market, and also says [[Scarcity Pricing|shortage pricing]] distorts it. I read it as scarcity, [[Transmission Congestion|congestion]] or market power, which the ratio cannot tell apart.
- **Tons.** [[Regional Greenhouse Gas Initiative|RGGI]] allowances are priced per [[Short Ton|short ton]]. Using 0.05306 metric tons with that price understates carbon by 9%, or \$0.95/MWh at 7.8. The [[US Market Data Systems Field Guide]] records the same error corrected in an earlier note.
- **PJM's cost formulas.** Read literally, Manual 15 puts the maintenance and operating adders inside "Total Fuel Related Cost" (§2.2.3, PDF p.24) and then adds them again in the offer formula (§2.3.1, PDF p.26). I read this as loose drafting and count each once.
- **Not verified.** The gas and power prices behind EIA's page come from a commercial data provider and were not checked at source. No exchange contract specification for spark spreads or heat rates was opened. PJM's tables were read by text extraction, with the percentage changes recomputed as a check.

## Related

[[Heat Rate]] · [[Implied Heat Rate]] · [[Dark Spread]] · [[Quark Spread]] · [[Natural Gas Basis]] · [[Day-Ahead Market]] · [[Locational Marginal Pricing]] · [[Short-Run Marginal Cost]] · [[Inframarginal Rent]] · [[Generator Net Revenue]] · [[Capacity Market]] · [[Energy and Ancillary Services Offset]] · [[Peaker Net Margin]] · [[Tolling Agreement]] · [[Spread Option]] · [[Extrinsic Value]] · [[Regional Greenhouse Gas Initiative]] · [[Combined-Cycle Gas Turbine]] · [[Combustion Turbine]] · [[Trading and Risk Management Field Guide]]
