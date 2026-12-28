---
id: caiso-bati-veri
track: veriye-dokunma
title: "Getting data from CAISO, WEIM and the West"
minutes: 20
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "gridstatus, caiso.py, commit e464ba1 (2026-11-01, CAISO'nun kendi metni değil, istemci kodu)"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py"
    section: "get_oasis_dataset, _get_oasis, support_date_range, get_curtailment, Today's Outlook okuyucuları"
  - title: "gridstatus, caiso_constants.py, commit e464ba1"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso_constants.py"
    section: "OASIS_DATASET_CONFIG, 37 veri seti"
  - title: "gridstatus CHANGELOG"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md"
    section: "v0.29.0 (2025-01-15), v0.35.0 (2026-03-13), v0.37.0 (2026-10-22)"
  - title: "gridstatus, CAISO Oasis örnek defteri"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/docs/Examples/caiso/CAISO%20Oasis.ipynb"
    section: "OPR_DT ve OPR_HR satırı, 2023-04-21"
  - title: "gridstatus, caiso.py, main dalı, commit fc02dee (2026-12-26, v0.37.0 sonrası, henüz sürüm değil)"
    url: "https://github.com/gridstatus/gridstatus/blob/fc02dee6f6d1ea5b3caa5ad3530610c225077513/gridstatus/caiso/caiso.py"
    section: "OASIS_ERROR (1000 ve 1015 kodları), get_price_corrections, _handle_lmp_hasp_15_min"
  - title: "gridstatus PR 867, CAISO DA LMP'ye GHG sütunu (2026-05-04'te birleşti)"
    url: "https://github.com/gridstatus/gridstatus/pull/867"
    section: "Özet: sütun önceden hep 0,0'dı, artık değer taşıyor"
  - title: "Bu deponun usgrid canlı testi (2026-11-02, ABD ağından)"
    url: "https://github.com/Egecan33/USA_Energy_Market/blob/main/docs/usgrid.md"
    section: "Live test, 2026-11-02: caiso-da-lmp, 241.400 satır"
  - title: "BPA Transmission Operations, Wind sayfası"
    url: "https://transmission.bpa.gov/Business/Operations/Wind/default.aspx"
    section: "Dosya listesi, WindGenTotalLoadYTD, 2022 format notu (2026-12-28'de okundu)"
  - title: "BPA baltwg.txt"
    url: "https://transmission.bpa.gov/Business/Operations/Wind/baltwg.txt"
    section: "Başlık notu; 2026-11-01 10:15 PST satırı 2026-11-01'de okundu, dosya yalnız 7 gün tutar"
  - title: "BPA WindGenTotalLoadYTD_2026.xlsx (2026-12-28 sürümü)"
    url: "https://transmission.bpa.gov/Business/Operations/Wind/OPITabularReports/WindGenTotalLoadYTD_2026.xlsx"
    section: "2026-11-01 satırları, UTC sütunu, NET INTERCHANGE (SCADA 45581)"
  - title: "BPA twndbspt.txt"
    url: "https://transmission.bpa.gov/Business/Operations/Wind/twndbspt.txt"
    section: "Başlık notu: Basepoint tanımı, yalnız rüzgâr"
  - title: "BPA Transmission Operations, Misc sayfası"
    url: "https://transmission.bpa.gov/Business/Operations/Misc/default.aspx"
    section: "AreaLoad_1year, SpillFlag, eia dosyaları"
  - title: "BPA EIM Pricing Nodes"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/BPA-EIM-Pricing-Nodes.zip"
    section: "Resource ID ve PNode ID eşlemesi, değişiklik kaydı"
  - title: "BPA Day-Ahead Market Policy and Record of Decision (2025-05-09)"
    url: "https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf"
    section: "WEIM'de 21 BAA, RUC adları, EDAM ve Markets+ karşılaştırması"
  - title: "BPA EIM 101 workshop (2018-09-13, kuralları eski olabilir)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf"
    section: "s. 20 advisory aralıkları, s. 87-88 LMP bileşenleri ve GHG"
  - title: "BPA'nın Markets+ önerisi mektubu (2026-03-16)"
    url: "https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/bpa-proposed-decision-to-join-Markets-plus-letter-031626.pdf"
    section: "Wave 1, Wave 2, WEIM çıkış tarihi"
  - title: "BPA Day-Ahead Market sayfası (2026-12-28'de okundu)"
    url: "https://www.bpa.gov/learn-and-participate/projects/day-ahead-market"
    section: "Taslak karar yeni yılın başında, dört seçenek"
  - title: "SPP Markets+"
    url: "https://www.spp.org/western-services/marketsplus/"
    section: "Phase Two durumu"
  - title: "SPP WEIS"
    url: "https://www.spp.org/western-services/weis/"
    section: "2026-04-01'de sona erme notu"
  - title: "REglobal, EDAM incelemesi (2026-08-03)"
    url: "https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/"
    section: "Sonuç saatleri, katılım sırası"
  - title: "CAISO Tariff, Section 35, Market Validation and Price Correction, 2026-05-01"
    url: "https://www.caiso.com/documents/section-35-market-validation-and-price-correction-as-of-may-1-2026.pdf"
    section: "§35.2, s. 2 düzeltme pencereleri; §35.3, s. 2-4 istisnalar. Başka bir ağdan 2026-12-28'de okundu"
  - title: "CAISO Tariff, Section 33, Extended Day-Ahead Market, 2026-09-11"
    url: "https://www.caiso.com/documents/section-33-extended-day-ahead-market-as-of-sep-11-2026.pdf"
    section: "§33.35, s. 96: 10 iş günü, en çok 180 gün. Başka bir ağdan 2026-12-28'de okundu"
  - title: "CAISO Tariff, Section 29, Energy Imbalance Market, 2026-09-11"
    url: "https://www.caiso.com/documents/section-29-energy-imbalance-market-as-of-sep-11-2026.pdf"
    section: "§29.35, s. 96: 10 iş günü, en çok 90 gün. Başka bir ağdan 2026-12-28'de okundu"
  - title: "Utility Dive, EDAM ilk günler (Mayıs 2026)"
    url: "https://www.utilitydive.com/news/edam-is-solid-and-stable-so-far-says-caiso/819579/"
    section: "2026-05-01 başlangıcı"
  - title: "RTO Insider, PGE'nin EDAM girişi (2026-10-01)"
    url: "https://www.rtoinsider.com/147173-pge-edam-entry-smooth-huge-opportunities"
    section: "PGE katılımı"
  - title: "Utility Dive görüş yazısı, EDAM day-ahead analizi (2026-06-25)"
    url: "https://www.utilitydive.com/news/caiso-edam-day-ahead-pacificorp-analysis/823240/"
    section: "Mayıs 2026 GHG bileşeni"
  - title: "EIA Hourly Grid Monitor, EIA930_BALANCE_2026_Jul_Dec.csv (2026-12-28 sürümü)"
    url: "https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv"
    section: "CISO ve BPAT sütunları"
  - title: "EIA-930 Reference Tables"
    url: "https://www.eia.gov/electricity/930-content/EIA930_Reference_Tables.xlsx"
    section: "CISO notu, SWPW, BHBA, WACM, WAUW kodları (2026-12-27 güncellemesi)"
  - title: "EIA Open Data API belgesi"
    url: "https://www.eia.gov/opendata/documentation.php"
    section: "5.000 satır JSON sınırı, anahtar kuralı"
  - title: "EIA Wholesale Electricity and Natural Gas Market Data"
    url: "https://www.eia.gov/electricity/wholesale/"
    section: "ICE verisinin kapsamı, iki haftalık güncelleme, endeks formülü I = Σ(P × V)/T"
  - title: "EIA ice_electric-2026.xlsx (2026-12-28'de indirildi, son trade date 2026-12-22)"
    url: "https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx"
    section: "Mid C, Palo Verde, SP15, NP15 satırları"
  - title: "SPP Markets Public Data Guide and Samples v36, 2026-09-17"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "GMTIntervalEnd sütunu"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP4-190-CD, NP6-788-CD, NP6-905-CD alanları, DSTFlag, repeatHourFlag"
  - title: "EIA Copyrights and Reuse"
    url: "https://www.eia.gov/about/copyrights_reuse.php"
    section: "Kamu malı ve lisanslı içerik ayrımı"
  - title: "18 CFR 35.10b, Electric Quarterly Reports (eCFR, 2026-12-28'de okundu)"
    url: "https://www.ecfr.gov/current/title-18/section-35.10b"
    section: "§35.10b, Order 917 ile değişen dört aylık son tarihler"
  - title: "FERC Order 917, 91 FR 14306 (2026-03-24)"
    url: "https://www.govinfo.gov/content/pkg/FR-2026-03-24/pdf/2026-05709.pdf"
    section: "¶64, s. 14316: yeni süre XBRL-CSV sistemi çalışana kadar uygulanmaz"
  - title: "18 CFR Part 37, FERC OASIS"
    url: "https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/xml/CFR-2025-title18-vol1-part37.xml"
    section: "Part 37"
quiz:
  - q: "You are pulling PRC_LMP, DAM, for one node for trade date 2026-11-01. Pacific clocks fell back from PDT to PST that morning. What is the query window and how many rows should you expect?"
    choices: ["20261101T07:00 to 20261102T07:00, 120 rows", "20261101T08:00 to 20261102T08:00, 120 rows", "20261101T07:00 to 20261102T08:00, 125 rows", "20261101T07:00 to 20261102T08:00, 25 rows"]
    answer: 2
    why: "The day starts at local midnight, which is still PDT, so 07:00 UTC. It ends at the next midnight, which is PST by then, so 08:00 UTC. That is 25 hours apart. Each hour brings five LMP_TYPE rows: 5 × 25 = 125. On this day, 120 rows means missing data. 25 rows forgets the long format."
  - q: "You need PRC_RTPD_LMP and PRC_INTVL_LMP for all nodes for a 31-day month. The client sends one request every 5 seconds, and nothing fails. How long does the job take?"
    choices: ["10 seconds, one request per report is enough", "62 minutes", "2.07 hours", "24.3 hours"]
    answer: 2
    why: "The 31-day window applies to a single node only. For all nodes the real-time window is 1 hour. 744 hours × 2 reports × 5 s = 7,440 s = 2.07 hours. 62 minutes is one report. 24.3 hours is two reports for a full year. Retries add to this time."
  - q: "Your OASIS request returned HTTP 200. Your client handed you an empty table. What do you record for that day?"
    choices: ["I mark it as no data, because the server returned 200", "I count it as an error. It may be an XML error file inside the ZIP or a rate limit, so I wait, retry and log the body", "I fill the day with the previous day's rows", "I bump the version by one and call again"]
    answer: 1
    why: "In OASIS a no-data response comes with HTTP 200 and carries XML inside the ZIP. A rate limit can also end in an empty result after the last retry. A report that has not been produced yet looks the same as a limit. If you write an empty result to the store as no data, the hole becomes permanent. The version field is a fixed number tied to the report, not something to try values on."
  - q: "October 2026 HE12 averages for CISO in EIA-930: Demand 31,193, Forecast 23,624, Net Generation 20,703, Interchange −1,840, Other −7,795 MW. A load model is learning a 7,569 MW error at midday. What is the most reasonable reading?"
    choices: ["CAISO underforecasts midday demand by 7.6 GW every day", "CISO is a net exporter at midday, and the gap comes from exports", "The solar column is broken, and the gap comes from solar", "Demand most likely includes battery charging and Forecast does not. The error is not real"]
    answer: 3
    why: "Three measures give the same size: Demand − Forecast 7,569, −(NG − TI − D) 8,650, −Other 7,795 MW. Other turns negative in charging hours. A regression gives a slope of −0.969 and an R² of 0.912. Interchange is negative, so CISO is a net importer. This reading is an inference, and EIA does not say it. But building a load model on Demand gives the wrong result."
  - q: "In EIA's ICE file, the Mid C Peak row for delivery 2026-10-28 shows 25,200 MWh at a weighted average of 55.20 dollars per MWh. If the block is a 16-hour peak, what are the average flow and the notional value?"
    choices: ["1,050 MW, 1,391,040 dollars", "1,575 MW, 1,391,040 dollars", "1,575 MW, 1,113,120 dollars", "25 MW, 55,200 dollars"]
    answer: 1
    why: "25,200 / 16 = 1,575 MW, and 25,200 × 55.20 = 1,391,040 dollars. 1,050 MW divides by 24 hours, but this is a peak block. 25 MW is the contract unit, not the total. Take care with the 16-hour assumption: 44 of the Mid C rows are multi-day packages, and in those the same volume is spread over more hours."
---

Western data does not live in one place. CAISO (California Independent System Operator) is California's ISO. It also runs WEIM (Western Energy Imbalance Market, a multi-area balancing market at 15 and 5 minutes) and, since 2026-05-01, EDAM (Extended Day-Ahead Market). Prices for all three come from the same store, OASIS. A large part of the West, though, has no RTO. There, BPA (Bonneville Power Administration) publishes physical data, EIA compiles hourly regional data, and bilateral hubs such as Mid-C and Palo Verde have no public hourly price. This lesson is not about downloading the file. It is about whether you can trust the file you downloaded. The worst errors in the West are silent: an empty table comes back with a 200, a 25-hour day gets squeezed into 24 hours, a region's demand column includes battery charging. A few small calculations catch all of them.

::: dikkat
**The evidence limit of this lesson.** No address under `caiso.com` resolves from the network used for the measurements, on 2026-11-01 or on 2026-12-28. One OASIS report was tested live: on 2026-11-02 this repository's `usgrid` client, running on a US network, pulled `PRC_LMP` for every node for trade date 2026-11-01. The other CAISO endpoints, columns and limits come from the code of an open-source client called `gridstatus`, read at commit `e464ba1` (2026-11-01) and checked again at `fc02dee` (2026-12-26). That code is good evidence of how the API behaves, but it is not CAISO's own text. The OASIS Interface Specification and the BPMs could not be read. Of the CAISO tariff, only the price correction rules were read, from another network on 2026-12-28. The BPA, EIA and ICE numbers come from real files, checked again on 2026-12-28. These files move, so a fresh pull can show different numbers.

Why it fails is not known; a network filter is likely, because two tests eight weeks apart gave the same result. The OASIS and Today's Outlook terms of use could not be read either. Where to run a live pull from is therefore a decision to make deliberately; nobody should look for a way around a possible filter. Without CAISO access, three paths remain: EIA-930 for load and generation, the EIA hub file for SP15 (NP15 is thin there), and the hosted Grid Status API, which needs a key. That API's terms were not read. Only it can stand in for nodal LMPs.
:::

## How it works

### Four layers

| Layer | System | What it gives | Access |
|---|---|---|---|
| CAISO market | OASIS | Prices, ancillary services, forecasts, schedules, transfers, shadow prices | Appears keyless; the client sends no credentials |
| CAISO operations | Today's Outlook, daily reports | 5-minute system demand, fuel mix, storage, outages | CSV, HTML, XLSX |
| Non-RTO physical | BPA files, EIA-930 | Load, generation, interchange, flows | BPA is open. EIA bulk CSV needs no key; the API needs a free key |
| Bilateral price | EIA hub file, FERC EQR | Daily peak-block index, quarterly transaction records | EIA Excel. EQR through PUDL, no key |

SPP's RTO West opened on 2026-04-01. Its data sits in SPP systems and is outside the scope of this lesson.

Watch the name clash. CAISO OASIS is a market data store. FERC OASIS is the transmission reservation system required by 18 CFR Part 37. BPA's is the OATI product webSmartOASIS. They are different things.

### OASIS: one door, many reports

OASIS does not have a separate address for each dataset. There is one endpoint: `oasisapi/SingleZip`, and `oasisapi/GroupZip` for group reports. The request is defined by `queryname` (or `groupid`), a fixed `version`, `market_run_id` and a UTC time window. The response is a ZIP. Inside is CSV with `resultformat=6` or XML with `resultformat=5`. The request below is a single line, split here for reading:

```text
https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6
  &queryname=PRC_LMP&version=12&market_run_id=DAM
  &startdatetime=20261101T07:00-0000
  &enddatetime=20261102T08:00-0000
  &node=TH_SP15_GEN-APND
```

The same market run goes by different names in different reports. The name of the price column also changes by report. So you keep a mapping table for each report:

| Run | Interval | Price report | `version` | Run code | Price column | Window: single node, all nodes |
|---|---|---|---:|---|---|---|
| Day-ahead, IFM (Integrated Forward Market) | Hourly | `PRC_LMP` | 12 | `DAM` | `MW` | 31 days, 1 day |
| FMM (Fifteen-Minute Market) | 15 min | `PRC_RTPD_LMP` | 3 | `RTPD`. In `SLD_FCST`, `RTM` with `execution_type=RTPD` | `PRC` | 31 days, 1 hour |
| RTD (Real-Time Dispatch) | 5 min | `PRC_INTVL_LMP` | 3 | `RTM`. `RTD` in transfers and `PRC_SPTIE_LMP` | `VALUE` | 31 days, 1 hour |
| HASP (Hour-Ahead Scheduling Process) | 15 min | `PRC_HASP_LMP` | 3 | Set by the report name | `MW` | 1 hour |
| RUC (Residual Unit Commitment) | Hourly | No price report; schedule in `ENE_SLRS` | 1 | `RUC` | None | 31 days |

The data is in long format. The `LMP_TYPE` column gives a separate row for each price: `LMP`, `MCE`, `MCC`, `MCL`, `MGHG`. Rows do not arrive sorted by time. The interval start has four spellings: `INTERVALSTARTTIME_GMT`, `INTERVAL_START_GMT`, `STARTTIME_GMT`, `START_DATE_GMT`. `OPR_HR` is hour ending, meaning the hour is numbered by its end. A start of 2023-04-21 13:00 GMT is 06:00 Pacific, and `OPR_HR` is 7.

Location IDs are read by prefix. `TH_NP15_GEN-APND`, `TH_SP15_GEN-APND` and `TH_ZP26_GEN-APND` are the three trading hubs. The `-APND` suffix means aggregated node, and the `DLAP_` prefix means default load aggregation point. WEIM nodes are in the same reports, for example `ELAP_BPAT-APND` for BPA load. Resource IDs and PNode IDs often look nothing alike: the node for resource `ARW_2_RTLSNKRD_Z1` is `RTLSNKRD_2_Z1GNODE`. Do not join them by text similarity. The APNode-to-PNode mapping is in `ATL_PNODE_MAP`, but the weights are not in the fields gridstatus reads. IDs also change, and BPA's file carries its own change log.

::: dikkat
**An empty response does not mean no data.** When there is no data, OASIS returns HTTP 200 and an XML error file inside the ZIP. gridstatus spots this from three signs: no `Content-Disposition` header, `.xml.zip;` in the header, or `.xml` in the body. When the limit is exceeded, HTTP 429 comes back. The client retries three times, then only logs a warning and returns an empty table. So a limit, a report that is not ready and a real gap all end in the same empty table. The XML body tells them apart: it carries an error code and a description, and in the client's code 1000 means no data while 1015 means that OASIS is still building the group file. Treat every empty result as an error. Retry, log the XML body, and do not write "no data" to the store.
:::

The official text of the limit could not be read. All we have is a code comment: "OASIS rate-limits ~1 request per 5s". So gridstatus waits 5 seconds between OASIS calls, and 4 seconds on some calls. Transport is changing too. gridstatus moved OASIS to HTTPS in v0.37.0 (2026-10-22). In the earlier v0.35.0 (2026-03-13) it had to turn off certificate verification. According to a code comment, `urllib` on macOS fails on this certificate chain while `requests` works.

### Today's Outlook and daily reports

**Today's Outlook** is a set of 5-minute, system-level CSV files with no nodes. The address is `www.caiso.com/outlook/current/{file}.csv`, and `outlook/history/{yyyymmdd}/{file}.csv` for past days. The files are `fuelsource.csv`, `demand.csv` (`Current demand`), `storage.csv` (`Total batteries`, where a negative value is charging), `rtm_forecast_7day.csv` (`Demand`, `Net Demand`, RA capacity forecast) and `stats.txt`.

The traps are these. CloudFront serves a cached copy at the same URL, so gridstatus adds `?_=<epoch>` to the address. In spring the row for the missing hour stays, but its columns come back empty. There may be extra rows at the end of the file, and the midnight row may belong to the next day. In `rtm_forecast_7day.csv`, `Time` is the interval end. The "current" file may still hold the previous day.

The **Daily renewable report** is HTML, and the data sits in JavaScript arrays. It covers the previous day and appears at 10:00 PT. It shows 5-minute solar and wind separately for CAISO and WEIM. It splits curtailment into Economic, SelfSchCut and OperatorInstruction, each Local or System. The file name can change with `-corrected`. The old curtailment PDFs ended on 2025-05-31. The arrays in the **Daily Energy Storage Report** have no timestamps, so you build the time from the index. On 23- and 25-hour days that produces errors. Indeed, `get_curtailment` threw `AmbiguousTimeError` on reports after 2026-10-01 until it was fixed.

**Outages are published by name.** The one the client reads is the prior trade date report (`prior trade date report`), which starts on 2021-06-17 and is XLSX, with the sheet name `PREV_DAY_OUTAGES`. The same outage repeats for days, so deduplicate on `OUTAGE MRID` and `CURTAILMENT START DATE TIME`. The date format in the file name changed on 2024-05-31 and again after 2025-01-12. For an aggregate view, `AGGR_OUTAGE_SCH_GRP` gives hourly MW by trading hub and fuel. All of these details rest on client code; the CAISO page could not be opened.

**Public bids** sit in the `PUB_DAM_GRP` and `PUB_RTM_GRP` groups. They are published with a 90-day lag, one day per request. The 90 days is also a client constant; the tariff text was not read. No unit-level generation schedule ahead of delivery was found among the client's reports. For aggregate schedules there is `ENE_SLRS`.

**CMRI** is a participant system and is not public. Its details could not be verified.

### A price is published once, then corrected

CAISO does not show two labels such as "preliminary price, then final price". The result is published, and corrections come from a separate report: `PRC_CORR_GRP`. You send one request per trade date. The columns include `TRADE_DATE`, `MARKET`, `AFFECTED_AREA`, `CORRECTION_REASON` and `REPORT_GENERATED`. `REPORT_GENERATED` is in UTC, while `TRADE_DATE` is a Pacific day; gridstatus 0.37.0, the latest release on 2026-12-28, reads both as Pacific, so its correction times are 7 or 8 hours late. The fix is on its main branch. `HOUR_ENDING` 25 is the repeated 01:00 hour of the fall-back day. A correction can come weeks later: the day-ahead prices of 2026-10-20 were corrected on 2026-11-03. A correction with several reasons puts an unquoted line break into the CSV and breaks the parser. That happened for trade date 2026-10-13.

The tariff limits the time for corrections: the end of the third business day after the trading day for day-ahead prices, and of the fifth for real-time prices (§35.2). New entrants stretch the window to 10 business days. For day-ahead prices this lasts at most 180 days after an EDAM entity's first trading day (§33.35), for real-time prices at most 90 days after an EIM entity's first day (§29.35). PacifiCorp's 180 days, counted from 2026-05-01, ended on 2026-10-28 at the latest. Portland General Electric started on 2026-10-01, so its limit is 2027-03-30. The correction of 2026-10-20 above came exactly on the tenth business day. The tariff does not say whether the longer window covers every area. After the window, a price changes only on a FERC order, or when CAISO repairs a processing error that it logged in time: within 20 business days, or 30 if an EDAM or EIM area was separated from the market (§35.3).

Whether the corrected value overwrites `PRC_LMP` could not be read. The safe assumption is that it does. If you are backtesting, store the first copy you see with its download time. For forecasts, too, the publication time is mostly not in the data.

Real-time runs also publish advisory intervals beyond the binding interval. According to BPA's 2018 description, each FMM gives 4 to 7 advisory intervals and each RTD 9 to 13. A forward interval value is not a final price.

### WEIM, EDAM and Markets+: status on 2026-12-28

| Structure | Status | Data |
|---|---|---|
| WEIM | Live since 2014, 21 BAAs as of May 2025. BPA joined on 2022-05-03 | OASIS and CAISO reports |
| EDAM | Opened on 2026-05-01 with PacifiCorp (PACW, PACE). PGE entered on 2026-10-01. BANC, LADWP, PNM and TID planned for 2027. Dates are from the press | OASIS, with new groups |
| Markets+ | Not live. Wave 1 targeted for 2027-10-01, Wave 2 for 2028-10-01 | None yet, zero history. SPP will be the operator |
| BPA | The 2026-03-16 proposal was to join in Wave 2 and leave WEIM around 2027-10-01. The new administrator is reviewing it. BPA now plans a draft decision early in 2027, with four options open: Markets+, EDAM, the status quo or something else | Decision pending |
| WEIS | Ended on 2026-04-01 | Gone |

This table is for data engineering. When a BA changes markets, its reports change too. Put 2027-10-01 and 2028-10-01 on your schema migration calendar.

EDAM's main new data are these: Imbalance Reserve and Reliability Capacity prices (`DAM_CAP_PRC_GRP`, starting 2026-05-01) and wind and solar forecasts by BA (`EDAM_WND_SLR_FORECAST_GRP`, XML only). Transfer data is `ENE_EIM_TRANSFER_TIE` version 4. Day-ahead results are targeted for 13:00 PT, but that target was missed on several days in May 2026, according to the press.

### The non-RTO West

**BPA** is the best physical source. The files are plain text or Excel, and no key is needed. `baltwg.txt` gives 7 days of 5-minute load and generation. `WindGenTotalLoadYTD_2026.xlsx` is for history; the page says it goes back to 2007. There are no prices. Coverage is only the BPA balancing authority. Loads served by transfer and customers with their own BA, such as Seattle and Tacoma, are left out. According to BPA's note, `WindBasepoint` in `twndbspt.txt` is the sum of WEIM's 5-minute dispatches for BPA's wind plants, not for the whole area. It is one of the few public WEIM dispatch totals.

**EIA-930** gives the Lower 48's BAs hourly; the 2026 file had 60 BAs. There are no prices. The bulk CSV needs no key. The API needs a free key and returns 5,000 rows per JSON response. The file holds completed days only and ends at local midnight. On 2026-12-28 it ran to December 26 for CISO and BPAT. Codes change too: `SWPW` and `BHBA` opened on 2026-04-01, and `WACM` and `WAUW` closed.

**Bilateral hubs.** No public hourly price was found for Mid-C or Palo Verde. The public record comes in two parts. The first is the ICE daily index that EIA republishes with permission every two weeks. The 2026 file has no product other than the peak block. The second is FERC EQR (Electric Quarterly Reports). It carries transaction-level prices, but the filing window closes a month after the quarter ends (April 30, July 31, October 31 and January 31). Order 917 rewrote 18 CFR 35.10b to four months, effective 2026-05-26, but FERC applies the longer window only once its new XBRL-CSV filing system runs, and no date is set. EQR can be read without a key from the Parquet copy that PUDL publishes, by delivery point or by seller; the lesson `federal-veri` covers it.

2026 statistics from the ICE file, trade dates 2025-12-26 to 2026-10-27:

| Hub | Days | Avg daily MWh | Median trades | Weighted USD/MWh | Min | Max | Single-trade days |
|---|---:|---:|---:|---:|---:|---:|---:|
| Mid C Peak | 189 | 23,731 | 46 | 35.72 | −0.40 | 130.89 | 0 |
| Palo Verde Peak | 189 | 4,351 | 7 | 34.98 | 2.33 | 100.25 | 9 |
| SP15 EZ Gen DA LMP Peak | 187 | 19,084 | 27 | 32.29 | −2.80 | 87.38 | 1 |
| NP15 EZ Gen DA LMP Peak | 90 | 2,542 | 3 | 40.69 | 5.00 | 85.99 | 21 |

Mid-C's volume is 5.45 times Palo Verde's, and its median trade count is 6.57 times. At NP15, 23.3% of days are a single trade, and on 36 of 90 days the high equals the low. A single-trade day is not an index; it is one deal. A peak block also averages the solar trough and the evening ramp into one number. It cannot see the shape that sets value in the West.

Licensing is a separate matter. EIA data is public domain, but EIA publishes ICE data with permission and says licensed content may be protected. Check this before redistributing.

**WECC** is a reliability organization, not a market. No price data was found, and its main site returned 403 to scripts. **WRAP** (Western Resource Adequacy Program) is a Western Power Pool program, and most of its site requires a login. According to BPA's plan, binding operation starts in November 2027.

## Calculation

The calculations in this lesson are not settlement calculations; they are data validation calculations. That is why there are no tariff section numbers: the CAISO Tariff and BPMs could not be read. The basis for each calculation is written next to it.

### 1. From operating day to UTC window and row count

OASIS wants UTC, and the `-0000` suffix is written literally. A Pacific day starts at local midnight.

::: formul
$$t^{UTC}_{start}=d+00{:}00-\delta(d),\qquad t^{UTC}_{end}=(d+1)+00{:}00-\delta(d+1)$$

$$H_d=\frac{t^{UTC}_{end}-t^{UTC}_{start}}{1\text{ hour}},\qquad N_{DA}=5\times H_d$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $d$ | Trade date, Pacific calendar | date |
| $\delta(d)$ | UTC offset at local midnight that day: PDT −7, PST −8 | hours |
| $H_d$ | Hours in the day: 23, 24, 25 | hours |
| $5$ | Number of `LMP_TYPE` values: `LMP`, `MCE`, `MCC`, `MCL`, `MGHG` | rows/hour |
| $N_{DA}$ | Expected rows for one node, `PRC_LMP`, `DAM` | rows |

Basis: gridstatus `caiso.py`, request format and row test. Tested live on 2026-11-02: every one of 9,656 nodes had 25 hours for trade date 2026-11-01. The client had already pivoted the five types into columns, so the factor of 5 rests on its code. This test is for day-ahead. For a real-time report, read the interval count and type count from the first file first.

The time field differs by market. The same join code does not work for all of them:

| Market | DST end day | Key | Evidence |
|---|---|---|---|
| CAISO | GMT field `INTERVALSTARTTIME_GMT`, the start of the interval | UTC | Client code |
| SPP | GMT field `GMTIntervalEnd` in the price files, the end of the interval | UTC | SPP data guide v36 |
| PJM | `datetime_beginning_utc` | UTC | Client code |
| NYISO | Value such as `EDT` in the `Time Zone` column | Column | Client code |
| ERCOT | `DSTFlag` (NP4-190-CD, NP6-905-CD), `repeatHourFlag` (NP6-788-CD) | Flag, named differently by report | API definition |
| ISO-NE | 25 hours, repeated hour `02X` | Local label | File read |
| MISO | EST year-round, 24-hour day | Fixed offset | File read |

### 2. Pull time

OASIS is a batch-job resource. Work out the time before you start.

::: formul
$$N=\left\lceil\frac{D}{W}\right\rceil,\qquad T=N\,(s+p\,r)$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $D$ | Period to pull | days or hours |
| $W$ | Report window, from the table above | same as $D$ |
| $N$ | Number of requests | count |
| $s$ | Wait per request, 5 | seconds |
| $p$ | Share of requests retried, an assumption | ratio |
| $r$ | Total wait across the three retries: 5 + 5 + 10 = 20 | seconds |
| $T$ | Total time per report, excluding download time | seconds |

Basis: gridstatus `_get_oasis`, `support_date_range`. The 5 seconds is a code comment, not CAISO text. Whether the limit is per IP could not be read. File sizes are also unknown.

### 3. LMP component identity

CAISO's LMP has one more component. On top of energy, congestion and losses, a GHG (greenhouse gas) row comes back. This identity is the row test to check on every pull.

::: formul
$$LMP_{i,t}=MCE_{i,t}+MCC_{i,t}+MCL_{i,t}+MGHG_{i,t}$$
:::

| Term | `LMP_TYPE` | Meaning | Unit |
|---|---|---|---|
| $MCE$ | `MCE` | Marginal cost of energy | USD/MWh |
| $MCC$ | `MCC` | Marginal cost of congestion | USD/MWh |
| $MCL$ | `MCL` | Marginal cost of losses | USD/MWh |
| $MGHG$ | `MGHG` | Greenhouse gas component | USD/MWh |

Basis: the `LMP_TYPE` values are in gridstatus, and the sum was tested on live data. On 2026-11-02 it held within 0.01 USD/MWh on all 241,400 node-hours of trade date 2026-11-01. BPA's EIM workshop names the same parts: energy, congestion, losses and GHG compliance for serving California load. It adds that nodes outside CAISO can carry a negative GHG value in WEIM. CAISO's own definition, tariff Appendix C, could not be read. The GHG row is a break in the series: gridstatus notes that the day-ahead value was always 0.0 and carries numbers since EDAM. Its client dropped the column until 2026-05-04, so an older store may lack it.

### 4. WEIM transfer netting

::: formul
$$T^{net}_{b,i}=\sum_{k\in b}s_k\,VALUE_{k,i},\qquad s_k=\begin{cases}-1 & DIRECTION_k=\text{I}\\+1 & \text{otherwise}\end{cases}$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $b$ | BAA, `FROM_BAA` or `TO_BAA` | code |
| $i$ | Interval, within a single `MARKET_TYPE`: `RTD` or `RTPD` | time |
| $k$ | Row, by `TIE_NAME` | row |
| $VALUE$ | Transfer quantity. The client labels it MW | MW |
| $DIRECTION$ | `I` means import, and the sign is flipped | code |

Basis: how gridstatus handles `ENE_EIM_TRANSFER_TIE`; not tested live. Do not add `RTD` and `RTPD` rows together, or you count the same transfer twice.

### 5. Available capacity by resource

::: formul
$$A_{r,t}=P^{max}_{r}-C_{r,t}$$
:::

| Term | Column | Unit |
|---|---|---|
| $P^{max}_r$ | `Resource PMAX MW` | MW |
| $C_{r,t}$ | `Curtailment MW` | MW |
| $A_{r,t}$ | Available capacity, not published, derived | MW |

This formula is this lesson's own subtraction, not a CAISO field. The column names come from client code and were not tested on a current file.

### 6. EIA-930 balance and CISO's charging gap

The basic EIA-930 check is simple. Positive interchange is net export.

::: formul
$$\text{Diff}_{h}=NG_{h}-TI_{h}-D_{h}$$

$$ND_{h}=F_{h}-Solar_{h}-Wind_{h}$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $NG$ | Net Generation | MWh, same as hourly average MW |
| $TI$ | Total Interchange, positive is net export | MWh |
| $D$ | Demand | MWh |
| $F$ | Demand Forecast | MWh |
| $ND$ | Net demand, computed in this lesson with forecast load | MWh |
| $O$ | Other Fuel Sources | MWh |

Basis: the EIA-930 file, July to October 2026, recomputed from the 2026-12-28 copy. The difference is close to zero at BPAT, PACE, PACW and AZPS: median 0, p99 at most 2 MW. At CISO the median absolute difference is 1,441 MW and p99 is 11,479 MW.

At CISO the `Battery Storage` column is empty. EIA's table says "Not yet able to report new sources" for CISO. Batteries show up inside `Other`: in October 2026 the hourly average of $O$ swings between −7,795 and +7,566 MW. The model below is an inference from this finding, and EIA does not say it. Let $C$ be charging, $L$ non-charging load and $G$ gross generation. If the physical balance is $G-C-TI=L$:

::: formul
$$NG=G-C,\quad D=L+C\quad\Rightarrow\quad \text{Diff}=(G-C-TI)-(L+C)=-C$$
:::

So charging is counted twice: once subtracted from generation, once added to demand. This reading has three independent measures: $D-F$, $-\text{Diff}$ and $-O$. In the July-October data, over the 1,539 hours with $O<0$, a regression of $D-F$ on $O$ gives a slope of −0.969 and an R² of 0.912. Over the 884 hours with $O>1{,}500$, the median $D-F$ is −6 MW. In discharge hours, demand and forecast line up. The pattern held in November and December: slopes of −0.898 and −0.878.

### 7. BPA implied net interchange

::: formul
$$NI_t=(VER_t+Hydro_t+Fossil_t+Nuclear_t)-Load_t$$
:::

| Term | `baltwg.txt` column | Unit |
|---|---|---|
| $VER$ | VER, variable resources such as wind and solar | MW |
| $Hydro$ | Hydro | MW |
| $Fossil$ | Fossil/Biomass | MW |
| $Nuclear$ | Nuclear | MW |
| $Load$ | Load, BA load | MW |

Basis: the BPA file. A positive result means net export. BPA's `baltwg3.txt` view also gives the measured net interchange, and the two differ by a steady offset: on 2026-12-28 the published value was 41 MW above this formula on average over 1,768 rows (26 to 61 MW), and the 2026 annual file has the same median. BPA does not explain it. Use the published column when you have it.

### 8. Hub index and block volume

::: formul
$$\bar p=\frac{\sum_j p_j\,q_j}{\sum_j q_j},\qquad \text{Notional}=Q\,\bar p,\qquad \overline{MW}=\frac{Q}{16\,n}$$
:::

| Term | Meaning | File column | Unit |
|---|---|---|---|
| $p_j, q_j$ | Price and quantity of a single trade, not published | None | USD/MWh, MWh |
| $\bar p$ | Weighted average | `Wtd avg price` | USD/MWh |
| $Q$ | Daily volume | `Daily volume MWh` | MWh |
| $n$ | Number of peak delivery days. Sundays do not count in the West | From delivery start and end dates | days |
| $16$ | Peak block hours. Read from the data: one-day volume is always a multiple of 400 MWh, two-day volume of 800, and 400 = 25 MW × 16 hours | None | hours/day |

Basis: the EIA wholesale data page, which gives the index as $I=\sum(P\times V)/T$ and says that volume counts the sell side only. The block size was inferred from the data, not from the ICE contract, which was not read.

::: dikkat
**ICE rows are not what they seem.** 43 Mid C rows are 2-day packages and 1 is a 3-day package. The 3-day one runs from Saturday 2026-01-03 to Monday 2026-01-05 and holds two peak days, because its 20,800 MWh is a multiple of 800 and not of 1,200. So one row is not always one delivery day. The `Change` column gives the difference from the previous row in only 167 of 188 Mid C cases, so do not mistake it for a day-on-day change. A day with no row is mostly a day with no ICE trade, so do not treat the data as a continuous series.
:::

## Example

::: ornek
**This is an example.** Steps 1 to 4 are made up, because no OASIS row can be shown here. The component numbers are illustrative. Steps 5 to 9 are real: they come from EIA, BPA and ICE files read on 2026-11-01 and recomputed from the 2026-12-28 copies. All the arithmetic was run in Python.

Task: pull the SP15 day-ahead price for trade date 2026-11-01, validate it, then build a picture of the West that week from the layers that do not need CAISO access.

**Step 1, the window.** Pacific midnight on 2026-11-01 is still PDT. The next midnight is PST.

| Trade date | Start | End | $H_d$ | $N_{DA}$ |
|---|---|---|---:|---:|
| 2026-03-08 | `20260308T08:00-0000` | `20260309T07:00-0000` | 23 | 115 |
| 2026-07-15 | `20260715T07:00-0000` | `20260716T07:00-0000` | 24 | 120 |
| 2026-11-01 | `20261101T07:00-0000` | `20261102T08:00-0000` | 25 | 125 |
| 2026-11-02 | `20261102T08:00-0000` | `20261103T08:00-0000` | 24 | 120 |

The request is for `TH_SP15_GEN-APND`, `PRC_LMP`, version 12, `DAM`, over the 25-hour window above.

**Step 2, a safe first pull.** Check these in the response, in order. Is there a CSV inside the ZIP? Are there 125 rows? Is the `MW` column filled? Pivot the rows on `LMP_TYPE` and sort them by time. Read `OPR_HR` as hour ending.

**Step 3, the component test.** One hour, illustrative numbers: MCE 30.00, MCC +4.50, MCL +0.80, MGHG +2.28 USD/MWh.

$MCE+MCC+MCL+MGHG$ = 30.00 + 4.50 + 0.80 + 2.28 = **37.58 USD/MWh**.

If the `LMP` in the file is 37.58, the row passes. Code that forgets MGHG gets 35.30 and comes up 2.28 short. The 2.28 is not arbitrary: in May 2026 the CAISO day-ahead GHG component averaged about 2.28 USD/MWh. In the midday block it was 0.14, and 96% of those hours were exactly 0. The source is an opinion piece. So this average is not spread evenly over the hours, and seeing zero at midday is not an error.

**Step 4, the history plan.** $s$ = 5 seconds.

| Job | $D$ | $W$ | $N$ | $T$ |
|---|---:|---:|---:|---:|
| Single node DA, one year | 365 days | 31 days | 12 | 60 s |
| All nodes DA, one year | 365 days | 1 day | 365 | 30.4 min |
| All nodes RT, one report, one year | 8,760 hours | 1 hour | 8,760 | 12.17 hours |

FMM and RTD together take 24.3 hours, and 24.8 hours with DA. If 2% of requests are retried ($p$ = 0.02, an assumption), a single RT report takes 8,760 × (5 + 0.02 × 20) = 47,304 s, or 13.14 hours. Your rate ceiling is 12 requests a minute, 17,280 a day. A single sequential worker is the natural design.

**Step 5, the EIA-930 balance.** First a well-behaved BA: the first row of the BPAT file gives 12,911 − 6,435 = **6,476**. That matches Demand, so the difference is 0.

Now CISO, October 2026 hourly averages, MW. The Diff column was computed from the values in the file. Recomputing from the rounded averages moves it by at most 1 MW.

| HE | Forecast | Demand | Net gen | Interchange | Solar | Other | Diff |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 22,022 | 22,895 | 16,707 | −5,634 | −46 | −608 | −554 |
| 9 | 25,196 | 28,350 | 21,509 | −2,618 | 10,428 | −3,175 | −4,224 |
| 12 | 23,624 | 31,193 | 20,703 | −1,840 | 15,953 | −7,795 | −8,650 |
| 16 | 28,549 | 32,015 | 25,863 | −1,579 | 14,452 | −3,427 | −4,574 |
| 19 | 32,317 | 32,184 | 27,173 | −4,831 | 160 | +7,566 | −181 |
| 22 | 29,647 | 29,289 | 24,366 | −5,075 | −45 | +5,395 | +152 |

HE12: 20,703 − (−1,840) − 31,193 = **−8,650 MW**. The balance does not hold.

**Step 6, estimate charging three ways.** In charging hours the three measures sit side by side, MW:

| HE | $D-F$ | $-\text{Diff}$ | $-O$ |
|---:|---:|---:|---:|
| 9 | 3,154 | 4,224 | 3,175 |
| 12 | 7,569 | 8,650 | 7,795 |
| 16 | 3,466 | 4,574 | 3,427 |

At HE12 the three numbers fall between 7.6 and 8.7 GW. At HE19, by contrast, $O$ is +7,566, so the batteries are discharging. Diff drops to −181 MW, and $D-F$ is −133 MW. The model holds together. Because the averages mix different days, this table shows magnitude, not exact charging.

A correction attempt: $D+\min(O,0)$. At HE12, 31,193 − 7,795 = 23,398 MW, 226 MW below the forecast. At HE9, 25,175 MW, 21 MW below. At HE16, 28,588 MW, 39 MW above.

**Step 7, net demand.** With forecast load: HE12 23,624 − 15,953 − 1,808 = **5,863 MW**. HE19 32,317 − 160 − 2,019 = **30,138 MW**. The swing is 24,275 MW; over seven hours that is 3,468 MW/hour. These are monthly averages. If you do the same calculation with Demand, you get HE12 13,432 and HE19 30,005 MW. The swing falls to 16,573 MW, so the ramp looks 31.7% smaller.

**Step 8, BPA.** The 2026-11-01 10:15 PST row, MW: VER 638, Hydro 4,938, Fossil/Biomass 1,189, Nuclear 1,152, Load 7,699.

(638 + 4,938 + 1,189 + 1,152) − 7,699 = 7,917 − 7,699 = **+218 MW**, net export. Across the 7-day file the average is +373 MW, with a range of −1,086 to +2,174 MW. `baltwg.txt` keeps only 7 days, so this row is gone today. The annual file keeps the same interval with slightly different, interpolated values: the formula gives +226 MW there, and BPA's own net interchange column reads +268 MW.

The clock trap is on the same day. You expect 7 days × 288 intervals = 2,016 rows, and the file gives 2,028. The 12 labels from 01:00 to 01:55 appear twice, with `PDT` and `PST`. Drop the suffix and the rows collide. The annual file has no suffix, only a second column in UTC: use that one. The file was downloaded at 10:24:33 and the last filled row was 10:15, so it was 9.55 minutes behind. Future rows are reserved in advance as blanks. File names use the day of the year too: `BPATdaily3052026.csv` is day 305 of 2026, which is 2026-11-01.

**Step 9, the hubs.** Trade date 2026-10-27, delivery 2026-10-28:

| Hub | $\bar p$ USD/MWh | $Q$ MWh | $Q$/400 | $\overline{MW}$ | Notional USD |
|---|---:|---:|---:|---:|---:|
| Mid C | 55.20 | 25,200 | 63 | 1,575 | 1,391,040 |
| SP15 | 37.19 | 14,400 | 36 | 900 | Not computed |
| NP15 | 47.53 | 1,600 | 4 | 100 | Not computed |
| Palo Verde | 27.83 | 2,400 | 6 | 150 | Not computed |

That day Mid C − Palo Verde = **27.37 USD/MWh**, Mid C − SP15 = 18.01, NP15 − SP15 = 10.34. A single day misleads: over the 187 delivery days up to then on which all three hubs traded, Mid C − Palo Verde averaged only +0.30 and SP15 − Palo Verde −7.32 USD/MWh. The average moves too. With trades through 2026-12-22 there are 220 such days, and the two figures are +3.77 and −5.53. The Mid C row carries 57 trades and the Palo Verde row 6. Before you weight a spread, check which leg is thin.
:::

::: dikkat
**Do not use CISO's Demand column as load.** A forecast model trained on this column learns a fake error of about 7,500 MW at midday. For the same reason, the weighted absolute error for CISO, $\sum\lvert F-A\rvert/\sum A$, comes out at 8.17% and means nothing. The same calculation for October 2026 gives 1.33% for BPAT, 8.55% for PACE, 9.37% for NEVP and 11.04% for AZPS. BPAT's number is so low that it is worth checking when the forecast column was produced. A fuel mix built from this file also shows batteries at zero and Other as negative. For load, use a series consistent with the forecast, or CAISO's own series.
:::

## Where to find it in the data

::: veri
| Result | System | Report or file | Field |
|---|---|---|---|
| DA LMP and components | CAISO OASIS | `PRC_LMP`, version 12, `DAM` | `LMP_TYPE`, `MW`, `OPR_DT`, `OPR_HR`, `INTERVALSTARTTIME_GMT` |
| FMM LMP | CAISO OASIS | `PRC_RTPD_LMP`, version 3, `RTPD` | `LMP_TYPE`, `PRC` |
| RTD LMP | CAISO OASIS | `PRC_INTVL_LMP`, version 3, `RTM` | `LMP_TYPE`, `VALUE` |
| Price correction | CAISO OASIS | Group `PRC_CORR_GRP`, version 1 | `TRADE_DATE`, `MARKET`, `CORRECTION_REASON`, `REPORT_GENERATED` |
| WEIM and EDAM transfers | CAISO OASIS | `ENE_EIM_TRANSFER_TIE`, version 4 | `TIE_NAME`, `FROM_BAA`, `TO_BAA`, `DIRECTION`, `VALUE`, `MARKET_TYPE` |
| IR and RC prices | CAISO OASIS | Group `DAM_CAP_PRC_GRP`, version 1 | `MARGINAL_CLEARING_PRICE`, `CAPACITY_PRICE`, `CONGESTION_PRICE`, `LOSS_PRICE` |
| EDAM wind and solar forecast | CAISO OASIS | Group `EDAM_WND_SLR_FORECAST_GRP`, XML | `BAA_GRP_ID`, `SOLAR`, `WIND` |
| Load forecast and actual | CAISO OASIS | `SLD_FCST` | Run: `7DA`, `2DA`, `DAM`, `ACTUAL` |
| Node mapping | CAISO OASIS | `ATL_PNODE_MAP` | `APNODE_ID`, `PNODE_ID` |
| 5-minute demand and batteries | Today's Outlook | `demand.csv`, `storage.csv` | `Current demand`, `Total batteries` |
| Named outages | CAISO outage reports | `PREV_DAY_OUTAGES` sheet | `OUTAGE MRID`, `CURTAILMENT START DATE TIME`, `Resource PMAX MW`, `Curtailment MW` |
| BA balance | EIA-930 | `EIA930_BALANCE_2026_Jul_Dec.csv` | Demand, Net Generation, Total Interchange, Forecast, fuel columns |
| BPA load and generation | BPA | `Wind/baltwg.txt`, annual `Wind/OPITabularReports/WindGenTotalLoadYTD_2026.xlsx` | Load, VER, Hydro, Fossil/Biomass, Nuclear |
| BPA path flows and TTC | BPA | `Paths/icf_data_summary.csv` | 15-minute wide format |
| Hub index | EIA, ICE | `ice_electric-2026.xlsx` | `Wtd avg price`, `Daily volume MWh`, `Number of trades` |
| Transaction-level sales | FERC EQR | Quarterly file; PUDL Parquet copy | See `federal-veri` |
:::
