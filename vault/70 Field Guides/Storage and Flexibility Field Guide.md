---
type: guide
title: Storage and Flexibility Field Guide
aliases: []
pillars: [storage-flexibility]
tags: [pillar/storage-flexibility]
status: draft
created: 2026-11-01
updated: 2026-12-28
as_of: 2026-11-01
sources: []
---

## The Short Version

- A [[Battery Energy Storage System|grid battery]] buys low, loses about 15% of the energy, sells high and gets paid to stand ready. Stored energy, more than [[Installed Capacity Rating|nameplate]] MW, sets what it can sell, and its marginal cost is an expectation of later prices ([ERCOT IMM 2025 SOM, p.21](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).
- The US fleet reached **56.1 GW and 154.3 GWh** at the end of September 2026, an average of 2.75 hours. [[Electric Reliability Council of Texas|ERCOT]] and [[California Independent System Operator|CAISO]] hold 65% of the MW. [[PJM Interconnection|PJM]], the largest market, has 666 MW ([EIA-860M, Sept. 2026](https://www.eia.gov/electricity/data/eia860m/xls/september_generator2026.xlsx), my tabulation).
- Revenue fell as the fleet grew. ERCOT's benchmark went from **$193/kW-yr in 2023 to $24 annualized** in 2026 through August 16 ([Modo, 2026-10-19](https://modoenergy.com/research/en/ercot-bess-buildout-q3-2026)). CAISO merchant revenue went from $80/kW in 2023 to about $40 in 2025 and is on track for under $30 ([Modo, 2026-07-23](https://modoenergy.com/research/en/caiso-battery-storage-2026-things-to-watch); [Modo, 2026-09-23](https://modoenergy.com/research/en/caiso-offtake-resource-adequacy-swaps-tolls)).
- Thin products pay first and saturate first. A product with a fixed MW requirement fills up and its price collapses, while arbitrage erodes as spreads tighten. ERCOT batteries supplied 94% of [[Regulation Up and Regulation Down|Reg-Up]] in 2025 ([ERCOT IMM 2025 SOM, p.37](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).
- Who holds price risk defines each market. The owner holds it in ERCOT. The [[Load-Serving Entity|load-serving entity]] holds it in CAISO, where capacity contracts are 80% of battery revenue ([Modo, 2026-09-23](https://modoenergy.com/research/en/caiso-offtake-resource-adequacy-swaps-tolls)). Ratepayers hold it through contracts for difference in New York and Illinois.
- Discount PJM's [[Frequency Regulation|regulation]] revenue. [[Lost Opportunity Cost|Lost opportunity cost]] was 97% of the H1 2026 clearing price, and [[Fast-Start Pricing|fast-start pricing]] took that price from **$55.27 to $136.39** per [[Effective Megawatt|effective MW]]. The product is only 550 to 750 MW ([PJM IMM Q2 2026 §10, pp.733, 736](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)).
- A MW of battery is not a MW of capacity. PJM rates 4-hour storage at 59% for 2028/29 and 57% for 2029/30, so 100 MW sells 59 MW ([PJM class ratings, 2028/29](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/28-29-bra-elcc-class-ratings.pdf)).
- [[Demand Response|Demand response]] has a measurement problem that supply does not. In PJM's [[Winter Storm Fern]] dispatch on 2026-01-25, resources delivered **58.1%** of expected reductions on the monitor's baseline measure, and no penalty applied ([PJM IMM Q2 2026 §6, pp.488-489](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)).
- [[Virtual Power Plant|Virtual power plant]] GW are not firm MW. A 16.8 GW offer from three home-energy firms includes about 9 GW of HVAC on a one-hour basis ([Utility Dive, 2026-06-24](https://www.utilitydive.com/news/3-home-energy-providers-offer-168-gw-of-distributed-capacity-to-utilities/823676/)). [[FERC Order 2222|Order 2222]] dates from 2020, takes effect in PJM on 2028-02-02, and PJM's first eligible auction drew zero [[Distributed Energy Resource|DER]] offers ([§6, p.502](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf); [2028/29 BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)).
- [[Data Center|Data center]] money is the newest source. [[Google]] is paying [[Voltus]] for 1,170 MW of distributed capacity in PJM and funding a 300 MW, 30 GWh [[Form Energy]] battery in Minnesota ([Utility Dive, 2026-10-22](https://www.utilitydive.com/news/google-voltus-vpp-virtual-power-pjm/833717/); [Canary](https://www.canarymedia.com/articles/batteries/gigantic-form-energy-battery-google-minnesota)). "Flexible" covers [[Temporal Flexibility|workload shifting]], onsite supply and curtailment clauses, and those are different products.
- Policy moved twice. [[One Big Beautiful Bill Act|OBBBA]] (2025-07-04) kept the storage credit at full value for construction starts through 2033 and added foreign-sourcing limits. [[Executive Order 14421|EO 14421]] (2026-08-26) added an open-ended supply-chain risk that reaches equipment already installed ([26 USC 48E](https://www.law.cornell.edu/uscode/text/26/48E); [EO 14421](https://www.govinfo.gov/content/pkg/FR-2026-08-31/pdf/2026-17843.pdf)).
- The next eight weeks are dense: [[PJM Regulation Phase 2|PJM regulation Phase 2]] on December 1, ERCOT's [[Aggregate Distributed Energy Resource|ADER]] vote on December 7, PJM's auction on December 9 to 15 with results on December 22, [[US Department of Energy|DOE]]'s rules by December 24, and [[US Department of the Treasury|Treasury]]'s foreign-entity tables by December 31.

## How It Actually Works

Storage sells into the same three markets as a power plant: energy, [[Ancillary Service|ancillary services]] and capacity. Two things differ. Every MWh it sells was bought earlier at a loss, and every MW it promises must be backed by energy in the tank. Flexible demand runs the same logic from the load side, where the hard part is proving a reduction that no meter can see directly. Worked numbers below are my arithmetic, run in code, on the cited inputs.

### State of charge sets every limit

$$
E_{t+1} = E_t + \eta_c\,p^{c}_t\,\Delta t - \frac{p^{d}_t\,\Delta t}{\eta_d},\qquad 0 \le E_t \le \bar{E},\qquad 0 \le p^{c}_t,\ p^{d}_t \le \bar{P}
$$

`E` is stored energy in MWh, `p` is charge or discharge power in MW, delta t is the interval in hours, and the two etas are one-way efficiencies whose product is the [[Round-Trip Efficiency|round-trip efficiency]]. Duration is the energy limit divided by the power limit, in hours. This is the standard modeling form and not a tariff line.

[[Electric Reliability Council of Texas|ERCOT]]'s monitor lists what follows from it. Batteries are limited in duration by [[State of Charge|state of charge]] (SOC), are net loads because losses are real (it uses [[National Laboratory of the Rockies|NREL]]'s 85% round-trip efficiency), ramp almost instantly, and are driven by opportunity cost. ERCOT's dispatch optimizes one five-minute interval at a time, so owners must offer strategically to manage SOC. The monitor says that can create inefficiency and has urged a [[Multi-Interval Real-Time Market]] since its 2022 report ([ERCOT IMM 2025 SOM, p.21](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

A Turkish reader already knows this logic as water value. A battery's offer reflects the price it expects to get for the last MWh in the tank later, the same way a reservoir operator prices stored water. The difference is cycle time: hours rather than seasons.

### Four units and one spread

Most confusion in this pillar is about units. Modo quotes spreads in USD/MWh, USD/MW-day or USD/kW-month depending on the market ([Modo, 2026-10-14](https://modoenergy.com/research/en/caiso-bess-revenues-september-2026-battery-storage-report)), and warns that realized spreads in USD/MW-day and forecasts in USD/MW-year "should not be blended" ([Modo, 2026-08-04](https://modoenergy.com/research/en/pjm-battery-storage-2026-things-to-watch)). I convert everything to USD/kW-month.

| Quoted as | Convert to USD/kW-month | Example |
|---|---|---|
| USD/kW-yr | Divide by 12 | $24/kW-yr = $2.00 |
| USD/MW-yr | Divide by 12,000 | $69,989/MW-yr = $5.83 |
| USD/MW-day, annual | Multiply by 365, divide by 12,000 | $442/MW-day = $13.44 |
| USD/MW-day, one month | Multiply by days in the month, divide by 1,000 | $495/MW-day over 30 days = $14.85 |
| USD per MW per hour, reserve product | Multiply by 730, divide by 1,000, and only if cleared every hour | $136.40 = $99.6 |

The [[Top-Bottom Spread|top-bottom spread]] is the market's shorthand for arbitrage value:

$$
\mathrm{TB}x_d = \sum_{h \in \mathrm{top}\,x} P_{d,h} \;-\; \sum_{h \in \mathrm{bottom}\,x} P_{d,h}
$$

`P` is the hourly price in USD/MWh on day d, and x is the number of hours, so TB4 uses the four highest and four lowest hours of the day. The sum is USD per MW-day. Divide by x for the average spread in USD/MWh. [[PJM Interconnection|PJM]]'s September 2026 real-time TB4 of $897/MW-day ([Modo, 2026-10-07](https://modoenergy.com/research/en/pjm-bess-september-2026-benchmark)) is an average spread of $224/MWh, or about $27/kW-month with [[Perfect Foresight|perfect foresight]] and no losses. Modeled 4-hour batteries earned $14 to $20/kW-month that month excluding capacity, and that includes [[Frequency Regulation|regulation]].

### One arbitrage cycle

$$
\pi = P^{d} - \frac{P^{c}}{\eta} - c^{\mathrm{deg}}
$$

`pi` is margin per MWh sold, `P` the discharge and charge prices in USD/MWh, eta the round-trip efficiency, and `c` a degradation cost in USD/MWh that I leave at zero because I found no current sourced figure. Each MWh sold takes 1/0.85 = 1.176 MWh of purchases.

| Charge price | Sell price | Headline spread | Cost of charging per MWh sold | Margin at 85% |
|---:|---:|---:|---:|---:|
| $20 | $100 | $80 | $23.53 | $76.47 |
| $40 | $100 | $60 | $47.06 | $52.94 |
| $60 | $100 | $40 | $70.59 | $29.41 |

The loss term grows with the off-peak price, so a high-priced market loses more to efficiency than the headline shows. At $76.47/MWh, a 100 MW, 200 MWh battery that sells 200 MWh a day for 30 days makes $458,824, or $4.59/kW-month.

Realized money runs far below that. ERCOT revenue of about $2.0/kW-month in 2026 sits against a TB2 of $3.7/kW-month recorded so far this year ([Modo, 2026-10-21](https://modoenergy.com/research/en/ercot-market-outlook-q3-2026-bess-revenue-demand-generation-capacity-prices-october)), a ratio of about 54%. The two figures use different samples, so treat that as indicative. The realized version of this calculation appears in Modo's monthly benchmarks and in the [[Generator Net Revenue|net revenue]] tables of the monitors' annual reports.

### What a battery has to earn

$$
\mathrm{[[Capital Recovery Factor|CRF]]}(r,n) = \frac{r}{1-(1+r)^{-n}},\qquad R^{\mathrm{req}} = \frac{K\,(1-\tau)\,\mathrm{CRF}(r,n)}{12}
$$

`K` is capex in USD/kW, tau the [[Investment Tax Credit|investment tax credit]] as a fraction, `r` the discount rate, `n` the life in years, and `R` the [[Revenue Requirement|required revenue]] in USD/kW-month. Take a 100 MW, 200 MWh ERCOT project. Modo's 2026 survey of more than 100 participants in 20 markets gives a global two-hour median of $325/kWh, and puts the US 15% above the global two-hour average because of import tariffs on containerized units and subsidy effects ([Modo, 2026-09-09](https://modoenergy.com/research/en/global-battery-capex-september-2026-research)). That gives $373.75/kWh, $747.50/kW, or $74.75M. A 30% credit, assuming the project clears the foreign-entity test, leaves $52.3M. At a 9.1% after-tax cost of capital over 20 years, CRF is 0.1103, so the project needs **$57.7/kW-yr or $4.81/kW-month** before O&M, [[Battery Augmentation|augmentation]], insurance and tax, none of which I could source to a current figure.

| Case | Capex, USD/kW | 9.1%, 20 yr | 7.7%, 20 yr | 9.1%, 15 yr |
|---|---:|---:|---:|---:|
| 2-hour, Modo global $/kW median | 660 | 4.25 | 3.83 | 4.80 |
| 2-hour, $325/kWh plus 15% | 748 | 4.81 | 4.34 | 5.44 |
| 4-hour, $201/kWh plus 15% | 925 | 5.95 | 5.37 | 6.73 |
| 4-hour, NYISO monitor low | 1,700 | 10.94 | 9.88 | 12.38 |
| 4-hour, NYISO monitor high | 2,420 | 15.57 | 14.06 | 17.62 |

Figures are USD/kW-month after a 30% credit. The 9.1% and 20-year inputs are the merchant assumptions my research notes attribute to NYISO's monitor; I could not reopen that report, so read them as my assumptions. 7.7% is [Lazard's reference after-tax WACC](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf). The bottom rows use the NYISO monitor's $1,700 to $2,420/kW for four-hour batteries in 2025 ([NYISO MMU 2025 SOM, App.](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)), which is two to three times the survey-implied figure. US cost benchmarks are that wide. Modo's capex sensitivity is that a 10% overrun costs about 2 points of [[Unlevered Internal Rate of Return|unlevered IRR]] ([Modo, 2026-09-09](https://modoenergy.com/research/en/global-battery-capex-september-2026-research)).

Against that $57.7/kW-yr, ERCOT's $24 covers 42%, 2025's $28 covers 49%, 2024's $56 covers 97%, and 2023's $193 covers 334%. That is why Modo says bankable ERCOT projects increasingly need offtake or [[Tolling Agreement|tolling]] support ([Modo, 2026-07-14](https://modoenergy.com/research/en/ercot-battery-storage-2026-things-to-watch)). I use **$4 to $6/kW-month before O&M** as a hurdle throughout, and about twice that for New York.

### Why thin products pay first and saturate first

A reserve product has a fixed MW requirement. Once batteries can fill it, the marginal offer falls toward the opportunity cost of holding capacity back, and more MW earn nothing extra. [[Energy Arbitrage|Energy arbitrage]] has no such ceiling, so it erodes through spreads instead. The structural prediction is a cliff in ancillary revenue and a slope in energy revenue.

ERCOT ran the experiment. [[ERCOT Contingency Reserve Service|ECRS]] arrived in June 2023 and caused what the monitor calls "artificial scarcity", which produced the spike behind 2023's revenue ([IMM, pp.22, 38](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). By 2025 batteries supplied 94% of [[Regulation Up and Regulation Down|Reg-Up]], 86% of Reg-Down, 51% of [[Responsive Reserve Service|RRS]], 42% of ECRS and 24% of [[Non-Spinning Reserve Service|NSRS]] ([IMM, p.37](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)), and the cost of ancillary services to load fell 60% to $0.39/MWh ([IMM, p.25](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). Batteries still earn most of their money from arbitrage, and [[Real-Time Co-Optimization|RTC+B]] "reworked the mechanics for only a small, ancillary slice of revenue" ([Modo, 2026-07-14](https://modoenergy.com/research/en/ercot-battery-storage-2026-things-to-watch)). Duration shows the same thing: over the trailing year two-hour systems earned about $24,400/MW in energy against $11,600 for one-hour systems, and they out-earned one-hour systems in every month for two years, by 15% to 81% ([same](https://modoenergy.com/research/en/ercot-battery-storage-2026-things-to-watch)).

### ERCOT after RTC+B

Since 2025-12-05 ancillary services are bought in real time as well as day ahead, day-ahead awards are financial rather than physical, and [[Virtual Ancillary Position|virtual ancillary]] positions have been allowed since 2025-12-06 ([IMM, pp.38, A-4](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). Ancillary Service Demand Curves replaced the [[Operating Reserve Demand Curve|ORDC]] adder the same day ([IMM, p.125](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). ERCOT replaced the two-resource "combo" model with a single resource carrying positive or negative output, and it now counts charging as negative generation, so load data before and after the change do not compare cleanly ([Yes Energy, 2026-07-23](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb)).

| Product | Deploys in | SOC rule | Note |
|---|---|---|---|
| Regulation Up and Down | Four-second LFC [[Signal Energy\|signal]] | Duration not confirmed here | Monitor's table did not extract cleanly |
| RRS | 10 minutes | Duration not confirmed here | Includes [[Fast Frequency Response\|FFR]] within 30 cycles, capped at 450 MW |
| ECRS | 10 minutes | One hour, down from two | Changed with RTC |
| NSRS ([[Non-Synchronized Reserve\|Non-Spin]]) | 30 minutes | Four hours | Monitor wants one hour |

Sources: [IMM, pp.38, 41-42, A-3](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). The dispatch engine now enforces SOC across energy and ancillary awards, so the duration rule is a hard quantity limit:

$$
q^{\mathrm{AS}}_{i} \le \frac{E_{i}}{D^{\mathrm{AS}}}
$$

`q` is the ancillary award in MW, `E` the energy reserved in MWh, and `D` the product's duration in hours. A 100 MW, 200 MWh battery can hold 100 MW of ECRS on 100 MWh and keep the other 100 MWh for energy. It can hold only 50 MW of NSRS, using the whole tank. ERCOT's fleet averages 1.65 hours, so the four-hour rule excludes most of each battery's power. The monitor says this inflates NSRS prices and, in scarcity, pushes batteries to sell energy and deplete SOC ([IMM, pp.41-42](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

### PJM regulation, line by line

From 2025-10-01 to 2026-11-30 PJM ran one regulation signal and one price, jointly optimized with [[Synchronized Reserve|synchronized reserve]] and energy. Since 2026-12-01 RegUp and RegDn are separate products, each with its own price ([M11 Rev. 138, §3, effective 2026-12-01](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)). The formulas and H1 2026 figures below describe the single-price design (corrected 2026-12-28). Demand was 550 MW in non-ramp hours, 650 MW in shoulder hours and 750 MW in ramp hours ([PJM IMM Q2 2026 §10, pp.665, 719-720](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)). Offers have a capability and a performance part, and PJM adds each unit's [[Lost Opportunity Cost|lost opportunity cost]] (LOC). The price comes from the highest total, and the settlement split comes from the highest performance offer among cleared units:

$$
\mathrm{RMCP}_t = \max_{i}\left(o^{\mathrm{cap}}_{i,t} + o^{\mathrm{perf}}_{i,t} + \mathrm{LOC}_{i,t}\right),\quad \mathrm{[[Regulation Market Performance Clearing Price|RMPCP]]}_t = \max_{i}\, o^{\mathrm{perf}}_{i,t},\quad \mathrm{[[Regulation Market Capability Clearing Price|RMCCP]]}_t = \mathrm{RMCP}_t - \mathrm{RMPCP}_t
$$

All three are in USD per [[Effective Megawatt|effective MW]] ([§10, pp.721, 736](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)). Each five-minute interval then settles as:

$$
C^{\mathrm{cap}}_{i,t} = \frac{Q_{i,t}\,S_{i,t}\,\mathrm{RMCCP}_t}{12},\qquad C^{\mathrm{mil}}_{i,t} = \frac{Q_{i,t}\,S_{i,t}\,\left(M_{i,t}/\bar{M}_{i}\right)\,\mathrm{RMPCP}_t}{12}
$$

`Q` is regulation MW and `S` the [[Regulation Performance Score|actual performance score]] from 0 to 1, with no credit at all below 0.25. `Q` times `S` is effective MW. `M` is actual mileage and M-bar historic mileage, which PJM's deck calls daily historic mileage and the monitor calls a 30-day average. PJM's deck labels the performance price RMMCP. The 12 converts an hourly price to a five-minute interval ([PJM MSS deck, updated 2026-10-28](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/mss/2026/20260810/20260810-regulation-phase-2-settlement-impacts.pdf)). Load pays pro rata to real-time load, with bilateral adjustments.

Worked hour: 10 MW at a score of 0.9, [[Regulation Mileage|mileage ratio]] 1, and the H1 2026 averages of $136.01 capability and $0.38 performance ([§10, p.737](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)). Capability pays $1,224.09 and mileage pays $3.42. Mileage barely registers. The result appears in the monitor's Table 10-50 and in the Regulation Market Credits report in MSRS.

The figure to absorb is what sits inside that capability price. **LOC was 97.0% of the H1 2026 clearing price** ([§10, p.736](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)). [[Fast-Start Pricing|Fast-start pricing]] raised the average from $55.27 on dispatch pricing to $136.39, which added $236.6 million in credits ([§10, p.733](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)). Applying that $81.11 evenly to batteries' 745,738 effective MW-hours gives about $60.5M of their $101.0M, or 60%. PJM's settlement rules set opportunity cost to zero for regulation-only resources ([PJM MSS deck](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/mss/2026/20260810/20260810-regulation-phase-2-settlement-impacts.pdf)), so a battery registered that way forgoes nothing and still collects a price set by another unit's forgone [[Inframarginal Rent|energy margin]], computed through an energy-market pricing rule. That is a very different thing from being paid for precision.

The sizing check is just as sobering:

| Measure of PJM battery regulation revenue | USD/kW-month | Basis |
|---|---:|---|
| Ceiling, cleared every hour at a score of 1.0 | 99.6 | $136.40 × 730 hours |
| Modo fleet revenue, all streams, after the redesign | about 62 | [Modo, 2026-08-04](https://modoenergy.com/research/en/pjm-battery-storage-2026-things-to-watch); implies about 272 MW if applied to the $101.0M |
| H1 2026 credits over Modo's 596 MW fleet | 28.3 | $101.0M over six months |
| Same credits over [[Energy Information Administration\|EIA]]'s 666 MW | 25.3 | Same |
| Modeled 100 MW, 4-hour battery, Sept. 2026 | 5.38 to 5.92 | [Modo, 2026-10-07](https://modoenergy.com/research/en/pjm-bess-september-2026-benchmark); halved as dispatch preferred energy |

Batteries delivered an average of 172 effective MW over 4,344 hours ([§10, p.731](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)), and 59.3% of regulation MW was self-scheduled ([§10, p.733](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)). This product cannot absorb the gigawatts states want built.

Phase 2 went live on 2026-12-01. [[Federal Energy Regulatory Commission|FERC]] approved that date after a slip from October 1. It splits the market into RegUp and RegDn, each with its own requirement, offer, performance score, price and settlement; requirements may be asymmetric, offer MW move to 30-minute granularity, and only one product deploys at a time ([PJM MSS deck](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/mss/2026/20260810/20260810-regulation-phase-2-settlement-impacts.pdf); [PJM Tech Change Forum, Aug. 2026](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20260824-web/item-08---tech-change-forum-report.pdf)).

### Capacity is price times accreditation

$$
R^{\mathrm{cap}} = \alpha \times P^{\mathrm{cap}} \times 365
$$

`R` is annual revenue per MW of [[Installed Capacity Rating|nameplate]] in USD/MW-yr, alpha the accreditation factor, and `P` the capacity price in USD per MW of [[Unforced Capacity|unforced capacity]] per day.

| PJM class | 2028/29 rating | At $325.00, USD/MW-yr | 2029/30 rating | At the $337.83 cap, USD/MW-yr |
|---|---:|---:|---:|---:|
| 4-hour storage | 59% | 69,989 | 57% | 70,286 |
| 6-hour storage | 68% | 80,665 | 66% | 81,383 |
| 8-hour storage | 71% | 84,224 | 69% | 85,082 |
| 10-hour storage | 78% | 92,528 | 76% | 93,714 |
| [[Demand Resource\|Demand resource]] | 91% | 107,949 | 90% | 110,977 |

Sources: [2028/29 ratings](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/28-29-bra-elcc-class-ratings.pdf), [2029/30 ratings](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-bra-elcc-class-ratings.pdf). The first dollar column reproduces Modo's $69,989 ([Modo, 2026-08-04](https://modoenergy.com/research/en/pjm-battery-storage-2026-things-to-watch)) and equals $5.83/kW-month, which by itself nearly reaches my 4-hour hurdle at survey capex. The 2029/30 column is a ceiling because that auction has not run. The cap is $256.75/MW-day of installed capacity in both years, so the higher UCAP headline reflects a lower reference rating and adds almost nothing for a battery ([2028/29 BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf); [2029/30 parameters](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf)).

The table also prices duration. Going from 4 to 8 hours adds 12 rating points, worth $14.2/kW-yr at the cap. At Modo's $201/kWh, four extra hours cost about $804/kW, a 1.8% yield against a capital recovery rate near 11%. Even at half that cost the yield is 3.5%. PJM's capacity price alone does not buy longer duration.

NYISO uses [[Capacity Accreditation]] Factors. For 2025/26 they are 78.5% in New York City and 87.1% on Long Island for 4-hour storage, and 64.9% and 52.7% for 2-hour ([NYISO MMU 2025 SOM, App.](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)). Against September 2026 capacity prices of $12.39 and $10.13/kW-month ([Modo, 2026-10-07](https://modoenergy.com/research/en/nyiso-bess-september-2026-reference-price)), a 4-hour battery earns about $9.73 in the city and $8.82 on the island, mixing one capability year's factors with another's price. [[Midcontinent Independent System Operator|MISO]] plans [[Marginal Capacity Accreditation|marginal accreditation]] from 2028/29 ([MISO IMM 2025 SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)), and [[ISO New England|ISO-NE]]'s monitor warns battery values are likely to change under its own marginal approach ([ISO-NE AMR](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf)).

[[California Independent System Operator|CAISO]] has no [[Capacity Market|capacity auction]]. Load-serving entities must secure capacity for peak plus a [[Planning Reserve Margin|reserve margin]], and resources sign bilateral [[Resource Adequacy]] (RA) contracts with a [[Must-Offer Obligation|must-offer obligation]] for a fixed monthly payment ([Modo, 2026-07-23](https://modoenergy.com/research/en/caiso-battery-storage-2026-things-to-watch)). Requirements are system (18% planning reserve margin), local and flexible ([AB 2369 analysis](https://autl.assembly.ca.gov/system/files/2026-04/ab-2369-rogers.pdf)). [[Slice of Day|Slice-of-Day]] replaces a single monthly peak target with a 24-hour obligation and makes storage account for its charging need. Four hours is the default because RA measures capacity over four consecutive hours, and shorter systems must derate ([Modo, 2026-07-23](https://modoenergy.com/research/en/caiso-battery-storage-2026-things-to-watch)). Add $11.4/kW-month of capacity to $2.50 of merchant revenue and capacity is 82% of the total, consistent with Modo's 80%.

### Contracts move the risk

| Structure | Owner's payoff per kW-month | Market risk sits with |
|---|---|---|
| Merchant with optimizer | Market revenue less a fee | Owner |
| [[Revenue Share Agreement\|Revenue share]] | A share of market revenue, no floor | Both |
| [[Floor and Revenue Share\|Floor plus share]] | A floor plus a share of the upside | Offtaker below the floor, both above it |
| [[Virtual Toll\|Virtual toll]] | Fixed fee. Owner operates, offtaker takes market risk through a swap | Offtaker |
| [[Physical Toll\|Physical toll]] | Fixed fee. Offtaker schedules, bids and controls the asset | Offtaker |
| [[Bilateral Capacity Contract\|RA contract]] | Fixed monthly payment, with merchant revenue on top | [[Load-Serving Entity\|LSE]] for capacity, owner for merchant |

Source: [Modo tolling explainer](https://modoenergy.com/research/en/battery-bess-offtake-tolling-agreements-route-market-contracts-ercot-explainer-part-one). In symbols, with `R` market revenue, `F` the fixed amount and `s` the owner's share:

$$
\Pi^{\mathrm{merchant}} = R,\qquad \Pi^{\mathrm{toll}} = F,\qquad \Pi^{\mathrm{floor}} = F + s\,\max(R-F,\,0),\qquad \Pi^{\mathrm{share}} = s\,R
$$

| Market revenue | Merchant | Toll at $5 | Floor $4 plus 30% of upside | 70% share |
|---:|---:|---:|---:|---:|
| $2 | 2.00 | 5.00 | 4.00 | 1.40 |
| $5 | 5.00 | 5.00 | 4.30 | 3.50 |
| $12 | 12.00 | 5.00 | 6.40 | 8.40 |

The contract numbers are hypothetical, because ERCOT toll terms are "largely unknown" and Modo's case-study numbers are paywalled. Toll pricing turns on price, tenor, and cycling, maintenance and availability terms, and shorter tolls usually price lower in a weak market ([Modo Part 2](https://modoenergy.com/research/en/pricing-tolling-agreements-guide-ercot-part-two-futures-revenue-forecast-irr)). Ten ERCOT tolls covering 1.6 GW had been announced by September 2025. Modo's forecast now handles Day-Ahead TBx swaps, tolls, revenue shares and cap-and-floor structures ([Modo, 2026-09-11](https://modoenergy.com/research/en/whats-new-ercot-forecast-offtake-revenue-contracts)), which tells you what actually trades.

Under [[Extended Day-Ahead Market|EDAM]], pricing at generator nodes lets a California battery write capacity swaps and tolls against its own [[Settlement Point|settlement point]] and reach more than 50 LSEs ([Modo, 2026-07-23](https://modoenergy.com/research/en/caiso-battery-storage-2026-things-to-watch)). Lenders read these contracts through the low end of the distribution. Since the start of 2024, standalone CAISO batteries averaged $193/MW-day of merchant revenue against $157 for co-located, with a higher standard deviation ($245 against $200), and lenders tend to care more about how often revenue is low than about the mean ([Modo, 2025-12-17](https://modoenergy.com/research/en/caiso-battery-colocation-standalone-revenues-financing-offtake-ferc-eqr)).

### The index storage credit

An [[Index Storage Credit]] (ISC) is a [[Contract for Differences|two-way contract for difference]]. The project bids a strike and settles daily against a [[Reference Price|reference price]] that estimates what a model battery could earn ([Modo, 2026-10-28](https://modoenergy.com/research/en/pjm-miso-isc-indexed-storage-credit-results-new-york-comparison)):

$$
\mathrm{ISC}_d = K - \left(\eta\,\mathrm{TB4}_d + \alpha\,P^{\mathrm{cap}}_d\right)
$$

`K` is the strike in USD/MW-day, eta a fixed 85% in Illinois, `TB4` the host zone's day-ahead spread in USD/MW-day, alpha the project's own accreditation, updated every May, and `P` the capacity price: PJM's auction price in [[Commonwealth Edison|ComEd]], MISO's seasonal auction price in [[Ameren Illinois|Ameren]]. A positive result is paid to the project, and a negative one is paid back.

Illinois's $442/MW-day average strike equals $13.44/kW-month, more than double my 4-hour hurdle. In ComEd, capacity at 0.59 × $325 is $191.75. With a stylized TB4 of $345, the energy leg is $293.25, the reference is $485.00, and the project pays back **$43/MW-day**. The TB4 is my illustration; real settlement uses each day's zonal spread. The actual evidence runs the same way: an Ameren project at the average strike would have paid back every day from June to August 2025, yet netted +$27,400/MW over the 12 months to May 2026, about $75/MW-day ([Modo, 2026-10-28](https://modoenergy.com/research/en/pjm-miso-isc-indexed-storage-credit-results-new-york-comparison)). Ratepayers hold a position that is short the market: they pay in low-price years and collect in high-price ones.

The risk that remains with the owner is basis and availability. In New York, settlement is zonal while revenue is nodal, so site selection is the alpha ([Canary, 2026-09-28](https://www.canarymedia.com/articles/batteries/new-york-torage-contracts-big-battery)). In Illinois, paybacks are uncapped, and a forced outage cuts what a project is paid but not what it owes ([Modo](https://modoenergy.com/research/en/pjm-miso-isc-indexed-storage-credit-results-new-york-comparison)).

### Demand response and the baseline problem

A generator's output is metered. A load reduction is the gap between a meter and an estimate of what would have happened. Every [[Demand Response|demand response]] dispute starts there.

PJM's forms are capacity-market emergency and pre-emergency response, economic response, reserves and regulation. [[FERC Order 745|Order 745]] requires [[Regional Transmission Organization|RTOs]] to pay the [[Locational Marginal Pricing|LMP]] when a demand resource can substitute for generation and dispatch passes the [[Net Benefits Test|net benefits test]] ([Order 745](https://www.govinfo.gov/content/pkg/FR-2011-03-24/html/2011-6490.htm)). PJM's monitor would pay less:

$$
\mathrm{Pay}^{\mathrm{745}}_t = \mathrm{LMP}_t\,Q_t,\qquad \mathrm{Pay}^{\mathrm{[[Independent Market Monitor|IMM]]}}_t = \left(\mathrm{LMP}_t - G\right)Q_t
$$

`Q` is the reduction in MWh and `G` the generation component of the retail rate in USD/MWh. The monitor argues the net benefits test exists only because paying full LMP is illogical ([§6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)). In PJM, emergency and economic energy payments are [[Uplift|uplift]], not covered by LMP revenue. Economic payments fall on real-time exports and on loads in zones where the test was met ([§6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)).

Capacity DR is measured by [[Firm Service Level]] (FSL) or [[Guaranteed Load Drop]]. FSL registrations are 99.77% of nominated MW ([§6, Table 6-14](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)). The two performance metrics differ in one symbol:

$$
\mathrm{Perf}^{\mathrm{PJM}} = \frac{\mathrm{PLC} - L}{\mathrm{PLC} - \mathrm{FSL}},\qquad \mathrm{Perf}^{\mathrm{IMM}} = \frac{\mathrm{[[Customer Baseline|CBL]]} - L}{\mathrm{CBL} - \mathrm{FSL}}
$$

All terms are in MW. `PLC` is [[Peak Load Contribution|peak load contribution]], the customer's share of the [[Coincident Peak|coincident peak]]. `L` is metered load during the event, `FSL` the level it must reduce to, and `CBL` the customer baseline, an estimate of load absent the event ([§6, pp.488-489](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)).

Take a site with PLC 10, FSL 4, a winter baseline of 6 and event load of 4.5 MW. PJM's measure gives 91.7%. The monitor's gives 75.0%, because the site cut 1.5 MW of an expected 2 MW. PJM credits it with 5.5 MW, most of which was never there to cut that day. The result appears in the monitor's Table 6-26. On 2026-01-25 its metric gave 1,538 of 2,649 expected MWh, or 58.1%, with no penalty because no [[Performance Assessment Interval]] was declared. That was one event in three zones (BGE, DOM and PEPCO), on the monitor's own metric, using pre-emergency resources only.

MISO and ERCOT differ. Almost 95% of MISO's demand response is Load Modifying Resources, reachable only after an emergency declaration ([MISO IMM 2025 SOM, p.xvi](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). In ERCOT at end-2025, 505 non-controllable load resources held 10,550 MW and provided an average of 1,480 MW of RRS, deployed by under-frequency relay. Controllable Load Resources averaged only 240 MW, all crypto. Crypto [[Peak Demand|peak demand]] reached 4,600 MW and many mines moved to [[Emergency Response Service]], where they are 64% of volume ([IMM, pp.14, 37](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

### Four coincident peak

ERCOT allocates transmission cost on each customer's demand in the highest 15-minute interval of each month from June to September:

$$
C_i = T \times \frac{\bar{L}^{\mathrm{[[Four Coincident Peak|4CP]]}}_{i}}{\sum_j \bar{L}^{\mathrm{4CP}}_{j}}
$$

`C` is customer i's annual charge in USD, `T` the total allocated in USD, and L-bar the customer's average MW across the four intervals. The monitor puts the cost at $8 to $9/MWh in inflation-adjusted terms. ERCOT estimates load fell about 1,500 MW in the August 2025 interval, and the monitor says this can weaken [[Scarcity Pricing|scarcity pricing]] ([IMM, p.31](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

A rough conversion, using $8.50/MWh and an assumed 60% [[Load Factor|system load factor]], gives about $45/kW-yr avoided for a customer that hits all four intervals. That is nearly twice ERCOT's 2026 [[Merchant Storage|merchant battery]] benchmark. The load factor is my assumption, but the ranking explains why Texas co-ops are using home batteries to cut peak and transmission charges: [[Base Power]] runs CoServ (100 MW) and GVEC (50 MW) programs outside the [[Aggregate Distributed Energy Resource|ADER pilot]] for that purpose ([Modo, 2026-10-29](https://modoenergy.com/research/en/ercot-ader-pilot-home-batteries-2026)).

### Aggregations and virtual power plants

[[FERC Order 841|Order 841]] requires each RTO to give storage a participation model covering every service it can technically provide, with a minimum size no higher than 100 kW, and to sell it charging energy at the wholesale LMP when it resells that energy to the market ([Order 841](https://www.govinfo.gov/content/pkg/FR-2018-03-06/html/2018-03708.htm)). [[FERC Order 2222|Order 2222]], issued 2020-09-17, does the same for aggregations of distributed resources, again with a 100 kW maximum on the minimum size ([Order 2222](https://www.govinfo.gov/content/pkg/FR-2020-10-21/html/2020-20973.htm)). Orders 2222-A and 2222-B followed in 2021 ([ISO-NE](https://www.iso-ne.com/committees/key-projects/order-no-2222-key-project/)). Implementation is years behind the headline; the State of Play table has the dates.

A [[Virtual Power Plant|virtual power plant]] is a network of homes and businesses whose consumption or batteries are software-controlled and paid to respond ([Canary, 2026-10-22](https://www.canarymedia.com/articles/virtual-power-plants/google-plans-big-virtual-power-plant-in-energy-strapped-pjm-grid)). ERCOT's ADER pilot shows the mechanics best. An ADER registers as an Aggregate [[Load Resource]], settles at the load zone price and treats exports as negative load. Its capability is "Demand response capability plus injection capability", so a fleet with 50 MW each way registers 100 MW. Base Power bids a two-step curve: $5,000/MWh up to a breakpoint and -$250/MWh above it. [[Security-Constrained Economic Dispatch|SCED]] then dispatches exactly at the breakpoint, which makes Base Power a price taker for the net position it wants ([Modo, 2026-10-29](https://modoenergy.com/research/en/ercot-ader-pilot-home-batteries-2026)).

So 341.2 MW qualified means about 171 MW of discharge. From February to July 2026 ADERs earned 40% of grid-scale revenue per MW of discharge capability, mostly because of participation limits and because the batteries serve their own retail customers first ([same](https://modoenergy.com/research/en/ercot-ader-pilot-home-batteries-2026)). Phase 4 would add an [[Aggregate Distributed Energy Storage Resource]], dispatched by node with SOC telemetry and no ERCOT-wide cap, while still settling at the zone and staying out of ancillary services.

### Flexible data centers

The word covers several products. [[Electric Power Research Institute|EPRI]]'s FlexMosaic defines five classes: A for infrequent extreme stress, B for daily or weekly peaks, C for long energy shortages, D for sudden supply or demand swings, and E for frequency. Its three pillars are workload management, plant energy use and backup power ([Utility Dive, 2026-06-26](https://www.utilitydive.com/news/data-centers-flexibility-utilities-speed-to-power/822588/)). Curtailment can cut grid draw while computing continues, if a site has the equipment and agreements, and customer deadlines decide what can be delayed ([Modo, 2026-09-28](https://modoenergy.com/research/en/us-data-center-curtailment-reliability)).

Texas has written this into law. [[Texas Senate Bill 6|SB 6]] sets a 75 MW threshold unless the [[Public Utility Commission of Texas|PUCT]] goes lower. Loads interconnected after 2025-12-31 need a protocol allowing curtailment during [[Firm Load Shed|firm load shed]]. ERCOT may direct [[Large Load|large loads]] with on-site backup to deploy it or curtail during an energy emergency. A separate competitive service for loads of at least 75 MW must give at least 24 hours' notice ([SB 6](https://capitol.texas.gov/tlodocs/89R/billtext/html/SB00006F.htm)).

A battery can do the flexing for the [[Data Center|data center]]. [[ON.Energy]]'s "[[AI UPS]]" sits between grid and campus so that "the grid sees a battery that's always charging, and the load sees a battery that's always outputting perfect quality power", and it holds a 5 GW order from [[Crusoe]] ([Canary, 2026-10-15](https://www.canarymedia.com/articles/data-centers/on-energy-ups-battery-grid-interruption)). [[BloombergNEF|BNEF]] puts on-site data center storage at 4.9 GW and 7.4 GWh in 2026, up from 500 MW and 1.4 GWh in 2025 ([Utility Dive, 2026-10-27](https://www.utilitydive.com/news/bnef-ups-us-energy-storage-deployment-forecast-by-30/872870/)).

### Long-duration storage

"Long duration" names a service, not a chemistry. [[Rev Renewables]] turned [[Tumbleweed Energy Storage Start|Tumbleweed]] (125 MW, Kern County) from four to eight hours by doubling the lithium "battery boxes", and the developer calls the differences "pretty trivial" ([Canary, 2026-06-08](https://www.canarymedia.com/articles/long-duration-energy-storage/pioneering-grid-battery-california)). Few regions have market structures for it. California used a [[California Public Utilities Commission|CPUC]] mandate of 1 GW of 8-plus-hour storage ([Canary, 2026-01-08](https://www.canarymedia.com/articles/long-duration-energy-storage/novel-energy-storage-project-california)). The capacity table above shows why: accreditation rises too slowly with hours to pay for the extra energy, so someone outside the market has to carry it. At [[Pine Island Battery Deal|Pine Island]] that someone is [[Google]].

### Mapping from the Turkish market

Turkey has no [[Hub-to-Node Basis|nodal basis]], so a PTF-based TB4 carries no location risk, and its ancillary payments have no opportunity-cost term. The rules below come from the Official Gazette texts cited in this repo's Turkish calculation notes, and the "what differs" column is my comparison.

| Turkey | Closest US equivalent | What differs |
|---|---|---|
| PFK and SFK capacity, paid at PKB and SKB | PJM regulation, ERCOT Reg-Up and Reg-Down | Turkey pays the highest accepted bid, with no opportunity-cost term, mileage or path into PTF and SMF, and charges 25% for non-delivery ([RG 30252](https://www.resmigazete.gov.tr/eskiler/2017/11/20171126-8.htm)). PJM's price was 97% LOC in H1 2026 |
| KS participation factor | PJM performance score | KS is 0 or 1. PJM's score runs from 0 to 1 with a cut-off at 0.25 |
| SFK imbalance refund, DGÖ (Art. 28) | PJM LOC credit | Turkey's refund covers energy imbalance only ([RG 33122](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-3.htm)). PJM puts LOC inside the clearing price, so every cleared MW collects the marginal unit's LOC |
| Talep Tarafı Katılımı Hizmeti | PJM emergency and [[Pre-Emergency Load Management Reduction\|pre-emergency load response]] | [[TEİAŞ]] buys capacity at the aggregator's own bid and activation at the highest accepted bid. The baseline is declared by 15:30 the day before and set by TEİAŞ, and results fall in bands at 10% and 25% shortfall ([RG 32755](https://www.resmigazete.gov.tr/eskiler/2024/12/20241217-24.htm); [RG 33405](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-4.htm)). PJM uses a capacity price and FSL. An aggregator-declared baseline is exactly what PJM's monitor would distrust |
| [[Turkish Capacity Mechanism Regulation\|Kapasite mekanizması]] | [[Reliability Pricing Model\|PJM capacity market]] with [[Effective Load Carrying Capability\|ELCC]] | A fixed TL budget with no reliability target, auction or accreditation, paid to 17 plants, all gas, in June 2026 ([Capacity Regulation](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf)). Nothing in it rates a resource by duration, which is the whole of the PJM storage calculation |
| KÜPST storage rows | No PJM equivalent found | [[Standalone Storage\|Standalone storage]] has its own row from 2026-11-01, m 0.20 and n 0.02 ([Decision 14907](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf)). Generation with storage is m 0.05 and n 0.10 ([Decision 14029](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-18.pdf)) |

## Who Matters

Merchant owners sell risk to whoever can hold it: utilities, community choice aggregators (CCAs), traders and now hyperscalers. Ratepayers ultimately pay for capacity, [[Ancillary Service|ancillary services]] and contracts for difference, and taxpayers fund the credit.

| Player | Wants | How it shows up |
|---|---|---|
| Developers and owners | A financeable floor under assets committed years ago | 1.3 GW of [[Electric Reliability Council of Texas\|ERCOT]]'s 2.2 GW of Q3 completions signed in 2023 or earlier, when the index averaged $193/kW-yr ([Modo, 2026-10-19](https://modoenergy.com/research/en/ercot-bess-buildout-q3-2026)). [[Lydian Energy\|Lydian]] (564 MW) and [[Greenflash Infrastructure\|Greenflash]] (409 MW) led Q3 |
| Offtakers | Capacity and a position in spreads | CCAs and utilities in California. [[CPS Energy]] holds 400 MW contracted from [[Eolian]] in Texas. Jupiter/Equilibrium, Energy Vault/[[Gridmatic]] and Ormat/Equilibrium show the trader route ([Modo](https://modoenergy.com/research/en/battery-bess-offtake-tolling-agreements-route-market-contracts-ercot-explainer-part-one)) |
| Lenders | Contracted cash flow | Q1 2026: [[MUFG]] 821 MW, [[Societe Generale\|Société Générale]] 713 MW, no US-headquartered bank in the top five ([Modo](https://modoenergy.com/research/en/ercot-battery-storage-2026-things-to-watch)). Q2: 12 deals, 3.8 GW and $14.3B of disclosed debt, with [[Wells Fargo]], [[JPMorgan Chase\|J.P. Morgan]], Truist, KeyBanc and [[CoBank]] back ([Modo](https://modoenergy.com/research/en/us-bess-capital-markets-q2-2026-ercot-caiso-wecc-miso-pjm-nyiso-isone-spp)) |
| OEMs | Volume through tariffs and sourcing rules | [[Tesla]] deployed 13.7 GWh globally in Q3 2026, below its 14.2 GWh quarterly record of Q4 2025 ([Energy-Storage.news](https://www.energy-storage.news/tesla-q3-2026-energy-storage-revenues-fall-despite-second-highest-quarterly-deployments/), search summary). [[Fluence Energy\|Fluence]] reported a 10.1 GW contracted backlog and $5.6B order backlog at 2026-03-31, plus master supply agreements with two hyperscalers, which qualify it as a supplier but are not orders ([Utility Dive, 2026-05-12](https://www.utilitydive.com/news/fluence-energy-signs-master-supply-agreements-with-two-major-hyperscalers/820016/)) |
| Aggregators | Scale and data access | [[Voltus]] claims 8.5 GW under contract, Canary says more than 9 GW; it targets 20 GW and raised $225M in October ([Utility Dive](https://www.utilitydive.com/news/google-voltus-vpp-virtual-power-pjm/833717/); [Canary](https://www.canarymedia.com/articles/virtual-power-plants/google-plans-big-virtual-power-plant-in-energy-strapped-pjm-grid)). In [[PJM Interconnection\|PJM]] the top four providers hold 89.2% of committed DR, [[Herfindahl-Hirschman Index\|HHI]] 3131 ([§6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)) |
| Home-energy firms | Own the customer and the battery | [[Base Power]] is a Texas retail provider that owns the batteries and holds about 70% of the [[Aggregate Distributed Energy Resource\|ADER pilot]] ([Modo](https://modoenergy.com/research/en/ercot-ader-pilot-home-batteries-2026)). It entered [[Commonwealth Edison\|ComEd]] with a 40 kWh battery at $95 to $295 upfront, a 12-year agreement and a 25% retail discount ([Canary, 2026-06-24](https://www.canarymedia.com/articles/batteries/base-power-cheap-batteries-pjm)). [[Sunrun]] has 4.6 GWh of networked storage ([Utility Dive, 2026-08-10](https://www.utilitydive.com/news/sunrun-rooftop-solar-battery-earnings/827458/)) |
| Hyperscalers | [[Speed to Power\|Speed to power]] and a capacity story | [[Google]] is paying for capacity with private money. [[xAI]] bought $430M of Megapacks in 2025 and [[SpaceX]]/xAI another $405M in H1 2026. Canary counted 720 units (2.8 GWh) at Colossus 2 against executives' claims of 3.3 GWh, so size is unconfirmed ([Canary, 2026-09-11](https://www.canarymedia.com/articles/batteries/xai-massive-battery-memphis-data-center)) |
| Monitors | Competitive prices and clean definitions | [[Monitoring Analytics]] in PJM and [[Potomac Economics]] for ERCOT, NYISO, [[Midcontinent Independent System Operator\|MISO]] and, as external monitor, [[ISO New England\|ISO-NE]]. They are the standing skeptics of both DR and [[Frequency Regulation\|regulation]] prices |
| Regulators | Reliability without owning the bill increase | [[Federal Energy Regulatory Commission\|FERC]] for most markets, the [[Public Utility Commission of Texas\|PUCT]] for ERCOT, the [[California Public Utilities Commission\|CPUC]] for California RA. FERC chair [[Laura Swett]] called PJM's capacity situation a "mess" ([Utility Dive, 2026-10-06](https://www.utilitydive.com/news/maryland-nets-440-mw1760-mwh-in-first-bulk-energy-storage-procurement/832261/)) |
| States | Reliability and clean targets at tolerable bill impact | VA about 21 GW by 2045, MD 3 GW by 2033, NJ 2 GW by 2030, IL 3 GW by 2030 ([Modo](https://modoenergy.com/research/en/pjm-battery-storage-2026-things-to-watch)); NY 6 GW by 2030 ([Utility Dive](https://www.utilitydive.com/news/nyserda-taps-950-mw-lithium-batteries-700-mw-renewables/831455/)); MA 5 GW by 2030 and another 5 GW by 2035 ([Canary](https://www.canarymedia.com/articles/batteries/massachusetts-sets-big-battery-goals)) |

### Who pays whom

| Payer | Recipient | Mechanism | Size and date |
|---|---|---|---|
| PJM load | Regulation providers | Market clearing, pro rata to load | $411.7M in H1 2026: gas $192.6M, batteries $101.0M, hydro $83.8M, DR $30.0M ([§10, pp.731, 737](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)) |
| PJM load | DR via providers | Capacity, energy, reserves | $523.5M in 2025, up 240% ([Utility Dive](https://www.utilitydive.com/news/google-voltus-vpp-virtual-power-pjm/833717/)). $387.8M in H1 2026, up 149.3%, 85.0% of it [[Emergency Demand Response\|emergency DR]] ([§6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)) |
| ERCOT load | Ancillary providers | Allocated on adjusted metered load | $0.39/MWh of load in 2025, down 60% ([IMM, pp.25, 38](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)) |
| California [[Load-Serving Entity\|LSEs]] and CCAs | Battery owners | Bilateral RA and offtake | Volume-weighted $7.2/kW-month (2020) to $11.4 (2024) ([Modo](https://modoenergy.com/research/en/caiso-offtake-resource-adequacy-swaps-tolls)). Battery contracts rarely above $35, and scarcity drove some CCAs to $100 ([Modo](https://modoenergy.com/research/en/caiso-battery-storage-2026-things-to-watch)) |
| NY ratepayers via [[New York State Energy Research and Development Authority\|NYSERDA]] | Storage, two-way | ISC, up to 15 years | 950 MW, 4,360 MWh; bids scored 60% on expected payments, 40% non-price ([Modo](https://modoenergy.com/research/en/nyiso-nyserda-isc-index-storage-credit-winners-bess)) |
| ComEd and [[Ameren Illinois\|Ameren]] customers | Storage, two-way | ISC, 20-year per Modo | 600 MW at a $442/MW-day average strike ([Modo](https://modoenergy.com/research/en/pjm-miso-isc-indexed-storage-credit-results-new-york-comparison); [term](https://modoenergy.com/research/en/pjm-battery-storage-2026-things-to-watch)) |
| Maryland ratepayers | [[Flatiron Energy\|Flatiron]], REV | Flat 15-year pricing | 440 MW, 1,760 MWh; a combined 6.98 cents a month for the average residential customer ([Utility Dive](https://www.utilitydive.com/news/maryland-nets-440-mw1760-mwh-in-first-bulk-energy-storage-procurement/832261/)) |
| Taxpayers | Owners and credit buyers | [[Clean Electricity Investment Credit\|48E]] credit, transferable | Darden alone carried $2.13B of credit purchase agreements ([Modo](https://modoenergy.com/research/en/us-bess-capital-markets-q2-2026-ercot-caiso-wecc-miso-pjm-nyiso-isone-spp)) |
| Google | Voltus, then customers | Long-term [[Bilateral Capacity Contract\|capacity contract]] | 100 MW signed in June plus 1,070 MW added 2026-10-22, through 2040, ramping over three to four years ([Utility Dive](https://www.utilitydive.com/news/google-voltus-vpp-virtual-power-pjm/833717/)) |
| Google | [[Xcel Energy\|Xcel]] | Project funding | 300 MW, 30 GWh Form battery plus 1.4 GW wind and 200 MW solar; Google covers grid costs, value undisclosed ([Canary](https://www.canarymedia.com/articles/batteries/gigantic-form-energy-battery-google-minnesota)) |
| California taxpayers | [[Demand Side Grid Support\|DSGS]] participants | State program | $70M requested and not agreed for coming years ([Canary, 2026-09-01](https://www.canarymedia.com/articles/virtual-power-plants/california-guts-biggest-virtual-power-plant)) |

The Google-Voltus term is far longer than PJM's roughly three-year forward auction, which is why Voltus compares it to the PPAs that financed wind and solar. My reading is that this is a new kind of bilateral: [[Data Center|data center]] capex turned into financing for distributed capacity, and a way to support a "[[Bring Your Own New Capacity|bring your own capacity]]" claim.

### Where incentives collide

Utilities earn on capital, so VPPs compete with [[Rate Base|rate base]]. California's investor-owned utilities opposed bills limiting capital investment ([Canary, 2026-10-01](https://www.canarymedia.com/articles/virtual-power-plants/newsom-yes-to-virtual-power-plants)). [[Consolidated Edison|Con Edison]] and developers dispute the [[Interconnection|interconnection]] of nearly 600 MW of third-party batteries, with costs up as much as fourteenfold per the developers' petition ([Canary](https://www.canarymedia.com/articles/batteries/con-edison-battery-developer-fight-nyc)). Independent generators gain if large-load curtailment fails: [[Jefferies]] called FERC's rejection of [[Interim Resource Adequacy Service|IRAS]] "positive for existing generation/[[Independent Power Producer|IPPs]]" ([Utility Dive, 2026-10-12](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/)). Smart-meter data is a veto point, as the [[Voltus and Mission data v. PJM|EL26-4]] record shows, and PJM's monitor says electric distribution companies should not also act as [[Distributed Energy Resource|DER]] aggregators ([§6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)). Small products also tend to be the least competitive ones: PJM regulation failed the [[Three Pivotal Supplier Test|three pivotal supplier test]] in 91.8% of half hours, and four firms hold most of its DR.

## Where the Money Is

Every stream in one unit, measured against the $4 to $6/kW-month hurdle (about $11 to $16 on the NYISO monitor's capex). Read the status column first, because it mixes settled, modeled and contract figures.

| Market | Stream | Figure and date | USD/kW-month | Status |
|---|---|---|---:|---|
| [[Electric Reliability Council of Texas\|ERCOT]] | All wholesale | $24/kW-yr annualized through 2026-08-16 | 2.00 | Fleet benchmark |
| ERCOT | July 2026, latest settled | $1.42/kW-month | 1.42 | Fleet benchmark |
| [[California Independent System Operator\|CAISO]] | Merchant | Under $30/kW, 2026 track | under 2.50 | Fleet benchmark |
| CAISO | RA contracts | $11.4/kW-month, 2024 volume-weighted | 11.40 | Contract data; series ends Sept. 2024 |
| [[PJM Interconnection\|PJM]] | Capacity, 4-hour at the 2028/29 cap | $69,989/MW-yr | 5.83 | Auction price times rating |
| PJM | Energy plus [[Frequency Regulation\|regulation]], 4-hour | Sept. 2026 | 14 to 20 | Modeled |
| PJM | Regulation, whole fleet | $101.0M, H1 2026 | 25 to 28 | Settled credits over fleet MW |
| NYISO | Capacity, NYC 4-hour | $12.39 × 78.5% | 9.73 | Price times 2025/26 factor |
| NYISO | Capacity, Long Island 4-hour | $10.13 × 87.1% | 8.82 | Same |
| [[ISO New England\|ISO-NE]] | Monitor's battery case, 2025 | Just under $10/kW-month [[Generator Net Revenue\|net revenue]], against $9.31 [[Cost of New Entry\|gross CONE]] | about 10 | Monitor's model |
| ISO-NE | Boston, Sept. 2026 | $156/MW-day, 91% day-ahead reserves | 4.68 | Modeled |
| [[Midcontinent Independent System Operator\|MISO]] | North, Sept. 2026 | $495/MW-day | 14.85 | Modeled, one month |
| [[Southwest Power Pool\|SPP]] | Bilateral capacity | $7.98 to $9.69/kW-month, against a $4.7 market average | 7.98 to 9.69 | Contract |
| Illinois | ISC average strike | $442/MW-day | 13.44 | Strike, before paybacks |

Sources: [Modo Q3](https://modoenergy.com/research/en/ercot-bess-buildout-q3-2026), [Modo ERCOT Sept.](https://modoenergy.com/research/en/ercot-september-2026-benchmark-battery-bess-revenues-tb-spreads), [Modo CAISO](https://modoenergy.com/research/en/caiso-offtake-resource-adequacy-swaps-tolls), [Modo PJM Sept.](https://modoenergy.com/research/en/pjm-bess-september-2026-benchmark), [PJM IMM §10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf), [Modo NYISO](https://modoenergy.com/research/en/nyiso-bess-september-2026-reference-price), [ISO-NE AMR, pp.55-56](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf), [Modo ISO-NE](https://modoenergy.com/research/en/isone-bess-september-2026-benchmark), [Modo MISO](https://modoenergy.com/research/en/miso-bess-september-2026-benchmark), [Modo SPP](https://modoenergy.com/research/en/spp-battery-capacity-contract-price-bess-bilateral-resource-adequacy-hyperscaler-nextera-google).

Modeled months flatter a market. MISO's price sat at the $10,000/MWh cap for 35 minutes on September 17, which is $5,833 per MW if captured in full, or $5.83/kW of that month's $14.85. Boston's and PJM's figures are what a battery "could have earned". ISO-NE shows how fast a thin market fades: net revenue peaked near $26/kW-month in 2021 and capacity fell from $3.62 to $1.84/kW-month, while a battery tuned to Massachusetts clean peak credits made about $5.38/kW-month ([ISO-NE AMR, pp.55-56](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf)).

**Where new money is going.** [[Contract Demand|Contracted capacity]] is first. Atlas VIII raised $656M against a 20-year [[Bilateral Capacity Contract|RA contract]] with [[Southern California Edison|SCE]] ([Modo](https://modoenergy.com/research/en/caiso-battery-storage-2026-things-to-watch)), and [[Plus Power]]'s Crawfish Creek rests on a 20-year [[Tennessee Valley Authority|TVA]] deal ([Modo](https://modoenergy.com/research/en/pjm-battery-storage-2026-things-to-watch)). In Q2 2026, three mega hybrids (Darden $4.95B, Steel River $3.5B, CO Bar $2.6B) exceeded $11B of $14.3B in disclosed debt, and every 2-hour project sat in Texas while every project elsewhere was 4-hour ([Modo](https://modoenergy.com/research/en/us-bess-capital-markets-q2-2026-ercot-caiso-wecc-miso-pjm-nyiso-isone-spp)). State contracts for difference are second. Hyperscaler-funded capacity is third, and SPP's first battery contracts already name [[Google]] as a counterparty.

**Where location and queue position are the money.** June 2026 PJM [[Top-Bottom Spread|TB4]] reached $1,026/MW-day in BGE, $939 in PEPCO and $859 in [[Dominion Energy|Dominion]], against about $300 in much of the east ([Modo](https://modoenergy.com/research/en/pjm-battery-storage-2026-things-to-watch)). A battery of 20 MW or less below 69 kV can connect in months under a [[Wholesale Market Participation Agreement]] and still reach the wholesale stack, while Transition Cycle 1 [[Interconnection|interconnection]] averaged $206/kW for batteries. [[Surplus Interconnection Service|Surplus interconnection]] reuses an existing plant's grid connection: 44 GW of requests have been tracked nationally, about 80% adding batteries, and [[Lawrence Berkeley National Laboratory|LBNL]]'s [[Umed Paliwal]] estimates 24 GW of storage potential in PJM ([Canary, 2026-10-29](https://www.canarymedia.com/articles/transmission/pjm-desperately-needs-grid-batteries-is-it-finally-about-to-act)).

**Where the money is not.** ERCOT [[Ancillary Service|ancillary services]], unless duration rules change. PJM regulation beyond 750 MW. Any headline spread, until you have applied losses, forecast error and a position already sold day ahead.

## State of Play

### National fleet

Tabulated from [EIA-860M, September 2026](https://www.eia.gov/electricity/data/eia860m/xls/september_generator2026.xlsx). The file reconciles to [[Energy Information Administration|EIA]]'s 43.6 GW at end-2025 plus 12,452 MW of 2026 additions ([EIA, 2026-08-07](https://www.eia.gov/todayinenergy/detail.php?id=67925)).

| [[Balancing Authority\|Balancing authority]] | MW | MWh | Hours |
|---|---:|---:|---:|
| [[Electric Reliability Council of Texas\|ERCOT]] | 19,195 | 31,720 | 1.65 |
| [[California Independent System Operator\|CAISO]] | 17,266 | 59,726 | 3.46 |
| [[Arizona Public Service]] | 3,270 | 11,644 | 3.56 |
| [[Salt River Project]] | 1,668 | 6,584 | 3.95 |
| Nevada Power | 1,535 | 4,090 | 2.66 |
| [[Midcontinent Independent System Operator\|MISO]] | 1,176 | 3,450 | 2.93 |
| [[ISO New England\|ISO-NE]] | 1,022 | 2,131 | 2.09 |
| [[PJM Interconnection\|PJM]] | 666 | 1,504 | 2.26 |
| [[Southwest Power Pool\|SPP]] | 490 | 1,610 | 3.28 |
| NYISO | 269 | 761 | 2.83 |
| **US total, 1,147 generators** | **56,083** | **154,260** | **2.75** |

The fleet was about 16 GW at end-2023 on the same file, so it has more than tripled in under three years. By state: Texas 19,395 MW, California 16,508, Arizona 6,888, Nevada 2,104, New Mexico 1,360, Florida 1,202. By month, 2026 additions were 950, 1,082, 1,670, 1,724, 580, 2,983, 1,108, 843 and 1,512 MW from January to September. Year to date, batteries (12,452 MW) rank second to solar (17,646) and ahead of [[Onshore Wind Power|onshore wind]] (6,398), gas turbines (2,447) and combined cycles (977). More than 16% of solar added in 2026 is co-located with batteries, against 2% in 2017, and plans exceed 30% for 2027 and 2028 ([EIA, 2026-10-30](https://www.eia.gov/todayinenergy/detail.php?id=68384)).

Vintages tell the market story. ERCOT's average duration rose from 1.44 hours (2024) to 1.72 (2025) to 1.92 (2026 to date), which is what saturation of power-only products predicts. CAISO's stayed between 3.35 and 3.75. PJM's 160 MW of 2026 additions average 4.65 hours.

The pipeline shows 9,650 MW more for 2026: 105 MW carrying a stale September date, then 1,190, 2,216 and 6,139 MW for October to December. Then 26,848 MW in 2027, 15,235 in 2028 and 9,101 in 2029. Of the 2026 balance, 9,575 MW (99%) is under construction or built, so these are real projects, but the plan needs 9.5 GW in Q4 against a best 2026 quarter of 5.3 GW. I expect full-year additions of 17 to 20 GW rather than the implied 22.1 GW. That is a judgment call, and December always runs hot. The file's canceled-or-postponed sheet lists 149 battery generators and 15,441 MW.

Trackers and forecasts: Q2 2026 set a record at 20.2 GWh installed ([SEIA/Benchmark via Canary](https://www.canarymedia.com/articles/batteries/trump-emergency-order-grid-battery-growth)). Q1 was 9.7 GWh on [[Solar Energy Industries Association|SEIA]]'s count ([Utility Dive](https://www.utilitydive.com/news/us-energy-storage-installations-hit-q1-record-up-32-year-over-year-seia/821133/)) and 8.4 GWh on [[Wood Mackenzie|WoodMac]]/ACP's ([Utility Dive](https://www.utilitydive.com/news/us-sees-record-q1-2026-energy-storage-installations-amid-rosy-outlook/823547/)). [[BloombergNEF|BNEF]] in October forecast 213.9 GW by 2030 and 434.4 GW by 2036, 30% higher over ten years than six months earlier ([Utility Dive](https://www.utilitydive.com/news/bnef-ups-us-energy-storage-deployment-forecast-by-30/872870/)). WoodMac/ACP see 200 GW and 655 GWh by 2031.

### ERCOT

Modo counts 18.7 GW and 33.4 GWh commercially operational at end-September, a record 2.2 GW added in Q3, and another 2.77 GW synchronized but not fully approved. Two-hour systems were 90% of Q3 additions. The pipeline is thinning: 5.9 GW has an agreement and posted security for 2027, likely 2027 additions are 3.7 to 4.8 GW, and Q3 queue entries of 2.4 GW were the lowest since 2020 ([Modo, 2026-10-19](https://modoenergy.com/research/en/ercot-bess-buildout-q3-2026)). Post-agreement withdrawals reached 3.4 GW across 25 projects in 2025 and 2026, against 937 MW in all prior years ([Modo, 2026-07-14](https://modoenergy.com/research/en/ercot-battery-storage-2026-things-to-watch)).

Monthly revenue: about $46,264/MW-yr annualized in January on [[Winter Storm Fern]], $15,306 in February, then $3.12/kW-month in April, $1.67 in May, a record-low $1.11 in June and $1.42 in July ([Modo, 2026-07-14](https://modoenergy.com/research/en/ercot-battery-storage-2026-things-to-watch); [Modo, 2026-10-01](https://modoenergy.com/research/en/ercot-september-2026-benchmark-battery-bess-revenues-tb-spreads)). Spreads recovered late: real-time [[Top-Bottom Spread|TB1]] averaged $86/MWh in August and $80 in September, day-ahead $55 and $54, with September load up 13% ([Modo Aug.](https://modoenergy.com/research/en/ercot-august-2026-benchmark-battery-bess-revenues-tb-spreads); [Modo Sept.](https://modoenergy.com/research/en/ercot-september-2026-benchmark-battery-bess-revenues-tb-spreads)). Settled revenue lags by about two months, so those spreads are not yet confirmed as money.

On 2026-07-22 ERCOT hit a 91.1 GW peak at 6 p.m. on EIA's data, met 48% by gas and 32% by solar ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=67906)). [[Grid Status]] reports 91,308 MW, [[Net Load|net load]] of 75,733 MW around 8 p.m. and a record 11,980 MW of battery discharge the same day ([Grid Status](https://blog.gridstatus.io/ercot-record-july-2026/)). Batteries are now suppressing the prices they depend on. Summer 2025 spikes were 40% less frequent than 2024, the [[Operating Reserve Demand Curve|ORDC]] adder was $0.02/MWh, the lowest since 2014, and 55% of battery energy offers were priced from $0 to $100/MWh, up from 25% in 2023 ([IMM, pp.iii, 23-24](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

Physical limits are showing. On August 23 and 26 real-time prices peaked at $561 and $781/MWh after battery discharge had already peaked, and on the 26th batteries had discharged 9.9 GWh before noon against a 2.4 GWh average ([Modo, 2026-09-02](https://modoenergy.com/research/en/ercot-real-time-price-spikes-bess-state-of-charge-congestion-wind-forecast-august-2026)). New batteries with [[Interconnection|interconnection]] agreements dated on or after 2026-04-01 must show [[Grid-Forming Inverter|grid-forming capability]] under [[NOGRR272]] and PGRR121 ([NERC SOR 2026](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)). Load is the other variable: [[Batch Zero]], approved 2026-06-18, applies to loads of 75 MW or more with $50,000/MW security and a separate $50,000/MW fee, and ERCOT tracks more than 438 GW of requests ([Modo](https://modoenergy.com/research/en/ercot-battery-storage-2026-things-to-watch)). Modo tracks 92 GW of advanced [[Computational Load|data center load]], with 11 GW operating or expanding and 12 GW under construction ([Modo, 2026-10-21](https://modoenergy.com/research/en/ercot-data-center-buildout-forecast-october-2026)).

### CAISO

EIA shows 16 GW in April 2026, up 79% in two years, with gas generation down 60% from the same 2024 period and solar beating gas on 82% of days from January to May ([EIA, June 2026](https://www.eia.gov/todayinenergy/detail.php?id=67784)). Modo reports 15.7 GW and 59.6 GWh for all sites at end-2025, a record 4.7 GW year, and a pipeline of about 23 GW by 2027 ([Modo, 2026-07-23](https://modoenergy.com/research/en/caiso-battery-storage-2026-things-to-watch)). Batteries discharge "from dusk 'til dawn" on average in April ([Grid Status, 2026-06-10](https://blog.gridstatus.io/batteries-boom-but-solar-slides-in-caiso/)).

Spreads compressed. In June 2026, day-ahead prices averaged $7/MWh at 2 p.m. and $35 at 7 p.m., against $16.55 and $52 a year earlier. Negative-price hours tripled to 66, and spring curtailment averaged a record 4.8 GW ([Modo, 2026-07-23](https://modoenergy.com/research/en/caiso-battery-storage-2026-things-to-watch)). September merchant revenue was $2.25/kW-month, down 12%, with September 9 alone worth 13% of the month ([Modo](https://modoenergy.com/research/en/caiso-bess-revenues-september-2026-battery-storage-report)). The peak that day was 50.0 GW, below the 51.1 GW record of September 2022 on EIA's series ([EIA, 2026-10-15](https://www.eia.gov/todayinenergy/detail.php?id=68305)).

[[Extended Day-Ahead Market|EDAM]] launched 2026-05-01 with [[PacifiCorp]], and Modo estimates it lifts the midday net-load floor from about 2 GW to about 12.5 GW. Cluster 16 drew 88 GW, 75% below Cluster 15, with storage in 90% of requested capacity and 98% of standalone batteries requesting full deliverability ([Modo, 2026-10-26](https://modoenergy.com/research/en/caiso-cluster-study-16-results-battery-solar-buildout)).

### PJM

Batteries are 19 of 232 [[Frequency Regulation|regulation]] units and 25.6% of settled [[Effective Megawatt|effective MW]] in H1 2026 ([§10, p.731](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)). The clearing price averaged $136.40 per effective MW, up 207.9% from H1 2025, with monthly averages from $96.58 in May to $196.42 in February ([§10, pp.733, 737](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)). Modo forecasts regulation easing from about $150/MW in 2026 to $35/MW by 2033 ([Modo](https://modoenergy.com/research/en/pjm-battery-storage-2026-things-to-watch)).

The 2028/29 auction cleared at the $325 cap, 6.8 GW short. Battery/hybrid capacity offered and cleared rose from 205 to 478.3 MW of [[Unforced Capacity|UCAP]], and 7,017.4 MW of DR cleared in [[Reliability Pricing Model|RPM]] ([BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). Real-time TB4 averaged $897/MW-day in September, up 244%. On September 16, real-time prices hit $3,479/MWh at 7 p.m. against $353 day ahead, when maintenance had 19 GW offline ([Modo, 2026-10-07](https://modoenergy.com/research/en/pjm-bess-september-2026-benchmark)). Modeled batteries missed most of it because they had sold their cycle day ahead. PJM's first [[Expedited Interconnection Track]] projects, accepted 2026-10-08, include two [[ENGIE]] batteries totaling 1,660 MW for mid-2029 ([PJM](https://insidelines.pjm.com/pjm-accepts-first-expedited-interconnection-track-projects/)).

[[Surplus Interconnection Service|Surplus interconnection]] remains unfinished. PJM fixed its study barrier in early 2025 but still does not differentiate old and new resources at one [[Point of Interconnection|point of interconnection]] in its markets. Canary reports 37 requests since mid-2023 with 18 (about 2.3 GW) cleared for further study ([Canary, 2026-10-29](https://www.canarymedia.com/articles/transmission/pjm-desperately-needs-grid-batteries-is-it-finally-about-to-act)), while Utility Dive reported eight applications and two approvals in August.

PJM called DR on nine days in 2026, and on 15 days across 2025 and 2026 against eight days in all of 2015-24 ([PJM, 2026-10-15](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)). [[Energy Efficiency|Energy efficiency]] payments ended 2026-06-01 ([§6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)).

### Other RTOs

| Market | How a battery earns | Latest figures |
|---|---|---|
| NYISO | Capacity, energy, reserves, state ISC | The monitor found 100% day-ahead reserves was the top strategy in 2023-25 ([SOM App.](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)). NYC's September capacity price fell 21% on Champlain Hudson imports, and Long Island's rose 72% ([Modo](https://modoenergy.com/research/en/nyiso-bess-september-2026-reference-price)) |
| ISO-NE | Regulation, reserves, capacity, Massachusetts credits | Fall 2026 is the start of [[DER Aggregation\|DER aggregation]] rules for energy and reserves |
| MISO | Regulation, energy, capacity | 26 storage resources, about 1,300 MW at end-2025 on the monitor's count ([SOM, p.29](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)), which exceeds EIA's 1,176 MW a year later. Day-ahead regulation cleared $23/MWh in September ([Modo](https://modoenergy.com/research/en/miso-bess-september-2026-benchmark)) |
| SPP | Bilateral capacity, reserves, energy | South revenue potential of $12.3/kW-month in September ([Modo](https://modoenergy.com/research/en/spp-bess-revenue-september-2026-benchmark)) |
| Southwest | Utility contracts | Arizona installed more battery capacity than any state but Texas in H1 2026 ([Canary](https://www.canarymedia.com/articles/batteries/arizona-grid-battery-growth)) |

### Rulings

| Date | Action | Status |
|---|---|---|
| 2026-05-05 | [[Federal Energy Regulatory Commission\|FERC]] approved "[[Economic Demand Response\|Economic Load Response]] Regulation Only" participants over the monitor's objection, letting them inject for regulation ([195 FERC ¶ 61,090, via §6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)) | In effect |
| 2026-06-18 | Six [[Large Load Show-Cause Orders\|large-load show-cause orders]] ([Utility Dive, 2026-10-08](https://www.utilitydive.com/news/power-system-plans-to-meet-large-load-demand-miss-near-term-solutions-some/832508/)) | All six operators asked for more time. PJM's response is due 2026-11-16 ([196 FERC ¶ 61,214](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf)) |
| 2026-07-29 | FERC granted the [[Voltus]] and [[Mission data Coalition\|Mission:data]] complaint in part in [[Voltus and Mission data v. PJM\|EL26-4]] ([196 FERC ¶ 61,074](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260729-el26-4-000.pdf)) | Tariff section 8.3 found [[Just and Reasonable Standard\|unjust and unreasonable]]. Replacement rate set for [[Paper Hearing\|paper hearing]], with PJM's brief due in 45 days and replies 30 days later, so briefing should have closed by mid-October. [[David LaCerte\|LaCerte]] dissented. I found no final order |
| 2026-10-09 | FERC rejected [[Interim Resource Adequacy Service\|IRAS]], accepting only the [[Large Load]] definition and registry ([197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf)) | PJM must reconcile curtailment with state retail authority |
| 2026-10-21 | FERC technical conference turned into a long discussion of flexible data centers ([RTO Insider](https://www.rtoinsider.com/149155-ferc-tech-conference-explores-nitty-gritty-data-center-flexibility/), headline only) | Follow-up unknown |
| 2026-10-23 | FERC largely accepted tougher MISO [[Load Modifying Resource\|LMR]] penalties, effective June 1. LMRs cleared 9.1 GW of DR and 4.3 GW of [[Behind-the-Meter Generation\|behind-the-meter generation]], 9.4% of summer planning resources ([Utility Dive, 2026-10-28](https://www.utilitydive.com/news/ferc-miso-penalties-demand-side-resource-lmr/873006/)) | Chang and [[David Rosner\|Rosner]] warned good performers could exit |

| [[Regional Transmission Organization\|RTO]] | [[FERC Order 2222\|Order 2222]] status |
|---|---|
| NYISO | [[Distributed Energy Resource\|DER]] and Aggregation model live 2024-04-16; only one DR resource had moved by June 2025 ([SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)) |
| ISO-NE | Energy and ancillary effective 2026-11-01; capacity from [[Core Carbon Principles\|CCP]] 19, 2028-29 ([AMR, p.199](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf)) |
| PJM | Effective 2028-02-02 per FERC's 2025-05-01 order ([§6, p.502](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)) |
| MISO | Finishes in 2030 ([RTO Insider](https://www.rtoinsider.com/95916-ferc-finish-date-miso-order-2222-compliance/), headline only); FERC rejected a Voltus appeal ([RTO Insider](https://www.rtoinsider.com/110010-ferc-rejects-voltus-appeal-for-2222-compliance/), headline only) |
| SPP, CAISO | Not confirmed from a primary source |

Large-[[Load Flexibility|load flexibility]] has a physical side too. About 3,900 MW of load dropped in PJM on 2026-07-22, causing "concerning voltage fluctuations" ([PJM](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/)). SPP won acceptance of its [[High Impact Large Load|HILL]] and HILLGA services in January 2026 and of [[Conditional High Impact Large Load Service|CHILLS]], [[Non-Firm Transmission Service|non-firm service]] for up to seven years, in June ([Orrick](https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies)).

### State procurements

| State | Date | Result | Detail |
|---|---|---|---|
| Illinois | 2026-09-01 | 600 MW of 1,038 MW sought, $442/MW-day average strike | [[Commonwealth Edison\|ComEd]] 80 of 588 MW, [[Ameren Illinois\|Ameren]] 520 of 450 MW; approved six days after bids closed ([Modo](https://modoenergy.com/research/en/pjm-miso-isc-indexed-storage-credit-results-new-york-comparison)). PJM queue uncertainty gave bidders "cold feet" ([Canary, 2026-10-19](https://www.canarymedia.com/articles/batteries/illinois-storage-procurement-incentives-results)) |
| New York | 2026-09-23 | 950 MW, 4,360 MWh from 46 bids totaling 6.3 GW | All lithium, 54% in zones J and K, one 8-hour winner ([Modo](https://modoenergy.com/research/en/nyiso-nyserda-isc-index-storage-credit-winners-bess)). 3 GW targeted across three rounds ([Utility Dive](https://www.utilitydive.com/news/nyserda-taps-950-mw-lithium-batteries-700-mw-renewables/831455/)) |
| Maryland | 2026-10-01 | 440 MW, 1,760 MWh against 800 MW | A 500 MW, 3,000 MWh project was not awarded. Round 2 opens by 2027-01-01 ([Utility Dive](https://www.utilitydive.com/news/maryland-nets-440-mw1760-mwh-in-first-bulk-energy-storage-procurement/832261/)) |
| Massachusetts | By July 2026 | 1,068 MW, 4,472 MWh of contracts filed | ([Utility Dive](https://www.utilitydive.com/news/massachusetts-utilities-dpu-contracts-energy-storage/824614/)). Siting reform effective 2026-07-01. Second solicitation drew 35 bids. Tewksbury's 125 MW was canceled over $65M of upgrades ([Canary, 2026-10-26](https://www.canarymedia.com/articles/batteries/massachusetts-sets-big-battery-goals)) |
| New Jersey | March 2026 | 355 MW awarded | A 645 MW tranche had bids due in August ([Modo](https://modoenergy.com/research/en/pjm-battery-storage-2026-things-to-watch)) |

Two of the three fall auctions (Illinois, Maryland) under-filled, Illinois's whole shortfall sat on its PJM side and its MISO side over-filled, while New York drew 6.6 times its award. That points to PJM queue timing more than to weak appetite, though Illinois has not published bid counts.

### Federal policy

The [[Clean Electricity Investment Credit|48E]] credit for storage survives. [[Clean Electricity Production Credit|Section 45Y]](d)(3) now fixes the [[Technology-Neutral Credit Phase-Out|applicable year]] at 2032, and 48E(e)(2) sets the phase-down: **100% for construction starting in 2033, 75% in 2034, 50% in 2035, and zero after** ([26 USC 48E](https://www.law.cornell.edu/uscode/text/26/48E); [45Y](https://www.law.cornell.edu/uscode/text/26/45Y)). Wind and solar lose the credit if [[Placed-in-Service Date|placed in service]] after 2027-12-31, subject to a construction-start exception, but storage at those sites keeps it ([Pub. L. 119-21 §70513](https://www.govinfo.gov/content/pkg/PLAW-119publ21/pdf/PLAW-119publ21.pdf)). The homeowner [[Internal Revenue Code Section 25D|25D]] credit ended for spending after 2025-12-31, and WoodMac/ACP expected a shallow 2026 residential contraction after the rush ([Utility Dive](https://www.utilitydive.com/news/us-sees-record-q1-2026-energy-storage-installations-amid-rosy-outlook/823547/)).

The foreign-entity test applies to storage whose construction begins after 2025 ([§70513](https://www.govinfo.gov/content/pkg/PLAW-119publ21/pdf/PLAW-119publ21.pdf)):

$$
\mathrm{[[Material Assistance Cost Ratio|MACR]]} = \frac{C^{\mathrm{total}} - C^{\mathrm{PFE}}}{C^{\mathrm{total}}}
$$

`C-total` is direct cost in USD of all manufactured products in the project, and `C-PFE` the part made by prohibited foreign entities. MACR below the threshold means material assistance and no credit. Thresholds for storage are 55% for construction starting in 2026, then 60%, 65%, 70%, and 75% after 2029. A project with $42M of $100M from prohibited entities has a MACR of 58%, which passes in 2026 and fails in 2027. Until [[US Department of the Treasury|Treasury]] issues safe-harbor tables, which the statute requires by **2026-12-31**, taxpayers may use the Notice 2025-08 tables and supplier certifications, for construction starting up to 60 days after the tables appear ([Notice 2026-15, pp.13-14](https://www.irs.gov/pub/irs-drop/n-26-15.pdf)).

[[Executive Order 14421|EO 14421]] of 2026-08-26 declares an [[International Emergency Economic Powers Act|IEEPA]] emergency. Its text is more conditional than the coverage. It prohibits acquiring, importing, transferring or installing foreign-produced bulk-power equipment in transactions initiated after the order only where the Energy Secretary has determined the transaction involves a Covered Foreign Entity and poses undue risk. The Secretary may impose conditions on installed equipment, up to removal, after weighing reliability, and may phase compliance. Licensing, mitigation and pre-qualified lists are all allowed. Rules are due within 120 days "as needed", which is 2026-12-24. Three definitions matter: equipment includes "battery energy storage systems", grid-connected inverters and UPS systems; the bulk-power system starts at 69 kV and excludes local distribution; and "foreign-produced" means not "manufactured, produced, or assembled" in the US ([EO 14421](https://www.govinfo.gov/content/pkg/FR-2026-08-31/pdf/2026-17843.pdf)). Canary counts 24 covered foreign entities, with China the one that matters at about three-fifths of batteries in US grid installations, and BNEF sees over 23 GW of large projects potentially affected in the worst case ([Canary, 2026-09-10](https://www.canarymedia.com/articles/batteries/trump-emergency-order-grid-battery-growth)). Combined duty on mainland Chinese stationary batteries is 40.9% per BNEF ([Utility Dive](https://www.utilitydive.com/news/bnef-ups-us-energy-storage-deployment-forecast-by-30/872870/)).

### Costs

Modo's 2026 medians are $325/kWh ($660/kW) for two-hour systems and $201/kWh for four-hour. A four-hour system now costs 22% more per MW than a two-hour one, down from a 38% gap in Modo's 2024 data ([Modo, 2026-09-09](https://modoenergy.com/research/en/global-battery-capex-september-2026-research)). WoodMac finds four-hour storage for a 2026 [[Commercial Operation Date|COD]] 65% to 75% cheaper than new open-cycle peakers in the US, with gas turbine prices heading to $600/kW by end-2027 ([Utility Dive, 2026-10-08](https://www.utilitydive.com/news/4-hour-storage-cheaper-than-gas-peakers-across-global-markets-woodmac/832489/)). The NYISO monitor's $1,700 to $2,420/kW sits far above both, so check a benchmark's location and vintage before using it.

### Long-duration and non-lithium

[[Tumbleweed Energy Storage Start|Tumbleweed]] (125 MW, 8 hours) went live 2026-06-01 as the first major US 8-hour battery. [[Form Energy]] has [[Pine Island Battery Deal|Pine Island]] (300 MW, 30 GWh, announced 2026-02-24, deliveries from 2028) and [[Crusoe]] (120 MW, 12 GWh), while its first commercial installation was still under construction in spring 2026 ([Canary](https://www.canarymedia.com/articles/batteries/gigantic-form-energy-battery-google-minnesota); [Canary](https://www.canarymedia.com/articles/batteries/crusoe-taps-novel-battery-technologies-ai-buildout)). [[Hydrostor]]'s Willow Rock (500 MW, 4 GWh, about $1.5B) was permitted in December 2025 with 200 MW contracted as of January 2026 ([Canary](https://www.canarymedia.com/articles/long-duration-energy-storage/novel-energy-storage-project-california)). None of seven non-lithium [[New York State Energy Research and Development Authority|NYSERDA]] bids (1.26 GW) won ([Modo](https://modoenergy.com/research/en/nyiso-nyserda-isc-index-storage-credit-winners-bess)). [[ESS Tech]] launched a [[Sodium-Ion Battery|sodium-ion]] block on 2026-07-08 ([Utility Dive](https://www.utilitydive.com/news/ess-tech-launches-12-mwh-sodium-ion-battery-building-block-system/825204/)), and [[Eos Energy Enterprises|Eos]] aims to double capacity to 8 GWh within two years ([Utility Dive](https://www.utilitydive.com/news/can-zinc-based-batteries-scale-into-us-storage-buildout/824136/)).

### VPPs and distributed resources

ERCOT's [[Aggregate Distributed Energy Resource|ADER pilot]] has nine ADERs and 171 MW of discharge capability (341.2 MW as ERCOT counts it) in September 2026, up from 8 MW in June 2025, with the cap raised to 500 MW on 2026-03-02 ([Modo, 2026-10-29](https://modoenergy.com/research/en/ercot-ader-pilot-home-batteries-2026)). [[Sunrun]], [[Tesla]] and [[Renew Home]] offered utilities 16.8 GW across 12 million devices on 2026-06-24 ([Utility Dive](https://www.utilitydive.com/news/3-home-energy-providers-offer-168-gw-of-distributed-capacity-to-utilities/823676/)). [[US Department of Energy|DOE]] sees 80 to 160 GW possible by 2030, three to five times today, saving about $10B a year in grid costs ([Canary](https://www.canarymedia.com/articles/virtual-power-plants/tesla-sunrun-renewhome-vpp)).

California's picture is mixed. [[California Senate Bill 905|SB 905]] and [[California Senate Bill 913|SB 913]] were signed 2026-09-30, and SB 913 gives the [[California Public Utilities Commission|CPUC]] until June 2028 to let DER aggregations qualify as RA ([Utility Dive](https://www.utilitydive.com/news/california-utilities-aggregators-and-customers-to-benefit-from-new-der-law/873048/)). [[Demand Side Grid Support|DSGS]], with more than 1 GW and about 130,000 battery homes, has no assured funding ([Canary](https://www.canarymedia.com/articles/virtual-power-plants/california-guts-biggest-virtual-power-plant)). CAISO's draft treats aggregators as discrete resources able to export within load zones until net load hits zero, which an advocate says could add 2 GW or more ([Utility Dive](https://www.utilitydive.com/news/california-der-wholesale-market-participation-could-grow-2-gw-from-caiso/827122/)). [[Google]] and [[Pacific Gas and Electric|PG&E]]'s SHARE enrolls nearly 21,000 existing devices ([Utility Dive](https://www.utilitydive.com/news/google-virtual-power-plant-vpp-pge/830036/)), and Illinois approved ComEd's scheduled-dispatch [[Virtual Power Plant|VPP]] around July 2026 ([Utility Dive](https://www.utilitydive.com/news/illinois-approves-commonwealth-edison-vpp-under-new-clean-energy-law/824723/)).

### What changed since 2024

| When | Change |
|---|---|
| Summer 2024 | ERCOT put [[State of Charge\|SOC]] into its reliability commitment, [[NPRR 1186]] ([IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)) |
| 2025-01 | [[Moss Landing Battery Fire\|Moss Landing fire]] functionally destroyed a 300 MW facility ([NERC SOR 2026](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)) |
| 2025-07-04 | [[One Big Beautiful Bill Act\|OBBBA]] |
| 2025-10-01 | [[PJM Regulation Phase 1\|PJM regulation Phase 1]] |
| 2025-12-05 | ERCOT [[Real-Time Co-Optimization\|RTC+B]] |
| 2026-01 | [[Clean and Reliable Grid Affordability Act\|Illinois CRGA]] signed ([Utility Dive](https://www.utilitydive.com/news/illinois-approves-commonwealth-edison-vpp-under-new-clean-energy-law/824723/)). Winter Storm Fern |
| 2026-05-01 | EDAM live |
| 2026-07-29 | FERC grants EL26-4 in part |
| 2026-08-26 | EO 14421 |
| 2026-09 | Illinois and New York ISC awards. A second, smaller Moss Landing fire on 2026-09-18 during decommissioning, with 34,000 modules extracted and about 5,000 left ([Canary](https://www.canarymedia.com/articles/batteries/vistra-moss-landing-on-fire-again)) |

### What this guide could not confirm

- The ERCOT, NYISO, MISO and ISO-NE external monitor reports sit on a host that refused connections on 2026-11-01. Figures from them come from the research notes' earlier reading and were not reopened. ERCOT's Figures 17 and 25 and Table A1 extracted as garbled text, so the monitor's USD/kW series and the Reg and [[Responsive Reserve Service|RRS]] duration values are unconfirmed.
- CAISO's [[Independent Market Monitor|market monitor]] is absent because `caiso.com` does not resolve from this environment. So are CAISO ancillary shares and any official battery discharge record.
- ERCOT fleet size conflicts. The monitor says more than 17 GW and 31.5 GWh at end-2025, while [[Monthly Electric Generator Inventory|EIA-860M]] implies about 13.9 GW and Modo about 14.0 GW. At end-September, EIA has 19.2 GW and Modo 18.7 GW.
- California conflicts: EIA 16.5 GW utility-scale, Modo 15.7 to 16.2 GW, Canary "23 GW" with no stated basis. EIA's 59.7 GWh at September 2026 and Modo's 59.6 GWh at end-2025 are too close given 2026 additions, and only one EIA row lacks a MWh value, so the bases differ.
- The 2025 ERCOT decline is almost 37% [[Per-Unit Voltage|per unit]] of capacity on the monitor's measure and about 50% on Modo's index, with different denominators.
- PJM's record: [[Hourly and Daily Balancing Authority Operations Report|EIA-930]] shows 162.6 GW on 2026-07-02, a record in that series ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305)). PJM reports a preliminary 168,000 MW or so ([PJM](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)), and its 2006 peak is 165,563 MW ([IMM Part A](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)).
- Whether PJM storage is eligible for the Reliability Backstop, Form's first project status, Hydrostor's groundbreaking and any national measure of VPP delivered MW.
- This session's web search budget ran out, so I could not confirm whether DOE or Treasury acted in the final days of October, or whether FERC issued a final EL26-4 rate.

## Live Debates

Most fights here turn on who bears risk, not on whether storage works. The evidence is strongest on saturation and weakest on long-run forecasts and [[Flexible Data Center|data center flexibility]] at scale.

### Will merchant battery revenue recover?

The structural case: [[Electric Reliability Council of Texas|ERCOT]]'s fall from $193 to about $24/kW-yr, a record-low June, and the monitor's statement that fundamentals imply revenue per kW falls as [[Ancillary Service|ancillary services]] saturate and spreads tighten ([IMM, p.22](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). California's equilibrium evidence agrees on direction and diminishing effect: the first 5,000 MWh cuts wholesale prices 5.6%, while going from 25,000 to 50,000 MWh cuts them 2.6% ([Butters, Dorsey and Gowrisankaran, Econometrica 2025](https://doi.org/10.3982/ecta20411)).

The recovery case: Modo's central scenario has [[Top-Bottom Spread|TB2]] dipping to $2.8/kW-month in 2027 and climbing to about $10.4 in 2032 on [[Computational Load|data center load]] and constrained gas, with around-the-clock prices rising from $36 to $150/MWh, then settling near $6.2 ([Modo, 2026-10-21](https://modoenergy.com/research/en/ercot-market-outlook-q3-2026-bess-revenue-demand-generation-capacity-prices-october)). This is a vendor forecast. Weather helps the argument: 2025 had 61% to 85% fewer extreme heat days, and the top 30 days were 30% of annual revenue against 44% to 68% in earlier years, though revenue also lagged at comparable temperatures ([Modo, 2026-02-03](https://modoenergy.com/research/en/why-were-ercot-battery-revenues-so-low-in-2025-weather-energy-arbitrage-builodout)).

The evidence against tightness: the monitor sees room for over 3 GW of new peak before shortages reach the 2016-2021 norm ([IMM, p.ii](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)), and [[Exelon]]'s "high probability" data center load fell nearly 40% to 11 GW ([Utility Dive, 2026-07-31](https://www.utilitydive.com/news/exelon-data-center-load-new-jersey-battery-earnings/826686/)).

Do not quote a per-GW cannibalization figure. [[Karl Li]]'s ERCOT paper reports -$54/MWh of spread per GW of battery capacity from hub prices over 2020 to February 2026, with batteries and solar moving together at r = 0.95 ([SSRN](https://doi.org/10.2139/ssrn.6545776); now in [Energy Economics](https://doi.org/10.1016/j.eneco.2026.109588)). A later preprint by the same author argues the number cannot be read from prices at all: capacity series are collinear at 0.98, the battery coefficient runs -10.9 with solar controlled and -0.4 without, it turns positive under a time trend, and the combined effect in ERCOT is "a precise zero" ([Li, SSRN 2026](https://doi.org/10.2139/ssrn.6907297)). I read abstracts only.

Where the evidence points: the fall in revenue is real and the attribution is open. Underwrite the low case. Size on the trailing year, as Modo itself advises, and treat 2032 as a bet on load, not on batteries.

### Are ERCOT's reserve rules helping or harming?

The monitor says the ancillary plan is 140% larger than a [[One-Day-in-Ten-Years Criterion|1-in-10]] load-shed standard requires, that the extended demand curve bought nearly 1,400 MW of [[Non-Spinning Reserve Service|NSRS]] above plan from December 5 to February, and that the four-hour NSRS rule should be one hour ([IMM, pp.37, A-8](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

I could not retrieve ERCOT's own defense. The nearest evidence for keeping energy in reserve is operational: operators added 1,000 MW of NSRS at their discretion on 2025-05-20 ([IMM, p.40](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)), and in August 2026 batteries ran low before the evening peak.

Where the evidence points: a one-hour NSRS would raise battery supply and cut NSRS prices, which is good for load and bad for the owners who hold the longer systems. August 2026 is a reason to test that change against [[State of Charge|SOC]] data rather than to dismiss it.

### Is PJM's regulation price a signal or a design error?

The monitor rates market structure and market performance "not competitive" and design "flawed", while rating participant behavior competitive because mitigation applies when the [[Pivotal Supplier|pivotal supplier test]] fails. It says higher LOC was partly appropriate and partly the inappropriate result of Phase 1 errors. The specific errors: LOC computed as if a unit gives up several MW of energy per MW of [[Frequency Regulation|regulation]] when its economic maximum exceeds its regulation maximum, offered ramp used in place of actual ramp, gaps between forecast and realized [[Locational Marginal Pricing|LMP]], a [[Regulation Performance Score|performance score]] that rewards large assignments, and a 1.0 MW override it calls ad hoc ([§10, pp.660-661, 721-724](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)). Its fixes, requested before Phase 2, are marked not adopted.

The other side: regulation is the top revenue stream for [[PJM Interconnection|PJM]] batteries and improves the case to build in an underbuilt region, and the monitor itself calls the new design a "significant improvement" over the old one ([Modo](https://modoenergy.com/research/en/pjm-battery-storage-2026-things-to-watch); [§10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)).

Where the evidence points: treat today's price as a transient. This debate and the merchant one are the same argument about whether a saturated product's price should fall to marginal cost. Monitors say yes and investors plan for it, since even Modo forecasts a fall of about 77%. The fast-start effect adds a second exposure: on the monitor's numbers, about 60% of the H1 2026 price came from that pricing rule and not from regulation supply and demand, so a rule change could move the price with no new MW entering.

### Can data centers really flex?

Yes: "nearly 100 GW" of new load across the 22 largest balancing authorities could fit with short curtailments ([Duke, Feb. 2025](https://nicholasinstitute.duke.edu/publications/rethinking-load-growth)). [[Electric Power Research Institute|EPRI]] demonstrations delivered up to 40%, a [[Salt River Project]] test ramped AI load 25% through a three-hour peak, and Boston University modeling finds 18% to 55% ([Utility Dive](https://www.utilitydive.com/news/data-centers-flexibility-utilities-speed-to-power/822588/)).

Only a little, by shifting: Ember says about 3% of global capacity can shift by 2030 and 87% runs non-pausable workloads, while onsite supply offers more, 2.7 GW against 0.55 GW at two Texas sites ([Latitude, 2026-10-29](https://www.latitudemedia.com/news/report-only-3-of-data-centers-will-shift-power-demand-by-2030/)). PJM's own data is thin: of 7,260.2 MW nominated for 2026/27, data centers are 242.0 MW plus 135.8 MW with crypto, and only 109.4 MW is classed as computing ([§6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)). ERCOT's monitor adds that curtailable load can limit peak growth and still raise shoulder-hour load and prices ([IMM, p.19](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

The legal limit: [[Federal Energy Regulatory Commission|FERC]] said [[Interim Resource Adequacy Service|IRAS]] "appear[s] to present an impermissible intrusion on retail rate regulation" ([197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf)).

Where the evidence points: much of this is semantic. Ember's low number and EPRI's high number can both be true. For capacity and [[Interconnection|interconnection]], the test is whether a site reliably reduces grid draw during system stress, which onsite supply and batteries can do without shifting a single job. The price may be new gas or diesel, so the environmental conflict remains open.

### Is demand response a real capacity resource?

The skeptics: PJM's monitor says the product is not a substitute for generation. It cites the 58.1% Fern result, calls the DR rating "significantly overstated" and notes PJM raised the derating factor from 76% to 94%. It also reports that 18.2% of nominated DR relies on [[Behind-the-Meter Generation|onsite generation]], 79.3% of that diesel, limited to 100 hours a year ([§6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)). [[Midcontinent Independent System Operator|MISO]] enforcement included [[Voltus]]'s $10.9M penalty plus $7.1M disgorgement, [[Big River Steel]] at nearly $22M, [[Northern Indiana Public Service Company|NIPSCO]] and [[Linde]] at $66.7M, and [[Ketchup Caddy]] at about $27M ([Utility Dive](https://www.utilitydive.com/news/ferc-miso-penalties-demand-side-resource-lmr/873006/)).

The proponents: FERC held that barring sampling where interval data is not reasonably available is [[Just and Reasonable Standard|unjust and unreasonable]], pointing to specific evidence on eight named utilities and to the absence of record evidence of reliability harm. It said sampling is "less accurate" than interval data and still valid, at PJM's 90% confidence and ±10% standard, the same methodology NYISO and [[California Independent System Operator|CAISO]] use ([196 FERC ¶ 61,074](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260729-el26-4-000.pdf)). New York's DR shaved nearly 1 GW off the 2025-06-24 peak ([NYISO SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)).

Press accounts ran ahead of the order. The 4.9 GW figure appears in it only as the complainants' contention ("at least 4.9 GW considering only smart thermostat [[Demand Response|demand response]]"), which PJM disputed and the monitor called speculative, and the Commission's determination does not rest on it, despite [Canary's summary](https://www.canarymedia.com/articles/virtual-power-plants/federal-ruling-virtual-power-plants-pjm).

Where the evidence points: argument will not settle this, and event data now will. PJM called DR on nine days in 2026. I weight the Fern result heavily, knowing it is the monitor's chosen metric on one event with no penalty behind it. [[Voltus and Mission data v. PJM|EL26-4]] and the MISO penalties look opposed, but FERC is separating access to measurement from accountability for performance, and I think that is a coherent line.

### Are VPPs worth subsidizing, and how real are the GW?

For: [[Demand Side Grid Support|DSGS]]'s test delivered hundreds of MW for two hours (476 MW per Canary, more than 539 MW per Utility Dive), [[Google]] now pays for capacity with private money, and [[The Brattle Group|Brattle]] says VPPs can put downward pressure on rates ([Canary](https://www.canarymedia.com/articles/virtual-power-plants/california-guts-biggest-virtual-power-plant); [Utility Dive](https://www.utilitydive.com/news/google-voltus-vpp-virtual-power-pjm/833717/)).

Against: ERCOT's monitor opposes [[NPRR 1296]], residential DR outside the market, because it would suppress $1.5B a year in generator revenue while paying residents $30 to $50 a year for 50 to 80 hours of curtailment; it accepts ADERs only because they are dispatched in the market ([IMM, pp.14, 33-35](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). [[ISO New England|ISO-NE]] sees just 121 MW of winter peak relief from behind-the-meter batteries in 2035-36 because morning peaks and retail programs may misalign ([Utility Dive, 2026-05-19](https://www.utilitydive.com/news/iso-new-england-sees-marginal-winter-benefit-from-behind-the-meter-batterie/820641/)). PJM's monitor wants net-metered resources barred from wholesale ancillary services if paid at retail, and [[California Senate Bill 913|SB 913]] addresses [[Double Compensation|duplicate compensation]].

Where the evidence points: I found no reliable national measure of delivered [[Virtual Power Plant|VPP]] MW, so the GW claims stay unverified. The best evidence is dispatch inside a market, and there the 40% revenue ratio in ERCOT is the honest benchmark.

### How should states contract storage?

Illinois chose speed: price only, six days to approval, cheap to run, with uncapped paybacks and outage risk on the owner. It fell 438 MW short. New York scored 60/40 and took eight months, and drew 6.6 times its award ([Modo](https://modoenergy.com/research/en/pjm-miso-isc-indexed-storage-credit-results-new-york-comparison); [Modo](https://modoenergy.com/research/en/nyiso-nyserda-isc-index-storage-credit-winners-bess)). New York's monitor warns storage "remains uneconomic based on market prices" and that "large subsidies" may be needed ([NYISO SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)).

Where the evidence points: one round cannot separate design from queue timing. The [[Ameren Illinois|Ameren]] backcast shows the contract does transfer risk, since a summer of paybacks still netted positive.

### Lithium stretched longer, or novel long-duration storage?

Lithium: an 8-hour project exists and needs only more boxes, all [[New York State Energy Research and Development Authority|NYSERDA]] winners were lithium, and the four-hour premium is shrinking. Redwood argued in August 2025 that second-life EV packs could be the cheapest long-duration option, and that VC-backed firms "have little to show" ([Canary, 2025-08-06](https://www.canarymedia.com/articles/long-duration-energy-storage/second-life-ev-grid-batteries-succeed)).

Multi-day: Form holds 42 GWh of announced orders from two deals while its first commercial plant was unfinished as of spring 2026, and Google, not [[Xcel Energy|Xcel]]'s customers, carries the technology risk at [[Pine Island Battery Deal|Pine Island]]. PJM's rating gap (59% at 4 hours, 78% at 10) gives duration a measurable price, though my arithmetic above shows that price is too low to fund it.

Where the evidence points: to about eight hours, lithium wins on what is built. Past that, hyperscaler balance sheets and state mandates are the only buyers I can find.

### How damaging are FEOC and EO 14421?

Severe: [[BloombergNEF|BNEF]] expects near-term delays or cancellations, developers report slowing, and financing is harder until [[US Department of Energy|DOE]] acts ([Canary](https://www.canarymedia.com/articles/batteries/trump-emergency-order-grid-battery-growth)).

Contained: BNEF raised its 10-year forecast 30% in October anyway. Canary reported in April that [[Reshoring|onshoring]] was moving fast enough for the US to be self-sufficient in grid-storage cells and enclosures by year-end ([Canary, 2026-04-29](https://www.canarymedia.com/articles/long-duration-energy-storage/us-battery-startup-builds-factory-china)), and [[Keith Martin]] notes no clear alternative exists to solar, wind and storage this decade given gas lead times.

Where the evidence points: the text is narrower than early coverage, because the ban depends on a Secretary determination, yet its reach to installed equipment is why lenders care. Two readings need DOE's rule. Sub-69 kV connections may fall outside it, which would favor distribution-connected batteries and VPPs. And a system assembled in the US may not be "foreign-produced" under Section 5(c), even though Section 2(a)(i) reaches critical components. Whether plain cells count is the single largest open question.

### Are batteries safe enough for dense siting?

EPRI found failures per GWh fell 98% from 2018 to 2025, annual failure rates of 0.04% to 0.14% against 0.1% for oil-filled transformers, and no US injuries or deaths since April 2019 ([Utility Dive, 2026-10-13](https://www.utilitydive.com/news/battery-system-failures-fell-98-in-7-years-but-older-systems-need-special/832882/)). Opponents point to a small sample, Moss Landing burning again, fights in Oakham and Westfield, Orange County's moratorium and California's [[California Senate Bill 283|SB 283]] ([Canary](https://www.canarymedia.com/articles/batteries/us-grid-batteries-fire-risk); [Canary](https://www.canarymedia.com/articles/batteries/massachusetts-sets-big-battery-goals); [Modo](https://modoenergy.com/research/en/caiso-battery-storage-2026-things-to-watch)).

Where the evidence points: the rate data favors storage and older systems are the exposure. Siting politics do not follow rate data, so treat local opposition as a schedule risk regardless.

## What Practitioners Watch

Run two checks on any figure. Convert it to USD/kW-month and ask what share of the $4 to $6 hurdle it covers. Then compare claimed product revenue with the product's MW size: 750 MW of [[PJM Interconnection|PJM]] [[Frequency Regulation|regulation]] cannot carry a 9 to 13 GW build.

### Four signals for the next 12 months

1. December's [[Monthly Electric Generator Inventory|EIA-860M]], which shows whether the 6.1 GW December plan was real.
2. PJM regulation prices after Phase 2, which show how quickly the premium erodes, and whether the monitor's LOC fixes arrive.
3. [[US Department of Energy|DOE]]'s rule, specifically whether plain cells are in scope, and [[US Department of the Treasury|Treasury]]'s safe-harbor tables.
4. Whether PJM's 2029/30 auction, at a lower 57% rating, draws more than last time's 478 MW of battery [[Unforced Capacity|UCAP]].

### Indicators with current readings

| Indicator | Latest read | What it signals |
|---|---|---|
| [[Electric Reliability Council of Texas\|ERCOT]] queue inflow | 2.4 GW in Q3, lowest since 2020 ([Modo](https://modoenergy.com/research/en/ercot-bess-buildout-q3-2026)) | Developers responding to revenue |
| ERCOT post-agreement withdrawals | 3.4 GW in 2025-26 ([Modo](https://modoenergy.com/research/en/ercot-battery-storage-2026-things-to-watch)) | Signed projects walking away |
| ERCOT 2027 agreements with security | 5.9 GW, against 9.7 GW listed for 2025 two years ago ([Modo](https://modoenergy.com/research/en/ercot-bess-buildout-q3-2026)) | Near-term supply |
| ERCOT offers at cap and in the low band | 18% and 55% in 2025 ([IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)) | How batteries value scarcity |
| [[State of Charge\|SOC]] around peak hours | August 2026 spikes came after discharge peaked ([Modo](https://modoenergy.com/research/en/ercot-real-time-price-spikes-bess-state-of-charge-congestion-wind-forecast-august-2026)) | Energy limits replacing capacity limits |
| [[California Independent System Operator\|CAISO]] negative hours and curtailment | 66 hours in June, 4.8 GW spring average ([Modo](https://modoenergy.com/research/en/caiso-battery-storage-2026-things-to-watch)) | Charging value and midday surplus |
| PJM regulation supply | Offered-to-demand ratios of 1.34 to 1.46 in H1 2026 ([§10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)) | Room left before prices fall |
| PJM [[Top-Bottom Spread\|TB4]] by zone | $1,026 in BGE against about $300 in much of the east, June 2026 ([Modo](https://modoenergy.com/research/en/pjm-battery-storage-2026-things-to-watch)) | Where to site |
| Contract benchmarks | IL $442/MW-day; [[Southwest Power Pool\|SPP]] $8 to $10/kW-month; CAISO $11.4/kW-month; [[ISO New England\|ISO-NE]] [[Cost of New Entry\|gross CONE]] $9.31/kW-month | Contract-market floor |
| Large-load reality | [[Exelon]]'s 40% cut; ERCOT at 438+ GW of requests. A 1 GW connection needs about $50M of security against a $30B to $40B campus, too small to separate real projects ([Modo](https://modoenergy.com/research/en/ercot-data-center-buildout-forecast-october-2026)) | The load story behind the recovery case |
| DR events and performance | PJM nine days in 2026; 58.1% in Fern | The DR accreditation fight |
| Large-load trip size | 3,900 MW so far ([PJM](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/)) | Reliability case for battery buffers |
| Demonstrations | 96 MW Aurora AI Factory in Manassas, planned for late 2026 ([Utility Dive](https://www.utilitydive.com/news/data-centers-flexibility-utilities-speed-to-power/822588/)) | Whether flexibility scales |

A contract-market bottom would show up as a published ERCOT toll, or a state auction clearing under target for reasons other than queue timing. ERCOT's data lag matters too: Modo's September report settles July, so the August and September spreads have yet to test whether June's $1.11 was the floor.

### Recurring data

| Release | Cadence | What to read |
|---|---|---|
| [EIA-860M](https://www.eia.gov/electricity/data/eia860m/) | Monthly | Operating and planned batteries by [[Balancing Authority\|balancing authority]], slippage, canceled sheet |
| [EIA STEO](https://www.eia.gov/outlooks/steo/) | Monthly | Battery and demand outlook |
| [[Energy Information Administration\|EIA]] Hourly [[Hourly Electric Grid Monitor\|Grid Monitor]] (Form 930) | Hourly | Peaks and fuel mix; EIA warns values can differ from what operators report |
| [Modo public indices](https://modoenergy.com/public-indices) and benchmarks | Monthly, with settlement lag | ERCOT revenue lags about two months |
| [PJM IMM quarterly report](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf) | Quarterly; Q3 not posted by November 1 | Regulation price, LOC share, battery share, DR performance |
| Potomac State of the Market reports | Annual, mid-year | Recommendations, [[Generator Net Revenue\|net revenue]], CONE |
| [ISO-NE AMR](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf) | Annual | Battery profitability |
| [[Solar Energy Industries Association\|SEIA]]/Benchmark and [[Wood Mackenzie\|WoodMac]]/ACP monitors | Quarterly | GWh by segment, on different bases |
| [[BloombergNEF\|BNEF]] storage outlook | Semiannual | Forecast direction |
| [Modo US capital markets](https://modoenergy.com/research/en/us-bess-capital-markets-q2-2026-ercot-caiso-wecc-miso-pjm-nyiso-isone-spp) | Quarterly | Deal flow, lenders, structures |
| ERCOT MORA, GIS, [[Carbon Removal\|CDR]] | Monthly or periodic | Outage and SOC risk, queue |
| [PJM ELCC class ratings](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-bra-elcc-class-ratings.pdf) | Before each auction | Storage and DR factors |
| [EPRI BESS failure database](https://energystorage.epri.com/hub/public/en/failure-incident-database.html) | Periodic | Safety rate |

### Calendar

| Date | Event | Why it matters |
|---|---|---|
| 2026-11-01 | ISO-NE [[DER Aggregation\|DER aggregation]] rules for energy and reserves effective ([AMR, p.199](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf)) | First live test there |
| 2026-11-04 | ERCOT WMS on [[Aggregate Distributed Energy Resource\|ADER]] Phase 4 ([Modo](https://modoenergy.com/research/en/ercot-ader-pilot-home-batteries-2026)); PJM MIC on [[Surplus Interconnection Service\|surplus interconnection]] ([Canary](https://www.canarymedia.com/articles/transmission/pjm-desperately-needs-grid-batteries-is-it-finally-about-to-act)) | PJM could file as soon as April 2027 |
| 2026-11-09 | PJM DR pre-registration for 2029/30 ([PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx)) | DR supply [[Signal Energy\|signal]] |
| 2026-11-16 | PJM show-cause response or 205 filing ([196 FERC ¶ 61,214](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf)) | Large-load rules |
| 2026-11-18 | ERCOT TAC on ADER Phase 4 ([Modo](https://modoenergy.com/research/en/ercot-ader-pilot-home-batteries-2026)) | Same |
| 2026-11-25 | PJM regulation signal conversion testing window closes ([PJM](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20260824-web/item-08---tech-change-forum-report.pdf)) | Readiness for Phase 2 |
| 2026-12-01 | [[PJM Regulation Phase 2\|PJM regulation Phase 2]] ([PJM](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/mss/2026/20260810/20260810-regulation-phase-2-settlement-impacts.pdf)) | Market-size and price test |
| 2026-12-07 | ERCOT Board vote on ADER Phase 4 ([Modo](https://modoenergy.com/research/en/ercot-ader-pilot-home-batteries-2026)) | Node-level [[Behind-the-Meter Storage\|home battery]] dispatch |
| 2026-12-09 to 15, results 12-22 | PJM 2029/30 auction ([PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.pdf)) | Capacity at a 57% rating |
| By 2026-12-24 | DOE rules under [[Executive Order 14421\|EO 14421]] ([EO](https://www.govinfo.gov/content/pkg/FR-2026-08-31/pdf/2026-17843.pdf)) | Whether cells or only controls are covered |
| By 2026-12-31 | Treasury [[Prohibited Foreign Entity\|FEOC]] safe-harbor tables ([Notice 2026-15](https://www.irs.gov/pub/irs-drop/n-26-15.pdf)); [[New York State Energy Research and Development Authority\|NYSERDA]] second bulk storage RFP ([Utility Dive](https://www.utilitydive.com/news/nyserda-taps-950-mw-lithium-batteries-700-mw-renewables/831455/)) | Sourcing rules; next ISC round |
| By 2027-01-01 | Maryland Round 2 opens, awards by 2027-10-01 ([Utility Dive](https://www.utilitydive.com/news/maryland-nets-440-mw1760-mwh-in-first-bulk-energy-storage-procurement/832261/)) | Remaining 1.16 GW of the 1.6 GW program, my arithmetic |
| January 2027 | ERCOT NPRR 1188 and 1244 ([IMM, p.14](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)) | [[Locational Marginal Pricing\|Nodal pricing]] for controllable loads and wider eligibility |
| Early 2027 | California [[Demand Side Grid Support\|DSGS]] funding under a new governor ([Canary](https://www.canarymedia.com/articles/virtual-power-plants/california-guts-biggest-virtual-power-plant)) | Survival of the largest [[Virtual Power Plant\|VPP]] |
| February 2027 | Massachusetts second-solicitation selections ([Canary](https://www.canarymedia.com/articles/batteries/massachusetts-sets-big-battery-goals)) | Distribution-connected target |
| 2027-02-22 | EO 14421 Section 4 procurement recommendations due ([EO](https://www.govinfo.gov/content/pkg/FR-2026-08-31/pdf/2026-17843.pdf)) | Federal buying rules |
| March to May 2027 | [[Reliability Backstop Procurement\|PJM backstop]] window, amended proposal pending ([PJM](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/)) | New capacity route |
| April 2027 | [[Batch Zero\|ERCOT Batch Zero]] MW allocations ([Modo](https://modoenergy.com/research/en/ercot-battery-storage-2026-things-to-watch)) | Which load is real |
| 2027-06-01 | [[Midcontinent Independent System Operator\|MISO]] [[Load Modifying Resource\|LMR]] penalties start ([Utility Dive](https://www.utilitydive.com/news/ferc-miso-penalties-demand-side-resource-lmr/873006/)) | DR exit or tightening |
| 2027-07-01 | [[Pacific Gas and Electric\|PG&E]] Elkhorn planned return ([Canary](https://www.canarymedia.com/articles/batteries/vistra-moss-landing-on-fire-again)) | Safety and siting signal |
| End-2027 | PJM [[Expedited Interconnection Track]] sunset ([Modo](https://modoenergy.com/research/en/pjm-battery-storage-2026-things-to-watch)) | Fast route closes |
| 2028-02-02 | PJM DER Aggregation model effective ([§6, p.502](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)) | [[FERC Order 2222\|Order 2222]] live |
| June 2028 | [[California Public Utilities Commission\|CPUC]] [[California Senate Bill 913\|SB 913]] deadline ([Utility Dive](https://www.utilitydive.com/news/california-utilities-aggregators-and-customers-to-benefit-from-new-der-law/873048/)) | [[Distributed Energy Resource\|DER]] as RA |

## Common Misconceptions

Most errors come from treating [[Installed Capacity Rating|nameplate]], modeled or headline numbers as real money. This list is my synthesis of documented cases.

**"The units are interchangeable."** Convert first. Even simple multiplication can miss: April's $3.12/kW-month is $37,440/MW-yr, while Modo shows $38,145 ([Modo](https://modoenergy.com/research/en/ercot-battery-storage-2026-things-to-watch)). [[Top-Bottom Spread|TB4]] of $897/MW-day is a spread, not revenue.

**"Spreads are revenue."** Modeled [[PJM Interconnection|PJM]] batteries sold day ahead and missed most of the September 16 spike with real-time TB4 at a record ([Modo](https://modoenergy.com/research/en/pjm-bess-september-2026-benchmark)). In [[California Independent System Operator|CAISO]], standalone batteries had negative-revenue days 17% of the time and co-located batteries 11% ([Modo](https://modoenergy.com/research/en/caiso-battery-colocation-standalone-revenues-financing-offtake-ferc-eqr)).

**"Benchmarks are results."** [[Modeled Battery Benchmark|vBESS]] figures are what a battery "could have earned" under a model. Modo also sells forecasts, so read its index figures as benchmarks and its forecasts as vendor views.

**"[[Real-Time Co-Optimization|RTC+B]] killed [[Electric Reliability Council of Texas|ERCOT]] battery revenue."** Spreads and saturation did that. RTC+B touched a small ancillary slice, and the duration premium predates it ([Modo](https://modoenergy.com/research/en/ercot-battery-storage-2026-things-to-watch)).

**"One strong month shows a recovery."** ERCOT went from $46,264 to $15,306/MW-yr in one month. Modo's own guidance is to size on the trailing year.

**"PJM [[Frequency Regulation|regulation]] pays $136/MW, and that pays for precision."** It is per [[Effective Megawatt|effective MW]], and 97% of it was opportunity cost computed from an energy-market pricing rule. Performance averaged $0.38.

**"Queue GW is pipeline."** About 10% of CAISO projects entering the queue get built, 76% after an executed agreement, and Cluster 14 had zero completions from 97 GW ([Modo](https://modoenergy.com/research/en/caiso-battery-storage-2026-things-to-watch)). ERCOT's rate rises from 24% to 78% ([Modo](https://modoenergy.com/research/en/ercot-battery-storage-2026-things-to-watch)).

**"Fleet numbers agree."** They do not. ERCOT at end-September is 19.2 GW on [[Energy Information Administration|EIA]] and 18.7 GW on Modo, with the monitor higher still. PJM is 666 MW on EIA and 596 MW on Modo. Q1 2026 was 9.7 GWh on one tracker and 8.4 GWh on another.

**"A MW of battery is a MW of capacity."** See the rating table.

**"Batteries solve the evening peak, so gas is done."** At ERCOT's record peak gas supplied 48% ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=67906)). [[North American Electric Reliability Corporation|NERC]] says batteries are "not a complete solution for events like major winter storms" ([NERC SOR 2026](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)).

**"Peak solar equals peak stress."** [[Net Load|Net load]] peaks in the evening. ERCOT's record net load of 75,733 MW came around 8 p.m., and the prior net load record of 68,398 MW was set on a February morning ([Grid Status](https://blog.gridstatus.io/ercot-record-july-2026/)).

**"ERCOT is simply bigger than California."** By MW, yes. By energy CAISO has nearly double, 59.7 against 31.7 GWh.

**"[[FERC Order 2222|Order 2222]] is done."** It was issued in 2020 and is not live in PJM or [[Midcontinent Independent System Operator|MISO]].

**"[[Federal Energy Regulatory Commission|FERC]] found PJM is losing 4.9 GW, and that sampling is as good as meters."** The order records 4.9 GW as a contested complainant figure and calls sampling less accurate but valid. It also left the replacement rate to a [[Paper Hearing|paper hearing]] ([196 FERC ¶ 61,074](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260729-el26-4-000.pdf)).

**"[[Virtual Power Plant|VPP]] GW equals firm capacity."** ADERs count both directions, 9 GW of the 16.8 GW offer is HVAC on a one-hour peak-shift basis, and [[Renew Home]]'s own figure differs by source, 4 GW controllable against about 9 GW ([Utility Dive](https://www.utilitydive.com/news/google-virtual-power-plant-vpp-pge/830036/)).

**"[[Demand Response|Demand response]] means a factory turning off."** PJM's 2026/27 nominated MW is 43.3% industrial, but schools are 10.4% and residential 4.9% across 9,040 locations, and 18.2% uses [[Behind-the-Meter Generation|onsite generation]], mostly diesel ([§6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)).

**"Crypto is flexible, so it helps the market."** In ERCOT much of it self-curtails outside [[Security-Constrained Economic Dispatch|SCED]], which forces more reserves, and controllable load resources are just 240 MW ([IMM, pp.14, 30-31](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

**"[[One Big Beautiful Bill Act|OBBBA]] killed storage credits."** It protected them relative to wind and solar, added sourcing limits, and ended the [[Internal Revenue Code Section 25D|25D]] homeowner credit.

**"[[Executive Order 14421|EO 14421]] banned Chinese batteries."** The text requires a Secretary determination and allows licensing, mitigation and pre-qualified lists. The risk is uncertainty and reach to installed equipment.

**"Long duration means novel chemistry."** The first major US 8-hour battery is lithium.

**"California's [[Capacity Market|capacity market]] has a price."** RA is bilateral and price data are sparse. Modo's published series ends in September 2024.

**"PJM set an all-time record at 162.6 GW."** That is a record in EIA's hourly series. PJM's own numbers differ in both directions.

**"Pre-2026 ERCOT load comparisons are clean."** The definition changed with RTC+B ([Yes Energy](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb)).

## Go Deeper

- [ERCOT IMM 2025 State of the Market](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). The best single account of batteries in a merchant market, from the first ancillary boom to saturation.
- [PJM IMM Q2 2026, Section 10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf) and [Section 6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf). [[Frequency Regulation|Regulation]] and [[Demand Response|demand response]] at the level of formulas, tables and specific complaints.
- [PJM Regulation Phase 2 settlement deck](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/mss/2026/20260810/20260810-regulation-phase-2-settlement-impacts.pdf). The exact credit and charge equations in 18 slides.
- [Modo tolling explainer](https://modoenergy.com/research/en/battery-bess-offtake-tolling-agreements-route-market-contracts-ercot-explainer-part-one). The clearest public taxonomy of how battery risk gets sold.
- [Butters, Dorsey and Gowrisankaran 2025](https://doi.org/10.3982/ecta20411). The reference equilibrium study of what storage does to prices and to its own value.
- [196 FERC ¶ 61,074](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260729-el26-4-000.pdf). Read the order and the [[David LaCerte|LaCerte]] dissent together for the measurement fight in its strongest form.
- [EO 14421](https://www.govinfo.gov/content/pkg/FR-2026-08-31/pdf/2026-17843.pdf) and [IRS Notice 2026-15](https://www.irs.gov/pub/irs-drop/n-26-15.pdf). Primary text beats any summary here, because the conditions are the story.
- [EIA-860M](https://www.eia.gov/electricity/data/eia860m/). Tabulate it yourself. It takes minutes and settles most fleet arguments.
- [Duke, Rethinking Load Growth](https://nicholasinstitute.duke.edu/publications/rethinking-load-growth). The paper that started the [[Flexible Data Center|flexible data center]] debate. I could confirm only its headline figure.

## Sources

[[Modo Energy]] is a commercial benchmark vendor that also sells forecasts. Its public pages are often the only dated revenue series, so I treat its indices as benchmarks and its forecasts as vendor views, and several of its pages are partly gated. All [[Monthly Electric Generator Inventory|EIA-860M]] tabulations are mine. [[PJM Interconnection|PJM]] monitor page numbers are printed page numbers.

Read limits, as of 2026-11-01. [[Federal Energy Regulatory Commission|FERC]]'s site returned 403, so FERC orders were read from copies on PJM's site. The [[Potomac Economics]] host refused connections during this synthesis, and PJM Inside Lines, [[Electric Reliability Council of Texas|ERCOT]], NYISO and [[California Independent System Operator|CAISO]] pages could not be reached, so items from those hosts rest on the project's research notes and were not re-read. [[North American Electric Reliability Corporation|NERC]], [[Lazard]], Orrick, the PJM auction schedule and the [[California Assembly Bill 2369|AB 2369]] analysis were likewise carried from sibling notes. [[RTO Insider]] items are headline-level because of its paywall. The [[Tesla]] figure comes from a search summary of the cited article, whose headline I could open. Papers were read at abstract level. Turkish rules come from this repo's calculation notes and were not re-read.

Rules, orders and statutes

1. [[FERC Order 745]], [[Demand Response]] Compensation in Organized Wholesale Energy Markets, Federal Register, 2011-03-24. https://www.govinfo.gov/content/pkg/FR-2011-03-24/html/2011-6490.htm
2. [[FERC Order 841]], Electric Storage Participation in [[Regional Transmission Organization|RTO]] and [[Independent System Operator|ISO]] Markets, Federal Register, 2018-03-06. https://www.govinfo.gov/content/pkg/FR-2018-03-06/html/2018-03708.htm
3. [[FERC Order 2222]], Participation of [[Distributed Energy Resource]] Aggregations, Federal Register, 2020-10-21. https://www.govinfo.gov/content/pkg/FR-2020-10-21/html/2020-20973.htm
4. FERC, [[Voltus and Mission data v. PJM|196 FERC ¶ 61,074]], Voltus and Mission:data v. PJM, EL26-4, 2026-07-29, with [[David LaCerte|LaCerte]] dissent. https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260729-el26-4-000.pdf
5. FERC, 196 FERC ¶ 61,214, order in the PJM show-cause docket, [[Large Load Show-Cause Orders|EL26-67]], 2026-09-21. https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf
6. FERC, [[Interim Resource Adequacy Service|197 FERC ¶ 61,019]], order on the Interim Resource Adequacy Service, ER26-3515, 2026-10-09. https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf
7. [[One Big Beautiful Bill Act|Public Law 119-21]] (OBBBA), 2025-07-04. https://www.govinfo.gov/content/pkg/PLAW-119publ21/pdf/PLAW-119publ21.pdf
8. 26 USC [[Clean Electricity Investment Credit|48E]], Clean electricity investment credit, Cornell LII. https://www.law.cornell.edu/uscode/text/26/48E
9. 26 USC [[Clean Electricity Production Credit|45Y]], Clean electricity production credit, Cornell LII. https://www.law.cornell.edu/uscode/text/26/45Y
10. [[IRS Notice 2026-15]], interim guidance on material assistance from prohibited foreign entities. https://www.irs.gov/pub/irs-drop/n-26-15.pdf
11. [[Executive Order 14421]], Federal Register, 2026-08-31. https://www.govinfo.gov/content/pkg/FR-2026-08-31/pdf/2026-17843.pdf
12. [[Texas Senate Bill 6|Texas SB 6]], 89th Legislature, enrolled version. https://capitol.texas.gov/tlodocs/89R/billtext/html/SB00006F.htm
13. California Assembly analysis of AB 2369, April 2026. https://autl.assembly.ca.gov/system/files/2026-04/ab-2369-rogers.pdf

Market monitors

14. Potomac Economics, 2025 State of the Market Report for the ERCOT Electricity Markets, June 2026. https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
15. Potomac Economics, 2025 State of the Market Report for the [[New York Independent System Operator|New York ISO]] Markets, 2026-05-19. https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf
16. Potomac Economics, 2025 State of the Market Report for the [[Midcontinent Independent System Operator|MISO]] Electricity Markets, July 2026. https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf
17. [[ISO New England|ISO-NE]] Internal [[Independent Market Monitor|Market Monitor]], 2025 Annual Markets Report. https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf
18. [[Monitoring Analytics]], Q2 2026 State of the Market Report for PJM, Section 6, Demand Response. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf
19. Monitoring Analytics, Q2 2026 State of the Market Report for PJM, Section 10, [[Ancillary Service|Ancillary Services]]. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf
20. Monitoring Analytics, Analysis of the 2028/2029 [[Reliability Pricing Model|RPM]] [[Base Residual Auction]], Part A, 2026-10-30. https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf

RTO and reliability documents

21. PJM, [[Effective Load Carrying Capability|ELCC]] Class Ratings for the [[2028-2029 Base Residual Auction|2028/2029 BRA]]. https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/28-29-bra-elcc-class-ratings.pdf
22. PJM, ELCC Class Ratings for the [[2029-2030 Base Residual Auction|2029/2030 BRA]]. https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-bra-elcc-class-ratings.pdf
23. PJM, 2028/2029 Base Residual Auction Report. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf
24. PJM, 2029/2030 Planning Period Parameters report, 2026-09-03. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf
25. PJM, RPM auction schedule, PDF. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.pdf
26. PJM, RPM auction schedule, workbook. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx
27. PJM, [[PJM Regulation Phase 2|Regulation Redesign Phase 2]], Market Settlements Subcommittee, 2026-08-10, updated 2026-10-28. https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/mss/2026/20260810/20260810-regulation-phase-2-settlement-impacts.pdf
28. PJM, Tech Change Forum report to the Members Committee, 2026-08-24. https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20260824-web/item-08---tech-change-forum-report.pdf
29. PJM Inside Lines, Providing reliable electricity in a new reality, 2026-10-15. https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/
30. PJM Inside Lines, PJM accepts first [[Expedited Interconnection Track]] projects. https://insidelines.pjm.com/pjm-accepts-first-expedited-interconnection-track-projects/
31. PJM Inside Lines, PJM and FERC focus on large-load challenges at tech conference. https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/
32. PJM Inside Lines, PJM files amended Reliability Backstop proposal. https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/
33. ISO-NE, Order No. 2222 Key Project. https://www.iso-ne.com/committees/key-projects/order-no-2222-key-project/
34. NERC, State of Reliability 2026 Overview. https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf

[[Energy Information Administration|EIA]]

35. EIA, Form EIA-860M, September 2026 file. https://www.eia.gov/electricity/data/eia860m/xls/september_generator2026.xlsx
36. EIA, Preliminary Monthly Electric Generator Inventory. https://www.eia.gov/electricity/data/eia860m/
37. EIA, [[Short-Term Energy Outlook]]. https://www.eia.gov/outlooks/steo/
38. EIA, Solar generation in CAISO surpassed natural gas in the first five months of 2026, June 2026. https://www.eia.gov/todayinenergy/detail.php?id=67784
39. EIA, Hourly [[Peak Demand|peak load]] in ERCOT set a new record, exceeding 91 GW on July 22. https://www.eia.gov/todayinenergy/detail.php?id=67906
40. EIA, [[Battery Energy Storage System|Battery storage]] capacity averaged 70% growth over the last three years, 2026-08-07. https://www.eia.gov/todayinenergy/detail.php?id=67925
41. EIA, PJM, ERCOT, and [[Southwest Power Pool|SWPP]] all set peak load records this summer, 2026-10-15. https://www.eia.gov/todayinenergy/detail.php?id=68305
42. EIA, The share of solar generation with [[Co-Located Storage|co-located battery]] storage is increasing, 2026-10-30. https://www.eia.gov/todayinenergy/detail.php?id=68384

Modo Energy

43. Part 1: The state of battery offtake and [[Tolling Agreement|tolling]] agreements in ERCOT, 2025-09-04. https://modoenergy.com/research/en/battery-bess-offtake-tolling-agreements-route-market-contracts-ercot-explainer-part-one
44. Part 2: How to price a BESS tolling agreement, 2025-09-05. https://modoenergy.com/research/en/pricing-tolling-agreements-guide-ercot-part-two-futures-revenue-forecast-irr
45. An investor's guide to co-located versus standalone batteries in CAISO, 2025-12-17. https://modoenergy.com/research/en/caiso-battery-colocation-standalone-revenues-financing-offtake-ferc-eqr
46. Why were ERCOT battery revenues so low in 2025?, 2026-02-03. https://modoenergy.com/research/en/why-were-ercot-battery-revenues-so-low-in-2025-weather-energy-arbitrage-builodout
47. SPP: How much do batteries earn from capacity contracts?, 2026-04-08. https://modoenergy.com/research/en/spp-battery-capacity-contract-price-bess-bilateral-resource-adequacy-hyperscaler-nextera-google
48. ERCOT battery storage in 2026: 7 things to watch, 2026-07-14. https://modoenergy.com/research/en/ercot-battery-storage-2026-things-to-watch
49. CAISO battery storage in 2026: 8 things to watch, 2026-07-23. https://modoenergy.com/research/en/caiso-battery-storage-2026-things-to-watch
50. U.S. BESS Capital Markets Report, Q2 2026, 2026-07-31. https://modoenergy.com/research/en/us-bess-capital-markets-q2-2026-ercot-caiso-wecc-miso-pjm-nyiso-isone-spp
51. PJM battery storage in 2026: 8 things owners, lenders, and operators need to watch, 2026-08-04. https://modoenergy.com/research/en/pjm-battery-storage-2026-things-to-watch
52. ERCOT August 2026 BESS benchmark, 2026-09-02. https://modoenergy.com/research/en/ercot-august-2026-benchmark-battery-bess-revenues-tb-spreads
53. ERCOT: breaking down Real-Time price spikes on August 23 and 26, 2026-09-02. https://modoenergy.com/research/en/ercot-real-time-price-spikes-bess-state-of-charge-congestion-wind-forecast-august-2026
54. 2026 Capex Survey, 2026-09-09. https://modoenergy.com/research/en/global-battery-capex-september-2026-research
55. Model your own tolls, swaps, revenue shares, and floors in the ERCOT forecast, 2026-09-11. https://modoenergy.com/research/en/whats-new-ercot-forecast-offtake-revenue-contracts
56. Swaps, Tolls, and [[Resource Adequacy]]: the state of battery offtakes in California, 2026-09-23. https://modoenergy.com/research/en/caiso-offtake-resource-adequacy-swaps-tolls
57. NYISO: [[New York State Energy Research and Development Authority|NYSERDA]] announces the winners of its first [[Index Storage Credit]] solicitation, 2026-09-24. https://modoenergy.com/research/en/nyiso-nyserda-isc-index-storage-credit-winners-bess
58. Can data centers curtail power without causing downtime?, 2026-09-28. https://modoenergy.com/research/en/us-data-center-curtailment-reliability
59. ERCOT September 2026 BESS benchmark, 2026-10-01. https://modoenergy.com/research/en/ercot-september-2026-benchmark-battery-bess-revenues-tb-spreads
60. SPP September 2026: Battery revenue potential fell to $12.3/kW, 2026-10-02. https://modoenergy.com/research/en/spp-bess-revenue-september-2026-benchmark
61. PJM in September 2026: a shortage lifted Real-Time [[Top-Bottom Spread|TB4]] spreads to $897/MW-day, 2026-10-07. https://modoenergy.com/research/en/pjm-bess-september-2026-benchmark
62. ISONE September 2026 benchmark, 2026-10-07. https://modoenergy.com/research/en/isone-bess-september-2026-benchmark
63. MISO September 2026 benchmark, 2026-10-07. https://modoenergy.com/research/en/miso-bess-september-2026-benchmark
64. NYISO in September 2026, 2026-10-07. https://modoenergy.com/research/en/nyiso-bess-september-2026-reference-price
65. CAISO: BESS revenues fell to $2.25/kW in September 2026, 2026-10-14. https://modoenergy.com/research/en/caiso-bess-revenues-september-2026-battery-storage-report
66. ERCOT BESS buildout, Q3 2026, 2026-10-19. https://modoenergy.com/research/en/ercot-bess-buildout-q3-2026
67. ERCOT [[Data Center|data center]] buildout forecast, October 2026, 2026-10-21. https://modoenergy.com/research/en/ercot-data-center-buildout-forecast-october-2026
68. ERCOT Market Outlook, October 2026, 2026-10-21. https://modoenergy.com/research/en/ercot-market-outlook-q3-2026-bess-revenue-demand-generation-capacity-prices-october
69. CAISO Cluster 16 results, 2026-10-26. https://modoenergy.com/research/en/caiso-cluster-study-16-results-battery-solar-buildout
70. Illinois vs. New York: Same storage credit, different risk, 2026-10-28. https://modoenergy.com/research/en/pjm-miso-isc-indexed-storage-credit-results-new-york-comparison
71. ERCOT's [[Aggregate Distributed Energy Resource|ADER pilot]]: how home batteries operate in the wholesale market, 2026-10-29. https://modoenergy.com/research/en/ercot-ader-pilot-home-batteries-2026
72. Modo Energy, Indices and Benchmarks. https://modoenergy.com/public-indices

Utility Dive

73. [[Fluence Energy]] signs master supply agreements with two major hyperscalers, 2026-05-12. https://www.utilitydive.com/news/fluence-energy-signs-master-supply-agreements-with-two-major-hyperscalers/820016/
74. ISO New England sees marginal winter benefit from behind-the-meter batteries, 2026-05-19. https://www.utilitydive.com/news/iso-new-england-sees-marginal-winter-benefit-from-behind-the-meter-batterie/820641/
75. US energy storage installations hit Q1 record, up 32% year over year: [[Solar Energy Industries Association|SEIA]], 2026-05-26. https://www.utilitydive.com/news/us-energy-storage-installations-hit-q1-record-up-32-year-over-year-seia/821133/
76. US sees record Q1 2026 energy storage installations amid rosy outlook, 2026-06-23. https://www.utilitydive.com/news/us-sees-record-q1-2026-energy-storage-installations-amid-rosy-outlook/823547/
77. Three home energy providers offer 16.8 GW of distributed capacity to utilities, 2026-06-24. https://www.utilitydive.com/news/3-home-energy-providers-offer-168-gw-of-distributed-capacity-to-utilities/823676/
78. Data centers are ready to negotiate flexibility for speed, 2026-06-26. https://www.utilitydive.com/news/data-centers-flexibility-utilities-speed-to-power/822588/
79. Can zinc-based batteries scale into the US storage buildout?, 2026-06-30. https://www.utilitydive.com/news/can-zinc-based-batteries-scale-into-us-storage-buildout/824136/
80. Massachusetts utilities ink contracts for 4.5 GWh of energy storage, 2026-07-07. https://www.utilitydive.com/news/massachusetts-utilities-dpu-contracts-energy-storage/824614/
81. Illinois approves [[Commonwealth Edison]] [[Virtual Power Plant|VPP]] under new clean energy law, 2026-07-08. https://www.utilitydive.com/news/illinois-approves-commonwealth-edison-vpp-under-new-clean-energy-law/824723/
82. [[ESS Tech]] launches 1.2-MWh [[Sodium-Ion Battery|sodium-ion battery]] building block system, 2026-07-14. https://www.utilitydive.com/news/ess-tech-launches-12-mwh-sodium-ion-battery-building-block-system/825204/
83. [[Exelon]] [[Computational Load|data center load]] and New Jersey battery earnings coverage, 2026-07-31. https://www.utilitydive.com/news/exelon-data-center-load-new-jersey-battery-earnings/826686/
84. California DER wholesale market participation could grow 2+ GW from CAISO accounting change, 2026-08-05. https://www.utilitydive.com/news/california-der-wholesale-market-participation-could-grow-2-gw-from-caiso/827122/
85. [[Sunrun]] earnings coverage, 2026-08-10. https://www.utilitydive.com/news/sunrun-rooftop-solar-battery-earnings/827458/
86. [[Google]] bankrolls [[Pacific Gas and Electric|PG&E]] virtual power plant, 2026-09-10. https://www.utilitydive.com/news/google-virtual-power-plant-vpp-pge/830036/
87. NYSERDA taps 950 MW of lithium batteries and 700 MW of renewables, 2026-09-28. https://www.utilitydive.com/news/nyserda-taps-950-mw-lithium-batteries-700-mw-renewables/831455/
88. Maryland nets 440 MW/1,760 MWh in first bulk energy storage procurement, 2026-10-06. https://www.utilitydive.com/news/maryland-nets-440-mw1760-mwh-in-first-bulk-energy-storage-procurement/832261/
89. 4-hour storage cheaper than gas peakers across global markets: [[Wood Mackenzie|WoodMac]], 2026-10-08. https://www.utilitydive.com/news/4-hour-storage-cheaper-than-gas-peakers-across-global-markets-woodmac/832489/
90. Power system plans to meet large-load demand miss near-term solutions: analysts, 2026-10-08. https://www.utilitydive.com/news/power-system-plans-to-meet-large-load-demand-miss-near-term-solutions-some/832508/
91. FERC rejects PJM's large-load services, 2026-10-12. https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/
92. Battery system failures fell 98% in 7 years, but older systems need special care, 2026-10-13. https://www.utilitydive.com/news/battery-system-failures-fell-98-in-7-years-but-older-systems-need-special/832882/
93. Google supersizes PJM virtual power plant to more than 1 GW, 2026-10-22. https://www.utilitydive.com/news/google-voltus-vpp-virtual-power-pjm/833717/
94. [[BloombergNEF|BNEF]] ups US energy storage deployment forecast by 30%, 2026-10-27. https://www.utilitydive.com/news/bnef-ups-us-energy-storage-deployment-forecast-by-30/872870/
95. FERC approves tougher MISO penalties for nonperforming demand-side resources, 2026-10-28. https://www.utilitydive.com/news/ferc-miso-penalties-demand-side-resource-lmr/873006/
96. California utilities, aggregators and customers to benefit from new DER laws, 2026-10-28. https://www.utilitydive.com/news/california-utilities-aggregators-and-customers-to-benefit-from-new-der-law/873048/

Canary Media

97. Used EV batteries could upend the race for [[Long-Duration Energy Storage|long-duration storage]], 2025-08-06. https://www.canarymedia.com/articles/long-duration-energy-storage/second-life-ev-grid-batteries-succeed
98. A novel long-duration storage project is coming to California, 2026-01-08. https://www.canarymedia.com/articles/long-duration-energy-storage/novel-energy-storage-project-california
99. Gigantic [[Form Energy]] battery to power Google data center, 2026-02-24. https://www.canarymedia.com/articles/batteries/gigantic-form-energy-battery-google-minnesota
100. [[Crusoe]] taps two novel battery technologies for AI buildout, 2026-03-25. https://www.canarymedia.com/articles/batteries/crusoe-taps-novel-battery-technologies-ai-buildout
101. US battery startup builds factory in China, 2026-04-29. https://www.canarymedia.com/articles/long-duration-energy-storage/us-battery-startup-builds-factory-china
102. Pioneering grid battery nudges California closer to its goals, 2026-06-08. https://www.canarymedia.com/articles/long-duration-energy-storage/pioneering-grid-battery-california
103. [[Base Power]] brings cheap batteries to PJM residents, 2026-06-24. https://www.canarymedia.com/articles/batteries/base-power-cheap-batteries-pjm
104. Tesla, Sunrun, [[Renew Home]] team up on massive 16 GW offer, 2026-06-24. https://www.canarymedia.com/articles/virtual-power-plants/tesla-sunrun-renewhome-vpp
105. Federal ruling hands virtual power plants a win in PJM, 2026-08-13. https://www.canarymedia.com/articles/virtual-power-plants/federal-ruling-virtual-power-plants-pjm
106. Arizona is having a grid battery growth spurt, 2026-08-24. https://www.canarymedia.com/articles/batteries/arizona-grid-battery-growth
107. California declines to fund its biggest virtual power plant, 2026-09-01. https://www.canarymedia.com/articles/virtual-power-plants/california-guts-biggest-virtual-power-plant
108. Trump emergency order casts uncertainty over grid batteries, 2026-09-10. https://www.canarymedia.com/articles/batteries/trump-emergency-order-grid-battery-growth
109. [[xAI]] has quietly built a massive battery at its Memphis data center, 2026-09-11. https://www.canarymedia.com/articles/batteries/xai-massive-battery-memphis-data-center
110. [[Vistra]]'s Moss Landing grid battery is on fire yet again, 2026-09-18. https://www.canarymedia.com/articles/batteries/vistra-moss-landing-on-fire-again
111. A fight between [[Consolidated Edison|Con Ed]] and developers is slowing NYC's batteries, 2026-09-22. https://www.canarymedia.com/articles/batteries/con-edison-battery-developer-fight-nyc
112. Will New York's 1 GW storage contracts finally break through?, 2026-09-28. https://www.canarymedia.com/articles/batteries/new-york-torage-contracts-big-battery
113. [[Gavin Newsom|Newsom]] finally says yes to virtual power plants, 2026-10-01. https://www.canarymedia.com/articles/virtual-power-plants/newsom-yes-to-virtual-power-plants
114. A new class of batteries helps data centers play nice with the grid, 2026-10-15. https://www.canarymedia.com/articles/data-centers/on-energy-ups-battery-grid-interruption
115. Illinois needs batteries. Will a new incentive program deliver?, 2026-10-19. https://www.canarymedia.com/articles/batteries/illinois-storage-procurement-incentives-results
116. Google plans big virtual power plant in energy-strapped PJM grid, 2026-10-22. https://www.canarymedia.com/articles/virtual-power-plants/google-plans-big-virtual-power-plant-in-energy-strapped-pjm-grid
117. As US grid batteries surge, risk of fires plummets, 2026-10-23. https://www.canarymedia.com/articles/batteries/us-grid-batteries-fire-risk
118. Massachusetts sets big battery goals, 2026-10-26. https://www.canarymedia.com/articles/batteries/massachusetts-sets-big-battery-goals
119. PJM desperately needs grid batteries, 2026-10-29. https://www.canarymedia.com/articles/transmission/pjm-desperately-needs-grid-batteries-is-it-finally-about-to-act

Other analysts and press

120. [[Grid Status]], Batteries Boom but Solar Slides in CAISO, 2026-06-10. https://blog.gridstatus.io/batteries-boom-but-solar-slides-in-caiso/
121. Grid Status, Another Record Bites the Dust, 2026-08-03. https://blog.gridstatus.io/ercot-record-july-2026/
122. [[Yes Energy]], 6 Months in Review: ERCOT [[Real-Time Co-Optimization|RTC+B]] Insights and Trends, 2026-07-23. https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb
123. Lazard, [[Lazard LCOE+|LCOE+]] v19, July 2026. https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf
124. Latitude Media, Report: Only 3% of data centers will shift power demand by 2030, 2026-10-29. https://www.latitudemedia.com/news/report-only-3-of-data-centers-will-shift-power-demand-by-2030/
125. Orrick, FERC Show Cause Orders [[Signal Energy|Signal]] Broad Reform to [[Large Load Interconnection]] Policies, July 2026. https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies
126. [[Nicholas Institute for Energy, Environment & Sustainability|Duke Nicholas Institute]], Rethinking [[Load Growth]], February 2025. https://nicholasinstitute.duke.edu/publications/rethinking-load-growth
127. [[Electric Power Research Institute|EPRI]], Battery Energy Storage System Failure Incident Database. https://energystorage.epri.com/hub/public/en/failure-incident-database.html
128. Energy-Storage.news, Tesla Q3 2026 energy storage revenues fall despite second-highest quarterly deployments, 2026-10-23. https://www.energy-storage.news/tesla-q3-2026-energy-storage-revenues-fall-despite-second-highest-quarterly-deployments/
129. RTO Insider, FERC Permits 2030 Finish Date for MISO Order 2222 Compliance, 2025-01-17. https://www.rtoinsider.com/95916-ferc-finish-date-miso-order-2222-compliance/
130. RTO Insider, FERC Rejects [[Voltus]] Appeal for Interim MISO Order 2222 Compliance, 2025-07-14. https://www.rtoinsider.com/110010-ferc-rejects-voltus-appeal-for-2222-compliance/
131. RTO Insider, FERC Tech Conference Explores the Nitty Gritty of [[Flexible Data Center|Data Center Flexibility]], 2026-10-21. https://www.rtoinsider.com/149155-ferc-tech-conference-explores-nitty-gritty-data-center-flexibility/

Papers

132. Butters, Dorsey and Gowrisankaran, Soaking Up the Sun: Battery Investment, Renewable Energy, and Market Equilibrium, Econometrica, 2025. https://doi.org/10.3982/ecta20411
133. Li, Battery [[Battery Cannibalization|storage cannibalization]] of price spreads in the Electric Reliability Council of Texas, Energy Economics, 2026. https://doi.org/10.1016/j.eneco.2026.109588
134. Li, Battery Storage Cannibalization of Price Spreads in ERCOT, SSRN working paper, 2026. https://doi.org/10.2139/ssrn.6545776
135. Li, Collinear by Construction: Why Battery Cannibalization Cannot Be Identified from Price Spreads, SSRN preprint, 2026. https://doi.org/10.2139/ssrn.6907297

Turkish rules

136. Yan Hizmetler Yönetmeliği, Resmî Gazete 30252, 2017-11-26. https://www.resmigazete.gov.tr/eskiler/2017/11/20171126-8.htm
137. Resmî Gazete 32755, 2024-12-17, Talep Tarafı Katılımı Hizmeti, Art. 31/B to 31/G. https://www.resmigazete.gov.tr/eskiler/2024/12/20241217-24.htm
138. Resmî Gazete 33122, 2025-12-29, Art. 28 refund formula. https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-3.htm
139. [[Energy Market Regulatory Authority of Turkey|EPDK]] Decision 14029, KÜPST parameters, 2025-12-29. https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-18.pdf
140. Resmî Gazete 33405, 2026-10-19, changes to Talep Tarafı Katılımı. https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-4.htm
141. EPDK Decision 14907, KÜPST parameters from 2026-11-01, 2026-10-19. https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf
142. [[Turkish Capacity Mechanism Regulation|Elektrik Piyasası Kapasite Mekanizması Yönetmeliği]], consolidated text. https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf
