---
id: pjm-miso-veri
track: veriye-dokunma
title: "Getting data from PJM and MISO"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "PJM Data Miner 2 API Guide, v15, 2026-02-10"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "Anahtar başlığı, rowCount ve startRow, 50,000 satır ve 366 gün sınırı, row_is_current ve version_nbr, _ept ve _beginning_ alanları, feed alan listeleri, 2025-11-01 güvenlik notu"
  - title: "PJM Data Miner 2 Historic Data Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-historic-data-guide.pdf"
    section: "§III arşiv eşikleri 731 ve 186 gün, §IV arşiv sorgusu kuralları; type süzgeci beş dakikalık feed'de yok"
  - title: "PJM Data Miner sayfası"
    url: "https://www.pjm.com/markets-and-operations/etools/data-miner-2"
    section: "Dakikada 600 ve 6 bağlantı, iç kullanım ve üyelik metni"
  - title: "PJM Data Availability"
    url: "https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-availability"
    section: "Kapalı veri listesi, teklifler için dört ay ve maskeleme, geçmiş veri sınırı"
  - title: "PJM Data Miner Terms of Use"
    url: "https://www.pjm.com/-/media/DotCom/etools/edatafeed/data-license-agreement-edata-feed-data-miner-2.pdf"
    section: "§1 yeniden yayım, §3 erişimin askıya alınması"
  - title: "PJM Data Miner Release Notes"
    url: "https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx"
    section: "18.05, 25.09, 25.11, 26.12 ve 26.12.1 sürümleri; 2026-12-28'de okundu"
  - title: "PJM Manual 11, Rev. 138, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.10 ve §2.11 fiyat doğrulama ve yeniden hesap, §2.3 günlük takvim"
  - title: "PJM Operating Agreement, Schedule 1, ER26-3759-000, yürürlük 2026-12-01"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf"
    section: "§1.10.8(e) fiyat düzeltme süreleri, PDF s. 303-304"
  - title: "PJM Manual 33, Rev. 21, yürürlük 2026-04-22"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m33.pdf"
    section: "§2 üyelik ücretleri, §6.1 toplulaştırma testi"
  - title: "PJM LMP Model sayfası ve Bus Model dosyası"
    url: "https://www.pjm.com/markets-and-operations/energy/lmp-model-info.aspx"
    section: "Üç aylık model güncellemeleri. Bus Model, 2026-09-16, 14,098 bus; hub dosyası, 2026-12-16, 12 hub"
  - title: "MISO Market Reports sayfası"
    url: "https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/"
    section: "Rapor listesi, kaldırma planının durdurulması, düzeltme paketleri"
  - title: "MISO day-ahead ex-post LMP dosyası, 2026-11-01"
    url: "https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv"
    section: "2026-12-28'de yeniden okundu, HE1 hub satırları, 2,628 düğüm, başlıkta EST notu"
  - title: "MISO real-time data API duyurusu"
    url: "https://www.misoenergy.org/markets-and-operations/rtdataapis/"
    section: "2025-12-12'den beri yalnız JSON, dakikada bir erişim ricası"
  - title: "MISO Public API, GetRealTimeFiveMinExPost"
    url: "https://public-api.misoenergy.org/"
    section: "Rolling ve Previous çağrıları, 2026-12-28; 20261227_rt_lmp_prelim.csv ile karşılaştırma"
  - title: "MISO Data Exchange FAQ, KA-01489"
    url: "https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us"
    section: "Kotalar, günlük yenileme, ABD dışı erişim, bakım, raporla API farkı"
  - title: "MISO Data Exchange User Guide"
    url: "https://cdn.misoenergy.org/MISO%20Data%20Exchange%20User%20Guide674561.pdf"
    section: "Hesap, abonelik, Open API dosyaları"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27, yürürlük 2026-09-30"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§5.1 (LMP bileşenleri, ex-ante ve ex-post), §9.1 (fiyat doğrulama, eksik aralık), §9.1.5.1 (saatlik ortalama)"
  - title: "MISO BPM-010 Network and Commercial Models, r22, yürürlük 2026-03-31"
    url: "https://cdn.misoenergy.org/BPM-010%20Network%20and%20Commerical%20Models49557.zip"
    section: "EPNode ve CPNode tanımları, üç aylık model takvimi"
  - title: "MISO Day-Ahead Cleared Offers Readers Guide"
    url: "https://docs.misoenergy.org/marketreports/Day-Ahead%20Cleared%20Offers_Day-Ahead%20Cleared%20Offers%20Readers%20Guide.pdf"
    section: "Sürüm 3.4, 2017-09-19: maskeli birim kodu, sürüm harfi, üç ay"
  - title: "MISO Legal and Privacy"
    url: "https://www.misoenergy.org/meet-miso/legal-and-privacy/"
    section: "Site içeriğinin yeniden yayımı"
  - title: "gridstatus istemci kodu ve CHANGELOG"
    url: "https://github.com/gridstatus/gridstatus/blob/fc02dee6f6d1ea5b3caa5ad3530610c225077513/CHANGELOG.md"
    section: "pjm.py, miso.py, miso_api.py, 0.37.0 sonrası sertifika düzeltmesi; main, commit fc02dee; ikincil kaynak"
quiz:
  - q: "A non-member wants one week of hourly prices for all 14,098 PJM buses. Each row is one bus-hour. The cap is 50,000 rows a call and 6 connections a minute. What is the minimum number of calls, and how many minutes does the pull take?"
    choices: ["47 calls, 7.83 minutes", "48 calls, 8.00 minutes", "8 calls, 48 minutes"]
    answer: 1
    why: "The row count is 14,098 × 168 = 2,368,464. Divided by 50,000 that is 47.37, which rounds up, because the last page is a call too: 48 calls. 48 / 6 = 8.00 minutes. Skip the rounding and the 47 pages miss the last rows. The estimate rests on the Bus Model row count, not on a measured feed size."
  - q: "MISO `GetRealTimeFiveMinExPost` returns an interval labelled 13:00 EST. Which column of the hourly MISO file does it belong to, and at what UTC time does it start?"
    choices: ["HE13, 17:55 UTC", "HE14, 18:00 UTC", "HE13, 18:00 UTC"]
    answer: 0
    why: "The label marks the end of the interval. The interval starts at 12:55 EST and ends at 13:00 EST. EST is a fixed UTC-5, so the start is 17:55 UTC. HE also marks the end of the hour, ⌈780/60⌉ = 13. Read the label as the start and you get 18:00 UTC and HE14, and the whole series shifts by one interval."
  - q: "In MISO, the LMP would have been 30 dollars/MWh in the 10 intervals from 12:05 to 12:50, 90 dollars/MWh at 12:55 and 150 dollars/MWh at 13:00. The 13:00 interval is missing and the rest are validated. What hourly price is published?"
    choices: ["35.45", "40.00", "45.00"]
    answer: 1
    why: "BPM-002 §9.1.5.1 gives the weight of a missing last interval to the one before it, so 12:55 counts for ten minutes. (10 × 30 × 5 + 90 × 10) / 60 = 40.00. 35.45 drops the missing interval and averages the 11 values. 45.00 is what the hour would have been with no interval missing."
  - q: "In the MISO ex-ante file, the ILLINOIS.HUB rows for 2026-10-30 HE18 give LMP 71.18, MCC 4.61 and MLC -3.11. What is the energy component?"
    choices: ["63.46", "71.18", "69.68"]
    answer: 2
    why: "The file has no energy row. MEC = LMP - MCC - MLC = 71.18 - 4.61 + 3.11 = 69.68. MLC is negative, so subtracting it adds. 63.46 is the sign error. INDIANA.HUB and MICHIGAN.HUB give the same 69.68 in that hour, and that is how you check the calculation."
  - q: "On the morning of 2026-11-01 an analyst wants to see a competitor's generation schedule for today in MISO. Which statement about the public data is true?"
    choices: ["`_da_co.zip` is published unmasked the next day", "A Data Exchange key gives output by unit", "Unit schedules are not published. The newest offer file is for market day 2026-08-03 and is masked"]
    answer: 2
    why: "2026-11-01 minus 90 days is 2026-08-03. The live test confirmed it: that file appeared on 2026-11-01, and the next day's returned 404. The code is random and carries no unit name, type or owner. Data Exchange is an API front end on the same reports and opens no confidential data. The only named positions are FTR results and the named uplift record."
---

Most PJM and MISO prices are free, but the two operators do not hand the data out the same way. PJM runs a single data store: Data Miner, opened through a keyed REST API. MISO runs three channels: static files with no key, live JSON with no key, and the keyed Data Exchange. The price itself rests on the same identity: the LMP (locational marginal price, the marginal price at a node) splits into energy, congestion and loss components. The trouble is around the price. The same hour carries three different labels, the same price comes in several versions, and an API limit stretches a day of four million rows over many minutes. A basis spread, an FTR backtest or a settlement check sits on top of this layer. An hour of misalignment or a double-counted version breaks the result without any warning.

## How it works

A few abbreviations come up throughout. DA means day-ahead and RT means real-time. D is the operating day, D-1 the day before and M+1 the following month. EPT is local US Eastern time (EDT in summer, EST in winter). EST is a fixed UTC-5. HE is hour ending. A BPM is a MISO Business Practices Manual.

### PJM: one store, a keyed API

The API Guide of 2026-02-10 documents 112 Data Miner feeds, and releases 26.12 and 26.12.1 added six more in December 2026: LMPs, ancillary service prices, load, forecasts, generation by fuel, aggregate outages, constraints, uplift, masked offers and FTR bids. The browser interface is open. The API needs a free key and a PJM tools account. A non-member emails `accountmanager@pjm.com` confirming internal use. "Data Miner 2" was renamed "Data Miner" in 2020, but the interface still lives at `dataminer2.pjm.com`.

Each feed opens through the paths `/<feed>` and `/<feed>/metadata`. Output is JSON, XML or `format=csv`. The key goes in the header:

```text
GET https://api.pjm.com/api/v1/da_hrl_lmps?rowCount=50000&startRow=1&row_is_current=true&format=csv
Ocp-Apim-Subscription-Key: <anahtarın>
```

This request format comes from the API Guide and the gridstatus code. Read the date filter and each feed's earliest date from the metadata path. It was not tested here with a valid key.

Outside Data Miner there are three more open sources. Data Viewer (read on 2026-11-01) shows the last 4 to 72 hours in a guest view, including the IT SCED forecast price, but it is not used for official billing values. The RPM (capacity auction), FTR (financial transmission right) and LMP Model pages offer open XLSX files. The independent market monitor, Monitoring Analytics, publishes aggregate results from confidential data. Totals that need participant-level data, such as total congestion cost, are read from its reports.

### MISO: three channels

**Market Reports** are static files under `docs.misoenergy.org/marketreports/<ad>`. A catalog query on 2026-11-01 gave 235 report names. No account is needed and there is no directory listing. You build the file name yourself:

```text
https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv
```

Daily files start on 2023-01-01. Older data sits in monthly ZIPs: `YYYYMM_da_lmp_csv.zip` runs from 2005-04 to 2015-02, `YYYYMM_da_expost_lmp_csv.zip` from 2015-02 to 2022-12, and `YYYYMM_rt_lmp_final_csv.zip` from 2005-04 to 2022-12. A single daily DA file is 1.2 MB, and the weekly 5-minute `_5MIN_LMP.zip` is about 45 MB.

**Public API** is keyless JSON with 38 endpoints at `public-api.misoenergy.org`. The old "real-time data broker" ended on 2025-12-12, and its address now returns `no data`. On the price side it holds only today and at most yesterday, so it is not a history tool. MISO asks you not to call it more than once a minute. Numbers arrive as text, and column order changes from endpoint to endpoint.

**Data Exchange** offers the Pricing API and the Load, Generation and Interchange API. It is free, and needs a MISO site account and a subscription for each API. The quota is 100 calls a minute and 24,000 a day. Exceed the minute limit and you get 429; exceed the daily quota and you get 403 with `Retry-After`. Data refreshes once a day: DA at about 18:45 GMT, RT at about 08:45 GMT. So it is not a live channel. Every other Wednesday at 15:30 EDT there is about 30 minutes of maintenance, which returns 500 errors. MISO's FAQ allows access from outside the US only through an IP whitelist.

| System | Access | Cost | Status, 2026-12-28 test |
|---|---|---|---|
| PJM Data Miner interface | Open | Free | Shell page responded |
| PJM Data Miner API | Key and account | Free | 403 without a key, from a security appliance. From a US network on 2026-11-02 it was 401, so only the key was missing |
| PJM Data Viewer | Guest | Free | Timed out; it opened on 2026-11-01 |
| PJM RPM, FTR, LMP Model files | Open | Free | Opened |
| PJM Markets Gateway, FTR Center, Capacity Exchange | Participant | Membership | Not tested |
| MISO Market Reports | Open | Free | Opened |
| MISO Public API | Open | Free | Opened |
| MISO Data Exchange | Account, subscription, US or whitelisted IP | Free | 403. MISO's FAQ explains a 403 as an IP outside its approved area |

The tests ran from one network whose exit country was not checked, without a key. Behavior from another address may differ.

### The life cycle of a price

A real-time price is not a single number. It passes through several stages, and each stage lives in a different place.

| Stage | PJM | MISO |
|---|---|---|
| Near-delivery signal, not used in settlement | `five_min_itsced_lmps`, the two-hour IT SCED look-ahead | Ex-ante: `GetExAnteLmp`, `_5min_exante_lmp.xlsx` |
| First settlement price | `rt_unverified_fivemin_lmps`, every 5 minutes | Ex-post: `GetRealTimeFiveMinExPost`. Provisional until daily validation |
| Verified | `rt_fivemin_hrl_lmps`, `rt_hrl_lmps` | Prelim: `_rt_lmp_prelim.csv`. The BPM says D+1 12:00 EST; live, it arrived at D+1 11:19 UTC |
| Final | `rt_fivemin_mnt_lmps`, `rt_da_monthly_lmps`. M+1, 4th business day 10:00, last confirmed 2018 | Final: `_rt_lmp_final.csv`. By 17:00 EST on the fifth business day; live, D+2 to D+4 in five samples |
| Later correction | Row version, `version_nbr` | Named packages, for example `July 15 2026 Pricing Correction` |

In MISO, ex-ante and ex-post differ in more than timing. They are two separate pricing methods. Ex-ante comes from SCED, ex-post from SCED-Pricing (ELMP). Settlement uses only ex-post. In the 2026-11-01 DA files, 39,963 of 63,072 node-hours differed by more than half a cent, and the largest gap was \$2.53.

On the day-ahead side, both operators publish results by 13:30 EPT. PJM's gate closes at 11:00 EPT and MISO's at 10:30 EPT. The MISO ex-post file arrives between 13:30 and 16:30 EPT; the live timestamp was 14:04 EDT.

Why does a PJM price change after the fact? Manual 11 §2.10-2.11 lists the reasons for recalculation: data entry error, software error, recording error. LPC is PJM's 5-minute price calculation. If a transmission constraint is logged less than four LPC intervals late, the price stays; at four or more, it is recalculated. PJM has a deadline too: corrected results must be posted by 17:00 on the 10th calendar day after D, or the first results are final (OA Schedule 1 §1.10.8(e)). In MISO, if up to 11 intervals in an hour fail, their weights pass to neighbors. If the whole hour fails and the hour is unconstrained with no scarcity pricing, ex-ante replaces ex-post. If it is constrained, the price is rebuilt from the best available sources.

### Identifiers

| Item | PJM | MISO |
|---|---|---|
| Lowest level | Bus, integer `pnode_id` | EPNode, for example `L CIN 08OBRIEN LD` |
| Settlement level | The same pnodes, plus aggregates | CPNode, for example `ALTE.1ROCKGEN`, at most 14 characters |
| Count | 14,098 buses in the Bus Model of 2026-09-16, 12 hubs | 2,660 CPNodes on 2026-12-28: 1,745 Gennode, 443 Loadzone, 426 Hub, 46 Interface. Before the December 1 model there were 2,628 |
| Type field | `pnode_type`, `pnode_subtype` | `Type` column. `.AZ` is for ARR (auction revenue right) zones |
| Model update | Quarterly. 2026: Mar 11, Jun 10, Sep 16, Dec 16 | Quarterly: Mar 1, Jun 1, Sep 1, Dec 1 |
| Change record | `pnode`: `effective_date`, `termination_date` (9999-12-31 if active) | `aggregated-pnode?date=`, `Dead_Node_Report` |

PJM gives no node coordinates. It treats location data as Critical Energy Infrastructure Information, and it publishes no grid shapefile either. In both markets you build the node-to-plant map yourself by matching names against EIA data.

### Open, released with a lag, and closed

| Data | PJM | MISO |
|---|---|---|
| Energy offers | `energy_market_offers`, four months, masked | `_da_co.zip`, `_rt_co.zip`, 90 days, cleared offers only, random unit code |
| Demand and virtual bids | `hrl_da_demand_bids`, `hrl_da_incs_decs`, aggregated by price point, no identities | `_bids_cb.zip`, 90 days, bid level, masked participant code |
| FTR results | **Named**. 2026/27 annual round 1: 117,990 rows, 244 participants | **Named**. November 2026 auction, November period: 121,159 rows, 147 participants |
| Uplift | `gen_specific_uplift_credit`, monthly, one month lag, with a `generator` field | `_Total_Uplift_by_Resource.xlsx`, named CPNode. The file of 2026-12-01 covers September 2026 |
| Capacity | Commitments confidential, aggregate supply curves open | ZRC (MISO capacity credit) offers after one month, unnamed |
| Unit output, nodal load | Closed | Did not appear in any report |
| Unit outages | Aggregate only | Aggregate only |
| Unit schedule before delivery | None | None |

Uplift is a payment that covers costs market revenue did not. This table holds two surprises. You cannot see a competitor's schedule for today, but you can see its FTR positions by name. A plant whose output is closed may have an uplift record that is open by name. MISO's mask is stable: its guide calls the unit code "a consistent number unique to each unit", and all 1,515 codes in the 2026-09-28 file are also in the 2026-09-29 file. The leading letter shows the randomization version, so the mask can be reset one day. Whether PJM's mask is stable over time is unclear.

PJM's aggregate releases pass the test in M33 §6.1: data from more than three participants and an area at least as large as a transmission zone. For fuel mix it requires at least three sources per fuel.

### License

Free prices do not mean free redistribution. PJM Terms of Use §1 explicitly prohibits non-members from republishing data. The Data Miner page says "internal use only", while §1 says "commercial purposes", so the texts do not quite match. The safest reading: no redistribution without membership. Associate Membership costs \$2,500 a year and Full Membership \$5,000 (M33 Rev. 21, 2026-04-22). A violation leads to suspended access. MISO's site terms prohibit republishing its content and write no separate exception for market data. None of this is legal advice.

## Calculation

The calculations in this lesson do not produce the price; they read it correctly. There are five: the pull budget, the hour label, going from 5 minutes to the hour, the energy component, and the release date.

### Pull budget

::: formul
$$R = L \times I \times D$$

$$C=\left\lceil\frac{R}{r_{max}}\right\rceil,\qquad T=\frac{C}{c}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $R$ | Rows to pull | Rows | Definition |
| $L$ | Number of locations. 14,098 for PJM buses | Locations | PJM Bus Model, September 2026 |
| $I$ | Intervals per day. 288 for 5-minute, 24 for hourly. 300 and 25 on the fall-back day | Intervals/day | Definition |
| $D$ | Number of days | Days | Definition |
| $r_{max}$ | Row cap per call, 50,000 | Rows/call | PJM API Guide |
| $C$ | Number of calls. The last page is a call too, so round up | Calls | Definition |
| $c$ | Rate limit. 600 for members, 6 for non-members | Connections/min | PJM Data Miner page |
| $T$ | Lower bound, excluding response time | Minutes | Definition |

$L$ is an estimate. 14,098 is the Bus Model row count, not the feed's row count. The feed also includes aggregates such as hubs and zones. According to the `gridstatus` notes, a historical hour returns 13,018 nodes. Confirm the real count with `totalRows`.

In MISO the budget takes a different shape. For Market Reports the call count is the file count, one request per day. In Data Exchange both limits apply together: at 100 calls a minute, the daily quota of 24,000 runs out in $24{,}000/100=240$ minutes. MISO fixes the page size, and its value is not in the sources.

### Hour label

::: formul
In a MISO file, for day $d$ and hour ending $h$, on every day of the year:

$$t^{UTC}_{bas}=d+(h-1)\,\text{hours}+5\,\text{hours},\qquad t^{UTC}_{son}=t^{UTC}_{bas}+1\,\text{hour}$$

If an interval's label in the MISO Public API is $\ell$:

$$h=\left\lceil\frac{\ell}{60}\right\rceil,\qquad t^{EST}_{bas}=\ell-5\,\text{minutes}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $d$ | Market day in the file, starting at midnight EST | Date | MISO file header |
| $h$ | Hour ending. HE1 = 00:00-01:00 EST | 1-24 | MISO file header |
| 5 hours | Offset between EST and UTC. It does not change with daylight saving time | Hours | MISO file header, live test |
| $\ell$ | Interval end, in minutes since midnight. Runs from 5 to 1440; the 00:00 label is the previous day's 1440 | Minutes | Live test, BPM-002 §9.1.5.1 |

Two pieces of evidence show the label is the interval end. The first is a live test, repeated on 2026-12-28: the average of the 17:05-18:00 labels matched the HE18 value in `20261227_rt_lmp_prelim.csv` within 0.005 at all 2,660 nodes. The 17:00-17:55 labels missed by up to \$15.87. The second is BPM-002 §9.1.5.1, which counts the intervals of an hour from 1205 to 1300.

| Item | PJM | MISO files | MISO Public API |
|---|---|---|---|
| Time stamp | `datetime_beginning_utc`, interval start | `HE 1`-`HE 24`, hour ending | `INTERVAL`, interval end |
| Time zone | UTC field available, `_ept` fields follow daylight saving | EST all year | EST all year |
| Fall-back day | 25 hours | 24 columns | 24 hours in EST |
| Join key | `datetime_beginning_utc` | Formula above | Formula above |

In MISO, day-ahead market gates are in EPT and file times are in EST. Two time zones sit side by side in the same market.

### From 5 minutes to the hour

::: formul
$$LMP^{RT}_{h}=\frac{\sum_{y}\tau_y\,LMP_y}{\sum_{y}\tau_y},\qquad \sum_{y}\tau_y=60$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $LMP_y$ | 5-minute ex-post LMP of interval $y$ | \$/MWh | MISO BPM-002 r27 §9.1.5.1 |
| $\tau_y$ | Interval weight, normally 5 | Minutes | Same |
| $LMP^{RT}_{h}$ | Hourly real-time price | \$/MWh | Same. The hour column in the file |

The missing-interval rule is in BPM-002 §9.1.5.1:

- **A missing interval in the middle** is shared by its two neighbors. If 1225 is missing, 1220 and 1230 each count for 7.5 minutes.
- **Two adjacent missing intervals** are shared by the two outer neighbors. If 1225 and 1230 are missing, 1220 and 1235 each count for 10 minutes.
- **A missing first interval** passes its weight to the next one. If 1205 is missing, 1210 counts for ten minutes.
- **A missing last interval** passes its weight to the one before. If 1300 is missing, 1255 counts for ten minutes.

Weight never leaves the hour, and the total stays 60 minutes. This rule is MISO's. In PJM, with 12 clean intervals, the calculation reduces to the same simple average. For a failed interval M11 §2.10 recalculates the price from other data, or from a neighboring interval; it gives no weighting rule.

### Energy component

::: formul
$$MEC_i = LMP_i - MCC_i - MLC_i$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $MEC_i$ | Marginal Energy Component, the system energy price | \$/MWh | MISO BPM-002 §5.1 |
| $MCC_i$ | Marginal Congestion Component, congestion | \$/MWh | Same |
| $MLC_i$ | Marginal Loss Component, losses | \$/MWh | Same |

| Item | PJM | MISO |
|---|---|---|
| Energy component | Published: `system_energy_price_da`, `system_energy_price_rt` | Not in the files or the open JSON, found by subtraction. The keyed Data Exchange has a `mec` field (client code) |
| Congestion | `congestion_price_da`, `_rt` | `Value = MCC` row |
| Loss | `marginal_loss_price_da`, `_rt` | `Value = MLC` row |
| Total | `total_lmp_da`, `_rt` | `Value = LMP` row |
| Exception | `rt_unverified_fivemin_lmps` and `five_min_itsced_lmps` have no energy column, found by subtraction | None |

In MISO, $MEC$ is the same at every node within an hour. That makes a cheap accuracy test for a file you pulled.

### Release date and archive limit

::: formul
$$D^{yayim}_{MISO}=D+90\ \text{days}\qquad D^{yayim}_{PJM}\approx D+4\ \text{months}$$

$$D^{arsiv}=D^{bugun}-N$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $D$ | Market day of the offer | Date | MISO file name |
| $D^{yayim}_{MISO}$ | Day the offer file appears. Between 06:19 and 07:19 UTC | Date | Live `Last-Modified`, eight measurements |
| $D^{yayim}_{PJM}$ | PJM offer release. The source says "four month delay" and gives no day count | Date | PJM Data Availability |
| $N$ | Archive threshold. 731 for `da_hrl_lmps` and `rt_hrl_lmps`, 186 for `rt_fivemin_hrl_lmps` | Days | PJM Historic Data Guide |

The archive is not just old data; it is a different kind of query. An archive query stays within a single UTC calendar year, cannot sort, and filters only by date, type, `row_is_current` and `version_nbr`. The five-minute feed does not accept the type filter at all. So you cannot pull the old history of a single pnode directly. A query that crosses the limit returns an error. The date range must not exceed 366 days either (API Guide).

## Example

::: ornek
**Step 1 uses real MISO rows. Steps 2 and 6 are date arithmetic. The prices in Steps 3 and 5 are illustrative. Step 4 is an estimate based on the Bus Model count.**

**Step 1. Derive the energy component.** Source `20261101_da_expost_lmp.csv`, HE1.

| Hub | LMP | MCC | MLC | Derived MEC |
|---|---:|---:|---:|---:|
| INDIANA.HUB | 33.41 | 4.72 | 1.51 | 27.18 |
| ILLINOIS.HUB | 28.77 | 1.70 | -0.11 | 27.18 |
| MINN.HUB | 19.65 | -5.70 | -1.83 | 27.18 |
| ARKANSAS.HUB | 14.85 | -11.53 | -0.80 | 27.18 |

$MEC$ is 27.18 at all four hubs, and in the file it was the same at all 2,628 nodes in every hour. The basis between Indiana and Arkansas is $33.41-14.85=18.56$ dollars. Of that, $4.72-(-11.53)=16.25$ dollars is congestion and $1.51-(-0.80)=2.31$ dollars is losses.

**Step 2. Align the hour.** Three labels for the same hour, 12:00-13:00 EST:

| Label | 2026-01-15 | 2026-07-15 |
|---|---|---|
| MISO file | HE13 | HE13 |
| MISO Public API | 12:05-13:00 | 12:05-13:00 |
| UTC start, PJM `datetime_beginning_utc` | 17:00 | 17:00 |
| PJM EPT hour start | 12:00 EST | 13:00 EDT |

The fall-back day is harder. On 2026-11-01, HE1 is 05:00-06:00 UTC and starts at 01:00 EDT local time. HE2 is 06:00-07:00 UTC and starts at 01:00 EST local time. The wall clock shows 01:00-02:00 twice, and the MISO file writes two separate columns.

**Step 3. Build the hourly price.** An illustrative CPNode, HE13 (labels 12:05-13:00). The 12:00 label just before is 30.10 dollars and belongs to HE12.

| Label | LMP | Label | LMP |
|---|---:|---|---:|
| 12:05 | 31.20 | 12:35 | 34.05 |
| 12:10 | 30.85 | 12:40 | 33.60 |
| 12:15 | 32.40 | 12:45 | 35.90 |
| 12:20 | 33.10 | 12:50 | 41.30 |
| 12:25 | 44.20 | 12:55 | 52.75 |
| 12:30 | 36.20 | 13:00 | 64.90 |

The total is 470.45, and the clean hourly price is $470.45/12=39.2042$ dollars.

| Case | Weight | Price | Difference |
|---|---|---:|---:|
| Clean hour | All 5 minutes | 39.2042 | |
| Reading the label as interval start (12:00-12:55) | 13:00 out, 12:00 in | 36.3042 | -2.9000 |
| 12:25 missing, rule | 12:20 and 12:30 at 7.5 minutes | 38.4083 | -0.7958 |
| 12:25 missing, average of 11 values (wrong) | None | 38.7500 | -0.4542 |
| 12:25 and 12:30 missing, rule | 12:20 and 12:35 at 10 minutes | 38.1000 | -1.1042 |
| 13:00 missing, rule | 12:55 at 10 minutes | 38.1917 | -1.0125 |
| 13:00 missing, average of 11 values (wrong) | None | 36.8682 | -2.3360 |

The label error is the largest, because it moves the jump at the end of the hour into another hour. The difference is exactly $(30.10-64.90)/12=-2.90$ dollars.

**Step 4. Work out the pull budget.** PJM, $L=14{,}098$, $r_{max}=50{,}000$.

| Pull | $R$ | $C$ | Non-member, 6/min | Member, 600/min |
|---|---:|---:|---:|---:|
| One bus, 1 day, 5-minute | 288 | 1 | 0.17 min | 0.1 s |
| All buses, 1 day, hourly | 338,352 | 7 | 1.17 min | 0.7 s |
| All buses, 1 day, 5-minute | 4,060,224 | 82 | 13.67 min | 8.2 s |
| Fall-back day, 5-minute | 4,229,400 | 85 | 14.17 min | 8.5 s |
| All buses, 1 year, hourly | 123,498,480 | 2,470 | 6.86 hours | 4.12 min |
| 31 days in the archive, 5-minute | 125,866,944 | 2,518 | 6.99 hours | 4.20 min |

In the third row the unrounded figure is $4{,}060{,}224/300{,}000=13.53$ minutes. Pages are whole numbers, so it becomes 13.67 minutes.

The last row is the cost of the archive rule. For 5-minute data older than 186 days you cannot filter by pnode. Even for one pnode over 31 days, you pull the whole date range and filter on your side. The type filter does not help here, because this feed does not accept it. Outside the archive, the same pnode over 31 days is 8,928 rows, a single call.

In MISO the same jobs are a file count. The daily DA files from 2023-01-01 to 2026-10-31 number 1,400. At 1.2 MB a file that is about 1.68 GB. The expected row count is also a check. In the 2026-11-01 file, 2,628 nodes and 3 values give 7,884 `Value` rows, and the 404,712 rows of that day's `Rolling` call, divided by 154 intervals, come to exactly 2,628. On 2026-12-28 the same check gave 239,400 / 90 = 2,660, the new node count.

**Step 5. Version filter.** In an illustrative PJM hour, 12 intervals are 40.00 dollars. One interval was first written as 100.00, then corrected to 40.00. Without the `row_is_current` filter, 13 rows come back.

| Method | Calculation | Result |
|---|---|---:|
| Right, `row_is_current=true` | Average of 12 rows | 40.00 |
| Wrong, average of all rows | $580/13$ | 44.62 |
| Wrong, total divided by 12 | $580/12$ | 48.33 |

A row count check catches this error. If you see more than 12 rows in an hour, stop.

**Step 6. Find the date limits.** The date is 2026-11-01.

| Question | Calculation | Result |
|---|---|---|
| Newest MISO offer file | 2026-11-01 minus 90 days | 2026-08-03. In the live test `20260803_da_co.zip` returned 200 and `20260804_da_co.zip` returned 404 |
| Newest PJM offer | 2026-11-01 minus four months | About 2026-07-01. The source gives no exact day rule |
| PJM hourly archive limit | 2026-11-01 minus 731 days | About 2024-10-31 |
| PJM 5-minute archive limit | 2026-11-01 minus 186 days | About 2026-04-29 |

The archive limits are approximate, because the text does not say at what hour the threshold applies. A query that crosses the limit returns an error, so split the query on either side of it. Repeated on 2026-12-28, the MISO rule held: `20260929_da_co.zip` returned 200 and `20260930_da_co.zip` 404.
:::

## Where to find it in the data

::: veri
| What you want | PJM Data Miner | MISO |
|---|---|---|
| DA LMP | `da_hrl_lmps`: `total_lmp_da`, `system_energy_price_da`, `congestion_price_da`, `marginal_loss_price_da` | `YYYYMMDD_da_expost_lmp.csv`: `Node`, `Type`, `Value`, `HE 1`-`HE 24` |
| RT live, 5-minute | `rt_unverified_fivemin_lmps` | `GetRealTimeFiveMinExPost/Current`, `INTERVAL` |
| RT verified | `rt_fivemin_hrl_lmps`, `rt_hrl_lmps`, `_rt` fields | `YYYYMMDD_5MIN_LMP.zip` (weekly), `YYYYMMDD_rt_lmp_final.csv` |
| RT settlement check | `rt_fivemin_mnt_lmps`, `rt_da_monthly_lmps` | Correction packages, Market Reports page |
| Node and hub definitions | `pnode`, `agg_definitions` (`bus_pnode_factor`) | `aggregated-pnode?date=`, `Dead_Node_Report_YYYYMMDD.xls` |
| Constraints | `da_marginal_value`, `rt_marginal_value`, `da_transconstraints` | `_da_bc.xls`, `_rt_bc.xls`, `YYYY_da_bc_HIST.csv`, `/api/BindingConstraints/RealTime` |
| Load and forecast | `hrl_load_metered`, `load_frcstd_7_day`, `very_short_load_frcst` | `_df_al.xls`, `_rf_al.xls`, `/api/RealTimeTotalLoad` |
| Fuel mix | `gen_by_fuel` | `/api/FuelMix`, `_sr_gfm.xlsx`, `_rt_mf.xlsx` |
| Offers | `energy_market_offers`: `unit_code`, 10 MW-price pairs, `no_load_cost`, `cold_start_cost` | `_da_co.zip`: `Unit Code`, 10 price-MW pairs, cleared MW |
| Virtual bids | `hrl_da_incs_decs`, `day_inc_dec_utc` | `_bids_cb.zip`: `Market Participant Code`, `MW`, `LMP`, types F, P, D, I |
| Uplift | `gen_specific_uplift_credit`: `generator`, `pnode_id` | `_Total_Uplift_by_Resource.xlsx` |

PJM field names come from the API Guide and the gridstatus code. The PJM API was not run here with a key, and no live rows were seen. The MISO files were opened and read on 2026-11-01 and again on 2026-12-28.
:::

::: dikkat
**The date in a file name does not mean the same thing everywhere.** `20261030_da_expost_lmp.csv` is market day 10/30. `20261030_da_bc.xls` holds market day 10/31, and `20261030_rt_pbc.csv` holds market day 10/29. In load, fuel and constraint files the name is the publication date. Read the date from inside the file.

**The MISO prelim file disappears.** On 2026-12-28 only five `rt_lmp_prelim` files were there, 12/23 to 12/27. The 12/22 prelim file was gone once the final arrived. If you plan to measure revisions, save daily. Differences can also show up between a report and the API: MISO treats reports as one-time snapshots and defines the API value as "correct".

**PJM may answer an old query with an old result.** According to gridstatus, Data Miner can answer a query it has already seen with the result set from that earlier time. The problem was seen after the September 2026 model update. That is why the client uses an explicit `startRow` and checks `totalRows` on every page. If `totalRows` changes between pages, restart the pull. This information is secondary.

**Filtering by EPT.** According to gridstatus, Data Miner reads an EPT value in the repeated hour as standard time. A request for 1:00 EDT returned the 1:00 EST hour. Filter by UTC.

**Retired nodes.** If you inner-join against the active node list, a retired node's entire history drops out. With this bug gridstatus returned 11,681 nodes in an hour instead of 13,018. Join with a date window.

**The hourly MISO file does not give generator revenue.** Load settles on the hourly price, generators on the 5-minute price. Build generator revenue from `_5MIN_LMP.zip`.

**`.xls` and header rows.** Some MISO reports are old binary `.xls` files and carry lines of title text before the header. Some of the readers' guides date from 2013-2018.
:::

::: dikkat
**Recent and expected changes, as of 2026-12-28.**

- **PJM, 2026-12-01.** Regulation Redesign Phase 2 took effect. RegUp and RegDn are separate products. Data Miner 26.12, in production since the same day, added four new feeds and removed the combined labels from the ancillary service LMP feeds. Code that reads the old names breaks. Release 25.09 already renamed the `reg_prices` columns. Release 26.12.1 (2026-12-21) added hourly net load and its forecast.
- **MISO report plan, uncertain.** MISO paused its plan to remove price and load reports, but the FAQ still says "will eventually discontinue". Neither text is dated. A pipeline built only on `docs.misoenergy.org` could lose its source one day.
- **gridstatus 0.37.0 (2026-10-23).** The PyPI release cannot connect to MISO's keyed gateway, because its certificate bundle is out of date. The fix is only on the `main` branch. For PJM it needs `PJM_API_KEY`. The code contains an embedded key taken from PJM's site; do not use it.
- **Unversioned change.** On 2025-11-19 PJM reloaded `day_gen_capacity` data back to 2012, and this feed has no `version_nbr`. So history can change without leaving a version trail. Store each file you pull with its pull date, `Last-Modified` and, where present, `version_nbr`.
:::
