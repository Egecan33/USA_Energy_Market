---
id: regulasyon-pjm
track: rezerv
title: "Regulation payments: Order 755 and PJM"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "18 CFR 35.28, compensation for frequency regulation service"
    url: "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28"
    section: "(g)(8)"
  - title: "FERC Order No. 755, Docket RM11-7-000, 76 FR 67260, 2011-10-31, yürürlük 2011-12-30"
    url: "https://www.govinfo.gov/content/pkg/FR-2011-10-31/pdf/2011-27622.pdf"
    section: "76 FR 67262, 67270"
  - title: "PJM Manual 11: Energy and Ancillary Services Market Operations, Rev. 138, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "3.1, 3.2.2 to 3.2.8, 3.4 to 3.8.1, 3.10"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "4.2, 4.3"
  - title: "PJM Manual 12: Balancing Operations, Rev. 58, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m12.pdf"
    section: "4.3.3, 4.4.4, 4.4.5, PDF s. 40, 46-48"
  - title: "PJM, Regulation Up & Down Effective Megawatt Requirement Definition (2026-01-27)"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/ancillary/regulation-up-and-down-effective-megawatt-requirement-definition.pdf"
    section: "Talep tablosu, yıllık gözden geçirme"
  - title: "PJM, Regulation Up/Down Opportunity Cost Calculation Review in LPC Pricing (2026-11-05)"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/ancillary/regulation-up-down-opportunity-cost-calculation-review-in-lpc-pricing.pdf"
    section: "Bölüm 1 ve 2, denklem 1 ile 6, senaryo 2.4"
  - title: "PJM, Tracking Ramp-Limited Desired Megawatt at LMP (2025-09)"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/ancillary/trld-megawatt-at-lmp-for-non-hydro-regulation-opportunity-cost-calculation.pdf"
    section: "Bölüm 2 ile 5, s. 1-3"
  - title: "Monitoring Analytics, PJM State of the Market Q2 2026, Section 10"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf"
    section: "Regulation, s. 2, 665, 731, 735, 737"
  - title: "Monitoring Analytics, PJM State of the Market Q3 2026, Section 10"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec10.pdf"
    section: "Regulation, Phase 2 değerlendirmesi, s. 713"
  - title: "Monitoring Analytics, PJM State of the Market 2025, Section 10"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec10.pdf"
    section: "s. 2, 621-622"
  - title: "PJM Regulation Redesign Phase 2 FAQ (2026-07-13)"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/ancillary/regulation-redesign-phase-2-faqs.pdf"
    section: "Soru 1, 23, 33, 44, 54-57, 67"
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
  - q: "Two resources compete for the same RegUp requirement. Both have a zero mileage offer and zero LOC. A: capability offer 18 dollars, historic score 0.95. B: capability offer 16 dollars, historic score 0.80. Which one ranks ahead?"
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
  - q: "A pool-scheduled resource has only a RegUp assignment, and its five-minute PS is 0.24. RMCCP is high and the opportunity cost in that interval is large. What does it receive for this interval?"
    choices:
      - "24 percent of the credit, with the LOC credit paid in full"
      - "The capability credit is zero; mileage and LOC are paid"
      - "Credit and LOC are both zero: below 25 percent the interval pays nothing"
      - "The hourly average score is what counts, so one interval changes nothing"
    answer: 2
    why: "With one product, both the credit and the LOC are zero below 25 percent. In the example, R1 earns 314.54 dollars at PS 0.25 and nothing at PS 0.24. The score is continuous, but there is a cliff at the bottom, and the cliff applies to each five-minute interval. With both products assigned, the LOC test uses the MW-weighted average of the two scores."
---

Regulation is the service that holds frequency in balance from one second to the next. The resource does not produce a steady output; it moves up and down to follow the operator's control signal. In the US, regulation is paid in two parts: one for standing ready, one for moving. FERC Order 755 made that structure mandatory in 2011. Since 2026-12-01 PJM has bought it as two products: **RegUp** for the part of the signal above zero and **RegDn** for the part below. The market is small but expensive. The half-hourly requirement runs from 550 to 750 effective MW for each product. Under the earlier single-product design the weighted clearing price was \$136.40/MW for January through June 2026, and providers were paid \$411.7M (IMM, Q2 2026). Monthly averages ranged from \$96.58 (May) to \$196.42 (February). A resource cannot read its revenue off that price. Revenue depends on three more things: a five-minute performance score, the mileage ratio and opportunity cost. The rules do not stand still either: PJM changed the design on 2025-10-01 and again on 2026-12-01.

## How it works

### What Order 755 requires

FERC is the federal agency that regulates interstate wholesale electricity markets. Order 755 was published in the Federal Register on 2011-10-31 and took effect on 2011-12-30. The rule now sits at 18 CFR 35.28(g)(8). It gives no equation. It sets three conditions:

1. Payment is based on the service actually provided.
2. There is a **capacity payment**, and it includes the marginal unit's opportunity cost.
3. There is a **payment for performance**. It reflects the amount of service the resource provides while it follows the signal accurately.

The rule applies to FERC-approved ISOs and RTOs. An ISO or RTO runs a region's transmission grid and its wholesale market together. Order 755 asks for two things at once: a two-part payment, and accuracy reflected in the payment. In its words: "to institute a two-part payment for frequency regulation and to account for a resource's accuracy in its compensation" (76 FR 67270).

### Five steps in PJM

This section covers the Phase 2 rules, in force since 2026-12-01 (M11 Rev. 138, M12 Rev. 58, M28 Rev. 105). PJM still sends one signal that moves both ways, but it is split at zero. A RegUp resource follows only the part above zero, a RegDn resource only the part below. A resource assigned both follows the whole signal. Each product has its own requirement, offers, clearing, prices, score and settlement.

1. **Offer.** For each product a resource submits two offers. The **capability offer** is the price of standing ready, in dollars/MW. The **mileage offer** is the price of moving, in dollars/ΔMW. PJM adds **LOC** to these. LOC (lost opportunity cost) is the profit a resource gives up when it shifts its energy output so that it can provide regulation. A price-based offer cannot exceed 50 dollars/MWh per product, and a cost-based offer may carry a margin of at most 6 dollars/MWh per product.
2. **Clearing.** The ASO (Ancillary Service Optimizer) clears regulation and reserves half an hour ahead. The requirement is 550, 650 or 750 effective MW depending on the season and the hour, and it is the same for RegUp and RegDn at launch. PJM reviews it every October. **Effective MW** is physical MW multiplied by the historic score: 1 MW with a score of 0.80 counts as 0.80 effective MW. Each resource's total cost is divided by its historic score, and the resources are then ranked from cheapest to most expensive. If the engine cannot meet both the regulation and the reserve requirements, regulation takes priority.
3. **Price.** For each product three prices come out every five minutes: RMCP (the total clearing price), RMMCP (the mileage part) and RMCCP (the capability part). The prices from clearing are not binding. In clearing, LOC is a forecast; pricing (the LPC, Locational Pricing Calculator) uses the actual value.
4. **Credit.** Every five minutes the resource earns a credit: assigned MW times that interval's score times the prices, separately for each product. If the two products' credits together do not cover its cost, LOC included, the shortfall is paid afterward. That payment is the **LOC credit**, and it is handled as uplift. Uplift is a payment made outside the market price. A self-scheduled resource does not get it.
5. **Cost.** The cost of regulation is charged to LSEs. An LSE (Load Serving Entity) sells electricity to end-use customers. Each LSE pays in proportion to its share of real-time load. That share is called its load ratio share. The LOC credit is charged differently: only net buyers of regulation pay it.

### What mileage is

Mileage is the absolute sum of the movement the control signal asks for. M11 defines it this way: one full cycle from full raise to full lower and back to neutral is "four miles." On a normalized signal, the path 0, +1, −1, 0 is 1 + 2 + 1 = 4.

Mileage is measured separately because net energy does not show movement. Up and down movements cancel out in net energy. Mileage counts both. Since Phase 2 it is measured separately for each product, on that product's side of zero.

### Where LOC comes from

A generator that provides regulation cannot sit at its most profitable point for energy. To swing around the signal, it settles at an operating point called the **regulation set point**. Every MW between the output LMP would call for and this set point is lost profit. M11 describes it as a geometric area: the area between the LMP line and the resource's energy offer curve. It works in both directions: a RegUp unit is usually held below its economic output and loses profit, while a RegDn unit may be held above it and sells the extra energy at a loss.

The same area is used twice. In pricing, PJM divides it by the assigned MW and the historic score, which turns it into dollars/MW, separately for RegUp and RegDn. In settlement, PJM computes one area for the resource, multiplies it by the interval's score, and moves the set point by the **signal bias**: how far the signal really pushed the unit during those five minutes.

Since 2025-10-01 the upper bound has been the **Tracking Ramp-Limited Desired MW**, the output the unit could have reached at its own offered ramp rate had it only followed energy prices. It is a shadow path: it does not depend on what the unit actually did. The ramp that regulation reserves is not subtracted here. That **reduced ramp rate** applies to energy dispatch and to how fast the tracked regulation set point moves.

### When the design changed

| Item | Before 2025-10-01 | Phase 1, 2025-10-01 to 2026-11-30 | Phase 2, from 2026-12-01 |
|---|---|---|---|
| Signal | RegA slow, RegD fast | One signal, one product | One signal split at zero, two products (RegUp, RegDn) |
| Clearing period | Hour | Half hour | Half hour |
| Conversion | Marginal benefit factor (MBF) and MRTS | None | None |
| Performance | Three equal parts: delay, correlation, precision | Precision only, M12 formula | Same formula, one score per product |
| LOC | No ramp tracking | Tracking Ramp-Limited Desired MW | Same tracking. Priced per product; one bias-adjusted area in settlement |

Both phases rest on FERC docket ER24-1772-000, filed 2024-04-16 and accepted 2024-06-14 (187 FERC ¶ 61,173; dates from the IMM's report, the order itself was not read). Phase 2 was first planned for 2026-10-01 and then moved. It went live on 2026-12-01: the three PJM manuals that took effect that day describe only the two-product market, and PJM's public price feeds switched to RegUp and RegDn in the release of the same date.

### The monitor's objections

The IMM (Independent Market Monitor) is PJM's independent market monitor. It calls the Phase 1 design a "significant improvement" over the old one, but it has two objections. The definition of opportunity cost is wrong, and it affects prices. The definition of performance is wrong. The IMM writes that Phase 1 is "significantly increasing market prices above the efficient and competitive level." It describes the results as "not competitive." By the same report, the market failed the three pivotal supplier test (TPS) in 91.8 percent of half-hours in the first half of 2026.

The IMM also opposed Phase 2. It recommends a single product with a single signal, and it asked that Phase 2 wait until the Phase 1 problems were fixed (Q3 2026 report). Phase 2 kept both the opportunity cost tracking and the score formula. On our reading, both objections still stand.

These are one monitor's views. PJM's response is not in the notes. On our reading, the two objections pull in opposite directions. Fixing LOC would lower the price fast resources receive. Fixing the performance denominator would raise scores in hours with a slow or neutral signal. We have not put numbers on these effects.

## Calculation

### The shape of Order 755

The rule gives no equation. Written out from its components, it looks like this. The notation is ours:

::: formul
$$\text{Payment}=\underbrace{P^{cap}\cdot Q}_{\text{includes marginal } LOC}+\underbrace{P^{perf}\cdot M\cdot A}_{\text{mileage, accuracy}}$$
:::

### PJM: clearing

Every line below is run twice, once for RegUp and once for RegDn. The product index is left out to keep the formulas readable.

::: formul
$$\text{Mileage}=\sum_{i=1}^{n}\lvert Reg_i-Reg_{i-1}\rvert$$

$$\mathrm{AdjCap}_r=\frac{CapOffer_r}{PS^{hist}_r},\quad \mathrm{AdjMile}_r=\frac{MileOffer_r\cdot HistMileage}{PS^{hist}_r},\quad \mathrm{AdjLOC}_r=\frac{LOC_r}{PS^{hist}_r}$$

$$Rank_r=\mathrm{AdjCap}_r+\mathrm{AdjLOC}_r+\mathrm{AdjMile}_r,\qquad EffMW_r=MW_r\cdot PS^{hist}_r$$

$$RMCP=\max_{r\in\text{cleared}}Rank_r,\quad RMMCP=\max_{r\in\text{cleared}}\mathrm{AdjMile}_r,\quad RMCCP=RMCP-RMMCP$$
:::

### PJM: opportunity cost and ramp

M11 describes LOC as a geometric area. The integral below writes that area out; it is not M11's own notation.

::: formul
$$Area_{r,t}(SP)=\int_{SP}^{D^{lmp}_{r,t}}\big(LMP_{t}-c_r(q)\big)\,dq\ \ge 0$$

$$\text{pricing:}\quad \mathrm{AdjLOC}_r=\frac{Area_{r,t}(SP_{r,t})}{MW_{r,t}\cdot PS^{hist}_r},\qquad \text{settlement:}\quad OC^{intra}_{r,t}=PS_{r,t}\cdot Area_{r,t}(SP^{bias}_{r,t})$$

$$SP^{bias}_{r,t}=SP_{r,t}+MW_{r,t}\cdot b_t,\qquad 0\le b^{Up}_t\le 1,\quad -1\le b^{Dn}_t\le 0$$

$$D^{lmp}_t=D^{lmp}_{t-1}\pm 5\cdot RR^{econ},\qquad RR^{reduced}=\max\Big(0,\ RR^{econ}-\frac{AREG}{5\text{ min}}\Big)$$
:::

### PJM: performance score

The score is computed from 10-second samples and averaged over the interval. There is a 10-second latency allowance: each signal value is compared with the response at the same instant and ten seconds later, and the smaller error counts. RegUp and RegDn each get their own score.

::: formul
$$\bar S=\frac1n\sum_{i=1}^{n}\lvert S_i\rvert,\qquad \varepsilon_i=\frac{\lvert R_i-S_i\rvert}{0.5\,\bar S+0.5\,AReg},\qquad PS=1-\frac1n\sum_{i=1}^{n}\varepsilon_i$$
:::

### PJM: settlement, every five minutes

::: formul
$$C^{cap}_{r,t}=\frac{MW_{r,t}\cdot PS_{r,t}\cdot RMCCP_t}{12},\qquad C^{mile}_{r,t}=\frac{MW_{r,t}\cdot PS_{r,t}\cdot MR_t\cdot RMMCP_t}{12},\qquad MR_t=\frac{M_t}{M^{hist}}$$

$$C^{LOC}_{r,t}=\max\left(\frac{Offer^{Up}+Offer^{Dn}+OC^{intra}+OC^{shoulder}}{12}-\big(C^{Up}_{r,t}+C^{Dn}_{r,t}\big),\ 0\right),\qquad C^{p}_{r,t}=C^{cap,p}_{r,t}+C^{mile,p}_{r,t}$$
:::

The capability and mileage credits are computed for each product. The LOC credit is computed once, over both. If a resource holds both products, the score inside $OC^{intra}$ and in the 25 percent test is the MW-weighted average of the two:

::: formul
$$PS^{avg}=\frac{MW^{Up}\,PS^{Up}+MW^{Dn}\,PS^{Dn}}{MW^{Up}+MW^{Dn}}$$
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
| $CapOffer_r$ | Resource $r$'s capability offer | \$/MW | M11 3.2.4, 3.7.1.1 |
| $MileOffer_r$ | Resource $r$'s mileage offer | \$/ΔMW | M11 3.2.4, 3.7.1.2 |
| $HistMileage$ | Rolling 30-day daily average of signal mileage | ΔMW/MW | M11 3.5, 3.7.1.2 |
| $PS^{hist}_r$ | Historic score. Rolling average of the last 200 intervals operated, blended with the qualification score at first. One per product | 0 to 1 | M12 4.4.4 |
| $LOC_r$ | Opportunity cost estimate that enters the ranking | \$/MW | M11 3.6, 3.7.1.3 |
| $Rank_r$ | Ranking value, total cost per effective MW | \$/effective MW | M11 3.7, 3.7.1.4 |
| $MW_r$, $EffMW_r$ | Physical MW and effective MW. Since 2025-10-01 effective MW is $MW\cdot PS^{hist}$ for every resource | MW | M11 3.7.2 |
| $RMCP$ | Regulation Market Clearing Price, the total clearing price | \$/effective MW | M11 3.7.6 |
| $RMMCP$ | Regulation Market Mileage Clearing Price. Older documents call it RMPCP | \$/effective MW | M11 3.7.6 |
| $RMCCP$ | Regulation Market Capability Clearing Price. It is the residual | \$/effective MW | M11 3.7.6 |
| $Area_{r,t}$ | Lost profit or extra cost in interval $t$, as an area. Never negative | \$/hour | M11 3.6.1, LPC review |
| $SP_{r,t}$ | Tracking regulation set point. RegUp: from the low limit to the high limit minus $MW^{Up}$. RegDn: from the low limit plus $MW^{Dn}$ to the high limit | MW | M11 3.2.6 |
| $SP^{bias}_{r,t}$, $b_t$ | Set point after the signal bias, and the bias factor | MW, unitless | M28 4.2.2.1 |
| $D^{lmp}_t$ | Tracking Ramp-Limited Desired MW. Stays inside the economic limits and stops at the output the LMP calls for | MW | M11 3.6.2, TRLD paper |
| $LMP_t$ | Energy price for the interval | \$/MWh | M11 3.6.1 |
| $c_r(q)$ | The resource's energy offer curve at $q$ MW | \$/MWh | M11 3.6.1 |
| $RR^{econ}$, $RR^{reduced}$ | Offered ramp rate, and the same rate net of the regulation share. The second is used in dispatch and for the set point, not in $D^{lmp}$ | MW/min | M11 3.6.2, 3.8.1 |
| $AReg$, $AREG$ | Assigned regulation | MW | M12 4.4.5 |
| $S_i$, $R_i$ | Signal and response, 10-second samples | MW | M12 4.4.5 |
| $n$ | Number of samples in the interval. One every 10 seconds, 30 in five minutes | count | M12 4.4.5 |
| $\bar S$ | Average of the absolute signal | MW | M12 4.4.5 |
| $\varepsilon_i$ | Relative error of sample $i$ | unitless | M12 4.4.5 |
| $PS^{avg}$ | MW-weighted score of a resource with both products | 0 to 1 | M28 4.2.2.1 |
| $PS_{r,t}$ | Actual score for the interval. Below 0.25 that product's credit is zero, and with one product the LOC credit is zero too. M12 also has a separate 40 percent disqualification threshold on the historic score | 0 to 1 | M12 4.4.4, 4.4.5, M28 4.2 |
| $MW_{r,t}$ | MW assigned in the interval | MW | M28 4.2 |
| $M_t$, $M^{hist}$ | Five-minute requested mileage, daily historic requested mileage | ΔMW/MW | M28 4.2 |
| $MR_t$ | Mileage ratio | unitless | M28 4.2 |
| $Offer$, $OC^{intra}$, $OC^{shoulder}$ | Offer cost and two opportunity cost items, hourly. The shoulder item covers two five-minute intervals before and after the assignment; CTs, storage, wind, solar, hybrids, diesel, nuclear and hydro do not get it | \$/hour | M28 4.2.2 |
| 12 | Number of five-minute intervals in an hour | count | M28 4.2 |
| $MBF$ | Marginal benefit factor, the RegD conversion in the old design | unitless | IMM 2025, Section 10 |

### How the markets differ

| Market | Capacity price | Mileage price | Movement measure | Accuracy |
|---|---|---|---|---|
| PJM | RMCCP = RMCP − RMMCP, separate for RegUp and RegDn | RMMCP, highest adjusted mileage offer | Signal mileage, through a ratio | 10-second precision score, per five minutes |
| NYISO | Shadow price minus marginal movement bid × multiplier | Marginal movement bid | Instructed change over six seconds | KPI from a performance index, plus a charge at 1.1 |
| MISO | Regulating Reserve MCP | `REGMILEAGEMCP`, highest mileage offer among qualifying cleared resources | Deployed mileage. A monthly deployment factor folds the expected cost into the offer | Failure Mileage Performance Test |
| SPP | Regulation-Up and Regulation-Down, separate MCPs | Mileage MCP | Four-second output, net of energy and reserve ramps | Actual against instructed. Attachment AE not read |
| ISO-NE | Not read | Not read | Not read | Not read |
| CAISO | Not read | Not read | Not read | Not read |

For detail, see the lesson "Regulation in NYISO, MISO and SPP". No primary text was read for ERCOT. The FERC rule binds FERC-approved ISOs, while ERCOT's rules come from the Texas commission. So we expect that Order 755 does not bind ERCOT, but we have not confirmed this from a document.

"Pay for performance" does not mean the same thing everywhere. In PJM the score multiplies both capacity and mileage, so an interval scored 0.8 loses 20 percent of everything. MISO's capacity payment has no such multiplier; accuracy goes through a separate test. This reading is ours.

PJM has one more distinction. Its price is per effective MW, it puts LOC into the ranking, and where needed it pays a LOC credit on top. Order 755 itself describes this two-part arrangement: PJM puts an ex ante estimate into the price and makes ex post make-whole payments (76 FR 67262). A make-whole payment tops a resource up to its cost.

::: dikkat
**RMMCP is not dollars per mile.** The offer is in dollars/ΔMW, but in the ranking it is multiplied by historic mileage. The RMMCP that comes out is in dollars/effective MW. That is why the credit multiplies the mileage ratio ($MR$), not the mileage itself. If you also multiply the price by $HistMileage$, you count mileage twice.

**RMMCP does not come from the marginal resource.** RMCP comes from the resource at the end of the stack. RMMCP is the highest adjusted mileage offer among the cleared resources, which is usually a different resource. RMCCP is the difference between the two and is nobody's offer.

**The clearing score and the payment score differ.** The ranking uses $PS^{hist}$; the credit uses that interval's $PS_{r,t}$. The requirement is in effective MW; the assignment is in physical MW.

**$LOC_r$ and $Area_{r,t}$ are not in the same unit.** The ranking value is in dollars/MW; the area is in dollars/hour. PJM divides the area by the assigned MW to get the first, and by the historic score as well to rank it.
:::

## Example

::: ornek
**This is an example.** The offers, scores, historic mileage and mileage ratio are made up. Only the 550 effective MW is real (PJM's lowest requirement level). Steps 1 to 7 clear one half hour of RegUp; RegDn runs the same way with its own offers. The last three steps use the IMM's own numbers from the earlier designs, and they say so. The calculation was run in Python, and the clearing was checked with the HiGHS solver. Inputs: RegUp requirement 550 effective MW, $HistMileage$ = 12 ΔMW/MW.

**Step 1. Adjust and rank the offers.**

| Resource | MW | $PS^{hist}$ | Eff. MW | Cap | Mile | LOC | AdjCap | AdjLOC | AdjMile | Rank |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 battery | 200 | 0.95 | 190.0 | 18 | 0.10 | 0 | 18.947 | 0.000 | 1.263 | 20.211 |
| R4 hydro | 100 | 0.90 | 90.0 | 30 | 0.05 | 8 | 33.333 | 8.889 | 0.667 | 42.889 |
| R2 CT | 150 | 0.85 | 127.5 | 25 | 0.05 | 20 | 29.412 | 23.529 | 0.706 | 53.647 |
| R5 DSR | 60 | 0.92 | 55.2 | 49.50 | 0.02 | 0 | 53.804 | 0.000 | 0.261 | 54.065 |
| R3 steam | 200 | 0.80 | 160.0 | 15 | 0.02 | 45 | 18.750 | 56.250 | 0.300 | 75.300 |

For R1: $18/0.95 = 18.947$, $0.10\times 12/0.95 = 1.263$. Note that R3 has the lowest capability offer, but its LOC sends it to the end of the stack. R5 is close to the 50 dollar offer cap: $49.50+0.02\times 12 = 49.74$.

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
| R5 | 60.000 | 0.92 | 340.57 | 6.68 | 347.25 | 248.70 | 0.00 |
| R3 | 109.125 | 0.78 | 525.15 | 10.30 | 535.46 | 457.78 | 0.00 |

The total RegUp cost of the five minutes is **\$3,421.04**. An LSE with a 3 percent load share pays \$102.63 for RegUp, and its RegDn share comes on top.

The LOC credit is zero throughout, because the uniform price already covers cost. Suppose R3's actual LOC after pricing had come out at \$150/MW: $OC = 109.125\times 150\times 0.78 = 12{,}767.62$ dollars/hour. The required amount is $(1{,}663.06 + 12{,}767.62)/12 = 1{,}202.56$ dollars. The clearing credit is 535.46 dollars. The **LOC credit would be \$667.10**. This money does not enter RMCP; it is handled as uplift.

**Step 8. The LOC area, a separate small example.** Energy offer $c(q) = 30 + 0.2\,(q-300)$ dollars/MWh, LMP 60 dollars/MWh, set point 300 MW, previous desired MW 320, offered ramp 10 MW/min, 20 MW of RegUp, historic and interval score both 0.90, signal bias 0.4. The LMP would call for 450 MW, so ramp is what limits the unit.

- $D^{lmp} = 320 + 5\times 10 = 370$ MW.
- Pricing area: $\int_{300}^{370}(60 - c(q))\,dq = 1{,}610$ dollars/hour. Per MW that is $1{,}610/20 = 80.50$ dollars, and $80.50/0.90 = 89.44$ dollars per effective MW goes into the ranking.
- Settlement set point: $300 + 20\times 0.4 = 308$ MW. The signal kept the unit 8 MW higher on average, so it lost less.
- Settlement area: $\int_{308}^{370}(60 - c(q))\,dq = 1{,}376.40$ dollars/hour. With the score: $0.90\times 1{,}376.40 = 1{,}238.76$ dollars/hour, or 103.23 dollars per interval.
- A common mistake is to use the reduced ramp here: $\max(0,\ 10 - 20/5) = 6$ MW/min gives 350 MW and an area of 1,250 dollars/hour, 22 percent too small. The tracked output is what the unit would have done without regulation, so it keeps its full ramp.

**When one unit provides both products.** Say it has 100 MW of RegUp at a score of 0.20 and 100 MW of RegDn at 0.40. The RegUp credit is zero, because 0.20 is below 0.25. The RegDn credit is paid. The weighted score is $(100\times 0.20+100\times 0.40)/200 = 0.30$, so the unit can still receive an LOC credit, with its area multiplied by 0.30.

**Step 9. Why mileage is paid separately.** Let a resource with 30 MW of RegUp and 30 MW of RegDn swing between +30 and −30 every minute for an hour. Net energy is zero. The movement is 3,600 ΔMW in the hour. Half of it lies above zero and half below, so each product sees 1,800 ΔMW, or 60 ΔMW/MW. In one five-minute settlement interval that is 5 ΔMW/MW per product. Compare such a number with $HistMileage$ only on the same time basis. M11 3.5 measures mileage over the market interval and calls historic mileage a "rolling 30-day daily average"; M28 4.2.1 divides five-minute requested mileage by the "daily historic requested mileage". Neither manual states which interval length the historic figure is expressed in (checked again 2026-12-28), so the example's made-up 12 ΔMW/MW is not set against this swing.

**Step 10. The old RegD flaw, in the IMM's numbers.** 1.0 MW of RegD, offer \$2, MBF 0.5, score 1.0: 0.5 effective MW, or \$4 per effective MW. At an MBF of 0.001, 1 MW of RegD is 0.001 effective MW; paid as 1 MW, it is overpaid 1,000 times. The IMM puts it as "up to 1,000 times the correct price" (2025 report, p. 622). The MBF ended with Phase 1.

**Step 11. The score dispute, in the IMM's numbers.** The IMM's 100 MW example: with an average signal of 2.7 MW, PJM's method gives 0.6981. When signal and response both shift up 10 MW, it gives 0.7249. The IMM's method gives 0.8450. The denominators are 51.35 and 56.35. Working back: $(1-0.6981)\times 51.35 = 15.5$ and $(1-0.7249)\times 56.35 = 15.5$ MW. So the average absolute error is the same in both cases. The score changed only because of the denominator. Divide the same 15.5 MW by 100 and you get 0.8450. This last link is our inference; the IMM's text does not state it.

**Step 12. Scale check, real numbers from Phase 1.** According to the IMM, from January through June 2026 the weighted clearing price was \$136.40/MW, total cost \$138.61/MW, and payments to regulation providers \$411.7M.

- Payments divided by total cost divided by 4,344 hours: $411.7\text{M}/138.61/4{,}344 = 684$ MW. That falls inside the 550-750 band.
- Batteries received \$101.02M for 745,738 effective MW-hours. That is \$135.46, very close to the weighted price.
- 745,738 / 4,344 = 172 MW on average. Their share was 25.6 percent, which implies a total of 671 MW. The two routes agree.
- \$136.40 × 730 hours = \$99.6/kW-month. This is a ceiling: it assumes the resource clears every hour with a score of 1.00. It is not a revenue forecast.
- For January through September the weighted price was lower, \$132.20/MW (Q3 2026 report). No report covers RegUp and RegDn yet.

Our example's \$75.30 price is below the real average.
:::

::: dikkat
**There are two different 12s.** In the example $HistMileage$ is 12, and the number of intervals in an hour is also 12. That is a coincidence. The first is a made-up input; the second is a constant. Do not mix them up in your own calculation.

**A backtest crosses two breaks.** On 2025-10-01 hourly clearing became half-hourly, and RegA and RegD were removed. On 2026-12-01 the product split in two. A revenue model built on one price does not carry past that date: RegUp and RegDn prices differ, and adding them is right only for a resource that holds both.

**The average price is not the price you get.** \$136.40 is an average with no score applied. A resource scoring 0.8 loses 20 percent of everything in that interval, because in PJM the score multiplies both capacity and mileage.
:::

## Where to find it in the data

::: veri
**System:** PJM Data Miner 2. The API requires a key: `api.pjm.com` returned 403 to a keyless call on 2026-12-28.

| What | Feed | Field | Note |
|---|---|---|---|
| Five-minute prices | `reg_prices` | `mileage_clearing_price`, `regulation_quantity` | Names changed with release 25.09 on 2025-09-30: formerly `performance_clearing_price`, `reserve_quantity`. The MBF column was removed |
| Regulation clearing results | `reg_market_results` | Hourly RegA and RegD mileage is now null | Marks the end of the old design |
| Capability and mileage price | `reserve_market_results` | `reg_ccp`, `reg_pcp` | Field names from the gridstatus code, a secondary source |
| Feeds M11 Rev. 138 names | `ancillary_services_fivemin_hrl`, `reg_zone_prelim_bill` | | Billing data can change until the fifth business day of the following month |
| Period summary | IMM State of the Market, Section 10 | Clearing price, total cost, payments by resource type | Quarterly. The latest is Q3 2026, all of it before Phase 2 |

**Since 2026-12-01:** Data Miner release 26.12 went into production with four new feeds: Real-Time Ancillary Service Market Results, Regulation Market Data, Regulation Prices, Regulation Preliminary Billing Data. They carry separate RegUp and RegDn requirements, MW, mileage, scores and prices. The two real-time ancillary LMP feeds now use RegUp and RegDn labels, and the combined labels are gone. The Markets Gateway XML schema changed too (Phase 2 schema, 2026-09-23). Code that reads the name "RTO Regulation Capability" has to switch to the RegUp and RegDn names.

**Series breaks:** The older feeds cross 2025-10-01: before it, clearing is hourly; after it, half-hourly. The ancillary LMP feeds also break on 2026-12-01, when one label becomes two.
:::
