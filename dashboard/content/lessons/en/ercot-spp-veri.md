---
id: ercot-spp-veri
track: veriye-dokunma
title: "Getting data from ERCOT and SPP"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "16 TAC §25.506, Publication of Resource and Load Information, Cornell LII kopyası, değişiklik yürürlüğü 2025-05-28"
    url: "https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506"
    section: "(a), (b), (c), (c)(1), (c)(2), (c)(5), (d)(3)"
  - title: "Federal Power Act, 16 USC §824"
    url: "https://www.law.cornell.edu/uscode/text/16/824"
    section: "(b)(1), (c)"
  - title: "Congressional Research Service, R47862, Electricity Transmission: What Is the Role of the Federal Government?, 2023-12-04"
    url: "https://www.congress.gov/crs_external_products/R/PDF/R47862/R47862.4.pdf"
    section: "PDF s. 5, ERCOT ve FERC yetkisi"
  - title: "ERCOT Public API, Known Limitations"
    url: "https://developer.ercot.com/applications/pubapi/known-limits/"
    section: "Geographic Rate Limiting, 30 istek ve 1,000 dosya sınırı"
  - title: "ERCOT Public API, Using the API"
    url: "https://developer.ercot.com/applications/pubapi/user-guide/using-api/"
    section: "Başlıklar, `archiveDuration`, `misDisplayDuration`"
  - title: "ERCOT Public API, Registration and Authentication"
    url: "https://developer.ercot.com/applications/pubapi/user-guide/registration-and-authentication"
    section: "Token akışı, bir saatlik ömür"
  - title: "ERCOT Public API, Release Notes"
    url: "https://developer.ercot.com/applications/pubapi/relnotes/"
    section: "2024-R11, 2025-R4, 2025-R11"
  - title: "ERCOT Public API, Deprecation Notices"
    url: "https://developer.ercot.com/applications/pubapi/deprecation-notices/"
    section: "RTC+B ile emekli edilen uç noktalar"
  - title: "ERCOT OpenAPI spec, commit b19bdb8, 2026-12-04"
    url: "https://github.com/ercot/api-specs/blob/main/pubapi/pubapi-apim-api.json"
    section: "250 yol. `/np6-905-cd/spp_node_zone_hub`, `/np6-322-cd/sced_system_lambda`, `/np3-965-er/60_sced_smne_gen_res`, `/np3-991-ex/60_cop_all_updates`, `/archive/{emilId}/download`"
  - title: "ERCOT EMIL, NP6-905-CD ürün kartı"
    url: "https://www.ercot.com/mp/data-products/data-product-details?id=NP6-905-CD"
    section: "Ürün kartı alanları, Display Duration. Kartın 2026-10-22 tarihli kopyası 2026-11-01'de okundu, sayfa 2026-12-28'de bu ağa 403 verdi"
  - title: "ERCOT EWS, LMP ve SPP mesajları"
    url: "https://developer.ercot.com/applications/ews/Market%20Information%20Messages/Market%20LMPs%2C%20SPPs%2C%20Price%20Corrected%20LMPs%20and%20Price%20Corrected%20SPPs/"
    section: "`LMPsPC`, `SPPsPC`, `value1` ve `value2`"
  - title: "ERCOT EWS Document Revisions"
    url: "https://developer.ercot.com/applications/ews/Document%20Revisions/"
    section: "2026-R7, 2026-07-30 ve NPRR1188, 2027-01-28"
  - title: "ERCOT api-specs issue 146, satır deposu boşlukları"
    url: "https://github.com/ercot/api-specs/issues/146"
    section: "2026-10-15 kapanış yorumu"
  - title: "ERCOT api-specs issue 121, ESR 4 saniyelik veri"
    url: "https://github.com/ercot/api-specs/issues/121"
    section: "RTC+B sonrası batarya şarjı"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "Review of Real-Time Market Outcomes, ORDC adder'ının Aralık 2025'te bitişi"
  - title: "SPP Markets Public Data Guide and Samples v36, 2026-09-17"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "Rapor listesi, FTP yolları, örnek dosyalar"
  - title: "SPP Public Data Access v3, Temmuz 2023"
    url: "https://www.spp.org/Documents/28853/SPP%20Public%20Data%20Access%2020230707.pdf"
    section: "Programatik erişim FTP ile"
  - title: "SPP System Interfaces Stakeholder Reference Guide, Temmuz 2026"
    url: "https://www.spp.org/media/2598/spp-system-interfaces-stakeholder-reference-guide.pdf"
    section: "Public Reports, destek dışı erişim cümlesi"
  - title: "SPP Settlements Public Data Guide v2.11"
    url: "https://www.spp.org/Documents/73981/Settlements_Public_Data_Guide_v2.11_20250602.pdf"
    section: "Public settlement raporları, API yok cümlesi, FTP girişi"
  - title: "SPP Terms & Conditions"
    url: "https://www.spp.org/terms-conditions/"
    section: "Ticari kullanım için yazılı izin"
  - title: "ERCOT Nodal Protocols, Section 4, 2026-12-01"
    url: "https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx"
    section: "§4.5.2(6), s. 4-93: day-ahead fiyatın kesinleşmesi. Başka bir ağdan 2026-12-28'de okundu"
  - title: "ERCOT Nodal Protocols, Section 6, 2026-12-01"
    url: "https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx"
    section: "§6.3(7): real-time fiyatın kesinleşmesi. Başka bir ağdan 2026-12-28'de okundu"
  - title: "SPP Integrated Marketplace Protocols 121, 2026-11-03"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "3.1.1, 4.3.1, 4.3.2, 4.5.3.1, 4.5.4.1, 4.5.11, 7.2.1.1"
  - title: "SPP MMU Quarterly State of the Market, Summer 2026"
    url: "https://www.spp.org/Documents/78052/SPP%20MMU%20QSOM%20Summer%202026.pdf"
    section: "East ve West yük ve fiyatları"
  - title: "SPP RTO Expansion sayfası"
    url: "https://www.spp.org/western-services/rto-expansion/"
    section: "RTO West, 2026-04-01"
  - title: "gridstatus, ercot.py ve spp.py, istemci kodu, ikincil kaynak"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot.py"
    section: "Yaz saati notları, tekrar yayımlanan belgeler, `SPPOriginal` ve `SPPCorrected`"
  - title: "gridstatus CHANGELOG, ikincil kaynak"
    url: "https://github.com/gridstatus/gridstatus/blob/main/CHANGELOG.md"
    section: "2026-08-27 `Capped*` sütunları, 2026-09-01 düzeltme dosyaları"
  - title: "usgrid, bu deponun istemcisi, canlı test 2026-11-02"
    url: "https://github.com/Egecan33/USA_Energy_Market/blob/main/docs/usgrid.md"
    section: "Live test: `spp-da-lmp`, `ercot-spp`"
quiz:
  - q: "`Hub_Definitions.csv` gives 48 nodes for WAUW.NTWK. The raw weights sum to 142.773, and the weights times LMP sum to 3,372.4136. What is the hub price in dollars/MWh?"
    choices: ["3,372.4136", "23.6208", "70.2586"]
    answer: 1
    why: "Protocols 4.5.4.1 requires the weights to sum to 1.0, but the raw weights in the file sum to 142.773. Normalize first: 3,372.4136 / 142.773 = 23.6208. The first choice skips the division. The third divides the sum of products by the node count, when the denominator is the sum of weights. The published value is also 23.6208."
  - q: "You pulled `np6-905-cd` rows for HB_NORTH on 2026-11-01 and got 96 rows. What do you conclude?"
    choices: ["The data is complete, because a day has 96 quarter hours", "Four rows are missing, because that day is 25 hours long and 100 quarter hours are expected", "There are four extra rows, because that day is 23 hours long"]
    answer: 1
    why: "The day the clocks fall back lasts 25 hours in Central time. N = 60 × 25 / 15 = 100 intervals. For a single point you expect 100 rows. Most likely the repeated hour was dropped in a join step, or its two copies overwrote each other under one key. That is why `DSTFlag` or `RepeatedHourFlag` is part of the key."
  - q: "Today is 2026-11-01. What is the newest operating day you can see in ERCOT's resource-level Settlement Metered Net Energy data?"
    choices: ["2026-10-30", "2026-10-02", "2026-09-02"]
    answer: 2
    why: "§25.506(c) releases resource-level data after 60 calendar days. 2026-11-01 minus 60 days is 2026-09-02. The D+2 postings are aggregate only and carry no resource names. So the named data is good for building behavior models, not for seeing tomorrow's generation."
  - q: "The gas index is 3.00 dollars/MMBtu. In one ERCOT interval the clearing price was 220 dollars/MWh. Which offers does §25.506(c)(2) release in the D+7 posting?"
    choices: ["Only offers at 220 dollars/MWh and above", "Offers at 150 dollars/MWh and above", "Every offer in that interval"]
    answer: 1
    why: "The threshold is 50 × 3.00 = 150 dollars/MWh. The clearing price is above the threshold, so the trigger fires. The release cutoff is the threshold, not the clearing price, so offers at 150 and above are released. Had the clearing price been 140, there would be no D+7 posting at all."
  - q: "The ERCOT API returned HTTP 200 and `totalRecords: 0` for a window. MIS shows a file for the same day. What is the right step?"
    choices: ["Skip it, since nothing was published that day", "Compare the row count with the archive file and fill the missing window from the archive", "Assume you got a 429 and wait a minute"]
    answer: 1
    why: "Between June and August 2026 three row stores stopped. The API returned 200 with zero records while MIS kept publishing (issue 146). A 200 only says the request succeeded, not that the data is complete. A 429 is a separate case and means the rate limit. Compute the expected row count and close the gap from the archive."
---

ERCOT and SPP are two of the centrally run US electricity markets. They publish data in very different ways. ERCOT (Electric Reliability Council of Texas, the operator of the Texas grid) is API first: one report catalog, fixed report IDs and a free keyed REST API. It releases resource names, offer curves and meter data by name after 60 days. SPP (Southwest Power Pool, a FERC-jurisdictional RTO, or Regional Transmission Organization) is file first: anonymous CSV, FTP and no documented public REST API. It releases offers masked after 90 days and publishes no resource-level output. This lesson shows how to pull data from both systems, work out which data you will have on which day, and check the numbers you pull. Status as of 2026-12-28.

::: dikkat
**What was tested and what was not.** This lesson was written and checked on a network outside the US. On 2026-12-28 the ERCOT data hosts (`www`, `api`, `data`) returned 403 there, and `portal.spp.org`, `pubftp.spp.org` and `transoutage.spp.org` did not connect. ERCOT gives the reason itself: "Currently, regions outside the United States of America are restricted." No such statement was found for SPP. The numbers here come from the official documents, from ERCOT's published API spec and from SPP's sample files. One live test exists: on 2026-11-02 this repository's client ran on a US network and pulled operating day 2026-11-01. SPP day-ahead returned 40,500 rows (1,620 locations × 25 hours), and every row met the sum in formula 4. ERCOT DAM returned 28,250 rows (1,130 points × 25 hours). The ERCOT Nodal Protocols do not open on that network. Only the two price finality rules were read, from another network on 2026-12-28, so the ERCOT price equation is not given here as a rule. No method of getting around the block was used.
:::

## How it works

### ERCOT: one catalog, several doors

Everything starts at EMIL (ERCOT Market Information List). EMIL lists the products that the Protocols and other binding documents require. Each product has an EMIL ID (`np6-905-cd`) and a numeric Report Type ID. The product card gives the posting frequency, the first run date, the rule it rests on, the channel, the file type and the Display Duration. You reach the products through three doors.

| Door | Address | Access | Format |
|---|---|---|---|
| Public MIS (Market Information System) | `www.ercot.com/misapp/GetReports.do?reportTypeId=<id>` | No account, US IP required | Zip holding CSV or XML |
| Public API | `api.ercot.com/api/public-reports` | Free account, key and token, US IP | JSON rows, plus the same zip files |
| Data Access Portal | `data.ercot.com` | Web front end of the API, US IP | Product pages |

The documentation lives at `developer.ercot.com`, and that host did open from outside the US. The collector itself has to run from a US address.

On MIS the programmatic path has two steps. First get the document list with `IceDocListJsonWS?reportTypeId=<id>`, then download with `mirDownload?doclookupId=<docId>`.

On the API every call needs two headers: `Ocp-Apim-Subscription-Key` and `Authorization: Bearer <id token>`. You get the key by opening an account in API Explorer and subscribing to the "Public API" product. You get the token by POSTing your username and password to `ercotb2c.b2clogin.com`. The token lives for one hour and is not refreshed. When it expires, you POST again.

The call format is `/{emilId}/{artifact}`. `/{emilId}` lists that product's artifacts, `/archive/{emilId}` lists past files, and `/` lists every product. Bulk download is a POST to `/archive/{emilId}/download` with a `{"docIds":[...]}` body. `/bundle/{emilId}/download` takes the same body and returns a bundle. A row pull looks like this; the parameter names are from the spec, and the point name is an example:

`GET /np6-905-cd/spp_node_zone_hub?deliveryDateFrom=2026-10-30&deliveryDateTo=2026-10-30&settlementPoint=HB_NORTH&size=100000`

Member-only channels are separate. EWS is a SOAP service that requires a digital certificate and is not public. Its message pages are public, though, and they help with field definitions. On the Python side the broadest client is `gridstatus` (0.37.0, still the latest release on 2026-12-28). It switches to the archive for dates older than 90 days, and its code notes that this cutoff can vary by product.

| Process | Report | Frequency |
|---|---|---|
| Day-Ahead Market (DAM) | `NP4-190-CD` DAM Settlement Point Prices | Every DAM run |
| SCED (Security-Constrained Economic Dispatch) | `NP6-788-CD` LMP, `NP6-322-CD` system lambda | Every SCED, normally 5 minutes |
| 15-minute settlement interval | `NP6-905-CD` Settlement Point Prices | 15 minutes, "generated from SCED LMPs" |
| QSE COP submissions | `NP3-991-EX` | Daily, 60-day lag |

A QSE (Qualified Scheduling Entity) is the scheduling party that transacts with ERCOT. A COP (Current Operating Plan) is the operating plan a QSE submits for its resources.

### SPP: a file tree

SPP's main system is the Portal: `portal.spp.org`. Guide version 36 (2026-09-17) counts 63 reports and 21 charts in its production list. No account is needed. The programmatic path, in SPP's own words, is FTP: "Programmatic (API) access to public data is via FTP". The address is `ftp://pubftp.spp.org` and the user is `anonymous`. The password depends on the document: the Data Guide says to leave it blank, while the Settlements guide says blank in a web browser and an email address for programmatic access. If you must give an address, use a role address, not a personal one. The July 2026 interface guide calls the same channel "UI, sFTP" while its text says "FTP". Test on the host which one is accepted.

The Portal has a `file-browser-api` path, and `gridstatus` uses it. This path is undocumented. SPP describes access outside the official interface as "neither supported nor encouraged". For settlement reports it also says "there are no API methods".

| Time, CPT | Step | Public output |
|---|---|---|
| D-1, by 09:30 | Day-Ahead offers close | None. Offers masked at D+90 |
| D-1, by 13:00 | Dispatch solution, then the pricing solution | `DA-LMP-SL`, `DA-LMP-B`, `DA-MCP`, `DA-MC` |
| D-1, by 13:45 | Day-Ahead RUC starts (RUC, Reliability Unit Commitment) | `Headroom-Floorroom` |
| Every 5 minutes | RTBM SCED (RTBM, Real-Time Balancing Market) | `RTBM-LMP-SL`, `RTBM-LMP-B`, `RTBM-MCP`. About 5 minutes before the interval ends |
| After D | Daily rollups | `RTBM-LMP-DAILY-*`, `FUEL-ON-MARGIN`, `RTBM-MC` |
| D+90 | Masked offers | `DA-ENERGY-OFFERS`, `RTBM-ENERGY-OFFERS` |

CPT stands for Central Prevailing Time. SPP's SCED produces two solutions. The MW quantities come from the dispatch solution and the prices from the pricing solution. So do not read MW and price as two sides of one optimization.

### Why there are two data regimes

The Federal Power Act covers transmission and wholesale sales in interstate commerce, and it leaves out facilities used only for transmission inside one state (§824(b)(1)). ERCOT runs its own grid, not synchronized with its neighbors, so its sales and transmission stay outside much of FERC's authority (Congressional Research Service, R47862). The upshot is clear: ERCOT's duty to publish comes from a Texas rule, while SPP's sits inside its FERC tariff. A FERC-wide data reform does not reach ERCOT on its own.

| Topic | ERCOT | SPP |
|---|---|---|
| Who sets the data rule | PUCT (Public Utility Commission of Texas) | FERC, through the SPP Tariff |
| Document | 16 TAC §25.506, Nodal Protocols | Tariff Attachment AE, Marketplace Protocols |
| How it changes | PUCT rule, NPRR (Nodal Protocol Revision Request), ERCOT governance | FERC filing, Revision Request |
| Offers | Aggregate D+2, named D+60 | Masked D+90 |
| Resource-level meter data | D+60, 15 minutes | Not published |
| Resource-level plan | COP, D+60, status and limits | Not published |
| Late price correction | Prices are final on the 2nd business day, day-ahead at 10:00 and real-time at 16:00 (Protocols §4.5.2(6), §6.3(7)). After that only the ERCOT Board can change them, if the market was notified within 30 days. Corrections come as separate products | FERC approval after 5 business days |

Before delivery the public sees only aggregate data. At ERCOT these are the `NP3-763-CD` Short-Term System Adequacy Report and the `NP3-233-CD` Hourly Resource Outage Capacity reports. No ERCOT or SPP report read for this lesson gives a unit-level generation schedule before delivery.

ERCOT's COP file carries status and limits, not a schedule. In the spec of 2026-12-04 the `NP3-991-EX` fields are QSE, resource, date, hour, status, HSL, LSL, emergency limits, ancillary service fields and, for storage, minimum, maximum and hour-beginning planned state of charge (SOC). There is no MW schedule field. HSL (High Sustained Limit) and LSL (Low Sustained Limit) are the resource's upper and lower operating limits.

Aggregate data carries no names, even at D+2. The resource-level meter data is the Settlement Metered Net Energy (SMNE) file, which comes in 15-minute intervals inside `NP3-965-ER`. The closest derivation to an MW schedule is DAM Awarded Quantity (`NP3-966-ER`) plus SCED output (`NP3-965-ER`). That also arrives after 60 days.

### Historical breaks

A multi-year pipeline sees schema breaks on these dates.

| Date | Event | Effect on the data |
|---|---|---|
| 2025-05-28 | §25.506(d) amendment takes effect | Resource-level forced outage and derate (capacity reduction) data |
| 2025-12-05 | ERCOT RTC+B goes live (Real-Time Co-optimization Plus Batteries) | 28 products added to the API, 5 products historical only. The ORDC (Operating Reserve Demand Curve) adder ended. Storage is a single `ESR` (Energy Storage Resource) row in the new files. Battery charging moved out of demand |
| 2026-04-01 | SPP RTO West goes live, WEIS (Western Energy Imbalance Service) ends | `BAA` values `SPP` and `SWPW`. Two separate energy prices, East and West |
| 2026-07-30 | EWS 2026-R7 | The `RTORPA` columns were dropped from the correction report, and `RepeatedHourFlag` replaced `DSTFlag` in the `SOGLMPsPC` message. The client changelog reports the same rename in the bus LMP correction report from 2026-09-01 |
| 2026-08-28 | NPRR1290 and NPRR1323 | In SCED system lambda (`NP6-322-CD`), bus LMP (`NP6-787-CD`) and SCED reserve prices (`NP6-332-CD`) the price column became `Capped*`, and an uncapped value was added. The field names are in the 2026-12-04 spec. The date is ERCOT's effective date ([NPRR1290 Phase 2](https://www.ercot.com/mktrules/issues/NPRR1290), [NPRR1323](https://www.ercot.com/mktrules/issues/NPRR1323)); the client changelog says 2026-08-27. That the two differ only above the Value of Lost Load comes from the changelog. Settlement point price reports kept their names |
| 2027-01-28, planned | NPRR1188 | `EnergyBidCurve` replaces `RTMEnergyBid` |
| 2027-10, target | SPP Markets+ | Separate Western market, no public data yet |

## Calculation

This lesson's calculation does not produce a price. It turns four questions into numbers: when does the data arrive, how many rows should arrive, how many requests does it take, and is the number you got right.

### 1. Release date and retention window

::: formul
$$t_{pub}(D) = D + L$$

$$t_{now} - t_{pub} \le R$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $D$ | Operating Day | date | §25.506, SPP Data Guide |
| $L$ | Release lag | days | Table below |
| $t_{pub}$ | Release date | date | Derived |
| $t_{now}$ | Today. If the second inequality holds, the file is still on MIS | date | Derived |
| $R$ | Display Duration | days | EMIL product card |

| Lag $L$ | ERCOT, §25.506 | SPP |
|---|---|---|
| 0 | LMPs and prices, per run | RTBM LMP, before the interval ends |
| 2 | Aggregate offer curves, output, actual load, cleared offers (`NP3-906-EX`, `NP3-907-EX`, `NP3-908-ER`, `NP3-909-ER`, `NP3-910-ER`, `NP3-911-ER`) | None |
| 3 | Highest-priced offer selected per interval, with entity name (`NP3-914-EX`, `NP3-915-EX`, `NP3-916-EX`, `NP3-257-EX`). Also `NP1-346-ER` | None |
| 7 | Offers above the threshold (`NP3-987-EX`), with entity name | None |
| 60 | Offer curves, resource output, dynamic schedules, State Estimator flows, named (`NP3-965-ER`, `NP3-966-ER`, `NP3-991-EX`) | None |
| 90 | None | Offers, masked |

All four lags are calendar days in the rule: D+2 in (b), D+3 in (c)(1), D+7 in (c)(2) and D+60 in (c). D+7 counts from the day the offer was for. The §25.506 reports were matched by name and timing. ERCOT's own mapping document was not found.

§25.506(d) runs on its own clock. No later than the third business day after a forced outage or derate ends, ERCOT posts the resource name, seasonal rating, available MW during the outage, effective MW reduction, start, anticipated and actual end, and reason. In practice `NP1-346-ER` also shows an ongoing outage at D+3 for each day. This cadence comes from client code; ERCOT's page could not be opened.

| EMIL product | MIS Display Duration $R$ |
|---|---|
| `np6-788-cd` | 5 days |
| `np6-905-cd` | 7 days |
| `np4-190-cd` | 31 days |
| 60-day disclosure products | 1,462 days |

These four values come from product cards read on 2026-11-01. The same number is the `misDisplayDuration` field in the API's product list, so read it there. In ERCOT's API guide the sample product (`NP3-233-CD`) shows `misDisplayDuration: 31` and `archiveDuration: 2555` days. The release notes say "at least seven years".

SPP has one more release clock. Statements (settlement statements) are private, but their timing shows how long a price can still change.

| Event | Day | Rule, Protocols 121 |
|---|---|---|
| Meter data deadline, noon | 4, 48, 110. If day 4 is a Saturday or Sunday, the Friday before | 4.5.11 |
| Statements S7, S53, S120 | 7, 53, 120 or the next business day | 4.5.11 |
| Resettlement limit | 330. Tariff ceiling 365 | 4.5.11 |
| FERC approval for a late price correction | Notice after 17:00 on the fifth business day | 7.2.1.1 |

These rows were read in Protocols 121 (2026-11-03), the version in force on 2026-12-28.

### 2. Expected row count

::: formul
$$N(d) = \frac{60 \times H(d)}{\Delta t}$$

$$E(d) = N(d) \times S$$

$$\text{Missing}(d) = E(d) - \text{totalRecords}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $H(d)$ | Hours in the local day: 23, 24 or 25 | hours | Central time. SPP Data Guide, ERCOT `DSTFlag` |
| $\Delta t$ | Interval length | minutes | ERCOT 15, SPP RTBM 5, day-ahead 60 |
| $N(d)$ | Intervals in the day | count | Derived |
| $S$ | Number of price points you pull | count | `NP4-160-SG`, `SL_to_Pnode_to_Zone_with_Area.csv` |
| $E(d)$ | Expected rows | count | Derived |
| `totalRecords` | Rows the API reports | count | ERCOT response, `_meta` block |

### 3. API request budget

::: formul
$$C_{indir} = \left\lceil \frac{F}{1000} \right\rceil$$

$$C_{liste} = \left\lceil \frac{F}{n} \right\rceil$$

$$T_{min} = \left\lceil \frac{C_{indir} + C_{liste}}{30} \right\rceil$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $F$ | Archive files to pull | count | Runs per year |
| 1000 | File limit per download | files | Known Limitations |
| $n$ | Records per listing page | records | Assumption, `size` parameter |
| 30 | Request limit per minute. Exceeding it returns `429` | requests/minute | Known Limitations |
| $T_{min}$ | Shortest time the request limit forces. Excludes download time | minutes | Derived |

$C_{indir}$ is the number of download requests and $C_{liste}$ the number of listing requests. SPP has no equivalent. Its guide gives no rate limit, and this could not be tested. At SPP the budget is set by disk space.

### 4. Checking an SPP price

This check cannot be built for ERCOT. The ERCOT price reports in the API spec have no component columns, and the price equation in the Protocols was not read for this lesson. SPP gives the components on every row, so you can build two identities.

::: formul
$$LMP_i = MEC_b + MLC_i + MCC_i$$

$$MLC_i = -MLSF_i \times MEC_b$$

$$MCC_i = -\sum_k Sens_{ik} \times SP_k$$

$$P_{hub} = \sum_k W_k \, LMP_k = \frac{\sum_k w_k \, LMP_k}{\sum_k w_k}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $LMP_i$ | Price at PNode $i$ (Locational Marginal Price) | \$/MWh | Protocols 4.5.3.1 |
| $MEC_b$ | Marginal Energy Component for BAA $b$. The LMP at the reference bus | \$/MWh | 4.5.3.1 |
| $MLC_i$ | Marginal Loss Component | \$/MWh | 4.5.3.1 |
| $MCC_i$ | Marginal Congestion Component | \$/MWh | 4.5.3.1 |
| $MLSF_i$ | Loss sensitivity, $\partial Loss / \partial P_i$ | MW/MW | 4.5.3.1 |
| $Sens_{ik}$ | Sensitivity of the flow on constraint $k$ to $P_i$ | MW/MW | 4.5.3.1 |
| $SP_k$ | Shadow price of constraint $k$ | \$/MWh | 4.5.3.1 |
| $W_k$ | Fixed hub weight; the weights sum to 1.0 | ratio | 4.5.4.1 |
| $w_k$ | Raw weight in `Hub_Definitions.csv` | ratio | Data Guide v36 |

BAA stands for Balancing Authority Area. A PNode is a priced node. A Settlement Location is a settlement point. Protocols 4.5.4.1 requires the weights to sum to 1.0, but the raw weights in the file do not. That is why the normalization step is needed.

### 5. The D+7 trigger

::: formul
$$T = 50 \times G$$

$$P_{takas} > T \;\Rightarrow\; p_{teklif} \ge T$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $G$ | Gas price index | \$/MMBtu | §25.506(c)(2) |
| $T$ | Trigger value | \$/MWh | §25.506(c)(2) |
| $P_{takas}$ | Clearing price. If it exceeds $T$, the trigger fires | \$/MWh | §25.506(c)(2) |
| $p_{teklif}$ | Price of an offer released at D+7 | \$/MWh | §25.506(c)(2) |

### 6. Corrected series

ERCOT gives the original and corrected values side by side. Your series is updated with the correction.

::: formul
$$P^{*}_{s,t} = \begin{cases} P^{c}_{s,t} & \text{if corrected, latest PriceCorrectionTime} \\ P^{o}_{s,t} & \text{otherwise} \end{cases}$$

$$\Delta \bar{P} = \frac{P^{c} - P^{o}}{N(d)}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $s, t$ | Settlement Point and interval | ID | `NP6-905-CD` |
| $P^{o}$ | `SPPOriginal`, `value1` in EWS | \$/MWh | `NP4-197-M`, EWS `SPPsPC` |
| $P^{c}$ | `SPPCorrected`, `value2` in EWS | \$/MWh | Same |
| $P^{*}$ | The value to use: the latest correction if there is one, otherwise the original | \$/MWh | Derived |
| $\Delta \bar{P}$ | Effect of a single correction on the simple daily average | \$/MWh | Derived |

This formula cannot be applied at SPP. Corrected prices are described as "flagged by SPP", and the result is delivered in the usual downloadable file format. But no version column was found in the files. It could not be seen whether a corrected file overwrites the old one on FTP or gets a new name. So download recent days again and compare checksums. `ESTIMATED_PRICES_YYYYMM.csv` lists the intervals with estimated prices.

## Example

::: ornek
**What kind of numbers these are.** The prices in parts A and B come from sample files SPP published. The files dated 2026-01-30 have `SWPW` rows, yet RTO West started on 2026-04-01. So these files come from a test environment: they show the format, not market history. Parts C and D use the real calendar rules. The prices and assumptions in parts E, F and G are illustrative. Every calculation was run in Python.

**A. Check one PNode row.** Sample file, day-ahead, hour ending 01:00, 2026-01-30, node `CSWS112_WGORLD1`.

| Step | Calculation | Result |
|---|---|---:|
| 1. Sum of components | 26.9317 + 0.2877 + 22.5090 | **49.7284** \$/MWh |
| 2. Difference from the published LMP | 49.7284 - 49.7284 | 0.0000 |
| 3. Implied loss factor | -0.2877 / 26.9317 | -0.01068 |

What the third row means: here 1 MW of injection lowers losses by about 0.011 MW. The same test on all 215,928 bus rows in the file gave no difference at four decimals. In that hour MEC is 26.9317 or 26.9318 in the East and 23.4504 or 23.4505 in the West. The gap between the two areas is \$3.4813.

**B. Rebuild the hub price.** Same hour, `DA-LMP-B` and `Hub_Definitions.csv`. Difference = recomputed minus published.

| Hub | BAA | Nodes | $\sum w$ | $\sum w \times LMP$ | Recomputed | Published | Difference |
|---|---|---:|---:|---:|---:|---:|---:|
| SPPSOUTH_HUB | SPP | 460 | 460.000 | 15,191.1545 | 33.0242 | 33.0242 | 0.0000 |
| SPPNORTH_HUB | SPP | 449 | 449.000 | 10,935.7691 | 24.3558 | 24.3558 | 0.0000 |
| WRHUB24 | SPP | 44 | 100.000 | 2,261.8192 | 22.6182 | 22.6182 | 0.0000 |
| WAUW.NTWK | SWPW | 48 | 142.773 | 3,372.4136 | 23.6208 | 23.6208 | 0.0000 |
| KCPL_GMOC_HUB | SPP | 523 | 6,979.686 | 169,782.514 | 24.3252 | 24.3261 | -0.0009 |
| WAUE.NTWK | SPP | 654 | 805.565 | 20,396.3324 | 25.3193 | 25.3317 | -0.0124 |

Four hubs match exactly. The last two are slightly off, and WAUE.NTWK has the largest gap at 0.049 percent. Whether the cause is hourly weight changes or a definition file that differs from the one used in pricing could not be established. Do not treat the gap as an error, but do not let it pass silently either.

See what skipping normalization does with a small example (illustrative). Three nodes, raw weights 50, 30 and 20, LMPs \$20, \$30 and \$80. The sum of products is 3,500. The sum of weights is 100. The hub price is 3,500 / 100 = **\$35.00**. A simple average gives \$43.33 and is wrong. If you do not divide by the sum of weights, you get 3,500.

**C. What you see on which day.** Operating day 2026-09-02.

| Data | Lag | Date |
|---|---|---|
| ERCOT aggregate offers | D+2 | 2026-09-04, Friday |
| ERCOT highest selected offer | D+3 | 2026-09-05, Saturday |
| ERCOT triggered offers, if the trigger fires | D+7 | 2026-09-09, Wednesday |
| ERCOT named offers and SMNE | D+60 | 2026-11-01, Sunday |
| SPP masked offers | D+90 | 2026-12-01, Tuesday |

Now look at it the other way. On 2026-11-01 ERCOT's newest named day is 2026-09-02, and SPP's newest offer day is 2026-08-03.

Outage clock: if a forced outage ends on Friday 2026-10-30, the last posting day is the third business day, Wednesday 2026-11-04 (assuming no public holiday in between).

Retention: on 2026-11-01 you are looking for 2026-10-20 prices. The gap is 12 days. Assume the collector was down and count the release as same day. `np6-788-cd` (5 days) and `np6-905-cd` (7 days) have dropped off MIS, while `np4-190-cd` (31 days) is still there. You get the rest from the API archive. A 60-day file posted today stays on MIS for 1,462 days, until 2030-11-02.

SPP clock: take operating day Thursday 2026-10-15. The fifth business day is 2026-10-22; a correction notice after 17:00 on that day needs FERC approval. S7 posts on 2026-10-22, S53 on 2026-12-07 and S120 on 2027-02-12. Day 330 is 2027-09-10, and the Tariff limit, day 365, is 2027-10-15.

**D. How many rows in a day.** Calculated in Central time.

| Day | $H$ | SPP RTBM, 5 min | ERCOT, 15 min | Day-ahead, 60 min |
|---|---:|---:|---:|---:|
| 2026-03-08, spring forward | 23 | 276 | 92 | 23 |
| 2026-07-01, normal | 24 | 288 | 96 | 24 |
| 2026-11-01, fall back | 25 | 300 | 100 | 25 |

For HB_NORTH on 2026-11-01 you expect $E = 100 \times 1 = 100$ rows. If 96 arrived, four rows are lost. The full year 2026 has 8,760 hours: 35,040 quarter hours and 105,120 five-minute intervals.

For SPP file volume, scale the measured single-day sizes to a year (sample files, approximate).

| File | One day | 365 days |
|---|---:|---:|
| `RTBM-LMP-DAILY-BUS` | 248.7 MB | 90.8 GB |
| `RTBM-LMP-DAILY-SL` | 49.8 MB | 18.2 GB |
| `DA-LMP-B` | 20.6 MB | 7.5 GB |
| `RTBM-ENERGY-OFFERS` | 32.3 MB | 11.8 GB |
| Total | | 128.3 GB |

The row counts are consistent too. `DA-LMP-B`: 215,928 / 24 = 8,997 buses. RTBM bus file: 8,997 × 288 = 2,591,136, which matches the measured 2.59 million rows.

**E. Download a year from the ERCOT archive (illustrative).** Year 2025, 8,760 hours. Assumptions: each run produces one file, SCED runs exactly every 5 minutes, and the listing page size $n$ is 1,000 records.

| Product | $F$ | $C_{indir}$ | $C_{liste}$ | Total requests | $T_{min}$ |
|---|---:|---:|---:|---:|---:|
| `np6-905-cd` | 35,040 | 36 | 36 | 72 | 3 min |
| `np6-788-cd` | 105,120 | 106 | 106 | 212 | 8 min |
| `np4-190-cd` | 365 | 1 | 1 | 2 | 1 min |
| `np3-965-er` | 365 | 1 | 1 | 2 | 1 min |
| Total | | | | 288 | 10 min |

Ten minutes is only the floor for avoiding a `429`; download time comes on top. Since 2024-R11 there are also monthly archives for daily or more frequent products, and they cut the file count. The table shows the upper bound when files come down one by one. Rows for a single point are a separate calculation: HB_NORTH is 35,040 rows in a year and fits on one page with `size=100000`. The token lives for one hour, so POST again during a long pull.

**F. The D+7 trigger (illustrative).** Gas index \$3.00. Threshold 50 × 3.00 = \$150/MWh.

| Clearing price | Threshold exceeded? | Result |
|---|---|---|
| \$220/MWh | Yes | Offers at \$150 and above are released at D+7 with the entity name |
| \$140/MWh | No | No D+7 posting |

Had gas been \$2.00, the threshold would have been \$100/MWh, and the same \$140 price would have fired the trigger. The trigger is not a fixed price but a multiple that moves with gas.

**G. Price correction (illustrative).** For one quarter hour, `SPPOriginal` is \$412.30 and `SPPCorrected` is \$98.60. The difference is -\$313.70. On a normal day its effect on the simple daily average is -313.70 / 96 = -\$3.2677/MWh. If you do not merge the correction file, the day's average stays that much too high.
:::

::: dikkat
**SPP means two things.** In ERCOT data, SPP is the Settlement Point Price. `spp_node_zone_hub` has nothing to do with Southwest Power Pool.

**HTTP 200 does not mean there is data.** Between June and August 2026 the `NP6-331-CD`, `NP5-525-CD` and `NP3-914-EX` row stores stopped. The API returned 200 with `totalRecords: 0` while MIS kept publishing. ERCOT wrote on 2026-10-15 that the problem was fixed. Compare against $E(d)$ and close the gap from the archive.

**The spec can go stale.** ERCOT replaced `pubapi-apim-api.json` on 2026-12-04, for the first time since 2024-02-21. The file grew from 106 to 250 paths, and the RTC+B products came in with it. A client generated from the older file does not know them. Use `GET /` for the live catalog.

**The repeated-hour flag has three names.** In the 2026-12-04 spec it is `DSTFlag` in `np6-905-cd` and `np4-190-cd`, `repeatHourFlag` in `np6-788-cd` and `np6-331-cd`, and `repeatedHourFlag` in `np6-322-cd`, `np6-787-cd` and `np6-332-cd`. The SMNE table has no such filter. Map the flag for each report.

**SPP is no longer one area.** `BAA` is part of every key. In summer 2026 the day-ahead average was \$42.32/MWh in the West and \$37.26/MWh in the East, a gap of \$5.06. In real time it was \$43.98 against \$35.82, a gap of \$8.16. If you add the two areas together, you add two separate interconnections and two separate energy prices. The rolling East and West files can be one interval apart, so take the time intersection.

**The date column in the mapping file is not a history.** In the `SL_to_Pnode_to_Zone_with_Area.csv` sample, all 296,791 rows end on 12/31/2999, and no location has more than one effective date. Keep your own dated copy. The same goes for overwritten files: `RAMP_SHARING.csv`, `MILEAGE_FACTOR.csv`.

**SPP files do not share one format.** Some headers start with a space (` NSI`, ` GMTOperatingHourEnd`). The date format varies by file. `Interval` is the interval end. Contrary to the guide, `TCR_REF_PRICES_*` and `VIRTUAL_REF_PRICES_*` are pipe-delimited, and `TCR_REF_PRICES_*` has no header row. Sibling files spell it `Interval` and `INTERVAL`.

**The fall-back day breaks file names.** At SPP the 5-minute files of the repeated hour carry a `d`: the guide's own example is `RTBM-LMP-B-201411020105.csv` and then `RTBM-LMP-B-201411020105d.csv`. In spring the names jump from `0155` to `0300`. You cannot derive the file name from the hour. At ERCOT it varies by file: `RepeatedHourFlag`, 25 hours in `HourEnding`, and an `xhr` suffix have all been seen. One report lists hour 1 four times for 2026-11-01. The source for ERCOT is comments in client code.

**A mask is not an identity.** In the SPP offer file, `1_` means an offer and `0_` a bid. An RCode may mask a settlement location rather than a unit, and it can repeat. The 2025-10-31 sample had 1,177 day-ahead codes, and all 1,098 real-time codes were among them. So the mask holds between DA and RT within a day. Whether it holds across days was not established here.

**License.** The SPP site says "Any commercial use of these materials requires prior, express written authorization". That text was written for the website and does not say whether it covers Portal data feeds. ERCOT's terms of use sit on `ercot.com` and could not be read. Get a legal opinion before redistributing.
:::

## Where to find it in the data

::: veri
**ERCOT.** Root: `api.ercot.com/api/public-reports`. Field names are from the spec of 2026-12-04, read on 2026-12-28. The response itself was not tested here.

| Data | Report, path | Fields | Posted |
|---|---|---|---|
| DAM price | `/np4-190-cd/dam_stlmnt_pnt_prices` | `hourEnding`, `settlementPoint`, `settlementPointPrice` | Every DAM |
| 15-minute price | `/np6-905-cd/spp_node_zone_hub` | `deliveryDate`, `deliveryHour`, `deliveryInterval`, `settlementPoint`, `settlementPointType`, `settlementPointPrice`, `DSTFlag` | 15 minutes |
| SCED LMP | `/np6-788-cd/lmp_node_zone_hub` | `SCEDTimestamp`, `repeatHourFlag`, `settlementPoint`, `LMP` | Every SCED |
| Resource behavior | `NP3-965-ER`, Generation Resource Data in SCED | Base Point, Telemetered Net Output, HSL, LSL, SCED1 and SCED2 curves (up to 35 points) | D+60 |
| Storage | `/np3-965-er/60d_sced_esr_data` | Base Point, Telemetered Net Output, SOC, Min SOC, Max SOC, ancillary service (AS) awards | D+60 |
| Meter | `/np3-965-er/60_sced_smne_gen_res` | Interval Time, Interval Number, Resource Name, Interval Value. Filter `resourceCode`. Unit not verified | D+60, 15 min |
| DAM resource data | `NP3-966-ER` | Awarded Quantity, Energy Settlement Point Price, AS awards | D+60 |
| Plan | `/np3-991-ex/60_cop_all_updates` | Status, HSL, LSL, emergency limits, SOC fields | D+60, every update |
| Outage | `NP1-346-ER` | `Available MW During Outage` | D+3 |
| Price correction | `NP4-196-M`, `NP4-197-M`, `rtm_price_corrections_spp` | `SPPOriginal`, `SPPCorrected`, `PriceCorrectionTime` | Per event |
| Map | `NP4-160-SG` | Settlement Point to Electrical Bus mapping | When it changes |
| Offer caps | `NP4-791-CD` | Day-Ahead and Real-Time System Wide-Offer Caps | Cadence not checked |

**SPP.** FTP root `ftp://pubftp.spp.org/`.

| Data | Path, file | Fields | Posted |
|---|---|---|---|
| Day-ahead LMP | `Markets/DA/LMP_By_Settlement_Loc/`, `DA-LMP-SL-*.csv` | `LMP`, `MEC`, `MCC`, `MLC`, `BAA` | D-1, after 13:00 CPT |
| Real-time LMP | `Markets/RTBM/LMP_By_Settlement_Loc/`, `RTBM-LMP-SL-*.csv`, `RTBM-LMP-B-*` | Same; `Interval` is the interval end | Before the interval ends |
| Hub definition | `Hub_Definitions.csv` | Raw weights | When it changes |
| Node map | `SL_to_Pnode_to_Zone_with_Area.csv` | Settlement Location, PNode, Reserve Zone | When it changes |
| Reserve price | `DA-MCP`, `RTBM-MCP` | MCP (Market Clearing Price) by Reserve Zone | Hourly, 5 minutes |
| Price forecast | `Markets/MDFC/`, `MDFC-LMP-SL` | LMP and MCP forecast | Multi-day runs |
| Offers | `Markets/HistoricalOffers/`, `DA-ENERGY-OFFERS` | Masked RCode, up to 10 price-MW pairs | D+90 |
| Generation | `Operational_Data/Gen_Mix/`, `GenMix2Hour_SPP`, `GenMix2Hour_SWPW` | Fuel type | 5 minutes, 2-hour rolling |
| Estimated intervals | `ESTIMATED_PRICES_YYYYMM.csv` | Intervals by BAA | Monthly file |
| Side payments | `Settlements/reports/` | Make Whole Payment (daily total, 36-month rolling), Zonal and Resource Uplift, Revenue Neutrality Uplift | XLSX |
| Transmission outages | `transoutage.spp.org/report.aspx?download=true` | Active and historical outages, CSV | Throughout the day |

At SPP, resource-level output, meter data, plans and dispatch are not public. Generation is published only by fuel type. Even in the Regulation Performance file the participant names are masked. The State Estimator snapshots do hold generator MW, but viewing them needs an NDA.
:::
