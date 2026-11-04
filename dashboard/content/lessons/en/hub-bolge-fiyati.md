---
id: hub-bolge-fiyati
track: fiyat
title: "Hub, zonal and hourly prices"
minutes: 25
status: taslak
as_of: 2026-11-01
updated: 2026-11-04
labs: []
source_metadata_lang: tr
sources:
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r26, yürürlük 2025-09-30"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§5.1.2 denklem 5-12 (hub), §5.1.3 denklem 5-13 (load zone), §9.1.5.1 (saatlik ortalama)"
  - title: "MISO MS-OP-029 Market Settlements, r59, yürürlük 2026-07-01"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "RT_ASSET_EN_HR ve RT_LMP_EN, PDF s. 190, 193; RES_LP_VOL ve RT_LMP_EN_INT"
  - title: "ISO-NE Market Rule 1, yürürlük 2026-11-01"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.5(b), III.2.7(a) ve (j), III.2.8, III.3.2.1.1"
  - title: "PJM Manual 28 Rev. 104, yürürlük 2026-03-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§1A.1, PDF s. 18 (yük saatlik MWh ile uzlaşır), §3 (aggregate tanımı)"
  - title: "PJM LMP Hub Definitions, güncelleme 2026-09-16"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-hub-definitions.xlsx"
    section: "12 hub, bara faktörleri"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "agg_definitions, bus_pnode_factor"
  - title: "SPP Integrated Marketplace Protocols 119"
    url: "https://www.spp.org/Documents/77252/Integrated%20Marketplace%20Protocols%20119%20-%20Active%20Version.zip"
    section: "4.5.3.1 (LMP ve BAA başına MEC), 4.5.4.1 (hub), 4.5.4.2 (load APNode)"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.7.1"
  - title: "NYISO Market Services Tariff, yayım 2026-10-29"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§17.1.5 (11 zone ve LBMP), §4.5.2 ve §4.5.3 (RTD aralığı)"
  - title: "SPP Markets+ Protocols, MPEC onayı 2025-01-31"
    url: "https://www.spp.org/Documents/73199/MarketsPlus%20Protocols%20-%20Combined%20-%20MPEC%20Approved%20as%20of%2020250131.pdf"
    section: "4.5.5.1"
  - title: "SPP Markets+ sayfası"
    url: "https://www.spp.org/western-services/marketsplus/"
    section: "Ekim 2027 başlangıç hedefi"
  - title: "BPA Day-Ahead Market Readiness Workshop, 2026-03-12"
    url: "https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/20260312-dam-readiness-workshop-presentation.pdf"
    section: "APNode tanımı, ikincil kaynak"
  - title: "BPA EIM 101 Workshop, 2018-09-13"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf"
    section: "s. 95-96, FMM ve RTD uzlaştırması, ikincil kaynak"
  - title: "FERC Order 825, 81 FR 42882, 2016-06-30"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf"
    section: "Uzlaştırma ve dispatch aralığının hizalanması"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT, 2026-06"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 27, 29, 30, 143, 165, 168"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP6-905-CD, NP6-788-CD, NP4-190-CD"
  - title: "ERCOT API release notes"
    url: "https://developer.ercot.com/applications/pubapi/relnotes/"
    section: "2025-R11, 2025-12-05, RTC+B üretime geçişi"
  - title: "ERCOT EWS, RT 15-Minute Price Adders"
    url: "https://developer.ercot.com/applications/ews/Market%20Information%20Messages/RT%2015-Minute%20Price%20Adders/"
    section: "RT15MinPriceAdders alanları"
  - title: "ERCOT API Known Limitations"
    url: "https://developer.ercot.com/applications/pubapi/known-limits/"
    section: "ABD dışından erişim kısıtı"
  - title: "ERCOT eğitim sunumu, 2024_09 Settlement Energy and PTP Obligations"
    url: "https://www.ercot.com/files/docs/2024/05/14/2024_09_Settlement_Energy_and_PTP_Obligations.pdf"
    section: "RTSPPEW terimi, arama özeti üzerinden ikincil kaynak"
  - title: "ISO-NE day-ahead LMP dosyası, 2026-11-02"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261102.csv"
    section: "2026-11-01'de okundu, .H.INTERNAL_HUB HE18"
  - title: "ISO-NE 5 dakikalık LMP dosyası, 2026-10-15 HE18"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/5min-rt-prelim/lmp_5min_20261015_17-18.csv"
    section: "2026-11-01'de okundu, prelim seri"
  - title: "ISO-NE saatlik gerçek zaman LMP dosyası, 2026-10-15"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/rt-lmp/lmp_rt_final_20261015.csv"
    section: "2026-11-01'de okundu, final seri"
  - title: "ISO-NE Vermont nodal yük ağırlıkları, 2026-09"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/nodalload/nodalloadweights_4003_202609.csv"
    section: "2026-11-01'de okundu, saatlik ve tam MW"
  - title: "MISO day-ahead ex-post LMP dosyası, 2026-11-01"
    url: "https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv"
    section: "2026-11-01'de okundu, başlık saatleri EST verir"
  - title: "gridstatus istemci kodu"
    url: "https://github.com/gridstatus/gridstatus"
    section: "pjm.py, nyiso.py, spp.py, caiso/caiso.py alan adları, ikincil kaynak"
quiz:
  - q: "Three nodes at an SPP hub have LMPs of 40, 38 and 25 $/MWh. The raw weights in the definition file are 5, 3 and 2. What is the hub price in $/MWh?"
    choices: ["34.33", "36.40", "364.00"]
    answer: 1
    why: "The raw weights sum to 10, not 1. First add up the products: 200 + 114 + 50 = 364. Then divide by the sum of the weights: 364 / 10 = 36.40. 364.00 skips the normalization. 34.33 is the simple average, which is right only at an equally weighted hub such as ISO-NE's. Without the weight file you cannot rebuild a hub price."
  - q: "A load draws 80 MW in the first 4 intervals of an hour and 130 MW in the next 8. The expensive intervals are the last 8. The simple average price for the hour is 86.1692 $/MWh. There is no day-ahead position. Does the load pay more in PJM or in NYISO?"
    choices: ["Both pay the same, because the hourly average is the same", "It pays more in PJM, because PJM uses 5-minute prices", "It pays $9,765.84 in PJM and $10,093.62 in NYISO"]
    answer: 2
    why: "PJM settles load on hourly MWh, and those MWh are spread flat across the 12 intervals. The result is hourly MWh times the simple average. NYISO settles load by RTD interval, so each interval's MW is multiplied by that interval's price. The $327.78 between them is the covariance of consumption and price."
  - q: "A MISO load zone has two buses with LMPs of 40 and 20 $/MWh. The weights, taken from load seven days earlier, are 0.5 and 0.5. Today the load splits 0.8 and 0.2. Which statement is right for a supplier buying 100 MWh at the zone?"
    choices: ["It pays $3,600, because the zone price uses today's load", "It pays 100 MWh times $40, because the zone has no weights", "It pays $3,000, while the bus-by-bus cost under today's split would have been $3,600"]
    answer: 2
    why: "At MISO the weight set is fixed for the whole day and comes from the 24-hour State Estimator average seven days earlier. The published price is 0.5 × 40 + 0.5 × 20 = $30. Today's load weights would give $36, but the zone price does not see them."
  - q: "At MISO, the 12-interval average for an hour would be 80 $/MWh. The interval priced at 90 is missing, and its 5-minute weight moves to the previous successful interval, priced at 60. What is the hourly price?"
    choices: ["77.50", "80.00", "78.18"]
    answer: 0
    why: "The change is (60 - 90) / 12 = -2.50. The interval is not dropped, and the remaining 11 intervals are not averaged. Its duration moves to the neighboring interval, so the total stays at 60 minutes. The hourly price is 77.50."
  - q: "Which statement about ERCOT's 15-minute real-time price after RTC+B do the sources support?"
    choices: ["The ORDC adder ended on 2025-12-05, ASDCs replaced it, RDPA remains, and the full equation could not be read", "The ORDC adder continues unchanged and the 15-minute equation did not change", "Each interval is paid the 5-minute LMP, and Order 825 binds ERCOT too"]
    answer: 0
    why: "The IMM report confirms this structure, and ERCOT's adder message has no ORDC field. The equation is in Nodal Protocols §6.6, and that text could not be read. The Federal Register text of Order 825 does not name ERCOT, and the IMM gives the settlement interval as 15 minutes."
---

Hub prices, load zone prices and hourly real-time prices are three averages built from nodal prices. The base price is the LMP (locational marginal price): the cost of delivering the next megawatt to a point on the grid. ISO-NE's 2026-11-02 day-ahead file has 1,207 locations, and MISO's 2026-11-01 file has 2,628 nodes. Nobody writes contracts against that many prices, and nobody bills each node separately. So the organized US markets average prices over space and over time. These averages are not a reporting detail. A generator is paid its own node's LMP, a bilateral contract is written at a hub, and a retail supplier pays a zone price. Every gap between those prices is money. This lesson builds the three calculations with their formulas and answers two questions ISO by ISO: where the weights come from, and who settles at which price. ISOs and RTOs are the independent organizations that run the regional market and the grid.

## How it works

All three calculations are weighted averages. What differs is where the weights come from.

### Hub: fixed weights over space

A hub is a weighted average of selected nodes. There is no separate market clearing at a hub. Its price is calculated from nodal LMPs. Bilateral contracts, futures and virtual bids (financial day-ahead bids placed without a physical asset) reference the hub. A physical unit does not settle there unless it chooses to. That leaves a generator selling at a hub caught between two prices. Its revenue comes from its node, while its contract is tied to the hub. The gap between them is called basis. The "Hub-to-node basis risk" lesson covers it in detail.

The weights are an input to the calculation. At most MISO hubs the weights are set in advance and held fixed. ISO-NE's hub takes the arithmetic average of its nodes. You cannot rebuild a hub price without the weight file. Weights change over time, so store them versioned in your data warehouse.

### Load zone: load weights over space

The load zone price is what retail suppliers and loads that do not settle at a node pay. A supplier, called an LSE (load-serving entity), carries its load at an aggregate. In PJM, settlement spreads that load across individual buses according to the aggregate definition. The larger a node's load, the larger its share of the price.

A load zone is not a separately traded pricing area. Its price is also calculated from nodal prices. The date of the weights matters. MISO's weights are fixed for the whole day and come from load seven days earlier. ISO-NE uses the State Estimator's load distribution in real time (the State Estimator is the system that infers the grid's state from measurements).

### Hourly price: duration weights over time

The real-time price comes out every 5 minutes. The hourly price is the duration-weighted average of those 12 values. The day-ahead price is already hourly in PJM, MISO, SPP, NYISO and ISO-NE.

FERC's Order 825 (2016) required RTOs and ISOs to settle real-time energy at the interval in which they dispatch it. The reasoning: an hourly average hid the value of a generator that responds in the expensive minutes. So generators today settle by interval. On the load side it depends on the market. In PJM and MISO, load effectively pays the hourly average; in SPP and NYISO it settles interval by interval. So in PJM and MISO the hourly price is what load actually pays, not what generators earn. The table in the Calculation section shows this ISO by ISO.

### ERCOT: the confirmed structure

ERCOT has three layers. SCED (security-constrained economic dispatch) normally runs every 5 minutes and produces LMPs. The Settlement Point Price comes out at the 15-minute settlement interval. The report description says "produced from SCED LMPs every 15 minutes". The price is published for Resource Nodes, Load Zones and Trading Hubs. Among the ISOs reviewed, ERCOT is the only market whose settlement interval is longer than its dispatch interval. In each interval a resource gets one price for its MWh.

Real-time co-optimization (RTC+B) went live on 2025-12-05. Before that date, when reserves ran short, an ORDC (operating reserve demand curve) adder was added to energy and reserve prices. Now reserve demand curves (ASDCs, ancillary service demand curves) take that adder's place. The ORDC was small in its last year: according to the IMM (Independent Market Monitor), it was active for 57 hours in 2025 and its effect on the average energy price stayed below \$0.02/MWh.

The Reliability Deployment Price Adder (RDPA) remains. It corrects for the price-suppressing effect of the operator's out-of-market actions. It is now produced separately for energy and for each ancillary service product. The ancillary service RDPA is the MCPC (market clearing price for capacity) difference between two runs: one with actual conditions and one as if no reliability actions had been taken. ERCOT's 15-minute adder message has no ORDC field.

The full equation is in Nodal Protocols §6.6. That text could not be read because the server returned 403. So the lesson gives no ERCOT equation. The hub and load zone formulas, the energy RDPA and the post-2025-12-05 form were not read either.

## Calculation

### Hub price

::: formul
$$LMP_{Hub}=\sum_{i=1}^{I}W_i\,LMP_i,\qquad \sum_{i=1}^{I}W_i=1$$

The components pass through with the same weights:

$$MCC_{Hub}=\sum_{i=1}^{I}W_i\,MCC_i,\qquad MLC_{Hub}=\sum_{i=1}^{I}W_i\,MLC_i$$

If the weights sum to 1, the single MEC carries through to the hub unchanged:

$$LMP_{Hub}=\sum_{i}W_i\,(MEC+MLC_i+MCC_i)=MEC+MLC_{Hub}+MCC_{Hub}$$

If raw weights are published, as in SPP's definition file, normalize them first:

$$P_{Hub}=\frac{\sum_{i}w_i\,LMP_i}{\sum_{i}w_i}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $LMP_{Hub}$ | Hub price | \$/MWh | MISO BPM-002 r26 §5.1.2, equation 5-12 |
| $LMP_i$ | LMP of node $i$ | \$/MWh | Same |
| $W_i$ | Weight of node $i$ | Dimensionless | Set in advance and fixed at MISO. SPP Protocols 119 §4.5.4.1: must sum to 1.0 |
| $w_i$ | Raw weight in the file | Dimensionless | SPP `Hub_Definitions.csv` |
| $MCC_i$ | Marginal congestion component | \$/MWh | Passes to the hub with the same weight |
| $MLC_i$ | Marginal loss component | \$/MWh | Passes to the hub with the same weight |
| $MEC$ | Marginal energy component | \$/MWh | Unchanged at the hub because the weights sum to 1 |

| Market | Weights | Evidence |
|---|---|---|
| MISO | Fixed at most hubs. ARR (auction revenue right) hubs use load zone style weights | BPM-002 r26 §5.1.2 |
| ISO-NE | Equal weights. Node selection criteria are in III.2.8(a) | MR1 III.2.8(b) |
| SPP | Fixed. In the published file the raw weights do not sum to 1 | Protocols 119 §4.5.4.1, `Hub_Definitions.csv` |
| PJM | Fixed bus factors. The 2026-09-16 file has 12 hubs; `AEP GEN HUB` contains 25 buses | LMP Hub Definitions |
| NYISO | No hub in the tariff text. Settlement runs through 11 internal zones | MST §17.1.5 |
| ERCOT | Trading Hubs exist; weights not read | API spec, `settlementPointType` |
| CAISO | Trading hubs such as `TH_SP15_GEN-APND` exist; rule not read | gridstatus code, secondary source |

Two Western details. CAISO's OASIS data carries a fourth component, `MGHG` (greenhouse gas). The expected total is LMP = MCE + MCC + MCL + MGHG, but this could not be tested on data. Markets+, the market SPP built for the West, writes the same hub formula with fixed weights (Protocols 4.5.5.1). Markets+ is not running yet: as of 2026-11-01 its target start is October 2027, so the formula cannot be tested against data from a live market.

In SPP the MEC is not single: there is one per BAA (balancing authority area). In SPP's sample day-ahead file dated 2026-01-30 it was 26.93 \$/MWh in the East and 23.45 \$/MWh in the West. So "MEC is unchanged at the hub" holds for nodes within the same BAA.

### Load zone price

::: formul
$$LMP_{Zone,j}=\sum_{i=1}^{I}W_i\,LMP_i,\qquad W_i=\frac{D_i}{\sum_{i}D_i}$$

NYISO writes the same calculation component by component:

$$\gamma_{Z_j}=\lambda_R+\gamma_{L,Z_j}+\gamma_{C,Z_j},\qquad \gamma_{L,Z_j}=\sum_i W_i\,\gamma_{Li},\qquad \gamma_{C,Z_j}=\sum_i W_i\,\gamma_{Ci}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $LMP_{Zone,j}$ | Price of zone $j$ | \$/MWh | MISO BPM-002 r26 §5.1.3, equation 5-13 |
| $D_i$ | Load at bus $i$ | MW | Same |
| $W_i$ | Weight of the bus as a share of the zone total | Dimensionless | Same |
| $\gamma_{Z_j}$ | NYISO zone LBMP (location-based marginal price) | \$/MWh | NYISO MST §17.1.5 |
| $\lambda_R$ | System marginal price at the reference bus | \$/MWh | Same |
| $\gamma_{L,Z_j}$, $\gamma_{C,Z_j}$ | Zone loss and congestion components | \$/MWh | Same. The tariff prints the congestion term with $\gamma_{Li}$; the note reads this as a typo |

| Market | Where the weights come from | Evidence |
|---|---|---|
| MISO | One weight set for all 24 hours. The 24-hour State Estimator average from seven days earlier | BPM-002 r26 §5.1.3 |
| ISO-NE | Day-ahead: historical load patterns. Real-time: State Estimator load distribution. Weights are published around the 20th of the following month | MR1 III.2.7(a), (j) |
| NYISO | Load-weighted within the zone, 11 zones | MST §17.1.5 |
| PJM | Aggregate definition. For Residual Metered Load, the day-ahead factors default to the final real-time factors. Zone weights not read | M28 §3 |
| SPP | Market-specific weights for the Load APNode. An APNode is a group of nodes summed with weights | Protocols 119 §4.5.4.2 |
| ERCOT | Not read. The IMM reports load-weighted zone averages | IMM 2025, PDF p. 29 |

### Hourly real-time price

::: formul
$$LMP^{RT}_{hour}=\frac{\sum_{y}\tau_y\,LMP_y}{\sum_{y}\tau_y}$$

With 12 clean intervals this formula is a simple average. What load pays, though, depends on the settlement rule. For a single hour, with $1/12$ hour as the interval length:

$$Pay^{hour}=\Bigl(\frac{1}{12}\sum_{y=1}^{12}q_y\Bigr)\Bigl(\frac{1}{12}\sum_{y=1}^{12}LMP_y\Bigr),\qquad Pay^{5min}=\frac{1}{12}\sum_{y=1}^{12}q_y\,LMP_y$$

The difference between the two amounts is exactly the population covariance of quantity and price:

$$Pay^{5min}-Pay^{hour}=\frac{1}{12}\sum_{y=1}^{12}(q_y-\bar q)(LMP_y-\overline{LMP})=\operatorname{cov}(q,LMP)$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $LMP_y$ | 5-minute ex-post LMP of interval $y$ | \$/MWh | MISO BPM-002 r26 §9.1.5.1 |
| $\tau_y$ | The interval's duration, used as its weight | Minutes | Same. A missing interval's weight moves to the last or next successful interval |
| $q_y$ | Power in the interval | MW | FERC Order 825 |
| $\bar q$, $\overline{LMP}$ | Simple averages over the 12 intervals | MW, \$/MWh | Definition |
| $Pay$ | Real-time amount for the hour. Any day-ahead position is ignored | \$ | Same |
| $\operatorname{cov}$ | Population covariance over the 12 intervals | \$ | Algebraic identity |

For a flat load, $q_y=\bar q$ and the covariance is zero, so both methods give the same amount for a flat load. The gap grows for a shaped load and for a generator that responds to price spikes.

| Market | Generator | Load in real time | Source |
|---|---|---|---|
| PJM | 5 minutes. The hourly meter is shaped by telemetry or the state estimator. If the two diverge by more than 20% and more than 10 MWh, the hour is spread flat | Hourly MWh spread flat across the 5-minute prices. The result is the hourly simple average | M28 §1A.1. The 5-minute rules came in with Rev. 79 (2018-04-01) |
| MISO | 5 minutes, `RT_LMP_EN_INT`, volume `RES_LP_VOL` | Hourly volume times hourly `RT_LMP_EN` | MS-OP-029 r59, PDF pp. 190, 193 |
| SPP | 5 minutes. Order: 5-minute meter, profiled hourly meter, state estimator | Same 5-minute quantity | Settlements Guide 3.1 §2.7.1 |
| NYISO | RTD interval. Duration enters in seconds as $S_i/3600$, which also handles non-standard intervals | RTD interval at the Load Zone | MST §4.5.2-3 |
| ISO-NE | 5 minutes | 5 minutes for a Load Asset with a 5-minute meter. Spread flat for hourly-metered assets | MR1 III.3.2.1.1 |
| ERCOT | 15-minute interval | Not confirmed in the rule text | IMM 2025, PDF p. 27 |
| CAISO | FMM (15 minutes) and RTD (5 minutes), per BPA's 2018 EIM presentation. Tariff not read | Not confirmed | BPA 2018, secondary source |

For ERCOT the structure stands in for an equation. Order 825 makes RTOs and ISOs align settlement with the dispatch interval. The Federal Register text does not name ERCOT. ERCOT is overseen by the Texas regulator, the PUCT. According to summaries of training decks, Load Zone settlement also has a second term at an energy-weighted price (`RTSPPEW`). This is secondary information. So "MWh times the 15-minute price" is not enough in every case.

::: dikkat
**Do not treat the hourly price as "just reporting", and do not treat it as generator revenue either.** In PJM and MISO, load pays this average. Generators earn the 5-minute price. MISO's `rt_lmp_final` file has columns HE1-HE24 (HE, hour ending), so you cannot rebuild generator revenue from it.

**Do not mistake the zone price for a portfolio average.** The zone price is weighted over space. The load-weighted average on a bill is also weighted over time by each interval's MW. The Example shows the dollar gap between these two calculations.
:::

::: dikkat
**Do not take the ERCOT shapes below as rules.** These numbers are not ERCOT's equation. The shape is an assumption written without reading the Protocols: the duration-weighted average of the LMPs plus adders. The weights and the exact form are not confirmed. It only shows the logic.

**If scarcity value moves from the adder into the LMP.** Illustrative. Let three SCED intervals last 298, 302 and 300 seconds, with weights 0.33111, 0.33556 and 0.33333. The LMPs are 28.40, 31.10 and 190.00. In the third interval the ORDC adder is 12.50 and the RDPA is 3.00. Average LMP 83.1727, adder 4.1667, RDPA 1.0000, total **\$88.34**. Now let the same 12.50 sit inside the LMP, so the third LMP is 202.50. The result is still **\$88.34**. If the value is the same, the 15-minute price does not change; only its place in the data does. The LMP series, however, does not measure the same thing before and after RTC+B.

**Dispatch at 5 minutes, settlement at 15 minutes.** Illustrative. Let three SCED prices be \$25, \$40 and \$310; the equal-duration average is \$125.00. A resource producing 10 MWh receives \$1,250.00. If it produced the same 10 MWh as 0, 3 and 7 MWh, leaning into the price spike, its 5-minute value would have been \$2,290.00. The \$1,040.00 in between never reaches the resource.

**Ancillary service RDPA.** Illustrative. Let the Non-Spin MCPC be \$12 in the actual run and \$40 in the counterfactual run. The RDPA is \$28/MW. The IMM only says "difference". The sign, counterfactual minus actual, is a reading.
:::

## Example

::: ornek
**What kind of numbers these are.** Parts A and B are illustrative. In part C the prices are real and the quantities are illustrative. The real rows were read on 2026-11-01. The calculations were run in Python.

**A. Four nodes, one hub, one zone (illustrative).** One hour. MEC \$30.00.

| Node | MEC | MLC | MCC | LMP |
|---|---:|---:|---:|---:|
| N1 | 30.00 | 0.40 | 5.00 | 35.40 |
| N2 | 30.00 | -0.25 | 2.00 | 31.75 |
| N3 | 30.00 | 0.10 | -1.50 | 28.60 |
| N4 | 30.00 | -0.60 | -3.00 | 26.40 |

1. Take MISO-style fixed weights of 0.40, 0.30, 0.20 and 0.10. The terms are 14.16 + 9.525 + 5.72 + 2.64. The hub price is **\$32.045**.
2. Component check: hub MCC 2.000, hub MLC 0.045. Total 30.00 + 0.045 + 2.000 = 32.045. It holds.
3. ISO-NE-style arithmetic average: **\$30.5375**. Same nodes, \$1.5075 apart because of the weights.
4. Let the bus loads be 120, 300, 60 and 20 MW, for a total of 500 MW. The weights are 0.24, 0.60, 0.12 and 0.04. The terms are 8.496 + 19.05 + 3.432 + 1.056. The zone price is **\$32.034**.
5. Component check: zone MLC -0.066, zone MCC 2.100. Total 30.00 - 0.066 + 2.100 = 32.034. It holds.
6. A generator at N4 carries a basis of 26.40 - 32.045 = **-\$5.645/MWh** to the hub. At its node, 100 MWh earns \$2,640.00; at the hub price it is worth \$3,204.50. The gap is -\$564.50.
7. NYISO-style sign: where the tariff has $\gamma_C$ = +2.100, the published column shows -2.100. LBMP = energy + loss - published = 30.00 - 0.066 + 2.100 = 32.034.

**B. Weights from seven days earlier (illustrative).** Let the load in A4 be the 24-hour average from a week earlier. Today's load is 200, 220, 60 and 20 MW, again 500 MW in total.

1. The MISO rule uses the old weights. The published zone price stays at **\$32.034**, which comes to \$16,017.00 for 500 MWh.
2. Today's weights would be 0.40, 0.44, 0.12 and 0.04. With them the price is \$32.618, and the bus-by-bus cost is \$16,309.00.
3. The gap is \$0.584/MWh, or \$292.00 for the hour. Load shifted toward the expensive bus N1, and the zone price did not see it.

**C. Twelve real prices, ISO-NE hub, HE18, 2026-10-15.** 74.84, 64.17, 62.56, 64.44, 90.14, 96.24, 96.24, 95.40, 101.92, 104.73, 99.57, 83.78.

1. The total is 1,034.03, and divided by 12 it is **\$86.1692**. The published final hourly value is \$86.17. The gap is \$0.0008. The intervals range from \$62.56 to \$104.73, and the hourly value hides that range.
2. A missing interval under the MISO rule (applied to the same prices; this is not ISO-NE's rule). Suppose interval 5 (\$90.14) does not arrive. If its duration moves to the previous interval, the hourly price is **\$84.0275**, a change of -\$2.1417. If it moves to the next interval, the price is **\$86.6775**, a change of +\$0.5083. In both cases the total duration is 60 minutes.
3. Flat load (illustrative quantity). 100 MW pays \$8,616.92 under both methods.
4. Shaped load (illustrative quantity). 80 MW in the first 4 intervals and 130 MW in the next 8, for a total of 113.3333 MWh. No day-ahead position. PJM and MISO style: 113.3333 × 86.1692 = **\$9,765.84**. SPP and NYISO style, interval by interval: **\$10,093.62**. The gap is \$327.78, equal to the covariance. The load's effective price is \$89.0613 instead of \$86.1692.
5. Generator (illustrative quantity). 60 MW in intervals 5-11, for a total of 35 MWh. The 5-minute payment is **\$3,421.20**, or \$97.7486/MWh. Paid at the hourly price it would have been \$3,015.92. The gap is \$405.28, again equal to the covariance.
:::

Published numbers confirm the calculation:

| Data | Calculation | Published |
|---|---:|---:|
| ISO-NE `.H.INTERNAL_HUB`, day-ahead HE18, 2026-11-02, component sum | 67.85 + 0.01 + 0.62 = 68.48 | 68.48 |
| ISO-NE hub, average of 32 nodes, day-ahead HE08, 2026-10-01 | 45.5562 | 45.56 |
| Same, day-ahead HE18 | 56.5681 | 56.57 |
| Same, real-time HE08 | 39.2175 | 39.22 |
| Same, real-time HE18 | 32.6222 | 32.62 |
| SPP sample file, `SPPSOUTH_HUB`, day-ahead, 2026-01-30 hour ending 01:00 | 15,191.1545 / 460.000 = 33.0242 | 33.0242 |
| SPP `SPPNORTH_HUB`, same hour | 10,935.7691 / 449.000 = 24.3558 | 24.3558 |
| SPP `WRHUB24`, same hour | 2,261.8192 / 100.000 = 22.6182 | 22.6182 |
| SPP `WAUW.NTWK`, same hour | 3,372.4136 / 142.773 = 23.6208 | 23.6208 |
| SPP `KCPL_GMOC_HUB`, same hour | 169,782.5140 / 6,979.686 = 24.3252 | 24.3261 |
| SPP `WAUE.NTWK`, same hour | 20,396.3324 / 805.565 = 25.3193 | 25.3317 |

The last two SPP rows do not match. The gaps are -0.0009 and -0.0124. The cause could be weights that change by the hour, or a definition file different from the one used in pricing. The note did not resolve it. The SPP rows come from a sample file, not production data.

MISO does not publish MEC as a row; you get it from `LMP - MCC - MLC`. So 68.36 - 5.72 - 1.90 = 60.74 in the HE18 row for `INDIANA.HUB` is not a check on its own. The real test is this: in day-ahead HE18 on 2026-11-01, all 2,628 nodes gave the same MEC, \$60.74. If code reading MISO data finds more than one MEC in the same hour, its join step is wrong.

At ISO-NE the hourly average lands within about a cent of the published value. For 2026-10-15 HE18, the mean gap across 1,207 locations was \$0.004, and 99.9% of locations stayed within one cent. In this test the 5-minute file is the prelim series and the hourly file is the final series. Gaps above one cent may be corrections; they were not traced. ISO-NE's text says "integrated" and does not spell out the steps. For the hub on 2026-10-29:

| Hour | Average of 12 intervals | Published | Gap | 5-minute range |
|---|---:|---:|---:|---|
| HE17 | 36.5483 | 36.54 | +0.0083 | 28.66 - 55.74 |
| HE18 | 57.4042 | 57.41 | -0.0058 | 50.84 - 74.19 |
| HE19 | 60.5567 | 60.56 | -0.0033 | 40.29 - 74.19 |
| HE20 | 43.7208 | 43.72 | +0.0008 | 38.16 - 54.20 |

HE17 does not come out of simple rounding: 36.5483 rounds to 36.55. A small component-level step may be hidden in the calculation.

The ISO-NE zone price cannot be fully rebuilt from outside. The weight file is hourly and in whole MW, while the real calculation is at 5 minutes. Vermont, real-time, 2026-09-01:

| Hour | Nodes | Load, MW | Recalculated | Published | Simple average |
|---|---:|---:|---:|---:|---:|
| HE01 | 40 | 485 | 58.702 | 58.75 | 58.734 |
| HE13 | 34 | 361 | 84.105 | 84.21 | 83.863 |
| HE18 | 38 | 554 | 38.767 | 38.81 | 38.724 |

Zone differences are not small. In the 2026-11-02 HE18 day-ahead hour, ISO-NE's eight zones ranged from \$65.62 in Maine to \$69.09 in NEMA-Boston. The gap is \$3.47/MWh.

## Where to find it in the data

::: veri
| System | Hub and zone | 5-minute and hourly | Fields |
|---|---|---|---|
| ISO-NE | `.H.INTERNAL_HUB`, `.Z.MAINE`, `.Z.NEMASSBOST`, `Location Type` | `WW_DALMP_ISO_YYYYMMDD.csv`, `lmp_rt_final_YYYYMMDD.csv`, `lmp_5min_YYYYMMDD_HH-HH.csv` | Hourly: `Locational Marginal Price`, `Energy Component`, `Congestion Component`, `Marginal Loss Component`. 5-minute: `Energy Component`, `Congestion Component`, `Loss Component`, `LMP`. `lmp_rt_prelim` has a different schema |
| ISO-NE weights | Zone load weights | `nodalloadweights_4003_202609.csv` (4003 Vermont) | Hourly, whole MW |
| MISO | `Type = Hub` (`INDIANA.HUB`, `MINN.HUB`, `TEXAS.HUB`), `Type = Loadzone` | `YYYYMMDD_da_expost_lmp.csv`, `YYYYMMDD_rt_lmp_final.csv` | `Node`, `Type`, `Value` (`LMP`, `MCC`, `MLC`), `HE 1` - `HE 24` |
| PJM | `lmp-hub-definitions.xlsx`, Data Miner 2 `agg_definitions` | `da_hrl_lmps`, `rt_hrl_lmps`, `rt_fivemin_hrl_lmps` | `bus_pnode_factor`, `total_lmp_da`, `congestion_price_da`, `marginal_loss_price_da` |
| SPP | `Hub_Definitions.csv` | `DA-LMP-SL-*.csv`, `RTBM-LMP-SL-*.csv` | `LMP`, `MEC`, `MCC`, `MLC` |
| NYISO | Zone file `damlbmp` | `realtime` | `LBMP ($/MWHr)`, `Marginal Cost Losses ($/MWHr)`, `Marginal Cost Congestion ($/MWHr)` |
| ERCOT | `NP6-905-CD`, `/np6-905-cd/spp_node_zone_hub` | `NP6-788-CD`, every SCED. `NP4-190-CD`, day-ahead hourly | `settlementPoint`, `settlementPointType`, `deliveryInterval`, `settlementPointPrice`, `DSTFlag` |
| ERCOT adders | EWS `RT15MinPriceAdders` | 15 minutes | `RTRDPA`, `RTRDPRU`, `RTRDPRD`, `RTRDPRRS`, `RTRDPECRS`, `RTRDPNS` |
| CAISO | `TH_SP15_GEN-APND` | OASIS `PRC_LMP`, `PRC_INTVL_LMP` | `MCE`, `MCC`, `MCL`, `MGHG` |

**Access, 2026-11-01.** ISO-NE CSVs and MISO's public files opened. The PJM API and ERCOT returned 403, the CAISO and NYISO servers did not resolve in DNS, and `portal.spp.org` timed out. ERCOT states in its own documentation that it restricts access from outside the US. Its API also requires a subscription key. The PJM, NYISO, CAISO and ERCOT column names come from API documentation or the gridstatus code and were not tested against a live row. For SPP only the sample file was read.
:::

::: dikkat
**NYISO sign.** The tariff adds congestion, and the published column carries the opposite sign: LBMP = Energy + Loss - Congestion. This comes from training material and the gridstatus code and was not tested against a live row.

**Hour labels.** ISO-NE labels are local Eastern time. On 2026-11-01 the file has 25 hours and includes a `02X` row. That day the hub was \$37.10 for `02` and \$39.49 for `02X`. MISO files are in EST all year: MISO HE18 on 2026-07-15 starts at 22:00 UTC, which is 18:00-19:00 EDT. In summer, MISO HE18 lines up with HE19 in PJM and ISO-NE. Do not convert the hour column to an integer and join on it. PJM carries `datetime_beginning_utc`, SPP `GMTInterval`, CAISO `INTERVALSTARTTIME_GMT`, NYISO `Time Zone` and ERCOT `DSTFlag`.

**Short-name collision.** In ERCOT data, SPP means "Settlement Point Price"; do not confuse it with the Southwest Power Pool.
:::
