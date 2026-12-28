# ERCOT and SPP market data systems: inner workings, calculations and the map to EPTR

State of knowledge as of 2026-11-01. Written for a reader who knows EPTR and eptr2 well and US market systems little. Delay codes follow the baseline: D is the delivery day, so D-1 is the day before and D+60 is 60 days after.

Evidence tags:
- **[P]** read directly from a primary source (operator document, tariff text, legal text, operator's own repository).
- **[P-a]** a primary ERCOT page I read from a dated public archive snapshot, because ercot.com blocks this network.
- **[P-c]** read from source code of a client library. This proves what the client does and what its authors state. It is not operator documentation.
- **[L]** my own live test on 2026-11-01, about 18:10 to 18:50 UTC.
- **[S]** secondary, or a primary page seen only through a search-result summary.

Three limits apply to everything below. Read them first.

1. **No data host of either operator was reachable from here.** This machine geolocates to TR. ERCOT restricts all non-US traffic, and SPP's data hosts drop TCP from this network. Every price, file and header below comes from documents or SPP's own sample files, not from a live pull. I did not use a proxy or VPN to get around either block.
2. **The web search budget ran out partway through.** The session limit was reached, and the harness said not to replace search by fetching through third-party readers, proxies or archives. So I stopped using the public archive at that point. Pages tagged [P-a] were fetched before that. Everything after came from sites I could reach directly: `developer.ercot.com`, GitHub, `spp.org`, the ERCOT market monitor, Cornell LII and PyPI.
3. **ERCOT's Nodal Protocols were not read for the first version of this note.** Update 2026-12-28: parts of Sections 2, 4 and 6 (edition of 2026-12-01) have since been read from another network, and the lines that carry that date rest on them. Everything else below still stands as of 2026-11-01. The protocols are `.docx` files on `www.ercot.com`, which is blocked. So ERCOT's exact settlement formulas stay in Gaps, while SPP's formulas are verified from the Protocols (read in edition 119, checked again on 2026-12-28 in edition 121, in force since 2026-11-03) and the Settlements Calculation Guide. The two markets are therefore not documented to the same depth here.

## What public data systems does each operator run, and how do you start pulling from each?

### Takeaway
ERCOT is API-first: one report catalogue (EMIL), each report with a stable ID, served by a free-key REST API, a file archive and a web portal, but **blocked outside the United States**, so a Turkish host cannot use any of it. SPP is file-first: anonymous CSV on the SPP Portal and an FTP site, no documented REST API for public data, no account needed, and a licence clause that requires written permission for commercial use.

### Cited Findings

#### Live test log [L]

| Request | Result |
|---|---|
| `GET https://www.ercot.com/misapp/GetReports.do?reportTypeId=12301` | 403, Incapsula block page, client country TR |
| `GET https://www.ercot.com/api/1/services/read/dashboards/{todays-outlook,fuel-mix,supply-demand}.json` | 403, same block page |
| `GET https://www.ercot.com/content/cdr/html/{current_np6788,real_time_system_conditions}.html` | 403, same block page |
| `GET https://api.ercot.com/api/public-reports` and `/np6-905-cd/spp_node_zone_hub` (no key) | 403, same block page. It never reaches the API's own 401, so key handling could not be tested |
| `GET https://data.ercot.com/`, `https://apiexplorer.ercot.com/support` | 403 |
| `GET https://developer.ercot.com/` and its docs | 200. The docs site is not blocked |
| `GET https://portal.spp.org/` and `/file-browser-api/...`, `/chart-api/gen-mix/asChart` | Timeout. DNS resolves, TCP to 443 fails after 12 s |
| TCP to `pubftp.spp.org` on 21 and 443; `www.oasis.oati.com` on 443 | Timeout. DNS resolves, TCP fails |
| `GET https://transoutage.spp.org/report.aspx?download=true`, `https://pricecontourmap.spp.org/pricecontourmap/` | Timeout |
| `GET https://www.spp.org/`, `https://www.marketsplus.org/`, `https://sppviewer.etariff.biz/dashboard` | 200 in under 1 s |

- ERCOT states the cause: "For security reasons, certain regions may be blocked from accessing `*.ercot.com` sites. Currently, regions outside the United States of America are restricted." **[P]** — [Known Limitations](https://developer.ercot.com/applications/pubapi/known-limits/)
- A user in the ERCOT spec repo reports being "in US to avoid any geolocation issues", which supports this **[S]** — [issue 119](https://github.com/ercot/api-specs/issues/119)
- I found no SPP statement of a geographic block. The timeouts are a fact from this network only. The cause is unknown.

#### ERCOT cards

**Common to all ERCOT cards**
- **Geographic scope:** the ERCOT power region in Texas **[P]** — [16 TAC §25.506](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506)
- **Price granularity:** DAM hourly; SCED LMP normally every 5 minutes; Settlement Point Price every 15 minutes; at Resource Nodes, Load Zones and Trading Hubs, plus LMP by Electrical Bus **[P-a]** — [NP6-788-CD](http://web.archive.org/web/20261022044344/https://www.ercot.com/mp/data-products/data-product-details?id=NP6-788-CD), [NP6-905-CD](http://web.archive.org/web/20261022044340/https://www.ercot.com/mp/data-products/data-product-details?id=NP6-905-CD), [NP4-190-CD](http://web.archive.org/web/20261022045017/https://www.ercot.com/mp/data-products/data-product-details?id=NP4-190-CD)
- **Publication delay:** set per report by its run: per DAM run, per SCED run, every 15 minutes, or daily, with the disclosure lags in the unit-level section **[P-a]**. I could not measure any real lag from here.
- **Licence:** ERCOT Terms of Use, text unread because the page is blocked. See Gaps.

**E1. EMIL and the public MIS report archive**
- **Operator, URL:** ERCOT. Catalogue at `https://www.ercot.com/mp/data-products`. Reports at `https://www.ercot.com/misapp/GetReports.do?reportTypeId=<id>`.
- **What it is:** EMIL (ERCOT Market Information List) lists "all ERCOT market products required to be supplied by Protocols or other binding documents" **[P-a]** — [EMIL snapshot 2026-10-22](http://web.archive.org/web/20261022062255/https://www.ercot.com/mp/data-products/). Closest Turkish idea: the EMRA data list in Decision 14968, but maintained by the operator.
- **Metadata per product:** EMIL ID, Report Type ID, Generation Frequency, First Run Date, Rule, Channel, File Type, User Guide, Display Duration **[P-a]** — [NP6-905-CD snapshot](http://web.archive.org/web/20261022044340/https://www.ercot.com/mp/data-products/data-product-details?id=NP6-905-CD)
- **Size:** the archive index held 208 distinct product IDs for June to October 2026. That is a lower bound and may include retired products **[P-a]**.
- **Programmatic pattern:** list `https://www.ercot.com/misapp/servlets/IceDocListJsonWS?reportTypeId=<id>`, then download `https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId=<docId>` **[P-a]** — [NP3-965-ER snapshot](http://web.archive.org/web/20261022044946/https://www.ercot.com/mp/data-products/data-product-details?id=NP3-965-ER), and **[P-c]** — [ercot.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot.py)
- **Access:** free, no account, but US IP only. **Format:** zip of CSV or XML; 60-day files are zip of CSV **[P-a]**.
- **Rate limit:** no documented figure for MIS. **Licence:** see Gaps.
- **Trap, the retention window.** Display Duration differs by product: `np6-788-cd` 5 days, `np6-905-cd` 7 days, `np4-190-cd` 31 days, 60-day disclosure 1,462 days **[P-a]** — [NP6-788-CD](http://web.archive.org/web/20261022044344/https://www.ercot.com/mp/data-products/data-product-details?id=NP6-788-CD), [NP4-190-CD](http://web.archive.org/web/20261022045017/https://www.ercot.com/mp/data-products/data-product-details?id=NP4-190-CD). A collector that polls MIS must run continuously or fall back to the archive.

| EMIL ID | Name | Frequency | First run | Rule | Channels |
|---|---|---|---|---|---|
| np4-190-cd | DAM Settlement Point Prices | Per DAM run | 2010-11-29 | NP4.5.3(2)(b) | Public, EWS, Data Portal |
| np6-788-cd | LMPs by Resource Nodes, Load Zones and Trading Hubs | Per SCED run | 2010-11-30 | NP6.3.2(2) | Same |
| np6-905-cd | Settlement Point Prices at Resource Nodes, Hubs and Load Zones | Every 15 minutes | 2010-11-30 | NP6.3.2(2) | Same |
| np3-965-er | 60-Day SCED Disclosure Reports | Daily | 2011-01-29 | NP3.2.5(4),(5), NP6.5.7.1.13(8), NP6.4.9.1.1(7), PUCT §25.506 | Same |
| np3-966-er | 60-Day DAM Disclosure Reports | Daily | 2011-01-29 | NP3.2.5(12), PUCT §25.506 | Same |
| np3-991-ex | 60-Day COP All Updates | Daily | 2019-02-07 | NP1.3.1.4(2)(c) | Same |

All six rows **[P-a]**: [965](http://web.archive.org/web/20261022044946/https://www.ercot.com/mp/data-products/data-product-details?id=NP3-965-ER), [966](http://web.archive.org/web/20261022044950/https://www.ercot.com/mp/data-products/data-product-details?id=NP3-966-ER), [991](http://web.archive.org/web/20261022044949/https://www.ercot.com/mp/data-products/data-product-details?id=NP3-991-EX).

**E2. ERCOT Public Data API (the eptr2 analogue)**
- **Base URL:** `https://api.ercot.com/api/public-reports` **[P]** — [OpenAPI spec](https://github.com/ercot/api-specs/blob/main/pubapi/pubapi-apim-api.json)
- **Access level:** free key, with a free account. **Format:** JSON rows, plus the same zip files as MIS through the archive **[P]** — [Using the API](https://developer.ercot.com/applications/pubapi/user-guide/using-api/)
- **Registration:** create a user on [API Explorer](https://apiexplorer.ercot.com/), subscribe to the "Public API" product, copy the Primary key from your profile. I did not register **[P]** — [Registration and Authentication](https://developer.ercot.com/applications/pubapi/user-guide/registration-and-authentication)
- **Auth, two parts.** Header `Ocp-Apim-Subscription-Key: <key>` and `Authorization: Bearer <id token>` on every call **[P]** — [Using the API](https://developer.ercot.com/applications/pubapi/user-guide/using-api/)
- **Token flow.** POST `https://ercotb2c.b2clogin.com/ercotb2c.onmicrosoft.com/B2C_1_PUBAPI-ROPC-FLOW/oauth2/v2.0/token` with `username`, `password`, `grant_type=password`, `scope=openid+fec253ea-0d06-4272-a5e6-b478baeecd70+offline_access`, `client_id=fec253ea-0d06-4272-a5e6-b478baeecd70`, `response_type=id_token`. Tokens last one hour and cannot be refreshed, so you re-POST **[P]** — same page. Compare EPİAŞ's TGT: 2 hours, single header, no second key.
- **Rate limit:** "up to 30 requests per minute", then `429` with `{"error_key":"throttled","error_message":"Too Many Requests"}`, and historic downloads "limited to 1,000 files at a time" **[P]** — [Known Limitations](https://developer.ercot.com/applications/pubapi/known-limits/). An ERCOT maintainer gave the same figure on 2025-07-17 and offered to consider higher-rate needs at the next planning phase **[P]** — [discussion 100](https://github.com/ercot/api-specs/discussions/100). Unlike EPTR, the limit is published.
- **Shape:** `/{emilId}/{artifact}` returns paged JSON rows; `/{emilId}` lists artifacts; `/archive/{emilId}` lists historic files; `/` lists products; `/version` returns the version. All GET, with `page`, `size`, `sort`, `dir` and per-field `From`/`To` filters **[P]** — [OpenAPI spec](https://github.com/ercot/api-specs/blob/main/pubapi/pubapi-apim-api.json). Bulk download is POST `/archive/{emilId}/download` with `{"docIds":[...]}` **[P-c]** — [ercot_api.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot_api/ercot_api.py)
- **Worked call shape, unverified by me:** `GET /np6-905-cd/spp_node_zone_hub?deliveryDateFrom=2026-10-30&deliveryDateTo=2026-10-30&settlementPoint=HB_NORTH&size=100000`. Parameter names are [P]; the settlement point name is my example.
- **History:** "Access historic files from public data products spanning at least seven years" **[P]** — [Release Notes](https://developer.ercot.com/applications/pubapi/relnotes/). The sample product shows `archiveDuration: 2555` days and `misDisplayDuration: 31` **[P]** — [Using the API](https://developer.ercot.com/applications/pubapi/user-guide/using-api/). Monthly archives for daily-or-faster products arrived in 2024-R11, 2024-12-11 **[P]** — [Release Notes](https://developer.ercot.com/applications/pubapi/relnotes/). A search summary says row data starts 2023-12-11, which is also the beta's release date **[S]**.
- **Python clients, checked on PyPI 2026-11-01** **[L]**: `gridstatus` 0.37.0 (2026-10-23), the most complete, with an `ErcotAPI` class and 429 retries; `gridstatusio` 0.16.1 (2026-10-15), a client for the hosted GridStatus.io API, not ERCOT's; `tinyercot` 0.2.2 (2026-04-08), typed; `ercot` 0.1.2 (2026-04-20), beta, with a placeholder homepage URL, so treat with care. `pyiso` 0.4.0 dates from 2017. gridstatus has a default page size of 100,000 and switches to the archive for dates over 90 days old, noting that this "seems to vary per dataset" **[P-c]** — [ercot_api.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot_api/ercot_api.py)
- **Trap, the published spec is stale.** `pubapi-apim-api.json` was last committed 2024-02-21: 106 GET paths under 39 top-level segments **[L, count from file]**. It misses everything added since, including all RTC+B products. Use `GET /` on the live API.
- **Trap, a successful response can mean missing data.** From 2026-06 to 2026-08 three row stores stopped: NP6-331-CD, NP5-525-CD, NP3-914-EX. Windows returned HTTP 200 with `totalRecords: 0` while MIS kept posting. ERCOT said on 2026-10-15 the gap was "addressed" **[P]** — [issue 146](https://github.com/ercot/api-specs/issues/146). Reconcile row counts against the archive.

**E3. ERCOT Data Access Portal**
- `https://data.ercot.com/`, a JavaScript app titled "ERCOT Data Access Portal" **[P-a]** — [snapshot](http://web.archive.org/web/20261022044016/https://data.ercot.com/). It is the web face of the API: product pages at `data.ercot.com/data-product-archive/<EMIL ID>` **[P-c]** — [ercot_api.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot_api/ercot_api.py). EMIL shows it as channel "Data Portal", with a "Search History Data" link **[P-a]**. The UI guide says only "More to come soon" **[P]** — [Using the UI](https://developer.ercot.com/applications/pubapi/user-guide/using-ui/). Its use is under the [ERCOT Terms of Use](https://www.ercot.com/help/terms/data-portal) link, text unread (blocked).

**E4. Dashboards and Current Day Reports**
- Twelve dashboards under `/gridmktinfo/dashboards/`: ancillaryservices, combinedwindandsolar, dctieflows, energystorageresources, enhancements, fuelmix, generationoutages, gridconditions, supplyanddemand, systemwidedemand, systemwideprices, weatherforecast **[P-a]** — [snapshot 2026-10-22](http://web.archive.org/web/20261022044551/https://www.ercot.com/gridmktinfo/dashboards/)
- Their data comes from unkeyed JSON such as `/api/1/services/read/dashboards/generation-outages.json` and HTML such as `/content/cdr/html/real_time_system_conditions.html` **[P-c]** — [ercot.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot.py). Like EPTR's open dashboards, these are for display. ERCOT's Current Day Reports schema is public **[P]** — [Current_Day_Reports.xsd](https://github.com/ercot/api-specs/blob/main/cdr/Current_Day_Reports.xsd)

**E5. Disclosure reports (D+2, D+3, D+7, D+60).** See the unit-level section below.

**E6. EWS and secure MIS, members only**
- SOAP services with a digital certificate tied to a market participant, not open to the public **[P]** — [EWS Services Organization](https://developer.ercot.com/applications/ews/Services%20Organization/). Secure EMIL pages live at `mis.ercot.com/secure/...` **[P-a]**. The EWS message pages are still useful to outsiders because they define fields **[P]** — [EWS index](https://developer.ercot.com/applications/ews/ews)

**E7. ESR Public Data API, feed ended**
- Launched 2025-05-29 at `https://api.ercot.com/api/public-data`, one report `/rptesr-m/4_sec_esr_charging_mw` **[P]** — [Release Notes](https://developer.ercot.com/applications/pubapi/relnotes/). No data after 2025-12-04. An ERCOT contributor said it "was always a temporary solution", and that RTC+B "excludes battery charging MW from demand and demand forecast", so 4-second charging MW is no longer provided **[P]** — [issue 121](https://github.com/ercot/api-specs/issues/121)

#### SPP cards

**S1. SPP Portal public pages (the main system)**
- **Operator, URL:** SPP. `https://portal.spp.org`, test system `https://portal-mte.itespp.org`. Each report has `https://portal.spp.org/pages/<slug>` **[P]** — [Markets Public Data Guide v36, 2026-09-17](https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip)
- **Covers:** 63 listed reports and 21 charts on the guide's production list: DA and RTBM prices, clearing, constraints, historical offers, M2M, multi-day price forecasts, load, wind and solar forecasts, generation mix, curtailments, scarcity curves, TCR **[L, count from guide]**.
- **Geography:** two Balancing Authority Areas since 2026-04-01: `SPP` (East) and `SWPW` (West) **[P]** — same guide.
- **Price granularity:** hourly DA, 5-minute RTBM; by bus (Pnode) and Settlement Location, with MEC, MCC, MLC components **[P]** — same guide. MCPs by Reserve Zone **[P]** — same guide.
- **History:** Integrated Marketplace started 2014-03-01 **[P]** — [SPP Portal page](https://www.spp.org/markets-operations/spp-portal/). "Public data files will be zipped (.zip) after 2 years" **[P]** — guide. A third-party catalogue says files reach back to 2013 **[S]** — [glama.ai](https://glama.ai/mcp/connectors/io.github.pipeworx-io/spp/tools/spp_files)
- **Delay:** RTBM LMP posts "roughly 5 minutes prior to the end of the operating interval". Offers post "90 days after OD". See the next section **[P]** — guide.
- **Access, auth:** anonymous. **Interface:** web UI plus CSV. Charts in the Real-Time Reliability group are Tableau with "no downloadable data" **[P]** — guide.
- **Rate limits:** none stated in the guide, which I read in full **[P]**.
- **Licence:** "Permission is implicitly granted to copy and distribute ... (with appropriate citation) EXCEPT when such materials will be used, in whole or in part, within a commercial publication". "Any commercial use of these materials requires prior, express written authorization" **[P]** — [Terms & Conditions](https://www.spp.org/terms-conditions/). This is written for "this website". Whether it covers Portal data feeds is not stated.
- **Python client:** `gridstatus` 0.37.0, class `SPP` **[L]**, plus hand-rolled FTP.
- **Traps, all seen in SPP's own samples [P]:**
  - Header names carry leading spaces in some files (` NSI`, ` GMTOperatingHourEnd`).
  - Date formats differ per file: `01/30/2026 01:00:00`, `1/30/2026 1:00:00 AM` (DA-MC), `2026-06-11T17:45:00Z`, and 6-digit fractions in VER files.
  - `TCR_REF_PRICES_*` and `VIRTUAL_REF_PRICES_*` are pipe-delimited, though the guide says comma, and `TCR_REF_PRICES_*` has no header row.
  - `Interval` is interval end. `Market Hour` in `DAILY_HOURLY_LOAD` looks like GMT but is unlabelled: first row of the 2026-02-17 file is `2/17/2026 7:00` (my reading).
  - File sizes for one day: `RTBM-LMP-DAILY-BUS` 248.7 MB and 2.59 million rows, `RTBM-LMP-DAILY-SL` 49.8 MB, `DA-LMP-B` 20.6 MB, `RTBM-ENERGY-OFFERS` 32.3 MB **[L, measured]**.
  - Column order and casing vary (`Interval` vs `INTERVAL`, `BAA` first or last) between sibling files.
  - Some files are overwritten in place: `RAMP_SHARING.csv`, `MILEAGE_FACTOR.csv`, `capacity_obligation_sppgo_*.csv`, `AvailableOutageMaintenanceMargin_*.csv`. Daily load files are deleted after yearly roll-ups exist. History there must be snapshotted by you **[P]** — guide.
  - The guide's FFE report section repeats the Allocations file name, a typo; the real sample is `M2M-FFE-Flowgates-*.csv` **[P]**.

**S2. SPP public FTP (the only documented programmatic route)**
- `ftp://pubftp.spp.org`, test `ftp://pubftp-mte.itespp.org`: "Programmatic (API) access to public data is via FTP" **[P]** — [SPP Public Data Access v3, July 2023](https://www.spp.org/Documents/28853/SPP%20Public%20Data%20Access%2020230707.pdf). User `anonymous`, password blank **[P]** — guide. The Settlements guide instead says for programmatic access "Password: <use an email address>" **[P]** — [Settlements Public Data Guide v2.11](https://www.spp.org/Documents/73981/Settlements_Public_Data_Guide_v2.11_20250602.pdf). Use a role address, never a personal one. I did not log in.
- Tree: `Markets/DA/`, `Markets/RTBM/`, `Markets/HistoricalOffers/`, `Markets/MDFC/`, `Markets/MarketToMarket/`, `Markets/Scarcity_Demand_Curve/`, `Operational_Data/`, `Operations_Reports/`, `TCR/`, `Settlements/reports/`, `Settlements/calendars/` **[P]** — guide, Settlements guide.
- Inconsistency: the July 2026 System Interfaces guide lists Public Reports as "UI, sFTP", while its text says "FTP" **[P]** — [System Interfaces guide](https://www.spp.org/media/2598/spp-system-interfaces-stakeholder-reference-guide.pdf). Test which one the host accepts.

**S3. Portal file-browser and chart endpoints, undocumented**
- `https://portal.spp.org/file-browser-api/download/<fsName>?path=%2F<file>`, for example `rtbm-lmp-by-location` and `RTBM-LMP-SL-latestInterval.csv`. gridstatus takes `JSESSIONID` and `XSRF-TOKEN` cookies from a GET and sends `X-XSRF-TOKEN` **[P-c]** — [spp.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/spp.py)
- Also seen in the archive index: `/chart-api/gen-mix/asChart`, `/chart-api/interchange-trend`, `/api/menu/`, `/api/pageConfig/by-slug/...`, `/llms.txt`, and on 2026-04-17 `/file-api/download/rtbm-lmp-by-location?path=...` **[P-a, index only, contents not read]**. A different path, `file-api`, may mean a change or an alias.
- SPP says: "Any access or exchange of data outside of officially published SPP interface specifications is neither supported nor encouraged." **[P]** — [System Interfaces guide](https://www.spp.org/media/2598/spp-system-interfaces-stakeholder-reference-guide.pdf)
- **So the answer to "does SPP have a public API?" is no documented one.** The Settlements guide says plainly: "there are no API methods available to assist in automating these processes" **[P]** — [Settlements guide](https://www.spp.org/Documents/73981/Settlements_Public_Data_Guide_v2.11_20250602.pdf)

**S4. Settlements public reports.** Portal `groups/public-settlements-reports`, FTP `Settlements/reports/`. Make Whole Payment (36-month rolling daily totals, "most current run type values"), Zonal and Resource Uplift (added for FERC Order 844), Over Collected Losses, Operating Reserve Allocation, Revenue Neutrality Uplift, Excess Congestion Fund, Rate and Price Matrix, calendars. XLSX **[P]** — [Settlements guide](https://www.spp.org/Documents/73981/Settlements_Public_Data_Guide_v2.11_20250602.pdf)

**S5. OASIS.** `http://www.oasis.oati.com/SWPP/index.html`, linked from SPP's site and hosted by OATI **[P]** — [SPP Markets page](https://www.spp.org/markets-operations/). Transmission service site. SPP posts FERC-approved violation relaxation limits there, plus further items at least monthly **[P]** — [Protocols 121, 4.1.4](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip). Unreachable here **[L]**, so what is public without a certificate is unconfirmed.

**S6. Transoutage and Price Contour Map.** Transoutage is "a public website that displays active and historic transmission outage data", with URL commands: `https://transoutage.spp.org/report.aspx?download=true`, `history=true`, `includenulls=true`, CSV **[P]** — [Transoutage Specifications](https://www.spp.org/Documents/69654/Transoutage%20Specifications.pdf). Map at `https://pricecontourmap.spp.org/pricecontourmap/` **[P]** — guide.

**S7. Member interfaces.** RTO Markets API (20260805), Marketplace Markets Web Service 42.3 (20260401), TCR API v20, CROW outage API, Settlement Management System API, UAA with two-factor auth **[P]** — [Current Tech Specs](https://www.spp.org/spp-documents-filings/?id=21070). "Most of these services require two-factor authentication" **[P]** — [System Interfaces guide](https://www.spp.org/media/2598/spp-system-interfaces-stakeholder-reference-guide.pdf)

**S8. WEIS, closed market.** "The WEIS program has been discontinued as part of SPP's RTO expansion, effective April 1, 2026" **[P]** — [WEIS page](https://www.spp.org/western-services/weis/). History paths were `ftp://pubftp.spp.org/weis/imbalance-market-weis`, `/weis/operational-data-weis`, Portal `groups/imbalance-market-weis` **[P]** — [WEIS Public Data Guide](https://www.spp.org/Documents/69464/SPP%20WEIS%20Public%20Data%20Guide%20v2.pdf). Whether files remain is unconfirmed. SPP removed "decommissioned WEIS documentation" from its interface guide on 2026-07-30 **[P]** — [System Interfaces guide](https://www.spp.org/media/2598/spp-system-interfaces-stakeholder-reference-guide.pdf)

**S9. Markets+, not live.** A separate day-ahead and real-time market for the West, targeted go-live October 2027 **[P]** — [Markets+ page](https://www.spp.org/western-services/marketsplus/). Its documents are on `spp.org` and [marketsplus.org](https://www.marketsplus.org/); Protocols 2.0a and 2.0b and a Settlements Calculation Guide 1.4a exist. The interface guide lists M+ under Public Reports as UI and sFTP **[P]** — [System Interfaces guide](https://www.spp.org/media/2598/spp-system-interfaces-stakeholder-reference-guide.pdf). No public data was found.

### Inferences
- **Tideseed's first engineering decision is hosting.** Any ERCOT collector must run from a US address. EPTR has no such constraint. The SPP timeouts need a check from a US host before concluding anything.
- **An "ercot2" would be close to eptr2:** key plus token, stable report IDs, row endpoints, so one call pattern fits. An "spp2" would be a file catalogue and parser layer with no auth, which is a different product.
- **SPP's licence is the commercial risk,** and ERCOT's is unknown. Both need a lawyer's reading before redistribution, as EPTR's terms do.

### Gaps
- ERCOT Terms of Use text, blocked. It governs redistribution.
- SPP rate limits. No statement found, and no test was possible.
- Whether SPP's Portal or the file-browser route is open from a US host today. gridstatus's use implies yes.

## How does each dataset get made: which run, when posted, how are IDs defined, and how do values get revised?

### Takeaway
Both markets run a day-ahead auction, a reliability commitment and a 5-minute dispatch, and both publish nodal prices within minutes. SPP's rules are fully readable: 09:30 close, 13:00 results, S7, S53 and S120 settlement, resettlement up to 330 days, and FERC approval for late price changes. ERCOT splits corrections into dedicated reports with original and corrected values, while SPP reissues files, so the two need different revision logic.

### Cited Findings

**SPP: which process creates which file** **[P]** — [Protocols 121](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) (Sections 3.1.1, 4.3, 4.4, 4.5) and [Data Guide v36](https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip)

| Step, CPT | What happens | Public output |
|---|---|---|
| Up to 09:30 D-1 | DA Market offers and bids close "no later than 0930 hours" | None; offers appear at D+90, masked |
| By 13:00 D-1 | SPP posts SCED **dispatch solution** results | Participant-specific |
| After that | SPP posts LMPs and MCPs from the **pricing solution** | `DA-LMP-SL`, `DA-LMP-B`, `DA-MCP`, `DA-MC`, `DA-BC`, `DA-VC` |
| By 13:45, or 45 min after DA results if later | Day-Ahead RUC begins | `Headroom-Floorroom`, chart "DBDA Commitments vs Load Forecast" |
| Rolling through D | Intra-Day RUC as needed | `OPERATOR_INITATED_COMMITMENTS` (spelled so) daily |
| Every 5 minutes | RTBM SCED, results sent before the Dispatch Interval starts | `RTBM-LMP-SL`, `RTBM-LMP-B`, `RTBM-MCP`, `RTBM-OR`, `RTBM-BC`, posting "roughly 5 minutes prior to the end of the operating interval" |
| Every 5 min, hourly | Load and resource forecasts | `OP-STLF`, `OP-STRF`, `OP-MTLF`, `OP-MTRF` |
| After D | Daily roll-ups | `RTBM-LMP-DAILY-*`, `FUEL-ON-MARGIN`, `RTBM-MC` |
| First of next month | Congestion cost by constraint | `CONGESTION-CONSTRAINT-YYYYMM` |
| D+90 | Masked offers | `DA-ENERGY-OFFERS`, `RTBM-ENERGY-OFFERS`, OR offers |
| 2 weeks late | State estimator model snapshots, NDA for viewing | `StateEstimator_*.raw`, PSSE v31 |

- **Two solutions, one set of quantities.** SPP's SCED "produces both a dispatch solution and a pricing solution", run independently. MW in settlement come from dispatch; prices come from pricing, "except where specified as DLMP" **[P]** — [Protocols 121, 3.1.1](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip). No Turkish equivalent exists, because PTF comes from a single clearing.
- **MDFC** files give LMP and MCP forecasts from multi-day studies **[P]** — guide. EPTR publishes nothing similar. Useful as a free price forecast.

**ERCOT: which process creates which report**

| Process | Report | EMIL says |
|---|---|---|
| Day-Ahead Market | NP4-190-CD, NP4-183-CD, NP4-188-CD, NP4-191-CD, NP4-523-CD | NP4-190-CD "Event - Per DAM Run" **[P-a]** |
| SCED, normally every 5 minutes | NP6-788-CD, NP6-787-CD, NP6-86-CD, NP6-322-CD | NP6-788-CD "Event - Per SCED Run" **[P-a]** |
| 15-minute settlement interval | NP6-905-CD, NP6-324-CD, NP6-331-CD | "produced from SCED LMPs every 15 minutes" **[P-a]** |
| RTD, indicative look-ahead | NP6-970-CD, NP6-325-CD, NP6-329-CD | Names **[P]** — [Release Notes](https://developer.ercot.com/applications/pubapi/relnotes/) |
| Reliability Unit Commitment | NP5-525-CD to NP5-528-CD deployment factors, NP4-213-CD to NP4-215-CD demand curves | **[P]** release notes, **[P-c]** [ercot.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot.py) |
| COP submissions by QSEs | NP3-991-EX, NP1-301 | **[P-a]**, **[P]** |

- The real-time market "runs every five minutes" **[P]** — [ERCOT IMM 2025 report](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf), Appendix.
- ERCOT timestamps in EWS messages use "Texas prevailing time" with an offset, for example `2007-03-27T14:00:00-05:00` **[P]** — [EWS Services Organization](https://developer.ercot.com/applications/ews/Services%20Organization/)

**IDs**

| Concept | Turkey | ERCOT | SPP |
|---|---|---|---|
| Who | Organization (`org_id`) | QSE, DME; resource control per §25.502(d); NP3-988-ER Resource Decision-Making Entity List | Market Participant, Asset Owner, `MP_AO_TC_Mapping.csv` |
| Physical unit | UEVÇB, santral | Resource Name; `resourceCode` in SMNE | Resource Settlement Location; `RCode` masked in offers |
| Price point | One national price | Settlement Point: type `RES`, `LZ`, `HUB` | Settlement Location: Resource, Load, Trading Hub, Resource Hub, External Interface, Non-Biddable |
| Finest node | None | Electrical Bus | PNode, one to one with a Node |
| Map file | `uevcb` lists | NP4-160-SG Settlement Points List and Electrical Buses Mapping | `SL_to_Pnode_to_Zone_with_Area.csv`, `Hub_Definitions.csv`, `Interface_Definitions.csv` |

Sources: **[P]** — [EWS LMP message](https://developer.ercot.com/applications/ews/Market%20Information%20Messages/Market%20LMPs%2C%20SPPs%2C%20Price%20Corrected%20LMPs%20and%20Price%20Corrected%20SPPs/), [Protocols 121, 4.5.1](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip), [Data Guide samples](https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip); **[P-c]** — [ercot.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot.py), [ercot_60d_utils.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot_60d_utils.py). gridstatus also uses the location types `Load Zone DC Tie`, `Load Zone Energy Weighted` and `Load Zone DC Tie Energy Weighted` **[P-c]**.

- **SPP naming rule.** Settlement Location names are uppercase alphanumeric, at most 25 characters, and unique. Source and sink names at most 14. Applies to assets and name changes from 2016-06-01 **[P]** — [Protocols 121, 6.7](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip)
- **How SPP IDs change.** New hubs are posted at least 45 days ahead. Hub changes or terminations are posted within 30 days of deciding. A terminated PNode inside a hub is not a "modification" needing approval **[P]** — same, 4.5.1.3.1. Model updates follow a set timeline, Appendix E **[P]** — [Protocols list](https://www.spp.org/spp-documents-filings/?id=21024)
- **The mapping file has date columns but not history.** In the sample, 296,791 rows across 1,565 Settlement Locations all end on 12/31/2999, and no location has more than one effective date **[L, computed]**. So old mappings are not there. Keep your own dated copies.
- Sample counts: 1,565 Settlement Locations (284,398 INT rows, 7,797 LOAD, 3,370 HUB, 1,200 RES, 26 NONBID), 35,234 child PNodes, Reserve Zones 1, 2, 3, 4, 5 and 21; zone 21 is mainly WACM, WAUW, PRPA, so it is the West **[L, computed]** — [samples](https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip)
- **SPP's masked RCode.** `1_` prefix means offer, `0_` means bid. The RCode may mask a settlement location rather than a unit. Duplicates can occur **[P]** — guide. In the 2025-10-31 sample, 1,177 distinct DA codes, and all 1,098 RT codes appear among them, so masks hold across DA and RT within a day **[L, computed]**.
- **ERCOT names resources outright:** "must be linked to the name of the resource", with submitting and controlling entities **[P]** — [16 TAC §25.506(c)](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506)
- ERCOT's rule for naming Resource Nodes is Protocols Section 22 Attachment R, "Procedure for Identifying Resource Nodes" **[P-a, title only]** — [Protocols index](http://web.archive.org/web/20261026051647/https://www.ercot.com/mktrules/nprotocols/current)

**Preliminary and final**

| Item | Turkey | SPP | ERCOT |
|---|---|---|---|
| Day-ahead price | K.PTF then NPTF | No public interim. DA results, then corrections if any | No interim found; corrections in NP4-196-M |
| Real-time price | SMF final after 4-hour reconciliation | Published each interval; may be estimated or corrected | SCED LMP then 15-minute SPP; corrections in NP4-197-M |
| Settlement | Preliminary by the 11th, final by the 15th, then GDDK up to 12 periods | S7 (day 7), S53, S120 final scheduled, then R<ddd> | Not read; see Gaps |

**SPP statements** **[P]** — [Protocols 121, 4.5.11](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip):
- Meter data due by noon on day 4 for S7, day 48 for S53, day 110 for S120.
- Statements post at the end of day 7, 53, 120, or the next Business Day.
- S53 and S120 "reflect the net changes" on the previous statement.
- Each statement shows type (S7, S53, S120, R<ddd>), version and a unique ID. These are private to participants.
- Resettlements are limited to software or data errors, granted disputes and court or FERC orders, within 330 days, ahead of a 365-day Tariff limit. Named by day, so R200 posted 200 days after.
- Invoices are weekly, posted by 08:00 CPT.
- Compare Turkey's monthly cycle. SPP settles daily and bills weekly, and its 365-day outer limit is similar to Turkey's 12-month correction window.

**SPP price corrections** **[P]** — [Protocols 121, 7.2](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip):
- Only for Software or Data Errors under Tariff Attachment AE Section 8.4, and only with "significant" DA or RTBM impact. SPP has sole discretion.
- Notice later than 17:00 five business days after the operating day means "SPP shall request Commission approval", after review by the stakeholder group, MOPC and Board.
- DA: recalculate LMPs, MCPs and cleared amounts, keeping the original commitment. RTBM: recalculate prices, keeping cleared Operating Reserve amounts.
- Results are given "in the same manner as ... ordinary course of business (i.e. in a programmatically downloadable file)".
- Revised prices "are flagged by SPP". Disputes follow 4.5.13.
- Market outages: DA outage and RTBM outage procedures are in 7.1; `ESTIMATED_PRICES_YYYYMM.csv` lists intervals with estimated pricing by BAA **[P]** — guide.
- The guide's v14 history (2016-06-02) mentions an "SLMP and SMCP Repricing folder", which the current location list does not name **[P]** — guide.

**ERCOT price corrections**
- NP4-196-M: `dam_price_corrections_spp`, `_mcpc`, `_eblmp`. NP4-197-M: `rtm_price_corrections_spp`, `_splmp`, `_sogprice`, `_soglmp`, `_shadow`, `_eblmp` **[P]** — [OpenAPI spec](https://github.com/ercot/api-specs/blob/main/pubapi/pubapi-apim-api.json), plus `_mcpc_spp`, `_mcpc_sced` at RTC+B **[P]** — [Release Notes](https://developer.ercot.com/applications/pubapi/relnotes/)
- In EWS `LMPsPC` and `SPPsPC` responses, `value1` is the original and `value2` the corrected price **[P]** — [EWS LMP message](https://developer.ercot.com/applications/ews/Market%20Information%20Messages/Market%20LMPs%2C%20SPPs%2C%20Price%20Corrected%20LMPs%20and%20Price%20Corrected%20SPPs/)
- File columns are `SPPOriginal`, `SPPCorrected`, `PriceCorrectionTime` **[P-c]** — [ercot.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot.py)
- This is the closest thing to `ra-*` GDDK in either market, but for prices, not meters.

**Report versions**
- ERCOT MIS documents have IDs and post times, and "occasionally ERCOT will publish multiple copies of the same data" **[P-c]** — [ercot.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot.py). Deduplicate on content and interval.
- SPP files have no version field. Corrections, where they replace a file, leave no marker I could find **[P, absence in guide]**.
- ERCOT's API response carries `_meta` (`totalRecords`, `pageSize`, `totalPages`, `currentPage`) and a `report` block with `downloadLimit` **[P]** — [issue 121 sample](https://github.com/ercot/api-specs/issues/121)

**Daylight saving, which fell on 2026-11-01 itself**
- SPP: spring skips HE02. Fall repeats it, with `d` in the file name: `RTBM-LMP-B-201411020105d.csv`. Files also carry a GMT column **[P]** — guide.
- ERCOT: API filter `DSTFlag` **[P]** — [OpenAPI](https://github.com/ercot/api-specs/blob/main/pubapi/pubapi-apim-api.json). `RepeatedHourFlag` is used in newer messages, and `SOGLMPsPC` switched from `DSTFlag` to `RepeatedHourFlag` in 2026-R7, released 2026-07-30 **[P]** — [EWS revisions](https://developer.ercot.com/applications/ews/Document%20Revisions/)
- ERCOT is not consistent. Client comments record: "Sometimes ERCOT handles DST end by putting 25 hours in HourEnding", "adds xhr to the second set of file names during the repeated hour", and for `Hourly Resource Outage Capacity`, "there is no DST flag column and the data set ignores DST" **[P-c]** — [ercot.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot.py). The planned outage file lists hour ending 1 four times for 2026-11-01 **[P-c]** — [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/main/CHANGELOG.md)

### Inferences
- **ERCOT's correction design is friendlier to data engineers:** original and corrected values side by side, with a timestamp, in a dedicated product. For SPP, a client should checksum and re-fetch recent days to detect changes, since I saw no flag column.
- **Most ERCOT public files were not retroactively edited in the sense of a version number.** I infer this from the separate correction products, not from a stated rule.
- **SPP's 5-business-day notice is the practical freeze for prices,** with later changes needing FERC approval. That is a useful analogue to Turkey's 4-hour SMF reconciliation, on a far longer clock.

### Gaps
- Answered 2026-12-28: DAM offers are due at 10:00 Central, and results come no later than 13:30 Central **[P]** — [Section 4, 4.5.1(1), p. 4-85; 4.5.2(1) and (2), p. 4-90](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx). Read on 2026-12-28 from another network.
- Answered 2026-12-28: the DAM statement comes on the second Business Day. RTM Initial comes on day 5 (not 8 to 10), Final on day 55 and True-Up on day 180, or up to day 365 while meter data is missing; each moves to the next Business Day **[P]** — [Section 9, 9.2.4, 9.5.4, 9.5.5 and 9.5.8, pp. 9-5 to 9-18](https://www.ercot.com/files/docs/2023/06/01/09-120126_Nodal.docx).
- How ERCOT resource and settlement point names change over time, and how to detect them.
- How a repriced SPP file appears on the FTP: overwrite, new name, or a repricing folder. I could not look.
- Whether SPP's RCode stays the same across days. The samples cover one day.

## What are the exact calculations, with worked examples?

### Takeaway
LMP replaces both PTF and SMF, and imbalance in SPP is not a separately designed price: it is the real-time LMP on the deviation, with no k or l wedge. The one Turkish formula with a true SPP counterpart is KÜPST, whose analogue is the Uninstructed Resource Deviation charge, measured against SPP's dispatch rather than the plant's own plan. SPP's calculations can be checked from public files, and four of six hub prices reproduce exactly. ERCOT's cap and disclosure-trigger rules are verified, while its price formulas are not.

### Cited Findings

Conventions as in the baseline. "Sample" means SPP's published sample files, read here. **SPP's samples dated before 2026-04-01 with `SWPW` rows came from the test environment, so treat their prices as format examples, not market history.** "Illustrative" means my inputs.

#### 1. SPP LMP and components

- Formula: LMP_i = MEC_b + MLC_i + MCC_i, for PNode i in BAA b **[P]** — [Protocols 121, 4.5.3.1](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip)
- Loss: MLC_i = −MLSF_i × MEC_b, with MLSF_i = ∂(SPP Losses)/∂P_i **[P]** — same.
- Congestion: MCC_i = −Σ_k (Sens_ik × SP_k), with Sens_ik = ∂Flow_k/∂P_i and SP_k the constraint's shadow price **[P]** — same.
- Energy: MEC is the LMP at the Reference Bus, the "applicable network Distributed Load Bus". MCC and MLC are zero there **[P]** — same.
- **MEC differs by BAA,** so East and West each have an energy price.

Worked example, sample, DA hour ending 01:00 on 2026-01-30, node `CSWS112_WGORLD1` **[L, computed]**:
- 26.9317 (MEC) + 0.2877 (MLC) + 22.5090 (MCC) = **49.7284**, the published LMP.
- Implied MLSF = −0.2877 / 26.9317 = −0.01068, so a 1 MW injection here cuts losses by about 0.011 MW.
- Across all 215,928 bus rows, no row misses the identity by 0.0001 or more.
- In that hour, MEC was 26.9317 or 26.9318 for all East nodes and 23.4504 or 23.4505 for West nodes. The fourth decimal differs by rounding.

Turkish reading: MEC is like PTF, one price per area. Turkey has MCC zero by construction, with congestion handled through 1-coded instructions outside price.

#### 2. SPP hub and load prices

- LMP_Hub_j = Σ_k (W_k × LMP_k), and likewise for MCC and MLC. Weights are pre-determined and fixed and "must sum to 1.0" **[P]** — [Protocols 121, 4.5.4.1](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip)
- `Hub_Definitions.csv` gives raw weights that do not sum to 1, so normalize: P = Σ(w × LMP) / Σw.
- Load APNode prices use market-specific weights under 4.1.2.1.6 **[P]** — same, 4.5.4.2.

Recomputed from sample `DA-LMP-B` and `Hub_Definitions.csv`, same hour **[L, computed]**:

| Hub | BAA | Nodes | Σw | Σ(w × LMP) | Recomputed | Published | Diff |
|---|---|---:|---:|---:|---:|---:|---:|
| SPPSOUTH_HUB | SPP | 460 | 460.000 | 15,191.1545 | 33.0242 | 33.0242 | 0.0000 |
| SPPNORTH_HUB | SPP | 449 | 449.000 | 10,935.7691 | 24.3558 | 24.3558 | 0.0000 |
| WRHUB24 | SPP | 44 | 100.000 | 2,261.8192 | 22.6182 | 22.6182 | 0.0000 |
| WAUW.NTWK | SWPW | 48 | 142.773 | 3,372.4136 | 23.6208 | 23.6208 | 0.0000 |
| KCPL_GMOC_HUB | SPP | 523 | 6,979.686 | 169,782.514 | 24.3252 | 24.3261 | −0.0009 |
| WAUE.NTWK | SPP | 654 | 805.565 | 20,396.3324 | 25.3193 | 25.3317 | −0.0124 |

Four reproduce exactly. The last two miss slightly, which may mean hour-varying weights or a definitions file that differs from the one priced. I did not establish which.

#### 3. SPP operating reserve prices (Turkish: PFK, SFK)

- MCPs are by Reserve Zone, and "price-cascading" sums shadow prices **[P]** — [Protocols 121, 4.5.3.2](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip):
  - Reg-Up MCP = SP(Reg-Up) + SP(Reg-Up + Spin) + SP(Operating Reserve)
  - Spin MCP = SP(Reg-Up + Spin) + SP(Operating Reserve)
  - Supplemental MCP = SP(Operating Reserve)
  - Each SP is the sum of BAA and zonal shadow prices.
  - Ramp Up, Ramp Down and Uncertainty MCPs each equal their own constraint's shadow price.
- So Reg-Up ≥ Spin ≥ Supplemental. Reg-Down is outside the cascade. Opportunity cost is inside the co-optimization, not added separately **[P]** — same.
- Illustrative: SP(Reg-Up) 5, SP(Reg-Up + Spin) 3, SP(OR) 2 gives Reg-Up 10, Spin 5, Supp 2 $/MW.
- For comparison, Turkey pays the highest accepted bid, per the baseline. SPP's price instead carries the opportunity cost against energy.

#### 4. SPP scarcity pricing

- Offer caps and floors **[P]** — [Protocols 121, 8.2.5](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip): Safety-Net Energy Offer Cap $1,000/MWh; Virtual and Import/Export $2,000/MWh; Reg-Up and Reg-Down $500/MW; Contingency Reserve $100/MW; Uncertainty $1,000/MW; Energy floor −$500/MWh.
- Operating reserve scarcity top = Safety-Net Cap + Contingency Reserve Cap = 1,000 + 100 = **$1,100**. Reg-Up top = 500 + 100 = **$600** **[P]** — same, 4.1.5.
- Sample curves on 2026-01-30 fit both **[L, checked]**: OR for SPP 101 MW at $275, 201 MW at $550, 1,555 MW at $1,100; for SWPW 27.182, 54.364, 326.19 MW at the same prices.
- Reg-Up, requirement 343 MW: factor 0.30 gives 102.9 MW at $174; 0.50 gives 171.5 MW at $348; 0.70 gives 240.1 MW at $522; 0.80 gives 274.4 MW at $600; 0.90 gives 308.7 MW at $600. Each breakpoint = factor × requirement **[L, computed]**.

#### 5. SPP settlement, the replacement for imbalance

- DA: DaEnergyHrlyAmt = DaLmp × (DaToaClrd + DaClrd − ΣDaEnFin), per Settlement Location, Asset Owner, hour **[P]** — [Settlements Calculation Guide 3.3a, 2.6.1](https://www.spp.org/Documents/78119/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.3a.zip)
- RT: RtEnergy5minAmt = RtLmp × [(RtBillMtr − DaClrd) + (RtToaBillMtr − DaToaClrd) − ΣRtEnFin] / 12 **[P]** — same, 2.7.1. Division by 12 turns MW into MWh per 5 minutes. DaEnFin and RtEnFin are Bilateral Settlement Schedules.

Worked example, illustrative, assuming injection and credit are positive. Generator clears 100 MW at DA LMP 30, then runs flat 95 MW with RT LMP 40 **[L, computed]**:

| Item | Calculation | $ |
|---|---|---:|
| DA credit | 30 × 100 | 3,000.00 |
| RT each interval | 40 × (95 − 100) / 12 | −16.67 |
| RT over 12 intervals | | −200.00 |
| Net | | **2,800.00** |

The 5 MWh shortfall is bought back at the RT LMP, with no multiplier. In Turkey the same short hour would pay max(PTF, SMF) × (1 + k) and possibly KÜPST on top.

#### 6. SPP deviation and uplift

- **SPP's KÜPST analogue is the Uninstructed Resource Deviation (URD) charge.** URD = actual average MW over the Dispatch Interval − average ramped MW Setpoint Instruction. A charge applies in any interval where |URD| exceeds the Operating Tolerance, unless the resource is exempt **[P]** — [Protocols 121, 4.4.4.1](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip)
- Formula: RtURD5minAmt = (|URD| − ResOpTol) × |RtLmp| / 12 if |URD| > ResOpTol and not exempt, otherwise 0 **[P]** — [Settlements Calculation Guide 3.3a, 2.7.40](https://www.spp.org/Documents/78119/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.3a.zip)
- Operating Tolerance: if the RTBM Maximum Emergency Capacity Operating Limit is above 50 MW, 5% of that limit, minimum 5 MW and maximum 20 MW. At or below 50 MW, 10% of the limit. Similar rules cover demand response and storage ("MSR") **[P]** — [Protocols 121, 4.4.4.1(4)](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip)
- Where the money goes: distributed to Asset Owners by real-time load ratio share within each BAA, where the share is metered load plus exports **[P]** — [Guide 2.7.41](https://www.spp.org/Documents/78119/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.3a.zip). Out-of-tolerance URD also takes a share of RUC make-whole costs **[P]** — [Protocols 121, 4.4.4.1(3)](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip)
- Separately, a "Cost Disallowance" removes make-whole eligibility for energy above Desired Dispatch when a resource runs outside tolerance **[P]** — [Guide 3.3a](https://www.spp.org/Documents/78119/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.3a.zip)
- The URD amount is not in SPP's public settlement reports: the Settlements Public Data Guide has no mention of it **[L, text search]** — [Settlements guide](https://www.spp.org/Documents/73981/Settlements_Public_Data_Guide_v2.11_20250602.pdf)

Worked example, illustrative. A 200 MW resource, so tolerance = min(20, max(5, 5% × 200)) = 10 MW. Setpoint 150 MW, actual 120 MW, RT LMP 40, flat for one hour, not exempt **[L, computed]**:

| Step | Calculation | Result |
|---|---|---:|
| URD | 120 − 150 | −30 MW |
| Over tolerance | 30 − 10 | 20 MW |
| Each interval | 20 × 40 / 12 | $66.67 |
| One hour | 12 × 66.67 | **$800** |

This comes on top of energy settlement, where the 30 MW deviation already settles at the RT LMP.

| | Turkey, KÜPST | SPP, URD |
|---|---|---|
| Measured against | The plant's own plan, BUDÜP | SPP's dispatch setpoint |
| Interval | Settlement period | 5 minutes |
| Tolerance | m × BUDÜP, for example 15% for wind | 5% of limit, capped at 5 to 20 MW, or 10% if 50 MW or less |
| Price base | max(750, PTF, SMF) × n, for example n = 0.05 | Absolute value of LMP, in full |
| Money goes to | Zero-balance pool, per the baseline | Load, by load ratio share |
| Public | Not published, computed | Not published |

- **Revenue neutrality (Turkish: Sıfır Bakiye):** RtRnuHrlyAmt = −ΣRtRnuSppDistRate_d × RtSlHrlyQty. The rate is the daily revenue inadequacy divided by daily market quantity. Quantity is generation, load, interchange and cleared virtuals, all positive **[P]** — same, 2.10. Illustrative: $90,000 of inadequacy over 3,000,000 MWh of activity gives $0.03/MWh, so a 1,000 MWh participant pays $30.
- **Make-whole (Turkish: Fark Tutarı):** resources committed by SPP are guaranteed DA revenue at least equal to offer cost **[P]** — [Protocols 121, 4.3.1.3](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip)

#### 7. ERCOT offer caps and peaker net margin

- Peaking Operating Cost: POC = 10 × the gas price index, $/MWh. Peaker Net Margin: PNM = Σ[(RTEP − POC) × (minutes in interval / 60)] for intervals with RTEP − POC > 0, from 1 January, posted daily **[P]** — [16 TAC §25.509](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509)
- Caps, corrected 2026-12-28: day-ahead offers are capped at HCAP, $5,000/MWh, and real-time offers at $2,000/MWh. The $5,000 is also the VOLL that caps the system price. Each year starts at HCAP. Once PNM passes three times the cost of new entry ($315,000/MW), the day-ahead cap and the VOLL fall to LCAP, $2,000/MWh, from the second day after the crossing to year-end **[P]** — [Nodal Protocols Section 4](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx) (2026-12-01), 4.4.11 and 4.4.11.1(3), pp. 4-78 to 4-79, read 2026-12-28 from another network, because ercot.com refuses this one. The Emergency Pricing Program, in force since 2025-12-05, also lowers both to $2,000: it starts after a total of 12 hours at or above $5,000 within a rolling 24 and lasts at least 24 hours **[P]** — same, 4.4.11(1)(a)(i), pp. 4-76 to 4-77. ERCOT reports these in NP4-791-CD, Day-Ahead and Real-Time System Wide-Offer Caps **[P]** — [Release Notes](https://developer.ercot.com/applications/pubapi/relnotes/)

Illustrative: gas index $3 gives POC $30. One 15-minute interval at RTEP $330 adds (330 − 30) × 15/60 = **$75/MW** to PNM. An interval at $25 adds nothing.

The Cornell copy of §25.509, with last listed amendment effective 2023-12-20, still mentions the operating reserve demand curve, which the market monitor says was retired **[P]**. The legal text may lag the market design, or Cornell's copy may. Turkish comparison: AFL is an administered number set by EMRA, while HCAP and LCAP are rule-based and year-specific.

#### 8. ERCOT disclosure triggers

- Per 16 TAC §25.506(c)(2): if a clearing price exceeds 50 × gas index, offers at or above that value are posted at D+7 **[P]** — [§25.506](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506). Illustrative: gas at $3 gives a $150 trigger.
- NP3-987-EX "7-Day Event Trigger Posting" looks like this report, by name **[P for name, inference for link]** — [Release Notes](https://developer.ercot.com/applications/pubapi/relnotes/)

#### 9. ERCOT real-time price structure after RTC+B

- "two distinct prices were added to the LMP to determine settlement prices": the ORDC adder, replaced by ASDCs, and the Reliability Deployment Price Adder, which stays **[P]** — [ERCOT IMM 2025 report](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf), Appendix, section on RDPA.
- RDPA is now separate for energy and each AS. "The real-time market is run in two instances: one based on realized operating conditions and one counterfactual, as if no reliability actions had been taken. The AS RDPA is the difference in MCPCs for each AS product between these two runs." **[P]** — same.
- Illustrative: Non-Spin MCPC 12 actual and 40 counterfactual gives AS RDPA **$28/MW**.
- ASDCs "effectively replace the ORDC price adder" **[P]** — same. Corrected 2026-12-28: above 3,000 MW of reserves the up-reserve ASDCs together make up the Aggregate ORDC, a fixed curve that runs until its price falls to $0.01. That is at 10,702 MW with a VOLL of $5,000 and at 10,749 MW with $2,000. It does not end at the 10,000 MW the monitor gives. Every step above the AS Plan goes to the Non-Spin curve, so RTC buys extra Non-Spin **[P]** — [Nodal Protocols Section 4](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx) (2026-12-01), 4.4.12(4), (6) and (7), pp. 4-80 to 4-84, read 2026-12-28 from another network, because ercot.com refuses this one. The formula is in `12-calc-reserves-scarcity-as.md`.
- RT 15-minute adders report: `RTRDPA`, `RTRDPRU`, `RTRDPRD`, `RTRDPRRS`, `RTRDPECRS`, `RTRDPNS` **[P]** — [EWS message](https://developer.ercot.com/applications/ews/Market%20Information%20Messages/RT%2015-Minute%20Price%20Adders/). SCED adders report also carries `SystemLambda`, `RTRDPA` variants, `RTRRUC`, `RTRRMR`, `RTDNCLR`, `RTDERS`, DC tie and `RTBLT*` fields, `RTOLLSL`, `RTOLHSL`, `RTDLL` **[P]** — [EWS message](https://developer.ercot.com/applications/ews/Market%20Information%20Messages/RT%20SCED%20Price%20Adders/). Field meanings are not defined on those pages.
- ORDC's size in its last year: active 57 hours in 2025, and under $0.02/MWh of the average energy price **[P]** — [ERCOT IMM 2025 report](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- ERCOT AS durations and shortage pricing are in that report's Tables A1 and A3. Their figures did not survive text extraction, so I do not quote them.

### Inferences
- **Layer test, from the baseline.** Turkey's three layers were cleared, administered and tariff formula. In SPP, layer two collapses into the optimizer (SMF becomes RTBM LMP), and layer three shrinks to neutral uplift allocation plus the URD charge. In ERCOT, adders add an administered element on top of LMP. I found no price wedge like k and l in SPP, and could not check ERCOT.
- **URD and KÜPST push in different directions.** KÜPST rewards a good forecast of your own plant, so it creates a forecasting business. URD rewards following SPP's instruction, so it is mainly a control issue. Per MWh URD is much harsher at the same price (full LMP against n = 0.05), but its tolerance applies to a dispatch signal refreshed every 5 minutes.
- **eptr2's cost calculators do not port.** A US equivalent would compute DA and RT settlement, uplift rates and congestion exposure rather than imbalance penalties. The rule table per market is still the moat.
- **Battery revenue shifts with these rules.** AS RDPA and duration limits are new revenue terms that any ERCOT storage model must carry.

### Gaps
Update 2026-12-28, Protocols of 2026-12-01. The Resource Node price is the weighted average of SCED LMP plus the energy RDPA, with a floor of −\$251/MWh ([6.6.1.1, p. 6-139](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx)). The Load Zone price is in 6.6.1.2, p. 6-142, and metered load settles on a second, energy-weighted price (6.6.3.2, p. 6-182). The energy RDPA is the positive difference between pricing-run and dispatch price (6.5.7.3.1(2)(o) and (p)). The ASDC is confirmed too (note 12). The hub price, losses and the deviation charge below are still unread.

The list as first written, from memory, and **not to be quoted as fact**. All sit in Protocols Sections 4, 6 and 9 and could not be read from here: [Section 4](https://www.ercot.com/files/docs/2024/06/28/04-080126_Nodal.docx), [Section 6, version 08/28/26](https://www.ercot.com/files/docs/2024/06/28/06-082826_Nodal.docx), [Section 9](https://www.ercot.com/files/docs/2023/06/01/09-080126_Nodal.docx).
- RT Settlement Point Price at a Resource Node as the time-weighted average of SCED LMPs over the 15 minutes, plus adders.
- Hub price as a simple average of hub bus prices.
- Load Zone price weighted by State Estimator load.
- ERCOT's LMPs having no marginal loss component, with losses allocated separately. Consistent with the absence of an MLC column, but not confirmed.
- ERCOT's "Base Point Deviation Charge" as the nearest item to KÜPST.
- RTM settlement as RT SPP × (metered − DAM − trades), the same structure as SPP.
- ASDC construction method and RDPA formula for energy.

Also unresolved:
- **Which SPP resources are exempt from URD.** Protocols point to Tariff Attachment AE Section 6.4.1.1, which I did not read. It decides whether wind and solar face this charge at all, so the KÜPST comparison for renewables is open.
- Whether Settlements Guide 3.3a (2026-10-21) is in force. The "a" suffix may mean a future-effective variant, and version 3.1 also exists. Sections 2.6.1 and 2.7.1 are quoted from 3.3a.
- Sign conventions in 2.7.1 and the full RNU inputs were not traced.

## ERCOT publishes unit-level data after a lag: how close is that to KGÜP and UEVM, and what exactly is published?

### Takeaway
It is the closest US match found here for UEVM and goes well beyond EPTR on offers, but it is a weak match for KGÜP. ERCOT publishes named, 15-minute metered output per resource at D+60, comparable to UEVM's M+1 in content and even finer. Its COP (the KGÜP analogue) is public only after 60 days and carries status and limits rather than an hourly MW plan. Turkey's advantage is timing: its plans are public before delivery.

### Cited Findings

**The legal schedule** **[P]** — [16 TAC §25.506](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506):

| When | What | Form | Likely reports (my link, by name) |
|---|---|---|---|
| D+2 | Offer curves for energy and each AS, self-arranged services, resource output, DSR load and output, actual load, energy bid curves, cleared bids and load | Aggregated, by settlement interval and area | NP3-910-ER, NP3-911-ER, NP3-906-EX, NP3-907-EX, NP3-908-ER, NP3-909-ER |
| D+3 | Highest-priced offer selected or dispatched per interval, with entity name | Entity-specific | NP3-915-EX, NP3-914-EX, NP3-916-EX, NP3-257-EX |
| D+7 | Offers at or above 50 × gas index, if clearing price exceeded it | Entity-specific | NP3-987-EX |
| D+60 | Offer curves, self-arranged AS, resource output, dynamic schedules, State Estimator flows and tap positions | Entity-specific, named | NP3-965-ER, NP3-966-ER, NP3-991-EX |

Report names: **[P]** — [Release Notes](https://developer.ercot.com/applications/pubapi/relnotes/), and **[P-c]** — [ercot.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot.py). ERCOT may release State Estimator data earlier to explain an event, simultaneously to all **[P]** — §25.506(c)(5).

**NP3-965-ER, 60-Day SCED Disclosure.** Files: AS Capability Manual Override, ESR Data in SCED, Generation Resource Data in SCED, HDL and LDL Manual Override Summary, Load Resource Data in SCED, QSE Self Arranged AS in SCED, SCED AS Offer Updates in Operating Period, SCED Energy Offer Curve Updates in Operating Hour, SCED Resource AS Offers, Settlement Metered Net Energy for Generation Resources **[P-a]** — [EMIL snapshot](http://web.archive.org/web/20261022044946/https://www.ercot.com/mp/data-products/data-product-details?id=NP3-965-ER)

- `Generation Resource Data` per SCED run: QSE, DME, Resource Name, Resource Type, Telemetered Resource Status, Output Schedule, HSL, HASL, HDL, LSL, LASL, LDL, Base Point, Telemetered Net Output, AS responsibilities, SCED1 and SCED2 curves, start-up and minimum generation offers, ramp rates, AS capabilities **[P-c]** — [ercot_60d_utils.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot_60d_utils.py). Curves have up to 35 points **[P]** — [OpenAPI spec](https://github.com/ercot/api-specs/blob/main/pubapi/pubapi-apim-api.json)
- `ESR Data` adds SOC, Min SOC, Max SOC, AS awards **[P-c]** — same.
- `Settlement Metered Net Energy`: Interval Time, Interval Number, Resource Name, Interval Value, 15-minute **[P-c]** — same; API filter `resourceCode` **[P]** — [OpenAPI](https://github.com/ercot/api-specs/blob/main/pubapi/pubapi-apim-api.json). The unit was not confirmed.

**NP3-966-ER, 60-Day DAM Disclosure.** Energy Bids and Awards, Energy Only Offers and Awards, Generation Resource Data and AS Offers, Load Resource Data and AS Offers, PTP Obligation Bids and Awards, PTP Obligation Options and Awards, QSE-Specific Self-Arranged AS, AS Only Offers and Awards, ESR Data and AS Offers **[P-a]** — [EMIL snapshot](http://web.archive.org/web/20261022044950/https://www.ercot.com/mp/data-products/data-product-details?id=NP3-966-ER). Generation file columns include Resource Status, HSL, LSL, start-up and minimum generation offers, Awarded Quantity, Energy Settlement Point Price, AS awards and MCPCs, QSE-submitted curve **[P-c]** — [ercot_60d_utils.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot_60d_utils.py)

**NP3-991-EX, 60-Day COP All Updates.** "all iterative Current Operating Plan (COP) submissions where a change has occurred for the operating day" **[P-a]** — [EMIL snapshot](http://web.archive.org/web/20261022044949/https://www.ercot.com/mp/data-products/data-product-details?id=NP3-991-EX). Fields in the 2024 spec: QSE name, resource name, delivery date, hour ending, status, HSL, LSL, high and low emergency limits, Reg-Up, Reg-Down, RRS variants, Non-Spin, submit and update times, cancel flag **[P]** — [OpenAPI](https://github.com/ercot/api-specs/blob/main/pubapi/pubapi-apim-api.json). A COP looks 168 hours ahead, by the CDR schema element `COPforNext168Hours` **[P]** — [CDR XSD](https://github.com/ercot/api-specs/blob/main/cdr/Current_Day_Reports.xsd). NP1-301, 60-Day COP Adjustment Period Snapshot, arrived 2024-08-22 **[P]** — [Release Notes](https://developer.ercot.com/applications/pubapi/relnotes/)

**How close, field by field**

| Turkish item | Published when | ERCOT closest | Published when | Match |
|---|---|---|---|---|
| KGÜP (hourly MWh plan, by unit) | D-1 | COP status and limits; DAM Awarded Quantity by resource | D+60 | **Weak.** Same idea, but no MW plan in COP fields, and 61 days later |
| KGÜP first version (`kgup-v1`) | D-1 | COP All Updates, every revision | D+60 | **Good in content.** ERCOT keeps the whole revision trail |
| KUDÜP | D-1, D from 2027 | Base Point per SCED | D+60 | Moderate. Base Point is an instruction, not a plan |
| EAK (available capacity) | D-1 | HSL by resource | D+60 | Good in content, late. Aggregate available earlier |
| Plant-level `rt-gen` | D+1 | Telemetered Net Output, 5-minute | D+60 | Good, finer, later |
| UEVM | M+1, hourly | SMNE, 15-minute | D+60 | **Very good.** Finer, similar lag |
| DGP offers by plant | Not in the baseline's list | SCED curves, named | D+60 | ERCOT goes further |
| GÖP orders by plant | Not in the baseline's list | DAM offers, named | D+60 | ERCOT goes further |
| Bilateral volumes | Quantity totals | No equivalent found | n/a | No match |

- **What the public can see before delivery is aggregate only:** NP3-763-CD Short-Term System Adequacy Report, NP3-233-CD Hourly Resource Outage Capacity **[P]** — [Release Notes](https://developer.ercot.com/applications/pubapi/relnotes/)
- **SPP publishes nothing at unit level with a name.** Offers are masked after 90 days; generation is by fuel; `Regulation Performance by MP` has "MP names masked" **[P]** — [Data Guide](https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip)

### Inferences
- **ERCOT and EPTR are mirror images.** EPTR is early and shallow on offers; ERCOT is late and deep. A Turkish analyst uses KGÜP to forecast tomorrow. An ERCOT analyst uses 60-day data to learn each resource's behaviour, then forecasts with that model.
- **Over 60 days, named offers are a stronger competitor-analysis base than anything EPTR offers,** and they sit opposite to Turkey's 2027 list, which by the baseline's reading drops organization-level volumes.
- **MW plans may be derivable.** DAM awards plus SCED output come near KGÜP plus actual generation, but only after 60 days.

### Gaps
- Whether a 2026 COP has fields beyond the 2024 spec, such as storage SOC. The EMIL page does not say, and the API spec is older than RTC+B.
- The Disclosure Reports Column Definitions Guide, linked from EMIL, was not reachable.
- Whether §25.506's D+2, D+3 and D+7 map exactly to the reports I linked. I matched by name and timing, with no ERCOT statement.

## For each Turkish data type, what is the closest dataset, its name, granularity and delay?

### Takeaway
Prices, load, renewable forecasts and reserves map well, usually at finer detail than EPTR. Intraday market data, system direction, instruction volumes, party-level bilaterals, YEKDEM, gas and hydro have no public equivalent, usually because the market design has no such object. Plans map only to ERCOT, and late.

### Cited Findings

Sources:
- ERCOT report names **[P]** — [Release Notes](https://developer.ercot.com/applications/pubapi/relnotes/), [OpenAPI spec](https://github.com/ercot/api-specs/blob/main/pubapi/pubapi-apim-api.json); **[P-c]** — [ercot.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot.py), [ercot_api.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot_api/ercot_api.py)
- ERCOT delays **[P-a]** from EMIL for the six cards above, and **[P]** — [§25.506](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506) for disclosure. Otherwise "live" means the report runs on that cadence by name, with no measured lag.
- SPP names, paths and delays **[P]** — [Data Guide v36](https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip), [Settlements guide](https://www.spp.org/Documents/73981/Settlements_Public_Data_Guide_v2.11_20250602.pdf). "None found" means none in the lists I could read. FTP paths start at `ftp://pubftp.spp.org/`.

**Day-ahead market (GÖP)**

| Turkish type (key) | ERCOT | ERCOT grain, delay | SPP | SPP grain, delay |
|---|---|---|---|---|
| PTF (`mcp`) | NP4-190-CD DAM Settlement Point Prices, `/np4-190-cd/dam_stlmnt_pnt_prices`. System level: NP4-523-CD `/dam_system_lambda` | Hourly by node, zone, hub; D-1 after DAM run | DA LMP by Settlement Location, `Markets/DA/LMP_By_Settlement_Loc/`. System level: `SMP` in DA-MC | Hourly by Settlement Location; D-1, after 13:00 CPT |
| K.PTF (`interim-mcp`) | None found. Corrections only | n/a | None public. Dispatch results precede prices but are private | n/a |
| Matched quantity (`dam-clearing`) | NP4-192-CD, NP4-193-CD DAM Total Energy Purchased, Sold. By QSE: NP3-966-ER | Hourly; D-1 by name. By QSE D+60 | DA Market Clearing, `Markets/DA/Market_Clearing/`. Virtual by MOA: `VirtualClearingByMOA/` | Hourly by BAA; D-1 |
| Trade value (`dam-volume`) | None. Quantity × price | n/a | None. Quantity × price | n/a |
| Supply-demand curve (`supply-demand`) | NP3-907-EX 2-Day DAM Energy Curves; NP3-908-ER | Aggregate; D+2 | None. Rebuild from DA-ENERGY-OFFERS | Masked; D+90 |
| Bids, offers (`dam-bid`, `dam-offer`) | NP3-909-ER; NP3-966-ER | Aggregate D+2; named D+60 | `Markets/HistoricalOffers/` DA-ENERGY-OFFERS | Up to 10 price-MW pairs, masked; D+90 |
| Price-independent (`pi-bid`, `pi-offer`) | No dedicated report found | n/a | `Cleared Fixed Demand Bid` in DA-MC | Hourly; D-1 |
| Block (`dam-block-*`) | Multi-Hour Block and Block or Curve indicators in Energy Only Offers | D+60 | None found | n/a |
| Flexible (`dam-flexible-*`) | None found. No such order type seen | n/a | None found | n/a |
| Side payment (`dam-diff`) | Not confirmed | n/a | Make Whole Payment Report; Zonal, Resource Uplift | Daily totals, 36-month rolling |

**Intraday market (GİP)**

| Turkish type | ERCOT | SPP |
|---|---|---|
| `wap`, `idm-qty`, `idm-volume`, `idm-log`, `idm-mm-*`, `idm-ob-qty` | **No public equivalent.** No exchange-run continuous intraday market in EMIL or its IDs that I saw. The nearest process is the Adjustment Period with COP updates | **No public equivalent.** The market has DA, RUC and RTBM. Nearest is RTBM itself |

Reason: position changes run through dispatch and bilateral schedules, not an order book.

**Balancing, imbalance, congestion (DGP)**

| Turkish type (key) | ERCOT | ERCOT grain, delay | SPP | SPP grain, delay |
|---|---|---|---|---|
| SMF (`smp`) | NP6-905-CD `/np6-905-cd/spp_node_zone_hub`; NP6-788-CD `/lmp_node_zone_hub`; NP6-322-CD SCED System Lambda | 15-min; 5-min; live | RTBM LMP by Location, `Markets/RTBM/LMP_By_Settlement_Loc/`; `SMP` in RTBM-MC | 5-min; before interval ends |
| System direction (`smp-dir`) | **None.** No netting concept; each node has its own price | n/a | **None.** Same | n/a |
| PTF, SMF, imbalance (`mcp-smp-imb`) | NP4-190-CD with NP6-905-CD. RT SPP is the imbalance price | As above | DA LMP with RTBM LMP | As above |
| YAL, YAT volumes (`bpm-up`, `bpm-down`) | **No aggregate.** Base Point by resource in NP3-965-ER | D+60 | **None.** Dispatch is private. `Operator Initiated Commitments` is nearest | Daily |
| Instructions (`bpm-orders`) | Base Point, D+60 | 5-min | None | n/a |
| Imbalance quantities (`imb-*`) | **None public** | n/a | **None public.** Determinants on private statements | n/a |
| KÜPST | **None published.** Rule not read, see Gaps above | n/a | **Rule exists, data private.** URD charge, Guide 2.7.40, private statements | 5-min; not public |
| Congestion cost (`congestion-cost`) | NP6-86-CD `/shdw_prices_bnd_trns_const`, NP4-191-CD. No cost total confirmed | By SCED, by DAM hour; live | DA, RTBM Binding Constraints; Congestion by Constraint, `Markets/DA/Congestion_By_Constraint/` | Interval; monthly on the 1st |
| Loss factor (`iskk`) | Not confirmed | n/a | `MLC` column in LMP files | Per node, per interval |
| Zero balance (`zero-balance`) | Not confirmed | n/a | Revenue Neutrality Uplift Report | Per Settlements guide |

**Generation plans and actuals**

| Turkish type (key) | ERCOT | ERCOT grain, delay | SPP | SPP grain, delay |
|---|---|---|---|---|
| KGÜP (`kgup`, `kgup-v1`, `dpp-bulk`) | NP3-991-EX, NP1-301 | Hourly, 168-hour look; D+60 | **None.** Commitments are private | n/a |
| KUDÜP (`kudup`) | NP3-965-ER Base Point, Output Schedule | 5-min; D+60 | None | n/a |
| EAK (`eak`) | NP3-965-ER HSL. Aggregate NP3-233-CD, NP3-763-CD, NP3-162-CD | Unit D+60; aggregate hourly, live | `HRLY-GEN-CAP-BY-FUEL-TYPE`, Capacity of Generation on Outage | Fuel, hourly, D+1; 7-day outlook, daily |
| Generation by source (`rt-gen`) | Fuel mix dashboard; NP3-910-ER | Live; aggregate D+2 | `Operational_Data/Gen_Mix/` GenMix2Hour_SPP, _SWPW | 5-min rolling 2-hour |
| Generation by plant (`rt-gen`, `rt-gen-bulk`) | NP3-965-ER Telemetered Net Output | 5-min; D+60 | **None** | n/a |
| UEVM (`uevm`) | NP3-965-ER SMNE, `/60_sced_smne_gen_res` | 15-min; D+60 | **None.** Meter data is private | n/a |
| Plant investments (`lic-pp-list`) | PG7-200-ER GIS Report | Per project | Interconnection queue, via gridstatus | Per project |

**Consumption and bilateral**

| Turkish type (key) | ERCOT | ERCOT grain, delay | SPP | SPP grain, delay |
|---|---|---|---|---|
| Real-time load (`rt-cons`) | NP6-345-CD `/act_sys_load_by_wzn`, NP6-346-CD `/act_sys_load_by_fzn`, NP6-235-CD System-wide actuals | Hourly by zone; live | `Actual` in OP-STLF; `Operational_Data/HourlyLoad/` | 5-min; hourly by control zone, CF and NC |
| Load forecast (`load-plan`) | NP3-565-CD `/lf_by_model_weather_zone`, NP3-566-CD | 7 days, by model | `Operational_Data/MTLF/`, `/STLF/` | Hourly +7 days; 5-min ±10 min |
| Settlement consumption (`uecm`) | Hourly Load Data, `ercot.com/gridinfo/load/load_hist`, post-settlement | Hourly; not measured | `HOURLY_LOAD-YYYYMM`, rolled up load, not settlement meters | Monthly |
| Eligible, regulated (`st-uecm`, `su-uecm`) | **None.** No such split found | n/a | **None** | n/a |
| Long-term demand | Annual resource adequacy report, five years ahead, [§25.505](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-505) | Annual | Not checked | n/a |
| Bilateral (`bi-long`, `bi-short`, `bi-euas`) | **None found** | n/a | **None.** Bilateral Settlement Schedules are private | n/a |

**Renewables, ancillary, capacity, outages, transmission, reference**

| Turkish type (key) | ERCOT | ERCOT grain, delay | SPP | SPP grain, delay |
|---|---|---|---|---|
| YEKDEM (`ren-*`) | **None.** No equivalent support pool; see Inferences | n/a | **None** | n/a |
| Wind forecast (`wind-forecast`) | NP4-732-CD, NP4-742-CD by region, NP4-442-CD by model; solar NP4-737-CD, NP4-745-CD | Hourly, actual plus forecast | STRF, MTRF, Resource Forecast by Reserve Zone | 5-min +4 h; hourly +144 h; hourly +7 days |
| Reserve price (`anc-pfk`, `anc-sfk`) | NP4-188-CD DAM; NP6-331-CD, NP6-332-CD RT | Hourly; 15-min; SCED | `DA-MCP`, `RTBM-MCP` | By Reserve Zone; hourly, 5-min |
| Reserve quantity (`anc-pf-qty`, `anc-sf-qty`) | NP4-33-CD AS Plan, NP4-532-CD, NP3-911-ER | Hourly; D+2 | `DA-MC`, `RTBM-OR`, `DAMKT-REGCLEAR`, `RTBM-REGCLEAR` | Hourly, 5-min |
| Capacity mechanism | **None.** ERCOT is "an energy-only market" per the [IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) | n/a | **None found** in guide. Capacity Obligation is operational | n/a |
| Plant outages (`mms`) | NP1-346-ER Unplanned Resource Outages Report, NP3-233-CD | Report cadence unconfirmed; hourly total | Capacity of Generation on Outage | By fuel, 7-day, not named |
| Distribution outages | **None** | n/a | **None.** Transmission only: Transoutage | Throughout day |
| Interconnector limits (`line-capacities`) | NP3-765-CD Approved DC Tie Schedules | Not confirmed | OASIS; `DA-DC-TIEFLOW`, `RT-DC-TIEFLOW`, new in v36 | Hourly; 5-min, D+1 |
| Cross-border schedule (`nominal-capacity`) | NP3-765-CD | Not confirmed | `Tie_Flow_Historical`, TieFlows, with NSI and NAI | Monthly; rolling |
| Participants, units (`market-participants`, `gen-org`, `gen-uevcb`, `pp-list`) | NP4-160-SG, NP3-988-ER | Ad hoc | `MP_AO_TC_Mapping.csv`, `SL_to_Pnode_to_Zone_with_Area.csv`, `Hub_Definitions.csv` | Mapping files |
| EIC codes (`eic-*`) | **None.** No such scheme | n/a | **None.** `SL_EIR_Mapping.csv` for tag source and sink | n/a |

**Derivatives, gas, certificates, hydro**

| Turkish type | ERCOT | SPP |
|---|---|---|
| VEP (`vep-*`), VİOP | **No power futures on the ISO platform.** Nearest are Congestion Revenue Rights, with an auction schema at [api-specs/crr](https://github.com/ercot/api-specs/tree/main/crr). NP7-8xx IDs are in EMIL; names unconfirmed | **None.** Nearest are TCRs: `TCR/` results, clearing prices, reference prices |
| Gas (`ng-*`) | **None.** Not operated by ERCOT | **None** |
| YEK-G (`yek-g-*`) | Texas REC program, Protocols Section 14, [developer page](https://developer.ercot.com/applications/rec/rec/). Page not read, so its data content is unknown | **None** |
| Dams (`dams-*`) | **None** | **None.** Hydro appears only as a fuel in generation mix |

**US datasets with no EPTR equivalent, worth adding to a mapping**
- Shadow prices per constraint, binding constraints.
- LMP components (SPP).
- Multi-day price forecasts, `MDFC-LMP-SL` (SPP).
- Scarcity curves (SPP) and ASDCs (NP4-212-CD).
- RTD indicative prices (ERCOT).
- Named offer curves (ERCOT).
- State Estimator snapshots.
- Virtual trades by zone (SPP, `DA-VC`).

### Inferences
- **YEKDEM has no pool to map to** because US support runs through federal tax credits and state programs rather than a market-operator cost pool. This comes from my general knowledge, not a source read here.
- **"No public equivalent" means different things.** For GİP and system direction, the object does not exist. For bilaterals and meters at SPP, it exists but is private. For EAK and KGÜP at ERCOT, it exists and is delayed. A mapping table should keep those three apart.
- **Nodal detail replaces plans as the spatial signal.** The baseline predicted this, and the table agrees: LMP, MCC and shadow prices carry what KGÜP and DGP imply in Turkey.

### Gaps
- Exact delay for reports tagged live. No lag could be measured from here.
- NP4-192-CD and NP4-193-CD granularity, and the content of the NP7-8xx family.
- Whether ERCOT's public MIS publishes a RENA, uplift or congestion rent total. Not in lists I could read, though EMIL's 208 IDs include many I could not open.

## What changed in 2025 and 2026, including RTC+B and the SPP RTO West expansion?

### Takeaway
ERCOT's RTC+B on 2025-12-05 was a major data break: 28 products added to the Public API plus 5 historic-only ones, a set of retired endpoints, and a new price structure. SPP's 2026-04-01 expansion added a second balancing area, put a BAA key in most files, and ended WEIS. Any multi-year pipeline in either market has a schema break at those dates.

### Cited Findings

**ERCOT timeline**

| Date | Change | Evidence |
|---|---|---|
| 2025-04-24 | API 2025-R4: historic-only NP6-792-ER, NP6-793-ER adders; NP1-346-ER Unplanned Resource Outages; NP4-765-ER ESR Integration | [P] [Release Notes](https://developer.ercot.com/applications/pubapi/relnotes/) |
| 2025-05-29 | ESR Public Data API launched | [P] same |
| 2025-12-05 | **RTC+B go-live:** SCED co-optimizes energy and AS; ESR single model with SOC; ORDC ended | [P] [IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf), [Release Notes](https://developer.ercot.com/applications/pubapi/relnotes/); [S] [Yes Energy](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb) |
| 2025-12-05 | ESR 4-second feed stopped; battery charging MW excluded from demand | [P] [issue 121](https://github.com/ercot/api-specs/issues/121) |
| 2026-02-03 | Last runs of 60-day SASM and DSR files for 2025-12-04 data | [P] [Deprecation Notices](https://developer.ercot.com/applications/pubapi/deprecation-notices/) |
| 2026-06-24/25 | EWS: `LLCM` added to `AS_TYPE` | [P] [EWS revisions](https://developer.ercot.com/applications/ews/Document%20Revisions/) |
| 2026-07-30 | EWS 2026-R7: `RTDLL` added to adders; `RTORPA` columns removed from SOG corrections; `DSTFlag` became `RepeatedHourFlag` | [P] same |
| 2026-06 to 2026-08 | Public API row-store gaps, reported fixed 2026-10-15 | [P] [issue 146](https://github.com/ercot/api-specs/issues/146) |
| 2026-08-28 (corrected 2026-12-28 from ERCOT's NPRR pages; the changelog says 08-27) | Uncapped prices published with capped ones under NPRR1290 and NPRR1323; uncapped corrections from 2026-09-01. They differ only above Value of Lost Load | [S] [gridstatus CHANGELOG](https://github.com/gridstatus/gridstatus/blob/main/CHANGELOG.md); [P] commit "2026-R8 Changes for NPRR1290/NPRR1323" in [api-specs](https://github.com/ercot/api-specs/commits/main/) |
| 2027-01-28, planned | NPRR1188: `EnergyBidCurve` for Real-Time and DAM, replacing `RTMEnergyBid` | [P] [EWS revisions](https://developer.ercot.com/applications/ews/Document%20Revisions/) |

**RTC+B data products** **[P]** — [Release Notes 2025-R11](https://developer.ercot.com/applications/pubapi/relnotes/)
- New on API: NP3-763-CD, NP3-764-CD, NP3-906-EX, NP3-907-EX, NP3-908-ER, NP3-909-ER, NP3-914-EX, NP3-915-EX, NP3-987-EX, NP4-192-CD, NP4-193-CD, NP4-19-CD, NP4-212-CD, NP4-412-CD, NP4-532-CD, NP4-791-CD, NP5-525-CD to NP5-528-CD, NP6-323-CD to NP6-325-CD, NP6-327-CD to NP6-329-CD, NP6-331-CD, NP6-332-CD. Not all are new datasets; some existed on MIS and only joined the API.
- New artifacts: NP3-911-ER `2d_agg_dam_as_offers_*` and `2d_cleared_dam_as_nspnm`; NP4-197-M `rtm_price_corrections_mcpc_spp`, `_mcpc_sced`, `_soglmp`.
- Historic-only: EIA-930-ER, NP3-988-ER, NP6-794-ER to NP6-796-ER.
- A vendor count is 25 new, 28 modified, 17 retired, "over 100 ERCOT reports impacted" **[S]**. I could not reach ERCOT's notice M-B110525-03, which likely holds the list.

**RTC+B retirements** **[P]** — [Deprecation Notices](https://developer.ercot.com/applications/pubapi/deprecation-notices/)
- `np3-910-er/2d_agg_dsr_loads`; `np3-911-er/2d_agg_as_offers_*` (replaced by `2d_agg_dam_as_offers_*`); `np3-965-er/60_sced_dsr_load_data`; `np3-990-ex` (60-Day SASM); `np4-179-cd/total_as_service_offers`.

**Schema traps from RTC+B**
- NP6-323-CD kept its ID and changed its name to "Real-Time Price Adders by SCED Interval" **[P]** — [Release Notes](https://developer.ercot.com/applications/pubapi/relnotes/). In the client, the same report type 13221 is used for two column layouts: "Adders and reserves stopped being published on December 5" and "Adders only started being published on December 5" **[P-c]** — [ercot.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot.py)
- `RTORPAOriginal` and `RTORPACorrected` were removed from the SOG correction report in 2026-R7 **[P]** — [EWS revisions](https://developer.ercot.com/applications/ews/Document%20Revisions/)
- Storage changed resource type: old files have separate generation and load rows, and new files have `ESR` rows with negative output possible **[S]** — [Yes Energy](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb); `ESR Data` is listed in both 60-day products **[P-a]**.
- Load series: charging MW is excluded from demand after go-live **[P]** — [issue 121](https://github.com/ercot/api-specs/issues/121)
- A vendor split its AS dataset in two at this date for the same reason **[S]** — [gridstatus CHANGELOG](https://github.com/gridstatus/gridstatus/blob/main/CHANGELOG.md)
- Early results: fewer shortages, 80% fewer RUC commitments than the same months a year earlier, and 42% of post-go-live RUC commitments fell in Winter Storm Fern **[P]** — [IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- Dispatchable Reliability Reserve Service, updated 2026-12-28: the PUCT approved NPRR 1309, which creates it, on 2026-07-09. It is not in force. It applies upon system implementation, a project of 20 to 30 months **[P]** — [PUCT Report, 2026-07-09](https://www.ercot.com/files/docs/2026/07/11/1309NPRR-35-PUCT-Report-070926.docx) and [status page](https://www.ercot.com/mktrules/issues/NPRR1309), read 2026-12-28 from another network, because ercot.com refuses this one.

**SPP timeline**

| Date | Change | Evidence |
|---|---|---|
| 2025-05-30 | Settlements guide v2.11: East and West columns, new East/West reports, Pre-RTOE RNU report | [P] [Settlements guide](https://www.spp.org/Documents/73981/Settlements_Public_Data_Guide_v2.11_20250602.pdf) |
| 2026-02-01 | Data Guide v34: all reports updated for expansion; active in test 2026-02-01, in production at go-live. Effective Limits file merged into RTBM Binding Constraints. Estimated Prices and ACE added | [P] [Data Guide](https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip) |
| 2026-02-19 | v35: Hourly Load gains Balancing Area Name and Forecast Area Type, CF or NC | [P] same |
| 2026-04-01 | **RTO expansion live; WEIS discontinued.** First RTO with services across two interconnections | [P] [RTO Expansion](https://www.spp.org/western-services/rto-expansion/), [WEIS](https://www.spp.org/western-services/weis/) |
| 2026-07-17 | Protocols v119, RR655, RR670, RR720; "Settlement User Guide" renamed "Settlements Calculation Guide" | [P] [Protocols](https://www.spp.org/Documents/77252/Integrated%20Marketplace%20Protocols%20119%20-%20Active%20Version.zip) |
| 2026-09-17 | Data Guide v36: DC Tie Flow and Regulation Clearing reports for DA and RTBM | [P] [Data Guide](https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip) |
| 2026-10-21 | Settlements Calculation Guide 3.3a | [P] [Guide](https://www.spp.org/Documents/78119/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.3a.zip) |
| 2027-10, target | Markets+ go-live | [P] [Markets+](https://www.spp.org/western-services/marketsplus/) |

**RTO West detail**
- Adds the Western Area Colorado Missouri (WACM) and WAPA Upper Great Plains West (WAUW) balancing authorities, separated from the East by DC ties **[P]** — [QSOM Summer 2026](https://www.spp.org/Documents/78052/SPP%20MMU%20QSOM%20Summer%202026.pdf)
- Seven states: Arizona, Colorado, Montana, Nebraska, New Mexico, Utah, Wyoming. Named entrants include Basin Electric, Colorado Springs Utilities, Deseret, MEAN, Platte River, Tri-State, and three WAPA regions **[P]** — [RTO Expansion](https://www.spp.org/western-services/rto-expansion/)
- Summer 2026 size and prices: West average load 3,435 MW, peak 5,049 MW; West DA $42.32/MWh, RT $43.98/MWh; East DA $37.26/MWh, RT $35.82/MWh; West gas hub Cheyenne $2.04/MMBtu; West generation 32% coal, 23% hydro, 14% wind **[P]** — same.
- Data keys: BAA values `SPP` and `SWPW`; West hubs in the sample include `SWPW_HUB`, `LAP_HUB`, `CRSP_HUB`; Reserve Zone 21 is West **[L, computed]**. West generation history starts at `2026-04-01T06:05:00Z`, in `GenMix365_SWPW.csv` **[P]**, and in client code **[P-c]** — [spp.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/spp.py)
- DC ties get their own shadow prices, in `DA-DC-TIEFLOW` and `RT-DC-TIEFLOW`, with `DIRECTION` such as `EW`. A West DC Tie TCR product exists **[P]** — samples, [Settlements Guide](https://www.spp.org/Documents/78119/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.3a.zip)
- Reserves differ: East is in SPP's Reserve Sharing Group; West is in the Northwest Power Pool's **[P]** — [Protocols 121, 4.4.3.5](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip)
- Client warning: East and West rolling files can be one interval apart, so summing them needs an intersection on time **[P-c]** — [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/main/CHANGELOG.md)

### Inferences
- **Pipelines need a market-design calendar,** the same idea as eptr2's dated regulation periods (`pre_2026`, `26_01`, `26_02`): for ERCOT a pre and post 2025-12-05 regime, for SPP pre and post 2026-04-01.
- **"SPP" no longer means one area.** Column `BAA` must be part of every key. A system-wide sum across BAAs is now a sum across two interconnections with separate energy prices.
- **The ERCOT API release page stops at December 2025,** though new artifacts clearly shipped in 2026. Treat `GET /` as the real catalogue.

### Gaps
- ERCOT's full RTC+B market notice list, since `www.ercot.com/services/comm/mkt_notices/` is blocked.
- What `RTDLL` and `LLCM` stand for.
- SPP file-level dates when each report first carried West rows in production.
- Which former WEIS participants went elsewhere, and what happens to WEIS history files.

## ERCOT sits largely outside FERC: what does that mean for its data rules?

### Takeaway
ERCOT's transparency rules are Texas rules. PUCT Substantive Rule §25.506 sets a dated publication schedule that names resources and entities, which makes ERCOT's disclosure more like a legal list than a tariff term, and in spirit close to EMRA's decisions. SPP's rules sit in a FERC tariff, its offers stay masked, and late price corrections need FERC approval.

### Cited Findings
- The Federal Power Act applies "to the transmission of electric energy in interstate commerce and to the sale of electric energy at wholesale in interstate commerce" **[P]** — [16 USC §824(b)](https://www.law.cornell.edu/uscode/text/16/824)
- A law-firm note states: "the Electric Reliability Council of Texas ('ERCOT') is outside FERC's jurisdiction", so a 2026 FERC large-load order does not apply there **[S]** — [Bracewell](https://www.bracewell.com/resources/ferc-issues-show-cause-order-on-large-load-interconnection-reforms-to-support-data-centers-and-advanced-manufacturing/)
- ERCOT's data duties come from state rule: "To increase the transparency of the ERCOT-administered markets, ERCOT must post the information required in this section at a publicly accessible location on its website. In no event will ERCOT disclose competitively sensitive consumption data." **[P]** — [16 TAC §25.506(a)](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506)
- EMIL cites both Protocols and the rule: "PUCT Substantive Rule §25.506" on NP3-965-ER and NP3-966-ER **[P-a]** — [EMIL snapshot](http://web.archive.org/web/20261022044946/https://www.ercot.com/mp/data-products/data-product-details?id=NP3-965-ER)
- Offer caps are also state rule: [16 TAC §25.509](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509) **[P]**. Forced-outage reporting duties are in §25.506(d) **[P]**.
- The PUCT also directs market programs by rule, for example 16 TAC §25.520 of February 2026 **[P]** — [IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- ERCOT's rulebook changes through NPRRs, seen in `NPRR1188`, `NPRR1290`, `NPRR1323` **[P]** — [EWS revisions](https://developer.ercot.com/applications/ews/Document%20Revisions/). SPP's change through Revision Requests (`RR655` and others) inside a FERC tariff **[P]** — [Protocols 121](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip)
- SPP data content shows the FERC link: Uplift and Operator Initiated Commitment reports exist because of "FERC Order 844" **[P]** — [Settlements guide](https://www.spp.org/Documents/73981/Settlements_Public_Data_Guide_v2.11_20250602.pdf), [Data Guide](https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip). Late price corrections need "Commission approval" **[P]** — [Protocols 121, 7.2.1.1](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip)

| Item | ERCOT | SPP | Turkey |
|---|---|---|---|
| Regulator of data rules | PUCT | FERC, through the SPP Tariff | EMRA |
| Instrument | 16 TAC §25.506, Nodal Protocols | Tariff Attachment AE, Market Protocols | Regulation RG 33168, Decision 14968 |
| Offers | Named, D+60; aggregate D+2 | Masked, D+90 | Not in the baseline's list by plant |
| Plans | D+60 | Not public | D-1 |
| Meter by unit | D+60 | Not public | M+1 |
| Change route | PUCT rule, NPRR, ERCOT board | FERC filing, Revision Request | Board decision |

### Inferences
- **Texas chose transparency by delay, with names.** SPP chose masking. Turkey chose early plans, and its 2026 Regulation Art. 6(4) leans toward protecting identity. Three different answers to the same trade-off.
- **FERC-wide reforms do not reach ERCOT automatically.** A US comparison that assumes one federal data standard would be wrong for this market.
- **For a Turkish regulator-minded reader, §25.506 is the closest US analogue to Decision 14968:** a dated list in a legal text, though much shorter.

### Gaps
- FERC's own statement was not reachable: `ferc.gov` returned 403 here. The statement of exclusion is secondary. The legal basis for "largely" (DC ties, FPA sections 210 and 211 orders) was not checked.
- `puc.texas.gov` returned 403, so §25.506, §25.505 and §25.509 were read from Cornell LII, which says it updates quarterly. Check for 2026 amendments.
- PURA Chapter 39 at `statutes.capitol.texas.gov` loaded as a JavaScript shell with no text, so the statutory basis was not read.
- ERCOT Protocols Section 1.3 (Protected Information) and Section 12 (Market Information System) are blocked. EMIL cites NP1.3.1.4(2)(c) for the COP.
- Any FERC rule on SPP's offer masking period. I did not read the source of the 90-day rule, only the guide's statement.
