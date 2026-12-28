---
id: sanal-islemler
track: ftr
title: "Virtual bids: INC, DEC and UTC"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: [sanal-teklif]
source_metadata_lang: tr
sources:
  - title: "Monitoring Analytics, PJM Q2 2026 State of the Market Report, Section 3"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf"
    section: "s. 245-246 (INC, DEC, UTC kârı ve uplift), Tablolar 3-31, 3-46, 3-47, 3-49, PDF s. 44, 47-51, 70, 73, 75-76"
    date: "2026"
  - title: "Monitoring Analytics, PJM Q2 2026 State of the Market Report, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf"
    section: "Tablo 4-13 (PDF s. 16), Tablo 4-14 (PDF s. 17)"
    date: "2026"
  - title: "Monitoring Analytics, PJM Q3 2026 State of the Market Report, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec4.pdf"
    section: "s. 340, Tablo 4-15 (ocak-eylül oranları), Tablo 4-16"
    date: "2026"
  - title: "Monitoring Analytics, PJM Q2 2026 State of the Market Report, Section 1"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf"
    section: "PDF s. 36 (UTC, INC ve DEC kısıtlama önerileri), PDF s. 37-38 (2026-05-26 UTC kârı)"
    date: "2026"
  - title: "Monitoring Analytics, PJM Q2 2026 State of the Market Report, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf"
    section: "PDF s. 79 (false arbitrage)"
    date: "2026"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§3.8, §5.3.1, §5.3.2.1-§5.3.2.5, §5.3.6, §8.2.1, §8.2.2, §9.2.2; Rev. 84 notu (EL14-37)"
    date: "2026-12-01"
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 138"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.3.2.2 (3,000 segment), §2.3.2.3 (UTC toplam LMP farkıyla temizlenir)"
    date: "2026-12-01"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf"
    section: "§1.10.1A(c-1), (c-2), (c-3), damga 2026-12-01, dosya ER26-3759-000"
    date: "2026-12-01"
  - title: "PJM Manual 29: Billing, Rev. 32"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf"
    section: "Operating Reserve (Day-ahead) ve (Balancing) fatura kalemleri"
    date: "2025-05-21"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "da_hrl_lmps, rt_hrl_lmps, rt_fivemin_hrl_lmps, hrl_da_incs_decs, day_inc_dec_utc, prelim_or_rates alanları; arşiv süreleri"
  - title: "MISO BPM-005 Market Settlements r29 ve MS-OP-029 r61"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "MS-OP-029 B.11, B.13, D.14, D.17 (s. 128-129, 287-307, 323); BPM-005 §2.8.3"
    date: "2026-11-11"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "Attachment B §4.1 (amaç fonksiyonu), §4.2.5.1 (day-ahead denge denklemi), s. 124-125"
    date: "2026-09-30"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.6.3, §2.7.3"
    date: "2026-09-18"
  - title: "SPP Integrated Marketplace Protocols 121"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§4.2.2.6, s. 142 (Virtual Energy Offer verilebilen Settlement Location'lar)"
    date: "2026-11-03"
  - title: "SPP Markets Public Data Guide and Samples v36"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "Virtual Clearing by MOA, DA-VC örnek dosyası"
    date: "2026-09-17"
  - title: "NYISO Market Services Tariff"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "Tanımlar, §4.5.1, §4.5.4, §6.3"
    date: "2025-10-31"
  - title: "ISO-NE Market Rule 1"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "Scheduling kuralları madde (k) Virtuals, III.3.2.1(a), (d), (f), (g), PDF s. 80, 120-126"
    date: "2026-11-01"
  - title: "Potomac Economics, 2025 State of the Market Report for MISO"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf"
    section: "Tablo 2, Tablo 3, s. 36-37, PDF s. 14, 62-63, öneri 2012-5"
    date: "2026-07"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "s. 54-55 (PTP Obligation, PDF s. 76-77), PDF s. 74, 160-162 (virtual AS), öneri 2020-4"
    date: "2026-06"
  - title: "Potomac Economics, ISO-NE 2025 External Market Monitor Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf"
    section: "s. 24, Tablo 2"
    date: "2026-06"
  - title: "SPP Market Monitoring Unit, 2025 Annual State of the Market Report"
    url: "https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf"
    section: "s. 79"
    date: "2026"
  - title: "Jha ve Wolak, Can Forward Commodity Markets Improve Spot Market Performance?, AEJ: Policy, 2023"
    url: "https://doi.org/10.1257/pol.20200234"
    section: "Özet, 15(2), s. 292-330 (yayıncı sayfasından)"
    date: "2023-05"
  - title: "ERCOT api-specs, pubapi-apim-api.json"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP3-909-ER, NP3-966-ER, NP4-194-CD (PTP Obligation teklif ve ödülleri)"
quiz:
  - q: "A 20 MW INC in the PJM East region. DA LMP is 40.00 dollars/MWh and the RT average over the 12 intervals is 36.50 dollars/MWh. The uplift rate is 3.121 dollars/MWh. There are no administrative fees. What is the net profit, in dollars?"
    choices: ["7.58", "70.00", "132.42"]
    answer: 0
    why: "An INC sells day-ahead and buys back in real time. Gross is 20 × (40.00 − 36.50) = 70.00 dollars. Uplift is 20 × 3.121 = 62.42 dollars. Net is 7.58 dollars. Uplift ate almost all of the 3.50 dollar spread. 132.42 is what you get if you count uplift as income instead of a cost."
  - q: "At the same node the DA LMP is 62.40 dollars/MWh. The uplift rate for both INCs and DECs is 3.121 dollars/MWh. Over what range of RT settlement prices does neither side make a net profit?"
    choices: ["Only at 62.40", "Between 59.28 and 65.52", "Between 55.09 and 62.40"]
    answer: 1
    why: "An INC wins only if the RT settlement price is below 62.40 − 3.121 = 59.28. A DEC wins only if it is above 62.40 + 3.121 = 65.52. The band in between is 6.24 dollars wide. Without uplift, the band would shrink to a single point."
  - q: "A 100 MW UTC is bid at 5 dollars/MWh. The day-ahead sink-minus-source spread comes out at 8 dollars/MWh. The real-time spread is 30 dollars/MWh. What is the profit, before uplift?"
    choices: ["0, because the transaction does not clear", "2,200 dollars", "2,500 dollars"]
    answer: 0
    why: "The bid is the highest DA spread the trader is willing to pay. 8 is above 5, so the transaction does not clear, no position is opened and the RT spread no longer matters. 2,200 dollars is what 100 × (30 − 8) would have earned had it cleared. 2,500 dollars comes from treating the bid as the price: a cleared transaction settles at the DA spread, not at the bid."
  - q: "Using first-half 2026 averages in PJM East, what is the uplift per MWh for a position linking the same two points?"
    choices: ["UTC 6.242, separate INC plus DEC 2.246", "3.121 for both", "UTC 2.246, separate INC plus DEC 6.242"]
    answer: 2
    why: "A UTC is counted like a DEC, at the sink only, but it does not pay the LOC and canceled resources rates: 0 + 1.288 + 0.958 = 2.246. A separate INC and a separate DEC each pay 3.121, for 6.242 in total. For the same price spread at 100 MW, the difference is 399.60 dollars."
  - q: "An LSE cleared 100 MW of day-ahead load and a 30 MW DEC in the same zone. Actual load over the hour is 125 MW. Under the withdrawal deviation formula, how many MWh go into the uplift base?"
    choices: ["5", "25", "30"]
    answer: 0
    why: "The formula nets within a location: |100 + 30 − 125| = 5 MWh. Without the DEC the deviation would be 25 MWh. A 30 MW DEC standing on its own is all deviation. The same DEC lowers the base when it sits next to under-scheduled load, and raises it when it stands alone."
---

A virtual bid is a day-ahead (DA) position with no generator or load behind it. PJM has three forms. An INC (increment offer) sells day-ahead and buys back in the real-time (RT) market. A DEC (decrement bid) buys day-ahead and sells back in real time. A UTC (up-to congestion transaction) sells at one point and buys the same MW at another. The payoff is the gap between the DA and RT prices. The subject matters for two reasons. First, virtual bids enter the same day-ahead clearing as physical bids and move the price. In MISO in 2025, virtual demand and virtual supply were each equal to 15.5% of load. Second, whether a trade makes money often depends less on the price spread than on uplift. In the first half of 2026, the daily rates an INC paid in PJM East averaged 3.121 dollars/MWh, more than many price spreads.

## How it works

### The position closes itself

US markets settle in two stages. MW cleared day-ahead are paid at the DA LMP. In real time, the difference between actual MW and DA MW is paid at the RT LMP. A virtual trade has zero actual MW, so the whole DA position shows up in real time as a deviation and closes out in the opposite direction. The trader delivers nothing and sends no closing order.

MISO puts it plainly: the real-time virtual volume is the day-ahead volume "multiplied by minus one". SPP's settlement formula does the same: the RT amount is the cleared DA quantity at the RT LMP, times −1.

The counterparty is not a person but the market itself. The hurdle a trade has to clear to make money is uplift plus administrative fees.

### How it clears day-ahead

Virtual bids enter the DA energy balance alongside physical bids. MISO's balance constraint carries explicit virtual supply and virtual demand terms. An INC behaves like a supply offer, a DEC like a demand bid. ISO-NE likewise counts a Decrement Bid as Day-Ahead Load Obligation and an Increment Offer as Day-Ahead Generation Obligation.

PJM's limits are these (Operating Agreement stamped 2026-12-01):

- INCs and DECs can be placed at hubs, at nodes where physical generation or load settles, at residual metered load (RML) points and at interfaces.
- The price limit is 2,000 dollars/MWh.
- PJM can cap a participant at 3,000 virtual segments.

Bids also pass a credit screen. That calculation is in the lesson "Collateral and forfeiture rules".

### Why prices converge

A trader who expects RT to settle below DA submits an INC. The extra supply pushes the DA price down. A trader who expects RT to settle above DA submits a DEC. The extra demand pushes the DA price up. Either way the spread narrows. This is why the MISO IMM (Independent Market Monitor) says profit understates the benefit of virtual trading: as prices converge, profit falls.

The evidence on that benefit is mixed. Jha and Wolak found that after financial trading began in California, DA prices tracked RT more closely. The MISO IMM classed 57% of 2025 transactions as efficiency-enhancing and reports a net convergent profit of 22.5 million dollars. The totals in the same table add up to 103.1 million dollars of "rent seeking" profit, meaning profit from unmodeled constraints or loss factors.

### UTC: a two-point position

A UTC combines a sale at the source and a purchase of the same MW at the sink in a single bid. Its price is not an LMP but the highest DA spread the trader will accept. The tariff limits it to "+/- \$50/MWh". Because the same MW is matched at both ends, there is no energy price risk. What remains is the congestion and loss spread.

UTCs have less room than they used to. A February 2018 FERC order limited them to hubs, RML points and interfaces, leaving 46 aggregates. UTCs have paid uplift since 2020-11-01, a compliance change under docket EL14-37 (M28 Rev. 84). In the first half of 2026, cleared UTC volume was 33.6 million MWh, 23.5% below the same period a year earlier.

### Why uplift lands on virtuals

Uplift is the make-whole money paid to a unit that ran on the ISO's instruction and could not recover its costs from the market. PJM calls it operating reserves, MISO RSG (Revenue Sufficiency Guarantee), ISO-NE NCPC (Net Commitment Period Compensation). A virtual trade deviates from the DA schedule by definition, so it joins the pool that is allocated on deviations.

The rate is calculated daily, after the fact. The trader does not know the cost when bidding.

### What changed in 2025 and 2026

- PJM deviation rates rose sharply in the first half of 2026. The figures are in Example 7.
- In the first half of 2026, UTC bid MW fell 18.0% and cleared MW fell 23.5%.
- 2026-05-26: 24.5 million dollars of UTC profit in a single day. Details are in the warning below.
- In ERCOT, virtual ancillary service trading began with RTC+B.
- PJM OA Schedule 1 §1.10 is stamped 2026-12-01 (docket ER26-3759-000). The limits above are read from that text. The filing itself was not read.

## Calculation

### INC and DEC

::: formul
$$\Pi^{INC}_h=q_h\left(LMP^{DA}_{n,h}-\overline{LMP}^{RT}_{n,h}\right)-q_h\,u^{INC}_h-f$$

$$\Pi^{DEC}_h=q_h\left(\overline{LMP}^{RT}_{n,h}-LMP^{DA}_{n,h}\right)-q_h\,u^{DEC}_h-f$$

$$\overline{LMP}^{RT}_{n,h}=\frac{1}{12}\sum_{i=1}^{12}LMP^{RT}_{n,i}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $\Pi_h$ | Net profit in hour $h$ | \$ | IMM Q2 2026 §3, p. 245 |
| $q_h$ | Cleared MW, positive. Because it is held for one hour, the same number is MWh | MW | M28 §3.8 |
| $LMP^{DA}_{n,h}$ | DA LMP at point $n$ | \$/MWh | M28 §3.8 |
| $LMP^{RT}_{n,i}$ | RT LMP in five-minute interval $i$ | \$/MWh | M28 §8.2.1 |
| $\overline{LMP}^{RT}_{n,h}$ | RT settlement price. PJM flat-profiles the hourly DA MW across the 12 intervals, so this is a simple mean | \$/MWh | M28 §3.8, §8.2.1 |
| $u_h$ | Uplift rate, below | \$/MWh | M28 §5.3, IMM Table 4-14 |
| $f$ | Administrative fees | \$ | Not covered here; the monitor's profit tables leave them out too |

All three LMP components (energy, congestion, losses) settle. An INC clears if its offer price is at or below the DA LMP. A DEC clears if its bid price is at or above the DA LMP. A cleared trade settles at the DA LMP, not at its bid or offer price.

PJM adds one twist. Since fast-start pricing began on 2021-09-01, virtuals clear on day-ahead **dispatch-run** prices but settle at **pricing-run** prices. The two are usually close. When they differ, a DEC can clear below the published DA LMP, or an INC above it.

### How MISO and SPP write it

These two markets write the same calculation with a signed volume. Load volume is positive and supply volume negative. A positive amount is a charge. The first line is MISO's DA charge type, the second SPP's RT charge type.

::: formul
$$\text{DA\_VIRT\_EN\_HR}=\sum\left(\text{DA\_VSCHD}\times\text{DA\_LMP\_EN}\right)$$

$$\text{RtVEnergy5minAmt}=\left(\text{RtLmp5minPrc}\times\sum_t\frac{\text{DaClrdVHrlyQty}}{12}\right)(-1)$$
:::

NYISO's text is written for the Load Zone. It sets the actual injection of a virtual sale to zero, and the customer pays the zone's Real-Time LBMP on the DA quantity (MST §4.5.1). A virtual purchase is paid the same way in reverse (§4.5.4).

### UTC

::: formul
$$\text{Clears if}\quad S^{DA}_h=LMP^{DA}_{k,h}-LMP^{DA}_{s,h}\le b_h,\qquad -50\le b_h\le 50$$

$$\Pi^{UTC}_h=q_h\left(S^{RT}_h-S^{DA}_h\right)-q_h\,u^{UTC}_h,\qquad S^{RT}_h=\overline{LMP}^{RT}_{k,h}-\overline{LMP}^{RT}_{s,h}$$

$$\Pi^{UTC}_h+q_h\,u^{UTC}_h=q_h\left(LMP^{DA}_{s,h}-\overline{LMP}^{RT}_{s,h}\right)+q_h\left(\overline{LMP}^{RT}_{k,h}-LMP^{DA}_{k,h}\right)$$

$$S_h=\left(C_{k,h}-C_{s,h}\right)+\left(L_{k,h}-L_{s,h}\right)$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $s$, $k$ | Source and sink | | OA Sch. 1 §1.10.1A(c-1) |
| $b_h$ | Highest spread bid | \$/MWh | Same, M11 §2.3.2.3 |
| $S^{DA}_h$, $S^{RT}_h$ | Total LMP spread, sink minus source | \$/MWh | M11 §2.3.2.3: "cleared based on the total LMP price difference" |
| $C$, $L$ | Congestion and loss price | \$/MWh | M28 §8.2.2, §9.2.2 |

The third line says a UTC is an INC at the source plus a DEC at the sink. The IMM also defines its profit as the net of the two legs. The last line shows why energy drops out: the system energy price is the same at both ends. The clearing inequality is the OA rule in symbols: PJM schedules a UTC only to the extent the spread is "within the maximum amount" the participant specified. A UTC can also clear in part.

### PJM uplift rate

Each rate is a pool divided by a volume. The participant pays its share.

::: formul
$$\text{DA OR charge}_p=C^{DA}\times\frac{D_p+DEC_p+UTC_p+X_p-DR_p}{\sum_j\left(D_j+DEC_j+UTC_j+X_j-DR_j\right)}$$

$$\text{BOR deviation charge}_{p,R}=C^{dev}_R\times\frac{\Delta_{p,R}}{\sum_j\Delta_{j,R}}$$

$$\Delta^{W}_{p,loc}=\sum_{i=1}^{12}\frac{\left\lvert D^{DA}+DEC+UTC^{sink}+X^{DA}-L^{RT}-X^{RT}-DR\right\rvert_i}{12}$$

$$\Delta^{I}_{p,loc}=\sum_{i=1}^{12}\frac{\left\lvert INC+M^{DA}-M^{RT}\right\rvert_i}{12}$$

$$u^{INC}=r^{RTO}_{dev}+r^{reg}_{dev}+r_{LOC}+r_{canc}$$

$$u^{DEC}=u^{INC}+r_{DA},\qquad u^{UTC}=r_{DA}+r^{RTO}_{dev}+r^{reg}_{dev}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $C^{DA}$ | Day-ahead operating reserve credits to recover | \$ | M28 §5.3.1 |
| $C^{dev}_R$ | Balancing credits charged to deviations in region $R$ (RTO, East, West) | \$ | M28 §5.3.2 |
| $D$, $DEC$, $UTC$, $X$, $DR$ | Cleared DA demand, DECs, UTC sinks, exports, DA load response | MWh | M28 §5.3.1 |
| $\Delta^{W}$, $\Delta^{I}$ | Withdrawal and injection deviation | MWh | M28 §5.3.2.4-5 |
| $L^{RT}$ | RT load net of losses | MWh | M28 §5.3.2.4-5 |
| $M$ | Imports | MWh | M28 §5.3.2.4-5 |
| $loc$ | Zone, hub or interface. Deviations net within a location. A hub or aggregate that sits inside a zone nets with that zone | | M28 §5.3.2.4-5 |
| $r_{dev}$ | RTO and regional deviation rate | \$/MWh | IMM Tables 4-13, 4-14 |
| $r_{LOC}$ | Lost opportunity cost rate | \$/MWh | Same |
| $r_{canc}$ | Canceled resources rate | \$/MWh | Same |
| $r_{DA}$ | Day-ahead operating reserve rate | \$/MWh | Same |

Three things follow from the formula.

1. A purely virtual trade has no RT term. For a 50 MW INC, $\Delta^{I}=50$ MWh. That is why uplift is written roughly as $q\times u$.
2. Physical deviation at the same location can net against the virtual trade. The actual charge can come in below $q\times u$.
3. The 5% and 5 MWh thresholds apply to generator deviation. The withdrawal and injection formulas have no such threshold.

A balancing credit is not always charged to deviations. PJM's Balancing Operating Reserve Cost Analysis (BORCA) looks at why the unit ran. A credit classed as reliability is charged to RT load plus exports, and virtual trades are not in that pool.

### How the markets differ

| Market | Product | Where | Settlement price | Source |
|---|---|---|---|---|
| PJM | INC, DEC, UTC | Hub, settled node, RML, interface. UTC only at hub, RML, interface | Mean of 12 five-minute LMPs | M28 §3.8, OA Sch. 1 §1.10.1A |
| MISO | Virtual Bid, Virtual Offer | CPNode. Netted by Asset Owner | Hourly RT Ex-Post LMP | MS-OP-029 r61 D.17, BPM-005 §2.8.3 |
| SPP | Virtual Energy Bid, Virtual Energy Offer | Any Settlement Location that takes bids; storage-as-transmission sites and the AC ends of the West DC Ties do not | 5-minute LMP, DA quantity divided by 12 | Protocols 121 §4.2.2.6, Settlements Guide 3.1 §2.6.3, §2.7.3 |
| NYISO | Virtual Load, Virtual Supply | "a load bus specified for Virtual Transactions". The settlement text is written for the Load Zone | Zone Real-Time LBMP | MST definitions, §4.5.1 |
| ISO-NE | Increment Offer, Decrement Bid | DA market only; a bid states amount, location and, if any, price | 5-minute RT LMP on the deviation from the DA position | Market Rule 1, item (k), III.3.2.1(a), (d), (g) |
| ERCOT | DAM PTP Obligation and "an energy-only, or virtual, bid or offer" | Settlement point | Bought at the DA spread, liquidated at the RT spread | ERCOT IMM, pp. 54-55 |
| CAISO | Convergence bid | Not verified: caiso.com refused this network | Not verified | None |

Spread products also vary by market. MISO has none. The MISO IMM still lists "Introduce a virtual spread product" as recommendation 2012-5. Traders instead submit paired supply and demand, which the IMM calls "matched". These trades avoid the RSG deviation charge, carry no energy price risk, and averaged 1,694 MW in 2025. In ERCOT the closest product is the PTP Obligation. According to the ERCOT IMM, it paid 10.9% more in real time than its DA cost in 2025. The IMM's open recommendation 2020-4 is to put a fee on PTP bids.

Uplift varies too. MISO charges DA RSG to demand, including cleared virtual demand, and allocates RT RSG through the `CMC_DIST` and `DDC_DIST` channels. The MISO IMM links high virtual volume to a more efficient RSG allocation, and says virtual supply earns more gross because of that allocation. ISO-NE's external monitor, by contrast, says the market over-allocates RT NCPC to virtual trades, which keeps volume low. The same report puts the 2025 rate at 0.63 dollars/MWh in ISO-NE, 0.16 in MISO and under 0.10 in NYISO. These figures are not measured the same way as the PJM rates below.

In ERCOT, RTC+B went live on 2025-12-05. Virtual ancillary service trading began on 2025-12-06.

## Example

Prices in this section are illustrative. The uplift rates are real: PJM, IMM Table 4-13, January to June averages. All calculations were run in code.

::: ornek
**1. INC, PJM East (illustrative prices).** 50 MW at a node. DA LMP 62.40 \$/MWh. The 12 RT LMPs: 58.2, 57.9, 55.0, 54.6, 53.1, 52.8, 54.9, 55.2, 55.6, 55.0, 54.5, 54.3.

1. RT settlement price: 661.10 / 12 = 55.0917 \$/MWh.
2. DA sale revenue: 50 × 62.40 = \$3,120.00. RT buyback: 50 × 55.0917 = \$2,754.58.
3. Gross: 50 × (62.40 − 55.0917) = \$365.42.
4. Uplift rate: 1.288 + 0.958 + 0.875 + 0.000 = 3.121 \$/MWh. Amount: 50 × 3.121 = \$156.05.
5. Net: 365.42 − 156.05 = **\$209.37**, before administrative fees.

Uplift took 42.7% of gross profit. The same trade in PJM West pays 2.197 \$/MWh and leaves **\$255.57** net.
:::

::: ornek
**2. A DEC at the same prices, and the dead band (illustrative prices).** The average $r_{DA}$ in the first half of 2026 was 0.000, so $u^{DEC}$ is also 3.121 \$/MWh.

1. DEC gross: 50 × (55.0917 − 62.40) = −\$365.42.
2. DEC net: −365.42 − 156.05 = **−\$521.47**.
3. INC break-even RT settlement price: 62.40 − 3.121 = 59.28 \$/MWh. DEC break-even: 62.40 + 3.121 = 65.52 \$/MWh.
4. The band where nobody wins: 3.121 + 3.121 = 6.24 \$/MWh.
:::

::: ornek
**3. Two legs, with 12 intervals (illustrative prices).** This example shows the sign of gross profit. The RT LMP series is 48, 47, 50, 62, 70, 75, 72, 66, 58, 52, 50, 49, averaging 58.25 \$/MWh. The hub sits four dollars lower, averaging 54.25 \$/MWh.

| Item | INC, node | DEC, hub |
|---|---:|---:|
| MW | 50 | 30 |
| DA LMP, \$/MWh | 50.00 | 44.00 |
| RT settlement price, \$/MWh | 58.25 | 54.25 |
| Gross, \$ | −412.50 | +307.50 |
| Uplift, 3.121 \$/MWh, \$ | −156.05 | −93.63 |
| Net, \$ | **−568.55** | **+213.87** |

Uplift deepened the loss and took 30.4% of the DEC's gross profit.

The same calculation with the MISO and SPP sign convention (a positive amount is a charge):

- INC, volume −50: DA amount −50 × 50.00 = −2,500.00. RT amount +2,912.50. Total **+412.50**, a \$412.50 charge.
- DEC, volume +30: DA amount 30 × 44.00 = +1,320.00. RT amount −1,627.50. Total **−307.50**, a \$307.50 credit.
:::

::: ornek
**4. The trade's own price impact (illustrative supply stack).** Example 1 took prices as fixed. For a large bid that assumption fails. Day-ahead demand is 1,050 MW. Supply: A 980 MW at 45.00 \$/MWh. B 50 MW at 55.00 \$/MWh. C 100 MW at 62.40 \$/MWh.

1. No INC: A takes 980 MW, B 50 MW, C 20 MW. DA LMP 62.40 \$/MWh.
2. A 50 MW INC offered at 50.00 \$/MWh: A takes 980 MW, the INC 50 MW, B 20 MW. C is left out. DA LMP **55.00 \$/MWh**.
3. If the RT settlement price stays at 55.0917, gross is 50 × (55.00 − 55.0917) = −\$4.58, and **−\$160.63** after uplift.

The INC closed the spread and wiped out its own profit. When you are not the only one who sees the spread, the same thing happens through the sum of many bids.
:::

::: ornek
**5. UTC, PJM (illustrative prices).** 100 MW, bid 20 \$/MWh. Sink in the East.

| | Energy | Source $C$ | Source $L$ | Source LMP | Sink $C$ | Sink $L$ | Sink LMP |
|---|---:|---:|---:|---:|---:|---:|---:|
| DA | 30.00 | 1.00 | 0.20 | 31.20 | 14.20 | 0.50 | 44.70 |
| RT | 29.00 | 0.90 | 0.20 | 30.10 | 21.30 | 0.60 | 50.90 |

1. DA spread: 44.70 − 31.20 = 13.50 \$/MWh. Below the bid of 20, so it clears. With a bid of 10 it would not have cleared, and profit would be zero.
2. RT spread: 50.90 − 30.10 = 20.80 \$/MWh.
3. Gross: 100 × (20.80 − 13.50) = \$730.00.
4. Check by legs: INC at the source 100 × (31.20 − 30.10) = \$110.00. DEC at the sink 100 × (50.90 − 44.70) = \$620.00. Total \$730.00.
5. Check by component: congestion 100 × (20.40 − 13.20) = \$720.00. Losses 100 × (0.40 − 0.30) = \$10.00. Energy is the same at both ends, so it drops out. Total \$730.00.
6. Uplift rate: 0.000 + 1.288 + 0.958 = 2.246 \$/MWh. Amount \$224.60.
7. Net: **\$505.40**.

Had you built the same position from a separate INC and DEC, the uplift rate would be 3.121 + 3.121 = 6.242 \$/MWh, an amount of \$624.20. Net would be **\$105.80**. The difference is \$399.60.
:::

::: ornek
**6. ERCOT PTP Obligation (illustrative prices).** 80 MW. DA: sink 38.00, source 24.50, spread 13.50 \$/MWh. RT: sink 96.00, source 21.00, spread 75.00 \$/MWh.

1. Cost: 80 × 13.50 = \$1,080.
2. RT value: 80 × 75.00 = \$6,000.
3. Profit: 80 × (75.00 − 13.50) = **\$4,920**. No bid or transaction fee is included in this figure.
:::

::: ornek
**7. Uplift rates (real rates, PJM).** January to June averages, \$/MWh, IMM Table 4-13:

| Rate | First half 2025 | First half 2026 |
|---|---:|---:|
| Day-ahead | 0.000 | 0.000 |
| RTO deviation | 0.545 | 1.288 |
| East deviation | 0.158 | 0.958 |
| West deviation | 0.018 | 0.034 |
| Lost opportunity cost | 0.114 | 0.875 |
| Canceled resources | 0.000 | 0.000 |

| Position | First half 2025 | First half 2026 |
|---|---:|---:|
| INC, East | 0.817 | **3.121** |
| INC, West | 0.677 | **2.197** |
| UTC, sink East | 0.703 | **2.246** |
| UTC, sink West | 0.563 | **1.322** |

In one year the East INC hurdle grew to 3.82 times its earlier level. The IMM ties the high reliability rate to Winter Storm Fern. How much of the deviation rate increase came from the same event was not separated out.
:::

::: ornek
**8. How a rate forms (a tiny market, illustrative).** In one day a unit was paid \$1,500 of balancing credits. Deviations: LSE-1 14 MWh, LSE-2 6 MWh, a virtual INC 6 MWh, a generator 4 MWh. Total 30 MWh.

1. Rate: 1,500 / 30 = 50.00 \$/MWh. The rate is large because the volume is small.
2. Shares: \$700, \$300, the INC \$300, the generator \$200.
3. If BORCA classes the same credit as reliability, it is charged to 358 MWh of load and exports: 4.19 \$/MWh. The INC's share drops from \$300 to zero.

The netting effect, with the same illustrative logic:

| Case | Calculation | Base, MWh |
|---|---|---:|
| INC alone, 50 MW | $\lvert 50\rvert$ | 50 |
| INC 50 MW, RT import of 20 MW at the same location | $\lvert 50+0-20\rvert$ | 30 |
| Load DA 100, RT 125, no DEC | $\lvert 100-125\rvert$ | 25 |
| Load DA 100, RT 125, DEC 30 | $\lvert 100+30-125\rvert$ | 5 |
| DEC alone, 30 MW | $\lvert 30\rvert$ | 30 |
:::

::: dikkat
**3.121 dollars is not a threshold; it is a historical average.** The figure is an average of rates that are set day by day, after the fact. It moves with the window: for January to September 2026 the same sum is 3.092 \$/MWh for an East INC and 2.152 for a West INC. Do not use an average as a bidding threshold without seeing the daily distribution; the Data Miner feed `prelim_or_rates` lists part of it by day. This lesson does not quote the table's minimum and maximum columns, because the RTO Deviation maximum printed there is lower than its own average. The Dispatch Differential LOC rate (average 0.002 \$/MWh) is left out on purpose: M28 §5.3.6 charges it to real-time load and exports, not to virtual trades.
:::

::: dikkat
**"A UTC is like a DEC for uplift" is incomplete.** The IMM writes that it treats a UTC like a DEC at the sink. But according to Table 4-14, a UTC does not pay the LOC and canceled resources rates. The rate is 2.246 \$/MWh, not 3.121. "A UTC pays only the congestion difference" is incomplete too. M28 §9.2.2 adds the loss difference. In Example 5, losses are worth \$10.00.
:::

::: dikkat
**Not every spread is a convergence opportunity.** When the DA and RT models differ, a trade can profit without bringing prices together. The PJM IMM calls this "false arbitrage". Between 2021-09-01 and 2026-06-30, fast-start pricing shifted cumulative virtual profit by −504.3 million dollars for INCs, +615.7 million for DECs and +22.1 million for UTCs. The PJM IMM recommends eliminating UTCs at nodes with few physical assets, and INCs, DECs and UTCs at nodes where model problems allow profit. This is a recommendation, not a rule in force. Profitable UTCs also come with a bill. On 2026-05-26, during a transmission outage in Data Center Alley, UTCs earned 24.5 million dollars in a single day. The IMM writes that this is paid by customers through higher prices or balancing congestion charges. A virtual trade held by a participant that also holds FTRs runs into a separate rule; see the lesson "Collateral and forfeiture rules".
:::

## Lab

Set the DA LMP to 56.60 dollars and see both sides lose once the spread falls inside the band. Then switch to last year's rates with the "PJM East, first half of 2025" preset and watch the band narrow. The "Spread within the band" preset sets up the first step for you.

{{lab:sanal-teklif}}

## Where to find it in the data

::: veri
| System | Report or feed | Field | Check |
|---|---|---|---|
| PJM, prices | Data Miner 2 `da_hrl_lmps`, `rt_fivemin_hrl_lmps`, `rt_hrl_lmps` | `total_lmp_da`, `congestion_price_da`, `marginal_loss_price_da` and their `_rt` versions, `pnode_id` | Needs an API key; not called. Field names are from PJM's API guide. Five-minute LMPs move to the archive after 186 days, the hourly feeds after 731 |
| PJM, bids | `hrl_da_incs_decs`, `day_inc_dec_utc` | Totals by price point, no identity. The second is daily virtual MWh | No open feed of cleared virtuals by node was found |
| PJM, uplift rates | Data Miner 2 `prelim_or_rates` | `operating_reserve_date`, `da_operating_reserve_rate`, `rto_bal_op_res_dev_rate`, `east_bal_op_res_dev_rate`, `west_bal_op_res_dev_rate` | Daily and preliminary. The field list has no LOC or canceled resources rate |
| PJM, uplift bill | Line items "Operating Reserve (Day-ahead) charges", "Operating Reserve (Balancing) charges" | Participant-specific | M29 Rev. 32 |
| PJM, statistics | IMM Tables 3-31, 3-46, 3-47, 3-49, 4-13, 4-14 | Volume, share of profitable trades, rates | Report read. In Table 4-13 the RTO Deviation maximum is below the average, so use only the averages |
| MISO | `YYYYMMDD_bids_cb.zip`, after 90 days | `Market Participant Code` (masked), `MW`, `LMP`, type D decrement, I increment | The 2026-09-01 file was opened. The letters fit the data: D rows clear when the bid is at or above the LMP, I rows when it is at or below |
| MISO | `YYYYMMDD_da_ex_rg.xlsx` | Cleared demand and supply, physical and virtual, hourly | The 2026-11-01 file was opened. The virtual columns repeat the system total in every region row |
| MISO | Settlement charge types | `DA_VIRT_EN`, `RT_VIRT_EN` | Participant data |
| SPP | `Markets/DA/VirtualClearingByMOA/`, `DA-VC-YYYYMMDDHHMM.csv` | `Cleared Virtual Bid` and `Cleared Virtual Offer` by hour and MOA (Member Operating Area) | From SPP's data guide and its sample file; the live portal did not answer. Settlement charge types: `DaVEnergyHrlyAmt`, `RtVEnergy5minAmt` |
| NYISO | Bid data, anonymous, three months late | Virtual Transaction bids | MST §6.3 |
| ERCOT | NP3-966-ER (60-day PTP Obligation bids and awards), NP3-909-ER (2-day bids), NP4-194-CD (results by settlement point) | Bids and awards | Report numbers from ERCOT's api-specs file |

**Build the PJM settlement price yourself.** Take `total_lmp_rt` from `rt_fivemin_hrl_lmps` for the 12 intervals, compute the simple mean, and subtract it from the same node's `total_lmp_da`. The result is gross INC profit per MWh.

**Scale.** Volume and average profit for 2025, MISO IMM Table 2:

| Market | Virtual demand, % of load | Average profit, \$/MWh | Virtual supply, % of load | Average profit, \$/MWh |
|---|---:|---:|---:|---:|
| MISO | 15.5 | −0.30 | 15.5 | 1.49 |
| NYISO | 6.1 | 3.39 | 7.7 | 1.25 |
| ISO-NE | 4.5 | −3.19 | 8.0 | 2.67 |
| SPP | 11.6 | 1.80 | 16.7 | 3.60 |
| PJM | 5.9 | 1.01 | 6.0 | 1.24 |

PJM, first half of 2026, per the IMM: 55.1% of 2,768,804 cleared INCs, 31.2% of 2,379,925 DECs and 42.1% of 3,344,926 UTCs were profitable, before administrative fees. Of the UTCs, 64.2% were profitable at the source, 33.3% at the sink and 9.4% at both ends. Profit was 58.1 million dollars on INCs, 26.7 million on DECs and 77.2 million on UTCs. Uplift paid was 29.8, 39.9 and 49.1 million dollars respectively. The profit figures are already after uplift, so do not subtract it again. The UTC line shows it: source leg 76.0 plus sink leg 50.2 minus uplift 49.1 gives 77.2 (rounded). In SPP, 2025 virtual profit was 261 million dollars gross and 123.3 million net. 52.8% of gross profit went to fees and uplift.

Financial participants account for 96.6% of cleared INC and DEC MWh in PJM (first half of 2026).
:::
