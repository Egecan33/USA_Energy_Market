---
id: lmp-dogrulama
track: veriye-dokunma
title: "Validate an LMP file yourself"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§4.3 (ex-post uzlaştırma); §5.1.1, denklem 5-1 ile 5-11; §9.1.5.1 (saatlik ortalama, eksik aralık), PDF s. 321; PDF s. 37 ve 209 (EST ve EPT)"
    date: "2026-09-30"
  - title: "MISO BPM-005 Market Settlements, r29 ve MS-OP-029 r61"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "§2, §2.20.5 (S7, S14, S55, S105); RT_ASSET_EN_HR ve RT_LMP_EN, PDF s. 190, 193; RES_LP_VOL, D.1, D.25; FTR, C.1"
    date: "2026-11-11"
  - title: "ISO-NE Market Rule 1"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.5(a), III.2.5(b), III.3.2.1.1"
    date: "2026-11-01"
  - title: "PJM Manual 28: Operating Agreement Accounting"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "Rev. 105, §1A, §1A.1, PDF s. 18 (yük, saatlik MWh); §3.9, §12.1 (sayaç düzeltmesi)"
    date: "2026-12-01"
  - title: "PJM Manual 6: Financial Transmission Rights, Rev. 35"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf"
    section: "§6.1, §8.3"
    date: "2026-09-24"
  - title: "NYISO Market Administration and Control Area Services Tariff (MST), yayım 2026-12-07"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§2.18 (Reference Bus), §17.1.1 (LBMP), §4.5.2-3 (RTD aralığı)"
    date: "2026-09-16"
  - title: "EIA: NYISO 5 dakikalık bölge fiyatları, 2025 1. ve 2. çeyrek"
    url: "https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_rt_5min_zones_2025Q1.csv"
    section: "11 bölge için LMP, Congestion, Loss. İkinci çeyrek dosyası 2025Q2 adıyla, 2025-06-23'e kadar"
    date: "2025-06-24"
  - title: "EIA: PJM 5 dakikalık hub fiyatları, 2025 1. çeyrek"
    url: "https://www.eia.gov/electricity/wholesalemarkets/csv/pjm_lmp_rt_5min_hubs_2025Q1.csv"
    section: "12 hub için LMP, Energy, Congestion, Loss"
    date: "2025-06-24"
  - title: "EIA: CAISO 5 dakikalık trading hub fiyatları, 2025 1. çeyrek"
    url: "https://www.eia.gov/electricity/wholesalemarkets/csv/caiso_lmp_rt_5min_zones_2025Q1.csv"
    section: "NP-15, SP-15, ZP-26 için LMP, Energy, Congestion, Loss"
    date: "2025-06-24"
  - title: "SPP Integrated Marketplace Protocols 121"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§4.5.3.1"
    date: "2026-11-03"
  - title: "SPP Markets Public Data Guide and Samples v36.1"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "Örnek dosya DA-LMP-B-202601300100.csv"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.7.1"
  - title: "FERC Order 825, 81 FR 42882"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf"
    section: "Uzlaştırma ve dağıtım aralığının eşlenmesi"
    date: "2016-06-30"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP6-788-CD, NP6-787-CD, NP6-905-CD, NP6-86-CD"
    date: "2026-12-04"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 27 (15 dakikalık uzlaştırma), CRR ödemesi, basılı s. 59-60"
    date: "2026-06"
  - title: "Monitoring Analytics, 2025 State of the Market Report for PJM"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec11.pdf"
    section: "Section 11 (yük ağırlıklı referans, piyasa izleyicisi)"
  - title: "Grid Status, LMP Dataset Overviews"
    url: "https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md"
    section: "NYISO işareti, ERCOT tıkanıklık vekili, operatör bazında veri setleri"
  - title: "Grid Status OpenAPI"
    url: "https://api.gridstatus.io/openapi.json"
    section: "/block-pricing/{iso}, /constraints/.../shift-factors"
  - title: "gridstatus, açık kaynak istemci kodu (nyiso.py)"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/nyiso.py"
    section: "Congestion işaret çevirme"
  - title: "gridstatus, açık kaynak istemci kodu (miso.py)"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/miso.py"
    section: "Energy türetme, EST"
  - title: "gridstatus, açık kaynak istemci kodu (pjm.py)"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/pjm.py"
    section: "row_is_current, doğrulanmamış feed, arşiv sınırı"
  - title: "gridstatus, açık kaynak istemci kodu (ercot.py)"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/ercot.py"
    section: "Düzeltme raporları, tekrar eden saat"
  - title: "gridstatus CHANGELOG"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md"
    section: "2026 saat dilimi ve CappedLMP kayıtları"
  - title: "MISO public API, GetRealTimeFiveMinExPost"
    url: "https://public-api.misoenergy.org/api/MarketPricing/GetRealTimeFiveMinExPost/Current"
    section: "2026-12-28 07:00 EST, 2,660 düğüm; /Rolling ve GetLmpConsolidatedTable ile HE 7 etiketi"
    date: "2026-12-28"
  - title: "ISO-NE day-ahead LMP dosyası, 2026-11-02"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261102.csv"
    section: "28,968 satır, .H.INTERNAL_HUB HE18"
    date: "2026-11-01"
  - title: "ISO-NE day-ahead LMP dosyası, 2026-11-01"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261101.csv"
    section: "30,175 satır, 25 saat, 02X"
    date: "2026-11-01"
  - title: "ISO-NE day-ahead LMP dosyası, 2026-10-30"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261030.csv"
    section: ".H.INTERNAL_HUB HE18"
    date: "2026-12-28"
  - title: "ISO-NE beş dakikalık final LMP dosyası, 2026-10-15 HE18"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/5min-rt-final/lmp_5min_20261015_17-18.csv"
    section: "Location ID 4011 (.I.ROSETON 345 1), üç düzeltilmiş aralık"
    date: "2026-12-28"
  - title: "ISO-NE beş dakikalık prelim LMP dosyası, 2026-10-15 HE18"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/5min-rt-prelim/lmp_5min_20261015_17-18.csv"
    section: "Location ID 4000, 12 aralık"
    date: "2026-11-01"
  - title: "ISO-NE real-time saatlik final LMP dosyası, 2026-10-15"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/rt-lmp/lmp_rt_final_20261015.csv"
    section: "HE18"
    date: "2026-11-01"
  - title: "MISO day-ahead ex-post LMP dosyası, 2026-11-01"
    url: "https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv"
    section: "2,628 düğüm, INDIANA.HUB HE 18"
    date: "2026-11-01"
  - title: "MISO day-ahead ex-ante LMP dosyası, 2026-11-01"
    url: "https://docs.misoenergy.org/marketreports/20261101_da_exante_lmp.csv"
    section: "INDIANA.HUB HE 18"
    date: "2026-11-01"
  - title: "MISO day-ahead ex-post LMP dosyası, 2026-10-30"
    url: "https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv"
    section: "INDIANA.HUB ve EAI.WSTMMP.ARR, HE 18"
    date: "2026-11-01"
quiz:
  - q: "A MISO file has three nodes from the same hour. X: LMP 52.10, MCC -3.20, MLC 0.85. Y: LMP 61.40, MCC 6.00, MLC 0.95. Z: LMP 58.00, MCC 2.00, MLC 0.55. What do you make of these rows?"
    choices: ["All three are consistent, because every row has a positive LMP", "X and Y give the same energy price and Z is 1.00 off, so Z may come from another hour or version", "Y is off, because it has the largest MCC", "Z has no error, because a MISO file has no MEC row"]
    answer: 1
    why: "The energy component is LMP - MCC - MLC: X 54.45, Y 54.45, Z 55.45. In MISO every node must give the same MEC in the same interval. In the real 2,628-node file HE18 yields a single value. A gap of 1.00 is not rounding. Rounding moves the result by 0.02 at most."
  - q: "Two nodes in the same hour. Sink: LMP 78, MCC 30, MLC -2. Source: LMP 58, MCC 5, MLC 3. What does a 10 MW FTR from source to sink pay for that hour?"
    choices: ["200 dollars, because the LMP difference is 20", "250 dollars, because the congestion difference is 25", "50 dollars, because the loss difference is 5", "780 dollars, because the sink price is 78"]
    answer: 1
    why: "An FTR pays only the day-ahead congestion difference: 10 × (30 - 5) = 250. The LMP difference is 20, because the loss difference of -5 is also inside it: 25 - 5 = 20. PJM Manual 6 says plainly that FTRs do not hedge losses. Checking an FTR calculation against the LMP column is therefore off by 50 dollars. In ERCOT a CRR (the name for an FTR there) pays the full day-ahead price difference between the two points, according to the market monitor."
  - q: "In MISO the first six intervals of an hour are 30 dollars/MWh and the last five are 90 dollars/MWh. The seventh interval is missing. What is the hourly price under MISO's rule?"
    choices: ["55.00", "57.27", "57.50", "60.00"]
    answer: 2
    why: "BPM-002 §9.1.5.1 splits a missing interval between its two neighbors, so the sixth and the eighth interval count 7.5 minutes each. The price is (32.5 × 30 + 27.5 × 90) / 60 = 57.50. Dropping the missing interval and averaging the 11 values gives 57.27, which is wrong. Giving all the weight to one neighbor gives 55.00 or 60.00. That happens only at the edge of an hour."
  - q: "In PJM a unit produces 0 MW in ten intervals of the hour and 120 MW in the last two. The price is 40 dollars/MWh in the ten intervals and 400 dollars/MWh in the two. Working from the hourly file gives 20 MWh × 100 = 2,000 dollars. What is the actual five-minute payment, and what is the gap?"
    choices: ["2,000 dollars, no gap", "8,000 dollars, a gap of 6,000 dollars equal to the covariance of MW and price", "24,000 dollars, a gap of 22,000 dollars", "4,000 dollars, a gap of 2,000 dollars"]
    answer: 1
    why: "Payment = 2 × 120 × 400 / 12 = 8,000 dollars. The 6,000-dollar gap equals the covariance: Pay5min - Payhourly = cov(q, price). For a flat load the covariance is zero, so a flat 100 MW load pays 10,000 dollars either way. The hourly file checks load, not generators."
  - q: "2026-11-01 is the day daylight saving time ends. Which ISO-NE hour label covers the same minutes as MISO's HE 2 column?"
    choices: ["01", "02", "02X", "03"]
    answer: 2
    why: "MISO writes EST all year: HE 2 = 01:00-02:00 EST = 06:00-07:00 UTC. ISO-NE writes local time. Label 02 is 01:00-02:00 EDT, which is 05:00-06:00 UTC. The repeated hour is 02X and falls on 01:00-02:00 EST. Convert the column with int(hour) and the 02X row either throws an error or gets mixed up with 02."
---

An LMP (locational marginal price) file is where almost every calculation in the US power market starts. Bill checks, FTR (financial transmission right, a financial right written on the congestion difference) valuation and DART (day-ahead minus real-time) analysis all rest on these rows. But one interval has several numbers: ex-ante, ex-post, preliminary, final and corrected. Each ISO (independent system operator) writes the hour, the sign and the columns its own way. You cannot re-solve the ISO's optimization, because the shift factors are not in these files. The file still gives itself away. It carries identities: the components must add up to the total, the energy component must come out the same across nodes, and the average of 12 five-minute prices must give the hourly price. This lesson builds eight tests in order and runs them on real files.

## How it works

A test does not ask whether a price is right. You cannot answer that from outside. It asks whether the file holds the equalities its own definition requires. When it does not, the problem is usually not at the ISO but in how you read the file: the wrong column, the wrong version, the wrong hour.

**Test 1, coverage and time.** The row count must equal the number of locations times the number of hours. The hour label must be converted to UTC. Missing days, duplicate rows and shifted hours get caught here.

**Test 2, the identity.** The LMP is the sum of its components. Take the difference on every row. A residual far from zero means the columns are mixed up.

**Test 3, one energy value.** The energy component is the same at every node in an interval. If the file has no energy column, derive it from the LMP. A second value means two different hours or versions have been mixed together. SPP is the exception, because there the energy component splits by balancing area.

**Test 4, the difference.** In the LMP difference between two nodes, the sink (withdrawal point) and the source (injection point), energy drops out. What is left is the congestion difference plus the loss difference. This difference does not change when the reference changes. An FTR pays on the congestion part of this difference only.

**Test 5, the sign.** Do not assume the sign of the congestion column; test it. Test 3 does this: the wrong sign produces different energy values across nodes.

**Test 6, the duals.** If you know the model's solution, you rebuild the LMP from the dual values. You can do this test fully on a toy model. On a real file you can only do half of it, because shadow prices are published but shift factors are not in the files read in this lesson.

**Test 7, time aggregation.** The hourly real-time price is the time-weighted average of the five-minute prices. But who pays which price is a separate question. The hourly file checks load, not generators.

**Test 8, the version.** Two files for the same interval can give different numbers and both be correct. Do not compare two sources before you know which number moves money. A meter correction changes the statement (settlement statement) amount and does not show up in the price file.

## Calculation

::: formul
$$N_{beklenen}=L\times H,\qquad t^{UTC}_{start}=d+(h-1)\ \text{h}+5\ \text{h}\ \ (\text{MISO})$$

$$\varepsilon_{i,t}=LMP_{i,t}-\big(E_t+MCC_{i,t}+MLC_{i,t}\big),\qquad \lvert\varepsilon_{i,t}\rvert\le 4\times 0.005=0.02$$

$$\widehat{E}_{i,t}=LMP_{i,t}-MCC_{i,t}-MLC_{i,t},\qquad \max_i\widehat{E}_{i,t}-\min_i\widehat{E}_{i,t}\approx 0$$

$$LMP_{d}-LMP_{r}=(MCC_{d}-MCC_{r})+(MLC_{d}-MLC_{r}),\qquad TA_h=q\,\big(C^{DA}_{d,h}-C^{DA}_{r,h}\big)$$

$$LMP_i=\lambda-\sum_k S_{i,k}\,\mu_k+MLC_i,\qquad \mu=\frac{MCC_i-MCC_j}{S_j-S_i}\ \ (\text{single binding constraint})$$

$$\lambda^{(w)}=\sum_j w_j\,LMP_j,\qquad CR=\sum_i LMP_i\,d_i-\sum_i LMP_i\,g_i=\sum_k\mu_k F_k$$

$$LMP^{RT}_{hour}=\frac{\sum_{y}\tau_y\,LMP_y}{\sum_{y}\tau_y}$$

$$\text{Pay}^{5\min}=\frac{1}{12}\sum_{i=1}^{12}q_i\lambda_i,\qquad \text{Pay}^{\text{hourly}}=\bar q\,\bar\lambda,\qquad \text{Pay}^{5\min}-\text{Pay}^{\text{hourly}}=\operatorname{cov}(q,\lambda)$$

$$\text{Incremental}_v=\text{Amount}_v-\text{Amount}_{v-1}$$
:::

The $0.02$ bound is not a rule. It is the upper bound of rounding. If each of the four numbers is rounded to two decimals, each moves by $0.005$ at most. In the four-decimal SPP file the bound is $0.0002$. $N_{beklenen}$ is the expected row count. The CR equality holds in the lossless case with the line at its limit.

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $L$, $H$ | Number of locations, number of hours in the day (23, 24 or 25) | count | Live file count |
| $d$, $h$ | Date and MISO hour ending | date, hour | MISO file header "Eastern Standard Time (EST)", BPM-002 PDF p. 37 |
| $LMP_{i,t}$ | Price at node $i$, interval $t$ | \$/MWh | BPM-002 equation 5-1; ISO-NE III.2.5(a); NYISO MST §17.1.1 |
| $E_t$, $\lambda$ | Energy component. MEC in MISO and SPP, System Energy Price in PJM, $\lambda_R$ in NYISO | \$/MWh | BPM-002 equations 5-1, 5-2, 5-9 |
| $MCC_{i,t}$ | Marginal congestion component | \$/MWh | BPM-002 equation 5-7; SPP Protocols §4.5.3.1 |
| $MLC_{i,t}$ | Marginal loss component | \$/MWh | BPM-002 equations 5-5, 5-6; NYISO MST §17.1.1 |
| $\varepsilon_{i,t}$ | Identity residual | \$/MWh | Test definition |
| $\widehat{E}_{i,t}$ | Energy component derived from the row | \$/MWh | gridstatus `miso.py`: `df["Energy"] = df["LMP"] - df["Loss"] - df["Congestion"]` |
| $TA_h$ | FTR target allocation for one hour | \$ | PJM M06 §8.3 |
| $q$ | FTR size | MW | PJM M06 §8.3 |
| $C^{DA}_{d,h}$, $C^{DA}_{r,h}$ | Day-ahead congestion price at the sink and source nodes | \$/MWh | PJM M06 §8.3 |
| $S_{i,k}$ | Shift factor: the flow on constraint $k$ from 1 MW injected at node $i$ | MW/MW | BPM-002 equation 5-7 |
| $\mu_k$ | Shadow price of constraint $k$ | \$/MWh | BPM-002 equation 5-7 |
| $w_j$ | Reference weight, summing to 1 | unitless | BPM-002 equation 5-9 |
| $CR$ | Congestion revenue for one interval | \$/h | Derivation, lossless case |
| $d_i$, $g_i$, $F_k$ | Load, generation, limit of the binding constraint | MW | Model input and output |
| $\tau_y$ | Length of interval $y$ | minutes | BPM-002 §9.1.5.1 |
| $q_i$, $\lambda_i$ | MW and price in interval $i$. $\bar q$ and $\bar\lambda$ are their averages | MW, \$/MWh | Settlement logic of Order 825, derivation |
| $\text{Amount}_v$ | Amount on statement version $v$ | \$ | MISO BPM-005 §2 |

The tests vary by market. The PJM, NYISO and CAISO servers could not be read from the test network on 2026-12-28. For these three the tests ran on EIA's copies of their five-minute prices, January to March 2025.

| Market | Tests 2 and 3 | Test 7 | Time |
|---|---|---|---|
| ISO-NE | All four columns are in the file. One energy component per hour across 1,207 locations | "integrated", III.2.5(b). The 5-minute label is the interval start: 17:00 through 17:55 | Local time, repeated hour `02X` |
| MISO | No MEC row; derive it with $\widehat{E}$ | Time-weighted. A missing interval's weight is split between its neighbors in the same hour. The 5-minute label is the interval end: 00:05 through 01:00 | EST all year, while gate times are EPT |
| PJM | `total_lmp` = system energy + congestion + marginal loss. It holds for 12 hubs in 25,908 intervals, with one energy value per interval. The reference is load-weighted, not a fixed location (market monitor) | Generators settle on 5 minutes. Load spreads hourly MWh flat across the five-minute intervals | UTC field `datetime_beginning_utc` |
| SPP | All four columns are in the file. MEC is by Balancing Authority Area, so run test 3 within an area | Generators and load settle on 5 minutes | `GMTIntervalEnd` |
| NYISO | Posted congestion has the opposite sign: LBMP = energy + loss - posted congestion | RTD (Real-Time Dispatch) interval. The amount is computed by the second with $S_i/3600$, so the divide-by-12 assumption may not hold | `Time Zone` column |
| ERCOT | The LMP report has no component fields, so tests 2 and 3 cannot be run | 15-minute settlement: §6.6.1.1 of the Nodal Protocols averages the SCED prices over the quarter hour. See [Five minutes, fifteen minutes and WEIM settlement layers](#ders-uzlasma-araligi); no test is written here | `DSTFlag`, `repeatHourFlag` or `repeatedHourFlag`, depending on the report |
| CAISO | LMP = MCE + MCC + MCL + MGHG, four parts: energy, congestion, loss and greenhouse gas. EIA's copy has the first three for three trading hubs, and they add up in all 25,853 intervals | Not covered here | `INTERVALSTARTTIME_GMT` |

NYISO's reversed sign is in the posted column, not in the tariff. The tariff writes $\gamma_i=\lambda_R+\gamma_{Li}+\gamma_{Ci}$. EIA's copy of the posted prices keeps the posted sign, and Step 6 tests it.

**Aggregator calculations.** An aggregator such as Grid Status (a service that collects data and converts it to one format) calculates some columns itself. These columns are not operator numbers.

| Column | Calculation | What it means |
|---|---|---|
| NYISO `Congestion` | `df["Congestion"] *= -1`, then Energy = LMP - Loss - Congestion | Undo this flip when joining with the raw file |
| MISO `Energy` | LMP - Loss - Congestion | Derived, but the same definition as the operator's MEC |
| PJM unverified 5-minute `system_energy_price_rt` | `total_lmp_rt` - `congestion_price_rt` - `marginal_loss_price_rt` | The feed has no energy column, so test 3 on this feed checks a derived number |
| ERCOT congestion | Location price - hub price, ignoring losses | A proxy. If the node is 35 and the hub 30, it shows +5, which is not an operator component |
| ERCOT `CappedLMP` | Since 2026-08-28 the bus LMP report carries a capped and an uncapped value (NPRR1290, NPRR1323) | The two differ only when the price would exceed the Value of Lost Load |
| Block pricing | Time-weighted average for the block, with `MTD` and DART dataset IDs | Test 7 logic at day and month scale |
| Shift factor | Mean, max, min or median from the `linear_estimated_shift_factors` table | A Grid Status estimate; do not use it as an operator value in test 6 |

Pulling data has numbers too. In CAISO one year is 12 requests in 31-day windows, and with a 5-second wait it takes at least 60 seconds before transfer. In EIA, 8,760 rows at 5,000 rows a page is 2 pages. In PJM, for dates older than 186 days for 5-minute data and 731 days for hourly data, the location filter does not run on the server, so the whole dataset downloads first.

## Example

::: ornek
**The price rows are real. The ISO-NE and MISO files were first downloaded on 2026-11-01, and every number was recomputed on 2026-12-28. The live MISO rows are from 2026-12-28, and the NYISO rows are from EIA's 2025 file. The SPP numbers come from a sample file with test data. Quantities and rows marked "illustrative" or "hypothetical" are examples.**

**Step 1, coverage (test 1).** The ISO-NE day-ahead file has 1,207 locations:

| File | Hours | Expected | In the file |
|---|---:|---:|---:|
| `WW_DALMP_ISO_20261102.csv` | 24 | $1{,}207\times 24=28{,}968$ | 28,968 |
| `WW_DALMP_ISO_20261101.csv` | 25 | $1{,}207\times 25=30{,}175$ | 30,175 |

The 1,207 extra rows in the second file are not duplicates. Clocks fell back that day, and the file has the labels `01, 02, 02X, 03`. The hub prices are 40.33, 37.10, 39.49 and 39.33. In MISO both files have 24 columns, because MISO writes EST. MISO's 2,628 nodes, with an `LMP`, `MCC` and `MLC` row per node, make $2{,}628\times 3=7{,}884$ rows. On the fall-back day there are 300 five-minute intervals instead of 288, and 100 fifteen-minute intervals instead of 96.

**Step 2, convert the hour (test 1).** MISO HE 18, 2026-07-15: start $17+5=22{:}00$ UTC, end 23:00 UTC. That is 18:00-19:00 EDT, so in summer MISO HE 18 and ISO-NE HE 19 are the same hour. MISO HE 2, 2026-11-01: 06:00-07:00 UTC, that is 01:00-02:00 EST. In ISO-NE this hour is labeled `02X`.

**Step 3, the identity (test 2).** ISO-NE, `.H.INTERNAL_HUB`, HE18:

| File | Energy | Congestion | Loss | Sum | LMP | $\varepsilon$ |
|---|---:|---:|---:|---:|---:|---:|
| DA 2026-11-02 | 67.85 | 0.01 | 0.62 | 68.48 | 68.48 | 0.00 |
| DA 2026-10-30 | 39.97 | 0.01 | 0.37 | 40.35 | 40.35 | 0.00 |

Across all 28,968 rows the largest residual was $1.3\times10^{-14}$. That is floating-point noise, so do not use `==`; compare against a tolerance. SPP's published sample file passes the same test, but this file, dated 2026-01-30, holds test data: $26.9317+0.2877+22.5090=49.7284$. Across 215,928 bus rows the residual never reaches 0.0001.

**Step 4, one energy value (test 3).** The MISO file has no MEC row, so we derive it:

| File, interval | Node | LMP | MCC | MLC | $\widehat{E}$ |
|---|---|---:|---:|---:|---:|
| DA ex-post 10-30, HE18 | `INDIANA.HUB` | 77.34 | 6.47 | 1.14 | 69.73 |
| DA ex-post 10-30, HE18 | `EAI.WSTMMP.ARR` | 109.48 | 42.40 | -2.65 | 69.73 |
| DA ex-post 11-01, HE18 | `INDIANA.HUB` | 68.36 | 5.72 | 1.90 | 60.74 |
| RT 12-28, 07:00 EST | `INDIANA.HUB` | 19.32 | 0.10 | 1.23 | 17.99 |
| RT 12-28, 07:00 EST | `ARKANSAS.HUB` | 17.61 | 0.06 | -0.44 | 17.99 |
| RT 12-28, 07:00 EST | `MINN.HUB` | 16.00 | -0.33 | -1.66 | 17.99 |

The two nodes of 10-30 are \$32.14 apart, yet the energy component is the same. The 2,628 nodes in the 11-01 file give a single value for HE18: 60.74. The 10-30 file also gives a single value, 69.73, and so do all 2,660 nodes of the live interval, 17.99. In SPP the same test gives two clusters. In the sample file the east is 26.9317 or 26.9318 and the west 23.4504 or 23.4505, about 3.48 \$/MWh apart. The movement in the fourth decimal is rounding.

**Step 5, the difference and the FTR (test 4).** 10-30 HE18, source `INDIANA.HUB`, sink `EAI.WSTMMP.ARR`:

- LMP difference: $109.48-77.34=32.14$.
- Congestion difference: $42.40-6.47=35.93$.
- Loss difference: $-2.65-1.14=-3.79$.
- Sum: $35.93-3.79=32.14$. Energy difference 0.00. The test passes.

An illustrative 100 MW FTR pays $100\times35.93=$ \$3,593 for that hour. Work the same position from the LMP column and you get \$3,214. The \$379 between them is the loss part, and an FTR does not hedge losses. That rule is written in PJM M06 §6.1. MISO also pays on the DA MCC difference.

**Step 6, the sign (test 5).** Two NYISO zones, 2025-02-27, 10:25 to 10:30 Eastern, from EIA's copy:

| Zone | LBMP | Losses | Posted congestion | Right: LBMP - loss + posted | Wrong: LBMP - loss - posted |
|---|---:|---:|---:|---:|---:|
| New York City | 57.57 | 2.29 | -9.37 | 45.91 | 64.65 |
| Long Island | 37.78 | 1.79 | 9.92 | 45.91 | 26.07 |

The right sign gives 45.91 in both zones. The wrong sign gives 64.65 and 26.07. One row does not prove the sign; two rows do. The same test over all 11 zones, from 2025-01-01 to 2025-06-23, covers 37,327 intervals in which congestion differs by at least 5 cents. The right sign agrees within 2 cents in every one, the wrong sign in none. Grid Status shows the first row as Congestion +9.37, Energy 45.91.

**Step 7, the duals (test 6, illustrative model).** A triangle with equal reactances. Unit A at bus 1, \$20, 500 MW. Unit B at bus 2, \$40, 300 MW. Load is 100 MW at bus 2 and 300 MW at bus 3. Line 1-3 has a 200 MW limit. With bus 3 as the reference, the shift factors are 2/3, 1/3 and 0. The code solves two separate problems, the bus-balance duals and the ISO form, and they give the same result: $g=(300,100)$, $\mu=60$, $\lambda=60$.

$$LMP_1=60-\tfrac23(60)=20,\qquad LMP_2=60-\tfrac13(60)=40,\qquad LMP_3=60-0=60$$

| Reference | Energy | MCC 1 | MCC 2 | MCC 3 | LMP | MCC 3 - MCC 1 |
|---|---:|---:|---:|---:|---|---:|
| Bus 3 | 60 | -40 | -20 | 0 | 20, 40, 60 | 40 |
| Bus 1 | 20 | 0 | 20 | 40 | 20, 40, 60 | 40 |
| Load-weighted (0, 0.25, 0.75) | 55 | -35 | -15 | 5 | 20, 40, 60 | 40 |

Apply three checks:

- Is the difference independent of the reference? The last column is 40 in all three rows.
- Does $\mu$ come back out? $\mu=(MCC_2-MCC_1)/(S_1-S_2)=20/(1/3)=60$.
- Does the money balance? Load pays \$22,000 and generators receive \$10,000. The gap is \$12,000, which is $\mu F=60\times200$.

The last check has an FTR side. In a triangle with 900 MW of load (bus 1 \$20, bus 2 \$40, load at bus 3, line 1-3 limit 500 MW), the FTR set is 600 MW 1→3 and 300 MW 2→3. The target allocation is \$30,000 and the rent is also \$30,000. If the limit drops to 400 MW, the LMPs stay at 20, 40 and 60, but the rent becomes $60\times400=$ \$24,000. The funding ratio is $24{,}000/30{,}000=0.8$. The price file can be right and the FTR can still be underpaid.

**Step 8, the hourly price (test 7).** ISO-NE hub, 2026-10-15, HE18. File `lmp_5min_20261015_17-18.csv`, labels 17:00 through 17:55:

74.84, 64.17, 62.56, 64.44, 90.14, 96.24, 96.24, 95.40, 101.92, 104.73, 99.57, 83.78

The sum is 1,034.03. Each interval is 5 minutes, so the time-weighted average reduces to the simple average: $1{,}034.03/12=86.1692$. The published hourly final is 86.17. The gap is 0.0008, which is rounding. Across 1,207 locations the average gap is 0.004, and 1,206 are within one cent. The exception is the Roseton interface with New York (`.I.ROSETON 345 1`), which is 0.74 off. The cause is the version: this five-minute file is prelim and the hourly file is final. In the final five-minute file, Roseton's congestion is 2.96 lower in three intervals, and $3\times2.96/12=0.74$. With that file all 1,207 locations agree within one cent. The last cent is rounding: ISO-NE averages and rounds energy, congestion and loss separately, then adds them. Done that way, all 1,207 prices match exactly.

**Step 9, a missing interval (test 7, hypothetical).** If the ninth interval (101.92) of the same hour were missing:

| Method | Calculation | Result | Gap from the full hour |
|---|---|---:|---:|
| MISO: 95.40 and 104.73 count 7.5 minutes each | Put their average, 100.065, in place of the ninth, divide by 12 | 86.0146 | -0.1546 |
| Wrong: all the weight to the interval before (95.40) | Put 95.40 in place of the ninth, divide by 12 | 85.6258 | -0.5433 |
| Wrong: average of the remaining 11 values | Drop the missing row | 84.7373 | -1.4319 |

BPM-002 §9.1.5.1 gives the rule with an example: if 12:25 is missing, 12:20 and 12:30 count 7.5 minutes each. One neighbor takes the whole weight only at the edge of an hour. If 13:00 is missing, 12:55 counts ten minutes. A pandas `mean()` call silently produces the third row.

**Step 10, who pays which price (test 7).** The same 12 prices. An illustrative generator delivers 0 MW in the first six intervals and 100 MW in the last six, 50 MWh in total.

- Five-minute payment: $\tfrac{1}{12}\sum q_i\lambda_i=$ \$4,847.00. That works out to 96.94 \$/MWh.
- Working from the hourly file: $50\times86.1692=$ \$4,308.46.
- The gap is \$538.54, the same as $\operatorname{cov}(q,\lambda)=538.54$.

For a flat 100 MW load both routes give \$8,616.92, because the covariance is zero when MW is constant. In PJM and MISO the hourly price is the price load pays. For a generator it is only a reference.

**Step 11, the version (test 8).** MISO day-ahead `INDIANA.HUB`, 2026-11-01 HE18: ex-ante 68.27, ex-post 68.36, a gap of 0.09. Across all node-hours the mean absolute gap is 0.045, the largest 2.53, and 63.4% of values differ. The two files are two separate pricing methods, not an error. Money moves on ex-post: "Cleared Day-Ahead Demand Bids are settled using the Day Ahead Ex Post LMPs" (MISO). That is why Steps 4 and 5 use the ex-post file.

The amount changes too. At a fixed price of \$40.00, an illustrative MISO generator:

| Statement | Meter MWh | Amount | Increment |
|---|---:|---:|---:|
| S7 | 96.0 | \$3,840.00 | \$3,840.00 |
| S14 | 96.0 | \$3,840.00 | \$0.00 |
| S55 | 99.0 | \$3,960.00 | \$120.00 |
| S105 | 98.5 | \$3,940.00 | -\$20.00 |

The increments must add up to the final amount: $3{,}840+0+120-20=3{,}940$. The price file does not show this table. A PJM meter correction does not use the hour's LMP either; it uses the monthly weighted average. Illustratively: tie +12 MWh × \$41.20, generation -4 MWh × \$38.75, total \$339.40.

**Step 12, the code.** This script was actually run:

```python
import csv, io, statistics as st, urllib.request

def rows(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    text = urllib.request.urlopen(req, timeout=90).read().decode(errors="ignore")
    return [r for r in csv.reader(io.StringIO(text)) if r and r[0] == "D"]

B = "https://www.iso-ne.com/static-transform/csv/histRpts/"
# Test 2 ve 3: özdeşlik ve tek enerji bileşeni
da = rows(B + "da-lmp/WW_DALMP_ISO_20261102.csv")
resid = max(abs(float(r[6]) - float(r[7]) - float(r[8]) - float(r[9])) for r in da)
energy = {}
for r in da:
    energy.setdefault(r[2], set()).add(r[7])
print(len(da), "satir", round(resid, 4), "kalan", {len(v) for v in energy.values()}, "enerji/saat")

# Test 7: 12 beş dakikanın ortalaması saatlik fiyatı veriyor mu
hourly = {r[3]: float(r[6]) for r in rows(B + "rt-lmp/lmp_rt_final_20261015.csv") if r[2] == "18"}
five = {}
for r in rows(B + "5min-rt-prelim/lmp_5min_20261015_17-18.csv"):
    five.setdefault(r[1], []).append(float(r[6]))
gaps = [abs(st.mean(v) - hourly[k]) for k, v in five.items() if k in hourly and len(v) == 12]
print(len(gaps), "lokasyon, ortalama fark", round(st.mean(gaps), 4), "1 cent icinde", round(sum(g <= 0.0101 for g in gaps) / len(gaps), 3))
print("hub", round(st.mean(five["4000"]), 4), hourly["4000"], len(five["4000"]))
```

```text
28968 satir 0.0 kalan {1} enerji/saat
1207 lokasyon, ortalama fark 0.004 1 cent icinde 0.999
hub 86.1692 86.17 12
```

The script's comments and printed labels are in Turkish: `satir` is rows, `kalan` residual, `enerji/saat` energy values per hour, `lokasyon, ortalama fark` locations and mean gap, `1 cent icinde` share within one cent.
:::

::: dikkat
**HTTP 200 does not mean data.** On 2026-12-28 ISO-NE returned 200 for `lmp_rt_final_20261227.csv`, and the body was "No data exists for this period." When there is no data, CAISO OASIS returns an XML ZIP instead of a CSV. In MISO a final file not yet published gives 404 `BlobNotFound`. On 2026-12-28 the 12-27 final file did not exist, but the prelim did. A MISO prelim file can disappear once the final arrives; for 12-20 only the final was left.

**The schema changes by file.** In the ISO-NE `lmp_5min` file the columns run `Location ID, Local Time, Energy Component, Congestion Component, Loss Component, LMP`. The `lmp_rt_final` file follows the day-ahead order, while `lmp_rt_prelim` writes `Date, Hour Ending, Location, LMP, Energy, Congestion, Loss`. `r[6]` is not the same field in every file. Read each file's first `H` row.

**The direction of the 5-minute label depends on the market.** In MISO the label is the interval end. On 2026-12-28, averaging the labels 06:05 through 07:00 gave MISO's own HE 7 price within 0.005 at all 316 nodes of its live table. The labels 06:00 through 06:55 missed by up to \$1.19. In ISO-NE the labels 17:00 through 17:55 are HE18. Test 7 catches a shifted hour on its own.

**A negative price is not an error.** The MISO 2026-11-01 ex-post file has 193 negative node-hours, the lowest -22.09. Do not filter them out.

**Who pays the hourly price depends on the market.** PJM spreads load flat under the rule "Revenue Data ... equal to the hourly submitted MWh value", and MISO settles load hourly with `RT_LMP_EN`. SPP and NYISO settle load by interval. In ISO-NE a Load Asset with a 5-minute meter settles by interval, and one with an hourly meter is spread flat. The sentence "the hourly price is only a reference" is true for generators and false for load.

**In ERCOT the LMP is not the settlement price.** `NP6-788-CD` is the LMP from each SCED (security-constrained economic dispatch, the ISO's five-minute dispatch solution) run. The settlement number is the `NP6-905-CD` Settlement Point Price. RTC+B went live on 2025-12-05: energy and reserves are co-optimized, and the ORDC adder that added a scarcity price is gone. So the series on either side of that date do not have the same structure.
:::

## Where to find it in the data

::: veri
Which test runs on which file:

| System | Report or feed | Fields | Tests |
|---|---|---|---|
| ISO-NE | `WW_DALMP_ISO_YYYYMMDD.csv`, `lmp_rt_final_YYYYMMDD.csv`, `lmp_rt_prelim_YYYYMMDD.csv`, `lmp_5min_YYYYMMDD_HH-HH.csv` | `Locational Marginal Price`, `Energy Component`, `Congestion Component`, `Marginal Loss Component`, `Hour Ending`, `Location ID`. The `Report generated` row gives the time the file was produced | 1, 2, 3, 4, 7 |
| MISO Market Reports | `YYYYMMDD_da_expost_lmp.csv`, `YYYYMMDD_da_exante_lmp.csv`, `YYYYMMDD_rt_lmp_prelim.csv`, `YYYYMMDD_rt_lmp_final.csv` | `Node`, `Type`, `Value` (`LMP`, `MCC`, `MLC`), `HE 1` through `HE 24` | 1, 3, 4, 8 |
| MISO public API | `GetRealTimeFiveMinExPost/Current`, `/Rolling` for the day so far | `CPNODE`, LMP, `MLC`, `MCC`, interval label in EST | 3, 7 |
| MISO, constraints | `YYYYMMDD_da_bc.xls` | Binding constraints | 6 |
| PJM Data Miner 2 (API key required) | `da_hrl_lmps`, `rt_hrl_lmps`, `rt_fivemin_hrl_lmps`, `rt_unverified_fivemin_lmps` | `total_lmp_da`, `system_energy_price_da`, `congestion_price_da`, `marginal_loss_price_da`, `row_is_current`, `datetime_beginning_utc`; `_rt` for real-time | 2, 3, 4, 7, 8 |
| SPP portal | `DA-LMP-SL-*.csv`, `RTBM-LMP-SL-*.csv`, by bus `RTBM-LMP-B-*` | `LMP`, `MLC`, `MCC`, `MEC`, `BAA`, `GMTIntervalEnd` | 2, 3 (within an area), 4 |
| NYISO MIS | `damlbmp`, `realtime` CSV | `LBMP ($/MWHr)`, `Marginal Cost Losses ($/MWHr)`, `Marginal Cost Congestion ($/MWHr)`, `Time Zone`. Prices only at the reference, zones, external interfaces and generator points | 2, 3, 5 |
| ERCOT Public API (key required) | `NP6-788-CD`, `NP6-787-CD`, `NP6-905-CD`, constraints `NP6-86-CD`, corrections NP4-197-M | `SCEDTimestamp`, `LMP`, `settlementPoint`, `settlementPointPrice`, `shadowPrice`, `SPPOriginal`, `SPPCorrected` | 1, 6 (half), 8 |
| CAISO OASIS | `PRC_LMP`, `PRC_RTPD_LMP`, `PRC_INTVL_LMP`, corrections `PRC_CORR_GRP` | `LMP_TYPE`: `LMP`, `MCE`, `MCC`, `MCL`, `MGHG`; `INTERVALSTARTTIME_GMT` | 1, 8 |
| Grid Status | `/datasets/{id}/audit`, `isone_lmp_real_time_5_min_prelim`, `_final`, `miso_lmp_real_time_5_min_ex_ante`, `_ex_post_prelim`, `_ex_post_final` | `number_of_datapoints`, unique timestamps, sub-series and publication counts | 1, 8 |

The PJM, NYISO and CAISO field names come from the gridstatus code. These systems' own files were not opened, only EIA's copies. EIA's files end on 2025-06-23. PJM rows are versioned in place, so if you do not use `row_is_current=true` you double count. The unverified feed does not support this filter.

If you want a single number, first find the `.H.INTERNAL_HUB` or `INDIANA.HUB` row by hand and compare it with the rows in this lesson. If your code cannot reproduce these rows, do not trust the rest of its output.
:::
