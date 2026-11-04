---
id: surum-saat-tuzaklari
track: veriye-dokunma
title: "Runs, versions and timestamp traps"
minutes: 20
status: taslak
as_of: 2026-11-01
updated: 2026-11-04
labs: []
source_metadata_lang: tr
sources:
  - title: "MISO BPM-002: Energy and Operating Reserve Markets, r26, effective 2025-09-30"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§5.1 ex-ante ve ex-post; §9.1 doğrulama ve yeniden hesap; §9.1.5 saatlik ağırlık, eksik aralık"
  - title: "MISO BPM-005: Market Settlements, r29"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "§2 S7, S14, S55, S105; §2.20.5 dispute ve resettlement sınırları"
  - title: "MISO Market Reports, 20261101_da_expost_lmp.csv"
    url: "https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv"
    section: "Dosya başlığı: All Hours-Ending are Eastern Standard Time (EST); 24 sütun; 2026-11-01'de okundu"
  - title: "MISO Market Reports sayfası"
    url: "https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/"
    section: "Fiyat düzeltme paketleri, July 15 2026 Pricing Correction dahil"
  - title: "MISO KA-01489: Data Exchange FAQ"
    url: "https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us"
    section: "Prelim ve final yayın zamanları"
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 137, effective 2026-07-28"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.10, §2.11 fiyat doğrulama ve yeniden hesap"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "LMP sürümleme: row_is_current, version_nbr; pnode feed'i"
  - title: "PJM Data Miner 2 Release Notes"
    url: "https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx"
    section: "Release 18.05 (2018) aylık yayın; release 25.11 (2025-11-19) ifade değişikliği"
  - title: "PJM Manual 28: Operating Agreement Accounting"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§3.9 load reconciliation"
  - title: "PJM Manual 29: Billing"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf"
    section: "§1.1 haftalık ve aylık fatura"
  - title: "SPP Integrated Marketplace Protocols 119"
    url: "https://www.spp.org/Documents/77252/Integrated%20Marketplace%20Protocols%20119%20-%20Active%20Version.zip"
    section: "§3.1.1 dispatch ve pricing çözümü; §7.2 fiyat düzeltme; §4.5.11 settlement statement"
  - title: "SPP Markets Public Data Guide v36, 2026-09-17"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "DST dosya adları, GMT sütunu, ESTIMATED_PRICES_YYYYMM.csv"
  - title: "NYISO Market Services Tariff"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "Attachment E §20.1-20.3 fiyat düzeltme; §7.2, §7.4.1 fatura ve inceleme"
  - title: "ISO-NE Market Rule 1, Section III"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.9A(a), III.2.9B fiyat kesinleşmesi; III.3.6, III.3.7 meter ve düzeltme sınırı"
  - title: "ISO-NE Billing Policy"
    url: "https://www.iso-ne.com/static-assets/documents/2017/09/sect_i_ex_id.pdf"
    section: "§2.2 fatura sıklığı, resettlement"
  - title: "ISO-NE WW_DALMP_ISO_20261101.csv"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261101.csv"
    section: "30,175 satır, 25 saat, 02X etiketi; 2026-11-01'de okundu"
  - title: "ERCOT EWS Document Revisions"
    url: "https://developer.ercot.com/applications/ews/Document%20Revisions/"
    section: "2026-R7, 2026-07-30: SOGLMPsPC, DSTFlag yerine RepeatedHourFlag"
  - title: "ERCOT Public API OpenAPI spec"
    url: "https://github.com/ercot/api-specs/blob/main/pubapi/pubapi-apim-api.json"
    section: "NP4-196-M, NP4-197-M düzeltme ürünleri; DSTFlag filtresi"
  - title: "gridstatus CHANGELOG, commit e464ba1"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md"
    section: "2026 saat ve DST düzeltmeleri, PJM düğüm geçmişi, PJM Data Miner önbelleği, 2026-11-01 kaydı"
  - title: "gridstatus kaynak kodu, commit e464ba1"
    url: "https://github.com/gridstatus/gridstatus/tree/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus"
    section: "pjm.py, miso.py, ercot.py, nyiso.py, isone.py, caiso/caiso.py, caiso/caiso_constants.py. CAISO için birincil belge okunamadı, bu kod ikincil kaynaktır"
  - title: "Grid Status: Publish Time"
    url: "https://docs.gridstatus.io/developers/concepts/publish-time.md"
    section: "publish_time gramerı: latest, latest_before, window"
  - title: "Grid Status: LMP Dataset Overviews"
    url: "https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md"
    section: "Run ve veri seti eşlemesi"
  - title: "BPA, EIM 101 Workshop, 2018-09-13 (ikincil kaynak, CAISO advisory aralıkları)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf"
    section: "FMM ve RTD advisory aralıkları"
  - title: "REglobal, New US Western Grid EDAM Markets, 2026-08-03 (basın, ikincil kaynak)"
    url: "https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/"
    section: "CAISO fiyat düzeltme pencereleri: 3 ve 5 iş günü, 180 gün boyunca 10"
quiz:
  - q: "MISO's day-ahead file for 2026-07-15 has an HE18. Which label shows the same time slot in ISO-NE's file for the same date?"
    choices:
      - "HE17"
      - "HE18"
      - "HE19"
      - "HE20"
    answer: 2
    why: "The MISO start is d + 17 + 5 = 22:00 UTC. ISO-NE uses EDT in summer, so the start of HE k is d + (k − 1) + 4. Solving 22 = k + 3 gives k = 19. Join the labels as they are and in 2026 you compare neighbouring hours in 5,711 of the 8,760 hours."
  - q: "A five-minute feed published in prevailing Eastern time: how many rows should it give for one node on 2026-03-08?"
    choices:
      - "276"
      - "288"
      - "292"
      - "300"
    answer: 0
    why: "Measure the day length in UTC: from 03-08 05:00 to 03-09 04:00 is 23 hours. 23 × 12 = 276. 288 is a normal day, and 300 is a 25-hour day such as 2026-11-01. A quality check that hard-codes the row count raises a false alarm or misses missing data on these two days."
  - q: "The price versions of one interval: v1 08-12 17:05 UTC 61.20 dollars; v2 08-13 19:00 UTC 69.35 dollars; v3 08-21 17:00 UTC 64.05 dollars. The decision time is 2026-08-20 12:00 UTC. If a backtest for 20 MWh uses a latest query, how far is the result off from the correct as-of value?"
    choices:
      - "−106.00 dollars"
      - "+57.00 dollars"
      - "0.00 dollars"
      - "+163.00 dollars"
    answer: 0
    why: "The last version published at the decision time is v2; v3 does not exist yet. latest returns v3. The difference is 20 × (64.05 − 69.35) = −106.00 dollars. +57.00 dollars is the gap between v1 and v3, and v2 was already published at the decision time. This error is called look-ahead: the backtest uses a number nobody knew on that day."
  - q: "The statement amounts for one hour in MISO: S7 3,840 dollars, S14 3,840 dollars, S55 3,960 dollars, S105 3,940 dollars. What is the final amount for this hour?"
    choices:
      - "15,580 dollars"
      - "3,940 dollars"
      - "3,960 dollars"
      - "3,840 dollars"
    answer: 1
    why: "Each statement recalculates the whole day from scratch and bills only the difference. The differences sum to 3,840 + 0 + 120 − 20 = 3,940 dollars, which is the amount of the last statement. 15,580 dollars is the sum of the four full amounts and inflates revenue fourfold."
  - q: "Eleven intervals were published in an hour: nine at 30 dollars, one at 60 dollars and another at 60 dollars. The two 60-dollar intervals are the neighbours of the missing seventh interval. What is the hourly price under MISO's §9.1.5 rule?"
    choices:
      - "32.50 dollars"
      - "35.45 dollars"
      - "37.50 dollars"
      - "40.00 dollars"
    answer: 2
    why: "The five minutes of the missing interval go to the two neighbours, 2.5 minutes each: (9 × 5 × 30 + 2 × 7.5 × 60) / 60 = 37.50 dollars. 35.45 dollars is the plain average of the 11 intervals and underweights the neighbours. 32.50 dollars counts the missing interval as zero."
---

In the US, an electricity price is not a single number. Several **runs** (market computations) are made for the same hour, and each produces its own price. That price is first published as a preliminary value, then becomes final, and is sometimes corrected days later. The hour label also points to a different moment depending on the market: MISO uses EST all year, ISO-NE follows local time, PJM provides a UTC field. On 2026-11-01 US clocks fell back and the day lasted 25 hours. A data pipeline that does not store the run, version and moment throws no errors, but it compares the wrong hours, shows the backtest the future and inflates statement totals.

## How it works

Answer four questions separately for every price record: **which run**, **which version**, **which moment**, **which node**.

### Run: which computation produced the price

A run is a single market computation on a given set of data. The market solves the same interval several times, and only one of those solutions goes into settlement. The *ex-ante* calculation is the price before dispatch. The *ex-post* calculation is pricing done afterwards. An *advisory* interval is a forward-looking, non-binding value from a run.

| Market | Run | Published as | What settles |
|---|---|---|---|
| PJM | RT SCED dispatches, LPC prices | `rt_unverified_fivemin_lmps`, then `rt_fivemin_hrl_lmps` | The verified price |
| PJM | IT SCED, two-hour look-ahead | `five_min_itsced_lmps` | Nothing, it is a forecast |
| MISO DA | SCED, then SCED-Pricing | `_da_exante_lmp.csv`, `_da_expost_lmp.csv` | Ex-post |
| MISO RT | UDS, then the Ex-Post Calculator | `GetExAnteLmp`, `GetRealTimeFiveMinExPost`, `_rt_lmp_prelim.csv`, `_rt_lmp_final.csv` | Final ex-post |
| ERCOT | SCED, typically every five minutes | Hosted `ercot_lmp_by_settlement_point` | Nothing. The 15-minute Settlement Point Price settles |
| NYISO | RTC, every 15 minutes, 2.5-hour look-ahead | Hosted `nyiso_lmp_real_time_15_min` | Intervals after the binding first one are advisory |
| NYISO | RTD | Hosted `nyiso_lmp_real_time_5_min` | RTD |
| ISO-NE | Five-minute real-time | `_prelim`, then `_final` | Final |
| SPP | DA, RTBM SCED | `DA-LMP-B`, `RTBM-LMP-SL`, `RTBM-LMP-B` | Price from the pricing solution, MW from the dispatch solution |
| CAISO | `DAM`, `RUC`, `HASP`, `RTPD`, `RTM` | `PRC_LMP`, `PRC_HASP_LMP`, `PRC_RTPD_LMP`, `PRC_INTVL_LMP` | The tariff could not be read. Whether HASP settles anything was not verified |

In MISO the same day-ahead hour has two prices. In the 2026-11-01 day-ahead files, 39,963 of 63,072 node-hours (63.4 percent) differed by at least half a cent. Among those rows the average gap was \$0.071 and the largest \$2.53 (CLEC.HOLCRKSOL, HE16). That looks small, but the wrong file means the wrong run. Ex-post uses the ELMP method to let fast-start units set the price, and only ex-post settles (BPM-002 §5.1).

In CAISO the run code depends on the report. The five-minute run is called `RTM` in `PRC_INTVL_LMP` and `RTD` in `PRC_SPTIE_LMP`. The 15-minute FMM is `RTPD`, or sometimes `RTM` plus `execution_type=RTPD`. So `RTM` on its own does not tell you the interval length. Each FMM publishes 4 to 7 advisory intervals and each RTD 9 to 13 (BPA 2018, secondary source). A stored forward value is not a final price.

### Version: how a price changes afterwards

Each market shows revisions in its own way:

| Market | How revisions appear | Version key |
|---|---|---|
| PJM | Row versions in the same feed | `version_nbr`, `row_is_current` |
| MISO | Separate files. The prelim file is removed when the final arrives. Corrections after final come as named packages | The file's `Last-Modified` value |
| ERCOT | Separate reports: NP4-196-M (DA), NP4-197-M (RT). Old and new values sit side by side | `SPP Original`, `SPP Corrected`, `Price Correction Time` |
| ISO-NE | `prelim` and `final` in the file name. The column schema changes too | File name, creation stamp |
| CAISO | The `PRC_CORR_GRP` report summarizes the corrected intervals. Whether the price is overwritten was not verified | `REPORT_GENERATED` |
| SPP | No version field. Protocols §7.2 says corrected prices are flagged, but the Data Guide describes no such field | Your own checksum |

In PJM the verification rule is explicit (M11 §2.10, §2.11). A data-entry, software or modeling error calls for recalculation. If a constraint entry went in with a delay shorter than four LPC intervals, the price is not recalculated. At four or more it is. An interval that fails the automated check gets a "Price-Bounding Violation" flag, but the price is still published, and the flag alone does not show that the price is wrong.

In MISO an interval price is preliminary until the daily verification. Staff review flagged and randomly chosen intervals, re-solve them if needed and change the output (BPM-002 §9.1).

On most days the revision size is close to zero. In ISO-NE, prelim and final hourly files were compared for 10 days in October 2026: 2 of 286,059 location-hours changed, the largest gap was \$0.11, and the Hub did not change at all. That is one market and a short sample. Events such as MISO's "July 15 2026 Pricing Correction" package can be rare but large.

Two things do different jobs. A **price correction** changes the published number. A **resettlement** recalculates the settlement amount, usually with new meter data while the price stays the same. Prices are public. Statements are private to each participant and are not in the data aggregators offer.

### Time: which moment the label points to

A timestamp carries three pieces of information: the time zone, whether the label marks the start or the end of the interval, and how a repeated hour is marked. The **HE** (hour ending) label is the end of the hour: HE1 runs from 00:00 to 01:00. **EPT** and **CPT** are the prevailing time of the Eastern and Central zones on that day: EDT and CDT in summer, EST and CST in winter.

| Market | Basis | 2026-11-01 behavior | Join key | Evidence |
|---|---|---|---|---|
| ISO-NE | Prevailing Eastern | 25 hours, `02X` label | Local label plus repeat information | Live file |
| MISO | EST all year | 24 hours | Fixed −5 hours | Live file |
| PJM | Has a UTC field | `datetime_beginning_utc` | UTC | Client code |
| SPP | Has a GMT field | `GMTInterval`, `d` suffix on second-hour files | UTC | Guide, client code |
| CAISO | Has a GMT field | `INTERVALSTARTTIME_GMT` | UTC | Client code |
| NYISO | `Time Zone` column, EDT or EST | Without the column, the repeat is inferred per location | The column | Client code |
| ERCOT | Repeat flag | `*` in `Hour Ending`, `DSTFlag`, `RepeatedHourFlag` | The flag | Client code, API spec |

In MISO two clocks live side by side. Deadlines are given in EPT, file hours are in EST. In summer MISO's label equals Central time, because EST and CDT share the same offset. In winter they split by an hour. A live stamp of 13:20 EST is 18:20 UTC, which on 2026-11-01 is 12:20 CST.

::: dikkat
**Bugs fixed in 2026.** All come from the `gridstatus` CHANGELOG and are real production bugs.

- **MISO.** Real-time five-minute intervals sat five minutes late. MISO labels an interval by its end.
- **NYISO.** Real-time LMP is labelled by interval end, day-ahead by interval start. Limiting constraint data had shifted by five minutes. The maintainers proved it by matching LBMP congestion in 108 of 109 cases. You can check a timestamp against another dataset. A five-minute RTD row labelled as 15-minute RTC also produced intervals off the grid, such as 05:25-05:40.

- **PJM.** Data Miner reads an EPT time given in the repeated hour as standard time. A query for 01:00 EDT returned the 01:00 EST hour. Filter by UTC.
- **PJM.** Data Miner can serve the current result again for a query it answered before, so one pull can mix old and new rows. The client now uses an explicit `startRow`, a random page size and a double read.
- **SPP.** On 2026-11-01, adding 24 hours to midnight ended the day at 23:00 CST. Use the next local midnight.
- **SPP.** The five-minute files of the repeated hour are named `0100d` to `0155d`. In the hourly files, `0200` is published in the second 01:00 hour, and the file from the 02:00 hour is named `0200d`. You cannot derive the file name from the hour.
- **ERCOT.** `DSTFlag` became `RepeatedHourFlag` from 2026-09-01; in EWS the change for `SOGLMPsPC` came with 2026-R7 (2026-07-30). One report listed hour ending 1 four times for 2026-11-01. A code comment says the `PublishDate` offset may be wrong in that hour. The `gridstatus` fix for the RUC timestamp landed on exactly 2026-11-01.
- **CAISO.** An unquoted line break in a correction row carrying several reasons broke `PRC_CORR_GRP` pulls that included operating day 2026-10-13, starting from 2026-10-23. The correction feed can break too.
:::

### Node: the same ID is not always the same place

Node IDs change with model updates. PJM refreshes its model every three months (2026: March 11, June 10, September 16). The `pnode` feed keeps one row per validity window: `effective_date`, `termination_date`. MISO updates go into production on March 1, June 1, September 1 and December 1. A new CPNode must start on the first of the month, because FTRs depend on it.

`gridstatus` used to join only against active nodes, and the whole history of a node retired after the delivery date disappeared. After the fix, one historical hour returned 13,018 nodes instead of 11,681. 1,337 nodes, or 10.3 percent, were being dropped silently. Join on the validity window at the price date. In CAISO the resource ID and the PNode can differ: `ARW_2_RTLSNKRD_Z1` and `RTLSNKRD_2_Z1GNODE` point to the same asset.

### Retention and file format

History does not always stay in the same place.

- **ERCOT.** Display Duration varies by product: `np6-788-cd` 5 days, `np6-905-cd` 7 days, `np4-190-cd` 31 days, the 60-day disclosure 1,462 days.
- **PJM.** Beyond the archive cutoff (186 days for five-minute data, 731 days for hourly), the node filter does not run on the server and all the data downloads first.
- **NYISO.** Only the last 7 days are plain CSV; older days sit in monthly zips. `mis.nyiso.com` stopped updating the load forecast and behind-the-meter files in October 2026.
- **"No data" looks different.** ISO-NE returns HTTP 200 and a 31-byte text for a future offer file, and HTTP 404 for a real-time file that is not final yet. OASIS returns an XML ZIP instead of CSV for an empty query. Between June and August 2026 the ERCOT API returned HTTP 200 and `totalRecords: 0` for three products, while MIS publication continued.

## Calculation

The lesson does not produce prices. It ties a price to the right moment, the right version and the right amount. Six small formulas do that.

**1. From label to UTC moment.**

::: formul
$$t^{UTC}_{start}=\ell-e\,\Delta-\omega(f)$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $t^{UTC}_{start}$ | Moment the interval starts | UTC instant |
| $\ell$ | Wall-clock value of the label. For HE $h$, $d+h$ hours | local time |
| $e$ | 1 if the label is the interval end, 0 if it is the start | 0 or 1 |
| $\Delta$ | Interval length | hours |
| $\omega$ | UTC offset at the start of the interval: EDT −4, EST −5, CDT −5, CST −6 | hours |
| $f$ | Whether this is the second pass of a repeated hour. `02X`, `*` or the `d` suffix says so | 0 or 1 |

In MISO, with a fixed offset all year, the formula shortens to $t^{UTC}_{start}=d+(h-1)+5$ hours. This follows from the file header line "All Hours-Ending are Eastern Standard Time (EST)". In ISO-NE, $\omega$ is read from the local label and the repeat information. Do not use `int(hour)`, because `02X` is not an integer.

**2. How many rows a day should have.**

::: formul
$$N_d=\frac{t^{UTC}_{00}(d+1)-t^{UTC}_{00}(d)}{\Delta}$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $N_d$ | Expected rows for one location on day $d$ | count |
| $t^{UTC}_{00}(d)$ | UTC instant of local midnight on day $d$ | UTC instant |
| $\Delta$ | Interval length | hours |

| Day type (Eastern, 2026) | Hours | Five-minute | 15-minute |
|---|---:|---:|---:|
| 2026-03-08, spring forward | 23 | 276 | 92 |
| Normal day | 24 | 288 | 96 |
| 2026-11-01, fall back | 25 | 300 | 100 |

MISO gives 24 hours and 288 intervals every day. In 2027 the change days are March 14 and November 7.

**3. As-of selection.** This expression answers the question "what was known at that moment". The publication time is also called the *vintage*.

::: formul
$$v^{*}(t,c)=\arg\max_{v}\{\tau_v(t):\tau_v(t)\le c\},\qquad P^{as\text{-}of}(t,c)=P_{v^{*}}(t)$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $t$ | Interval the price belongs to | UTC instant |
| $v$ | Version | sequence no. |
| $\tau_v(t)$ | Publication time of version $v$ | UTC instant |
| $c$ | Decision moment, the cut-off | UTC instant |
| $P_v(t)$ | Price in version $v$ | \$/MWh |

$c=\infty$ gives the latest value. In PJM that is `row_is_current=TRUE`, in Grid Status `publish_time=latest`, and it brings information learned later into a backtest. In the Grid Status grammar, `latest_before:-6 hours` means $c=t-6$ hours. `latest_before:-1 day@10:30:00` is 10:30 on the previous day, and `timezone=market` ties it to market time.

The money effect of a version:

::: formul
$$\Delta R=q\,\bigl(P_{b}(t)-P_{a}(t)\bigr)$$
:::

$q$ is the MWh in the interval, and $a$ and $b$ are the two versions being compared. $P$ is in \$/MWh and $\Delta R$ in dollars.

**4. From five-minute to hourly.**

::: formul
$$\bar P_h=\frac{1}{60}\sum_{i\in I_h} m_i\,P_i,\qquad \sum_{i\in I_h} m_i=60$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $\bar P_h$ | Hourly real-time LMP | \$/MWh |
| $I_h$ | Valid intervals in the hour | set |
| $m_i$ | Weight of the interval, normally 5, 7.5 if a neighbour is missing | minutes |
| $P_i$ | Five-minute ex-post LMP | \$/MWh |

The rule is in BPM-002 §9.1.5. With the 12:25 interval missing, 12:20 and 12:30 count for seven and a half minutes each. If 11 or fewer intervals in an hour fail, the weight goes to the last or next good interval. If the whole hour fails and the system is unconstrained and not short, ex-ante replaces ex-post. If there is a constraint, the price is rebuilt from the best available sources.

With no interval missing, the formula reduces to a plain average. In MISO the hourly price does not give a generator's revenue: a generator settles on the five-minute `RT_LMP_EN_INT`, while `rt_lmp_final` is hourly. Build revenue from the five-minute data.

**5. Statement difference.**

::: formul
$$A_k=\sum_{i} q_{k,i}\,P_{k,i},\qquad \Delta A_k=A_k-A_{k-1},\qquad A_K=\sum_{k=1}^{K}\Delta A_k$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $k$ | Statement sequence, $A_0=0$ | sequence no. |
| $A_k$ | Amount statement $k$ recalculates from scratch | \$ |
| $q_{k,i}$, $P_{k,i}$ | Quantity and price in that statement | MWh, \$/MWh |
| $\Delta A_k$ | Difference that goes on the invoice | \$ |

Schedules count from the operating day:

| Market | Statement schedule | Final limit | Rule |
|---|---|---|---|
| MISO | S7, S14, S55, S105. Each recalculates from scratch and shows the difference. Invoicing starts at S7 (since 2011-10-01) | Dispute 120 calendar days, resettlement 1 year | BPM-005 §2, §2.20.5 |
| SPP | S7, S53, S120. Meter data due by noon on days 4, 48 and 110 | Resettlement 330 days, tariff limit 365 days | Protocols §4.5.11 |
| PJM | Weekly invoice on Tuesday, monthly invoice by the 5th business day. Load reconciliation is a separate line two months later | Meter error 2 years | M29 §1.1, M28 §3.9 |
| NYISO | Weekly and monthly. Corrected invoice around day 120 | Review window 5 months from the first invoice | MST §7.2, §7.4.1 |
| ISO-NE | Hourly items twice a week, resettlement monthly | Meter correction 101 days after month end | MR1 III.3.6, III.3.7; Billing Policy §2.2 |
| CAISO | Sources disagree: T+3B to T+36M (2018), 24 months and five statements for EDAM (2025). CAISO's own schedule could not be read | Not verified | BPA, secondary |
| ERCOT | Protocols §9 could not be read | Not verified | Gap |

**6. When a price freezes.** The moment a data pipeline can stop re-pulling a day:

::: formul
$$T^{freeze}_{m}=D+n_m\ \text{business days}$$
:::

$D$ is the operating day and $n_m$ is the market's rule. The definition of a business day depends on the tariff.

| Market | Real-time | Day-ahead | After that | Rule |
|---|---|---|---|---|
| MISO | Prelim by OD+1 12:00 EST. Final by 17:00 EST on the 5th business day or 13 calendar days after an OASIS notice | Ex-post between 13:30 and 16:30 EPT | Named correction packages | BPM-002 §9.1 |
| SPP | Notice by 17:00, 5 business days later | Same | After that requires FERC approval | Protocols 119 §7.2 |
| NYISO | Notice by 17:00 the next calendar day, correction within 4 business days | Notice before the operating day, correction within 2 business days | Only FERC or a court | MST Att. E §20.3 |
| ISO-NE | Final within 5 business days at most | Final when published; correction within 3 business days if notice comes before 00:01 | Emergency FERC filing | MR1 III.2.9A(a), III.2.9B |
| CAISO | Normally 5 business days | Normally 3 business days | 10 business days for 180 days for EDAM (2026-08-03 press report, secondary). Start and end not verified | REglobal |
| PJM | No time rule in the notes. Monthly "settlements verified" publication at 10:00 on the 4th business day of the following month (confirmed in 2018, the 2025 release changed the wording) | Not read | | M11 §2.10, release notes |
| ERCOT | Could not be read | Could not be read | Correction reports continue | Gap |

MISO's actual publications come earlier than the rule: the prelim arrived at 11:19 UTC (06:19 EST), and the final arrived on D+4 twice. That is an observation. Build the pipeline to the rule.

## Example

::: ornek
**This is an example.** Numbers marked "real" are published data. The rest were chosen to show the calculation. The price deviations in Step 5 are deliberately large; in reality they are close to zero on most days.

**Step 1. Row check (real).** ISO-NE day-ahead files carry 1,207 locations:

| Date | Rows | Rows / 1,207 |
|---|---:|---:|
| 2026-10-31 | 28,968 | 24 |
| 2026-11-01 | 30,175 | 25 |
| 2026-11-02 | 28,968 | 24 |

30,175 is the correct count, not duplicated data. Day length: from 11-01 04:00 UTC to 11-02 05:00 UTC is 25 hours.

The same check helps in ISO-NE's prelim-versus-final comparison. Two days in October 2026 matched on 26,554 and 27,761 rows instead of 28,968. These are exact multiples of 1,207: 22 and 23 hours. That suggests whole hours failed to match, not individual rows. The cause was not traced.

**Step 2. UTC index, 2026-11-01 (real prices, `.H.INTERNAL_HUB`).**

| ISO-NE label | Local start | $\omega$ | UTC start | MISO label for the same hour | Day-ahead LMP |
|---|---|---:|---|---|---:|
| HE01 | 00:00 EDT | −4 | 04:00 | 10-31 HE24 | \$40.33 |
| HE02 | 01:00 EDT | −4 | 05:00 | HE1 | \$37.10 |
| HE02X | 01:00 EST | −5 | 06:00 | HE2 | \$39.49 |
| HE03 | 02:00 EST | −5 | 07:00 | HE3 | \$39.33 |

Check for MISO HE2: $d+(2-1)+5$ = 06:00 UTC. That is the second 01:00 on the wall clock. In July, MISO HE18 starts at 22:00 UTC, and in ISO-NE that moment is HE19. In 2026, 5,711 of 8,760 hours (65.2 percent) are EDT, so a plain label join shifts by one hour for that part of the year.

**Step 3. The cost of mishandling the repeated hour (100 MW flat purchase, illustrative).** The correct amount is over four hours and 400 MWh:

$$100\times(40.33+37.10+39.49+39.33)$$

| Method | MWh | Amount | Difference |
|---|---:|---:|---:|
| Correct: four hours | 400 | \$15,625.00 | 0 |
| Drop the repeat, keep the first | 300 | \$11,676.00 | −\$3,949.00 |
| Drop the repeat, keep the last | 300 | \$11,915.00 | −\$3,710.00 |
| Average the two (\$38.295) | 300 | \$11,795.50 | −\$3,829.50 |

All three methods lose 100 MWh. The hourly average changes too: \$39.0625 over four hours, \$38.92 with the repeat dropped.

**Step 4. Missing interval (real price strip, illustrative scenario).** ISO-NE hub, HE18, 2026-10-15, twelve five-minute LMPs:

74.84, 64.17, 62.56, 64.44, 90.14, 96.24, 96.24, 95.40, 101.92, 104.73, 99.57, 83.78

The average is \$86.1692, and the published hourly final is \$86.17. Now let the ninth interval (\$101.92) be missing. The weighting rule is MISO's, used here for the example. The eighth and tenth intervals count for 7.5 minutes:

$$\bar P=\frac{5{,}160.875}{60}=86.0146$$

| Method | Hourly price | Error |
|---|---:|---:|
| Full data | \$86.1692 | 0 |
| Neighbour weighting | \$86.0146 | −\$0.1546 |
| Drop the missing row, divide by 11 | \$84.7373 | −\$1.4319 |
| Count the missing one as zero, divide by 12 | \$77.6758 | −\$8.4933 |

Counting the missing interval as zero costs −\$424.67 on 50 MWh; neighbour weighting costs −\$7.73.

**Step 5. Version and as-of (illustrative).** Interval $t$ = 2026-08-12 17:00 UTC, $q$ = 10 MWh.

| Version | $\tau_v$ (UTC) | Price | Amount | $\Delta R$ vs the previous version |
|---|---|---:|---:|---:|
| v1, first publication | 08-12 17:05 | \$61.20 | \$612.00 | |
| v2, verification | 08-13 19:00 | \$69.35 | \$693.50 | +\$81.50 |
| v3, correction | 08-21 17:00 | \$64.05 | \$640.50 | −\$53.00 |

| Cut-off $c$ | $v^*$ |
|---|---|
| 08-12 16:00 | None, the price is not published yet |
| 08-12 18:00 | v1 |
| 08-15 17:00 | v2 |
| 09-11 17:00 or `latest` | v3 |

A strategy simulating one hour later should have seen v1. With `latest` you carry 10 × (64.05 − 61.20) = +28.50 dollars of information learned afterwards.

Convert the cut-off to UTC as well. In the example in the Grid Status documentation, the operating hour is 2024-01-02 14:00 UTC. `latest_before:-6 hours` makes the cut-off 08:00 UTC. `latest_before:-1 day@10:30:00` with `timezone=America/Chicago` makes it 10:30 CST, which is 2024-01-01 16:30 UTC.

**Step 6. Statement difference (illustrative).** One hour of a 100 MW generator, \$40.00, MISO, operating day 2026-11-01.

| Statement | Calendar day | Metered MWh | $A_k$ | $\Delta A_k$ | Cumulative |
|---|---|---:|---:|---:|---:|
| S7 | 2026-11-08 | 96.0 | \$3,840.00 | \$3,840.00 | \$3,840.00 |
| S14 | 2026-11-15 | 96.0 | \$3,840.00 | \$0.00 | \$3,840.00 |
| S55 | 2026-12-26 | 99.0 | \$3,960.00 | \$120.00 | \$3,960.00 |
| S105 | 2027-02-14 | 98.5 | \$3,940.00 | −\$20.00 | \$3,940.00 |

The final amount is \$3,940.00. Add up the four $A_k$ values and you get \$15,580.00, which is \$11,640.00 too much. S7 falls on a Sunday. SPP moves such a statement to the next business day; MISO's weekend rule was not read for this lesson.

**Step 7. Freeze date (D = Sunday 2026-11-01).** Five business days lands on Friday 2026-11-06. So the MISO final, the ISO-NE real-time final and SPP's notice deadline fall on the same day. In NYISO the real-time notice deadline is 2026-11-02 17:00. CAISO's normal real-time window also ends on 11-06, and if the temporary 10-business-day window is still in force it extends to 11-13 (weekdays counted, holidays not removed). Practical advice: re-pull the last 14 days every day and log the differences. That span covers MISO's 13 calendar days and the "a few days to two weeks" note in the client code for CAISO. It is this lesson's suggestion, not a rule.
:::

::: dikkat
**The word version does not mean the same thing everywhere.** The `version` parameter in CAISO OASIS is not a price revision but the report's format number: 12 for `PRC_LMP`, 3 for `PRC_INTVL_LMP`, 1 for `PRC_CORR_GRP`. In PJM, `version_nbr` really is a row revision. Do not mix them up.

**Prelim and final files have different columns too.** In ISO-NE the `LMP` column becomes `Locational Marginal Price` in the final file, and `Location` splits into `Location ID` and `Location Name`.

**The spring label.** On 2026-03-08 there is no 02:00 to 03:00. Hour-ending logic makes the lost hour HE03, while the SPP guide says "HE02 is skipped". No source reconciling the two was read for this lesson. Do not assume the label; count the rows in a real spring file.

**Rules change within the year too.** In ERCOT, RTC+B (2025-12-05) and the `CappedLMP` columns (2026-08-27, NPRR1290 and NPRR1323) changed the structure. A data pipeline should also keep a dated calendar of market design changes.
:::

## Where to find it in the data

::: veri
Prices are public; statements are private to each participant. Store a price row with this key: location, UTC start, run, version, your own download time. In CAISO and SPP the version is often not in the data, and your own capture time is the only vintage record.

| System | Report or feed | Field |
|---|---|---|
| PJM Data Miner | `rt_fivemin_hrl_lmps`, `rt_unverified_fivemin_lmps`, `rt_hrl_lmps`, `pnode` | `datetime_beginning_utc`, `version_nbr`, `row_is_current`, `effective_date`, `termination_date` |
| MISO Market Reports | `YYYYMMDD_da_exante_lmp.csv`, `_da_expost_lmp.csv`, `_rt_lmp_prelim.csv`, `_rt_lmp_final.csv`, `Dead_Node_Report` | `Type` rows `LMP`, `MCC`, `MLC`; columns `HE 1` to `HE 24`; the file's `Last-Modified` value |
| ISO-NE | `WW_DALMP_ISO_YYYYMMDD.csv`, `lmp_rt_prelim_...`, `lmp_rt_final_YYYYMMDD.csv` | `02X` in `Hour Ending` |
| ERCOT | NP4-196-M, NP4-197-M, `ercot_spp_real_time_price_corrections` (Grid Status) | `SPP Original`, `SPP Corrected`, `Price Correction Time`, `RepeatedHourFlag` |
| CAISO OASIS | `PRC_LMP`, `PRC_INTVL_LMP`, `PRC_RTPD_LMP`, `PRC_CORR_GRP` | `INTERVALSTARTTIME_GMT`, `HOUR_ENDING`, `CORRECTION_REASON`, `REPORT_GENERATED` |
| SPP | `RTBM-LMP-SL`, `ESTIMATED_PRICES_YYYYMM.csv` | `GMTInterval`, the `d` suffix in the file name |
| NYISO | LBMP files | `Time Zone` |
| Grid Status | `/datasets/{id}/audit`, `/dataset-updates/{id}`, `publish_time` parameter | `number_of_datapoints`, unique publish times |
:::
