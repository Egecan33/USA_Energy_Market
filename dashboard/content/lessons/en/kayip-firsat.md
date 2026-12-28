---
id: kayip-firsat
track: uzlasma
title: "Lost opportunity cost credits"
minutes: 15
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: [fast-start]
source_metadata_lang: tr
sources:
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§5.2.6, PDF s. 56-59 (LOC), §5.2.9, PDF s. 64-65 (Dispatch Differential LOC), §5.3.2.3, PDF s. 68-69 (üretici sapması), §5.3.6, PDF s. 71 (ödeyen), §4.2.2, PDF s. 34-40 (regülasyon LOC), §6.2.3, PDF s. 76-77 (Synchronized Reserve LOC)"
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 138, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.7.1, PDF s. 69-70 (pricing run, composite offer), §3.6, PDF s. 99-100 (regülasyon fırsat maliyeti)"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/directory/merged-tariffs/oa.pdf"
    section: "§2.2 (Integer Relaxation), §2.2A (fast-start, yürürlük 2021-09-01, ER19-2722-005)"
  - title: "Monitoring Analytics, 2025 State of the Market Report for PJM, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec4.pdf"
    section: "PDF s. 2 (LOC'un kaynağı), Table 4-1, PDF s. 7 (2025 uplift kalemleri)"
  - title: "Monitoring Analytics, Q2 2026 State of the Market Report for PJM, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf"
    section: "Table 4-6, PDF s. 13 (aylık LOC kredileri); Table 4-13, PDF s. 16 (ortalama oranlar); Table 4-14, PDF s. 17 (kim hangi oranı öder)"
  - title: "PJM Manual 29: Billing, Rev. 32, yürürlük 2025-05-21"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf"
    section: "§2.2, PDF s. 13 (Operating Reserve fatura satırları)"
  - title: "NYISO Market Services Tariff, Attachment J, yürürlük 2025-10-31, ER26-1265-000"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§25.1-25.5, PDF s. 913-926 (DAMAP), §4.1.3.3 (Resource-Specific Uplift Report)"
  - title: "NYISO OATT, Rate Schedule 1, yürürlük 2025-10-31"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf"
    section: "§6.1.10 (DAMAP maliyetini kim öder)"
  - title: "Potomac Economics, 2025 NYISO State of the Market Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "PDF s. 94-95; Figure A-93, PDF s. 343 (uplift kategorileri)"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27, yürürlük 2026-09-30"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§5.2"
  - title: "MISO MS-OP-029 r61, yürürlük 2026-11-11, BPM-005 r29 paketi"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "D.16.3, PDF s. 322 (RT_PV_MWP)"
  - title: "ISO-NE Market Rule 1, Appendix F, yürürlük 2026-11-01"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_f.pdf"
    section: "§III.F.2.2.5, PDF s. 25-27; §III.F.2.3.10, PDF s. 40-41; §III.F.3.1.2, PDF s. 45-46; §III.F.4"
  - title: "ISO-NE Market Rule 1, Section III, yürürlük 2026-11-01"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.7A(b) (reserve opportunity cost)"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1, 2026-09-17"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.7.9, PDF s. 429-436 (Real-Time Out-Of-Merit Amount); §2.7.46, PDF s. 730"
  - title: "PJM Data Miner API Guide, Version 15, 2026-02-10"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "prelim_or_rates (s. 39), uplift_by_zone, uplift_charges_by_zone (s. 48), gen_specific_uplift_credit (s. 23)"
quiz:
  - q: "A unit offers a flat $28/MWh and its EcoMax is 150 MW. Its set point is 120 MW and the meter also reads 120 MW. LMP is $58. How many dollars is DDLOC for one 5-minute interval?"
    choices: ["75", "900", "3,600", "4,500"]
    answer: 0
    why: "Desired MW is 150, because $58 is above the offer. The hourly equivalent is (150 - 120) × (58 - 28) = 900. The interval amount is 900 / 12 = 75 dollars. 900 forgets to divide by 12. 3,600 is RAC disp on its own and 4,500 is RAC price on its own. The credit is the difference between the two, because the unit already earns its margin on 120 MW through energy revenue."
  - q: "The dispatch run LMP is $30 and the pricing run LMP is $65. Unit A offers a flat $30, its Desired MW is 200, and its set point and meter are both 170 MW. What happens if someone uses the dispatch LMP for RAC disp?"
    choices: ["That is correct, and DDLOC is $7,000", "DDLOC comes out at $7,000, while the correct amount is $1,050 as an hourly equivalent", "DDLOC is unchanged at $1,050", "DDLOC is zero, because the dispatch LMP equals the offer"]
    answer: 1
    why: "In the name Dispatch Run RAC, the word dispatch describes the MW, not the price. Both RACs use the same settled LMP, $65. RAC price is 200 × 35 = 7,000, RAC disp is 170 × 35 = 5,950, and the difference is 1,050. With the dispatch LMP, RAC disp comes out at 170 × 0 = 0, and the credit pays the unit a second time for the 5,950 dollars it has already received."
  - q: "The offer is a flat $20, EcoMax is 120 MW, LMP is $60 and the set point is 100 MW. The unit produces 95 MW. How many dollars is DDLOC as an hourly equivalent?"
    choices: ["800", "1,000", "700", "4,100"]
    answer: 2
    why: "RAC price is 120 × 40 = 4,800. RAC disp takes the larger MW for revenue and the smaller MW for cost: 100 × 60 - 95 × 20 = 4,100. DDLOC is 700. Had the unit followed its instruction exactly, it would have received 800. 1,000 uses the meter on both sides and rewards the shortfall. 4,100 is RAC disp itself, not the credit."
  - q: "Stepped offer: 0-100 MW at $25, 100-140 MW at $45, 140-160 MW at $70. LMP is $60, and the set point and meter are both 110 MW. How many dollars is DDLOC as an hourly equivalent?"
    choices: ["1,050", "750", "450", "1,750"]
    answer: 2
    why: "Desired MW is 140, because the $70 segment is above the LMP. The difference arises only in the 110-140 MW band: 30 × (60 - 45) = 450. The long way gives RAC price 4,100 and RAC disp 3,650, a difference of 450. 1,050 applies the first segment's $25 to the band. 750 stretches the band to EcoMax, 160 MW. But at $60 the unit does not want to produce its $70 segment."
  - q: "In NYISO, CDMAP is +$30 in 6 intervals of an hour and -$10 in 6 intervals. How many dollars is that hour's DMAP? What would the amount be under PJM's per-interval zero floor?"
    choices: ["DMAP 120, 180 with the interval floor", "DMAP 180, 120 with the interval floor", "Both are 120", "DMAP 240, 180 with the interval floor"]
    answer: 0
    why: "NYISO sums within the hour first and applies the zero floor afterwards: max(0, 6 × 30 - 6 × 10) = 120. The negative intervals eat into the positive ones. A per-interval floor wipes out the negatives: 6 × 30 = 180. The 60-dollar difference comes from the netting window alone."
---

A lost opportunity cost (LOC) is the margin a unit misses between the MW it would want to produce at the LMP and the MW the operator gives it. An LOC credit pays that margin to the unit. Make-whole covers a loss; LOC covers profit the unit was not allowed to earn. That is why a unit can receive the credit in an hour when it is already profitable. Without the credit, the LMP says "produce more" while the set point says "hold", and the unit has no financial reason to follow the instruction. This lesson builds the calculation on PJM, which writes out both kinds of credit in full. In PJM in 2025, LOC came to \$43.0 million and Dispatch Differential LOC (DDLOC) to \$2.1 million, out of \$764.8 million in total energy uplift. The share is small, but the bill goes to those who deviate: the LOC rate averaged \$0.875/MWh in the first half of 2026, up from \$0.114/MWh a year earlier. For a virtual trader, that is a direct cost.

## How it works

### Two signals collide

A unit's profitable output is read off its offer curve: the last MW at which the LMP stays above the offer. PJM calls this the Desired MW. The set point, on the other hand, comes from SCED (security-constrained economic dispatch). When price and MW come out of the same solution, the two match. They come apart in three cases.

- **The operator moves the unit down.** A unit reduced on PJM's instruction, for a transmission constraint or another reliability reason, wants to produce more at the LMP but cannot. The credit for this is the general LOC (M28 §5.2.6.1).
- **A day-ahead unit is not called.** A combustion turbine or diesel cleared day-ahead, but PJM does not start it. It must buy its position back at the RT LMP. If it qualifies as a Flexible Resource (start-up plus notification and minimum run time of two hours or less), PJM credits each interval at least $(LMP^{RT}-LMP^{DA})\times MW^{DA}/12$ when that is positive (M28 §5.2.6.3). Rev. 105 rewrote the eligibility rules on 2026-12-01. In 2025 this case was the source of 62.8 percent of LOC dollars.
- **Price and MW come from different runs.** Under fast-start pricing, the MW comes from the dispatch run and the price from the pricing run. The mechanism is covered in [Dispatch runs, pricing runs and fast-start pricing](#ders-pricing-run). PJM's rule took effect on 2021-09-01 (ER19-2722-005). The pricing run raises the price but leaves the set point where it was. A cheap unit wants more at the new price, and dispatch holds it back. The credit for this is DDLOC (M28 §5.2.9).

PJM gives the reason for DDLOC: it exists so that resources dispatched down "continue to follow PJM's dispatch instructions". The credit is a by-product of the pricing rule.

### What the credit does: make the unit indifferent

The credit is not a profit guarantee. It is an equalizer. A unit that follows its instruction earns its margin plus the credit, and the sum equals the margin it would earn at the output it would choose for itself at the LMP. The calculation uses the offer curve (the final offer), not actual cost.

| | Make-whole | LOC credit |
|---|---|---|
| What it covers | Offer cost minus revenue, i.e. a loss | The missed margin |
| Reference point | Total cost at the dispatched MW | Margin at the Desired MW |
| Typical recipient | A lumpy unit the price does not pay for | A cheap unit held below what the price calls for |
| Details | [Why uplift exists: make-whole and PJM operating reserves](#ders-uplift-mantigi) | This lesson |

Both can arise in the same hour. Fast-start pricing shrinks make-whole and grows DDLOC. In the example below, the price lands on the convex hull price and the total equals the duality gap.

### Who receives, who pays

- **Who receives DDLOC.** Pool-scheduled units and dispatchable self-scheduled units, but only while PJM dispatches them for energy alone. A unit that provides regulation or reserves, or that PJM dispatches manually for a constraint, does not qualify (M28 §5.2.9). A pool-scheduled unit is one whose schedule PJM sets.
- **Who pays DDLOC.** Real-time load plus exports, across the whole RTO (M28 §5.3.6).
- **Who pays LOC.** Those with balancing deviations. In Table 4-14 of the market monitor (IMM, Independent Market Monitor), load, generation, imports, exports, INCs and DECs (virtual offers to sell and bids to buy) all pay the LOC rate. UTCs (up-to congestion transactions) pay the RTO and regional deviation rates, but not the LOC or canceled resources rates.

### Reserves and regulation

The same loss arises in ancillary services. When a unit is held back from energy to carry reserves or regulation, it misses margin. Co-optimization puts that margin into the price. MISO says so plainly: because the clearing price already covers each resource's offer and opportunity cost, it does not calculate the opportunity cost separately (BPM-002 §5.2). ISO-NE defines reserve opportunity cost as the LMP minus the offer of the redispatched resource (III.2.7A(b)). PJM pays a separate LOC credit on top of the price. The details are in [Regulation payments: Order 755 and PJM](#ders-regulasyon-pjm).

## Calculation

PJM computes each of the two credits separately for every 5-minute interval.

::: formul
General LOC, unit $u$, interval $i$:

$$\text{LOC}_{u,i}=\max\Big(\frac{\text{LOC Dev}_{u,i}\times LMP_{u,i}-\text{Total LOC Offer}_{u,i}}{12},\ 0\Big)$$

Dispatch Differential LOC, hourly equivalent:

$$RAC^{price}=Q^{exp}\times LMP-\int_{0}^{Q^{exp}}c(q)\,dq$$

$$RAC^{disp}=\max\big(Q^{disp}LMP,\ Q^{meter}LMP\big)-\min\Big(\int_{0}^{Q^{disp}}c(q)\,dq,\ \int_{0}^{Q^{meter}}c(q)\,dq\Big)$$

$$DDLOC=\max\big(RAC^{price}-RAC^{disp},\ 0\big),\qquad DDLOC^{interval}=\frac{DDLOC}{12}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $\text{LOC Dev}$ | Desired MW on the final offer minus actual MW. Desired MW is capped at EcoMax and the stability limit, and reduced by reserve and regulation assignments | MW | M28 §5.2.6.1 |
| $LMP_{u,i}$ | Real-time LMP at the unit's bus | \$/MWh | Same |
| $\text{Total LOC Offer}$ | Offer cost of the LOC Dev MW, on the higher of the committed and the final offer | \$/hour | Same |
| 12 | Number of 5-minute intervals in an hour | | Same |
| $Q^{exp}$ | Expected MW: the Desired MW at the LMP on the final offer | MW | M28 §5.2.9 |
| $Q^{disp}$ | SCED set point | MW | Same |
| $Q^{meter}$ | 5-minute revenue meter MW | MW | Same |
| $c(q)$ | Final offer curve | \$/MWh | Same |
| $RAC$ | Revenue above cost | \$ | Same |

Three details change the result.

1. **The LMP in $RAC^{disp}$ is the settled price.** The word dispatch refers to the MW, not the price.
2. **The max and the min point in opposite directions on purpose.** Revenue takes the larger MW and cost the smaller. This makes $RAC^{disp}$ greater than or equal to the unit's actual margin. Drifting off the set point in either direction lowers the credit.
3. **The floor applies per interval.** The M28 formula is written for each 5-minute interval, so $\max(\cdot,0)$ is applied to each interval separately. A negative interval does not eat into another interval's credit.

When the meter equals the set point and $Q^{disp}\le Q^{exp}$, the formula simplifies. This identity does not appear in Manual 28; it is derived from the two RACs above.

::: formul
$$DDLOC=\int_{Q^{disp}}^{Q^{exp}}\big(LMP-c(q)\big)\,dq$$
:::

So the credit is the margin on the band between the set point and the Desired MW. Only that band, not every MW.

### The billing side

Because LOC is charged to deviations, the rate is built like this.

::: formul
$$\text{Rate}^{dev}_{r,d}=\frac{\text{Credits}^{dev}_{r,d}}{\sum_{p}\text{Dev}_{p,r,d}},\qquad \text{Charge}^{dev}_{p,r,d}=\text{Rate}^{dev}_{r,d}\times\text{Dev}_{p,r,d}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $r$, $d$, $p$ | Region, day, participant | | M28 §5.3.2.2-5.3.2.5 |
| $\text{Credits}^{dev}$ | Credits assigned to deviations | \$ | Same |
| $\text{Dev}$ | The participant's deviation, netted by location | MWh | Same |

Generator deviations have their own gates. A dispatchable unit counts as off dispatch only if its "% off dispatch" exceeds 10 percent. An hourly deviation below 5 MWh stays out of the allocation (M28 §5.3.2.3).

### The same pattern in ancillary services

::: formul
Synchronized reserve (M28 §6.2.3):

$$\text{SR LOC Credit}=\max(\text{SR Cost}-\text{SR Credit},\ 0)$$

Regulation, interval $t$ (M28 §4.2.2):

$$C^{LOC}_{r,t}=\max\Big(\frac{Offer+OC^{intra}+OC^{shoulder}}{12}-\big(C^{cap}_{r,t}+C^{mile}_{r,t}\big),\ 0\Big)$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $Offer$ | Regulation offer cost | \$/hour |
| $OC^{intra}$, $OC^{shoulder}$ | Opportunity cost while regulating, multiplied by the performance score, and opportunity cost in the two intervals before and after the assignment | \$/hour |
| $C^{cap}$, $C^{mile}$ | Capability and mileage credits | \$, 5 minutes |

On the regulation side the rule is new. Since Phase 1, which started on 2025-10-01, LOC tracks the Tracking Ramp-Limited Desired MW. Phase 2 took effect on 2026-12-01 (M11 Rev. 138, M28 Rev. 105) and split regulation into RegUp and RegDn: LOC is priced separately for each, and settlement computes one LOC credit over both. If a resource holds one product and its interval performance score is below 25 percent, both the credit and the LOC are zero. With both products, the LOC test uses the MW-weighted average score. Self-scheduled regulation gets no LOC credit.

### How the US markets differ

| Market | Item | Calculation | Netting window | Who pays | Source |
|---|---|---|---|---|---|
| PJM | LOC | Formula above | 5 minutes | Deviations | M28 §5.2.6 |
| PJM | DDLOC | RAC difference | 5 minutes | Real-time load + exports | M28 §5.2.9 |
| NYISO | DAMAP | Against the day-ahead margin, see below | Hour | Withdrawals: in the local subzone for local reliability, statewide for the rest | MST Att. J §25.1-25.5; OATT §6.1.10 |
| MISO | No separate item for reserves; the opportunity cost is in the price | | | Price | BPM-002 §5.2 |
| MISO | DA_MAP inside Price Volatility Make-Whole (`RT_PV_MWP`) | Scaled by a performance factor and a ramp rate factor | Hour | `MISO_PV_MWP_UPLIFT`, inside Revenue Neutrality Uplift | MS-OP-029 D.16.3 |
| ISO-NE | Real-Time Dispatch LOC | Net revenue at the Economic Dispatch Point minus the higher of net revenue at the metered and at the dispatched MW; energy plus reserves | Interval | Real-Time Load Obligation | App. F §III.F.2.2.5, §III.F.3.1.2(h) |
| ISO-NE | Rapid Response Pricing Opportunity Cost | The same comparison while a fast-start (Rapid Response Pricing) asset is committed. It reduces the item above | 5 minutes | Real-Time Load Obligation | App. F §III.F.2.3.10, §III.F.3.1.2(e) |
| SPP | Real-Time Out-of-Merit, `RtOom5minAmt` | On a down instruction: max(0, RT LMP - DA LMP) × the DA MW the instruction took away | Interval | Metered generation and load, imports, exports and virtuals, by MWh | Settlements Guide 3.1 §2.7.9, §2.7.46 |
| ERCOT, CAISO | Not covered; the rule texts could not be opened | | | | |

NYISO's item asks a different question. PJM's general LOC looks at the profitable output at the LMP. NYISO's Day-Ahead Margin Assurance Payment (DAMAP) protects the margin on a position already sold day-ahead. It exists so that this margin is not lost when the unit is moved down in real time. SPP's Out-of-Merit payment asks the same question; ISO-NE's two items ask PJM's.

::: formul
Unit with an injection schedule, hour $h$:

$$DMAP_h=\max\Big(0,\ \sum_{i\in h}CDMAP_i\Big),\qquad CDMAP_i=CDMAP^{en}_i+\sum_pCDMAP^{res}_{ip}+CDMAP^{reg}_i$$

Energy component, when $RTS_i<DAS$:

$$CDMAP^{en}_i=\Big[(DAS-LL_i)\,RTP_i-\int_{LL_i}^{DAS}DAB\,dq\Big]\frac{S_i}{3600}$$

When $RTS_i\ge DAS$:

$$CDMAP^{en}_i=\min\Big\{\Big[(DAS-UL_i)\,RTP_i+\int_{DAS}^{UL_i}RTB\,dq\Big]\frac{S_i}{3600},\ 0\Big\}$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $DAS$, $RTS_i$ | Day-ahead and real-time schedule | MW |
| $RTP_i$ | Real-time price | \$/MWh |
| $DAB$, $RTB$ | Day-ahead and real-time offer curve | \$/MWh |
| $S_i$ | Interval length | seconds |
| $UL_i$ | $\min(RTS_i,\max(AE_i,EOP_i))$ when $RTS_i\ge EOP_i\ge DAS$, otherwise $\max(RTS_i,\min(AE_i,EOP_i))$ | MW |
| $LL_i$ | $\max(\min(\max(RTS_i,\min(AE_i,EOP_i)),DAS),0)$ when $RTS_i<EOP_i$, otherwise $\max(\min(RTS_i,\max(AE_i,EOP_i),DAS),0)$ | MW |
| $EOP_i$, $AE_i$ | Economic Operating Point, actual energy term | MW |

The source is MST Att. J §25.3, read from the page image. $CDMAP$ can be negative and eats into the positive intervals within the hour. That is the difference from PJM's per-interval floor. Two rules limit the payment. A unit that lags its Base Point beyond the persistent under-generation tolerance gets nothing for that interval (§25.4). If the supplier asks for a derate, $DAS$ is reduced before the calculation (§25.5).

::: dikkat
**LOC and DDLOC are two separate items.** One pays for the operator's curtailment and for day-ahead turbines that were not called, the other for the gap between the pricing run and the dispatch run. In PJM in 2025, LOC was 20.5 times DDLOC. Do not put the LOC total down to fast-start.

**Pricing-run MW and Desired MW are not the same thing.** $Q^{exp}$ is read from the final offer and the LMP. In examples A and C the two numbers coincide because the offers are flat.

**Do not mistake the Desired MW for EcoMax.** With a stepped offer, a segment priced above the LMP stays out of the band. The band ends where the offer rises past the LMP.
:::

## Example

::: ornek
**What the numbers are.** Every number in parts A through G is illustrative, not market data. Part H is real and dated. The calculations were run in Python, and the LPs were solved with HiGHS.

**A. DDLOC over one hour (illustrative).** Load is 220 MW. A is online at \$30, 0-200 MW. F is a fast-start unit at \$50, with EcoMin 50, EcoMax 100, no-load \$500/hour, start-up \$1,000 and a 1-hour minimum run time.

1. **Dispatch.** A at 200 MW is not enough, so F starts. F cannot go below 50 MW. Set points: A 170, F 50. Cost \$9,100.
2. **Dispatch price.** F is pinned at EcoMin, so A is the unit that moves. **LMP \$30**.
3. **Composite offer.** 50 + 1,000 / (100 × 1) + 500 / 100 = **\$65**.
4. **Pricing run.** F is flexible from 0 to 100 MW. A 200, F 20. **LMP \$65**. This is the settled price.
5. **Desired MW.** \$65 is above A's \$30 offer. $Q^{exp}$ = 200.
6. **$RAC^{price}$.** 200 × 65 - 200 × 30 = **\$7,000**.
7. **$RAC^{disp}$.** 170 × 65 - 170 × 30 = **\$5,950**.
8. **DDLOC.** 7,000 - 5,950 = **\$1,050** as an hourly equivalent, or 1,050 / 12 = **\$87.50** per interval.
9. **Check.** A's margin of 5,950 plus the 1,050 credit makes 7,000. That is the margin A would earn at 200 MW at \$65: 200 × 35 = 7,000.
10. **F's make-whole.** Cost 4,000, revenue 50 × 65 = 3,250. Make-whole **\$750**.

| Price | Load pays | Make-whole | DDLOC | Total uplift |
|---|---:|---:|---:|---:|
| \$30, dispatch | 6,600 | 2,500 | 0 | 2,500 |
| \$65, pricing | 14,300 | 750 | 1,050 | **1,800** |

\$1,800 equals the duality gap: 9,100 - 7,300. Had the LMP stayed at \$30, DDLOC would be zero, because the price would sit at A's offer.

**B. When load changes (illustrative).** Same units, F online.

| Case | LMP | A set point | DDLOC |
|---|---:|---:|---:|
| 220 MW, second hour, start-up term dropped | 55 | 170 | 750 |
| 220 MW, first hour | 65 | 170 | 1,050 |
| 230 MW | 65 | 180 | 700 |
| 250 MW | 65 | 200 | 0 |
| 270 MW | 65 | 200 | 0 |

DDLOC depends on two things: how far the price clears above the offer, and how far A is held back.

**C. Three units (illustrative).** Load is 112 MW. A at \$20, 0-60 MW. B at \$35, 0-40 MW. C is fast-start at \$50, with EcoMin 20, EcoMax 50, no-load \$200 and start-up \$1,000.

1. Set points: A 60, B 32, C 20. Dispatch LMP \$35; C's make-whole is \$1,500.
2. Composite 50 + 1,000 / 50 + 200 / 50 = **\$74**. Pricing: A 60, B 40, C 12. **LMP \$74**.
3. For B, $RAC^{price}$ = 40 × 39 = 1,560 and $RAC^{disp}$ = 32 × 39 = 1,248. DDLOC **\$312**.
4. C's make-whole is 2,200 - 1,480 = **\$720**. Total uplift **\$1,032**.

**D. Stepped offer (illustrative).** Let the unit from part A submit a stepped offer instead of a flat one: 0-150 MW at \$30, 150-200 MW at \$50. LMP \$65, set point and meter 170.

1. Desired MW is 200. $\int_0^{200}c\,dq$ = 150 × 30 + 50 × 50 = 7,000. $RAC^{price}$ = 13,000 - 7,000 = **\$6,000**.
2. $\int_0^{170}c\,dq$ = 150 × 30 + 20 × 50 = 5,500. $RAC^{disp}$ = 11,050 - 5,500 = **\$5,550**.
3. DDLOC 6,000 - 5,550 = **\$450**, or \$37.50 per interval.
4. Check, by the integral: (200 - 170) × (65 - 50) = **\$450**.

The band's offer is \$50, not the first segment's \$30. Using \$30 overstates the credit by \$600.

**E. When the meter drifts off the set point (illustrative).** Unit A from part A: LMP \$65, set point 170, $Q^{exp}$ 200, offer \$30. We vary the meter.

| Meter, MW | Drift from set point | $RAC^{disp}$ | DDLOC | Actual margin | Margin + DDLOC |
|---:|---:|---:|---:|---:|---:|
| 160 | 5.9% | 6,250 | 750 | 5,600 | 6,350 |
| 165 | 2.9% | 6,100 | 900 | 5,775 | 6,675 |
| **170** | **0** | **5,950** | **1,050** | **5,950** | **7,000** |
| 175 | 2.9% | 6,275 | 725 | 6,125 | 6,850 |
| 185 | 8.8% | 6,925 | 75 | 6,475 | 6,550 |
| 200 | 17.6% | 7,900 | 0 | 7,000 | 7,000 |

The 165 MW row: revenue 170 × 65 = 11,050, cost 165 × 30 = 4,950, difference 6,100. The 175 MW row: revenue 175 × 65 = 11,375, cost 170 × 30 = 5,100, difference 6,275.

The last column shows how the formula is designed. Following the instruction pays \$7,000. A partial drift costs money in either direction. Only running all the way to the Desired MW reaches the same \$7,000, but a 17.6 percent drift crosses the 10 percent gate, and those MWh enter the uplift allocation. This table is derived from the M28 formula; it is not an example PJM published.

**F. General LOC and the bill (illustrative).** PJM curtails a unit by 40 MW. LMP is \$62 and the offer \$45.

1. Hourly rate: 40 × 62 - 40 × 45 = \$680.
2. Per interval, 680 / 12 = **\$56.67**. Over one hour, **\$680.00**.
3. If the LMP falls to \$45, the credit is zero. No margin is lost.
4. Charge this credit to the day's 30 MWh of deviations: two load-serving entities with 14 and 5, one INC with 6, and an off-dispatch generator with 5. The rate is 680 / 30 = **\$22.67/MWh**. Payments: \$317.33, \$113.33, \$136.00, \$113.33. With 4 MWh in the hour the generator would have been below the 5 MWh gate and paid nothing.
5. Part A's \$1,050 DDLOC, by contrast, is charged to 220 MWh of load: **\$4.77/MWh**.

These rates come from toy volumes. The real rates are in part H.

**G. Per-interval floor versus hourly netting (illustrative).** NYISO, flat offers. Day-ahead 100 MW at \$40. In nine intervals the schedule is 70 MW and RTP is \$60: (30 × 60 - 30 × 40) / 12 = **+\$50.00**. In three intervals the schedule is 130 MW, RTP is \$50 and the real-time offer is \$45: min(-30 × 50 + 30 × 45, 0) / 12 = **-\$12.50**.

The hourly total is 450 - 37.50 = **\$412.50**. With a per-interval floor it would be \$450.00. The \$37.50 difference comes from the window alone.

In MISO the same job runs through a performance factor. A DA_MAP of -\$400 is a payment in MISO's sign convention. If both factors are 1, the payment is \$400; with `PERF_FCT` at 0.75, it is \$300.

A PJM regulation example, with the figures of [Regulation payments: Order 755 and PJM](#ders-regulasyon-pjm): a 109.125 MW steam unit, offer \$1,663.06/hour, opportunity cost \$3,830.29/hour. Per interval, (1,663.06 + 3,830.29) / 12 = \$457.78. The clearing credit is \$535.46. The LOC credit is **\$0**, because the uniform price already covers this cost.

**H. Real numbers, PJM.**

| Item | Value | Source |
|---|---:|---|
| LOC, 2025 | \$43.0 million, 5.62% of uplift | IMM 2025 §4 |
| DDLOC, 2025 | \$2.1 million, 0.27% of uplift | Same |
| LOC rate, first-half 2025 average | \$0.114/MWh | IMM Q2 2026 Table 4-13 |
| LOC rate, first-half 2026 average | \$0.875/MWh, 7.68 times | Same |
| DDLOC rate, first-half 2026 average | \$0.002/MWh | Same |
| CTs and diesels not called in real time, 2025 | 62.8% of LOC | IMM 2025 §4, PDF p. 2 |

A 50 MWh INC in the East region, at first-half 2026 averages: the rate is 1.288 + 0.958 + 0.875 = **\$3.121/MWh**, and the amount **\$156.05**. The LOC share is \$43.75, or 28.0 percent. A UTC sinking at the same location pays no LOC; its rate is \$2.246/MWh.
:::

::: dikkat
**An average rate is not a hurdle.** \$0.875 is a simple average of daily rates, and the money is concentrated: January 2026 alone holds \$91.0 million of the \$144.5 million in first-half LOC credits (IMM Table 4-6). A typical day is most likely well below the average. The rate is not known in advance, because it depends on that day's credits and deviation volume.

**In the toy example DDLOC is 58.3 percent of uplift; in PJM in 2025 it was 0.27 percent.** The example shows the mechanism, not the scale.
:::

## Lab

In the "Example, 220 MW" preset, read the `A lost opportunity cost, LOC` row. Then raise load to 230 and 250 MW and watch the credit shrink away as A's set point rises.

{{lab:fast-start}}

## Where to find it in the data

::: veri
| System | Report or feed | Field | Note |
|---|---|---|---|
| PJM | IMM Q2 2026 Section 4, Table 4-13 | `Lost opportunity cost`, `Dispatch differential LOC` | \$/MWh, average |
| PJM | IMM 2025 Section 4, PDF p. 2 | Uplift items, \$ | Annual total |
| PJM | Data Miner `prelim_or_rates` | Balancing deviation rates | Daily rate. Can change until the fifth business day of the following month. It has reliability and deviation rates only, no LOC rate |
| PJM | Data Miner `uplift_by_zone`, `uplift_charges_by_zone` | `lost_opportunity_cost_credit`, `operating_reserve_credit_bal`; `charge_category`, `uplift_charges` | Daily values by zone. The credit feed shows LOC separately |
| PJM | Data Miner `gen_specific_uplift_credit` | `generator`, `zone`, `pnode_id`, `credit_category`, `uplift_credit` | By unit, under FERC Order 844 |
| PJM | Manual 29 bill line | "Operating Reserve (Balancing) charges" | Participant-specific |
| NYISO | Potomac 2025 SOM, Figure A-93 | DAMAP category | For monthly totals by generator, the Resource-Specific Uplift Report, no later than 90 days after month end (MST 4.1.3.3) |
| ISO-NE | Resource-Specific NCPC Report, `monthlyassetncpc?month=YYYYMM` | Asset name, credit | Monthly total by asset, due within 90 days of month end (App. F §III.F.4.2). No separate LOC item |
| MISO | `YYYYMMDD_Total_Uplift_by_Resource.xlsx` | CPNode name | One file a month, dated the first of the month. `RT_PV_MWP` is participant-specific; its total sits inside `MISO_PV_MWP_UPLIFT` |
| SPP | Settlements public reports | Make Whole Payment, Zonal and Resource Uplift | |

The 5-minute unit calculation cannot be rebuilt from the outside. The set point, meter and final offer are never public at the same time. What is visible from outside are rates and totals. The PJM fields were read from the API guide; the API returned 403 without a key, so whether the `credit_category` values report LOC separately was not tested. This lesson does not use the maximum column of Table 4-13: the RTO deviation maximum printed there is below that rate's own average and repeats the canceled resources row.
:::
