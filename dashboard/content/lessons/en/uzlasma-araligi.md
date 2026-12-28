---
id: uzlasma-araligi
track: uzlasma
title: "Five minutes, fifteen minutes and WEIM settlement layers"
minutes: 20
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "FERC Order 825, 81 FR 42882"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf"
    section: "PDF s. 1-2 (gerekçe), s. 5 dipnot 33 ve s. 11 (CAISO), s. 26, 28 (kural metni)"
    date: "2016-06-30"
  - title: "18 CFR 35.28"
    url: "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28"
    section: "(g)(1)(vi) uzlaştırma aralıkları, (g)(1)(iv)(A) kıtlık fiyatı"
  - title: "PJM Manual 28 Rev. 105: Operating Agreement Accounting"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§1A.1, PDF s. 15-18 (5 dakikalık uzlaştırma, sayaç şekillendirme, yük); §3.8; revizyon geçmişi, PDF s. 180"
    date: "2026-12-01"
  - title: "MISO MS-OP-029 Market Settlements, r61"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "D.1, PDF s. 189-193 (RT_ASSET_EN_HR, RT_LMP_EN); D.25, PDF s. 350-352 (RES_LP_VOL, RT_ASM_NXE_CPN)"
    date: "2026-11-11"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§9.1.5.1, PDF s. 321 (saatlik fiyat, 5 dakikalık ex-post LMP'lerin süre ağırlıklı ortalaması)"
    date: "2026-09-30"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.7.1, PDF s. 295-297 (#RtEnergy5minAmt, sayaç sırası)"
    date: "2026-09-17"
  - title: "NYISO Market Services Tariff"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§4.5.2.1.1-2, PDF s. 154-155 (arz); §4.5.3.1, PDF s. 159 (yük); S_i/3600"
    date: "2025-10-31"
  - title: "ISO-NE Market Rule 1, Section III"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.3.2.1, PDF s. 120; III.3.2.1.1, PDF s. 131-132"
    date: "2026-11-01"
  - title: "BPA 2026 Transmission, Ancillary, and Control Area Service Rate Schedules (BP-26, Appendix E)"
    url: "https://www.bpa.gov/-/media/Aep/rates-tariff/bp-26/Final-Proposal/Appendix-EFinal-Proposal-Transmission-Rate-Schedules-and-GRSPsBP26A01AP02.pdf"
    section: "Section IV.A-B, PDF s. 69-73 (UIE, FMM-IIE, RTD-IIE, fiyatlar, CAISO tarifesi 29.11(b) atıfları); IV.C.3, PDF s. 74 (%5 ya da 2 MW sınırı)"
    date: "2025-10-01"
  - title: "BPA Open Access Transmission Tariff"
    url: "https://www.bpa.gov/-/media/Aep/transmission/open-access-transmission-tariff/bpa-oatt.pdf"
    section: "§1.42-1.43, 1.47, 1.93, 1.98, PDF s. 21, 30-31; Attachment Q §4.2.4.5.2, PDF s. 512 (T-57, T-55)"
    date: "2025-10-01"
  - title: "BPA BP-26E Final Record of Decision"
    url: "https://www.bpa.gov/-/media/Aep/rates-tariff/bp-26e/bp-26e-a-01-bp-26e-rod.pdf"
    section: "§1.2.1, PDF s. 13 (EDAM 2026-05-01, yeni ve yeniden numaralanan charge code'lar)"
    date: "2026-11-10"
  - title: "BPA EIM 101 Workshop (ikincil kaynak, CAISO tarifesi değil)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf"
    section: "PDF s. 49, 52 (base schedule zamanları), s. 74-75 (yük, LAP, CC 64600, 64700, 64750), s. 95-96 (örnek), advisory aralıklar"
    date: "2018-09-13"
  - title: "BPA EIM Workshop, Mayıs 2022 (ikincil kaynak)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220526-eim-workshop.pdf"
    section: "s. 30-31 (CC 6045, 6046), s. 39 (kodlar)"
    date: "2022-05-26"
  - title: "CAISO Tariff, Section 11, Settlements and Billing"
    url: "https://www.caiso.com/documents/section-11-california-iso-settlements-and-billing-as-of-jul-22-2026.pdf"
    section: "11.29.7.1, 11.29.7.1.1, PDF s. 169-170 (T+9B ve T+70B statement'ı, eksik sayacın doldurulması)"
    date: "2026-07-22"
  - title: "BPA üretici kaynağı örnek çalışma kitabı (ikincil kaynak, veri satırları boş)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/xxxxx-cust-name-gr-gen-resource-imbalance-cc64750-64600-64700-20220513-0611-td20220106-recalc70.xlsx"
    section: "Uninstructed Imbalance Quantity, RTD UIE Amount, FMM IIE Amount, RTD IIE Amount"
    date: "2022"
  - title: "BPA yük örnek çalışma kitabı (ikincil kaynak)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/xxxxx-cust-name-load-uiecc-64750-20220429-0755-td20211228-recalc70.xlsx"
    section: "Imbalance Quantity, Customer UIE Allocation, HourlyRTMLAPPrice"
    date: "2022"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 11 (5 dakikalık dispatch), s. 27 (15 dakikalık aralık), s. 30 (ORDC adder'ın sonu), s. 160 (saatlik day-ahead)"
    date: "2026-06"
  - title: "ERCOT Nodal Protocols, Section 6: Adjustment Period and Real-Time Operations"
    url: "https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx"
    section: "§6.6.1.1, s. 6-139 (15 dakikalık fiyat); §6.6.1.6(1), s. 6-151 (rezerv fiyatı); §6.6.3.1(4), bölüm s. 6-167'den başlar (üretici sayaç fiyatı); §6.6.3.2, s. 6-182 (yük, RTSPPEW); §6.6.3.3, s. 6-186 (hub). Sayfalar dosyanın içindekiler listesindendir"
    date: "2026-12-01"
  - title: "ERCOT, Real-Time Market Energy Settlement (2026_11 eğitim sunumu)"
    url: "https://www.ercot.com/files/docs/2026/11/17/2026_11-Real-Time-Market-Energy-Settlement.pdf"
    section: "PDF s. 33 (yük örneği)"
    date: "2026-11"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP6-905-CD, NP6-788-CD, NP6-796-ER, /np3-965-er/60_sced_smne_gen_res"
  - title: "PJM Data Miner 2 API Guide, Version 15, 2026-02-10"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "s. 41-42 (rt_fivemin_hrl_lmps, rt_hrl_lmps), s. 51 (arşiv süreleri)"
  - title: "MISO Market Reports"
    url: "https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/"
    section: "YYYYMMDD_5MIN_LMP.zip, YYYYMMDD_rt_lmp_final.csv"
  - title: "gridstatus istemci kodu, caiso.py (ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py"
    section: "PRC_RTPD_LMP, PRC_INTVL_LMP, LMP_TYPE, PRC_CORR_GRP, koşu kodları"
  - title: "BPA Day-Ahead Market final policy (ikincil kaynak)"
    url: "https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf"
    section: "PDF s. 6 (WEIM'in başlangıcı, Mayıs 2025'te 21 BA)"
    date: "2025-05-09"
  - title: "Utility Dive, EDAM is solid and stable so far (basın)"
    url: "https://www.utilitydive.com/news/edam-is-solid-and-stable-so-far-says-caiso/819579/"
    section: "2026-05-01 PacifiCorp ile başlangıç"
    date: "2026-05"
  - title: "RTO Insider, PGE EDAM entry (basın)"
    url: "https://www.rtoinsider.com/147173-pge-edam-entry-smooth-huge-opportunities"
    section: "2026-10-01 PGE girişi"
    date: "2026-10-01"
quiz:
  - q: "LMP is 40 $/MWh in 9 intervals and 200 $/MWh in 3. A unit runs 120 MW only in the 3 expensive intervals and carries a flat 20 MW day-ahead position. On the real-time amount, how many dollars does 5-minute settlement add compared with the hourly average?"
    choices: ["3,000", "3,600", "6,000"]
    answer: 1
    why: "The difference is the covariance. The 5-minute amount is $4,400 and the hourly amount is (30 - 20) × 80 = $800, so the difference is $3,600. A flat position is constant and does not enter the covariance. Working without the position gives the same difference: 6,000 minus 2,400. 3,000 takes the position out of the price spike, and 6,000 is just the 5-minute revenue."
  - q: "LMP is 20 $/MWh in 10 intervals and 140 $/MWh in 2. A load draws 80 MW in the cheap intervals and 140 MW in the expensive ones. It has no day-ahead position. What are the amounts?"
    choices: ["$3,600 under PJM and MISO rules, $4,600 under NYISO rules", "$4,600 under PJM and MISO rules, $3,600 under NYISO rules", "$3,600 under both, because load always settles hourly"]
    answer: 0
    why: "In PJM and MISO, load pays its hourly MWh times the hourly average: 90 × 40 = $3,600. NYISO multiplies each RTD interval by its own price: $4,600. The $1,000 between them is the covariance. Order 825 tied generator revenue to the interval, but it did not move load onto the interval in every market."
  - q: "A WEIM resource: base schedule 200 MW, FMM 220 MW at $30. RTD dispatch is 230, 220, 210 MW at LMPs of $36, $30, $24. The meter reads 230, 220, 198 MW. What do the three layers add up to, in dollars? (Positive is a credit to the resource.)"
    choices: ["136.00", "160.00", "150.00"]
    answer: 0
    why: "FMM IIE: 20 × 30 / 4 = 150. RTD IIE: +30, 0, -20, which sums to 10. UIE: 0, 0, -12 × 24 / 12 = -24. Total 136. 160 forgets the UIE layer, and 150 is the FMM layer alone. Watch the divisors: 4 for FMM, 12 for RTD."
  - q: "In BPA's load file, the base schedule is 100 MW, the meter reads 97 MW and the hourly LAP price is $40. The file shows -120 for Customer UIE Allocation. What does that mean?"
    choices: ["The load drew too little and pays a $120 penalty", "The load receives $120, as if it had sold 3 MWh back to the system at the LAP price", "The amount is zero because load settles hourly, so -120 is an error"]
    answer: 1
    why: "Quantity = (97 - 100) × -1 = +3. Amount = (3 × 40) × -1 = -120. In BPA's customer files a negative amount is a payment to the customer. The same files show +120 when the meter reads 103 MW, and that is a charge. In the training deck, by contrast, positive means a credit. Check a document's sign convention before you read an amount."
  - q: "ERCOT, illustrative. Three equal SCED intervals have prices of $30, $30 and $180. A generator follows base points of 20, 40 and 120 MW and meters 15 MWh. Another party settles a 15 MWh trade at the same node. The adder is zero. What are the two worth?"
    choices: ["$1,200.00 each, because one 15-minute price covers everything", "$1,200.00 for the generator and $1,950.00 for the trade", "$1,950.00 for the generator and $1,200.00 for the trade"]
    answer: 2
    why: "The trade settles at the time-weighted price: (30 + 30 + 180) / 3 = $80.00, times 15 = $1,200.00. Metered generation settles at a price weighted by base point × seconds: (20 × 30 + 40 × 30 + 120 × 180) / 180 = $130.00, times 15 = $1,950.00. No base point is below 0.001 MW, so the minimum changes nothing. Five-minute settlement would pay the same $1,950.00, because the output followed the base points. ERCOT settles every 15 minutes, but its meter price keeps the value of following dispatch."
---

The settlement interval is the stretch of time over which one quantity and one price apply to real-time energy. In the US it depends on the market and on which side of the trade you are. PJM, MISO, SPP, NYISO and ISO-NE settle generators at the interval they dispatch them, which is 5 minutes. Dispatch is the operator's instruction telling a unit how much to produce. ERCOT settles every 15 minutes. WEIM (Western Energy Imbalance Market), CAISO's real-time market in the West, stacks a 15-minute layer and a 5-minute layer on top of each other. The choice is worth real dollars. A unit that runs 60 MW in only three expensive intervals of an hour gets \$4,500.00 under 5-minute settlement and \$1,462.50 under the hourly average. And in the same market, load may settle over a different interval. This lesson reduces the gap to a single covariance formula and builds WEIM's three layers with numbers.

## How it works

### Dispatch interval and settlement interval

Keep the two intervals apart. The dispatch interval is how often the operator issues a new instruction and a new LMP (locational marginal price). The settlement interval is the period over which the money is calculated. When the two are equal, a unit that produces in an expensive five minutes gets that five minutes' price. When the settlement interval is longer, quantity and price are averaged first and multiplied afterwards. The product of the averages is not the average of the products. The gap between them is how output and price move together.

### Order 825

In Order 825 (2016-06-30), FERC required the RTOs and ISOs to align three things. Real-time energy settles at the interval it is dispatched. Real-time reserves settle at the interval they are priced. Intertie transactions, trades across the boundary with a neighboring region, settle at the interval they are scheduled. The rule now sits at 18 CFR 35.28(g)(1)(vi). The reasoning is plain: under hourly averaging, pay depended on the hour's average output and average price, not on output and price in the interval. That hid the value of responding.

The same order also tied shortage pricing to the interval. The trigger is a shortage of energy or reserves "indicated during the pricing of resources for that interval". So the pricing run decides, not what actually happened at the meter.

### Where hourly survives

Order 825 did not remove hourly settlement everywhere. It survives in three places.

1. **Day-ahead.** The day-ahead market is hourly in PJM, MISO, SPP, NYISO, ISO-NE and ERCOT.
2. **Load quantity.** In PJM and MISO, load settles on hourly MWh. That is why a shaped load in those two markets pays the hour's average price.
3. **Hourly meters.** A generator may submit hourly meter data. PJM spreads that meter reading across the 5-minute intervals using telemetry or state estimator data, whichever is closer to the meter over the hour. If even that one is too far from the meter, the hour is spread flat and the 5-minute advantage is gone.

### ERCOT: 15 minutes

ERCOT's dispatch engine, SCED (security-constrained economic dispatch), normally runs every 5 minutes. The Settlement Point Price, however, comes out every 15 minutes. Among the markets covered here, ERCOT is the only one whose settlement interval is longer than its dispatch interval. ERCOT is not named in the Federal Register text of Order 825.

One 15-minute interval still carries more than one price. Day-ahead positions and trades settle at the Settlement Point Price, which averages the SCED prices by time. A generator's metered energy settles at its meter price, which weights the same SCED prices by base point, the MW that SCED told the unit to produce. Metered load settles at an energy-weighted Load Zone price. So a unit that follows dispatch into a price spike is paid for the spike, and a trade is not.

Real-time co-optimization went live on 2025-12-05, and according to the IMM (Independent Market Monitor) report the ORDC adder (the reserve value added to price during scarcity) ended on that date.

### WEIM: three layers

WEIM has run since 2014 and connects balancing authorities outside CAISO (BAs, the entities responsible for balancing supply and demand in their own areas) to its real-time market. There were 21 BAs in May 2025. The starting point is the base schedule: the schedule a participant submits for the hour. According to BPA's (Bonneville Power Administration) 2018 walkthrough, submissions go in at T-75, T-55 and T-40, where T is the top of the hour. The participant's deadline is T-55 and the EIM Entity's is T-40. BPA's tariff today still makes the customer's base schedule financially binding at T-55.

The base schedule itself does not settle in WEIM. "Imbalance" here means any deviation from the base schedule. The deviation is priced in three steps.

1. **FMM (Fifteen-Minute Market).** Produces a financially binding schedule for each 15-minute interval. The difference between the FMM schedule and the base schedule settles at that FMM's LMP.
2. **RTD (Real-Time Dispatch).** The 5-minute instruction. The difference between RTD and FMM settles at that RTD's LMP.
3. **Meter.** The difference between the meter and the RTD instruction is UIE (Uninstructed Imbalance Energy). It also settles at the RTD LMP.

The first two are IIE (Instructed Imbalance Energy). All three follow the same idea: correct the previous position at that run's price. There is no multiplier. In 2018 BPA put the share of these three charge codes (the line-item numbers on a settlement statement) at roughly 70-80% of EIM settlement dollars.

Load does not go through these layers. It settles once: meter against base schedule, at the hourly LAP (load aggregation point) price. A generator that does not bid settles at its own pNode. If its schedule does not change after T-57, only the UIE layer is left, measured from the base schedule. If it gets a manual dispatch or its schedule changes, all three layers apply. Both rules are in BPA's rate schedule (Section IV.A).

EDAM is WEIM's day-ahead extension. It went live with PacifiCorp on 2026-05-01 and with PGE on 2026-10-01. The first date is also in BPA's record of decision, the second comes from a press report. EDAM areas add a day-ahead layer. Its settlement text could not be read, so this lesson does not calculate it. With EDAM, CAISO also added charge codes and renumbered some old ones. The code numbers below are from 2018 and 2022, so check them against a current statement.

## Calculation

### Settling by interval versus settling on the average

::: formul
Let the settlement period be $T$ hours, with intervals $i=1,\dots,n$ inside it. Each interval lasts $\tau_i$ hours, and $\sum_i\tau_i=T$.

$$Pay^{int}=\sum_{i=1}^{n}q_i\,\lambda_i\,\tau_i$$

With equal intervals ($\tau_i=T/n$), the averaging method is:

$$Pay^{avg}=T\,\bar q\,\bar\lambda,\qquad \bar q=\frac{1}{n}\sum_i q_i,\qquad \bar\lambda=\frac{1}{n}\sum_i\lambda_i$$

The difference between the two is the duration times the population covariance of quantity and price:

$$Pay^{int}-Pay^{avg}=T\,\operatorname{cov}(q,\lambda)=T\,\frac{1}{n}\sum_i(q_i-\bar q)(\lambda_i-\bar\lambda)$$

For one hour with 12 intervals, $T=1$ and $\tau_i=1/12$. With a day-ahead position, write $q_i-q^{DA}$ in place of $q_i$. Since $q^{DA}$ is constant within the period, the covariance does not change.
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $q_i$ | Power in interval $i$ | MW | Order 825, M28 §1A.1 |
| $\lambda_i$ | That interval's real-time LMP | \$/MWh | Order 825 |
| $\tau_i$ | Interval length. In NYISO it is $S_i/3600$, with $S_i$ in seconds | hours | NYISO MST §4.5.2-3 |
| $T$ | Settlement period: one hour or a quarter hour | hours | Generalization in this lesson |
| $n$ | Number of intervals in the period | count | |
| $q^{DA}$ | Day-ahead position. Spread flat across the hour and read as MW | MW | M28 §3.8 |
| $\operatorname{cov}(q,\lambda)$ | Population covariance, divided by $n$ | \$/hour | Algebraic identity |

The covariance formula sums up the whole debate. For a flat load the covariance is zero and the interval does not matter. Peakers and batteries that run in the expensive minutes come out ahead. A resource that produces in the cheap minutes loses, because the average would have overpaid it. The formula carries a sign.

Here is how the markets differ. The table covers real time. Day-ahead is hourly in the first six markets and was not confirmed for CAISO.

| Market | Generator | Load in real time | Source |
|---|---|---|---|
| PJM | 5 minutes. An hourly meter is shaped with telemetry or state estimator data. If that series differs from the meter by more than 20% of the meter and more than 10 MWh, the hour is spread flat | Hourly MWh, spread flat across the 5-minute prices | M28 §1A.1. The rules entered in Rev. 79, 2018-04-01 |
| MISO | 5 minutes. `RES_LP_VOL` is telemetry volume adjusted to the meter, or the interval meter where one is submitted | Hourly volume times hourly `RT_LMP_EN` | MS-OP-029 r61 D.1, D.25 |
| SPP | 5 minutes. Order of use: 5-minute meter, profiled hourly meter, state estimator | The same 5-minute quantity | Guide 3.1 §2.7.1 |
| NYISO | RTD interval, with duration entered in seconds | RTD interval by Load Zone | MST §4.5.2-3 |
| ISO-NE | 5 minutes. The same 20% and 10 MW test | 5 minutes for a Load Asset with 5-minute metering. Spread flat for hourly metering | MR1 III.3.2.1.1 |
| ERCOT | 15 minutes. Meter price weighted by base point × seconds | 15 minutes, metered MWh at the energy-weighted Load Zone price `RTSPPEW` | Protocols §6.6.3.1(4), §6.6.3.2 |
| CAISO (WEIM) | FMM $q/4$, RTD $q/12$ | Hourly LAP price | BPA rate schedule IV.A; BPA 2018, pp. 95-96 |

This is how the duration term looks in tariff language. The signs differ too.

| Market | Written as | Sign |
|---|---|---|
| MISO | `RT_ASM_NXE_CPN` $=\sum_i[(NXE_i+SCHD\_OFFSET\_VOL)\,RT\_LMP\_EN\_INT/12](-1)+\dots$ | Charge positive, supply negative |
| SPP | `#RtEnergy5minAmt` $=RtLmp5minPrc\times[\dots]/12$ | Charge positive, payment negative |
| NYISO | $(\min(AE_{iu},RTS_{iu})-DAS_{hu})\times LBMP^{RT}_{iu}\times S_i/3600$. If LBMP is negative or during a reserve pickup, $AE_{iu}$ replaces the $\min$ | Credit positive |

The $\min$ in NYISO limits what overgeneration is paid. The details are in the lesson "The cost of failing to follow dispatch".

### ERCOT: three prices in one interval

The rules are in Section 6.6 of the Nodal Protocols, edition of 2026-12-01. ERCOT settles with a QSE (qualified scheduling entity). A positive amount is a charge to the QSE.

::: formul
The 15-minute price at a Resource Node, over the SCED intervals $y$ inside it:

$$RTSPP=\max\Bigl(-251,\ \sum_y w_y\,(RTLMP_y+RTRDPA_y)\Bigr),\qquad w_y=\frac{s_y}{\sum_y s_y}$$

A generator's meter price also weights by base point, with a minimum of 0.001 MW:

$$\lambda^{meter}=\max\Bigl(-251,\ \sum_y w^{BP}_y\,RTLMP_y+RTRDP\Bigr)$$

$$w^{BP}_y=\frac{b_y\,s_y}{\sum_y b_y\,s_y},\qquad b_y=\max\Bigl(0.001,\ \sum_r\max(0,\ BP_{r,y})\Bigr)$$

The QSE's net position in the interval, in MWh:

$$Q=\frac{SSSK+DAEP+RTQQEP-SSSR-DAES-RTQQES}{4}$$

The real-time amount (`RTEIAMT`) at a hub, a Load Zone and a Resource Node, with storage charging left out:

$$A^{hub}=-RTSPP\,Q$$

$$A^{zone}=-\bigl[RTSPP\,Q+RTSPPEW\,(G-L)\bigr]$$

$$A^{node}=-\bigl[E\,\lambda^{meter}+RTSPP\,Q\bigr]$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $RTSPP$ | Settlement Point Price for the 15 minutes. It never goes below -\$251 | \$/MWh | Protocols §6.6.1.1, p. 6-139 |
| $RTLMP_y$, $RTRDPA_y$ | LMP of SCED interval $y$ and its reliability deployment price adder | \$/MWh | Protocols §6.6.1.1 |
| $s_y$, $w_y$ | Seconds of SCED interval $y$ inside the 15 minutes, and its share (`RNWF`) | seconds, none | Protocols §6.6.1.1 |
| $BP_{r,y}$, $b_y$ | Base point, the MW that SCED told resource $r$ to produce. $b_y$ adds up the resources on one meter, counts a negative base point as zero and is never below 0.001 | MW | Protocols §6.6.3.1(4) |
| $\lambda^{meter}$, $RTRDP$ | Meter price (`RTRMPR`), and the deployment adder averaged by seconds only | \$/MWh | Protocols §6.6.3.1(4) |
| $SSSK$, $SSSR$ | Self-schedules, as sink and as source | MW | Protocols §6.6.3.1-3 |
| $DAEP$, $DAES$ | Day-ahead purchases and sales | MW | Protocols §6.6.3.1-3 |
| $RTQQEP$, $RTQQES$ | Energy trades bought and sold | MW | Protocols §6.6.3.1-3 |
| $RTSPPEW$ | Energy-weighted Load Zone price | \$/MWh | Protocols §6.6.3.2, p. 6-182 |
| $L$, $G$ | Metered load, and settlement-only generation (`RTAML`, `RTMGSOGZ`) | MWh | Protocols §6.6.3.2 |
| $E$ | The QSE's share of metered generation | MWh | Protocols §6.6.3.1, from p. 6-167 |

So load settles every 15 minutes too, at $RTSPPEW$. Schedules and trades at the same Load Zone use $RTSPP$. Reserve prices use the same time weights (§6.6.1.6(1), p. 6-151) and are published by product in `NP6-796-ER`.

::: ornek
**The same 10 MWh at two prices.** The prices are illustrative, the weights are ERCOT's. Three SCED intervals of 300 seconds each, no adder. Calculated in Python.

| SCED interval | LMP | Base point, MW | Output, MWh |
|---|---:|---:|---:|
| 1 | \$25 | 0 | 0 |
| 2 | \$40 | 36 | 3 |
| 3 | \$310 | 84 | 7 |

1. **Trade.** The time-weighted price is (25 + 40 + 310) / 3 = **\$125.00**. A 40 MW trade is 10 MWh in the interval and is worth **\$1,250.00**.
2. **Metered generation.** Base points of 0, 36 and 84 MW give weights of 0.001, 36 and 84. The meter price is (0.001 × 25 + 36 × 40 + 84 × 310) / 120.001 = **\$228.9983**, and the same 10 MWh earns **\$2,289.98**. Five-minute settlement would pay \$2,290.00. The two cents come from the 0.001 MW minimum.
3. The generator gets \$1,039.98 more than the trade. Under five-minute settlement the gap would be \$1,040.00, the $T\operatorname{cov}(q,\lambda)$ term: a covariance of 4,160.00 times 0.25 hours.
4. The weights come from the base points, not from the meter. If SCED had asked for a flat 40 MW and the unit still produced 0, 3 and 7 MWh, its meter price would be \$125.00 and its energy would earn \$1,250.00. With every base point at zero the 0.001 MW minimum makes the weights equal, and the price is again \$125.00. ERCOT's separate charge for straying from dispatch is not included here.
5. Suppose the unit also sold 40 MW day-ahead. Then $Q$ = -10 MWh and the real-time amount is -(2,289.98 - 1,250.00) = **-\$1,039.98**, a payment. Its net energy is zero, but its net money is not.
6. **Load, ERCOT's own example.** A QSE bought 120 MW day-ahead and 200 MW in trades, and its load used 100 MWh. At $RTSPP$ = \$90 and $RTSPPEW$ = \$91 the amount is -(90 × 80 - 91 × 100) = **\$1,900.00**, a charge (deck, PDF p. 33).
7. **The floor.** Three intervals at -\$300, -\$300 and -\$240 average -\$280. The Settlement Point Price is -\$251, because the floor applies to the average.
:::

::: dikkat
**This is not enough to rebuild an ERCOT statement.** Hub and Load Zone prices are built from many buses, and this lesson does not show how. The weights behind $RTSPPEW$ are not shown either. Storage charging has its own terms. The protocol text also prints two revisions that are not in force yet, NPRR1188 and NPRR1214. They keep the base point weights and drop the deployment adder from the meter price.
:::

### WEIM generating resource

::: formul
$$IIE^{FMM}=\frac{(q^{FMM}-q^{BS})\,\lambda^{FMM}}{4}$$

$$IIE^{RTD}_i=\frac{(q^{RTD}_i-q^{FMM})\,\lambda^{RTD}_i}{12},\qquad UIE_i=\frac{(q^{meter}_i-q^{RTD}_i)\,\lambda^{RTD}_i}{12}$$

The total for one FMM interval, over its three RTD intervals ($i=1,2,3$):

$$Total=IIE^{FMM}+\sum_{i=1}^{3}\bigl(IIE^{RTD}_i+UIE_i\bigr)=IIE^{FMM}+\sum_{i=1}^{3}\frac{(q^{meter}_i-q^{FMM})\,\lambda^{RTD}_i}{12}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $q^{BS}$ | Base schedule | MW | BPA OATT §1.93; BPA 2018, pp. 95-96 |
| $q^{FMM}$ | 15-minute market schedule | MW | BPA 2018, pp. 95-96 |
| $q^{RTD}_i$ | 5-minute dispatch | MW | BPA 2018, pp. 95-96 |
| $q^{meter}_i$ | Metered output | MW | BPA 2018, pp. 95-96 |
| $\lambda^{FMM}$, $\lambda^{RTD}_i$ | That run's LMP at the resource's pNode | \$/MWh | BPA rate schedule IV.A.2 |
| 4 and 12 | Convert MW to MWh: 4 and 12 intervals per hour | 1/hour | BPA 2018, pp. 95-96 |
| $IIE^{FMM}$ | CC 64600 | \$ | BPA rate schedule IV.A.2; codes: BPA 2018, p. 75; BPA May 2022, p. 39 |
| $IIE^{RTD}_i$ | CC 64700 | \$ | Same |
| $UIE_i$ | CC 64750 | \$ | Same |

The simplification in the last line says something important. RTD IIE and UIE are priced the same way. Splitting them does not change the total dollars; it changes which code the dollars land in. The label still matters, because the CC 6046 limit looks at UIE.

BPA's 2022 customer file writes the same calculation in energy terms:

::: formul
$$UIE\ Quantity=Meter-RT\ Expected-FMM\ Expected-Standard\ Ramping-Base\ Schedule$$
:::

`RTD UIE Amount = IF J=1 THEN 0 ELSE -1 × (Qty × RTD LMP)`, `FMM IIE Amount = IF H=1 THEN 0 ELSE -1 × (FMM Expected × FMM LMP)`, `RTD IIE Amount = IF J=1 THEN 0 ELSE -1 × (RT Expected × RTD LMP)`. Flags H and J are set for the Oversupply Management Protocol or for contingency reserve delivery at negative prices, and they zero the amount. The sample rows in this file are blank, so only the formulas could be read. If I read the expected energies as step-by-step differences and Standard Ramping Energy is zero, the formula comes out the same as the deck's $(q^{meter}-q^{RTD})/12$. That reading is not written in the source; it is an inference.

### WEIM load and the timing test

::: formul
For hour $h$, using the sign in BPA's customer file (a negative amount is a payment to the customer):

$$Q_h=-(Meter_h-BS_h),\qquad Amount_h=-(Q_h\times\lambda^{LAP}_h)$$

The CC 6046 limit, where $L$ is the customer's daily average schedule (MW):

$$Limit=\max(0.05\,L,\ 2\ \text{MW})$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $Meter_h$, $BS_h$ | Hourly meter and base schedule | MWh | BPA load file, 2022 |
| $\lambda^{LAP}_h$ | `HourlyRTMLAPPrice` | \$/MWh | BPA load file, 2022 |
| $Amount_h$ | Customer share through CC 64750 | \$ | BPA load file, 2022 |
| $Limit$ | Limit on daily average absolute UIE | MW | BPA rate schedule IV.C.3 |

CC 6045 and CC 6046 pass the market's charge and credit on to BPA's customers. The Balancing Test compares the sum of base schedules and interchange with the hourly demand forecast. If the BA fails the test and the customer contributed to the failure, a CC 6045 charge follows. If the BA passes and the customer's daily average absolute UIE is below the limit, a CC 6046 credit follows. The rate schedule takes the 5% of the customer's daily average schedule, and shares the credit among qualifying customers by metered load.

## Example

::: ornek
**What kind of numbers these are.** Parts A, B and D are illustrative. The inputs in Part C are BPA's 2018 training example, not real market data. The calculations were run in Python.

**A. By interval or on the average (illustrative).** The hour's 12 LMPs: \$30 in 9 intervals and \$300 in 3. The simple average is **\$97.50**. Revenue amounts are positive.

1. A peaker runs 60 MW only in the 3 expensive intervals. Energy is 15 MWh and $\bar q$ is 15 MW. Variable cost is \$90/MWh, or \$1,350.00.
2. 5-minute pay: 3 × 60 × 300 / 12 = **\$4,500.00**. Captured price \$300.00.
3. Hourly pay: 15 × 97.50 = **\$1,462.50**. Captured price \$97.50.
4. The difference is \$3,037.50. The covariance also comes to 3,037.50. The margin falls from \$3,150.00 to \$112.50.
5. Give the same unit a flat 20 MW day-ahead position. The real-time amount is \$2,550.00 under 5-minute settlement and -\$487.50 under hourly. The difference is still \$3,037.50.
6. A flat 100 MW load: \$9,750.00 under either method. Covariance 0.
7. Another unit runs 60 MW only in the 9 cheap intervals. Energy is 45 MWh. It gets \$1,350.00 under 5-minute settlement and \$4,387.50 under hourly. The difference is **-\$3,037.50**. The average would have overpaid this unit.
8. A shaped load: 90 MW in the cheap intervals, 150 MW in the expensive ones, 105 MWh in all. PJM and MISO style: 105 × 97.50 = **\$10,237.50**. SPP and NYISO style, interval by interval: **\$13,275.00**, or \$126.43/MWh. The difference is \$3,037.50. The same 60 MW step gives the same covariance.

**B. Meters and duration (illustrative).**

1. PJM test: meter 100 MWh, telemetry 130 MWh. The gap is 30 MWh. That is 30% of the meter, and the manual measures against the meter. Both thresholds are crossed, so the hour is spread flat.
2. Meter 30 MWh, telemetry 38 MWh. The gap is 8 MWh. The percentage threshold is crossed (26.7%), but the 10 MWh threshold is not. The shape stays. The test works with "and".
3. The cost of flat spreading: if the peaker from A is profiled flat, it counts as 15 MW in all 12 intervals. Pay becomes \$1,462.50, and the whole 5-minute advantage is gone.
4. NYISO duration: 100 MW, \$40, $S_i$ = 300 seconds. Energy is 8.333 MWh and the amount is \$333.33. If the same interval lasts 240 seconds, it is 6.667 MWh and \$266.67. The correction happens on its own.

**C. WEIM resource, one FMM interval (BPA's inputs, recalculated in Python).** Base schedule 350 MW, FMM 385 MW, FMM LMP \$22.50. A positive amount is a credit to the resource.

| Interval | RTD MW | LMP | Meter MW | RTD IIE | UIE |
|---|---:|---:|---:|---:|---:|
| :15-:20 | 400 | 23.50 | 405 | +29.375 | +9.792 |
| :20-:25 | 355 | 20.75 | 360 | -51.875 | +8.646 |
| :25-:30 | 320 | 17.50 | 310 | -94.792 | -14.583 |
| Total | | | | -117.292 | +3.854 |

1. FMM IIE: 35 × 22.50 / 4 = **+\$196.875**. The resource sells 8.750 MWh in the FMM.
2. RTD IIE: +15 × 23.50 / 12, -30 × 20.75 / 12, -65 × 17.50 / 12. Total **-\$117.292**.
3. UIE: +5 × 23.50 / 12, +5 × 20.75 / 12, -10 × 17.50 / 12. Total **+\$3.854**.
4. Total, unrounded: **+\$83.4375**, or \$83.44. BPA's slide shows \$83.45 because it adds rounded terms.
5. Check with the simplified formula: meter minus FMM is 20, -25, -75 MW. The amounts are +39.167, -43.229, -109.375, for an unrounded total of -\$113.4375. That equals RTD IIE plus UIE.
6. Energy: meter 89.583 MWh, base schedule 87.500 MWh, net +2.083 MWh.
7. The resource earned \$83.44 on those 2.083 MWh, or \$40.05/MWh. That is above every LMP in the interval. Here is why: it sold 8.750 MWh in the FMM at \$22.50, then in real time bought back a net 6.667 MWh for \$113.44, an average of \$17.02.
8. The same items with the BPA file's sign: FMM IIE -196.875, first UIE -9.792. Here negative means a payment. The first interval's UIE quantity is 33.750 - 1.250 - 2.917 - 0 - 29.167 = 0.4167 MWh, that is, (405 - 400) / 12.

This total is not the resource's full revenue. The 87.500 MWh in the base schedule does not settle in WEIM.

**D. WEIM load and the limit (illustrative).** Base schedule 100 MW, LAP \$40, one hour.

1. Meter 103 MW: $Q$ = -3, amount (-3 × 40) × -1 = **+\$120**. In the BPA file this is a charge.
2. Meter 97 MW: $Q$ = +3, amount **-\$120**. This is a payment to the customer.
3. CC 6046 limit: 2.0 MW for a daily average schedule of 20 MW, 5.0 MW for 100 MW, 20.0 MW for 400 MW. A customer that schedules 100 MW and has a daily average absolute UIE of 4 MW is under the limit.
:::

::: dikkat
**The WEIM rule here is read from BPA's side.** CAISO's servers could not be reached from here, so its settlement formulas were not read. The three layers and their prices come from BPA's rate schedule in force since 2025-10-01, which passes CAISO's charges on to BPA's customers and cites CAISO tariff section 29.11(b) for each layer. The divisors and the numbers come from BPA's 2018 deck. BPA is a participant, not the rule-maker.

**The sign depends on the document.** In BPA's deck, positive is a credit. In BPA's customer file, negative is a payment. Check a document's sign convention before comparing amounts.

**UIE can look like zero on the first statement.** If a generator's meter data is missing when CAISO makes the first statement at T+9B (9 business days after the trade date), CAISO uses Total Expected Energy instead (tariff 11.29.7.1.1). UIE comes out small or zero, and the real value arrives in the T+70B recalculation. A small UIE on the T+9B statement does not prove the instructions were followed.

**"The US pays every interval at its own price" is half true.** It holds for generators in five markets. In ERCOT it holds for a generator that follows its base points. PJM and MISO load pays the hour's average. SPP and NYISO load settles by interval. ISO-NE depends on the meter. ERCOT load pays a 15-minute price.
:::

## Where to find it in the data

::: veri
| System | Interval price | Hourly or higher-level price | Fields and notes |
|---|---|---|---|
| PJM Data Miner 2 | `rt_fivemin_hrl_lmps` | `rt_hrl_lmps` | Node is `pnode_id`. Moves to the archive after 186 days and 731 days |
| MISO | Weekly `YYYYMMDD_5MIN_LMP.zip` | `YYYYMMDD_rt_lmp_final.csv` | The hourly file has columns `HE 1` - `HE 24`. You cannot rebuild a generator's `RT_LMP_EN_INT` from it |
| ISO-NE | `lmp_5min_YYYYMMDD_HH-HH.csv` | `lmp_rt_final_YYYYMMDD.csv` | `Locational Marginal Price` |
| ERCOT | `NP6-788-CD`, every SCED | `NP6-905-CD`, 15 minutes, `/np6-905-cd/spp_node_zone_hub` | Filters `settlementPoint`, `deliveryIntervalFrom`, `deliveryIntervalTo` |
| ERCOT meter | `/np3-965-er/60_sced_smne_gen_res` | | After 60 days, Settlement Metered Net Energy by generation resource, filter `resourceCode` |
| CAISO FMM | OASIS `PRC_RTPD_LMP`, run `RTPD` | | `LMP_TYPE`: `LMP`, `MCE`, `MCC`, `MCL`, `MGHG` |
| CAISO RTD | OASIS `PRC_INTVL_LMP`, run `RTM` | | Same. Corrections are in a separate report: `PRC_CORR_GRP` |
| WEIM statement | CC 64600, 64700, 64750 | | Private to the participant, not public data |

**Access, 2026-12-28.** The MISO and ISO-NE files opened. The PJM API returned 403, and CAISO's servers did not resolve in DNS. ERCOT's site returned 403 here; its protocols and training deck were read the same day over a connection it accepts. The PJM, ERCOT and CAISO fields above come from API documentation and gridstatus code and were not tested against live rows.

Rebuilding a WEIM amount takes two series: FMM and RTD. According to BPA's 2018 deck, each run also publishes forward-looking advisory intervals: 4-7 in the FMM, 9-13 in RTD. A stored advisory value is not a binding price.
:::
