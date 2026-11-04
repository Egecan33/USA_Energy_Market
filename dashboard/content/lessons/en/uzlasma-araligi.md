---
id: uzlasma-araligi
track: uzlasma
title: "Five minutes, fifteen minutes and WEIM settlement layers"
minutes: 20
status: taslak
as_of: 2026-11-01
updated: 2026-11-04
labs: []
source_metadata_lang: tr
sources:
  - title: "FERC Order 825, 81 FR 42882"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf"
    section: "Uzlaştırma ve dispatch aralığının hizalanması, kıtlık fiyatı, dipnot 33 (CAISO intertie)"
    date: "2016-06-30"
  - title: "18 CFR 35.28"
    url: "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28"
    section: "(g)(1)(vi) uzlaştırma aralıkları, (g)(1)(iv)(A) kıtlık fiyatı"
  - title: "PJM Manual 28 Rev. 104: Operating Agreement Accounting"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§1A.1, PDF s. 16-18 (5 dakikalık uzlaştırma, sayaç şekillendirme, yük), §3.8"
    date: "2026-03-01"
  - title: "MISO MS-OP-029 Market Settlements, r59"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "D.1, D.25, PDF s. 190, 193 (RT_ASSET_EN_HR, RT_LMP_EN, RES_LP_VOL, RT_ASM_NXE_CPN)"
    date: "2026-07-01"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r26"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§9.1.5.1 (saatlik fiyat, 5 dakikalık ex-post LMP'lerin süre ağırlıklı ortalaması)"
    date: "2025-09-30"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.6, §2.7.1 (#RtEnergy5minAmt, sayaç sırası)"
    date: "2026-09-18"
  - title: "NYISO Market Services Tariff"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§4.5.2.1.1-2 (arz), §4.5.3.1 (yük), S_i/3600"
    date: "2026-10-29"
  - title: "ISO-NE Market Rule 1, Section III"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.3.2.1(d), (g), III.3.2.1.1"
    date: "2026-11-01"
  - title: "BPA EIM 101 Workshop (ikincil kaynak, CAISO tarifesi değil)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf"
    section: "PDF s. 75, 95-96 (CC 64600, 64700, 64750 ve örnek), base schedule zamanları, yük ve LAP"
    date: "2018-09-13"
  - title: "BPA EIM Workshop, Mayıs 2022 (ikincil kaynak)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220526-eim-workshop.pdf"
    section: "s. 30-31 (CC 6045, 6046), s. 39 (kodlar)"
    date: "2022-05-26"
  - title: "BPA EIM Workshop, Mart 2022 (ikincil kaynak)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220331-eim-workshop.pdf"
    section: "T+7B sayaç, T+70B ilk yeniden hesap, boş sayacın beklenen enerjiyle doldurulması"
    date: "2022-03-31"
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
    section: "PDF s. 27 (15 dakikalık aralık), s. 30 (ORDC adder'ın sonu)"
    date: "2026-06"
  - title: "ERCOT eğitim sunumu, 2024_09 Settlement Energy and PTP Obligations (arama özeti, ikincil kaynak)"
    url: "https://www.ercot.com/files/docs/2024/05/14/2024_09_Settlement_Energy_and_PTP_Obligations.pdf"
    section: "Load Zone'da RTSPPEW terimi"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP6-905-CD, NP6-788-CD, /np3-965-er/60_sced_smne_gen_res"
  - title: "ERCOT NP6-788-CD ürün sayfası, arşiv kopyası"
    url: "http://web.archive.org/web/20261022044344/https://www.ercot.com/mp/data-products/data-product-details?id=NP6-788-CD"
    section: "Üretim sıklığı, Display Duration"
    date: "2026-10-22"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "rt_fivemin_hrl_lmps, rt_hrl_lmps"
  - title: "MISO Market Reports"
    url: "https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/"
    section: "YYYYMMDD_5MIN_LMP.zip, YYYYMMDD_rt_lmp_final.csv"
  - title: "gridstatus istemci kodu, caiso.py (ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py"
    section: "PRC_RTPD_LMP, PRC_INTVL_LMP, LMP_TYPE, PRC_CORR_GRP, koşu kodları"
  - title: "BPA Day-Ahead Market final policy (ikincil kaynak)"
    url: "https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf"
    section: "WEIM katılımcı sayısı, Mayıs 2025"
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
  - q: "In ERCOT, a resource ramps up toward the last minutes of a 15-minute interval, and the SCED price spikes in those same minutes. Which statement do the sources support?"
    choices: ["Order 825 binds ERCOT too, so the resource gets the price of each 5 minutes", "ERCOT's interval is 15 minutes, ERCOT is not named in the text of Order 825, the within-interval covariance is lost in the single price, and the full equation was not read", "ERCOT settles hourly, and the 15-minute price is for reporting only"]
    answer: 1
    why: "The IMM report gives the settlement interval as 15 minutes. ERCOT's name does not appear in the Federal Register text of Order 825. With a single price inside the interval, matching output to price earns nothing. The full equation sits in Nodal Protocols §6.6 and could not be read. There is also a second term on the Load Zone side, so MWh times price is not always enough."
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

1. **Day-ahead.** The day-ahead market is hourly in PJM, MISO, SPP, NYISO and ISO-NE.
2. **Load quantity.** In PJM and MISO, load settles on hourly MWh. That is why a shaped load in those two markets pays the hour's average price.
3. **Hourly meters.** A generator may submit hourly meter data. PJM spreads that meter reading across the 5-minute intervals using telemetry or state estimator data. If the two diverge too much, the hour is spread flat and the 5-minute advantage is gone.

### ERCOT: 15 minutes

ERCOT's dispatch engine, SCED (security-constrained economic dispatch), normally runs every 5 minutes. The Settlement Point Price, however, comes out every 15 minutes. Among the markets covered here, ERCOT is the only one whose settlement interval is longer than its dispatch interval. ERCOT is not named in the Federal Register text of Order 825. Within a 15-minute interval, a resource gets one price for its MWh. Real-time co-optimization went live on 2025-12-05, and according to the IMM (Independent Market Monitor) report the ORDC adder (the reserve value added to price during scarcity) ended on that date. That report is the source confirming the interval length. ERCOT's rule text could not be read.

### WEIM: three layers

WEIM has run since 2014 and connects balancing authorities outside CAISO (BAs, the entities responsible for balancing supply and demand in their own areas) to its real-time market. There were 21 BAs in May 2025. The starting point is the base schedule: the schedule a participant submits for the hour. According to BPA's (Bonneville Power Administration) 2018 walkthrough, submissions go in at T-75, T-55 and T-40, where T is the top of the hour. The participant's deadline is T-55 and the EIM Entity's is T-40.

The base schedule itself does not settle in WEIM. "Imbalance" here means any deviation from the base schedule. The deviation is priced in three steps.

1. **FMM (Fifteen-Minute Market).** Produces a financially binding schedule for each 15-minute interval. The difference between the FMM schedule and the base schedule settles at that FMM's LMP.
2. **RTD (Real-Time Dispatch).** The 5-minute instruction. The difference between RTD and FMM settles at that RTD's LMP.
3. **Meter.** The difference between the meter and the RTD instruction is UIE (Uninstructed Imbalance Energy). It also settles at the RTD LMP.

The first two are IIE (Instructed Imbalance Energy). All three follow the same idea: correct the previous position at that run's price. There is no multiplier. According to BPA, these three charge codes (the line-item numbers on a settlement statement) carry roughly 70-80% of EIM settlement dollars.

Load and non-participating generation do not go through these layers. According to BPA, load settles at the hourly LAP (load aggregation point) price, and non-participating generation settles at its pNode.

EDAM is WEIM's day-ahead extension. It went live with PacifiCorp on 2026-05-01 and with PGE on 2026-10-01. These dates come from press reports and search summaries. EDAM areas add a day-ahead layer. Its settlement text could not be read, so this lesson does not calculate it.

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

Here is how the markets differ. The table covers real time. Day-ahead is hourly in the first five markets and was not confirmed for CAISO and ERCOT.

| Market | Generator | Load in real time | Source |
|---|---|---|---|
| PJM | 5 minutes. An hourly meter is shaped with telemetry or state estimator data. If the two differ by more than 20% and more than 10 MWh, the hour is spread flat | Hourly MWh, spread flat across the 5-minute prices | M28 §1A.1. The rules entered in Rev. 79, 2018-04-01 |
| MISO | 5 minutes. `RES_LP_VOL` is telemetry volume adjusted to the meter | Hourly volume times hourly `RT_LMP_EN` | MS-OP-029 r59 D.1, D.25 |
| SPP | 5 minutes. Order of use: 5-minute meter, profiled hourly meter, state estimator | The same 5-minute quantity | Guide 3.1 §2.7.1 |
| NYISO | RTD interval, with duration entered in seconds | RTD interval by Load Zone | MST §4.5.2-3 |
| ISO-NE | 5 minutes. The same 20% and 10 MW test | 5 minutes for a Load Asset with 5-minute metering. Spread flat for hourly metering | MR1 III.3.2.1.1 |
| ERCOT | 15 minutes | Not confirmed | IMM 2025, PDF p. 27 |
| CAISO | According to BPA, FMM $q/4$, RTD $q/12$ | Not confirmed. According to BPA, EIM load settles at the hourly LAP | BPA 2018, pp. 95-96 |

This is how the duration term looks in tariff language. The signs differ too.

| Market | Written as | Sign |
|---|---|---|
| MISO | `RT_ASM_NXE_CPN` $=\sum_i[(NXE_i+SCHD\_OFFSET\_VOL)\,RT\_LMP\_EN\_INT/12](-1)+\dots$ | Charge positive, supply negative |
| SPP | `#RtEnergy5minAmt` $=RtLmp5minPrc\times[\dots]/12$ | Charge positive, payment negative |
| NYISO | $(\min(AE_{iu},RTS_{iu})-DAS_{hu})\times LBMP^{RT}_{iu}\times S_i/3600$. If LBMP is negative or during a reserve pickup, $AE_{iu}$ replaces the $\min$ | Credit positive |

The $\min$ in NYISO limits what overgeneration is paid. The details are in the lesson "The cost of failing to follow dispatch".

### ERCOT: structure, not an equation

The full equation is in Nodal Protocols §6.6. That text could not be read, so the lesson gives no formula for ERCOT. The confirmed structure is:

- The Settlement Point Price is built every 15 minutes from SCED LMPs and is in \$/MWh.
- The price is published for Resource Nodes, Load Zones and Trading Hubs.
- According to summaries of training decks, a Load Zone has a second term with an energy-weighted price (`RTSPPEW`). So "MWh times the 15-minute price" is not a general rule.
- Real-time ancillary service settlement was also designed by product, on the 15-minute interval. This too comes from secondary sources.

::: dikkat
**These numbers are not the ERCOT equation.** They are illustrative. The time-weighted average and equal durations are assumptions. They only show what a single 15-minute price loses.

Let the three SCED prices be \$25, \$40 and \$310, for an average of **\$125.00**. A flat 10 MWh earns \$1,250.00, and paying each five minutes at its own price gives the same result. If the same 10 MWh is produced as 0, 3, 7 MWh, ramping into the spike, its five-minute value is **\$2,290.00**, yet the payment stays at \$1,250.00. The difference is \$1,040.00. That is the $T\operatorname{cov}(q,\lambda)$ term in the formula: with the MW series 0, 36, 84 the covariance is 4,160.00, times 0.25 hours.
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
| $q^{BS}$ | Base schedule | MW | BPA 2018, pp. 95-96 |
| $q^{FMM}$ | 15-minute market schedule | MW | BPA 2018, pp. 95-96 |
| $q^{RTD}_i$ | 5-minute dispatch | MW | BPA 2018, pp. 95-96 |
| $q^{meter}_i$ | Metered output | MW | BPA 2018, pp. 95-96 |
| $\lambda^{FMM}$, $\lambda^{RTD}_i$ | That run's LMP | \$/MWh | BPA 2018, pp. 95-96 |
| 4 and 12 | Convert MW to MWh: 4 and 12 intervals per hour | 1/hour | BPA 2018, pp. 95-96 |
| $IIE^{FMM}$ | CC 64600 | \$ | BPA 2018, p. 75; BPA May 2022, p. 39 |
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

The CC 6046 limit, where $L$ is the customer's size (MW):

$$Limit=\max(0.05\,L,\ 2\ \text{MW})$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $Meter_h$, $BS_h$ | Hourly meter and base schedule | MWh | BPA load file, 2022 |
| $\lambda^{LAP}_h$ | `HourlyRTMLAPPrice` | \$/MWh | BPA load file, 2022 |
| $Amount_h$ | Customer share through CC 64750 | \$ | BPA load file, 2022 |
| $Limit$ | Limit on daily average absolute UIE | MW | BPA May 2022, p. 31 |

CC 6045 and CC 6046 come from BPA's customer walkthrough. The Balancing Test compares the sum of base schedules and interchange with the hourly demand forecast. If the BA fails the test and the customer contributed to the failure, a CC 6045 charge follows. If the BA passes and the customer's daily average absolute UIE is below the limit, a CC 6046 credit follows. The slide does not say what the 5% is a percentage of. Reading $L$ as a schedule or a meter value is an interpretation.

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

1. PJM test: meter 100 MWh, telemetry 130 MWh. The gap is 30 MWh. That is 30% of the meter and 23.1% of the telemetry. Both thresholds are crossed, so the hour is spread flat.
2. Meter 30 MWh, telemetry 38 MWh. The gap is 8 MWh. The percentage threshold is crossed (26.7% or 21.1%), but the 10 MWh threshold is not. The shape stays. The test works with "and".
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
3. CC 6046 limit: 2.0 MW for a 20 MW customer, 5.0 MW for a 100 MW customer, 20.0 MW for a 400 MW customer. A 100 MW customer with a daily average absolute UIE of 4 MW is under the limit.
:::

::: dikkat
**The WEIM calculation does not come from the CAISO tariff.** CAISO's servers could not be reached from this network. The formulas come from BPA's 2018 deck, the codes from its 2022 repeat, and BPA's customer files. BPA is a participant, not the rule-maker. The rule may have changed in the tariff.

**The sign depends on the document.** In BPA's deck, positive is a credit. In BPA's customer file, negative is a payment. Check a document's sign convention before comparing amounts.

**UIE can look like zero on the first statement.** According to BPA's 2022 walkthrough, if the meter has not arrived by T+7B (7 business days after the trade date), CAISO fills the blank with Total Expected Energy. UIE comes out small or zero, and the real value arrives in the T+70B recalculation. A small UIE on the T+7B statement does not prove the instructions were followed.

**"The US pays every interval at its own price" is half true.** It holds for generators in five markets. PJM and MISO load pays the hour's average. SPP and NYISO load settles by interval. ISO-NE depends on the meter.
:::

## Where to find it in the data

::: veri
| System | Interval price | Hourly or higher-level price | Fields and notes |
|---|---|---|---|
| PJM Data Miner 2 | `rt_fivemin_hrl_lmps` | `rt_hrl_lmps` | Node is `pnode_id`. Moves to the archive after 186 days and 731 days |
| MISO | Weekly `YYYYMMDD_5MIN_LMP.zip` | `YYYYMMDD_rt_lmp_final.csv` | The hourly file has columns `HE 1` - `HE 24`. You cannot rebuild a generator's `RT_LMP_EN_INT` from it |
| ISO-NE | `lmp_5min_YYYYMMDD_HH-HH.csv` | `lmp_rt_final_YYYYMMDD.csv` | `Locational Marginal Price` |
| ERCOT | `NP6-788-CD`, every SCED | `NP6-905-CD`, 15 minutes, `/np6-905-cd/spp_node_zone_hub` | `settlementPoint`, `deliveryInterval`, `settlementPointPrice`. Display duration 5 and 7 days |
| ERCOT meter | `/np3-965-er/60_sced_smne_gen_res` | | After 60 days, 15-minute Settlement Metered Net Energy by resource, filter `resourceCode` |
| CAISO FMM | OASIS `PRC_RTPD_LMP`, run `RTPD` | | `LMP_TYPE`: `LMP`, `MCE`, `MCC`, `MCL`, `MGHG` |
| CAISO RTD | OASIS `PRC_INTVL_LMP`, run `RTM` | | Same. Corrections are in a separate report: `PRC_CORR_GRP` |
| WEIM statement | CC 64600, 64700, 64750 | | Private to the participant, not public data |

**Access, 2026-11-01.** ERCOT returned 403, CAISO's servers did not resolve in DNS, and the PJM API did not open either. The ERCOT and CAISO fields above come from API documentation and gridstatus code and were not tested against live rows.

Rebuilding a WEIM amount takes two series: FMM and RTD. Each run also publishes forward-looking advisory intervals: 4-7 in the FMM, 9-13 in RTD. A stored advisory value is not a binding price.
:::
