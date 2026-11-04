---
id: piyasa-gucu
track: fiyat
title: "Cost-based offers and market-power tests"
minutes: 30
status: taslak
as_of: 2026-11-01
updated: 2026-11-04
labs: []
source_metadata_lang: tr
sources:
  - title: "PJM Operating Agreement, Schedule 1 (yürürlük 2026-05-26)"
    url: "https://www.pjm.com/directory/merged-tariffs/oa.pdf"
    section: "2.6(a), 6.4.1(e)-(f), 6.4.2(a)"
  - title: "PJM Manual 15: Cost Development Guidelines, Rev. 48 (2026-07-15)"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m15.pdf"
    section: "1.7.4, 2.1, 2.2, 2.2.3, 2.3.2, 2.9, Attachment B.2"
  - title: "PJM Manual 11: Energy and Ancillary Services Market Operations, Rev. 137 (2026-07-28)"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "2.5.1, 2.5.2, 2.17, 3.4"
  - title: "MISO BPM-009: Market Monitoring and Mitigation, r25 (2026-07-09)"
    url: "https://cdn.misoenergy.org/BPM-009%20Market%20Monitoring%20and%20Mitigation49600.zip"
    section: "5.2.1, 6.4, 6.9, 7.1, 7.2, 8.1"
  - title: "NYISO Market Services Tariff (yayın 2026-10-29)"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "23.3.1, 23.3.1.2.1.1, 23.3.2.1.1"
  - title: "ISO-NE Market Rule 1, Appendix A (yürürlük 2026-10-22, ER26-3176-000)"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_a.pdf"
    section: "III.A.5.2.1, III.A.5.2.2, III.A.5.5.1, III.A.5.5.2"
  - title: "SPP Integrated Marketplace Protocols v120 (yürürlükteki metin)"
    url: "https://www.spp.org/Documents/78065/Integrated%20Marketplace%20Protocols%20120.zip"
    section: "8.2.2.3, 8.2.2.7, 8.2.2.9, 8.2.2.10"
  - title: "SPP Integrated Marketplace Protocols v120a (2026-10-16, FERC onayı bekleyen redline)"
    url: "https://www.spp.org/Documents/78066/Integrated%20Marketplace%20Protocols%20120a.zip"
    section: "8.2.2.3, 8.2.2.9"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "s. 135-136, 141, 143-144"
  - title: "Monitoring Analytics, 2025 PJM State of the Market, Section 3"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf"
    section: "s. 1, 4, yerel piyasa gücü ve pivotal gün payları"
  - title: "Monitoring Analytics, 2025 PJM State of the Market, Volume 1"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf"
    section: "s. 30, parametre limitleri ve markup"
  - title: "Potomac Economics, MISO 2025 State of the Market"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf"
    section: "s. 10, fiyat-maliyet markup"
  - title: "Potomac Economics, MISO IMM Quarterly Report, Winter 2026"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf"
    section: "s. 2, Fern sırasında 2,000 doların üstünde marjinal maliyet"
  - title: "FERC Order 831, 81 FR 87770 (2016)"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-12-05/pdf/2016-28320.pdf"
    section: "1,000 ve 2,000 dolarlık teklif tavanları"
  - title: "ERCOT Public API spesifikasyonu"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "/np6-86-cd/shdw_prices_bnd_trns_const, CCTStatus"
  - title: "EIA Today in Energy, Daily Prices (2026-11-01'de okundu)"
    url: "https://www.eia.gov/todayinenergy/prices.php"
    section: "Select Spot Prices, TETCO-M3 ve PJM Western Hub"
quiz:
  - q: "In PJM, one block of a gas unit has an incremental heat rate of 7.0 MMBtu/MWh, a PF of 1.00 and a delivered fuel cost of $3.00/MMBtu. The maintenance and operating adders total $3.00/MWh. With the 10 percent adder, what is the cost-based offer ceiling in $/MWh?"
    choices: ["24.00", "26.10", "26.40", "29.70"]
    answer: 2
    why: "IC = 7.0 × 1.00 × 3.00 + 3.00 = 24.00. The adder is min(2.40, 100) = 2.40, so the offer is 26.40. 24.00 forgets the adder. 26.10 applies the 10 percent only to the fuel part, but the OA applies it to the whole incremental cost. 29.70 counts the adders twice; that is the mistake you make when you read M15 §2.2.3 and §2.3.2 together."
  - q: "A PJM unit's incremental cost is $1,950/MWh. What is its cost-based offer ceiling in $/MWh?"
    choices: ["1,950", "2,000", "2,050", "2,145"]
    answer: 1
    why: "10 percent is $195, so the $100 limit applies and the total comes to 2,050. But while IC is below $2,000, the total cannot exceed $2,000, so the adder stops at $50. For IC above $2,000 the rule changes: the adder is zero and the offer is the IC itself."
  - q: "PJM TPS. A constraint needs 50 effective MW. The owners that pass the screen hold 80, 40, 30, 20, 15 and 15 effective MW. Which owners fail?"
    choices: ["None, because the smallest RSI3 is 1.00", "Only the 30 MW owner", "The 80, 40 and 30 MW owners", "All six"]
    answer: 2
    why: "The total is 200. Removing the first two leaves 80. For the 30 MW owner, RSI3 = (200 − 120 − 30) / 50 = 1.00, and because the test is 'less than or equal to', it fails. The 20 MW owner gets 1.20 and the 15 MW owners 1.30, so they pass. The first two owners are always in the equation; they fail together with the third owner, so they are capped too."
  - q: "MISO Broad Constrained Area. The reference level is $35 and the offer is $140. The LMP is $160 with the offer and $110 with the reference level. What happens?"
    choices: ["The offer stands, because it passes the impact test", "The offer drops to $35, because it crossed the $135 conduct line", "The offer drops to $135", "The offer drops to $100"]
    answer: 0
    why: "The conduct line is 35 + min(105, 100) = 135, so the $140 offer fails conduct. The impact line is min(220, 100) = 100, and the measured difference of 50 passes it. Mitigation requires failing both tests. An offer is never pulled to the line: if both tests fail, it drops to the reference level or to the Default Offer closest to it."
  - q: "In ISO-NE the reference level is $55 and the offer is $90. The LMP is $90 with the offer and $55 with the reference level. The resource is pivotal and this is real time. What happens under the general test and under the constrained area test?"
    choices: ["It stands under both", "It stands under the general test and drops to $55 under the constrained area test", "It drops to $55 under both", "It drops under the general test and stands under the constrained area test"]
    answer: 1
    why: "The general lines are $155 and $100; the $90 offer and the 35 difference pass both. The constrained area lines are 55 + min(27.5, 25) = 80 and min(27.5, 25) = 25 dollars. The $90 offer and the 35 difference fail both. At this reference, the conduct headroom falls from $100 to $25."
---

Market power mitigation is the set of rules that stop a seller from offering above what competition would allow and dragging the LMP (locational marginal price) up with it. In a nodal market, when a transmission constraint binds, only a handful of plants may be able to relieve it. For that hour the seller is a local monopoly, and an offer cap does not help. In this lesson's example, a \$300 offer, far below \$1,000, more than quadruples the bill in a load pocket (an import-constrained area). So US ISOs and RTOs (independent system operators and regional transmission organizations) keep a cost measure for every resource and pull the offer down to it when a test fails. This is not a fringe case. PJM's independent market monitor (IMM) reports that in 2025 the marginal unit had local market power in 16.0% of real-time marginal unit intervals.

## How it works

The system has three parts.

**Cost measure.** For each unit, the answer to "what would it offer under competition?" is held in advance. PJM calls this the cost-based offer. The seller sets out how it prices fuel in a document called a Fuel Cost Policy. MISO, NYISO and ISO-NE use a reference level, SPP uses a Mitigated Energy Offer, and ERCOT uses a mitigated offer cap.

**Test.** The US uses three families:

- **Structural test.** It ignores what the seller offers and looks at the structure of the market. PJM's three pivotal supplier test (TPS) is one. Pivotal means demand cannot be met without that supplier. If a seller, together with its two largest rivals, is indispensable to relieving the constraint, it loses its market-based offer.
- **Conduct and impact test.** It looks at what the seller does. MISO, NYISO and SPP ask two questions. Conduct test: is the offer above the reference by more than the threshold? Impact test: does that offer actually move the LMP by more than the threshold? There is no mitigation unless both fail.
- **Hybrid.** ISO-NE's general test applies only to pivotal suppliers, and then asks about conduct and impact.

ERCOT takes its own route. It first solves a pass with competitive constraints only. It then caps offers at the higher of that pass's nodal price and the unit's mitigated offer cap. This applies only when a non-competitive constraint binds. ERCOT also offers a Voluntary Mitigation Plan route.

**Outcome.** The offer changes, the market clears with the new offer, and that solution sets the price. The test itself creates no payment. The effect reaches everyone: the price at that location falls, and dispatch can change too. In PJM, units that fail the test also have their operating parameters limited. These parameter limits apply to all units during hot and cold weather alerts.

Timing differs by market. In PJM the energy TPS runs in the second stage of day-ahead clearing and in IT SCED (the intermediate dispatch run that looks 2 hours ahead). The Regulation TPS runs in ASO (Ancillary Service Optimizer). The impact test, by contrast, needs a separately solved counterfactual, because "what would the LMP be if the offer sat at the reference?" can only be answered with a second solve.

### Where things stand

The monitors do not all read the evidence the same way.

- **Too little mitigation.** According to PJM's IMM, three suppliers were jointly pivotal on 95.3% of day-ahead days in 2025, against 49.5% in 2024. There is no mitigation rule for the aggregate market. ERCOT's monitor writes that load growth could expose prices at the system level and asks for a system-level mitigation provision. At the end of 2025 the only voluntary plan still standing in ERCOT was Luminant's.
- **No visible harm.** In PJM, the real-time unadjusted markup component, which measures how far price sits above cost, was −\$0.16/MWh in 2025. In MISO the price-cost markup is −1%.
- **Fuel stress.** Because the cost measure tracks fuel, offers spike when gas spikes. During Winter Storm Fern in January 2026, MISO marginal costs exceeded \$2,000/MWh and tested the Order 831 cap.

Monitors prefer pivotal tests to concentration measures, because concentration ignores load and reserve obligations.

## Calculation

### Cost-based offers (PJM)

For a gas unit with a block curve, Manual 15 (M15) §2.3.2:

::: formul
$$IHR_{inc}=\frac{H_i-H_{i-1}}{M_i-M_{i-1}}$$

$$IC=IHR_{inc}\cdot PF\cdot TFRC+A_m+A_o+A_{opp}$$

$$\text{Offer}=\begin{cases}\min\big(IC+\min(0.10\,IC,\ 100),\ 2000\big) & IC\le 2000\\ IC & IC>2000\end{cases}$$
:::

When the heat input curve is given as a quadratic, $IC$ comes from the curve's derivative (M15 Attachment B.2):

::: formul
$$IC(MW)=\big(2a\,MW+b\big)\cdot PF\cdot\big(TFRC+VOM\big)$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $H_i$ | Heat input (hourly fuel heat) at point $i$ | MMBtu/h | M15 §2.3.2 |
| $M_i$ | Output at point $i$ | MW | M15 §2.3.2 |
| $IHR_{inc}$ | Incremental heat rate over the block | MMBtu/MWh | M15 §2.3.2 |
| $PF$ | Performance factor: ratio of actual fuel burn to theoretical fuel burn | Unitless | M15 §2.1 |
| $TFRC$ | Total Fuel Related Cost: delivered fuel and emission allowance cost | \$/MMBtu | M15 §2.2.3 |
| $A_m$, $A_o$ | Maintenance Adder and Operating Cost Adder | \$/MWh | M15 §2.3.2 |
| $A_{opp}$ | Opportunity Cost Adder | \$/MWh | M15 §2.3.2 |
| $a$, $b$ | Heat input curve coefficients | MMBtu/MW²h, MMBtu/MWh | M15 Attachment B.2 |
| $VOM$ | Variable operating and maintenance cost. In this form it is in the same unit as fuel | \$/MMBtu | M15 Attachment B.2 |
| $0.10\,IC$, 100 | The 10 percent adder and its limit | \$/MWh | OA Sch. 1 §6.4.2(a)(ii), M15 §2.9 |
| 2000 | Upper limit on the sum | \$/MWh | OA Sch. 1 §6.4.2(a)(ii) |

OA §6.4.2(a) also lets the seller choose, under clause (i), an offer cap based on LMP. Clause (iii) adds rules for frequently mitigated units. A Fuel Cost Policy is mandatory (M15 §2.2). A seller that opts into intraday offers validates its cost offers once a day.

The adder has three zones. While $IC\le 1000$, the adder is $0.10\,IC$. Between \$1,000 and \$1,900 the adder is fixed at \$100. Above \$1,900 the \$2,000 limit cuts into the adder. If $IC$ exceeds \$2,000 the adder is zero. The offer is then $IC$, but under FERC Order 831 (2016) the value that can set the LMP stays at \$2,000. PJM still dispatches the unit in merit order, and the difference comes back through uplift (a make-whole payment outside the price).

::: dikkat
M15 contains a double-counting trap. §2.2.3 defines Total Fuel Related Cost as the sum of fuel, emission allowances, MaintenanceAdder and OperatingCostAdder. §2.3.2 then adds the same two adders again at the end of the formula. This lesson counts the adders once. That reading is a decision made in the notes, not the manual's text. Check how it is applied in practice against the source.
:::

Other markets build the cost measure differently. MISO has five methods for a Reference Level (BPM-009 §6.9). NYISO includes opportunity cost in the reference level (MST §23.3.1). In SPP the participant submits a Mitigated Energy Offer Curve (§8.2.2.3, §8.2.2.10). The notes do not cover these formulas in detail.

### Three pivotal supplier test (PJM)

The test runs separately for each binding constraint. First the relevant market is built, then the owners are tested.

::: formul
$$\text{Effective Cost}=\left|\frac{\text{Energy Price}+\text{Loss Price}+\text{Congestion Price}-\text{Incremental Cost}}{dfax}\right|$$

$$\text{Relevant market: }\ |dfax|\ge 0.03\quad\text{and}\quad\text{Effective Cost}\le 1.5\times\text{cost-based clearing price}$$

$$RSI3_j=\frac{\sum_{i=1}^{n}S_i-\sum_{i=1}^{2}S_i-S_j}{D},\qquad RSI3_j\le 1.0\ \Rightarrow\ \text{fails}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $dfax$ | The unit's distribution factor on the constraint: the share of 1 MW that flows across it | Unitless | M11 §2.17 |
| Energy, Loss, Congestion Price | The LMP components at the unit's location. Congestion covers all binding constraints | \$/MWh | M11 §2.17 |
| Incremental Cost | The unit's incremental cost | \$/MWh | M11 §2.17 |
| Effective Cost | The cost of providing 1 MW of relief on the constraint | \$/MW of relief | M11 §2.17 |
| 0.03 | Default dfax cut-off. Where operators use a different value on a constraint, PJM posts it | Unitless | OA Sch. 1 §6.4.1(f) |
| 1.5 | Screen: supply up to 150% of the cost-based clearing price counts, including supply exactly at it | Unitless | OA Sch. 1 §6.4.1(f) |
| $S_i$ | Effective supply of owner $i$, MW × dfax. Owners are ranked from largest to smallest | Effective MW | M11 §3.4 |
| $D$ | The relief needed to solve the constraint | Effective MW | M11 §3.4 |
| $n$ | Number of owners in the relevant market | Count | M11 §3.4 |

The first two owners always come out of the numerator. Then an $RSI3$ is computed for each next owner $j$. As $S_j$ shrinks, $RSI3_j$ grows, so the smallest value comes at the third owner. If the third owner passes, everyone passes. If the third owner fails, the first two fail with it. Failing owners' units dispatched for the constraint move to their cost-based offers. An owner that passes keeps its market-based offer.

::: dikkat
M11 §3.4 writes out the $RSI3$ equation for Regulation, and the OA gives the 1.0 threshold for Regulation. For energy, the OA states the test in words (§6.4.1(e)-(f)). Carrying the equation over to energy is the notes' reading, not the manual's text. For the Effective Cost equation, too, M11 says it "can be approximated", so it is an approximation. §2.17 also has a simpler \$/MW form that uses only the System Energy Price.
:::

### Conduct and impact tests

MISO, Broad Constrained Area (BPM-009 §6.4, §7.1) and Narrow Constrained Area (§7.2):

::: formul
$$\text{Conduct fails: }\ c_g>R_g+\min(3.00\,R_g,\ 100)\ \ \text{and}\ \ c_g\ge 25$$

$$\text{Impact fails: }\ LMP^{as}-LMP^{mit}>\min(2.00\,LMP^{mit},\ 100)$$

$$T^{NCA}=\frac{\text{Net Annual Fixed Cost}}{\text{Constrained Hours}},\qquad\text{Constrained Hours}\le 2000$$
:::

SPP (v120, in force, §8.2.2.3 and §8.2.2.9) and ISO-NE (Appendix A, in effect since 2026-10-22, III.A.5.2 and III.A.5.5):

::: formul
$$\text{SPP conduct: }\ c_g>R_g(1+p),\quad p=0.25\ \text{or in an FCA }0.175,\quad c_g\ge 25$$

$$\text{SPP impact: }\ LMP^{as}-LMP^{mit}\ge 25$$

$$\text{ISO-NE general: }\ c>R+\min(3R,100),\ c\ge 25;\quad \Delta LMP>\min(2\,LMP,100)$$

$$\text{ISO-NE constrained: }\ c>R+\min(0.5R,25);\quad \Delta LMP>\min(0.5\,LMP,25)$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $c_g$ | The unit's energy offer | \$/MWh | BPM-009 §6.4 |
| $R_g$ | Reference level. In SPP, the Mitigated Offer | \$/MWh | BPM-009 §6.4, SPP §8.2.2.3 |
| 25 | Offers below this value are not treated as economic withholding | \$/MWh | BPM-009 §6.4 |
| $LMP^{as}$ | LMP with the offer as submitted | \$/MWh | BPM-009 §7.1 |
| $LMP^{mit}$ | LMP with the offer at the reference level | \$/MWh | BPM-009 §7.1 |
| $T^{NCA}$ | The narrow area's conduct and impact threshold | \$/MWh | BPM-009 §7.2 |
| Net Annual Fixed Cost | Annual fixed cost of a new peaker, net of market and capacity revenue | \$/MW-year | BPM-009 §7.2 |
| Constrained Hours | Constrained hours in the prior 12 months, capped at 2000 | Hours | BPM-009 §7.2 |
| FCA | Frequently Constrained Area, SPP's term for an often-constrained area | | SPP §8.2.2.3 |

If both tests fail, the offer is replaced. In MISO the Default Offer is set equal to the reference level or as close to it as possible (§8.1). In ISO-NE the offer drops to the lesser of the reference level and the offer, including start-up and no-load (fuel burned at zero output) costs.

MISO's own examples: a \$32 reference gives a threshold of \$96, so an offer above \$128 fails conduct. A \$35 reference gives \$100, so an offer above \$135 fails. Once $R_g$ passes about \$33.33, the \$100 limit binds.

For a MISO constraint to define a narrow area, it must bind more than 500 hours a year and at least one supplier must be pivotal (§5.2.1). The more often the constraint binds, the lower $T^{NCA}$ gets, because the peaker's fixed cost is spread over more hours.

In ISO-NE, a resource is in a constrained area in real time if it sits on the import-constrained side of a binding constraint. In the day-ahead market it falls under this definition if its node's LMP exceeds the Hub by more than \$25/MWh. The general test applies only to pivotal suppliers and only in real time. The notes did not read the part of ISO-NE's impact calculation (III.A.5.3, III.A.5.4), so treating the $LMP$ in the percentage line as the price at the reference level is an assumption.

SPP puts a local market power gate before conduct (§8.2.2.7). The resource must be in a binding FCA, or have a Resource-to-Load Distribution factor of −5% or below on a binding constraint. Otherwise it must be in a binding Reserve Zone or committed for a Local Reliability Issue. The impact test can also be failed by a \$25/MWh increase in make-whole payments (payments that top revenue up to cost).

::: dikkat
SPP's v120a text contains a redline awaiting FERC approval and implementation. It makes the conduct threshold the greater of the percentage or a fixed amount: $\max(0.25R,5)$ outside an FCA and $\max(0.175R,3.72)$ in an FCA. For a \$16 reference the line is \$20 today and would be \$21 under the redline. It matters at low references, not at \$55. For the rule in force, read v120.
:::

### How the markets differ

| Market | Test | Conduct | Impact | Resulting offer |
|---|---|---|---|---|
| PJM | Structural, TPS | None | None | Cost + min(10%, \$100) |
| MISO broad | Conduct-impact | 300% or \$100, lower of. Under \$25 exempt | 200% or \$100, lower of | Default Offer |
| MISO narrow | Conduct-impact | $T^{NCA}$ | $T^{NCA}$ | Default Offer |
| NYISO | Conduct-impact | 300% or \$100, lower of. Under \$25 exempt. Start-up 200% | 200% or \$100, lower of | Reference level |
| SPP | Gate + conduct-impact | 25%, FCA 17.5%. Under \$25 exempt | \$25 | Mitigated Offer |
| ISO-NE general | Pivotal + conduct-impact, RT only | 300% or \$100, lower of. Under \$25 exempt | 200% or \$100, lower of | Lesser of reference level and offer |
| ISO-NE constrained | Conduct-impact | 50% or \$25, lower of | 50% or \$25, lower of | Lesser of reference level and offer |
| ERCOT | Two-step solve | None | Only while a non-competitive constraint binds | Higher of the first-pass price and the mitigated offer cap |

The notes did not read NYISO's Constrained Area thresholds (§23.3.1.2.2), CAISO's local mitigation or ERCOT's mitigated offer cap formula. It is also unclear whether ERCOT's two-step method changed with the RTC+B transition (2025-12-05, real-time co-optimization), because the underlying text is a monitor's report written about 2025.

## Example

### From gas price to cost-based offer

::: ornek
**Example.** The TETCO-M3 price and the PJM Western Hub price are real: EIA daily table, read 2026-11-01, most likely for 2026-10-30 delivery. The other inputs are illustrative.

The unit burns 2,220 MMBtu/h at 300 MW and 4,900 MMBtu/h at 700 MW. $PF$ is 1.02. Gas is \$1.34/MMBtu and delivery costs \$0.30/MMBtu. Maintenance is \$2.00/MWh and operating is \$0.50/MWh.

1. Incremental heat rate: $(4900-2220)/(700-300)=6.70$ MMBtu/MWh. The average heat rate at full load is 7.00. The incremental rate is lower because no-load fuel drops out.
2. $PF$ adjustment: $6.70\times 1.02=6.834$ MMBtu/MWh.
3. Delivered fuel: $1.34+0.30=1.64$ \$/MMBtu.
4. Fuel part: $6.834\times 1.64=11.208$ \$/MWh.
5. $IC=11.208+2.50=13.708$ \$/MWh.
6. Adder: $\min(1.371,\ 100)=1.371$ \$/MWh.
7. Cost-based offer: $13.708+1.371=15.079$ \$/MWh.

With Western Hub at \$46.99, the margin over $IC$ is \$33.28/MWh, before start costs. Counting the adders twice would have given an $IC$ of \$16.208. With gas at \$10.00/MMBtu, the same unit has an $IC$ of \$72.89 and an offer of \$80.18. With gas at \$100.00, $IC$ is \$687.95 and the offer is \$756.75.
:::

### The 10 percent rule and the manual's own unit

::: ornek
**Rule table, illustrative values.**

| $IC$ (\$/MWh) | Adder (\$/MWh) | Offer (\$/MWh) | Which limit binds |
|---:|---:|---:|---|
| 30.00 | 3.00 | 33.00 | 10% |
| 142.10 | 14.21 | 156.31 | 10% |
| 1,000.00 | 100.00 | 1,100.00 | Both equal |
| 1,500.00 | 100.00 | 1,600.00 | \$100 |
| 1,950.00 | 50.00 | 2,000.00 | \$2,000 |
| 2,300.00 | 0.00 | 2,300.00 | $IC>2000$, at most \$2,000 into the LMP |

**M15 Attachment B.2, the manual's own unit.** The curve is $(2\times 0.00156391\times MW+9.6894)\cdot PF\cdot(TFRC+VOM)$. At 50 MW the bracket comes to $9.8458$. The manual's table gives $PF\cdot(TFRC+VOM)=11476/795.12=14.433$. The product is \$142.10/MWh, the same as the manual's value. For the block between 50 and 160 MW the table gives $(27381-11476)/(160-50)=144.59$, which also matches the manual. With the 10 percent adder, 142.10 becomes \$156.31.
:::

### TPS, step by step

::: ornek
**Example, illustrative figures.** A constraint needs 60 effective MW of relief. The Energy Price is \$30/MWh. For simplicity, Loss and Congestion are set to zero.

| Owner | MW | Cost (\$/MWh) | dfax | Effective MW | Effective Cost | Cumulative |
|---|---:|---:|---:|---:|---:|---:|
| C | 100 | 60 | 0.30 | 30.0 | 100.00 | 30.0 |
| F | 40 | 60 | 0.25 | 10.0 | 120.00 | 40.0 |
| A | 200 | 70 | 0.30 | 60.0 | 133.33 | 100.0 |
| D | 80 | 66 | 0.25 | 20.0 | 144.00 | 120.0 |
| B | 150 | 75 | 0.30 | 45.0 | 150.00 | 165.0 |
| E | 60 | 69 | 0.25 | 15.0 | 156.00 | 180.0 |
| A | 100 | 90 | 0.30 | 30.0 | 200.00 | 210.0 |

1. Building the rows: for C, effective MW is $100\times 0.30=30$ and Effective Cost is $\lvert(30-60)/0.30\rvert=100$. Owner G's 100 MW unit has a dfax of 0.02, below the 3% cut-off, so it does not count.
2. Clearing: the cumulative total reaches 60 MW on A's first row. The cost-based clearing price is 133.33.
3. Screen: $1.5\times 133.33=200.00$. A's second row sits exactly at 200.00 and gets in, because the rule says "including supply exactly at it". Without it, A's supply would stay at 60 effective MW.
4. Owner totals: A 90, B 45, C 30, D 20, E 15, F 10. The total is 210. Removing the first two leaves 75.
5. Test:

| $j$ | Calculation | $RSI3_j$ | Result |
|---|---|---:|---|
| C | $(210-90-45-30)/60$ | 0.750 | Fails |
| D | $(210-90-45-20)/60$ | 0.917 | Fails |
| E | $(210-90-45-15)/60$ | 1.000 | Fails |
| F | $(210-90-45-10)/60$ | 1.083 | Passes |

A, B, C, D and E are capped. F is not. E fails at exactly 1.000, because the rule says "less than or equal to". With the same supply, if the constraint needed 45 effective MW, the smallest $RSI3$ would be 1.000 and only A, B and C would fail. If it needed 80 effective MW, everyone including F would fail (0.812).
:::

### Price effect in a load pocket

::: ornek
**Example, illustrative figures.** A three-bus network with equal impedances. Line limits: line 1-3 is 200 MW, line 2-3 is 150 MW, and line 1-2 is effectively unlimited. Load: 100 MW at bus 2 and 380 MW at bus 3. Generation: 500 MW at \$20 at bus 1, 300 MW at \$40 at bus 2, and at bus 3 the pocket unit C, 150 MW, with a true cost of \$55. Every case was solved as an LP, and the LMPs were checked by finite differences, moving load by ±0.01 MW.

| Case | C offer | Output 1 / 2 / 3 (MW) | LMP 1 / 2 / 3 (\$/MWh) | Load bill (\$/h) | C profit (\$/h) |
|---|---:|---:|---:|---:|---:|
| As offered | 300.00 | 250 / 200 / 30 | 20 / 40 / 300 | 118,000 | 7,350 |
| No mitigation, \$150 offer | 150.00 | 250 / 200 / 30 | 20 / 40 / 150 | 61,000 | 2,850 |
| PJM, failed TPS, cost + 10% | 60.50 | 250 / 200 / 30 | 20 / 40 / 60.50 | 26,990 | 165 |
| Reference level | 55.00 | 350 / 0 / 130 | 20 / 37.50 / 55 | 24,650 | 0 |

The bill is $100\times 40+380\times 300=118{,}000$ dollars. C produces only 30 MW, but it sets the price for all 380 MW at bus 3. Compared with the \$60.50 case, load pays \$91,010 more. C's profit captures only \$7,185 of that difference. The other \$83,825 goes to congestion rent, because output and dispatch are the same in both cases and only the price changes.

Dispatch flips at \$60. Taking 200 MW from unit 2 and giving 100 MW each to units 1 and 3 changes total cost by $100c-6000$ dollars. That expression is zero at $c=60$. So \$60.50 lowers the price but leaves dispatch alone, while \$55 changes both. Measured at true cost, the first dispatch costs \$14,650/h and the second \$14,150/h. So in this example the 10% adder leaves a \$500/h efficiency loss on top of the price effect.
:::

### Same pocket, conduct and impact

::: ornek
**Example, illustrative figures.** The pocket above, with a \$55 reference. Failing a test means crossing its line. $LMP^{mit}=55$. Impact is measured as $LMP^{as}-55$: 245 for the \$300 offer, 95 for the \$150 offer.

| Rule | Offer | Conduct line | Conduct | Impact line | Impact | Outcome | Bus 3 LMP |
|---|---:|---:|---|---:|---|---|---:|
| MISO broad, NYISO, ISO-NE general | \$300 | \$155 | Fails | \$100 | Fails | Mitigated to \$55 | \$55.00 |
| MISO broad, NYISO, ISO-NE general | \$150 | \$155 | Passes | \$100 | Passes | Stands | \$150.00 |
| ISO-NE constrained | \$300 | \$80 | Fails | \$25 | Fails | Mitigated to \$55 | \$55.00 |
| ISO-NE constrained | \$150 | \$80 | Fails | \$25 | Fails | Mitigated to \$55 | \$55.00 |
| SPP, outside FCA | \$300 | \$68.75 | Fails | \$25 | Fails | Mitigated to \$55 | \$55.00 |
| SPP, outside FCA | \$150 | \$68.75 | Fails | \$25 | Fails | Mitigated to \$55 | \$55.00 |
| SPP, FCA | \$150 | \$64.63 | Fails | \$25 | Fails | Mitigated to \$55 | \$55.00 |

The ISO-NE general rows assume the resource is pivotal. The SPP rows assume the resource passed the local market power gate.

For MISO's $T^{NCA}$: a Net Annual Fixed Cost of \$75,000/MW-year and 1,500 constrained hours give a threshold of \$50/MWh. At the 2,000-hour cap the threshold is \$37.50/MWh. Even at 4,000 hours the threshold stays at \$37.50.
:::

::: dikkat
The \$150 offer passes MISO's broad test. That is not a loophole but headroom built into the design: in a broad area a unit can carry an offer \$100 above its reference indefinitely. PJM gives a pivotal seller no such headroom, but leaves a non-pivotal seller room all the way to the cap. In the same pocket, the \$300 offer drops to \$60.50 in PJM and to \$55 in MISO. The \$150 offer stands under MISO's broad test and drops to \$55 in an ISO-NE constrained area. When anyone discusses a mitigation threshold, the first question is which market and which area.
:::

## Where to find it in the data

::: veri
Mitigation decisions are unit-specific and are not published. Fuel Cost Policies and cost-based offers are confidential. From outside you see the offer itself, the price outcome and the monitors' summaries.

| Result | System | Report or feed | Field and delay |
|---|---|---|---|
| PJM Regulation TPS result | Markets Gateway | Regulation Award tab | `TPS Result` column. Visible only to the participant |
| PJM dfax cut-off | PJM | Report name not in the notes | Posted when a value other than 3% is used (OA §6.4.1(f)) |
| PJM offers | Data Miner 2 | `energy_market_offers` | Four months' delay, masked |
| PJM price effect | Data Miner 2 | `da_hrl_lmps`, `rt_fivemin_hrl_lmps` | Energy, congestion and loss columns, by `pnode_id` |
| PJM share with local market power | IMM | State of the Market, Section 3 | Text and tables |
| MISO offers | MISO Market Reports | `_da_co.zip`, `_rt_co.zip` | 90 days, masked unit codes |
| SPP offers | `Markets/HistoricalOffers/` | `DA-ENERGY-OFFERS`, `RTBM-ENERGY-OFFERS` | 90 days, masked `RCode` |
| ISO-NE offers | ISO Express | `hbdayaheadenergyoffer` | 3 to 4 months, masked Asset ID |
| NYISO offers | NYISO bid data | File path not verified in the notes | 3 months, anonymous |
| ERCOT constraint competitiveness | Public API | `/np6-86-cd/shdw_prices_bnd_trns_const` | `CCTStatus`, per SCED run |
| ERCOT offers | ERCOT | NP3-966-ER, NP3-965-ER | 60 days, named resource |
| Gas and Hub reference | EIA | Daily Prices | TETCO-M3, PJM Western Hub |

What the monitors measure: in PJM, 17.1% of the marginal intervals with local market power had a positive markup (2025). An LMP that lands exactly on a reference such as \$55 looks like mitigation from outside, but it is not proof. The unit may simply have offered at that cost.
:::
