---
id: regulasyon-pjm
track: rezerv
title: "Regulation payments: Order 755 and PJM"
minutes: 30
status: taslak
as_of: 2026-11-01
updated: 2026-11-04
labs: []
source_metadata_lang: tr
sources:
  - title: "18 CFR 35.28, compensation for frequency regulation service"
    url: "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28"
    section: "(g)(8)"
  - title: "FERC Order No. 755, Docket RM11-7-000, 76 FR 67260, 2011-10-31, yürürlük 2011-12-30"
    url: "https://www.govinfo.gov/content/pkg/FR-2011-10-31/pdf/2011-27622.pdf"
    section: "76 FR 67261, 67270"
  - title: "PJM Manual 11: Energy and Ancillary Services Market Operations, Rev. 137, 2026-07-28"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "3.4, 3.5, 3.6.2, 3.7.1 to 3.7.6, 3.8.1, 3.10"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 104"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "4.2"
  - title: "PJM Manual 12: Balancing Operations, Rev. 57, yürürlük 2026-04-22"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m12.pdf"
    section: "4.4.5, PDF s. 48-50"
  - title: "Monitoring Analytics, PJM State of the Market Q2 2026, Section 10"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf"
    section: "Regulation, s. 2, 665, 731, 737"
  - title: "Monitoring Analytics, PJM State of the Market 2025, Section 10"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec10.pdf"
    section: "s. 2, 621-622"
  - title: "PJM Regulation Redesign Phase 2 FAQ"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/ancillary/regulation-redesign-phase-2-faqs.pdf"
    section: "Go-live tarihi"
  - title: "PJM Data Miner 2 Release Notes"
    url: "https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx"
    section: "Release 25.09 ve 26.12"
  - title: "PJM Markets Gateway araç sayfası"
    url: "https://www.pjm.com/markets-and-operations/etools/markets-gateway"
    section: "Regulation Redesign Phase 2 schema, 2026-09-23"
  - title: "gridstatus pjm.py (ikincil kaynak, alan adları)"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/pjm.py"
    section: "reserve_market_results"
quiz:
  - q: "Two resources compete for the same requirement. Both have a zero mileage offer and zero LOC. A: capability offer 18 dollars, historic score 0.95. B: capability offer 16 dollars, historic score 0.80. Which one ranks ahead?"
    choices:
      - "B, because its offer is lower"
      - "A: its adjusted offer is 18.947 dollars, B's is 20.000"
      - "They tie, because the uniform price is the same for both"
      - "B: its adjusted offer is 12.800 dollars, A's is 17.100"
    answer: 1
    why: "PJM divides the offer by the score; it does not multiply. 18/0.95 = 18.947 and 16/0.80 = 20.000. A low-scoring resource has to supply more MW for each effective MW, so it stays expensive per effective MW."
  - q: "In one interval the RMCP is 80 dollars. The marginal resource's adjusted mileage offer is 0.50 dollars. Another cleared resource has an adjusted mileage offer of 2.00 dollars, the highest among those cleared. What is the RMCCP?"
    choices:
      - "79.50 dollars"
      - "80.00 dollars"
      - "78.00 dollars"
      - "82.00 dollars"
    answer: 2
    why: "RMMCP is the highest adjusted mileage offer among the cleared resources, not the marginal resource's. So RMMCP = 2.00 dollars. RMCCP is the residual: 80 - 2 = 78.00 dollars. That number is nobody's offer."
  - q: "One interval for a resource assigned 100 MW: PS 0.90, RMCCP 60 dollars, RMMCP 3 dollars, mileage ratio 1.2. What is its credit for these five minutes, in dollars?"
    choices:
      - "530.00"
      - "477.00"
      - "472.50"
      - "5,724.00"
    answer: 1
    why: "Capability: 100 × 0.90 × 60 / 12 = 450 dollars. Mileage: 100 × 0.90 × 1.2 × 3 / 12 = 27 dollars. Total 477 dollars. 530 forgets the score. 472.50 forgets the ratio. 5,724 forgets to divide by 12: the price is hourly and the interval is five minutes."
  - q: "AReg is 10 MW. The resource misses the signal by 2.5 MW in every sample. In the first interval the average absolute signal is 10 MW; in the second it is close to zero. What are the PS values?"
    choices:
      - "Both 0.75, because the error is the same"
      - "0.75 and 0.50: the error is the same, but the denominator depends on the size of the signal"
      - "0.75 and 1.00: with no signal, no error counts"
      - "0.50 and 0.75: an error weighs more on a large signal"
    answer: 1
    why: "The denominator is 0.5 × average signal + 0.5 × AReg. In the first interval the error is 2.5/10 = 0.25, so PS is 0.75. In the second it is 2.5/5 = 0.50, so PS is 0.50. This is exactly the IMM's objection: the same behavior gets a different score depending on the signal."
  - q: "A resource's five-minute PS is 0.24. RMCCP is high and the opportunity cost in that interval is large. What does it receive for this interval?"
    choices:
      - "24 percent of the credit, with the LOC credit paid in full"
      - "The capability credit is zero; mileage and LOC are paid"
      - "Credit and LOC are both zero: below 25 percent the interval pays nothing"
      - "The hourly average score is what counts, so one interval changes nothing"
    answer: 2
    why: "Below 25 percent both the credit and the LOC are zero. In the example, R1 earns 314.54 dollars at PS 0.25 and nothing at PS 0.24. The score is continuous, but there is a cliff at the bottom, and the cliff applies to each five-minute interval."
---

Regulation is the service that holds frequency in balance from one second to the next. The resource does not produce a steady output; it moves up and down to follow the operator's control signal. In the US, regulation is paid in two parts: one for standing ready, one for moving. FERC Order 755 made that structure mandatory in 2011. PJM's market is small but expensive. The half-hourly requirement runs from 550 to 750 effective MW, the weighted clearing price was \$136.40/MW for January through June 2026, and providers were paid \$411.7M (IMM, Q2 2026). Monthly averages ranged from \$96.58 (May) to \$196.42 (February). A resource cannot read its revenue off that price. Revenue depends on three more things: a five-minute performance score, the mileage ratio and opportunity cost. The rules do not stand still either: PJM changed the design on 2025-10-01 and plans to change it again on 2026-12-01.

## How it works

### What Order 755 requires

FERC is the federal agency that regulates interstate wholesale electricity markets. Order 755 was published in the Federal Register on 2011-10-31 and took effect on 2011-12-30. The rule now sits at 18 CFR 35.28(g)(8). It gives no equation. It sets three conditions:

1. Payment is based on the service actually provided.
2. There is a **capacity payment**, and it includes the marginal unit's opportunity cost.
3. There is a **payment for performance**. It reflects the amount of service the resource provides while it follows the signal accurately.

The rule applies to FERC-approved ISOs and RTOs. An ISO or RTO runs a region's transmission grid and its wholesale market together. Order 755 asks for two things at once: a two-part payment, and accuracy reflected in the payment. In its words: "to institute a two-part payment for frequency regulation and to account for a resource's accuracy in its compensation" (76 FR 67270).

### Five steps in PJM

This section covers the Phase 1 rules. They have applied since 2025-10-01 and are in force as of 2026-11-01.

1. **Offer.** A resource submits two offers. The **capability offer** is the price of standing ready, in dollars/MW. The **mileage offer** is the price of moving, in dollars/ΔMW. PJM adds **LOC** to these. LOC (lost opportunity cost) is the profit a resource gives up when it shifts its energy output so that it can provide regulation.
2. **Clearing.** The ASO (Ancillary Service Optimizer) clears regulation and reserves half an hour ahead. The half-hourly requirement is 550 effective MW (nonramp), 650 (shoulder) and 750 (ramp). **Effective MW** is physical MW multiplied by the historic score: 1 MW with a score of 0.80 counts as 0.80 effective MW. Each resource's total cost is divided by its historic score, and the resources are then ranked from cheapest to most expensive. If the engine cannot meet both the regulation and the reserve requirements, regulation takes priority.
3. **Price.** Three prices come out every five minutes: RMCP (the total clearing price), RMMCP (the mileage part) and RMCCP (the capability part). In clearing, LOC is a forecast; pricing (the LPC, Locational Pricing Calculator) uses the actual value.
4. **Credit.** Every five minutes the resource earns a credit: assigned MW times that interval's score times the prices. If this credit does not cover its cost, LOC included, the shortfall is paid afterward. That payment is the **LOC credit**, and it is handled as uplift. Uplift is a payment made outside the market price.
5. **Cost.** The cost of regulation is charged to LSEs. An LSE (Load Serving Entity) sells electricity to end-use customers. Each LSE pays in proportion to its share of real-time load. That share is called its load ratio share.

### What mileage is

Mileage is the absolute sum of the movement the control signal asks for. M11 defines it this way: one full cycle from full raise to full lower and back to neutral is "four miles." On a normalized signal, the path 0, +1, −1, 0 is 1 + 2 + 1 = 4.

Mileage is measured separately because net energy does not show movement. Up and down movements cancel out in net energy. Mileage counts both.

### Where LOC comes from

A generator that provides regulation cannot sit at its most profitable point for energy. To swing around the signal, it settles at an operating point called the **regulation set point**. Every MW between the output LMP would call for and this set point is lost profit. M11 describes it as a geometric area: the area between the LMP line and the resource's energy offer curve. The score multiplies this area too.

Since 2025-10-01 the upper bound has been the **Tracking Ramp-Limited Desired MW**, the output the resource can actually reach at its ramp rate. Regulation reserves part of the ramp rate for itself, and the calculation subtracts that part.

### When the design changed

| Item | Before 2025-10-01 | Phase 1, from 2025-10-01 | Phase 2, planned for 2026-12-01 |
|---|---|---|---|
| Signal | RegA slow, RegD fast | One signal | Separate up and down markets (RegUp, RegDn) |
| Clearing period | Hour | Half hour | 30-minute offers. Rule text not read |
| Conversion | Marginal benefit factor (MBF) and MRTS | None | Not read |
| Performance | Three equal parts: delay, correlation, precision | Precision only, M12 formula | Not read |
| LOC | No ramp tracking | Tracking Ramp-Limited Desired MW | IMM asks for fixes first |

The FERC docket for Phase 1 is ER24-1772-000: filed 2024-04-16, accepted 2024-06-14 (187 FERC ¶ 61,173). Phase 2 was first planned for 2026-10-01 and then moved to 2026-12-01. PJM's FAQ says "The new go-live date is Dec. 1, 2026". So when this lesson was written, Phase 2 was not live; it was planned for a month later. Whether the date changed again after the IMM's Q2 report was not verified. M11 Rev. 137 (2026-07-28) contains no Phase 2 text, so this lesson does not calculate Phase 2.

### The monitor's objections

The IMM (Independent Market Monitor) is PJM's independent market monitor. It calls the new design a "significant improvement" over the old one, but it has two objections to Phase 1. The definition of opportunity cost is wrong, and it affects prices. The definition of performance is wrong. The IMM writes that Phase 1 is "significantly increasing market prices above the efficient and competitive level." It describes the results as "not competitive." By the same report, the market failed the three pivotal supplier test (TPS) in 91.8 percent of half-hours in the first half of 2026.

These are one monitor's views. PJM's response is not in the notes. On our reading, the two objections pull in opposite directions. Fixing LOC would lower the price fast resources receive. Fixing the performance denominator would raise scores in hours with a slow or neutral signal. We have not put numbers on these effects.

## Calculation

### The shape of Order 755

The rule gives no equation. Written out from its components, it looks like this. The notation is ours:

::: formul
$$\text{Payment}=\underbrace{P^{cap}\cdot Q}_{\text{includes marginal } LOC}+\underbrace{P^{perf}\cdot M\cdot A}_{\text{mileage, accuracy}}$$
:::

### PJM: clearing

::: formul
$$\text{Mileage}=\sum_{i=1}^{n}\lvert Reg_i-Reg_{i-1}\rvert$$

$$\mathrm{AdjCap}_r=\frac{CapOffer_r}{PS^{hist}_r},\quad \mathrm{AdjMile}_r=\frac{MileOffer_r\cdot HistMileage}{PS^{hist}_r},\quad \mathrm{AdjLOC}_r=\frac{LOC_r}{PS^{hist}_r}$$

$$Rank_r=\mathrm{AdjCap}_r+\mathrm{AdjLOC}_r+\mathrm{AdjMile}_r,\qquad EffMW_r=MW_r\cdot PS^{hist}_r$$

$$RMCP=\max_{r\in\text{cleared}}Rank_r,\quad RMMCP=\max_{r\in\text{cleared}}\mathrm{AdjMile}_r,\quad RMCCP=RMCP-RMMCP$$
:::

### PJM: opportunity cost and ramp

M11 describes LOC as a geometric area. The integral below writes that area out; it is not M11's own notation.

::: formul
$$LOC_{r,t}=PS_{r,t}\int_{SP_{r,t}}^{D^{lmp}_{r,t}}\big(LMP_{t}-c_r(q)\big)\,dq$$

$$D^{lmp}_t=D_{t-1}\pm Ramp_t,\qquad RR^{reduced}=\max\Big(0,\ RR^{econ}-\frac{AREG}{5\text{ min}}\Big)$$
:::

### PJM: performance score

The score is computed from 10-second samples and averaged over the interval. There is a 10-second latency allowance.

::: formul
$$\bar S=\frac1n\sum_{i=1}^{n}\lvert S_i\rvert,\qquad \varepsilon_i=\frac{\lvert R_i-S_i\rvert}{0.5\,\bar S+0.5\,AReg},\qquad PS=1-\frac1n\sum_{i=1}^{n}\varepsilon_i$$
:::

### PJM: settlement, every five minutes

::: formul
$$C^{cap}_{r,t}=\frac{MW_{r,t}\cdot PS_{r,t}\cdot RMCCP_t}{12},\qquad C^{mile}_{r,t}=\frac{MW_{r,t}\cdot PS_{r,t}\cdot MR_t\cdot RMMCP_t}{12},\qquad MR_t=\frac{M_t}{M^{hist}}$$

$$C^{LOC}_{r,t}=\max\left(\frac{Offer+OC^{intra}+OC^{shoulder}}{12}-\big(C^{cap}_{r,t}+C^{mile}_{r,t}\big),\ 0\right)$$
:::

### The old design, before 2025-10-01

This formula no longer applies. You need it to read old data.

::: formul
$$EffMW^{RegA}=MW\cdot PS,\qquad EffMW^{RegD}=MW\cdot PS\cdot MBF$$
:::

### Terms

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $P^{cap}$, $Q$ | Capacity price and quantity. The price includes the marginal unit's opportunity cost | \$/MW, MW | 18 CFR 35.28(g)(8) |
| $P^{perf}$, $M$, $A$ | Performance price, amount of movement, accuracy | \$/ΔMW, ΔMW, unitless | 18 CFR 35.28(g)(8) |
| $Reg_i$ | Value of the control signal at instant $i$ | MW or normalized | M11 Section 3 |
| $CapOffer_r$ | Resource $r$'s capability offer | \$/MW | M11 3.7 |
| $MileOffer_r$ | Resource $r$'s mileage offer | \$/ΔMW | M11 3.7 |
| $HistMileage$ | Rolling 30-day daily average of signal mileage | ΔMW/MW | M11 3.5, 3.7.1.2 |
| $PS^{hist}_r$ | Historic score. Rolling average of the last 200 intervals operated, blended with the qualification score at first | 0 to 1 | M12 PDF pp. 48-49 |
| $LOC_r$ | Opportunity cost estimate that enters the ranking | \$/MW | M11 3.5 to 3.8 |
| $Rank_r$ | Ranking value, total cost per effective MW | \$/effective MW | M11 3.7 |
| $MW_r$, $EffMW_r$ | Physical MW and effective MW. Since 2025-10-01 effective MW is $MW\cdot PS^{hist}$ for every resource | MW | M11 3.7.2 |
| $RMCP$ | Regulation Market Clearing Price, the total clearing price | \$/effective MW | M11 3.8.1 |
| $RMMCP$ | Regulation Market Mileage Clearing Price. M11 Section 2 still uses the old label RMPCP | \$/effective MW | M11 3.8.1 |
| $RMCCP$ | Regulation Market Capability Clearing Price. It is the residual | \$/effective MW | M11 3.8.1 |
| $LOC_{r,t}$ | Scored lost profit in interval $t$, as an area | \$/hour | M11 3.5 to 3.8 |
| $SP_{r,t}$ | Regulation set point | MW | M11 3.5 to 3.8 |
| $D^{lmp}_t$, $D_{t-1}$ | Tracking Ramp-Limited Desired MW and its value in the previous interval | MW | M11 3.5 to 3.8 |
| $Ramp_t$ | Movement allowed in the interval: reduced ramp rate times duration | MW | M11 3.5 to 3.8 |
| $LMP_t$ | Energy price for the interval | \$/MWh | M11 3.5 to 3.8 |
| $c_r(q)$ | The resource's energy offer curve at $q$ MW | \$/MWh | M11 3.5 to 3.8 |
| $RR^{econ}$, $RR^{reduced}$ | Economic ramp rate, and the same rate net of the regulation share | MW/min | M11 3.5 to 3.8 |
| $AReg$, $AREG$ | Assigned regulation | MW | M12 4.4.5 |
| $S_i$, $R_i$ | Signal and response, 10-second samples | MW | M12 4.4.5 |
| $n$ | Number of samples in the interval. One every 10 seconds, 30 in five minutes | count | M12 4.4.5 |
| $\bar S$ | Average of the absolute signal | MW | M12 4.4.5 |
| $\varepsilon_i$ | Relative error of sample $i$ | unitless | M12 4.4.5 |
| $PS_{r,t}$ | Actual score for the interval. Below 0.25, credit and LOC are zero. M12 also has a separate 40 percent disqualification threshold | 0 to 1 | M12 4.4.5, M28 4.2 |
| $MW_{r,t}$ | MW assigned in the interval | MW | M28 4.2 |
| $M_t$, $M^{hist}$ | Five-minute requested mileage, daily historic requested mileage | ΔMW/MW | M28 4.2 |
| $MR_t$ | Mileage ratio | unitless | M28 4.2 |
| $Offer$, $OC^{intra}$, $OC^{shoulder}$ | Offer cost and two opportunity cost items, hourly | \$/hour | M28 4.2 |
| 12 | Number of five-minute intervals in an hour | count | M28 4.2 |
| $MBF$ | Marginal benefit factor, the RegD conversion in the old design | unitless | IMM 2025, Section 10 |

The equation image in M12 has the stray words "1/n false" printed in it. The verification pass saw this in the page image. We treat it as a typo.

### How the markets differ

| Market | Capacity price | Mileage price | Movement measure | Accuracy |
|---|---|---|---|---|
| PJM | RMCCP = RMCP − RMMCP | RMMCP, highest adjusted mileage offer | Signal mileage, through a ratio | 10-second precision score, per five minutes |
| NYISO | Shadow price minus marginal movement bid × multiplier | Marginal movement bid | Instructed change over six seconds | KPI from a performance index, plus a charge at 1.1 |
| MISO | Regulating Reserve MCP | `REGMILEAGEMCP`, highest mileage offer among qualifying cleared resources | Deployed mileage. A monthly deployment factor folds the expected cost into the offer | Failure Mileage Performance Test |
| SPP | Regulation-Up and Regulation-Down, separate MCPs | Mileage MCP | Four-second output, net of energy and reserve ramps | Actual against instructed. Attachment AE not read |
| ISO-NE | Not read | Not read | Not read | Not read |
| CAISO | Not read | Not read | Not read | Not read |

For detail, see the lesson "Regulation in NYISO, MISO and SPP". No primary text was read for ERCOT. The FERC rule binds FERC-approved ISOs, while ERCOT's rules come from the Texas commission. So we expect that Order 755 does not bind ERCOT, but we have not confirmed this from a document.

"Pay for performance" does not mean the same thing everywhere. In PJM the score multiplies both capacity and mileage, so an interval scored 0.8 loses 20 percent of everything. MISO's capacity payment has no such multiplier; accuracy goes through a separate test. This reading is ours.

PJM has one more distinction. Its price is per effective MW, it puts LOC into the ranking, and where needed it pays a LOC credit on top. Order 755 itself describes this two-part arrangement: PJM puts an ex ante estimate into the price and makes ex post make-whole payments (76 FR 67261). A make-whole payment tops a resource up to its cost.

::: dikkat
**RMMCP is not dollars per mile.** The offer is in dollars/ΔMW, but in the ranking it is multiplied by historic mileage. The RMMCP that comes out is in dollars/effective MW. That is why the credit multiplies the mileage ratio ($MR$), not the mileage itself. If you also multiply the price by $HistMileage$, you count mileage twice.

**RMMCP does not come from the marginal resource.** RMCP comes from the resource at the end of the stack. RMMCP is the highest adjusted mileage offer among the cleared resources, which is usually a different resource. RMCCP is the difference between the two and is nobody's offer.

**The clearing score and the payment score differ.** The ranking uses $PS^{hist}$; the credit uses that interval's $PS_{r,t}$. The requirement is in effective MW; the assignment is in physical MW.

**$LOC_r$ and $LOC_{r,t}$ are not in the same unit.** The ranking value is in dollars/MW; the area calculation is in dollars/hour. The notes do not give the conversion step between them.
:::

## Example

::: ornek
**This is an example.** The offers, scores, historic mileage and mileage ratio are made up. Only the 550 effective MW is real (the nonramp requirement, IMM Q2 2026). The last two steps use the IMM's own numbers, and they say so. The calculation was run in Python, and the clearing was checked with the HiGHS solver. Inputs: requirement 550 effective MW, $HistMileage$ = 12 ΔMW/MW.

**Step 1. Adjust and rank the offers.**

| Resource | MW | $PS^{hist}$ | Eff. MW | Cap | Mile | LOC | AdjCap | AdjLOC | AdjMile | Rank |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 battery | 200 | 0.95 | 190.0 | 18 | 0.10 | 0 | 18.947 | 0.000 | 1.263 | 20.211 |
| R4 hydro | 100 | 0.90 | 90.0 | 30 | 0.05 | 8 | 33.333 | 8.889 | 0.667 | 42.889 |
| R2 CT | 150 | 0.85 | 127.5 | 25 | 0.05 | 20 | 29.412 | 23.529 | 0.706 | 53.647 |
| R5 DSR | 60 | 0.92 | 55.2 | 60 | 0.02 | 0 | 65.217 | 0.000 | 0.261 | 65.478 |
| R3 steam | 200 | 0.80 | 160.0 | 15 | 0.02 | 45 | 18.750 | 56.250 | 0.300 | 75.300 |

For R1: $18/0.95 = 18.947$, $0.10\times 12/0.95 = 1.263$. Note that R3 has the lowest capability offer, but its LOC sends it to the end of the stack.

**Step 2. Clearing.** Cumulative effective MW: 190, 280, 407.5, 462.7. The remaining 87.3 MW comes from R3. R3 is marginal. Its assigned physical MW: $87.3/0.80 = 109.125$.

**Step 3. Prices.**

- RMCP = \$75.30/MW. This is both R3's Rank value and the solver's dual value.
- RMMCP = \$1.263/MW. This is R1's adjusted mileage. R3's own value is 0.300.
- RMCCP = $75.300 - 1.263 = 74.037$ dollars/MW.

This is where Order 755's "marginal unit's opportunity cost" condition shows up. R3's adjusted LOC of 56.250 dollars is 74.7 percent of RMCP and goes into RMCCP. So every resource receives the marginal unit's lost profit inside the capability price. RMCCP is 0.963 dollars below R3's own capability plus LOC (75.000), because the mileage part comes from R1.

**Step 4. Score and mileage.** To keep it short we use six samples; a real five-minute interval has 30. We do not apply the latency allowance. AReg is 10 MW. Signal: 10, 10, 8, 6, 7, 9. Response: 9, 9.5, 8, 5, 6.5, 8.5.

- Signal mileage: 0 + 2 + 2 + 1 + 2 = 7 ΔMW, or 0.7 per MW.
- $\bar S = 8.333$. Denominator: $0.5\times 8.333 + 0.5\times 10 = 9.167$.
- Errors: 0.1091, 0.0545, 0, 0.1091, 0.0545, 0.0545. Average 0.0636.
- $PS = 1 - 0.0636 = 0.9364$.

**Step 5. R1's five-minute credit.** 200 MW, interval score 0.93, mileage ratio 1.15. These two values are assumptions.

- Capability: $200\times 0.93\times 74.037/12 = 1{,}147.57$ dollars.
- Mileage: $200\times 0.93\times 1.15\times 1.263/12 = 22.52$ dollars.
- Total **\$1,170.09**. Mileage is 1.92 percent of it.

The small mileage share is not peculiar to this example. According to the IMM, almost all of the price in the first half of 2026 was the capability part.

**Step 6. How the score cuts revenue.** Same R1, same prices:

| Interval score | Total credit |
|---:|---:|
| 1.00 | \$1,258.16 |
| 0.93 | \$1,170.09 |
| 0.70 | \$880.71 |
| 0.25 | \$314.54 |
| 0.24 | \$0.00 |

**Step 7. The whole interval and the LOC check.** We assume each resource other than R1 and R3 has an interval score equal to its historic score, and R3's interval score is 0.78. The mileage ratio is 1.15 for everyone. The required amount is $(Offer + OC)/12$. Here $Offer$ is MW × (Cap + Mile × $HistMileage$) and $OC$ is MW × LOC × score. $OC^{intra}$ and $OC^{shoulder}$ are combined into one item. This split is for the example; it is not M28's definition.

| Resource | Assigned MW | Score | Capability | Mileage | Clearing credit | Required | LOC credit |
|---|---:|---:|---:|---:|---:|---:|---:|
| R1 | 200.000 | 0.93 | 1,147.57 | 22.52 | 1,170.09 | 320.00 | 0.00 |
| R4 | 100.000 | 0.90 | 555.28 | 10.89 | 566.17 | 315.00 | 0.00 |
| R2 | 150.000 | 0.85 | 786.64 | 15.43 | 802.08 | 532.50 | 0.00 |
| R5 | 60.000 | 0.92 | 340.57 | 6.68 | 347.25 | 301.20 | 0.00 |
| R3 | 109.125 | 0.78 | 525.15 | 10.30 | 535.46 | 457.78 | 0.00 |

The total cost of the five minutes is **\$3,421.04**. An LSE with a 3 percent load share pays \$102.63.

The LOC credit is zero throughout, because the uniform price already covers cost. Suppose R3's actual LOC after pricing had come out at \$150/MW: $OC = 109.125\times 150\times 0.78 = 12{,}767.62$ dollars/hour. The required amount is $(1{,}663.06 + 12{,}767.62)/12 = 1{,}202.56$ dollars. The clearing credit is 535.46 dollars. The **LOC credit would be \$667.10**. This money does not enter RMCP; it is handled as uplift.

**Step 8. The LOC area, a separate small example.** Energy offer $c(q) = 30 + 0.2\,(q-300)$ dollars/MWh, LMP 60 dollars/MWh, set point 300 MW, previous desired MW 320, economic ramp 10 MW/min, assigned regulation 20 MW, score 0.90.

- $RR^{reduced} = \max(0,\ 10 - 20/5) = 6$ MW/min. That is 30 MW in five minutes.
- $D^{lmp} = 320 + 30 = 350$ MW.
- Area: $\int_{300}^{350}(60 - c(q))\,dq = 1{,}250$ dollars/hour.
- With the score: $0.90\times 1{,}250 = 1{,}125$ dollars/hour, or 93.75 dollars per interval.
- Without subtracting the regulation share, the upper bound would be $320 + 5\times 10 = 370$ MW and the area 1,610 dollars/hour. The ramp share shrank the area by 22 percent.

**Step 9. Why mileage is paid separately.** Let a 30 MW resource swing between +30 and −30 every minute for an hour. Net energy is zero. Mileage is 3,600 ΔMW in the hour, or 120 ΔMW/MW. In one five-minute settlement interval the same swing is 300 ΔMW, or 10 ΔMW/MW. Compare such a number with $HistMileage$ only on the same time basis. M11 3.5 measures mileage over the market interval and calls historic mileage a "rolling 30-day daily average"; M28 4.2.1 divides five-minute requested mileage by the "daily historic requested mileage". Neither manual states which interval length the historic figure is expressed in (checked 2026-11-04), so the example's made-up 12 ΔMW/MW is not set against this swing.

**Step 10. The old RegD flaw, in the IMM's numbers.** 1.0 MW of RegD, offer \$2, MBF 0.5, score 1.0: 0.5 effective MW, or \$4 per effective MW. At an MBF of 0.001, 1 MW of RegD is 0.001 effective MW; paid as 1 MW, it is overpaid 1,000 times. The IMM puts it as "up to 1,000 times the correct price" (2025 report, p. 622). Phase 1 has no MBF.

**Step 11. The score dispute, in the IMM's numbers.** The IMM's 100 MW example: with an average signal of 2.7 MW, PJM's method gives 0.6981. When signal and response both shift up 10 MW, it gives 0.7249. The IMM's method gives 0.8450. The denominators are 51.35 and 56.35. Working back: $(1-0.6981)\times 51.35 = 15.5$ and $(1-0.7249)\times 56.35 = 15.5$ MW. So the average absolute error is the same in both cases. The score changed only because of the denominator. Divide the same 15.5 MW by 100 and you get 0.8450. This last link is our inference; the IMM's text does not state it.

**Step 12. Scale check, real numbers.** According to the IMM, from January through June 2026 the weighted clearing price was \$136.40/MW, total cost \$138.61/MW, and payments to regulation providers \$411.7M.

- Payments divided by total cost divided by 4,344 hours: $411.7\text{M}/138.61/4{,}344 = 684$ MW. That falls inside the 550-750 band.
- Batteries received \$101.0M for 745,738 effective MW-hours. That is \$135.44, very close to the weighted price.
- 745,738 / 4,344 = 172 MW on average. Their share was 25.6 percent, which implies a total of 671 MW. The two routes agree.
- \$136.40 × 730 hours = \$99.6/kW-month. This is a ceiling: it assumes the resource clears every hour with a score of 1.00. It is not a revenue forecast.

Our example's \$75.30 price is below the real average.
:::

::: dikkat
**There are two different 12s.** In the example $HistMileage$ is 12, and the number of intervals in an hour is also 12. That is a coincidence. The first is a made-up input; the second is a constant. Do not mix them up in your own calculation.

**A backtest crosses two breaks.** On 2025-10-01 hourly clearing became half-hourly, and RegA and RegD were removed. Under the 2026-12-01 plan the product splits in two. A revenue model built on a single signal does not carry past Phase 2.

**The average price is not the price you get.** \$136.40 is an average with no score applied. A resource scoring 0.8 loses 20 percent of everything in that interval, because in PJM the score multiplies both capacity and mileage.
:::

## Where to find it in the data

::: veri
**System:** PJM Data Miner 2. The API requires a key: `api.pjm.com` returned 403 to a keyless call on 2026-11-01.

| What | Feed | Field | Note |
|---|---|---|---|
| Five-minute prices | `reg_prices` | `mileage_clearing_price`, `regulation_quantity` | Names changed with release 25.09 on 2025-09-30: formerly `performance_clearing_price`, `reserve_quantity`. The MBF column was removed |
| Regulation clearing results | `reg_market_results` | Hourly RegA and RegD mileage is now null | Marks the end of the old design |
| Capability and mileage price | `reserve_market_results` | `reg_ccp`, `reg_pcp` | Field names from the gridstatus code, a secondary source |
| Feeds M11 names | `ancillary_services_fivemin_hrl`, `reg_zone_prelim_bill` | | Billing data can change until the fifth business day of the following month |
| Period summary | IMM State of the Market, Section 10 | Clearing price, total cost, payments by resource type | Quarterly. The Q3 2026 report was not yet out on 2026-11-01 |

**The 2026-12-01 plan:** Data Miner release 26.12 brings four new feeds: Real-Time Ancillary Service Market Results, Regulation Market Data, Regulation Prices, Regulation Preliminary Billing Data. The ancillary LMP feeds get RegUp and RegDn labels, and the combined labels are dropped. The Train environment has been open since 2026-10-01. The Markets Gateway XML schema changes too (Phase 2 schema, 2026-09-23). Code that reads the name "RTO Regulation Capability" has to switch to the RegUp and RegDn names.

**Series break:** The same feeds cross 2025-10-01. Before it, clearing is hourly; after it, half-hourly.
:::
