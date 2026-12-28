---
id: rpm-talep-egrisi
track: kapasite
title: "The RPM demand curve: requirements, Net CONE and VRR"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: [vrr-egrisi]
source_metadata_lang: tr
sources:
  - title: "PJM OATT Attachment DD, §5.10 sayfa damgası Effective Date 10/31/2026, Docket ER26-3661-000"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf"
    section: "§5.10(a), §5.10(a)(i) eğri, (ii) LDA, (iv) CONE, (v) ve (v-1) E&AS; tanımlar: Reference Resource, Variable Resource Requirement Curve, Updated VRR Curve"
  - title: "PJM Manual 18 Rev. 63, yürürlük 2026-09-24"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf"
    section: "§2.4.1, §2.4.2, §3.3.1 ila §3.3.3, §3.4, §3.4.1"
  - title: "PJM Manual 20A Rev. 3, yürürlük 2026-06-24"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m20a.pdf"
    section: "§2.9 ila §2.11"
  - title: "PJM 2026 ELCC/Reserve Requirement Study, 2026-10-30"
    url: "https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf"
    section: "Denklem 1 ila 3, IRM Subprocess, CBOT"
  - title: "PJM 2029/30 BRA Planning Parameters çalışma kitabı, revizyon 2026-10-27"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx"
    section: "Sayfalar Planning Parameters ve Net CONE"
  - title: "PJM 2029/30 RPM BRA Planning Period Parameters raporu, 2026-09-03"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf"
    section: "PJM RTO Region Reliability Requirement, Locational Deliverability Areas"
  - title: "PJM 2029/30 ELCC Class Ratings"
    url: "https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-bra-elcc-class-ratings.pdf"
    section: "Gas CT Dual Fuel satırı"
  - title: "PJM 2028/29 BRA Planning Parameters çalışma kitabı"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-planning-period-parameters-for-base-residual-auction.xlsx"
    section: "Sayfa Planning Parameters"
  - title: "PJM 2029/2030 Base Residual Auction Report, 2026-12-22"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-bra-results-report.pdf"
    section: "PDF sayfaları: Executive Summary (s. 6), tavan ve taban (s. 8), Tablo 2 (s. 9)"
  - title: "PJM 2029/2030 BRA results çalışma kitabı, 2026-12-22"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-bra-results.xlsx"
    section: "BRA Load Pricing Results: RTO Reliability Requirement"
  - title: "PJM 2028/29 BRA Report, 2026-07-14"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf"
    section: "Table 2, sonuç özeti, collar'sız simülasyon"
  - title: "PJM RPM Auction Schedule"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx"
    section: "Sayfa 29-30 BRA Post"
  - title: "FERC, 194 FERC ¶ 61,049, ER26-455, 2026-01-21"
    url: "https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/8578/20260121-er26-455-000.pdf"
    section: "VRR eğrisi (1.15 × CONE − 0.75 × EAS), CONE değerleri, 67. yüzdelik; yürürlük 2026-01-23"
  - title: "FERC, 197 FERC ¶ 61,019, ER26-3515, 2026-10-09"
    url: "https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf"
    section: "IRAS ve New Large Load kararı"
  - title: "MISO BPM-011 Resource Adequacy r35, yürürlük 2026-10-01"
    url: "https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip"
    section: "Appendix G"
  - title: "NYISO Market Services Tariff, sayfa damgası 11/30/2026, ER26-3893-000"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§5.14.1.2, §5.14.1.2.1"
  - title: "Potomac Economics, 2025 NYISO State of the Market Report, 2026-05-19"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "Appendix VI"
  - title: "ISO-NE CAR-SA Seasonal Payment Rate memo, 2026-05-08"
    url: "https://www.iso-ne.com/static-assets/documents/100035/a07g_2026_05_12-14_mc-rc_carsa_seasonal_payment_rate_calculation_memo.pdf"
    section: "Denklem 1 ila 4"
  - title: "ISO-NE Capacity Auction Reforms proje sayfası, okuma 2026-12-28"
    url: "https://www.iso-ne.com/committees/key-projects/capacity-auction-reforms-key-project"
    section: "Background: CAR-SA başvurusu 2026 4. çeyrek bekleniyor"
  - title: "SPP Resource Adequacy Workbook Instruction Manual v11, 2025-12-05"
    url: "https://www.spp.org/documents/45078/resource_adequacy_workbook_instruction_manual.docx"
    section: "RAR ve Deficient tanımları"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT, 2026-06"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "Energy-only tasarım"
quiz:
  - q: "Under the 2029/30 rule, suppose the reference resource's rating fell from 0.76 to 0.70 while the ICAP cap stayed at 256.75 dollars/MW-day. What would the UCAP cap be, and what would the reference CT earn per ICAP MW?"
    choices: ["337.83 dollars UCAP, 256.75 dollars ICAP", "366.79 dollars UCAP, 256.75 dollars ICAP", "366.79 dollars UCAP, 278.76 dollars ICAP", "179.72 dollars UCAP, 125.81 dollars ICAP"]
    answer: 1
    why: "The cap is fixed in ICAP terms and becomes a UCAP price by dividing by the rating: 256.75 / 0.70 = 366.79. The CT is paid that price on 0.70 UCAP: 0.70 × 366.79 = 256.75. The headline price rises, and the reference CT's revenue stays the same. A resource whose rating did not fall collects the whole of the higher UCAP price. The 179.72 dollar answer multiplies instead of dividing."
  - q: "On a 2029/30 curve without the collar, let the point 1 price be 500 dollars/MW-day UCAP. What is the price at exactly the Reliability Requirement?"
    choices: ["500 dollars", "400 dollars", "250 dollars", "Net CONE, by definition"]
    answer: 1
    why: "The requirement sits 40% of the way along the segment from 0.99 RR to 1.015 RR: 0.01 / 0.025 = 0.4. On that segment the price falls from P1 to P1/2, so the price is 0.8 × P1 = 400. The curve does not have to pass through Net CONE. In the 2029/30 RTO this point is 475.58, while Net CONE is 344.46."
  - q: "In one area, CONE is 700 dollars and E&AS is 1,000 dollars/MW-day ICAP, and the reference rating is 0.80. Under the 2029/30 rule, what is the point 1 price?"
    choices: ["68.75 dollars", "140.00 dollars", "175.00 dollars", "0 dollars, because Net CONE is negative"]
    answer: 2
    why: "The first branch is 1.15 × 700 − 0.75 × 1,000 = 55, the second 0.2 × 700 = 140. Take the larger and divide by the rating: 140 / 0.80 = 175. This second branch keeps the curve from falling to zero when E&AS exceeds cost. The 140 dollar answer forgets to divide by the rating, and the 68.75 dollar answer skips the second branch."
  - q: "In the 2029/30 workbook, the RTO Reliability Requirement is 158,712.4 MW and the FRR obligation is 10,932.9 MW. Which quantity is the published RTO curve built on?"
    choices: ["158,712.4 MW, the gross requirement", "147,779.5 MW, the requirement after subtracting FRR", "169,645.3 MW, the requirement plus FRR", "171,915.5 MW, the peak forecast"]
    answer: 1
    why: "Manual 18 subtracts the FRR obligation: 158,712.4 − 10,932.9 = 147,779.5. The published point (a), 149,491.7 MW, follows from that number. Built on the gross requirement, (a) would sit at 160,551.3 MW, about 11,060 MW to the right, and an RPM-only supply curve would seem further short than it is. Only quantities move; prices stay the same."
  - q: "In the 2029/30 EMAAC row, the Point (b) price is 181.91 dollars and the quantity is 31,923.8 MW. What is this point?"
    choices: ["The kink in the curve (P2, 1.015 RR)", "Where the floor meets the second sloped line", "EMAAC's Reliability Requirement", "Where the cap ends"]
    answer: 1
    why: "In EMAAC, P2 = 379.92, above the 337.83 cap. The kink sits above the cap and disappears. The curve drops from the cap straight onto the second line and reaches the floor at 31,923.8 MW. That is why PJM's (b) label here marks the floor and its (c) label marks Q3, and (d) is blank. Taking this row for the kink gives you the wrong price."
---

**RPM** (Reliability Pricing Model) is PJM's capacity market. Its demand side is written by the tariff, not by buyers. PJM turns a reliability target into MW and the cost of a new plant into a price, then combines the two in a single curve, the **VRR curve** (Variable Resource Requirement Curve). The capacity price is where supply crosses that curve. The last three base auctions cleared at the curve's temporary cap and fell short of the target. The latest **BRA** (Base Residual Auction), for 2029/30, cleared at \$337.83/MW-day UCAP, worth about \$16.2 billion; PJM posted it on 2026-12-22. UCAP here means accredited MW. Total commitments came in 16,313.3 MW UCAP below the target. In the 2028/29 BRA the price was \$325.00, the value about \$16.4 billion and the gap 6,831.3 MW.

## How it works

The chain has seven links. Each link produces the input to the next.

1. **Reliability target.** PJM's criterion is **1-in-10**: **LOLE** (Loss of Load Expectation) must not exceed 0.1 days per year. A probabilistic study solves for the 50/50 peak that a given fleet can carry under this criterion. A 50/50 peak is one with a 50% chance of being exceeded. The result is the **IRM** (Installed Reserve Margin).
2. **Change of units.** **ICAP** is installed MW. **UCAP** (Unforced Capacity) is a resource's accredited MW, and the auction runs in UCAP. The IRM is the reserve in installed terms. The **FPR** (Forecast Pool Requirement) is the same reserve in UCAP terms.
3. **Requirement.** Forecast peak × FPR gives the **Reliability Requirement**. Nobody pays this number directly; it sets where the curve sits. Load-serving entities that choose **FRR** (Fixed Resource Requirement) meet their capacity outside the auction, so they are subtracted from what RPM procures.
4. **Local requirement.** An **LDA** (Locational Deliverability Area) is a sub-region that transmission limits may cut off. **CETO** (Capacity Emergency Transfer Objective) is the MW the LDA needs to import. **CETL** (Capacity Emergency Transfer Limit) is the MW it can import. An LDA gets its own curve if CETL < 1.15 × CETO, or if it received a Locational Price Adder in one of the last three BRAs, or if PJM's preliminary analysis finds an adder likely. MAAC, EMAAC and SWMAAC always get their own curve. PJM may also add an LDA when reliability requires it.
5. **Cost anchor.** The **Reference Resource** is a dual-fuel **CT** (combustion turbine) with a single GE 7HA turbine. **CONE** (Cost of New Entry) is that plant's levelized annual revenue requirement. The **Net E&AS Revenue Offset** (Energy and Ancillary Services) is a simulation of the net revenue the plant would earn from energy and ancillary services. **Net CONE** is the difference between the two: the money that has to come from capacity.
6. **The curve.** The tariff defines three points. Price stays high until just below the requirement. The decline starts just short of it and reaches zero above it along two sloped lines. The OATT's definitions section (Part I, §1) defines the curve as "a series of maximum prices that can be cleared in a Base Residual Auction": the highest price that can be paid for each quantity. Attachment DD §5.10(a) states plainly that the cleared quantity may exceed the requirement.
7. **The collar.** From 2026/27 through 2029/30 the tariff cuts the curve with a flat cap and floor. Both are fixed in ICAP terms: \$256.75 and \$138.25/MW-day. The UCAP price comes from dividing by the reference resource's rating. From 2030/31 on, the tariff has no collar. That year's BRA window opens on 2027-05-12. PJM's report of 2026-12-22 calls 2029/30 the final year for the cap and floor under the existing rules (p.8).

Supply, offer caps and clearing are the subject of the next lesson, "RPM auctions: offer caps, clearing and the load bill". Here we only build the curve.

## Calculation

### 1. Reliability Requirement

::: formul
$$IRM=\left(\frac{ICAP_{portfolio}}{L^{solved}}-1\right)-CBOT$$

$$F_{pool}=\frac{\sum_r AUCAP_r}{\sum_r ICAP_r},\qquad FPR=(1+IRM)\times F_{pool}$$

$$RR_{RTO}=L^{fcst}\times FPR-\sum_{FRR}Oblig+Adj_{EE}-Adj_{PRD}$$

$$RR_{LDA}=UCAP^{int}_{LDA}+CETO_{LDA}-MinInt_{FRR}+Adj_{EE}-Adj_{PRD}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $ICAP_{portfolio}$ | Installed capacity of the assumed fleet | MW | ELCC/RRS Equations 1 to 3 |
| $L^{solved}$ | The 50/50 peak the fleet carries at 0.1 days/year | MW | ELCC/RRS, IRM Subprocess |
| $CBOT$ | Capacity Benefit of Ties. The expected contribution of interconnections, set administratively at 1.5% of peak | ratio | ELCC/RRS |
| $AUCAP_r$ | Accredited UCAP of resource $r$ | MW | Manual 20A §2.9 to §2.11 |
| $F_{pool}$ | Pool-Wide Accredited UCAP Factor | ratio | ELCC/RRS |
| $FPR$ | The reserve in UCAP terms, computed with this formula since the 2025/26 BRA | ratio | Parameters report |
| $L^{fcst}$ | 50/50 peak forecast | MW | Manual 18 §2.4.1 |
| $Oblig$ | UCAP obligation of FRR entities | MW UCAP | Manual 18 §2.4.1 |
| $Adj_{EE}$ | Energy efficiency add-back, through 2025/26 | MW | Manual 18 §2.4.5, §3.4.1 |
| $Adj_{PRD}$ | Price Responsive Demand reduction | MW | Manual 18 §2.4.4 |
| $UCAP^{int}_{LDA}$ | Projected capacity inside the LDA | MW UCAP | Manual 18 §2.4.2 |
| $MinInt_{FRR}$ | Minimum internal resources for FRR entities in the LDA | MW UCAP | Manual 18 §2.4.2 |

### 2. CONE, E&AS and Net CONE

::: formul
$$CONE_{a,y}=CONE_{a,y-1}\times(1+\Delta I_{a,y}),\qquad CONE_{5,y}=CONE_{5,y-1}\times(1+\Delta I_{5,y})\times ALF_y$$

$$\Delta I=0.15\,\Delta QCEW_{2371}+0.10\,\Delta PPI_{mat}+0.46\,\Delta PPI_{turb}+0.29\,\Delta GDPdefl$$

$$CONE_{RTO}=\frac15\sum_{a=1}^{5}CONE_a,\qquad EAS_{RTO}=P_{67}\{EAS_z\}$$

$$NetCONE^{ICAP}=\frac{CONE_{RTO}-EAS_{RTO}}{365},\qquad NetCONE^{UCAP}=\frac{NetCONE^{ICAP}}{R_{ref}}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $a$ | The five CONE Areas. Area 5 is ComEd | index | Manual 18 §3.3.1 |
| $\Delta I$ | 12-month change in the composite cost index. The 2029/30 weights replaced the old 40/45/15 weights | ratio | Manual 18 §3.3.1 |
| $QCEW_{2371}$ | BLS Quarterly Census of Employment and Wages, Utility System Construction (NAICS 2371). The state varies by area: NJ, MD, OH, PA, IL | index | Manual 18 §3.3.1 |
| $PPI_{mat}$, $PPI_{turb}$ | BLS producer price indexes for construction materials and turbines | index | Manual 18 §3.3.1 |
| $GDPdefl$ | BEA GDP deflator, 2017=100 | index | Manual 18 §3.3.1 |
| $ALF_y$ | Asset life factor for ComEd: 1.025, 1.054, 1.088 for 2029/30 to 2031/32 | multiplier | Manual 18 §3.3.1 |
| $EAS_z$ | Net energy and ancillary services revenue of zone $z$. Three simulations on forward prices, shaped by each of the previous three calendar years. The workbook posts one value per zone | \$/MW-yr ICAP | Manual 18 §3.3.2, OATT §5.10(a)(v), (v-1) |
| $P_{67}$ | 67th percentile across 21 zones, linear interpolation | \$/MW-yr ICAP | Manual 18 §3.3.3 |
| $R_{ref}$ | ELCC (Effective Load Carrying Capability) Class Rating of the Reference Resource, 0.76 for 2029/30 | ratio | ELCC Class Ratings |

For LDAs, from 2028/29 on: a multi-zone LDA's CONE is the average of its zones, and its E&AS is the 67th percentile of its zones. A sub-zonal LDA uses its zone's value (OATT §5.10(a)(ii), Manual 18 §3.3.3). That is why each LDA's curve has a different top.

### 3. The VRR curve and the collar, 2028/29 and 2029/30

Here $CONE$ and $EAS$ are in \$/MW-day ICAP.

::: formul
$$P_1=\frac{\max(1.15\,CONE-0.75\,EAS,\;0.2\,CONE)}{R_{ref}},\qquad Q_1=0.99\,RR$$

$$P_2=0.5\,P_1,\qquad Q_2=1.015\,RR$$

$$P_3=0,\qquad Q_3=1.06\,RR$$

$$\overline P=\min\left(\frac{256.75}{R_{ref}},P_1\right),\qquad \underline P=\frac{138.25}{R_{ref}}$$

$$VRR(Q)=\begin{cases}\overline P & Q\le Q_a\\[4pt] P_1-\dfrac{P_1-P_2}{Q_2-Q_1}(Q-Q_1) & Q_a<Q\le Q_2\\[8pt] P_2\,\dfrac{Q_3-Q}{Q_3-Q_2} & Q_2<Q\le Q_c\\[8pt] \underline P & Q>Q_c\end{cases}$$

$$Q_a=Q_1+\frac{P_1-\overline P}{P_1-P_2}(Q_2-Q_1),\qquad Q_c=Q_2+\frac{P_2-\underline P}{P_2}(Q_3-Q_2)$$
:::

The $Q_a$ and $Q_c$ formulas hold when $\overline P>P_2>\underline P$, that is, when the kink lies between the cap and the floor. If the cap is below $P_2$, the kink disappears and the cap meets the second line instead: $Q_a=Q_2+(P_2-\overline P)(Q_3-Q_2)/P_2$.

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $P_1$, $Q_1$ | Point 1. Branch 2 protects the curve when E&AS is very high | \$/MW-day UCAP, MW UCAP | OATT §5.10(a)(i), Manual 18 §3.4 |
| $P_2$, $Q_2$ | Point 2, the kink where the slope changes | \$/MW-day UCAP, MW UCAP | Same |
| $P_3$, $Q_3$ | Point 3, the quantity where price reaches zero | \$/MW-day UCAP, MW UCAP | Same |
| $\overline P$ | Temporary cap | \$/MW-day UCAP | Same |
| $\underline P$ | Temporary floor | \$/MW-day UCAP | Same |
| $Q_a$ | Quantity where the cap meets the sloped line | MW UCAP | Same, published Point (a) |
| $Q_c$ | Quantity where the floor meets the sloped line | MW UCAP | Same, published Point (c) |

Two results follow from the formula. Both are algebra.

- You can write point 1 in terms of Net CONE: $P_1=(NetCONE^{ICAP}+0.15\,CONE+0.25\,EAS)/R_{ref}$. Each 1 dollar of E&AS lowers Net CONE by 1 dollar and the top of the curve by 0.75 dollars (on the ICAP side).
- At exactly the requirement, the price is always $0.8\,P_1$, because $RR$ sits 40% of the way along the first segment. The collar binds at the requirement whenever $0.8\,P_1>\overline P$.

If PRD is approved, the curve shifts left by Nominal PRD × FPR. The shift applies only to the parts of the curve above the PRD Reservation Price (Manual 18 §3.4.1). For 2029/30 the Nominated PRD Value is zero. The Incremental Auctions after the BRA use an **Updated VRR Curve** that reflects changes in the requirement.

The shape of the rule has changed every few years. You cannot reproduce an old figure with the new formula.

| Delivery year | Point 1 | Point 2 | Point 3 | Collar |
|---|---|---|---|---|
| 2025/26 | max(CONE, 1.5 × Net CONE) / R, 98.9% | 0.75 × Net CONE / R, 101.6% | 0, 106.8% | None |
| 2026/27, 2027/28 | max(CONE, 1.75 × Net CONE) / R, 99% | 0.75 × Net CONE / R, 101.5% | 0, 104.5% | \$256.75 and \$138.25 ICAP |
| 2028/29, 2029/30 | max(1.15 CONE − 0.75 EAS, 0.2 CONE) / R, 99% | 0.5 × P1, 101.5% | 0, 106% | \$256.75 and \$138.25 ICAP, cap no higher than P1 |
| 2030/31 onward | Same | Same | Same | Not in the tariff |

Source: OATT §5.10(a)(i), pages stamped 2026-10-31. The new CONE values, the 1.15/0.75 shape and the 67th-percentile rule come from the ER26-455 filing, which FERC approved on 2026-01-21 (194 FERC ¶ 61,049). The text extending the collar to 2028/29 and 2029/30 came with ER26-1556, effective 2026-04-29.

### Demand curves in other US markets

Each market answers the same question differently. PJM's curve is an administered shape, not a computed reliability value.

| Market | Demand side | Anchor | Source |
|---|---|---|---|
| MISO | RBDC (Reliability-Based Demand Curve): a convex curve for each season, $P_s(q)=SF\times MRI_s(q)/days_s$. MRI is the Marginal Reliability Impact | $SF=NetCONE/MRI@0.1\,LOLE$. Cap of 1 × CONE in a season, 4 × CONE across the four seasons. First used in the 2025 Planning Resource Auction | BPM-011 r35 Appendix G |
| NYISO | One straight line per zone per month: $P=\min[P_{max},\max(0,P_{100}(Z-s)/(Z-1))]$. $s$ is the ratio to the requirement, $Z$ the zero crossing | $P_{max}=1.5\times$ monthly peaker cost. Since May 2025 the reference unit is a 2-hour battery | MST §5.14.1.2 and §5.14.1.2.1, NYISO SOM Appendix VI |
| ISO-NE | Today an MRI curve scaled to Net CONE. The CAR-SA reform proposes seasonal curves. On 2026-12-28 ISO-NE's project page still said the FERC filing was expected in Q4 2026; it is not yet a rule | Forward Capacity Auction 18 Net CONE \$9.078/kW-month | CAR-SA memo, 2026-05-08 |
| SPP | No auction. A seasonal test for each Load Responsible Entity: $RAR=NPD\times(1+PRM)$. NPD is net peak demand, PRM the planning reserve margin | Deficiency payment for the MW short | Workbook manual v11 |
| ERCOT | No capacity product. The investment signal is scarcity pricing | None | 2025 State of the Market |

## Example

::: ornek
**Real data, 2029/30 RTO.** The inputs come from PJM's workbook, the revision dated 2026-10-27 (read 2026-11-04). The quantities in step 7 are illustrative. The auction's real result, posted 2026-12-22, is at the end of step 10. The calculation was run in Python.

**Step 1, IRM.** $ICAP_{portfolio}$ is 203,004 MW and $L^{solved}$ is 166,521 MW.
(203,004 / 166,521 − 1) − 0.015 = 0.219089 − 0.015 = 0.204089. Published: 20.4%.

**Step 2, FPR and the requirement.** 1.204 × 0.7668 = 0.92323, published 0.9232. The peak forecast is 171,915.5 MW.
171,915.5 × 0.9232 = **158,712.4 MW UCAP**. This matches the published value. With the unrounded FPR it would be 158,717.1, so PJM uses the rounded FPR. Subtract the FRR obligation of 10,932.9 MW and you get **147,779.5 MW UCAP**, the published `Reliability Requirement adjusted for FRR`. The RTO curve sits on this number.

**Step 3, CONE.** Each area is the previous year's value times the index.

| CONE Area | 2028/29, \$/MW-yr | Multiplier | 2029/30, \$/MW-yr |
|---|---:|---:|---:|
| 1 | 218,000 | 1.03045 | 224,637.9 |
| 2 | 222,000 | 1.02624 | 227,824.2 |
| 3 | 215,000 | 1.02994 | 221,437.3 |
| 4 | 216,000 | 1.03098 | 222,691.5 |
| 5 (ComEd) | 248,000 | 1.05808 × 1.025 | 268,963.6 |

The average of the five is **\$233,110.89/MW-yr ICAP**, or 638.660/MW-day. Published: 233,110.892.

**Step 4, E&AS.** Sort the 21 zonal values from low to high. The lowest is PSEG at 46,132 and the highest is BGE at 182,000. The rank position is 0.67 × 20 = 13.4, counting from zero. Element 13 is ATSI at 136,148.65, and element 14 is PENELEC at 139,674.55.
136,148.65 + 0.4 × (139,674.55 − 136,148.65) = **\$137,559.01/MW-yr ICAP**, or 376.874/MW-day. The published value is the same.

**Step 5, Net CONE.** (233,110.89 − 137,559.01) / 365 = **\$261.786/MW-day ICAP**. Divided by 0.76, that is **\$344.46/MW-day UCAP**. Both are published values. E&AS covers 59.0% of CONE.

**Step 6, the curve points.**

- Branch 1: 1.15 × 638.660 − 0.75 × 376.874 = 734.459 − 282.656 = 451.803. Branch 2: 0.2 × 638.660 = 127.732. Branch 1 wins.
- $P_1$ = 451.803 / 0.76 = **\$594.48**, $Q_1$ = 0.99 × 147,779.5 = **146,301.7 MW**.
- $P_2$ = 0.5 × 594.478 = **\$297.24**, $Q_2$ = 1.015 × 147,779.5 = **149,996.2 MW**. Published point (b): the same.
- $P_3$ = 0, $Q_3$ = 1.06 × 147,779.5 = **156,646.3 MW**. Published point (d): the same.
- Cap: 256.75 / 0.76 = **\$337.83**; floor: 138.25 / 0.76 = **\$181.91**.
- Slopes: (594.478 − 297.239) / 3,694.5 = 0.08045 and 297.239 / 6,650.1 = 0.04470 \$/MW-day/MW.
- $Q_a$ = 146,301.7 + (594.478 − 337.829) / 0.08045 = 146,301.7 + 3,190.0 = **149,491.7 MW**. The published point (a) is the same.
- $Q_c$ = 149,996.2 + (297.239 − 181.908) / 0.04470 = 149,996.2 + 2,580.3 = **152,576.5 MW**. The published point (c) is the same.

**Step 7, reading prices (illustrative quantities).**

| Quantity, MW UCAP | Q / RR | Raw curve, \$ | After the collar, \$ | Segment |
|---:|---:|---:|---:|---|
| 144,000 | 0.9744 | 594.48 | 337.83 | Cap |
| 147,779.5 | 1.0000 | 475.58 | 337.83 | Cap, exactly at the requirement |
| 149,800 | 1.0137 | 313.02 | 313.02 | Slope 1 |
| 151,000 | 1.0218 | 252.37 | 252.37 | Slope 2 |
| 153,000 | 1.0353 | 162.98 | 181.91 | Floor |

The 149,800 row: 594.478 − 297.239 × 3,498.3 / 3,694.5 = 594.478 − 281.454 = 313.024. The 151,000 row: 297.239 × 5,646.3 / 6,650.1 = 252.37. On the first slope, each extra 100 MW lowers the price by \$8.05/MW-day.

**Step 8, money.** The FRR-adjusted requirement at the cap for a year: 147,779.5 × 337.83 × 365 = \$18.22 billion. At the floor, \$9.81 billion. The gross requirement, which includes FRR load, would come to \$19.57 billion at the cap, but FRR load does not buy in the auction.

**Step 9, does the reference CT break even?** Per ICAP MW per day: cap 256.75 + E&AS 376.87 = 633.62, against CONE of 638.66. The gap is \$5.04/MW-day, or \$1,838/MW-yr. At the floor the gap is \$123.54/MW-day, or \$45,091/MW-yr. The cap sits just below Net CONE. By PJM's administrative numbers, the CT does not fully recover its annual cost even at the cap.

**Step 10, check against a real result: 2028/29.** This time the result is real. $R_{ref}$ is 0.79, CONE 776.14 and E&AS 450.448 \$/MW-day UCAP, and the FRR-adjusted requirement 145,149.1 MW.
$P_1$ = 1.15 × 776.14 − 0.75 × 450.448 = **\$554.72**, $Q_1$ = 143,697.6 MW, $Q_a$ = 146,703.1 MW, published 146,703.0. The cleared quantity of 138,317.8 MW is 5,379.8 MW to the left of $Q_1$. Where supply runs out, it is extended vertically up to the curve, and the price hits the cap: **\$325.00**. 138,317.8 × 325 × 365 = \$16.41 billion; the report says \$16.4 billion. PJM's simulation without the collar found \$554.72, which is exactly $P_1$.

**The same check for 2029/30.** The auction cleared 131,466.2 MW against the 147,779.5 MW requirement, 14,835.5 MW to the left of $Q_1$. The raw curve there is at $P_1$ = \$594.48, and the cap holds the price at **\$337.83**. 131,466.2 × 337.83 × 365 = \$16.21 billion; the report says \$16.2 billion. PJM had posted no simulation without the collar by 2026-12-28.

**Step 11, a curve with no kink: 2029/30 EMAAC.** RR is 30,741.7 MW, CONE 809.80 and E&AS 228.564 \$/MW-day UCAP. $P_1$ = \$759.85, $P_2$ = \$379.92. The cap of 337.83 is below $P_2$, so the curve drops from the cap onto the second line. $Q_a$ = 31,356.1 MW, the floor crossing is at 31,923.8 MW, and $Q_3$ = 32,586.2 MW. All three are the published (a), (b) and (c) rows. Six of the 18 curves look like this: EMAAC, PS, PS NORTH, COMED, PL, JCPL.

The same code reproduced all 35 published curves for 2028/29 and 2029/30. The largest error is \$0.0072/MW-day and 0.1 MW.
:::

::: dikkat
**The price at the requirement is not Net CONE.** In the 2029/30 RTO, the raw curve gives \$475.58 at the requirement, 1.38 times Net CONE. The raw curve does not come down to Net CONE until 149,409 MW, or 101.1% of the requirement. On the collared curve the price never reaches \$344.46, because the cap is \$337.83.

**A higher UCAP cap does not mean more money.** The move from \$325.00 to \$337.83 is not a 3.9% policy increase. The ICAP cap has been \$256.75 in all four delivery years from 2026/27 to 2029/30: \$329.17 at 0.78, \$333.44 at 0.77, \$325.00 at 0.79, \$337.83 at 0.76. A reference CT with 1,000 MW ICAP earns \$93.7 million in both years. A resource whose rating did not fall keeps the difference.

**The rating is not a plain gas turbine's.** $R_{ref}$ is the dual-fuel CT's 0.76 rating. A plain Gas CT is 0.59. The heading of the workbook's Net CONE sheet says the conversion to UCAP uses the Pool-Wide Factor, yet the figures are divided by 0.76. Divide by 0.7668 and you get \$341.40; the published value is \$344.46.

**The tariff text divides twice.** OATT Attachment DD §5.10(a)(i) gives point 2 as "[0.5 times the price calculated for point 1] divided by (the applicable ELCC Class Rating of the Reference Resource)". Manual 18 §3.4 says "The price is equal to 50% of point 1 divided by (the applicable ELCC Class Rating of the Reference Resource)". Point 1 has already been divided. Read literally, the 2029/30 $P_2$ would be \$391.10. PJM's published value is \$297.24, and every curve is produced with a single division. The same wording remains in the 2030/31 text. Calculate against the published curve, and know that the text contradicts it.

**Old copies of the 2029/30 file show the RTO row without the FRR subtraction.** The copy this lesson first read, labelled 2026-10-26, showed an FRR obligation of 10,932.904 MW while `Reliability Requirement adjusted for FRR` still read 158,712.4, with (a) at 160,551.3. The file dated 2026-10-27, read on 2026-11-04, shows 147,779.5 MW, with (a) at 149,491.7, (b) 149,996.2, (c) 152,576.5 and (d) 156,646.3. In 2028/29 the same row was 145,149.085, and the curve sat on it. Prices did not change; quantities moved by about 11,060 MW. The older copy is no longer posted, so its figures come from our reading notes; the file's own change log confirms the 2026-10-27 FRR update. If you saved the file before the repost, download it again.
:::

## Lab

Pull the reference rating down from 0.76 and watch how the curve changes as the UCAP cap rises. Then pick the "No collar, 2030/31 shape" preset and see the price at the requirement climb to \$475.58.

{{lab:vrr-egrisi}}

## Where to find it in the data

::: veri
**System:** PJM's website, delivery-year folder `rpm-auction-info/2029-2030/`. No login needed.

**File:** `2029-2030-planning-period-parameters-for-base-residual-auction.xlsx`. This lesson reads the revision dated 2026-10-27, downloaded 2026-11-04. Its change note says it added the final FRR obligations and updated the DOM CONE and VRR data for Virginia's return to the RGGI carbon program.

| Result | Sheet | Field |
|---|---|---|
| IRM, FPR, ratings | `Planning Parameters` | `Installed Reserve Margin (IRM)`, `Pool-Wide Accredited UCAP Factor`, `Forecast Pool Requirement (FPR)`, `Reference Resource AUCAP Factor` |
| Peak and requirement | `Planning Parameters` | `Preliminary Forecast Peak Load`, `Reliability Requirement`, `Reliability Requirement adjusted for FRR`, `Preliminary FRR Obligation` |
| Collar | `Planning Parameters` | `Price Cap ($/MW-ICAP)`, `Price Floor ($/MW-ICAP)` |
| Local limits | `Planning Parameters` | `CETO`, `CETL` |
| Curve | `Planning Parameters` | `Point (a) UCAP Price, $/MW-Day` to `Point (d)`, `Point (a) UCAP Level, MW` to `Point (d)` |
| CONE and Net CONE | `Net CONE` | `Gross CONE, $/MW-Day, UCAP Price`, `Forward Net E&AS Revenue Offset, $/MW-Year, ICAP`, `Net CONE, $/MW-Day, ICAP Price`, `Net CONE, $/MW-Day, UCAP Price` |

**Results:** each BRA's results report, for example `2029-2030-bra-results-report.pdf`, Table 2, posted 2026-12-22.

**Parsing trap.** Posted (b) is not always the kink. In 2029/30, in six LDAs, (b) is the floor crossing, (c) is $Q_3$ and (d) is blank. The same labels appear again further down, in the PRD block. A parser that reads by label writes blanks over the values. Build a curve model, not a row reader.

**Local bottleneck.** In 2029/30 the CETL/CETO ratio is 0.718 for ComEd (500 / 696) and 0.707 for DOM (5,717 / 8,087). PJM WEST is modeled for the first time, at 1.050. The workbook does not post internal capacity, but the LDA formula gives it back. In ComEd, which has no FRR load: 22,663 − 696 = 21,967 MW.

**Watch this.** A footnote in the workbook says the curve points depend on FERC accepting IRAS (Interim Resource Adequacy Service) in ER26-3515, and that updated curves will be posted 30 days before the BRA, around 2026-11-09. On 2026-10-09 FERC rejected IRAS and the removal of New Large Load from the VRR curve (197 FERC ¶ 61,019). The footnote is still there in the 2026-10-27 revision, which was still the posted file on 2026-12-28. No new curve came: the results workbook uses the same 147,779.5 MW requirement.
:::
