---
id: nyiso-isone-kapasite
track: kapasite
title: "NYISO ICAP curves and the new ISO-NE auction"
minutes: 25
status: taslak
as_of: 2026-11-01
updated: 2026-11-04
labs: []
source_metadata_lang: tr
sources:
  - title: "NYISO Market Administration and Control Area Services Tariff (MST), sayfa damgası Effective Date 8/25/2026, Docket ER26-2959-000"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§5.11.5, §5.14.1.1, §5.14.1.2, §5.14.1.2.1, §5.14.1.2.2 ve tanımlar"
  - title: "Potomac Economics, 2025 State of the Market Report for the NYISO, 2026-05-19"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "Table 9, Appendix VI, s.130 ve 133"
  - title: "Potomac Economics, NYISO Quarterly Report 2026 Q1, gözden geçirilmiş 2026-07-20"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/NYISO-Quarterly-Report_2026Q1_revised_7-20-2026.pdf"
    section: "Spot kapasite fiyatları"
  - title: "NYSRC, Historic IRMs and LCRs, 2026-01-15"
    url: "https://www.nysrc.org/wp-content/uploads/2026/01/Historic-IRMS-and-LCRs-01-15-2026.pdf"
    section: "2026/27 satırı"
  - title: "T&D World, NYISO yaz 2026 güvenilirlik marjı haberi (ikincil kaynak)"
    url: "https://www.tdworld.com/reliability-and-resiliency/news/55374030/nyiso-warns-of-declining-summer-reliability-margins-amid-rising-demand"
    section: "Yaz 2026 zirve tahmini 31,578 MW"
  - title: "Modo Energy, NYISO capacity prices, record summer 2026, 2026-06-25 (ikincil kaynak)"
    url: "https://modoenergy.com/research/en/nyiso-capacity-prices-record-summer-2026"
    section: "NYC Mayıs ve Haziran 2026 spot"
  - title: "Modo Energy, NYISO BESS July 2026, 2026-08-11 (ikincil kaynak)"
    url: "https://modoenergy.com/research/en/nyiso-bess-july-2026-reference-price-"
    section: "NYC ve eyaletin geri kalanı Temmuz 2026 spot"
  - title: "FERC, 194 FERC ¶ 61,249, ER26-925-000, 2026-03-30"
    url: "https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf"
    section: "CAR-PD kabulü, Annual Capacity Auction, yürürlük 2026-03-31"
  - title: "FERC, 196 FERC ¶ 61,172, ER26-3047-000, 2026-08-31"
    url: "https://www.iso-ne.com/static-assets/documents/100038/er26-3047-000.pdf"
    section: "Capacity Performance Payment Rate indirimi, yürürlük 2026-09-01"
  - title: "ISO-NE Market Rule 1, Section III.13 ve III.14, sayfa damgaları 2026-03-31 ve 2026-10-01 (ER26-3379-000)"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf"
    section: "III.13.7.1, III.13.7.2, III.13.7.2.3, III.13.7.2.5, III.13.7.3, III.13.7.5.1.1, III.13.7.5.1.1.1, III.13.7.5.2"
  - title: "ISO-NE Forward Capacity Market sayfası, 2026-11-01'de okundu"
    url: "https://www.iso-ne.com/markets-operations/markets/forward-capacity-market"
    section: "FCA 18 parametreleri"
  - title: "ISO-NE Key Stats, Markets"
    url: "https://www.iso-ne.com/about/key-stats/markets"
    section: "FCA sonuç tablosu"
  - title: "ISO-NE memo, CAR-SA Seasonal Payment Rate Calculation, 2026-05-08"
    url: "https://www.iso-ne.com/static-assets/documents/100035/a07g_2026_05_12-14_mc-rc_carsa_seasonal_payment_rate_calculation_memo.pdf"
    section: "Denklem 1 ila 4 (öneri)"
  - title: "ISO-NE CAR-SA overview ve design updates, 2026-09-08"
    url: "https://www.iso-ne.com/static-assets/documents/100039/a04a_mc-rc-tc_2026_09_08-10_overview_summary_design_updates.pdf"
    section: "Slayt 9, 14, 38, 39 (öneri)"
  - title: "ISO-NE Capacity Auction Reforms key project"
    url: "https://www.iso-ne.com/committees/key-projects/capacity-auction-reforms-key-project"
    section: "Takvim, CAR-SA başvurusu Q4 2026 bekleniyor"
  - title: "RTO Insider, ISO-NE updates CAR-SA proposal, 2026-10-29 (ikincil kaynak)"
    url: "https://www.rtoinsider.com/150033-iso-ne-updates-car-sa-proposal/"
    section: "Üç yıllık geçişe uzatma"
  - title: "Potomac Economics, 2025 Assessment of the ISO New England Electricity Markets"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf"
    section: "Kapasite fiyatları 2024/25, 2025/26, 2027/28"
  - title: "gridstatus, nyiso.py (ikincil kaynak)"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py"
    section: "Aylık kapasite raporu klasörleri"
  - title: "ISO Express, FCM ve performans CSV'leri"
    url: "https://www.iso-ne.com/transform/csv/hbfcmara?cp=2026&ara=ARA1"
    section: "hbfcmara, hbfcmmra, performancescore, cscr; canlı denendi"
quiz:
  - q: "On the NYC Winter 2026/27 curve, the reference point is 10.18 dollars, the zero crossing is 118%, and the cap is 21.10 dollars/kW-month ICAP. Supply is 109% of the requirement. What is the ICAP price?"
    choices:
      - "5.09 dollars"
      - "7.64 dollars"
      - "9.26 dollars"
      - "10.55 dollars"
    answer: 0
    why: "The price is the remaining distance as a share of the full distance: 10.18 × (1.18 − 1.09) / 0.18 = 5.09. A 9% surplus is half of the 18-point run, so the price is cut in half. 7.64 uses NYCA's distance of 0.12. 9.26 just takes 9% off the price. 10.55 starts the line at the cap, but the line passes through the reference point at 100%."
  - q: "In one month the ICAP price is 3.00 dollars/kW-month and the peaker's derating factor is 0.40. What is the UCAP price, and what does a 100 MW ICAP peaker with that derating earn in the month?"
    choices:
      - "1.80 dollars UCAP, 108,000 dollars"
      - "4.20 dollars UCAP, 252,000 dollars"
      - "5.00 dollars UCAP, 300,000 dollars"
      - "5.00 dollars UCAP, 500,000 dollars"
    answer: 2
    why: "The translation divides, it does not multiply: 3.00 / (1 − 0.40) = 5.00. The peaker sells 60 MW of UCAP: 60,000 × 5.00 = 300,000 dollars. That is exactly 100,000 kW × 3.00 dollars. The translation does not change what the reference peaker earns. A resource derated less than the peaker earns more per ICAP MW. 500,000 dollars multiplies the UCAP price by ICAP MW."
  - q: "In one month NYCA clears at 2.134 dollars/kW-month ICAP. G-J supply is 116.4% of its own requirement, and G-J's zero crossing is 115%. What is the G-J price?"
    choices:
      - "0 dollars, because its own line gives zero"
      - "The NYCA price, because a nested zone's price cannot fall below the zone that contains it"
      - "The G-J reference point, 3.69 dollars"
      - "The cap, 13.23 dollars"
    answer: 1
    why: "Its own line gives 0, but the condition P_nested ≥ P_parent pulls the price up to the NYCA level. Real data shows the same thing: in 2025/26 the G-J summer margin was 16.4%, and the G-J average matched NYCA at 4.28 dollars. That is why you cannot back a zone's own curve out of its average price."
  - q: "In the CAR-SA proposal, let summer and winter MRI be equal. Net CONE is 9.078 dollars, QC is 300 MW, and MRIC is 270 MW in summer and 200 MW in winter. What is the Seasonal Payment Rate?"
    choices:
      - "9.078 dollars in both seasons"
      - "10.087 dollars in both seasons"
      - "11.589 dollars in both seasons"
      - "9.556 dollars in summer, 14.334 dollars in winter"
    answer: 2
    why: "Equal MRIs cancel between numerator and denominator: 2 × 9.078 × 300 / (270 + 200) = 11.589. Check: 11.589 × 6 × 470 = 32,680.8 = 9.078 × 12 × 300. The reference resource keeps its annual Net CONE revenue. Because MRIC is below QC, the rate comes out above Net CONE. 9.556 and 14.334 dollars are what you get when winter MRI is 1.5 times summer's. 10.087 dollars ignores the winter MRIC."
  - q: "Taking a single zone, FCA 18 cleared 31,556 MW at 3.58 dollars/kW-month. HQICC is 1,041 MW. What unit charge does load pay for FCA costs, and why?"
    choices:
      - "3.580 dollars, because the CCP passes straight through to load"
      - "3.576 dollars, because the cost is divided by the ICR"
      - "3.466 dollars, because HQICC enters the divisor, not the cost"
      - "3.698 dollars, because the cost is divided by the NICR"
    answer: 2
    why: "The cost comes only from CSOs: 31,556,000 × 3.58 = 112.97 million dollars. The ZCO is CSO + HQICC = 32,597 MW. 112.97 million / 32,597,000 kW = 3.466 dollars. So load pays a unit rate below the CCP. Reconfiguration and other adjustments are left out of this calculation."
---

NYISO and ISO-NE run the two centralized capacity markets in the US Northeast. Both set price from a sloped demand curve, but they build different curves. **ICAP** (Installed Capacity) is also the name of NYISO's capacity market. Every month, NYISO sets a spot price in four zones, each from a single straight line. The 2025/26 New York City average was \$10.98/kW-month, or \$360.99/MW-day. ISO-NE is changing regimes. On 2026-03-30, FERC accepted an auction held about a month ahead in place of the **Forward Capacity Market** (FCM). The last forward auction, **FCA 18**, cleared at \$3.58/kW-month for 2027/28, which comes to \$1.356 billion a year. The first new auction is in May 2028. The second half of the rule, seasonal pricing, is still a proposal. This lesson works both calculations down to the numbers.

## How it works

### NYISO: the same line every month

1. **Calendar.** The **Capability Year** starts in May and ends in April. It has two **Capability Periods**, summer and winter.
2. **Four price zones.** **NYCA** (New York Control Area, the whole state), the **G-J Locality**, **New York City** and **Long Island**.
3. **Three auctions.** A six-month **strip**, a monthly forward auction, and the **ICAP Spot Market Auction**. The demand curve applies only in the spot auction. **LSEs** (Load Serving Entities, the companies that serve load) must take part in the spot auction. In it, NYISO buys along the curve (MST §5.14.1.1).
4. **Annual requirement.** Each year the New York State Reliability Council sets the **IRM** (Installed Reserve Margin). For 2026/27 the IRM is 24.5%, against a base case of 25.6%. NYISO sets an **LCR** (Locational Capacity Requirement) for each Locality. The 2026/27 LCRs: NYC 86.4% with the Champlain Hudson line or 82.6% without it, Long Island 110.3%, G-J 82.5%. NYC was 78.5% in 2025/26.
5. **The line.** The tariff gives two points: the **reference point** price at 100% of the requirement, and the **zero crossing**, where the price reaches zero. Together they define "a line segment with a negative slope". A cap sits on top: 1.5 times the monthly cost of a new peaker.
6. **Unit translation.** The curve is written in ICAP, but the product sold is **UCAP** (Unforced Capacity). UCAP is the resource's accredited MW. The translation uses the peaker's derating factor.
7. **Accreditation.** A **CAF** (Capacity Accreditation Factor) is a resource class's "the marginal reliability contribution". In 2025/26, 2-hour storage in NYC got 65% and 4-hour storage got 79%. In 2026/27, gas and oil units in zones F to K choose a firm or non-firm class. The non-firm CAFs: Rest of State and GHI 55%, NYC 59%, Long Island 95%.
8. **Nested zones.** A Locality's price cannot fall below the price of the zone that contains it.

Two recent changes matter. With the May 2025 reset, the reference technology moved from a gas turbine to a **2-hour battery**. That is how the four-year review cycle works (§5.14.1.2.2). The monitor objects: it says the battery's CAF "is expected to fall dramatically" as storage spreads. The battery's UCAP Net CONE is within 1% of a dual-fuel CT in NYC, but 43% lower in Rest of State and 30% lower on Long Island. In August 2026, ER26-2959 added a curve specific to Winter 2026/27 in §5.14.1.2.1. From 2027/28, the winter zero crossing and the prescribed level of excess will be updated every year. Separately, Winter Reliability Capacity Enhancements (ER26-1431) targets 2027/28.

### ISO-NE: from a forward auction to a prompt auction

**The old design, FCM.** ISO-NE ran eighteen annual descending-clock auctions, each held about three years and four months before delivery. The last one, FCA 18, was held in February 2024 for 2027/28. There will be no FCA 19. A winning resource receives a **CSO** (Capacity Supply Obligation) and collects CSO × **CCP** (Capacity Clearing Price) every month.

**The new design, CAR-PD.** CAR (Capacity Auction Reforms) comes in two phases. The first, CAR-PD, was accepted in 194 FERC ¶ 61,249 on 2026-03-30 and took effect on 2026-03-31.

- An **Annual Capacity Auction** (ACA) is held "approximately one month before" the Capacity Commitment Period.
- A sealed-bid auction replaces the descending clock.
- The annual reconfiguration auctions end.
- Every participant must be in commercial operation before the auction. This targets the "phantom entry" problem.
- The distinction between new and existing resources goes away.
- All commercial resources with **CNRIS** (Capacity Network Resource Interconnection Service, the interconnection service needed for capacity) must offer.
- Instead of a retirement de-list bid, a resource gives a Deactivation Notification one year before the ACA.

What stays the same: the **ICR** (Installed Capacity Requirement), sloped curves based on **MRI** (Marginal Reliability Impact), CONE and Net CONE, and the **Pay-for-Performance** rules. Qualification runs from February to April, the ACA is held in early May, and delivery starts on June 1. The first ACA is in May 2028, for 2028/29.

**The proposal phase, CAR-SA.** This part is not in effect. It proposes two seasonal auctions a year and accreditation by marginal reliability contribution. A separate winter gas capacity demand curve limits how much non-firm gas is bought. Firm fuel means primary firm transportation, or LNG for 16 hours a day over 15 days, which is 240 hours. ISO-NE's 2026-09-08 presentation expected committee votes in November 2026, then a FERC filing, and an effective date in Q2 2027. As of 2026-10-29 ISO-NE was still changing the proposal, and it agreed to lengthen the transition. The outcome of the votes was not known on 2026-11-01.

**The performance side.** CSO revenue is not guaranteed. In scarcity intervals, a resource receives or pays money under Pay-for-Performance. The full calculation is in the lesson "Scarcity performance: PAI and Pay-for-Performance". Here we only fix the rate: \$3,500/MWh since 2026-09-01.

## Calculation

### 1. NYISO: the requirement and the curve

::: formul
$$REQ=(1+IRM)\times L^{peak},\qquad s=\frac{ICAP}{REQ}$$

$$P^{ICAP}(s)=\min\left[P_{max},\;\max\left(0,\;P_{100}\times\frac{Z-s}{Z-1}\right)\right]$$

$$P_{max}=1.5\times C^{peaker}_{month},\qquad P^{UCAP}=\frac{P^{ICAP}}{1-d_{peaker}}$$

$$P_{100}=NetCONE\times\frac{Z-1}{Z-1-LOE}$$

$$P_{nested}\ge P_{parent}$$

$$\frac{dP^{ICAP}}{ds}=-\frac{P_{100}}{Z-1},\qquad s^{*}=Z-(Z-1)\times\frac{P_{max}}{P_{100}}$$

$$MW^{CAF}=MW\times CAF,\qquad Pay_{month}=UCAP^{sold}\times 1000\times P^{UCAP}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $REQ$ | ICAP requirement | MW ICAP | The note's notation; NYSRC for the IRM |
| $IRM$ | Installed Reserve Margin, set each year | ratio | NYSRC; SOM Appendix VI |
| $L^{peak}$ | Peak load forecast | MW | NYISO forecast; ICAP Manual not read |
| $s$ | Supply as a share of the requirement | ratio | MST §5.14.1.2, the note's notation |
| $P_{100}$ | Reference point, the price at $s=1$ | \$/kW-month ICAP | MST §5.14.1.2, §5.14.1.2.1 |
| $Z$ | Zero crossing point, the $s$ where the price is zero | ratio | Same |
| $P_{max}$ | The curve's cap | \$/kW-month ICAP | Same |
| $C^{peaker}_{month}$ | Monthly localized levelized cost of a new peaker | \$/kW-month | MST §5.14.1.2 |
| $d_{peaker}$ | The peaker's derating factor | ratio | MST §5.14.1.2; values not read |
| $P^{UCAP}$ | Unit price the seller receives | \$/kW-month UCAP | MST §5.14.1.2 |
| $LOE$ | Prescribed level of excess, the surplus at which the curve equals Net CONE | ratio | SOM Appendix VI; value not read |
| $NetCONE$ | What the reference resource needs to earn from capacity | \$/kW-month ICAP | SOM Appendix VI |
| $P_{nested}$, $P_{parent}$ | Price of the inner zone and of the zone that contains it | \$/kW-month | SOM Appendix VI |
| $s^{*}$ | Supply share below which the cap binds | ratio | Algebra of the line |
| $CAF$ | Capacity Accreditation Factor | ratio | MST definitions; SOM |
| $UCAP^{sold}$ | UCAP sold. An outage adjustment is applied after the CAF | MW UCAP | MST §5.11.5; adjustment formula in the ICAP Manual, not read |

The $P_{100}$ formula is not written in the tariff. It is algebra from the monitor's two-point description: if the line equals Net CONE at $s=1+LOE$, $P_{100}$ has to be this. A Locality's UCAP requirement is its ICAP requirement times the ratio of qualified UCAP to ICAP of its resources (§5.11.5).

The tariff's curve points are below. The last two columns are this lesson's calculation. The Summer 2026 values were posted on NYISO's site by 2025-11-30. They are not in the tariff and not in these notes.

| Curve | Period | Cap | At 100% | Zero | $s^{*}$ | Slope, \$ per point |
|---|---|---:|---:|---:|---:|---:|
| NYCA | Summer 2025/26 | 21.69 | 5.72 | 112% | 66.5% | 0.477 |
| NYCA | Winter 2025/26 | 16.39 | 4.33 | 112% | 66.6% | 0.361 |
| NYCA | Winter 2026/27 | 14.16 | 4.13 | 112% | 70.9% | 0.344 |
| G-J | Summer 2025/26 | 23.25 | 6.15 | 115% | 58.3% | 0.410 |
| G-J | Winter 2025/26 | 19.99 | 5.29 | 115% | 58.3% | 0.353 |
| G-J | Winter 2026/27 | 13.23 | 3.69 | 115% | 61.2% | 0.246 |
| NYC | Summer 2025/26 | 41.30 | 17.37 | 118% | 75.2% | 0.965 |
| NYC | Winter 2025/26 | 34.83 | 14.64 | 118% | 75.2% | 0.813 |
| NYC | Winter 2026/27 | 21.10 | 10.18 | 118% | 80.7% | 0.566 |
| Long Island | Summer 2025/26 | 28.16 | 6.80 | 118% | 43.5% | 0.378 |
| Long Island | Winter 2025/26 | 36.37 | 8.78 | 118% | 43.4% | 0.488 |
| Long Island | Winter 2026/27 | 30.82 | 8.36 | 118% | 51.6% | 0.464 |

In Winter 2026/27, the reference point fell from the previous winter by 30.2% in G-J, 30.5% in NYC, 4.6% in NYCA and 4.8% on Long Island. The notes do not give a reason for the drop.

### 2. ISO-NE: the FCM demand curve and the money flow

::: formul
$$NICR=ICR-HQICC$$

$$P(q)=NetCONE\times\frac{MRI(q)}{MRI(NICR)}$$

$$Pay^{base}_{month}=CSO\times CCP$$

$$ZoneFCACosts_z=TotalFCACosts\times\frac{ZCO_z\times CCP_z}{\sum_k ZCO_k\times CCP_k}$$

$$Charge_{LSE,z}=CLO_{LSE,z}\times\frac{ZoneFCACosts_z}{ZCO_z}$$

$$ZCO_z=\left(\sum CSO+HQICC\right)\times\frac{\text{LSE coincident contributions in }z}{\text{system peak contributions}}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $ICR$ | Installed Capacity Requirement, the one-day-in-ten-years target | MW | FERC 194 ¶ 61,249; FCM page |
| $HQICC$ | Hydro-Québec Interconnection Capability Credits | MW | MR1 III.13.7.5 |
| $NICR$ | Net Installed Capacity Requirement | MW | FCM page |
| $MRI(q)$ | Reliability contribution of the next MW at $q$ MW | Enters only as a ratio | The note's shorthand |
| $CONE$ | Cost of new entry | \$/kW-month | FCM page |
| $NetCONE$ | CONE net of energy revenues | \$/kW-month | FCM page |
| $CSO$ | Capacity Supply Obligation | kW | MR1 III.13.7.1 |
| $CCP$ | Capacity Clearing Price | \$/kW-month | MR1 III.13.7.1 |
| $TotalFCACosts$ | Sum of CSO × CCP | \$ per month | MR1 III.13.7.5.1.1 |
| $ZCO_z$ | Zonal Capacity Obligation | kW | MR1 III.13.7.5.1.1.1 |
| $CLO_{LSE,z}$ | The LSE's Capacity Load Obligation | kW | MR1 III.13.7.5.2 |
| $Charge_{LSE,z}$ | Monthly charge. For daily settlement it is divided by the days in the month | \$ per month | MR1 III.13.7.5.2 |

For periods starting on or after 2022-06-01, peak contributions come from the calendar year before the period. The $P(q)$ line is shorthand for the design. The notes checked only III.13.7 word for word, not the curve section of III.13.

### 3. ISO-NE: CAR-SA seasonal rates (proposal)

::: formul
$$NetCONE\times12\times QC=SPR_s\times6\times MRIC_s+SPR_w\times6\times MRIC_w$$

$$\frac{SPR_s}{MRI_s(NICR_s)}=\frac{SPR_w}{MRI_w(NICR_w)}$$

$$SPR_s=\frac{2\times NetCONE\times QC\times MRI_s}{MRIC_s\,MRI_s+MRIC_w\,MRI_w}$$

$$SPR_w=\frac{2\times NetCONE\times QC\times MRI_w}{MRIC_s\,MRI_s+MRIC_w\,MRI_w}$$

$$MRIC_r=rMRI_r\times MCap_r$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $SPR_s$, $SPR_w$ | Seasonal Payment Rate, summer and winter | \$/MRIC-kW-month | ISO-NE memo, equations 1 to 4 |
| $QC$ | Qualified Capacity of the reference resource | MW | Same |
| $MRIC_s$, $MRIC_w$ | MRI capacity of the reference resource | MW | Same |
| $MRI_s$, $MRI_w$ | Seasonal MRI at $NICR$ | Enters only as a ratio | Same |
| $rMRI_r$ | The resource's EUE reduction relative to perfect capacity | ratio | CAR-SA presentation |
| $MCap_r$ | Maximum capability | MW | CAR-SA presentation |

The first equation fixes the reference resource's annual revenue. The second ties both seasonal curves to the same value per unit of reliability. Solve them together and the $SPR$ formulas follow. Each season's curve is then anchored to its own $SPR$ instead of Net CONE.

The transition in the 2026-09-08 presentation was: 2028/29 at 2/3 QC and 1/3 MRIC, 2029/30 at 1/3 and 2/3, and 2030/31 at full MRIC. On 2026-10-29 ISO-NE accepted a longer, three-year transition. The new shares are not in the notes, so read these as the earlier version.

### 4. How the two markets differ

| Topic | NYISO, 2026-11-01 | ISO-NE, 2026-11-01 |
|---|---|---|
| How often price is set | Every month, spot | Once a year. Two seasons a year under CAR-SA (proposal) |
| Lead time to the auction | The delivery month | FCA 18: about three years and four months. ACA: about one month |
| Curve unit | ICAP, then translated to UCAP | QC and CSO. MRIC under CAR-SA (proposal) |
| Curve shape | A single straight line | A sloped curve derived from MRI |
| Anchor | Net CONE, through $P_{100}$ | Net CONE at $MRI(NICR)$ |
| Reference technology | 2-hour battery, since May 2025 | Not in the notes |
| Cap | 1.5 × monthly peaker cost | FCA 18 Starting Price \$14.525 |
| Firm fuel | Firm and non-firm CAFs, 2026/27 | Winter gas capacity demand curve (proposal) |

PJM and MISO fix the quantity once a year and write their curves in UCAP. Of these four markets, NYISO is the only one that sets a price every month.

## Example

::: ornek
**What is real here and what is not.** The NYISO curve points, the IRM and the FCA 18 results are real. The peak forecast is real but comes from a secondary source. The NYISO supply shares, $d_{peaker}$, Net CONE and LOE, and ISO-NE's MRI and MRIC values are **illustrative**. The calculation was run in Python.

**A. NYISO, NYCA, Winter 2026/27 curve**

**Step 1, the requirement.** Peak 31,578 MW, IRM 24.5%.
31,578 × 1.245 = **39,314.6 MW ICAP**. One point of the requirement is 393.1 MW.

**Step 2, supply.** Let $s$ = 1.058. This is the 2025/26 NYCA summer margin.
1.058 × 39,314.6 = 41,594.9 MW, a surplus of 2,280.2 MW.

**Step 3, the ICAP price.** $P_{100}$ = 4.13, $Z$ = 1.12, cap 14.16.
4.13 × (1.12 − 1.058) / 0.12 = **\$2.134/kW-month ICAP**. The cap does not bind.
The same supply would give \$2.237 on the Winter 2025/26 curve and \$2.955 on the Summer 2025/26 curve.

**Step 4, the slope.** 4.13 / 12 = \$0.344 per point. 100 MW of extra supply: 0.344 / 3.931 = a \$0.088 drop. With 200 MW of extra supply the price is \$1.959.

| $s$ | 0.70 | 0.90 | 1.00 | 1.03 | 1.058 | 1.09 | 1.12 | 1.15 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| \$/kW-month ICAP | 14.160 | 7.572 | 4.130 | 3.097 | 2.134 | 1.032 | 0 | 0 |

**Step 5, the cap.** 14.16 / 1.5 = \$9.44, the monthly peaker cost. The cap binds below $s^{*}$ = 1.12 − 0.12 × 14.16 / 4.13 = 70.9%, that is, below 27,857 MW.

**Step 6, the UCAP translation.** Illustrative $d_{peaker}$ = 0.35.
2.134 / 0.65 = **\$3.283/kW-month UCAP**, or \$107.93/MW-day. 100 MW of UCAP receives \$328,282 a month.
Check: a 100 MW ICAP peaker with this derating sells 65 MW of UCAP. 65,000 × 3.28282 = \$213,383. That is the same as 100,000 × 2.13383. The translation does not change the peaker's revenue.

**Step 7, the reference point from Net CONE.** Illustrative Net CONE \$3.90, LOE 0.015.
3.90 × 0.12 / (0.12 − 0.015) = **\$4.457**. Check: on this curve the price at $s$ = 1.015 is exactly \$3.90. The reference point is above Net CONE.

**B. NYISO, NYC and nested zones**

**Step 8, the NYC price.** $s$ = 1.057, Winter 2026/27 points 10.18 and 118%.
10.18 × (1.18 − 1.057) / 0.18 = **\$6.956 ICAP**. With the same illustrative $d$, 6.956 / 0.65 = \$10.702 UCAP.

**Step 9, what accreditation does to revenue.** 200 MW of non-firm gas in NYC, CAF 59%: 200 × 0.59 = 118 MW. Before the outage adjustment, that is 118,000 × 10.70205 = **\$1,262,842** a month. With a CAF of 1.0 it would be \$2,140,410. At the same price, with 2025/26 CAFs, 100 MW of 2-hour storage would receive \$695,633 on 65 MW, and 4-hour storage \$845,462 on 79 MW. The monitor says the non-firm CAFs will cut payments in NYC by 42% and could lead to inefficient retirements.

**Step 10, nesting.** If G-J supply is at $s$ = 1.164, its own line is past zero: the price is \$0. But G-J sits inside NYCA, so it gets NYCA's \$2.134. Real data shows the same:

| 2025/26 | Summer UCAP margin | Average spot, \$/kW-month | \$/MW-day |
|---|---:|---:|---:|
| NYCA | 5.8% | 4.28 | 140.71 |
| G-J | 16.4% | 4.28 | 140.71 |
| NYC | 5.7% | 10.98 | 360.99 |
| Long Island | 11.7% | 4.28 | 140.71 |

Conversion: 4.28 × 12,000 / 365 = 140.71.

**C. ISO-NE, FCA 18, 2027/28 (real data)**

**Step 11, parameters.** ICR 31,591 MW, HQICC 1,041 MW.
31,591 − 1,041 = **30,550 MW NICR**, the same as published. Net CONE \$9.078, CONE \$14.220, Starting Price \$14.525, Dynamic De-List Bid Threshold \$3.840. Starting Price / Net CONE = 1.600.

**Step 12, where the result sits on the curve.** 31,556 MW at \$3.580.
31,556 / 30,550 = 103.3%, or 1,006 MW above NICR. 3.580 / 9.078 = **39.4%**. Invert the $P(q)$ formula and 1,006 MW of surplus capacity has pushed the last MW's MRI down to 39.4% of its value at NICR. This is our reading, not a published MRI value.

**Step 13, the money.** 31,556,000 kW × 3.58 = **\$112.97 million a month**, or **\$1.356 billion** a year. 3.58 × 12,000 / 365 = \$117.70/MW-day. 100 MW of CSO receives \$358,000 a month.
Price history: FCA 8 \$15.000 new and \$7.025 existing, FCA 10 \$7.030, FCA 16 \$2.591 (Rest of Pool), FCA 17 \$2.590, FCA 18 \$3.580.

**Step 14, the load charge (single zone).** $ZCO$ = 31,556 + 1,041 = 32,597 MW.
112,970,480 / 32,597,000 = **\$3.466/kW-month**. A 1,000 MW CLO pays \$3.466 million a month. The figure is below \$3.58 because HQICC enters the divisor, not the cost. Reconfiguration and other adjustments are left out.

**Step 15, performance risk (illustrative).** 100 MW CSO, Balancing Ratio 0.80, output 60 MW. The score is 60 − 80 = −20 MW, which over 5 minutes is −1.667 MWh. At \$3,500 that is −\$5,833. The 5/60 conversion is the notes' reading; the rule text does not print it. The monthly loss limit is Starting Price × CSO: 100,000 × 14.525 = \$1,452,500. That is more than four times the \$358,000 base revenue.

**D. ISO-NE, the CAR-SA proposal (real Net CONE, illustrative MRI)**

**Step 16, the rates.** Net CONE \$9.078, QC 300 MW, $MRIC_s$ 270, $MRIC_w$ 200 MW, $MRI_s$ 2.4e-4, $MRI_w$ 3.6e-4.
Denominator: 270 × 2.4e-4 + 200 × 3.6e-4 = 0.1368.
$SPR_s$ = 2 × 9.078 × 300 × 2.4e-4 / 0.1368 = **\$9.556/MRIC-kW-month**.
$SPR_w$ = 2 × 9.078 × 300 × 3.6e-4 / 0.1368 = **\$14.334/MRIC-kW-month**.

**Step 17, check.** 9.556 × 6 × 270 + 14.334 × 6 × 200 = 32,680.8. That equals 9.078 × 12 × 300, or \$32.68 million a year. $SPR_s/SPR_w$ = 0.667 = 2.4 / 3.6. Solving the two equations as a linear system gives the same pair. Winter carries 52.6% of the revenue and summer 47.4%.

**Step 18, a seasonal resource.** An illustrative solar resource: $MRIC$ of 60 MW in summer and 10 MW in winter.
Summer 9.556 × 6 × 60 = \$3.440 million, winter 14.334 × 6 × 10 = \$0.860 million, total **\$4.300 million**. Without the seasonal split, the same budget gives a flat rate of 32,680.8 / (6 × 470) = \$11.589, and the resource would receive \$4.867 million. The difference, −\$0.567 million, is the price of its low winter contribution.

**Step 19, the transition (as of 2026-09-08).** MW of the reference resource:

| Period | Summer | Winter |
|---|---:|---:|
| 2028/29, 2/3 QC + 1/3 MRIC | 290.0 | 266.7 |
| 2029/30, 1/3 QC + 2/3 MRIC | 280.0 | 233.3 |
| 2030/31, full MRIC | 270.0 | 200.0 |
:::

::: dikkat
**$P_{100}$ is not Net CONE.** The line reaches Net CONE above the requirement, at $s=1+LOE$. That is why the reference point is higher than Net CONE. In the example, a Net CONE of \$3.90 gives a reference point of \$4.457.

**You cannot back a curve out of an annual average.** Plug NYCA's \$4.28 and its 5.8% margin into the line formula in reverse and you get \$8.28, and \$16.07 for NYC. The notes made this mistake in their first pass and withdrew it. The tariff's actual points are 5.72 and 4.33 for NYCA and 17.37 and 14.64 for NYC. The reasons: the seasons use different curves, the UCAP translation includes $d_{peaker}$, and nesting pulls some zones off their own lines.

**A monthly price is not a seasonal value signal.** Every month uses the same annual requirement. The monitor describes monthly prices as "more akin to installment payments towards meeting an annual (summer-driven) requirement". Prices can still swing a lot within the year. According to secondary sources, NYC spot set records at about \$32.6 in May 2026 and \$32.5 in June, then fell to about \$12.4 in July. That month the rest of the state was about \$4.14. Champlain Hudson had entered commercial operation on May 13 and was able to offer capacity for the first time in July. The Q1 2026 spot average was \$6.25 in NYC and \$3.37 elsewhere. These figures are not from NYISO's own reports.

**\$/kW-month does not measure the same product.** Each market sells its own accredited MW. A NYISO kW, an FCA kW and a CAR-SA MRIC-kW are different things. With a CAF of 59%, a 200 MW plant is paid on 118 MW.

**$SPR$ is not guaranteed revenue.** $SPR$ is the curve's anchor. The clearing price depends on supply. FCA 18 cleared at 39.4% of Net CONE. And CAR-SA is still a proposal.

**ISO-NE's performance rate.** On 2026-11-01 the FCM parameters page still showed 9,337 for CCP 2026-27. Market Rule 1 III.13.7.2.5 says "Thereafter ... \$3500/MWh", and 196 FERC ¶ 61,172 accepted that cut effective 2026-09-01. The rule beats the web page. Events between 2025-06-01 and 2026-08-31 are paid at \$9,337.

**There is no "FCA 19".** The first auction for 2028/29 is the ACA. Annual reconfiguration is ending too, so old calendar templates will mislead you.

**The choice of reference technology moves money.** The battery reference is close to a dual-fuel CT in NYC, but its UCAP Net CONE is 43% lower in Rest of State. That is why the monitor says the Rest of State curve does not reflect real entry costs. It also argues that four-zone pricing overpays export-constrained areas.
:::

## Where to find it in the data

::: veri
**NYISO, monthly ICAP results.** System: NYISO's ICAP pages. The gridstatus client pulls the monthly reports from `nyiso.com/documents/20142/{year_code}` folders; the 2026 code is 56195933. `icap.nyiso.com` points to `icap.prod.nysdi.com`, which refused the connection when these notes were written. So the column names were not verified.

**NYISO, curve points.** The table in MST §5.14.1.2 and §5.14.1.2.1. The Summer 2026 values are only on NYISO's ICAP pages.

**NYISO, average price and margin.** Potomac State of the Market Report, Table 9 and Appendix VI. Spot averages in the quarterly reports.

**NYISO, IRM and LCR.** The NYSRC Historic IRMs and LCRs table.

**ISO-NE, FCA results.** [Key Stats, Markets](https://www.iso-ne.com/about/key-stats/markets): a table of all 18 auctions, with cleared MW and \$/kW-month. For parameters, the [FCM page](https://www.iso-ne.com/markets-operations/markets/forward-capacity-market).

**ISO-NE, ISO Express.** `fca_obligations.xlsx` and `fca_parameters_final_table.xlsx` are the CSO and parameter tables. Both file names appear in the notes, but could not be verified through a direct link from the pages.

**ISO-NE, masked offers.** `/transform/csv/hbfcmara?cp=2026&ara=ARA1` is for annual reconfiguration and `/transform/csv/hbfcmmra?month=202607` for monthly reconfiguration. Columns: Masked Resource ID, Masked Lead Participant ID, Masked Capacity Zone ID, Bid Offer Type and 5 MW-price segments.

**ISO-NE, performance.** `/transform/csv/performancescore?type=final&month=` gives scores, and `/transform/csv/cscr?start=` gives scarcity events. No event row came back for 2026-10-29, and no score row for 2026-09.
:::
