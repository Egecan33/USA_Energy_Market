---
type: concept
title: Day-Ahead Market
aliases:
- DAM
- day-ahead energy market
pillars:
- grid-fundamentals
- regional-markets
- wholesale-design
tags:
- pillar/grid-fundamentals
- pillar/regional-markets
- pillar/wholesale-design
status: draft
created: '2026-11-02'
updated: '2026-12-28'
as_of: '2026-12-28'
sources:
- https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf
- https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf
- https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip
- https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf
- https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf
- https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip
- https://www.ecfr.gov/current/title-18/section-35.28
- https://www.ecfr.gov/current/title-18/section-35.34
- https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf
- https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
- https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf
- https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf
- https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf
---

> The forward market that clears bids and offers the day before delivery and sets financially binding schedules and prices.

The day-ahead market is an auction held the day before power flows. It fixes a price and a MW schedule for every hour and location of the next day. Those schedules are contracts: in [[PJM Interconnection|PJM]]'s words they "represent binding financial commitments" ([Manual 11 rev. 138, §2.1.4, PDF p.20](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)). The [[Real-Time Market|real-time market]] then prices only the difference between what was scheduled and what happened. It matters for two reasons. Most energy in most [[Organized Wholesale Market|organized markets]] settles at this price, more than 90% of real-time load outside [[Electric Reliability Council of Texas|ERCOT]] by one monitor's count ([ERCOT IMM 2025 SOM, PDF p.72](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). And in the markets with [[Security-Constrained Unit Commitment|unit commitment]], this run decides which slow plants will be warm tomorrow.

This note covers the auction and its settlement. The pricing algebra is in [[Locational Marginal Pricing]], and the traders who close the gap to real time are in [[Virtual Bidding]].

## How It Works

1. **Bids and offers arrive by a morning deadline.** Generators offer a price curve plus start-up and no-load costs. [[Load-Serving Entity|Load-serving entities]] bid the MWh they want to lock in, at any price or up to a limit. Traders add [[Increment Offer|increment offers]] (virtual supply), [[Decrement Bid|decrement bids]] (virtual demand) and, in PJM, [[Up-to Congestion Transaction|up-to congestion]] bids, which exist only day-ahead ([M11 §2.3.2, PDF p.24](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)).
2. **One optimization clears all 24 hours.** It chooses which units to start and how much each runs at least cost, subject to transmission limits and [[Operating Reserve|reserves]]. It balances against the demand that was *bid*, not against the operator's forecast. ISO-NE is a partial exception, covered below.
3. **Prices and schedules post early in the afternoon.** In PJM the schedule comes from a dispatch run and the price from a separate [[Pricing Run|pricing run]].
4. **The operator checks the result against its own forecast.** A [[Reliability Unit Commitment|reliability commitment]] adds units if the auction left too few. PJM's minimizes start-up and no-load cost, not total cost ([M11 §2.3.1, PDF p.23](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)). Units added this way often need [[Uplift|uplift]].
5. **Real time settles the deviations** under the [[Two-Settlement System|two-settlement system]].

The clock, as of 2026-12-28. All gates are on the day before delivery.

| Market | Gate closes | Results due | Source |
|---|---|---|---|
| [[New York Independent System Operator\|NYISO]] | 5:00 a.m. Eastern | 11:00 a.m. | [MST §4.2.1.1, §4.2.5, PDF pp.107, 123](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| [[Southwest Power Pool\|SPP]] | 9:30 a.m. Central | 1:00 p.m., prices after | [Protocols v121, PDF pp.160-161](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) |
| [[ISO New England\|ISO-NE]] | 10:30 a.m. Eastern | 1:30 p.m. | [Market Rule 1 III.1.10.1A, III.1.10.8(b), PDF pp.74, 93](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) |
| [[Midcontinent Independent System Operator\|MISO]] | 10:30 a.m. Eastern | 1:30 p.m.; ex-post prices by 4:30 p.m. | [BPM-002 r27, Exhibit 2-1, redline PDF p.37](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) |
| [[PJM Interconnection\|PJM]] | 11:00 a.m. Eastern | before 1:30 p.m. | [M11 §2.3.1, PDF pp.22-23](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf) |
| [[Electric Reliability Council of Texas\|ERCOT]], [[California Independent System Operator\|CAISO]] | not confirmed | not confirmed | sites did not open from the research machine |

The afternoon deadline matters to gas plants. The Timely [[Nomination Cycle|nomination cycle]] closes at 1:00 p.m. Central ([[FERC Order 809]]), so a 1:30 p.m. Eastern posting leaves 30 minutes to buy and nominate fuel. NYISO's 11:00 a.m. leaves three hours, and SPP's 1:00 p.m. Central lands on the deadline itself. This is the core of [[Gas-Electric Coordination|gas-electric coordination]].

**Who must take part differs.** PJM requires every generator with a capacity commitment to submit a schedule, "even if it is self-scheduled or unavailable due to outage" ([M11 §2.1.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)). ERCOT's market is "a voluntary financial market that creates no physical obligations" ([ERCOT IMM 2025 SOM, PDF p.72](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

**Federal rules do not plainly require one.** The federal [[Regional Transmission Organization|RTO]] rule asks for a real-time [[Real-Time Market|balancing market]] ([18 CFR 35.34(k)(4)(iii)](https://www.ecfr.gov/current/title-18/section-35.34)). The day-ahead market appears in rules on how it must behave where a tariff has one, such as [18 CFR 35.28(g)(1)(ii)](https://www.ecfr.gov/current/title-18/section-35.28). I searched only those two sections, not every order.

## How It Is Calculated

**Clearing.** In simplified form, for one hour $h$ within the 24-hour problem:

$$
\max \; \sum_b B_b\,d_b + \sum_v B_v\,x^{DEC}_v - \sum_w O_w\,x^{INC}_w - \sum_g \left[ C_g(p_g) + NL_g\,u_g + SU_g\,s_g \right]
$$

$$
\text{s.t.}\quad \sum_g p_g + \sum_w x^{INC}_w = \sum_b d_b + \sum_v x^{DEC}_v + L \quad (\lambda), \qquad -\bar F_k \le F_k \le \bar F_k \quad (\mu_k)
$$

- $d_b$, $B_b$: cleared MW and bid price (USD/MWh) of demand bid $b$. A fixed bid is a constant.
- $x^{DEC}_v$, $x^{INC}_w$: cleared virtual demand and supply in MW, at bid $B_v$ and offer $O_w$ in USD/MWh.
- $p_g$: MW from generator $g$. $C_g$ is its offer curve in USD/h, $NL_g$ no-load cost in USD/h, $SU_g$ [[Start-Up Cost|start-up cost]] in USD per start. $u_g$ and $s_g$ are 0 or 1 for on and started.
- $L$: losses in MW. $F_k$ and $\bar F_k$: flow and limit on constraint $k$ in MW, with [[Virtual Bidding|virtuals]] counted as injections and withdrawals.
- $\lambda$ and $\mu_k$: [[Shadow Price|shadow prices]] in USD/MWh, which build the hourly [[Locational Marginal Pricing|LMP]].

Reserve constraints are left out for space. The structure follows the texts of the operators: [[ISO New England|ISO-NE]] "jointly optimizes" energy bids and offers, reserves and a forecast requirement ([III.1.10.8(a), PDF p.92](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf)), and [[PJM Interconnection|PJM]] minimizes "the total production cost" of meeting cleared demand and reserves ([M11 §2.3.1, PDF p.23](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)). The virtual terms sit in the energy balance, which is why a trader with no plant can move the price.

**Settlement.** For a seller at one location, with hourly day-ahead and 5-minute real-time intervals $t$:

$$
R_h = q^{DA}_h P^{DA}_h + \sum_{t=1}^{12} \left( q^{RT}_t - q^{DA}_h \right) \frac{P^{RT}_t}{12}
$$

$R_h$ is revenue in USD, $q$ is MW and $P$ is LMP in USD/MWh. The 12 turns an hourly price into a 5-minute one. A buyer has the same formula with the sign reversed. PJM writes this for its [[System Energy Price|energy component]], spreading the day-ahead MWh flat over the 12 intervals ([Manual 28 rev. 105, §3.8, PDF pp.28-29](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf)). When the real-time values are constant within the hour, the terms rearrange to

$$
R = q^{RT} P^{RT} + q^{DA} \left( P^{DA} - P^{RT} \right)
$$

The first term is what the plant would earn with no day-ahead market. The second is a [[Forward Contract|forward contract]] on $q^{DA}$ MW. That form makes two things plain. The day-ahead schedule does not change the incentive to run in real time, because the last MW always earns $P^{RT}$. And the schedule is a risk if the plant does not show up, because it must buy back at $P^{RT}$.

**ISO-NE adds a second price.** Since 2025-03-01 physical supply cleared day-ahead, plus [[Energy Imbalance Reserve|energy imbalance reserve]], must also cover the operator's forecast. The Forecast Energy Requirement quantity is the operator's forecast of load, less any wind and solar forecast to run beyond what clears ([III.1.8.4, PDF pp.70-71](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf)). Its shadow price, the FER price, is paid on top of the LMP for each day-ahead MWh of generation (III.3.2.1(q)(4), PDF pp.129-130), priced at \$2,575/MWh when it cannot be met (III.2.6.2(d), PDF p.112). See [[Day-Ahead Ancillary Service]].

## Why It Matters

- **It is where most of the money is fixed.** [[PJM Interconnection|PJM]]'s load-weighted day-ahead [[Locational Marginal Pricing|LMP]] was \$74.25/MWh in H1 2026, up from \$49.72 ([PJM IMM Q2 2026 §3, Table 3-51, PDF p.77](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)). It is also the power price in the [[Energy Information Administration|EIA]]'s daily [[Spark Spread|spark spreads]].
- **It hedges real time.** A generator or a retailer that clears its expected volume is exposed to real-time prices only on its error.
- **It commits plants.** [[Electric Reliability Council of Texas|ERCOT]]'s monitor says convergence is important because it "leads to more efficient commitment of resources for use in real-time" ([2025 SOM, PDF p.73](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). NYISO's monitor describes the failure: "Under-scheduling load generally leads to lower day-ahead prices" ([2025 SOM, PDF p.74](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)).
- **Its marginal bid is often financial.** [[Decrement Bid|Decrement bids]] accounted for 22.7% of PJM's H1 2026 day-ahead LMP and [[Increment Offer|increment offers]] for 15.5%, against 22.5% for gas cost ([PJM IMM Q2 2026 §3, PDF p.4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)).

## Current State

How far the two prices sit apart. Positive means day-ahead was higher.

| Market, period | Day-ahead minus real-time | Size of the typical miss | Load cleared day-ahead |
|---|---:|---|---|
| [[PJM Interconnection\|PJM]], H1 2026, load-weighted | \$1.71 (2.4% of real-time) | \$26.29 average absolute difference, 36.2% of real-time | not stated on this basis |
| PJM, H1 2025, load-weighted | −\$2.02 (3.9%) | \$13.79, 26.7% | not stated on this basis |
| [[Electric Reliability Council of Texas\|ERCOT]], 2025 | \$1.17 | \$12 average absolute difference of daily averages | 62% of real-time load |
| [[ISO New England\|ISO-NE]] Hub, 2025, with FER price | \$5.93 | not read | over 100% of demand |
| NYISO, 2025 | +0.4% to +2.3% in most zones from West to Capital, −0.7% in Central, −4.7% in New York City, −5.6% on Long Island | not read | about 96% of actual load at daily peak hours |
| [[Midcontinent Independent System Operator\|MISO]], 2025 | about 2%, after [[Uplift\|uplift]] charges | not read | not read |

Sources: [PJM IMM Q2 2026 §3, PDF p.77](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf); [ERCOT IMM, PDF pp.72-74](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf); [ISO-NE IMM 2025 report, pp.81, 97-100](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf); [NYISO MMU, PDF pp.74-75](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf); [MISO IMM, PDF p.60](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf). The bases differ from row to row.

The first two columns tell different stories. PJM's averages differ by 2.4%, while the average absolute miss is 36.2% of the real-time price. A small average gap means the day-ahead price is close to unbiased, not that it predicts any given hour. The table does not say whether PJM's absolute figure is hourly.

Outside the [[Regional Transmission Organization|RTOs]], the model is spreading in the West. The [[Extended Day-Ahead Market]] went live on 2026-05-01 with [[PacifiCorp]], and [[Markets+]] targets October 2027 ([[US Regional Markets Field Guide]]).

## Worked Example

Illustrative inputs, one bus and one hour, solved in Python with HiGHS (SciPy `linprog`) for this note.

| Offer | MW | USD/MWh |
|---|---:|---:|
| Wind, day-ahead forecast (real time: 80 MW) | 120 | 0 |
| Nuclear | 300 | 10 |
| [[Combined-Cycle Gas Turbine\|Combined cycle]] | 500 | 30 |
| [[Increment Offer\|Increment offer]] | 30 | 50 |
| [[Combustion Turbine\|Combustion turbine]] 1 | 120 | 55 |
| Combustion turbine 2 | 200 | 95 |

The [[Load-Serving Entity|load-serving entity]] bids 910 MW at any price. A trader bids a decrement of 60 MW at \$70. Real-time load turns out to be 1,010 MW.

1. **Day-ahead.** Demand is $910+60=970$ MW. Wind, nuclear and combined cycle give 920, the increment offer 30, and turbine 1 the last 20. The price is **\$55**.
2. **Real time.** [[Virtual Bidding|Virtuals]] disappear. Demand is 1,010 MW and supply below turbine 2 is $80+300+500+120=1{,}000$. Turbine 2 runs 10 MW and the price is **\$95**.
3. **Settlement**, in USD:

| Party | Day-ahead MW | Real-time MW | Day-ahead | Balancing | Net |
|---|---:|---:|---:|---:|---:|
| Wind | 120 | 80 | 6,600 | −3,800 | 2,800 |
| Nuclear | 300 | 300 | 16,500 | 0 | 16,500 |
| Combined cycle | 500 | 500 | 27,500 | 0 | 27,500 |
| Turbine 1 | 20 | 120 | 1,100 | 9,500 | 10,600 |
| Turbine 2 | 0 | 10 | 0 | 950 | 950 |
| Increment offer | 30 | 0 | 1,650 | −2,850 | −1,200 |
| [[Decrement Bid\|Decrement bid]] | −60 | 0 | −3,300 | 5,700 | 2,400 |
| Load | −910 | −1,010 | −50,050 | −9,500 | −59,550 |

The net column sums to zero. Wind sold 120 MW and delivered 80, so it bought back 40 MW at \$95 and kept \$35 for each MWh it produced. Load paid \$58.96/MWh on average, not \$95, because it had locked in 90% of its need.

4. **Now remove the virtuals.** Day-ahead demand falls to 910 MW, the price to **\$30**, and turbine 1 gets no schedule. Real time still clears at \$95. Load pays \$36,800 in place of \$59,550, and wind loses \$200.

The second case is cheaper for load in this one hour, and that is the point. Buying too little day-ahead lowers the price on everything else. It also gives turbine 1 no schedule, so if that unit needed hours to start, the operator would have to commit it later in the reliability run. The decrement bid, which made \$2,400, moved the day-ahead price from \$65 below real time to \$40 below.

The example has no network, losses, reserves, start-up costs or [[Uplift|uplift]] charges on the virtuals.

## What Practitioners Say

- **[[Electric Reliability Council of Texas|ERCOT]]'s day-ahead reserve awards are now financial.** [[Potomac Economics]]' Andrew Reimers, deputy director of the ERCOT monitor, says that before 2025-12-05 a day-ahead reserve award was "effectively a physical obligation". Since [[Real-Time Co-Optimization|co-optimization]], he says, such awards "are entirely just financial positions" ([[Energy Capital Podcast 2026-02-18 The New Rules Behind ERCOT Prices with Andrew Reimers (Transcript)#^t001046|Energy Capital Podcast 10:46]]).
- **[[PJM Interconnection|PJM]]'s participation comes from its [[Capacity Market|capacity market]].** Reimers traces PJM's heavy day-ahead scheduling to the [[Must-Offer Obligation|must-offer obligation]] on capacity resources, and puts it at "something like 95 %" of available generation ([[Energy Capital Podcast 2026-02-18 The New Rules Behind ERCOT Prices with Andrew Reimers (Transcript)#^t001745|Energy Capital Podcast 17:45]]). The rule is in Manual 11. The 95% is his spoken estimate and I did not find it in a report.
- **Batteries have moved into it.** [[Paul Segal]], CEO of [[LS Power]], says ERCOT's [[Ancillary Service|ancillary services]] market "was overwhelmed with supply", which pushed storage to "the day ahead [[Energy Arbitrage|energy arbitrage]] market", and that enough batteries are now there to weaken the case for the next one ([[Catalyst with Shayle Kann 2026-02-12 PJM and ERCOT navigate a capacity rollercoaster (Transcript)#^t003824|Catalyst with Shayle Kann 38:24]]). That is an investor's view from February 2026.

## Where It Shows Up

| Market | Day-ahead price file or feed |
|---|---|
| [[PJM Interconnection\|PJM]] | Data Miner 2 `da_hrl_lmps` |
| [[Midcontinent Independent System Operator\|MISO]] | `YYYYMMDD_da_exante_lmp.csv` and `YYYYMMDD_da_expost_lmp.csv` |
| ISO-NE | `WW_DALMP_ISO_YYYYMMDD.csv` |
| NYISO | `damlbmp` |
| [[Southwest Power Pool\|SPP]] | `DA-LMP-SL` |
| [[Electric Reliability Council of Texas\|ERCOT]] | `NP4-190-CD`, kept 31 days |
| [[California Independent System Operator\|CAISO]] | [[Open Access Same-Time Information System\|OASIS]] `PRC_LMP` |

Names are from [[US Market Data Systems Field Guide]] and [[Locational Marginal Pricing]], which say which were read directly. ISO-NE's LMP file does not contain the FER price in the columns those notes list, so an [[ISO New England|ISO-NE]] day-ahead cost built from LMP alone would be about \$3.95/MWh low for 2025.

## Common Misconceptions

- **"The day-ahead market schedules the plants for tomorrow's load."** It schedules them for tomorrow's *bids*. In the [[Dominion Locational Deliverability Area|Dominion]] zone, [[PJM Interconnection|PJM]]'s day-ahead physical load averaged 1,245 MW, or 8.2%, below real-time load in H1 2026 ([PJM IMM Q2 2026 §3, Table 3-12, PDF p.33](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)). Virtual demand can fill part of that gap on paper. The reliability run closes it in fact.
- **"A day-ahead award is an order to run."** It is a sale. A plant that does not run buys the energy back at the real-time price. Other rules, such as [[Capacity Performance|capacity performance]] charges, can still apply.
- **"Real time is what load pays."** Load pays real time only on its deviation. In the example 90% of the volume settled at \$55.
- **"Close averages mean an accurate forecast."** See the 2.4% and 36.2% above.

## Source Conflicts and Limits

- **Do virtual traders make the prices converge?** The monitors disagree. [[PJM Interconnection|PJM]]'s says there is "no reason to believe that such activity will result in [[Price Convergence|price convergence]] and no data to support that claim", because traders also profit from modeling differences that trading cannot fix ([Q2 2026 §3, PDF p.76](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)). [[Midcontinent Independent System Operator|MISO]]'s calls [[Virtual Bidding|virtuals]] "essential to price convergence" and finds that 57% of them improved it in 2025 ([2025 SOM, PDF pp.12, 61](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). My reading is that both can hold. Trading removes a bias that comes from bids, as in the example, and cannot remove one that comes from different line limits in the two models. MISO's own figure leaves 43% that did not help. I trust the transaction-level split more than either general claim.
- **Sign convention.** PJM's monitor reports real-time minus day-ahead, so its H1 2026 figure prints as −\$1.71. The others report a day-ahead premium. The table above flips PJM. This is also the trap in the [[Day-Ahead to Real-Time Spread|DART spread]].
- **[[ISO New England|ISO-NE]]'s premium depends on the definition.** The report's \$5.93 includes the FER price of \$3.95. The [[Locational Marginal Pricing|LMP]] alone gives $67.86-65.87=\$1.99$. The FER average counts January and February 2025 as zero because the product began in March. The same report prints the real-time average as \$65.87 (p.97) and \$65.89 (p.98).
- **ISO-NE's posting time.** This repository's gas calculation note says "about 13:00 EPT" and its LMP calculation note says 13:30. The tariff says "Not later than 1:30 p.m.", so the first is a typical time at best and the margin to the gas deadline is 30 minutes, not 60, if the operator uses all of it.
- **Load shares are not one statistic.** [[Electric Reliability Council of Texas|ERCOT]]'s 62% counts energy bought through generator and virtual offers. NYISO's 96% is net scheduled load at peak hours. ISO-NE's figure is an average of cleared demand. The "more than 90%" for other markets is the ERCOT monitor's phrase, with no table behind it.
- **Versions.** [[Southwest Power Pool|SPP]]'s version in force is 121 of 2026-11-03. Its "a" versions, such as 120a, carry pending changes. MISO's link served revision 27 on 2026-12-28, and older notes here cite revision 26 at the same address.
- **Not verified.** ERCOT's and [[California Independent System Operator|CAISO]]'s gate times, ERCOT's settlement formula, MISO's clearing formulation in the tariff, and whether settlement formulas outside PJM match the one above term by term. PJM's Operating Agreement was not opened for this note.

## Related

[[Two-Settlement System]] · [[Real-Time Market]] · [[Locational Marginal Pricing]] · [[Security-Constrained Unit Commitment]] · [[Reliability Unit Commitment]] · [[Virtual Bidding]] · [[Increment Offer]] · [[Decrement Bid]] · [[Up-to Congestion Transaction]] · [[Price Convergence]] · [[Day-Ahead to Real-Time Spread]] · [[Day-Ahead Ancillary Service]] · [[Pricing Run]] · [[Uplift]] · [[Scarcity Pricing]] · [[Spark Spread]] · [[Gas-Electric Coordination]] · [[Must-Offer Obligation]] · [[Extended Day-Ahead Market]] · [[Wholesale Power Market Design Field Guide]]
