# PJM and MISO market data systems, mapped to EPTR

State of knowledge as of 2026-11-01. Companion to `00-baseline-eptr2.md`, which holds the Turkish side.

Evidence tags, same as the baseline. **[P]** confirmed by a primary source I read: an operator manual, guide, web page, data file or tariff text. **[L]** confirmed by my own live test on 2026-11-01. **[S]** secondary, including third-party source code. Lines under "Inferences" are my reasoning, not sourced fact. "Illustrative" means the inputs are invented and only the rule is sourced. Any arithmetic marked "checked" is mine.

Test conditions. All tests ran between 18:14 and 18:50 UTC with Python `urllib`, no account, no key, no credentials, no email address. The machine clock was UTC+3, and I did not independently confirm the network location. About 300 requests in total, including document downloads and about 60 small metadata queries to MISO's site search, so more than the "few" the brief asked for. The heaviest data calls were one 25 MB call to MISO's rolling price feed and one 3.5 MB partial read. `www.misoenergy.org` returned HTTP 429 after short bursts, so I slowed down. A timeout below means only "no answer from this network". It does not prove blocking.

Delay notation follows the baseline: D is the operating day (Turkish G), so D-1 is the day before, and M+1 the month after. EPT is US Eastern Prevailing Time (EST or EDT by season). EST is fixed UTC-5. HE is hour ending, so HE1 covers 00:00 to 01:00.

Terms a Turkish reader will need:

| US term | Meaning | Nearest Turkish concept |
|---|---|---|
| Day-Ahead Market (DA, DAM) | Next-day clearing with a full network model | GÖP, but priced by node, not one national price |
| Real-Time Market (RT) | 5-minute dispatch and price | SMF and DGP together, with no separate imbalance price |
| LMP | Locational Marginal Price, $/MWh at one node | PTF (DA) or SMF (RT), by location |
| Pnode (PJM), CPNode and EPNode (MISO) | Pricing location IDs | Loosely UEVÇB, but a place on the grid, not a licensed unit |
| Hub | Fixed-weight average of node prices, used for trading | No equivalent, because Turkey has one price |
| INC, DEC, UTC, virtual | Purely financial DA position that settles against RT | No equivalent |
| Uplift: Operating Reserve credits (PJM), RSG (MISO) | Make-whole payment to units committed by the operator | Fark Tutarı, in spirit |
| FTR, ARR | Tradable right to DA congestion revenue between two nodes | No equivalent |
| RPM (PJM), PRA (MISO) | Capacity auctions | Kapasite Mekanizması, but cleared by auction |
| Bilateral transaction | Physical or financial trade between two parties | İkili Anlaşma |
| Resettlement S14, S55, S105 (MISO) | Scheduled recalculation of a past day | GDDK, on a fixed calendar |

## What public data systems does each operator run?

### Takeaway
PJM runs one public data store, Data Miner, on a documented REST API that needs a free key tied to a PJM account. MISO runs three channels: static files on `docs.misoenergy.org` and a JSON feed on `public-api.misoenergy.org`, both open with no key, plus a keyed Data Exchange that MISO says it does not offer outside the US without IP whitelisting. The MISO "real-time data broker" named in the brief is retired: since 2025-12-12 its URL returns a stub. From this network the open MISO channels worked, while PJM's API and MISO's Data Exchange both returned 403.

### Cited Findings

#### Live test log **[L]**

| Request | Result |
|---|---|
| `GET https://dataminer2.pjm.com/`, `/list`, `/feed/da_hrl_lmps`, `/feed/da_hrl_lmps/definition` | 200, the same 1,467-byte single-page app shell for every path, `Last-Modified` 2026-06-10 |
| `GET https://api.pjm.com/api/v1/da_hrl_lmps?rowCount=1&startRow=1`, no key, two user agents | 403, `Server: rdwr`, an HTML page with a transaction ID, not the API's own error |
| `GET https://apiportal.pjm.com/` | 200, page title "Home - PJM API Portal" |
| `GET https://apiportal.pjm.com/developer/apis?api-version=2022-04-01-preview` | 200, `{"value":[],"nextLink":null}`, so nothing is listed to guests |
| `GET https://dataviewer.pjm.com/dataviewer/pages/public/lmp.jsf`, `load.jsf` | 200, guest mode, "As of 11.1.2026 13:43 EST" |
| `edart.pjm.com`, `marketsgateway.pjm.com`, `exschedule.pjm.com`, `oasis.pjm.com`, `tools.pjm.com`, `emergencyprocedures.pjm.com`, `dataminer.pjm.com`, `dataviewer.pjm.com/` | Timed out at 12 to 25 seconds |
| `markets.pjm.com`, `markets.misoenergy.org`, `markets.midwestiso.org` | No DNS record. I guessed these names, so this proves nothing about the real tools |
| `GET https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025.shtml` | 200. The `reports/reports.shtml` path in older links is 404 |
| `GET https://gats.pjm-eis.com/gats2/PublicReports/RenewableGeneratorsRegisteredInGATS` | 200, "Report includes all data up to 11/1/2026 1:00:00 AM" |
| `GET https://api.misoenergy.org/MISORTWDDataBroker/DataBrokerServices.asmx?messageType=getlmpconsolidatedtable&returnType=json` | 200, `{"error": "no data", "See": "https://www.misoenergy.org/markets-and-operations/rtdataapis"}`. `getfuelmix` gave the same |
| `GET https://public-api.misoenergy.org/` | 200, an HTML index of 38 links, all `/api/...` |
| `GET https://public-api.misoenergy.org/api/MarketPricing/GetLmpConsolidatedTable` | 200, 144,446 bytes, `RefId` "01-Nov-2026 - Interval 13:25 EST" at 13:26 EST, 318 nodes, blocks `FiveMinLMP`, `HourlyIntegratedLMP`, `DayAheadExAnteLMP`, `DayAheadExPostLMP` |
| `.../api/MarketPricing/GetRealTimeFiveMinExPost/Current` | 200, 2,628 rows for interval 13:20 at 13:26 EST |
| `.../GetRealTimeFiveMinExPost/Rolling` | 200, 25.0 MB, 18 seconds, 404,712 rows across 154 intervals of today |
| `.../api/FuelMix`; `/api/GenerationOutages/GetGenerationOutagesPlusMinusFiveDays`; `/api/BindingConstraints/RealTime`; `/api/RealTimeRSGCommitments/` | 200. `TotalMW` 70,501; 11 days of Planned, Unplanned, Forced, Derated; one constraint at −54.79 with `PC1` 2000; two commitment rows, `NUM_RESOURCES` "3 or less" |
| `GET https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv` | 200, 1.2 MB, `Last-Modified` 2026-10-31 18:04:44 GMT, 2,628 nodes, 24 hour columns on the US clock-change day |
| `.../20261027_rt_lmp_final.csv`, `.../20261028_rt_lmp_final.csv`, `.../20261027_rt_lmp_prelim.csv` | 200, 404, 404 |
| `.../20261026_5MIN_LMP.zip` | 200, 46.1 MB |
| `.../20260801_da_co.zip` | 200, posted 2026-10-30, masked unit codes |
| `POST https://www.misoenergy.org/api/find/Optics_Models_Find_MarketReportItem/_search` | 200, the site's own search index, 78,781 items: 70,597 active, 8,102 archived, 82 reader's guides |
| `https://data-exchange.misoenergy.org/`, `https://apim.misoenergy.org/pricing/v1/...` | Python TLS check failed with the `certifi` bundle and `/etc/ssl/cert.pem`. With Homebrew's OpenSSL bundle: 403 from `Microsoft-Azure-Application-Gateway/v2`, even on the home page |
| `https://www.oasis.oati.com/MISO/` | Timed out |

#### PJM system cards

**1. Data Miner (formerly Data Miner 2), PJM Interconnection**
- **URL:** [UI](https://dataminer2.pjm.com/list), API root `https://api.pjm.com/api/v1/`. The name lost its "2" in 2020 **[P]**, and the guide now cites `https://dataminer.pjm.com`, which timed out for me **[L]** — [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf)
- **Covers:** 112 distinct feeds documented in the guide: LMPs, ancillary prices and results, load, forecasts, generation by fuel, aggregate outages, constraints, uplift, masked offers, FTR bids, billing determinants, emissions **[P]** — same source. "PJM has consolidated its publicly available data into the Data Miner tool" **[P]** — [Data Availability](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-availability)
- **Geography:** PJM region, with zones AECO, AEP, APS, ATSI, BGE, COMED, CPL, DAY, DEOK, DOM, DPL, DUKE, DUQ, EKPC, EXTERNAL, JCPL, METED, PECO, PENELEC, PEPCO, PPL, PSEG, RECO **[P]** — [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf)
- **Price granularity:** `da_hrl_lmps` hourly, `rt_fivemin_hrl_lmps` 5-minute, `rt_hrl_lmps` hourly, each by `pnode_id` with energy, congestion and loss columns **[P]** — same source. 14,098 buses in the Bus Model as of September 2026 **[L]** (corrected 2026-12-28 from 14,099, which counted the header row) — [Bus Model](https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-bus-model-updates/lmp-bus-model.xlsx). 12 hubs **[L]** — [Hub Definitions](https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-hub-definitions.xlsx)
- **History:** "Historical data older than what is currently posted is not available" **[P]** — [Data Availability](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-availability). Earliest date per feed sits in feed metadata that I could not read without a key.
- **Delay:** day-ahead LMPs by 13:30 EPT D-1 **[P]** — [M11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf). Unverified LMP feeds update every 5 minutes and dispatch rates every 15 seconds **[P]** — [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf)
- **Access:** the browser UI is public. The API needs a free key and a PJM tools account. A non-member must email `accountmanager@pjm.com` confirming internal use only **[P]** — same source
- **Interface and format:** REST `GET` and `POST`, JSON, XML, or `format=csv`. Each feed has `/<feed>` and `/<feed>/metadata` **[P]** — same source
- **Authentication:** header `Ocp-Apim-Subscription-Key`, or `&subscription-key=` in the URL **[P]** — same source
- **Rate limits:** 600 connections a minute for members, 6 for non-members **[P]** — [Data Miner page](https://www.pjm.com/markets-and-operations/etools/data-miner-2). 50,000 rows per fetch, date range under 366 days **[P]** — [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf)
- **Licence:** see the access question below. Non-members may not republish **[P]** — [Terms of Use](https://www.pjm.com/-/media/DotCom/etools/edatafeed/data-license-agreement-edata-feed-data-miner-2.pdf)
- **Python:** `gridstatus` 0.37.0 (2026-10-23), which now requires `PJM_API_KEY` **[S]** — [pjm.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/pjm.py), [PyPI](https://pypi.org/pypi/gridstatus/json). The guide itself carries Python samples **[P]**.
- **Traps:**
  - Archived data needs different queries. `rt_hrl_lmps` and `da_hrl_lmps` archive at 731 days and `rt_fivemin_hrl_lmps` at 186 days. Archived queries must stay inside one UTC calendar year, cannot sort, and filter only on dates, type, `row_is_current` and `version_nbr`, so you cannot pull one pnode's old history directly **[P]** — [Historic Data Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-historic-data-guide.pdf). `rt_fivemin_hrl_lmps` takes no type filter at all, in the archive or outside it **[P]** — same source, section IV (added 2026-12-28)
  - A query spanning the archive boundary errors out **[P]** — same source.
  - LMP rows are versioned. Set `row_is_current=true` or you may double count **[P]** — [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf)
  - `_ept` fields follow daylight saving and `_beginning_` marks interval start, so use `datetime_beginning_utc` as the key **[P]** — same source.
  - `download=true` responses may or may not be gzipped since 2025-09-09, so inspect `Content-Encoding`. A `GET` with a body has been rejected since 2025-11-01 **[P]** — same source.
  - A pull can shift underneath you: `gridstatus` checks `totalRows` on every page and raises `DataMinerSnapshotMismatch` **[S]** — [pjm.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/pjm.py)
  - At 6 calls a minute and 50,000 rows a call, a non-member gets at most 300,000 rows a minute. If one day of 5-minute LMP covers roughly the 14,000 buses of the Bus Model, that is about 14,000 × 288 ≈ 4 million rows, or about 14 minutes of continuous pulling (my arithmetic, not a measured row count).

**2. PJM API Portal, PJM Interconnection**
- **URL:** [apiportal.pjm.com](https://apiportal.pjm.com/).
- **Covers:** the Azure API Management developer portal for Data Miner: API list, "Try it" console, code samples in several languages, key lookup **[P]** — [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf)
- **Geography, price granularity, history, delay:** same as Data Miner, since it exposes the same data.
- **Access:** sign in with a PJM tools username provisioned for Data Miner **[P]** — same source. Guests see an empty API list **[L]**.
- **Interface and format:** web portal. API definitions download as Swagger or WADL **[P]** — same source.
- **Authentication:** PJM tools username and password. The profile page shows API keys **[P]** — same source.
- **Rate limits:** the acceptable-use widget repeats 600 and 6 connections a minute **[P]** — [portal widget](https://apiportal.pjm.com/content/html_widgets/dhb6u.html)
- **Licence:** redistribution needs "an effective PJM-issued Redistribution License" **[P]** — same source.
- **Python:** no client of its own. It is the sign-up surface, and its samples include Python **[P]** — [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf)
- **Traps:** train and production keys are not interchangeable **[P]** — same source.

**3. Data Viewer, PJM Interconnection**
- **URL:** [guest LMP page](https://dataviewer.pjm.com/dataviewer/pages/public/lmp.jsf); the [tool page](https://www.pjm.com/markets-and-operations/etools/dataviewer).
- **Covers:** RT and DA LMP, IT SCED forecast LMP, load and forecast, dispatch rate and lambda, ACE, tie flows, reactive transfer interfaces, constraints, fuel mix, solar, wind, clearing prices, dispatched and operational reserves, emissions **[L]**. EPTR has no counterpart to the IT SCED forecast price page.
- **Geography:** PJM.
- **Price granularity:** not confirmed. The values load by JavaScript, so I could not see which nodes appear **[L]**.
- **History:** a "Show last" selector from 4 to 72 hours **[L]**. It is not a history tool.
- **Delay:** near real time. The page was stamped within a minute of my request **[L]**.
- **Access:** guest view with standard displays; registered users can personalize **[P]** — [tool page](https://www.pjm.com/markets-and-operations/etools/dataviewer)
- **Interface and format:** web only. Values are absent from the HTML **[L]**. No documented data API.
- **Authentication:** none for guests. Registered users sign in with a PJM account **[P]** — same source.
- **Rate limits:** none documented.
- **Licence:** "for informational purposes only and should not be relied upon by any party for the actual billing values" **[L]**. No separate data licence found.
- **Python:** none known.
- **Traps:** use it to eyeball values, not as a source. `dataviewer.pjm.com/` timed out while the `/dataviewer/pages/public/*.jsf` paths answered **[L]**.

**4. Markets Gateway, PJM Interconnection**
- **URL:** [tool page](https://www.pjm.com/markets-and-operations/etools/markets-gateway). `marketsgateway.pjm.com` timed out **[L]**.
- **Covers:** submit and obtain data for Day-Ahead, Regulation and Synchronized Reserve markets **[P]** — [PJM Tools](https://www.pjm.com/markets-and-operations/etools). DA hourly schedules and LMPs post here prior to 13:30 **[P]** — [M11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)
- **Geography:** PJM.
- **Price granularity:** hourly DA results, plus the participant's own awards **[P]** — same source.
- **History:** not public.
- **Delay:** DA results by 13:30 EPT D-1 **[P]** — same source.
- **Access:** market participants only.
- **Interface and format:** browser, plus XML "browserless" access with a published schema **[P]** — [tool page](https://www.pjm.com/markets-and-operations/etools/markets-gateway)
- **Authentication:** PJM tools account. The browserless token is good for 8 hours and invalid after 30 idle minutes **[P]** — same source.
- **Rate limits:** none stated in what I read.
- **Licence:** a participant tool, not a public dataset. Terms not read.
- **Python:** none public.
- **Traps:** a Regulation Redesign Phase 2 schema (2026-09-23) replaces parts of the XML **[P]** — same source. PJM tells users to verify offers for the extra hour on the fall clock change **[P]** — [Upcoming Changes](https://www.pjm.com/markets-and-operations/etools/upcoming-changes)

**5. eDART, PJM Interconnection**
- **URL:** [tool page](https://www.pjm.com/markets-and-operations/etools/edart). `edart.pjm.com` timed out **[L]**.
- **Covers:** exchange of operational and planning data with the PJM control center **[P]** — [PJM Tools](https://www.pjm.com/markets-and-operations/etools). Generator and transmission outage tickets, Transmission Facilities Outage List, voltage schedules **[P]** — [tool page](https://www.pjm.com/markets-and-operations/etools/edart)
- **Geography:** PJM.
- **Price granularity:** none. It carries no prices.
- **History, delay:** not documented publicly.
- **Access:** account. Individual generator outages stay confidential **[P]** — [Data Availability](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-availability)
- **Interface and format:** web, XML, browserless client **[P]** — [tool page](https://www.pjm.com/markets-and-operations/etools/edart)
- **Authentication:** PJM tools account, not tested.
- **Rate limits:** none documented. See the trap below.
- **Licence:** confidential data rules in [M33](https://www.pjm.com/-/media/DotCom/documents/manuals/m33.pdf) **[P]**.
- **Python:** `gridstatus` has `get_voltage_limits` **[S]**.
- **Traps:** `gridstatus` reads a public `https://edart.pjm.com/reports/voltagelimits.csv`, and its comment says one access per 30 minutes per IP, or a throttle message arrives inside the CSV **[S]** — [pjm.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/pjm.py). I could not test it.

**6. OASIS, PJM Interconnection**
- **URL:** [tool page](https://www.pjm.com/markets-and-operations/etools/oasis). `oasis.pjm.com` timed out **[L]**.
- **Covers:** available transmission capability and transmission service requests **[P]** — same source.
- **Geography:** PJM transmission system.
- **Price granularity:** no energy prices of its own. The page links out to LMPs and transmission rates **[P]** — same source.
- **History:** confirmed transmission reservations as monthly CSVs, with yearly ZIPs back to 2018 **[P]** — same source.
- **Delay:** those monthly files post about 6 business days after month end **[P]** — same source. Live ATC not tested.
- **Access:** sign-in, with registration for user and system accounts **[P]** — same source.
- **Interface and format:** web, API guide, Java command-line client, CSV and ZIP files **[P]** — same source.
- **Authentication:** account. Browserless use takes PKI certificates or two-step verification **[P]** — same source.
- **Rate limits, licence:** not established.
- **Python:** none known.
- **Traps:** file hours are in EPT **[P]**, and DST has its own note, "Purchasing OASIS During DST" **[P]** — same source.

**7. RPM auction pages and Capacity Exchange, PJM Interconnection**
- **URL:** [RPM page](https://www.pjm.com/markets-and-operations/rpm).
- **Covers:** per delivery year, planning parameters, results workbook and report, supply curves, existing resource list, FRR resource list, MOPR and ACR defaults, daily zonal scaling factors, incremental auction files **[P]** — same source.
- **Geography:** PJM, with 16 modelled LDAs in 2028/29 **[P]** — [2028/29 BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)
- **Price granularity:** $/MW-day of UCAP by LDA and zone.
- **History:** folders per delivery year, 2025/26 to 2029/30 seen in the part of the list I read. Older years not tested.
- **Delay:** posted after each auction, on the dates in the [auction schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) **[P]**.
- **Access:** page and files open **[L]**. Capacity Exchange itself is the participant tool for offers **[P]** — [PJM Tools](https://www.pjm.com/markets-and-operations/etools)
- **Interface and format:** XLSX and PDF, no API.
- **Authentication:** none for the files. PJM account for Capacity Exchange.
- **Rate limits:** none stated.
- **Licence:** no data terms found. A search of PJM's [Legal page](https://www.pjm.com/about-pjm/legal) text for redistribution or copyright wording found nothing **[L]**.
- **Python:** none known.
- **Traps:** file paths change with the delivery year, and file names shift (`-post`, `-3ia-`) **[L]**. The schedule workbook is the only reliable calendar.

**8. FTR pages and FTR Center, PJM Interconnection**
- **URL:** [FTR page](https://www.pjm.com/markets-and-operations/ftr), [monthly results history](https://www.pjm.com/markets-and-operations/ftr/historical-ftr-auction).
- **Covers:** long-term, annual and monthly auction results, ARR allocation files, modelled outages, schedule **[P]** — same source.
- **Geography:** PJM, at pnode level.
- **Price granularity:** cleared MW and clearing price by source and sink node, with classes 24H, OnPeak, Off Peak, WkndOnPeak, Daily Off Peak **[L]** — [results example](https://www.pjm.com/-/media/DotCom/markets-ops/ftr/ftr-auction-results-example.xlsx)
- **History:** "Monthly Auction Results (January 2006 to present)" **[P]** — same source.
- **Delay:** auction results reach the FTR user interface within five business days of bidding close **[P]** — [M06](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf). The 2026/27 annual round 1 file carries a `Last-Modified` of 2026-04-15, the scheduled results day **[L]**. The calendar is in the [2026 market schedule](https://www.pjm.com/-/media/DotCom/markets-ops/ftr/ftr-allocation/ftr-market-schedule/2026-ftr-arr-market-schedule.xlsx) **[P]**.
- **Access:** result files open **[L]**. FTR Center, for bidding and secondary trading, is for members **[P]** — [PJM Tools](https://www.pjm.com/markets-and-operations/etools)
- **Interface and format:** XLSX. Bids also come through Data Miner (`ftr_bids_mnt`, `ftr_bids_annual`, `ftr_bids_long_term`) **[P]**.
- **Authentication:** none for the result files. PJM account for FTR Center.
- **Rate limits:** none stated for files. Data Miner limits apply to the bid feeds.
- **Licence:** Data Miner terms apply to the bid feeds. I found no separate terms for the files.
- **Python:** none known.
- **Traps:** the historical page loads its links by script, and my plain fetch found none **[L]**. A round 1 annual file is 8.7 MB with about 118,000 rows **[L]**.

**9. Monitoring Analytics, LLC (PJM's independent market monitor)**
- **URL:** [State of the Market 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026.shtml). The operator is not PJM.
- **Covers:** quarterly and annual State of the Market reports in 13-plus sections, including congestion and FTRs; RPM analyses; `data/marginal_fuel.shtml`, `data/pjm_load.shtml`, `data/pjm_price.shtml`, `data/RCSTF_data.shtml` **[L]**.
- **Geography:** PJM.
- **Price granularity:** hourly marginal-fuel shares by five-minute count **[P]** — [Data Directory](https://www.pjm.com/markets-and-operations/data-dictionary). Otherwise aggregated tables.
- **History:** the site menu lists filings back to 1999, and State of the Market years at least to 2007 **[L]**.
- **Delay:** the 2026 page lists a Q2 report (`2026q2-som-pjm.pdf`) and items dated 2026-05-14 **[L]**. An RPM analysis dated 2026-10-30 is cited in the sibling capacity note **[S]**.
- **Access:** open **[L]**.
- **Interface and format:** PDF, XLSX, web.
- **Authentication:** none. **Rate limits:** none stated.
- **Licence:** footer says "Monitoring Analytics ©2026 - All rights reserved" **[L]**.
- **Python:** none known.
- **Traps:** `reports/reports.shtml` and `data/data.shtml` are 404, so link to dated `.shtml` pages **[L]**.
- **Why it matters:** it sees confidential data and publishes aggregates nobody else can compute, such as total congestion and uplift. It is the closest thing to `dam-volume` or total-cost series.

**10. GATS, PJM Environmental Information Services**
- **URL:** [public report](https://gats.pjm-eis.com/gats2/PublicReports/RenewableGeneratorsRegisteredInGATS).
- **Covers:** renewable generator registry. Fields: plant, unit, ORISPL code, GATS unit ID, PJM unit flag, state, county, balancing authority, nameplate, date online, fuels **[L]**. Turkish equivalent: YEK-G.
- **Geography:** units flagged "PJM Unit?" yes or no, so it is wider than the PJM footprint **[L]**.
- **Price granularity:** none. No prices in this report.
- **History:** not established.
- **Delay:** report stamped "up to 11/1/2026 1:00:00 AM" when read that day **[L]**.
- **Access:** public report open. Trading needs an account.
- **Interface and format:** web table, with filters driven by script **[L]**.
- **Authentication:** none for the public report.
- **Rate limits, licence:** not established.
- **Python:** none known.
- **Traps:** `gats.pjm-eis.com/` answers with almost no content, so use the deep report URL **[L]**.

**Static pjm.com data.** The [Data Directory](https://www.pjm.com/markets-and-operations/data-dictionary) lists what is not in Data Miner, and the [LMP Model page](https://www.pjm.com/markets-and-operations/energy/lmp-model-info.aspx) holds the bus model, quarterly updates, hub, aggregate and interface definitions, and the contingency list **[P]**.

#### MISO system cards

**11. Market Reports, MISO**
- **URL:** [page](https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/), files at `https://docs.misoenergy.org/marketreports/<name>` **[L]**.
- **Covers:** 235 report names across Real-Time, Historical MCP, Summary, Day-Ahead, Historical LMP, Offers, Market to Market, EIA, Market Settlements, Bids, Resource Adequacy, FTR **[L]** — catalog query above.
- **Geography:** MISO footprint; regions North, Central, South; hubs ARKANSAS, ILLINOIS, INDIANA, LOUISIANA, MICHIGAN, MINN, MS, TEXAS; 8 reserve zones **[L]**.
- **Price granularity:** hourly LMP, MCC and MLC at 2,628 CPNodes on 2026-11-01: 1,718 Gennode, 440 Loadzone, 424 Hub (including ARR zones), 46 Interface **[L]**. Since the December 1 model there are 2,660: 1,745 Gennode, 443 Loadzone, 426 Hub, 46 Interface **[L]** ([file of 2026-12-28](https://docs.misoenergy.org/marketreports/20261228_da_expost_lmp.csv), counted that day). 5-minute in weekly ZIPs. `DA_Load_EPNodes_YYYYMMDD.zip` and `RT_Load_EPNodes_YYYYMMDD.zip` carry about 14,790 load EPNodes **[L]**.
- **History:** active daily files start 2023-01-01. Older data sits in monthly ZIPs: `YYYYMM_da_lmp_csv.zip` 2005-04 to 2015-02, `YYYYMM_da_expost_lmp_csv.zip` 2015-02 to 2022-12, `YYYYMM_rt_lmp_final_csv.zip` 2005-04 to 2022-12 **[L]**. Daily files for 2020 return 404 **[L]**. Quarterly packs such as `2026_Jul-Sep_DA_LMP.zip` run 28 to 30 MB **[L]**.
- **Delay:** see the file table below.
- **Access:** open, no account **[L]**.
- **Interface and format:** static CSV, XLS, XLSX, ZIP, PDF. No directory listing **[L]**. Filenames must be built.
- **Authentication:** none. **Rate limits:** none stated for `docs`; `www.misoenergy.org` returned 429 under bursts **[L]**.
- **Licence:** see the access question below. The website terms bar republishing **[P]** — [Legal and Privacy](https://www.misoenergy.org/meet-miso/legal-and-privacy/)
- **Python:** `gridstatus` `MISO` class **[S]** — [miso.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/miso.py)
- **Traps:** listed below the table.

Main files, with live `Last-Modified` where I fetched them **[L]**:

| Dataset | File pattern | Date in the name means | Observed posting |
|---|---|---|---|
| DA ex-post, ex-ante LMP | `YYYYMMDD_da_expost_lmp.csv`, `_da_exante_lmp.csv` | Market date | 18:04 UTC on D-1 |
| RT prelim LMP | `YYYYMMDD_rt_lmp_prelim.csv` | Market date | 11:19 UTC on D+1 |
| RT final LMP | `YYYYMMDD_rt_lmp_final.csv` | Market date | D+4 in two samples; D 10/28 still absent on Sunday 11/1 |
| RT 5-minute ex-post, weekly | `YYYYMMDD_5MIN_LMP.zip` (46 MB) | Monday of posting | Monday 10:19 UTC |
| RT 5-minute ex-ante | `YYYYMMDD_5min_exante_lmp.xlsx` | Catalog daily | Not timed |
| EPNode load LMP | `DA_Load_EPNodes_YYYYMMDD.zip`, `RT_Load_EPNodes_...` | Market date | D+4 for one sample |
| ASM MCP | `_asm_exante_damcp.csv`, `_asm_expost_damcp.csv`, `_asm_rtmcp_prelim.csv`, `_asm_rtmcp_final.csv` | Market date | As LMP |
| Binding constraints | `_da_bc.xls`, `_rt_bc.xls`, `_da_pbc.csv`, `_rt_pbc.csv`, `_da_rpe.xls`, `_rt_rpe.xls`, `_rt_or.xls`, `_da_bcsf.xls` | **Publish date** | DA 18:04 UTC, RT 10:49 UTC |
| Yearly constraints | `YYYY_da_bc_HIST.csv` (19 MB), `YYYY_rt_bc_HIST.csv` (66 MB) | Year | Year end |
| Load forecast and actual | `_df_al.xls` (by zone), `_rf_al.xls` (by region) | Publish date | 06:19 UTC |
| Fuel mix, marginal fuel | `_sr_gfm.xlsx`, `_rt_mf.xlsx`, `historical_gen_fuel_mix_YYYY.xlsx` | Publish date | 10:49 UTC |
| Expanded reports | `_da_ex_rg.xlsx`, `_rt_ex.xls` | Catalog daily | Not timed |
| Outlook | `_mom.xlsx`, `_sr_la_rg.csv`, `_sr_lt.xls` (weekly), `_sr_nd_is.xls` | Publish date | `mom` 23:49 UTC |
| Offers and bids | `_da_co.zip`, `_rt_co.zip`, `_asm_da_co.zip`, `_asm_rt_co.zip`, `_bids_cb.zip` | Market date | D+90, 06:19 to 07:19 UTC |
| FTR | `YYYYMMDD_ftr_mpma_results.zip`, `_ftr_mpma_bids_offers.zip`, `_ftr_annual_results_round_1.zip` | Auction month | Before the period |
| Uplift | `_Total_Uplift_by_Resource.xlsx`, `_Daily_Uplift_by_Local_Resource_Zone.xlsx`, `_ms_rsg_srw.xlsx`, `YYYY_Historical_RT_RSG_Commitment.csv` | Publish date | Monthly |
| Reference | `Dead_Node_Report_YYYYMMDD.xls`, `CP Node to Reserve Zone Cross Reference`, `_sr_ctsl.pdf` (cost to serve load) | Publish date | Daily or monthly |

Market Reports traps:
- **Name dates are inconsistent.** `20261030_da_bc.xls` says "Market Date: 10/31/2026, Publish Date: 10/30/2026", `20261030_rt_pbc.csv` says Market Date 10/29/2026, while `20261030_da_expost_lmp.csv` is market date 10/30 **[L]**.
- **Prelim files disappear.** The catalog holds only 5 `rt_lmp_prelim` files, and the 10/27 prelim was gone once final was posted **[L]**. Scrape daily if you want to measure revisions.
- **All hours are EST, every day of the year.** The header says "All Hours-Ending are Eastern Standard Time (EST)", and the 2026-11-01 file still has HE1 to HE24 **[L]**, while market deadlines are in EPT **[P]** — [BPM-002 r27](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip). From March to November, HE1 is 01:00 to 02:00 local clock time.
- **Mixed formats.** Old binary `.xls` needs `xlrd`, and files carry title rows above the header **[L]**.
- **Huge files.** "Some files due to their size will not open on MS Excel" **[P]** — [Pricing Reports guide](https://docs.misoenergy.org/marketreports/Day-Ahead%20Market%20ExPost%20LMPs_MISO%20Pricing%20Reports%20Readers%20Guide.pdf)
- **Reader's guides age.** Several are from 2013 to 2018, and the Pricing guide still calls ELMP "new" **[L]**.

**12. Public API, the successor to the real-time data broker, MISO**
- **URL:** [notice page](https://www.misoenergy.org/markets-and-operations/rtdataapis/), [index](https://public-api.misoenergy.org/).
- **Covers:** source data behind the live charts **[P]** — notice page. 38 links in two groups, Operations Displays and Markets Displays **[L]**: ACE, capacity advisory (`Csat*`), fuel mix, total load, wind and solar actual and forecast, NAI, NSI, regional directional transfer, outages ±5 days; `MarketPricing/GetAncillaryServicesMcp`, `GetExAnteLmp`, `GetLmpConsolidatedTable`, `GetRealTimeFiveMinExPost/{Current,Rolling,Previous}`, `BindingConstraints/{RealTime,SubRegional,Reserve}`, `CoordinatedTransactionScheduling`, `RealTimeRSGCommitments`.
- **Geography:** MISO.
- **Price granularity:** 5-minute prices at 2,628 CPNodes on 2026-11-01 and 2,660 on 2026-12-27, after the December 1 model; 318 nodes in the consolidated table; 30-second ACE **[L]**.
- **History:** for prices, today plus yesterday at most **[L]**.
- **Delay:** ex-ante interval visible about 1 minute after its label, ex-post about 5 minutes later **[L]**.
- **Access:** open, no key **[L]**.
- **Interface and format:** REST `GET`, JSON only since 2025-12-12 **[P]** — notice page.
- **Authentication:** none **[L]**.
- **Rate limits:** "avoid accessing these links more than once per minute" **[P]** — notice page.
- **Licence:** website terms apply, as far as I can tell. See the access question.
- **Python:** `gridstatus` `MISO` class **[S]** — [miso.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/miso.py)
- **Traps:**
  - The `INTERVAL` label is the interval **end**. Averaging labels 00:05 to 01:00 reproduced HE1 of `20261031_rt_lmp_prelim.csv` within 0.005 at all 2,628 nodes. Labels 00:00 to 00:55 missed by up to $17.58 **[L]**.
  - `Previous` exceeds 30 MB and `Rolling` is 25 MB by afternoon **[L]**, so it is a bad fit for a poll.
  - Field shapes differ: numbers come as strings, column order differs by endpoint, and the consolidated table uses `MCC` and `MLC` **[L]**.
  - Times are EST all year, for example "Interval 13:25 EST" **[L]**.

**13. Data Exchange, MISO**
- **URL:** [portal](https://data-exchange.misoenergy.org/), gateway `https://apim.misoenergy.org/pricing/v1` and `/lgi/v1` **[S]** — [miso_api.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/miso_api.py)
- **Covers:** Pricing API (ancillary and energy, DA and RT, ex-ante and ex-post) and Load, Generation and Interchange API (load, forecast, cleared generation physical and virtual, offered ECOMAX and ECOMIN, fuel type, fuel on the margin, committed ECOMAX, NSI, NAI, historical NSI) **[P]** — [FAQ KA-01489](https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us)
- **Report mapping:** every market report maps to an endpoint name in the [mapping document](https://cdn.misoenergy.org/Data%20Exchange%20Report%20to%20Endpoint%20Mapping726669.pdf) **[P]**.
- **Endpoints as used by `gridstatus`** **[S]**: `/day-ahead/{date}/lmp-expost`, `/lmp-exante`, `/asm-expost`, `/asm-exante`; `/real-time/{date}/lmp-expost`, `/lmp-exante`, `/asm-expost?preliminaryFinal=&timeResolution=`; `/aggregated-pnode?date=`; `/day-ahead/{date}/demand`, `/generation/cleared/{physical,virtual}`, `/generation/offered/{ecomax,ecomin}`, `/generation/fuel-type`, `/interchange/net-scheduled`; `/real-time/{date}/demand/actual`, `/demand/forecast`, `/generation/cleared/supply`, `/generation/committed/ecomax`, `/generation/offered/ecomax`, `/generation/fuel-type`, `/interchange/net-actual`, `/interchange/net-scheduled`.
- **Geography:** MISO.
- **Price granularity:** as Market Reports. EPNode pricing was "scheduled to be available as an API in Q4 2025" **[P]** — [FAQ](https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us). I could not confirm delivery.
- **History:** not stated.
- **Delay:** "Data is refreshed once a day": DA about 18:45 GMT, RT about 08:45 GMT **[P]** — same source. So this is not a real-time channel.
- **Access:** free, with a MISO website account linked to a Data Exchange account, and a subscription per API product **[P]** — [User Guide](https://cdn.misoenergy.org/MISO%20Data%20Exchange%20User%20Guide674561.pdf)
- **Interface and format:** REST **[P]** — [FAQ](https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us). Specifications download as Open API 3 YAML or JSON, Open API 2 JSON, or WADL **[P]** — [User Guide](https://cdn.misoenergy.org/MISO%20Data%20Exchange%20User%20Guide674561.pdf)
- **Authentication:** subscription key; `Ocp-Apim-Subscription-Key` per `gridstatus` **[S]**. Keys do not expire, but account passwords do after a year **[P]** — [FAQ](https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us)
- **Rate limits:** 100 calls a minute and 24,000 a day per subscription. 429 over the minute limit, 403 with `Retry-After` over the quota. Page size is fixed **[P]** — same source.
- **Licence:** a Terms of Use box at subscription **[P]** — [User Guide](https://cdn.misoenergy.org/MISO%20Data%20Exchange%20User%20Guide674561.pdf). I could not read it.
- **Python:** `gridstatus` `MISOAPI`, which takes comma-separated keys and rotates them, and retries 429 and 5xx with backoff **[S]** — [miso_api.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/miso_api.py)
- **Traps:**
  - "I'm unable to access the Data Exchange from outside the US... If you provide your company's IP addresses, we can whitelist them for access. We do not provide global access otherwise." **[P]** — [FAQ](https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us). Matches the 403 I got **[L]**.
  - Python's default CA bundle fails. `gridstatus` ships `public_certificates/miso_api/intermediate_and_root.pem` **[S]**, and I reproduced the failure **[L]**.
  - Bi-weekly maintenance on Wednesdays at 15:30 EDT, about 30 minutes, gives 500 errors **[P]** — [FAQ](https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us)
  - Market reports are one-time snapshots, while API values can update later, and "the data provided by the APIs should be considered the 'correct' values" **[P]** — same source.

**14. Market Portal (Market User Interface, MUI), MISO**
- **URL:** I did not find a public URL. My guesses `markets.misoenergy.org` and `markets.midwestiso.org` have no DNS record **[L]**.
- **Covers:** submission of bilateral transactions, offers, demand bids and virtuals; "the focal point for posting unrestricted (public) information and private information to authorized MPs" **[P]** — [BPM-002 r27](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip). Settlement statements and SAC screens hang off it **[P]** — [BPM-005 r29](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip)
- **Geography:** MISO.
- **Price granularity, history, delay:** participant views, not public. DA awards at 13:30 EPT D-1 **[P]** — BPM-002.
- **Access:** market participants.
- **Interface and format:** web plus an API specification named in BPM-002 **[P]**.
- **Authentication:** participant credentials. Details not read.
- **Rate limits:** not public.
- **Licence:** participant terms under the Tariff, not read.
- **Python:** none known.
- **Traps:** a "New Market User Interface" is part of the Market System Enhancement programme, so any integration may change **[P]** — [MSE](https://www.misoenergy.org/markets-and-operations/MSE/)

**15. OASIS, MISO (hosted by OATI)**
- **URL:** `https://www.oasis.oati.com/MISO/`, timed out **[L]**.
- **Covers:** transmission service. Rules sit in [BPM-013](https://www.misoenergy.org/legal/rules-manuals-and-agreements/business-practice-manuals/), which I did not read. MISO also posts price-finalization exceptions on OASIS: a Market Implementation Error or Emergency System Condition notice extends the deadline **[P]** — [BPM-002 r27](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip)
- **Geography:** MISO transmission system.
- **Price granularity, history, delay, access, interface, authentication, rate limits, licence:** not confirmed, because I could not reach the host.
- **Python:** none known.
- **Traps:** watch OASIS notices if you depend on the normal price-final date.

**16. Planning Resource Auction results, MISO**
- **URL:** [Resource Adequacy page](https://www.misoenergy.org/planning/resource-adequacy2/resource-adequacy/). I could not find the results file, because the catalog has no PRA report and search was out of budget.
- **Covers:** by system and Local Resource Zone per season: Final PRMR, offers, cleared, LCR, CIL, CEL, import and export, ACP, deficiency **[P]** — [BPM-011 r35 §5.5.8](https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip)
- **Geography:** system, subregions and Local Resource Zones **[P]** — same source.
- **Price granularity:** $/MW-day per LRZ per season.
- **History:** one auction each April. Older result files not located.
- **Delay:** auctions run in the first 20 business days of April, and the summary posts 20 business days after the offer window **[P]** — same source.
- **Access:** public website. MECT, the capacity tool, is for participants **[P]** — same source.
- **Interface and format:** not verified, since I did not reach the file.
- **Authentication:** none for the website.
- **Rate limits:** none stated. `www.misoenergy.org` returned 429 under bursts **[L]**.
- **Licence:** MISO website terms **[P]** — [Legal and Privacy](https://www.misoenergy.org/meet-miso/legal-and-privacy/)
- **Python:** none known.
- **Traps:** results come as four seasons. An annual figure is a day-weighted mean, shown in the calculations section. Sellers' offers follow a month later with no names **[P]** — BPM-011.

**17. Potomac Economics (MISO's independent market monitor)**
- **URL:** [MISO page](https://www.potomaceconomics.com/markets-monitored/miso/).
- **Covers:** annual State of the Market report and appendix, quarterly reports **[L]**.
- **Geography:** MISO. **Price granularity:** aggregated charts and tables.
- **History:** links seen back to the 2024 report **[L]**. Older not tested.
- **Delay:** the 2025 report and appendix were posted in July 2026, and quarterly reports run through Spring 2026 **[L]**.
- **Access:** open. **Interface and format:** PDF only. **Authentication:** none.
- **Rate limits, licence:** none stated in what I read.
- **Python:** none known.
- **Traps:** file paths embed the upload month, so links cannot be guessed **[L]**.

**18. CleanCounts, formerly M-RETS**
- **URL:** [www.mrets.org](https://www.mrets.org/). The site now brands itself "CleanCounts" **[L]**.
- **Covers:** renewable certificate registry, with a "Public Registry Data" menu item and a paid pricing page **[L]**. Turkish equivalent: YEK-G.
- **Geography:** North America, by its own description **[L]**.
- **Price granularity:** no market prices seen.
- **History, delay, authentication, rate limits, licence:** not established.
- **Access:** subscription for accounts; public registry data offered **[L]**.
- **Interface and format:** site menu lists "API and Data Access" **[L]**. Not read further.
- **Python:** none known.
- **Traps:** old M-RETS links and names may mislead.

#### Python clients

| Package | Version, date | Status |
|---|---|---|
| `gridstatus` | 0.37.0, 2026-10-23 | Active, BSD-style licence, Python 3.10 to 3.14. Open-source ISO client **[L]** — [PyPI](https://pypi.org/pypi/gridstatus/json) |
| `gridstatusio` | 0.16.1, 2026-10-15 | Client for the hosted GridStatus.io API **[L]** — [PyPI](https://pypi.org/pypi/gridstatusio/json) |
| `pyiso` | 0.4.0, 2017-11-06 | Stale. Predates both current APIs **[L]** — [PyPI](https://pypi.org/pypi/pyiso/json) |
| `isodata` | 0.10.0, 2022-10-24 | Dormant **[L]** — [PyPI](https://pypi.org/pypi/isodata/json) |

- PyPI had no package under `pjm-dataminer`, `pypjm`, `pjmdata`, `miso-data` or `misoenergy` **[L]**. This is a name check, not a search.
- Neither operator ships a Python SDK that I found. PJM gives code samples **[P]** — [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf)

### Inferences
- **For a pipeline run from Turkey, the MISO open channels are the only ones proven to work.** `docs.misoenergy.org` gives 4 years of daily files and monthly archive ZIPs to 2005 with no account, which is better than either keyed API for backfill.
- **PJM's 403 is ambiguous.** The body came from a Radware security appliance, not the API. It could be geography, a missing key, or request style. PJM's guide describes a "security appliance" and strict HTTP rules, but no country limit. Test from a US host before building.
- **PJM is one API with limits, MISO is one file store with gaps.** A PJM client mainly handles paging, keys and archive rules. A MISO client mainly handles filename rules, date meaning, title rows and `.xls`.
- **eptr2's shape transfers well to PJM and only partly to MISO.** PJM's feeds with named fields fit `call(key, **params)`. MISO's data needs a file resolver, or the Data Exchange if access is solved.

### Gaps
- PJM feed metadata, including earliest date, update availability and retention per feed, needs a key.
- I could not read the Data Exchange API list or Terms of Use, because the portal returned 403.
- Whether PJM's and OATI's tool hosts geofence or simply did not answer. I have no US vantage point.
- Whether OASIS still offers guest browsing on either side.
- MISO's PRA result file location and format.
- WebSearch ran out for this session after the early searches, and WebFetch was blocked by a hook, so all later work used direct fetches of operator URLs. Anything not reachable that way is listed as a gap, not guessed.

## How are the datasets produced, and how do they change after first posting?

### Takeaway
Both markets run a commitment pass and then a dispatch or pricing pass day-ahead, and a 5-minute dispatch-then-price loop in real time. Day-ahead prices post around 13:30 EPT and RT prices move through tiers: PJM unverified, verified, settlements-verified; MISO ex-ante, preliminary ex-post, final ex-post. PJM exposes revisions as `version_nbr` rows on one feed. MISO exposes them as separate files, removes the preliminary file once final exists, and posts one-off correction packs. Node IDs change quarterly in both.

### Cited Findings

#### PJM daily cycle (Manual 11 revision 138, effective 2026-12-01) **[P]** — [M11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)

| Time (EPT) | Step | Dataset created |
|---|---|---|
| D-1 11:00 | DA bid and offer window closes. Offers then lock | `energy_market_offers` (4 months later), `hrl_da_demand_bids`, `hrl_da_incs_decs` |
| 11:00 to 13:30 | RSC (commitment, mixed integer, 48-hour horizon), SPD (LP dispatch, LMPs, reserve prices), SFT (AC contingency check that feeds constraints back to SPD) | `da_hrl_lmps`, `da_marginal_value`, `da_transconstraints`, `da_reserve_market_results` |
| Before 13:30 | Results post | Markets Gateway and Data Miner |
| 13:30 to 14:15 | RT offer period | None public |
| 14:15 | RT offer period closes, RAC run on updated forecast | Not public |
| After 14:15 | Further commitment runs, aligned with three intraday gas nomination cycles | Not public |
| From 18:30 | Revised offers up to 65 minutes before the hour | Not public |
| Half-hour ahead | ASO clears regulation and reserves commitments | `reg_market_results` later |
| Rolling | IT SCED, a two-hour look-ahead, dispatches and gives forecast LMPs | `five_min_itsced_lmps` |
| Every 5 minutes | RT SCED dispatches, LPC reprices with integer relaxation on fast-start units | `rt_unverified_fivemin_lmps`, `unverified_five_min_lmps`, `rt_unverified_hrl_lmps` |
| After the day | Price verification | `rt_fivemin_hrl_lmps`, `rt_hrl_lmps` |
| M+1, 4th business day, 10:00 | Settlements-verified monthly posting | `rt_fivemin_mnt_lmps`, `rt_da_monthly_lmps` |

The last row comes from the [release notes](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx) for release 18.05 (2018) **[P]**. Release 25.11 (2025-11-19) says this feed's "update availability will be updated" **[P]**, and I could not read the new wording, so treat the fourth business day as last confirmed in 2018.

#### MISO daily cycle (BPM-002 r27, effective 2026-09-30) **[P]** — [BPM-002](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip)

| Time | Step | Dataset created |
|---|---|---|
| OD-7 to OD-1 10:30 EPT | Offers and bids | `_da_co`, `_bids_cb` (90 days later) |
| OD-1 10:30 EPT | DA closes. SCUC, SCED, SCED-Pricing run | |
| OD-1 13:30 EPT | Awards and ex-ante LMP and MCP post | `_da_exante_lmp.csv` |
| 13:30 to 16:30 EPT | Ex-post LMP and MCP post | `_da_expost_lmp.csv` |
| 13:30 to 14:30 EPT | Re-offer window for RAC | |
| 18:00 EPT | Post-DA RAC commitments notified | RT RSG reports later |
| OD-1 20:00 onward | Intraday RAC | |
| To 30 minutes before each hour | RT offers close | |
| RT-10 to RT-5 | UDS runs RT SCED, gives dispatch targets, ex-ante LMP | `GetExAnteLmp`, `_5min_exante_lmp.xlsx` |
| On UDS approval | Ex-Post Calculator runs SCED-Pricing | `GetRealTimeFiveMinExPost` |
| By 12:00 EST OD+1 | Preliminary hourly ex-post | `_rt_lmp_prelim.csv` |
| By 17:00 EST, 5th business day | Final, or 13 calendar days after an OASIS notice | `_rt_lmp_final.csv` |

- Live: prelim landed 11:19 UTC on D+1, ahead of the BPM's 12:00 EST. The FAQ says 08:00 EST with "on average 3-5 days to finalize" **[P]** — [FAQ](https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us). Final came at D+4 twice **[L]**.
- Live: both DA LMP files were stamped 18:04 UTC, which was 14:04 EDT on 2026-10-31 **[L]**.
- Publishing note: `_mom.xlsx` is due by 21:30 EPT **[P]** — [MOM guide](https://docs.misoenergy.org/marketreports/Multiday%20Operating%20Margin%20Forecast%20Report%20Readers%20Guide.pdf). Fuel mix by 10:00 EST **[P]** — [Fuel Mix guide](https://docs.misoenergy.org/marketreports/Generation%20Fuel%20Mix%20Readers%20Guide.pdf). Fuel on the margin by 08:00 EST **[P]** — [FOM guide](https://docs.misoenergy.org/marketreports/Real-Time%20Fuel%20on%20the%20Margin_Real-Time%20Fuel%20on%20the%20Margin%20Report%20Readers%20Guide.pdf)

#### How IDs work and change

| Item | PJM | MISO |
|---|---|---|
| Lowest level | Bus pnode, integer `pnode_id` | EPNode, one-to-one with a load, generator or transmission node. Name "L CIN 08OBRIEN LD", "U WEC PORTWAS0 PWASH_PW1", "N CWLP EASTDALE 51" |
| Settlement level | Same pnode, aggregates | CPNode of one or more EPNodes, with name such as `AMIL.BWSS_SF`, at most 14 characters, BA code plus "." plus asset |
| Types | `pnode_type`: AGGREGATE, BUS, LOCALE. Subtype: AGGREGATE, EHV, EXT, GEN, HUB, INTERFACE, LOAD, RESIDUAL_METERED_EDC, TIE, ZONE | Gennode, Loadzone, Hub, Interface; `.AZ` is reserved for ARR zones |
| Model update | Quarterly. 2026: Mar 11, Jun 10, Sep 16, Dec 16 (the last one added 2026-12-28 from the [LMP Model page](https://www.pjm.com/markets-and-operations/energy/lmp-model-info.aspx), "Bus Model Updates"). 2025: Mar 12, Jun 11, Sep 17, Dec 17 | Quarterly, production Mar 1, Jun 1, Sep 1, Dec 1. New CPNode must start on the first of a month, as FTRs need |
| Change record | Update workbooks listing buses added and removed, `pnode.effective_date`, `termination_date` (9999-12-31 if active) | `aggregated-pnode?date=` (Data Exchange), `Dead_Node_Report`, `CP Node to Reserve Zone Cross Reference` |
| Unit link | No public unit ID. Pnode subtype GEN plus station and equipment text | CPNode names are public, while offer data is masked |
| FTR effect | Deleted pnodes are remapped to electrically equivalent ones, with a posted list | Asset owner to CPNode changes can invalidate financial schedules |

Sources **[P]**: [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf), [LMP Model page](https://www.pjm.com/markets-and-operations/energy/lmp-model-info.aspx), [M06 §8.7](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf), [BPM-010 r22](https://cdn.misoenergy.org/BPM-010%20Network%20and%20Commerical%20Models49557.zip), [MS-OP-029 r61 in BPM-005](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip). The September 2026 PJM workbook opens with "Buses Added", for example pnode 2156122235, AEP, CAMDENAV 69 KV DYNEER **[L]** — [update file](https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-bus-model-updates/2026/20260916-network-model-update.xlsx)

#### Preliminary, final, corrections and versions

**PJM** **[P]** — [M11 §2.10, §2.11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)
- PJM reviews all 5-minute LMPs and ancillary prices "prior to finalizing the LMPs and MCPs for posting and use in settlements".
- Grounds for recalculation: data input failures, program failures, logging errors, and data input errors.
- Transmission constraint logs entered or removed with a delay under four LPC intervals: no recalculation. Four or more: recalculate.
- Deadlines. Notice of a possible error: 12:00 on the second business day after the operating day in real time, 17:00 on the second business day after first publication in day-ahead. Cause and scope: 17:00 on the fifth business day, counted the same way. Corrected results: 17:00 on the 10th calendar day after the operating day. If PJM misses one, the first results are final **[P]** — [OA Schedule 1 §1.10.8(e)](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf), PDF pp. 303-304, effective 2026-12-01 (added 2026-12-28).
- Bad EMS distribution or loss factors are replaced from a neighbouring interval, or from electrically equivalent pnodes.
- If dispatch goes "OFF SCED", LMPs use the last valid approved case, and beyond two hours may be modified further.
- A failed automated check marks a "Price-Bounding Violation" interval. The prices still publish, and the mark does not by itself mean they are wrong.
- In Data Miner, "LMP data is versioned": `row_is_current` true, false or all, and `version_nbr` **[P]** — [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf)
- Unverified feed columns add consistency status, such as an Output Consistency Check flag and whether LPC reused an RT SCED case **[P]** — [release notes](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx)
- Other preliminary tags: `hrl_load_prelim` then `hrl_load_estimated` then `hrl_load_metered` (with `is_verified`). `prelim_or_rates`, regulation and reserve billing data are "subject to change through the fifth business day of the following month" **[P]** — [Data Directory](https://www.pjm.com/markets-and-operations/data-dictionary)

**PJM settlement after the price** **[P]** — [M28](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf), [M29](https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf)
- Weekly bills issue each Tuesday, covering month-to-date through the prior Wednesday, due at noon EPT three days later.
- Monthly bills issue by the fifth business day after month end.
- Load reconciliation: on a two-month lag. January data is due by March 31, and is priced at RT system energy price.
- Meter error corrections are due by the last business day of the following month, with a claim limit of two years.
- Billing adjustments: two years from first invoice, marked "A" in the "ADJ" column, netted against the original.

**MISO** **[P]** — [BPM-002 §9.1](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip)
- Interval ex-post prices are "considered preliminary and not used for Settlement purposes until the daily verification ... is complete".
- Staff audit flagged and random intervals, then re-run cases, possibly several times, replacing the original output.
- If 11 or fewer intervals in an hour fail, the last or next good interval gets their weight. If a whole hour fails and it is unconstrained without scarcity, ex-ante replaces ex-post. If constrained, prices are rebuilt from best available sources.
- Corrections after final appear as named packs on the Market Reports page: "2021 Pricing Correction" (operating days 2021-06-22 to 2021-08-19), "2021 5 Min MCP ExPost Catch Up" (zones 3 and 8), "2023 Pricing Correction for Sept/Oct" (2023-09-01 to 2023-10-06), "July 15 2026 Pricing Correction" **[P]** — [Market Reports](https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/)

**MISO settlement after the price** **[P]** — [BPM-005 r29](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip)
- Each day settles at S7, S14, S55 and S105, days after the operating day, with invoices based on S7 since 2011-10-01.
- Each run fully recalculates and shows the incremental change. S55 and S105 mainly take new meter data, and S105 is the last normal one.
- A dispute timebar of 120 calendar days and a resettlement timebar of one year apply (Tariff Module A §12A). A "Continuing Error" has a materiality threshold of 0.5% of daily gross market activity over 12 months.

Against Turkey: this is the closest thing to GDDK, but on a fixed calendar and per operating day, not per month.

### Inferences
- **Store everything bitemporally.** For PJM keep `version_nbr`. For MISO keep each file's `Last-Modified`, because a CSV posted once can disagree with a later API value.
- **Use `system_energy_price` deliberately.** PJM's is published, and MISO's MEC is derived by subtraction. A national "PTF-like" series for comparison is the energy component, not a hub.
- **The closest Turkish parallel to ex-ante versus ex-post is not K.PTF versus PTF.** K.PTF is an earlier run of the same price. Ex-ante and ex-post are two pricing methods, posted hours apart, and only ex-post settles.
- **MISO's corrected days are a data-quality trap.** The daily `rt_lmp_final` file may stay as first posted while a pack holds the right values. I could not confirm whether the old file is overwritten.

### Gaps
- PJM's time of day for moving to verified LMPs. Manual 11 gives the procedure but no clock. The feed page was unreadable. The correction deadlines are in OA Schedule 1 §1.10.8(e), read 2026-12-28 and listed under "Preliminary, final, corrections and versions".
- How many `version_nbr` values a typical PJM day has.
- The size of MISO's prelim-to-final revisions: prelim files disappear and I hold no matched pair.
- The cause and scope of the 2026-07-15 MISO correction. Its notice sat behind a rate-limited page.

## What are the exact calculations?

### Takeaway
A US LMP is an LP shadow price split into energy, congestion and loss, so an analyst can decompose it but not reproduce it. Above that layer, everything is plain arithmetic on public prices and private quantities: two-settlement, uplift, FTR value, ARR value, and capacity charges. There is no designed imbalance wedge like Turkey's k, l, V and B, because a deviation simply settles at the RT LMP.

### Cited Findings

#### PJM

**1. LMP.**
- LMP = System Energy Price + Congestion Price + Loss Price **[P]** — [M11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)
- RT prices come from LPC, "an incremental linear optimization" that jointly prices energy and reserves. It reuses the RT SCED reference case and adds integer relaxation for eligible fast-start units **[P]** — same source.
- For fast-start units, the price is a Composite Energy Offer = incremental offer + amortized start-up + amortized no-load. Start-up is spread over (Economic Max × minimum run time), and no-load over Economic Max **[P]** — same source.
- Offer limits: market-based and cost-based offers cap at $1,000/MWh unless verified, and at $2,000/MWh for price-setting **[P]** — same source. Price-sensitive demand bids may reach $3,700/MWh **[P]** — same source.
- Up-to-congestion bids are limited to ±$50/MWh **[P]** — same source.

**2. Shortage pricing.**
- Reserve demand curves: Step 1 penalty $850/MWh at the reliability requirement; Step 2 $300/MWh at requirement + 190 MW **[P]** — same source.
- Synchronized reserve price in a voltage reduction or load dump = Sync penalty + Primary penalty + 30-minute penalty, capped at 2 × penalty. Non-sync is capped at 1.5 × penalty. Secondary is the 30-minute penalty **[P]** — same source.
- Maximum energy component = $2,000 + $1,700 = $3,700/MWh, plus or minus congestion and losses **[P]** — same source.
- Requirement arithmetic for 2026, largest contingency 1,630 MW, raised 20%: Sync 1,630 × 1.2 + 190 = 2,146 MW; Primary 1,630 × 1.2 × 1.5 + 190 = 3,124 MW; 30-minute max(3,000, ...) + 190 = 3,190 MW **[P]** — [Upcoming Changes](https://www.pjm.com/markets-and-operations/etools/upcoming-changes)

**3. Transmission penalty.** Default $2,000/MWh in RT and in the DA pricing run, $30,000/MWh in the DA dispatch run. Effective cost to relieve ≈ |(Energy + Loss + Congestion price − incremental cost) / dfax| **[P]** — [M11 §2.17](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)

**4. Hub and aggregate.** A hub is the factor-weighted sum of bus LMPs with fixed factors in `agg_definitions` (`bus_pnode_factor`) **[P]** — [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf). Live: 89 buses in WESTERN HUB, 920 in AEP-DAYTON HUB, with factors summing to 1 within rounding (0.9997 and 1.0002 in two cases) **[L]** — [Hub Definitions](https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-hub-definitions.xlsx)

**5. Two-settlement.** **[P]** — [M28 §3.8](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf)
- DA, hourly: (withdrawals − injections) × DA System Energy Price.
- RT, every 5 minutes: DA hourly MWh is flat-profiled over 12 intervals. Balancing = (RT MW − DA MW) × RT System Energy Price / 12.
- Congestion and losses follow the same pattern on their own bill lines: withdrawal charge minus injection credit at the congestion or loss price (§8.2, §9.2).
- Load is de-rated: Loss De-rated Load = (1 − EDC Loss De-ration Factor) × scheduled MWh (§3.4).
- Worked example, illustrative. A generator clears 100 MWh in DA at $40. RT prices are $30 for 6 intervals and $50 for 6. Flat output of 110 MW: balancing = Σ(10 × price / 12) = $400, total $4,400 **[L]**. Same 110 MWh, shaped 100 MW then 120 MW: balancing = 20 × $50 × 6 / 12 = $500, total $4,500 **[L]**. This shows why 5-minute shape matters in a way hourly SMF does not.

**6. Operating Reserve (uplift).** **[P]** — [M28 §5](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf)
- Credit: if total offer (start-up, no-load, energy) exceeds energy market value over the segment, the difference is credited.
- DA charge = Total DA credits × own (cleared demand + decrements + UTC + exports) / total of same.
- Balancing charge = regional credits for deviations × own MW deviation share (RTO, East, West), or real-time load plus exports for reliability credits.
- Generator deviation = Σ|5-minute deviation| / 12 for units not following dispatch, ignored if within 5% of DA or desired MW.
- Worked example, illustrative. A unit runs 4 hours at 100 MW. Start-up $5,000, no-load $1,000 per hour, offer $40, LMP $38. Cost = 5,000 + 4,000 + 16,000 = $25,000. Revenue = $15,200. Credit = **$9,800** **[L]**.

**7. FTR and ARR.** **[P]** — [M28 §8.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf), [M06 §8](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf)
- FTR Target Allocation, hourly = MW × (sink DA Congestion Price − source DA Congestion Price). Can be negative.
- Pool = DA implicit + explicit congestion + JOA value − negative target allocations. Pool is shared to positive targets.
- ARR Target Allocation = (ARR MW / number of rounds) × (LMP sink − LMP source), using annual auction results for that round.
- If no DA prices exist (market suspension), the hourly integrated RT congestion price is substituted (§8.4.1).

**8. Capacity (RPM).** **[P]** — [M18](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)
- Reliability Requirement = forecast peak × FPR. Since 2025/26, FPR = (1 + IRM) × Pool-wide Accredited UCAP Factor. Checked: 165,953.5 × 0.9401 = 156,012.9 MW, matching the report **[P, L]** — [2028/29 parameters](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-report.pdf), [2028/29 results](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)
- VRR curve from 2028/29: point 1 price = max(1.15 × CONE − 0.75 × E&AS, 0.2 × CONE) / ELCC rating at 99% of requirement. Point 2 = 50% of point 1 at 101.5%. Point 3 = 0 at 106.0%.
- Cap and floor for BRAs 2026/27 to 2029/30: $256.75/MW-day ICAP and $138.25/MW-day ICAP, each divided by the reference ELCC rating. For 2028/29: $325.00 and $175.00 UCAP. Checked: 256.75 / 325 = 0.79 = 138.25 / 175.
- Zonal price = system marginal value + Locational Price Adder (never negative) + make-whole adjustment. Adjusted after each incremental auction by cleared-MW weights. Final after the Third Incremental Auction.
- Daily UCAP Obligation = Obligation Peak Load × Final Zonal RPM Scaling Factor × FPR.
- Locational Reliability Charge = Daily UCAP Obligation × Final Zonal Capacity Price. RPM Auction Credit = cleared MW × Resource Clearing Price.
- Real example: 2028/29 RPM cleared 138,317.8 MW at $325. 138,317.8 × 325 × 365 = $16.41bn, matching "$16.4 billion" (checked) **[P, L]**. With FRR 10,863.8 MW, total 149,181.6 MW, 6,831.3 MW short, IRM achieved 14.4% against 20%.
- Illustrative LSE: 100 MW peak × 1.00 × 0.9401 × $325 = **$30,553/day** **[L]**.

#### MISO

**1. LMP.**
- LMP = Marginal Energy Component + Marginal Congestion Component + Marginal Loss Component, measured at a reference **[P]** — [BPM-002 §5.1](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip)
- Files publish LMP, MCC and MLC, not MEC. Derive MEC = LMP − MCC − MLC.
- Live, DA ex-post, 2026-11-01 HE1 **[L]** — [file](https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv):

| Hub | LMP | MCC | MLC | Derived MEC |
|---|---:|---:|---:|---:|
| INDIANA.HUB | 33.41 | 4.72 | 1.51 | 27.18 |
| ILLINOIS.HUB | 28.77 | 1.70 | −0.11 | 27.18 |
| MINN.HUB | 19.65 | −5.70 | −1.83 | 27.18 |
| ARKANSAS.HUB | 14.85 | −11.53 | −0.80 | 27.18 |

MEC came to 27.18 at all 2,628 nodes, so the identity holds exactly in the data **[L]**. Indiana minus Arkansas = 18.56 = 16.25 congestion + 2.31 losses (checked).

**2. Ex-ante versus ex-post.**
- Ex-ante LMP comes from SCED and respects unit limits. Ex-post comes from SCED-Pricing (ELMP), which lets fast-start units "scheduled to operate at limits", certain offline ones, and their start-up and no-load costs set price, and carries emergency pricing **[P]** — [BPM-002 §5.1](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip)
- Settlement uses ex-post in both DA and RT **[P]** — same source.
- Live comparison, 2026-11-01 DA: 39,963 of 63,072 node-hours differed by at least half a cent, mean $0.071 among those, largest $2.53 at CLEC.HOLCRKSOL in HE16 **[L]**.

**3. Hub, zone, hour.** **[P]** — [BPM-002 §5.1.2, §5.1.3, §9.1.5](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip)
- Hub price = Σ W_i × LMP_i with fixed weights summing to 1.
- Load Zone price = Σ W_i × LMP_i, where W_i is the EPNode's share of zone demand. One weight set covers all 24 hours, from the 24 hourly State Estimator values seven days before the operating day.
- Hourly RT LMP = time-weighted mean of 5-minute ex-post. A missing interval's weight goes to neighbours: interval 12:25 missing means 12:20 and 12:30 each count 7.5 minutes.
- Hourly MCP for settlement is time and quantity weighted per resource. The published hourly MCP is time-weighted and informational **[P]** — same source, notes 65 and 66.
- Verified live for one hour at all 2,628 nodes (see the Public API card) **[L]**.

**4. Scarcity.** **[P]** — [BPM-002 §5.2](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip)
- Pricing VOLL defaults to $10,000/MWh as a price cap and EEA-3 administrative price. System VOLL of $35,000/MWh scales the ORDC.
- ORDC = System VOLL × loss-of-load probability, capped at $6,000/MWh, with a two-tier floor of $600 and $1,100 tied to the most severe single contingency breakpoint **[P]** — same source.
- Circuit breakers cut Pricing VOLL to $5,000/MWh after four hours of EEA-3 load shedding, or for the next day if the emergency persists at the 10:30 EPT close.
- Offers run from −$500 to $1,000/MWh soft cap, verified up to $2,000 hard cap **[P]** — same source.
- Binding constraint values come from Transmission Constraint Demand Curves, two $/MW and flow pairs per constraint **[P]** — same source. Live: `PC1` 2000 **[L]**.

**5. Settlement.** **[P]** — [MS-OP-029 r61 in BPM-005](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip)
- DA_ASSET_EN, hourly: net scheduled volume × DA ex-post LMP.
- RT_ASSET_EN, hourly, load side: hourly RT LMP × (billable meter + RT FBT + LBA residual load − DA asset volume + RT carved-out GFA − DA carved-out GFA).
- Generation side is by Dispatch Interval: Non-Excessive Energy at LMP (RT_ASM_NXE), and Excessive Energy above the threshold at min(ex-post LMP, offer at target) (RT_ASM_EXE).
- A resource with Excessive or Deficient Energy in four or more consecutive Dispatch Intervals in one clock hour pays an Excessive/Deficient Energy Deployment Charge. Intermittent resources are exempt **[P]** — [BPM-002 §8.2.8](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip)
- Turkish reading: this deployment charge is the nearest thing to KÜPST, but it is about following 5-minute dispatch, not a day-ahead plan.

**6. RSG (uplift).** **[P]** — same guide, B.12, D.15.
- Guaranteed recovery of start-up, no-load, energy (and in RT additional mileage and reserve availability) costs. If market value over the commitment period falls below production cost, the shortfall is paid as RSG Make Whole Payment.
- Same worked example as PJM's: $9,800.

**7. FTR and ARR.** **[P]** — [BPM-005 §2.9](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip), [BPM-004 r29](https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip)
- Hourly target = MW × (sink MCC − source MCC) of DA LMP. Real: 1 MW Arkansas to Indiana in the hour above = **$16.25** (checked).
- Hourly funding is pro rata. If $10,000 is collected and $20,000 owed, holders receive 50%. Shortfalls may be made up by monthly and then yearly allocation.
- On-peak is HE 0700 to HE 2200 EST, "no regard for DST", Monday to Friday, excluding holidays.
- ARRs settle at annual auction prices. Clearing prices come from LP shadow values, shown by a worked example in BPM-004 §10.1.4.

**8. Capacity (PRA).** **[P]** — [BPM-011 r35](https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip)
- Reliability Based Demand Curves: 12 per year (4 seasons × system, North/Central, South). Each is proportional to Marginal Reliability Impact: MRI = avoided EUE = LOLH × 1 MW UCAP.
- Target point: LOLE 0.1 days a year at Net CONE. Cap: 1 × CONE per season, 4 × CONE across the year.
- ACP for LRZ k = min{Seasonal CONE, systemBalanceSP + SRICSP + SRECSP + LCRSP + CILSP + CELSP} (eq. 4.11.a).
- Settled daily, shown on the RT statement.
- 2026/27 results **[S]** — [capacity-adequacy note, citing Enel](https://www.enelnorthamerica.com/insights/blogs/miso-2026-2027-capacity-auction-results): summer $424.30, fall $33.92, winter $35.97, spring $7.61, annual $126.19. Checked: (424.30 × 92 + 33.92 × 91 + 35.97 × 90 + 7.61 × 92) / 365 = 126.19, so the annual figure is a day-weighted mean.

### Inferences
- **Turkey's three layers map as follows.** Cleared: DA LMP. Operator-administered: RT LMP is not administered, because it comes from an LP, and SMF has no real twin. Tariff-like formula: uplift allocation and capacity charges. The penalty layer shrinks and the locational layer grows.
- **A deviation pays once here, not twice.** It settles at RT LMP. The extra cost comes through uplift allocation, which depends on everyone's costs that day and is known only after the fact. That is harder to forecast than KÜPST.
- **eptr2's cost-calculator idea transfers as uplift and FTR calculators.** The rules are in M28 and MS-OP-029. MISO's guide runs to 401 pages, which is a sizable moat.
- **MISO's ex-post LMP can sit above any accepted offer's marginal cost** for fast-start reasons, a mild echo of SMF being set by an offer nobody received.

### Gaps
- Manual-level text only for PJM's OR credit segments, and M28 §5.2 has many special cases I did not transcribe.
- PJM's ELCC class ratings and the 2028/29 Table 3 Gross CONE and EAS values did not extract from the PDF, so I give the VRR formula without a numeric curve.
- MISO's exact RSG Distribution arithmetic (first-pass, Constraint Contribution Factors) was not worked through.
- I did not reconcile any MISO or PJM settlement against a real statement, since statements are private.

## Which systems need an account or membership, and what stays closed to the public?

### Takeaway
Most prices and system totals are free. The real barriers are operational: a PJM account for its API, a US address or whitelisted IP for MISO's API, and redistribution terms that bite directly on a data business. Unit output, nodal load, unit outages, capacity commitments and bilateral positions are closed at both operators.

### Cited Findings

| System | Access level | Cost |
|---|---|---|
| Data Miner UI | Open | Free **[P]** |
| Data Miner API | Free key, PJM account. Non-member states internal use by email | Free **[P]** |
| Data Viewer | Guest, or registered for personal views | Free **[P]** |
| RPM, FTR result files, LMP Model | Open | Free **[L]** |
| Markets Gateway, Capacity Exchange, FTR Center, InSchedule, Power Meter, MSRS, eCredit, DR Hub | Participants | Membership **[P]** |
| eDART, ExSchedule, OASIS | Account | Not established **[P]** |
| MISO Market Reports, Public API | Open | Free **[L]** |
| MISO Data Exchange | Website account plus subscription, US or whitelisted IP | Free **[P]** |
| MISO Market Portal, MECT | Participants | Registration **[P]** |

Sources: [PJM Tools](https://www.pjm.com/markets-and-operations/etools), [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf), [MISO FAQ](https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us).

**PJM licence: the sources do not fully agree.**
- Terms of Use §1: you may use the data "for your internal business use or commercial purposes, including publishing and making derivatives of the Data, Members may republish data, however non-members are specifically prohibited from republishing data" **[P]** — [Terms](https://www.pjm.com/-/media/DotCom/etools/edatafeed/data-license-agreement-edata-feed-data-miner-2.pdf)
- Data Miner page: "for internal use only and redistribution of information and or data contained in or derived from Data Miner is strictly prohibited without an active PJM Membership. A minimum level of Associate Membership is required" **[P]** — [Data Miner page](https://www.pjm.com/markets-and-operations/etools/data-miner-2)
- API Guide (2026-02-10): commercial use "including publishing and making derivatives" needs membership, Associate at minimum **[P]** — [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf)
- Portal widget: redistribution needs "an effective PJM-issued Redistribution License" **[P]** — [widget](https://apiportal.pjm.com/content/html_widgets/dhb6u.html)
- Associate Membership costs $2,500 a year, carries no vote and no market participation **[P]** — [M33 §2](https://www.pjm.com/-/media/DotCom/documents/manuals/m33.pdf). Full members pay $5,000 plus application fees **[P]** — same source.
- Terms §3: violation "will result in suspension of access". §2 bars reverse engineering the source of the data **[P]** — [Terms](https://www.pjm.com/-/media/DotCom/etools/edatafeed/data-license-agreement-edata-feed-data-miner-2.pdf)
- Terms §10(d): export-control language on making the data available abroad **[P]** — same source. Pennsylvania law and courts (§10(g)) **[P]** — same source.

**MISO licence.**
- Website terms: "You are not permitted to modify, publish, transmit, participate in the transfer or sale of, reproduce, create derivative works of, distribute, publicly perform, publicly display or in any way exploit any of the materials or content on this Website or the App in whole or in part" **[P]** — [Legal and Privacy](https://www.misoenergy.org/meet-miso/legal-and-privacy/)
- No market-data carve-out appeared in that text. Every Market Reports guide also carries a no-warranty disclaimer **[P]** — [DA Cleared Offers guide](https://docs.misoenergy.org/marketreports/Day-Ahead%20Cleared%20Offers_Day-Ahead%20Cleared%20Offers%20Readers%20Guide.pdf)

**Closed at PJM, in PJM's words** **[P]** — [Data Availability](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-availability)
- Individual generator output: "including output at a single point in time, over an hour, over a year".
- Nodal load: load at an individual location.
- Capacity commitments in RPM.
- Individual generator outages: "PJM only releases aggregated information".
- Unmasked offers.
- Locational data: station, generator and pricing-node coordinates are Critical Energy Infrastructure Information, so no latitude and longitude.
- Shape files of the grid, generators or zones.

**PJM's aggregation test** **[P]** — [M33 §6.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m33.pdf)
- Posted aggregates need "more than three (3) market participants' data", and an area "no smaller than a PJM transmission zone".
- Fuel mix needs at least three resources per fuel category.
- Exceptions: event reports published at least 60 days later can name a resource, its status and output for 24 hours either side. Uplift is postable if at least a zone and one operating day. RMR and DOE 202(c) cost rates are not confidential.

**Closed at MISO.** Nodal load per resource, unit-level output and offers before 90 days do not appear in any report I saw. MISO's outage feeds are aggregate **[L]**. I did not read Tariff text on this.

### Inferences
- **Tideseed's likely structure is a client library, not a hosted redistributor.** If users bring their own PJM key and fetch directly, Tideseed distributes code rather than data. A hosted US dataset would need at least Associate Membership for PJM, and legal review of MISO's terms. This is an engineering reading, not legal advice.
- **The no-coordinates rule hurts.** EPTR's UEVÇB lists tie to known plants. In PJM and MISO, a map from node to plant has to be rebuilt from names plus EIA data.
- **`gridstatus` is a data point, not a permission.** Its `MISOAPI` class rotates multiple keys. Whether that fits MISO's terms is unknown, so do not copy it blindly.
- **Do not reuse keys embedded in web bundles.** `gridstatus` hard-codes a key lifted from PJM's site for the interconnection queue endpoint **[S]** — [pjm.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/pjm.py). I did not use it, and I would keep it out of any Tideseed product.

### Gaps
- PJM's redistribution licence itself: terms, fee, and how it relates to membership. I found only the two mentions above.
- Data Exchange Terms of Use.
- MISO Tariff provisions on data release.
- Whether MISO enforces website terms against market data.
- Which version of the PJM wording governs. Terms §10(f) says the Governing Agreements control, but none of these texts is one.

## When are offers, bids and unit-level data released, at what lag and masking?

### Takeaway
MISO releases cleared offers and bids at exactly 90 days with randomized IDs. PJM releases offers at four months, masked. Unit-level plans before delivery, which Turkey publishes as KGÜP, do not exist publicly in either market. The reversal is FTRs: both operators publish cleared FTR positions by participant, which is the only named position data, and uplift is published by named resource.

### Cited Findings

| Data | PJM | MISO |
|---|---|---|
| Energy offers | `energy_market_offers`, four months, "masked to prevent identification" (FERC requirement) **[P]** | `_da_co.zip`, `_rt_co.zip`: 90 days **[L]**, guide says three months **[P]** |
| Fields | `unit_code`, 10 MW and price pairs, slope flag, no-load, cold, intermediate, hot start, max daily starts, min run time, eco max and min aggregates **[P]** | Region, Unit Code, times, eco and emergency limits, flags, self-schedule, cleared MW, 10 price and MW pairs, slope, ESR storage limits **[L]** |
| Coverage | Offers into the energy market **[P]** | Cleared offers **[P]**. RT file has 12 cleared-MW columns per hour **[L]** |
| Masks | Not documented further | "A consistent number unique to each unit", prefixed by a letter "indicating the version of randomizing" **[P]**. Since 2017 no unit type, LMP or owner code **[P]** |
| Demand and virtual bids | `hrl_da_demand_bids`, `hrl_da_incs_decs`: aggregated by price point, no identity **[P]** | `_bids_cb.zip`: bid-level, 90 days, `Market Participant Code` (masked, consistent), `MW`, `LMP`, type F fixed, P price-sensitive, D decrement, I increment, up to 9 price and MW pairs **[L, P]** |
| Reserve offers | Not found as a feed | `_asm_da_co.zip`, `_asm_rt_co.zip`, 90 days, with MCPs and cleared MW **[L]** |
| FTR bids | `ftr_bids_mnt`, `_annual`, `_long_term`: no participant field **[P]** | `_ftr_mpma_bids_offers.zip`: 90 days after results, masked Asset Owner ID **[P]** |
| FTR results | **Named.** `Participant`, FTRID, source, sink, class, MW, price. 2026/27 annual round 1: 117,990 rows, 244 participants **[L]** | **Named.** `MarketParticipant`, FTRID, source, sink, type, class, MW, ClearingPrice. Nov-2026 MPMA: 121,159 rows, 147 participants **[L]** |
| Capacity offers | Commitments confidential **[P]**. Aggregate supply curves, resource list **[L]** | ZRC offers as price and quantity pairs one month after, no names **[P]** |
| Uplift | `gen_specific_uplift_credit`: `generator`, zone, `pnode_id`, category, credit. Monthly, one-month lag, FERC Order 844 **[P]** | `_Total_Uplift_by_Resource.xlsx`: named CPNode, e.g. `ALTE.1ROCKGEN`. Publish 2026-11-01 for August 2026 **[L]** |
| Commitments | `ops_init_commit`: by zone, eco max, reason **[P]** | `RealTimeRSGCommitments`: constraint text, total eco max, `NUM_RESOURCES` "3 or less" **[L]** |
| Outages | Aggregate only **[P]** | Aggregate daily MW **[L]**. `_sr_lt.xls` long-term schedule, weekly **[L]** |
| Forced outage rates | `mnt_efor`: by unit type **[P]** | Not found |
| DR | Monthly, "for a random day during the month", by site type, no identity **[P]** | Inside `_da_co` as curtailment fields **[L]** |

Sources: [Data Availability](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-availability), [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf), [Data Directory](https://www.pjm.com/markets-and-operations/data-dictionary), [release notes](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx), [DA Cleared Offers guide](https://docs.misoenergy.org/marketreports/Day-Ahead%20Cleared%20Offers_Day-Ahead%20Cleared%20Offers%20Readers%20Guide.pdf), [Cleared Bids guide](https://docs.misoenergy.org/marketreports/Cleared%20Bids_Day-Ahead%20Cleared%20Bids%20Readers%20Guide.pdf), [FTR guide](https://docs.misoenergy.org/marketreports/FTR%20Annual%20Auction%20Bids%20and%20Offers_FTR%20Auction%20Bids%20and%20Offers%20Readers%20Guide.pdf), [BPM-011](https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip), [PJM annual results](https://www.pjm.com/-/media/DotCom/markets-ops/ftr/annual-ftr-auction/2026-2027/2026-2027-annual-auction-round-1-results.xlsx).

MISO's 90-day lag, measured from `Last-Modified` **[L]**:

| File | Posted | Lag |
|---|---|---|
| `20260630_da_co.zip` | 2026-09-28 | 90 days |
| `20260701_da_co.zip` | 2026-09-29 | 90 days |
| `20260725_da_co.zip` | 2026-10-23 | 90 days |
| `20260731_da_co.zip` | 2026-10-29 | 90 days |
| `20260801_da_co.zip` | 2026-10-30 | 90 days |

The catalog's newest entry on 2026-11-01 was `20260803_da_co.zip`, also 90 days **[L]**.

Live detail. `A3153` appeared as the same unit on 2026-07-31 and 2026-08-01, with its first offer price moving from 14.65 to 14.13 **[L]**. The bid file for one day has about 227,000 rows: 114,950 D, 104,871 I, 6,441 F, 777 P **[L]**.

### Inferences
- **Turkey publishes what the US hides, and the US publishes what Turkey hides.** Baseline hypotheses, tested. Unit-level plans ahead of delivery: not public in either market. Company-level spot positions: not public. Company-level FTR positions: public and named. A single login: PJM has one account across tools; MISO has one website profile.
- **Masked offers are still rich.** A 90-day-old cleared stack with no-load and start costs, masked but stable, supports merit-order modelling that EPTR's aggregated curve does not. The version letter in MISO's code warns that a mask can reset.
- **FTR results give you a participant-level view of congestion positioning,** which is the closest US substitute for eptr2's `get_org_estimated_activity`. MISO's Nov-2026 file alone has 147 participants.
- **Three-month-old offers have value only for structural study.** They will not support day-ahead trading signals, where EPTR's KGÜP does.

### Gaps
- PJM's masking method and whether `unit_code` is stable through time.
- Whether PJM's `gen_specific_uplift_credit.generator` is a plain name. The field exists, but I could not query it.
- Which FERC order sets PJM's four-month lag. The page says only that FERC requires it.
- MISO Tariff basis for the 90-day lag.

## How do the eptr2 data types map onto PJM and MISO?

### Takeaway
Prices, load, fuel mix and forecasts map well, and at finer location and time than EPTR. Intraday market data, imbalance prices and quantities, instructions, unit plans, unit output, settlement generation and consumption, renewable support and gas have no public equivalent. Some of these are design differences and some are confidentiality rules.

### Cited Findings

Sources for this section **[P]** unless tagged: feed names from the [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf), MISO report and endpoint names from the [mapping document](https://cdn.misoenergy.org/Data%20Exchange%20Report%20to%20Endpoint%20Mapping726669.pdf), MISO timing from the live file stamps above. Where "feed page" is written, the PJM delay lives on a feed definition page I could not read. PJM cells with no delay stated are in the same position: use the timing facts in the cards and cycle tables, and confirm the rest on the feed page with a key. The "Why, if none" column is my reading unless a source is given.

**Day-ahead market (GÖP)**

| eptr2 key | Turkish term | PJM | MISO | Why, if none |
|---|---|---|---|---|
| `mcp` | PTF | `da_hrl_lmps`. Hourly, per pnode, with energy, congestion, loss. By 13:30 EPT D-1 | `YYYYMMDD_da_expost_lmp.csv`, Data Exchange Day-Ahead Ex-Post LMP. Hourly, per CPNode. 13:30 to 16:30 EPT D-1 | |
| `interim-mcp` | K.PTF | No public equivalent | Closest: `_da_exante_lmp.csv`, 13:30 EPT D-1, but a different pricing method | No objection window in the data |
| `dam-clearing` | GÖP Eşleşme Miktarı | `hrl_dmd_bids` (hourly DA demand bid by area), `day_inc_dec_utc` (daily virtual MWh). Feed page | `_da_ex_rg.xlsx`, Day-Ahead Cleared Demand, Cleared Generation Physical and Virtual. Hourly by region | No org view |
| `dam-volume` | GÖP İşlem Hacmi | No feed. IMM reports | `_sr_ctsl.pdf` Cost to Serve Load, monthly | Computable only from private volumes |
| `supply-demand` | GÖP Arz-Talep | No public D-1 curve. Rebuild from `energy_market_offers` plus `hrl_da_demand_bids`, four months late | Rebuild from `_da_co` plus `_bids_cb`, 90 days late, cleared only | Offers confidential until lag |
| `dam-bid`, `dam-offer` | Teklif Edilen Miktar | `hrl_da_demand_bids`, `hrl_da_incs_decs`, `energy_market_offers` | `_bids_cb.zip`, `_da_co.zip` | |
| `pi-bid`, `pi-offer` | Fiyattan Bağımsız | Fixed demand not split out. Self-schedule in `rt_and_self_ecomax` | Type F in `_bids_cb`; `Self Scheduled MW` in `_da_co` | |
| `dam-block-*`, `dam-flexible-*` | Blok, Esnek | None. Closest fields: `no_load_cost`, `cold_start_cost`, `min_runtime` | None. `_da_co` carries limits and flags | Commitment is solved by SCUC from three-part offers, so no block products exist |
| `dam-diff` | GÖP Fark Tutarı | `prelim_or_rates` (daily rate), `uplift_credits_by_zone`, `uplift_charges_by_zone` | `_Daily_Uplift_by_Local_Resource_Zone.xlsx` (monthly), `_ms_rsg_srw.xlsx` | |

**Intraday market (GİP)**

| eptr2 key | Turkish term | PJM | MISO | Why, if none |
|---|---|---|---|---|
| `wap`, `idm-qty`, `idm-volume`, `idm-log`, `idm-mm-*`, `idm-ob-qty`, `idm-summary`, `idm-contract-list`, `idm-order-history` | GİP | No public equivalent | No public equivalent | Neither operator runs continuous intraday trading. Hourly offer updates and RT LMP do that job. Closest forward-looking signal: PJM `five_min_itsced_lmps`, MISO `GetExAnteLmp` |

**Balancing, imbalance and congestion (DGP)**

| eptr2 key | Turkish term | PJM | MISO | Why, if none |
|---|---|---|---|---|
| `smp` | SMF | Live `rt_unverified_fivemin_lmps`; verified `rt_fivemin_hrl_lmps`, `rt_hrl_lmps`; final `rt_fivemin_mnt_lmps`, `rt_da_monthly_lmps`. 5-minute | Live `GetRealTimeFiveMinExPost`, `GetLmpConsolidatedTable`; `_rt_lmp_prelim.csv` D+1; `_rt_lmp_final.csv` about D+4; `_5MIN_LMP.zip` weekly | |
| `smp-dir` | Sistem Yönü | None. Closest: `area_control_error`, shadow prices | None. Closest: `/api/Ace`, `/api/BindingConstraints/RealTime` | No net-direction concept: the LP clears every 5 minutes |
| `mcp-smp-imb` | PTF, SMF, SDF | No imbalance price. Use `da_hrl_lmps` and `rt_hrl_lmps` | Same with ex-post files | Deviations settle at RT LMP |
| `bpm-up`, `bpm-down`, `bpm-orders`, `bpm-orders-w-avg` | YAL, YAT, Talimatlar | None. Closest: `dispatched_reserves`, `ops_init_commit`, `off_cost_ops` (monthly) | None. Closest: `RealTimeRSGCommitments`, `YYYY_Historical_RT_RSG_Commitment.csv` | Unit dispatch is confidential |
| `imb-qty`, `imb-vol`, `imb-qty-g` | Dengesizlik | None | None | Participant statements, in MSRS and Market Portal |
| KÜPST | Plan sapma | Closest: `prelim_or_rates` balancing deviation rates | Closest: Excessive/Deficient Energy Deployment Charge, no public series | Allocation, not a penalty formula |
| `congestion-cost` | Kısıt Maliyeti | `da_marginal_value`, `rt_marginal_value` (5-minute), `da_transconstraints`. Totals only in IMM reports | `_da_bc.xls`, `_rt_bc.xls`, `YYYY_*_bc_HIST.csv`, `Revenue Inadequacy`, `Excess Congestion Fund` | |
| `iskk` | Kayıp Katsayısı | Loss price in LMP; `gen_ehv_losses` in Data Directory | MLC in LMP | Marginal losses, not a coefficient |
| `zero-balance` | Sıfır Bakiye | Market Revenue Neutrality Offset, no public feed found | `SRW Revenue Neutrality Uplift (xlsx)`, catalog daily | |

**Generation**

| eptr2 key | Turkish term | PJM | MISO | Why, if none |
|---|---|---|---|---|
| `kgup`, `kgup-v1`, `dpp-bulk`, `kudup` | KGÜP, KUDÜP | None at unit level. Closest: `rt_and_self_ecomax`, `day_gen_capacity.total_committed` | None at unit level. Closest: Day-Ahead Cleared Generation, `_mom.xlsx`. Masked unit MW in `_da_co` at D+90 | Generator schedules are confidential |
| `eak` | Emre Amade Kapasite | `day_gen_capacity` (eco max, emergency max, committed), `gen_outages_by_type`, `frcstd_gen_outages` (three months ahead) | Offered Generation ECOMAX and ECOMIN, Committed ECOMAX, `_mom.xlsx` | System-level only |
| `rt-gen`, `rt-gen-bulk` | Gerçek Zamanlı Üretim | `gen_by_fuel` hourly, `five_min_solar_generation`, `instantaneous_wind_gen`. No plant | `/api/FuelMix` 5-minute, `_sr_gfm.xlsx` D+1, `historical_gen_fuel_mix_YYYY.xlsx`. No plant | Unit output confidential |
| `uevm` | UEVM | None | None | Metered unit output confidential. For federal substitutes such as EIA-923 and EPA CAMPD, see `05-federal.md` |
| `lic-pp-list` | Lisanslı Santral | RPM existing resource list (1,328 lines in 2028/29 **[L]**), queue pages, GATS | GI queue API at `www.misoenergy.org/api/giqueue/getprojects` **[S]**, CleanCounts | |

**Consumption and bilateral contracts**

| eptr2 key | Turkish term | PJM | MISO | Why, if none |
|---|---|---|---|---|
| `rt-cons` | Gerçek Zamanlı Tüketim | `inst_load` (stamps every 5 seconds), `hrl_load_prelim`, `ops_sum_prev_period` | `/api/RealTimeTotalLoad` 5-minute | |
| `load-plan` | Yük Tahmin Planı | `load_frcstd_7_day`, `very_short_load_frcst` (5-minute), `load_frcstd_hist` (eight forecasts a day) | `/api/RealTimeTotalLoad` MTLF hourly, `_df_al.xls`, `_rf_al.xls`, Medium Term Load Forecast endpoint | |
| `uecm` | UEÇM | `hrl_load_metered` by zone (EDC-supplied), `load_recon_bill_deter_hrly` | `_df_al.xls`, Actual Load endpoint | Zonal, not meter point |
| `st-uecm`, `su-uecm` | Serbest Tüketici, Tedarik Yükümlülüğü | None | None | Retail choice is state-level |
| `long-term-demand-forecast` | Talep Tahmini | Annual Load Report tables, for example `2026-load-report-tables.xlsx` | Not checked | |
| `bi-long`, `bi-short`, `bi-euas` | İkili Anlaşma | None | None | Internal schedules are private. FERC Electric Quarterly Reports are the likely external route, see `05-federal.md`. MISO ships a guide for them, MS-OP-030, in the [BPM-005 package](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) |

**Renewables (YEKDEM)**

| eptr2 key | Turkish term | PJM | MISO | Why, if none |
|---|---|---|---|---|
| `ren-rt-gen` | YEKDEM Üretim | `wind_gen`, `solar_gen` hourly, RTO | `/api/WindSolar/getwindactual`, `getsolaractual` | No support-scheme fleet |
| `ren-uevm`, `ren-ul-*`, `ren-unit-cost`, `ren-lic-cost`, `ren-income`, `ren-total-cost` | YEKDEM maliyet | None | None | No federal feed-in scheme in the ISO. State RPS and RECs sit outside |
| `ren-capacity`, `ren-participant-list` | Kurulu Güç, Katılımcı | GATS `RenewableGeneratorsRegisteredInGATS` | CleanCounts public registry | |
| `wind-forecast` | RİTM | `hourly_wind_power_forecast`, `five_min_wind_power_forecast`, `hourly_solar_power_forecast`, `five_min_solar_power_forecast`, with `evaluated_at` | `/api/WindSolar/getwindforecast`, `getsolarforecast` | No quantiles, so RİTM's Q5 to Q95 has no twin in the feeds I read |

**Ancillary, capacity, outages, transmission, reference**

| eptr2 key | Turkish term | PJM | MISO | Why, if none |
|---|---|---|---|---|
| `anc-pfk`, `anc-pf-qty` | PFK | Closest reserve products: `da_reserve_market_results`, `reserve_market_results`, `ancillary_services` | `_asm_expost_damcp.csv`, `_asm_rtmcp_final.csv`, spin columns | No priced primary frequency product found |
| `anc-sfk`, `anc-sf-qty` | SFK | `reg_market_results`, `reg_prices` (5-minute), new RegUp and RegDn feeds from 2026-12-01 | Regulating MCP in `_asm_*`, `GetAncillaryServicesMcp` | |
| Capacity mechanism | Kapasite Mekanizması | RPM results, `$/MW-day` by LDA, three years forward | PRA results, by season and LRZ, weeks forward | Auction-based, on the public site, unlike TEİAŞ's lists |
| `mms` | PMS | None by unit. `gen_outages_by_type`, `frcstd_gen_outages`, `transmission_limits` | None by unit. `GetGenerationOutagesPlusMinusFiveDays`, `_sr_lt.xls`, Real-Time Outages endpoint | Unit outages confidential |
| `planned-outages`, `unplanned-outages` | Dağıtım kesintisi | None | None | Utility level |
| `line-capacities` | Hat Kapasiteleri | `transfer_limits_and_flows`, `ops_sum_frcstd_tran_lim`, `da_interface_flows_and_limits`, OASIS ATC | OASIS | |
| `capacity-demand` | Kapasite Talepleri | OASIS transmission requests | OASIS | No explicit border auction |
| `nominal-capacity` | Nomine Kapasite | `rt_scheduled_interchange`, `act_sch_interchange`, `five_min_tie_flows`, `ops_sum_prjctd_tie_flow`, `state_net_interchange` | `_sr_nd_is.xls`, `GetNsi`, `GetNai`, Historical NSI | |
| `tcat-*` | NTC tahmini | `ops_sum_frcstd_tran_lim` | None found | |
| `market-participants`, `gen-org`, `gen-uevcb`, `pp-list` | Katılımcı, UEVÇB | `pnode`, `agg_definitions`, bus model | `/aggregated-pnode`, CP Node cross reference | No unit register |
| `eic-*` | EIC | None | None | NERC and EIA identifiers do this job |

**Derivatives, gas, certificates, hydro**

| eptr2 key | Turkish term | PJM | MISO | Why, if none |
|---|---|---|---|---|
| `vep-*`, VİOP | Vadeli | FTR auctions are the only ISO forward product I found | Same, `_ftr_mpma_results.zip` | No ISO-run power futures in either catalog. Third-party exchanges were not researched here |
| `ng-*` | Doğal gaz | None. "Gas Pipeline" is a participant notification tool | None. Gas notifications page only | Gas is outside the ISO |
| `yek-g-*` | YEK-G | GATS for volumes. No public price | CleanCounts | |
| `dams-*` | Barajlar | None. Hydro only in fuel mix | None | Federal and owner data |

### Inferences
- **Only a minority of eptr2's GÖP, DGP and generation keys have direct analogues, by my rough reading of the tables above.** The rest fall away, while new data types appear: congestion components, shadow prices, FTR, virtual volumes, reserve zones.
- **A US `eptr2` needs a new core key set.** Suggested first keys: `da-lmp`, `rt-lmp-5min`, `rt-lmp-final`, `nodes`, `hubs`, `constraints`, `load`, `load-forecast`, `fuel-mix`, `wind-solar`, `reserves`, `offers-masked`, `ftr-results`, `uplift`.
- **`org_id` logic moves to FTR results.** This is the one place a company filter makes sense.

### Gaps
- Delays for many PJM feeds, as stated above.
- I confirmed the MISO endpoint names by the mapping document and third-party code, not by calling them.
- `gen_ehv_losses` is in the Data Directory but has no section in the API Guide, so its current status is unclear.

## What changed in 2025 and 2026?

### Takeaway
MISO changed its plumbing: new Data Exchange, and a forced move of real-time feeds to JSON at new URLs, while pausing its plan to remove reports from the website. PJM tightened API security and non-member access, and on 2026-12-01 splits regulation into two products, which changes feeds. Capacity pricing saw cap-and-floor extensions in PJM and the first demand-curve auctions in MISO.

### Cited Findings

| Date | Who | Change | Evidence |
|---|---|---|---|
| 2024-12-16 | MISO | BPM-005 resettlement timebar rewritten for ER25-117 | [P] [BPM-005](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) |
| 2025-01 to 2025-05 | MISO | Data Exchange User Guide published (URL stamp 2025-01-24, file 2025-05-15). Launch date itself not stated | [P] [User Guide](https://cdn.misoenergy.org/MISO%20Data%20Exchange%20User%20Guide674561.pdf) |
| Delivery year from 2025-06-01 | PJM | Accredited UCAP in the Forecast Pool Requirement, and VRR plotted in UCAP | [P] [M18](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf) |
| Spring 2025 | MISO | First auction on a Reliability Based Demand Curve, the 2025/26 PRA: summer $666.50/MW-day, annual about $215 | [P] rules in [BPM-011](https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip); [S] prices via sibling capacity note, citing [2025 MISO SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf) |
| 2025-07-19 | MISO | Meter data rules updated per ER25-1729 | [P] [BPM-005](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) |
| 2025-09-09 | PJM | `download=true` stopped always gzipping | [P] [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf) |
| 2025-09-26 | PJM | API Guide v14: new samples, security tooling | [P] same |
| 2025-09-30 | PJM | Data Miner release 25.09: `reg_prices` columns renamed (`reserve_quantity` to `regulation_quantity`, `performance_clearing_price` to `mileage_clearing_price`), Marginal Benefits Factor removed. In regulation results, RegA and RegD hourly mileage now null, which marks the retirement of the two-signal design | [P] [release notes](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx) |
| 2025-09-30 | MISO | BPM-002 r26: Pricing VOLL and System VOLL, retires Temperature Sensitive Max Limits | [P] [BPM-002](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) |
| 2025-11-01 | PJM | Security appliance enforces strict HTTP. A `GET` with a body is rejected. TLS 1.2 required, Windows 2012 unsupported | [P] [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf) |
| 2025-11-19 | PJM | Release 25.11: Daily Generation Capacity date bug fixed, data **reloaded from 2012**. Marginal emission feed descriptions and the Settlements Verified Hourly LMPs update availability revised | [P] [release notes](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx) |
| 2025-12-12 | MISO | RT feeds JSON-only at new URLs, on `public-api.misoenergy.org`. Old broker stubbed | [P] [notice](https://www.misoenergy.org/markets-and-operations/rtdataapis/), [L] |
| 2025-12-17 | PJM | Quarterly model update | [P] [LMP Model](https://www.pjm.com/markets-and-operations/energy/lmp-model-info.aspx) |
| Undated, live 2026-11-01 | MISO | "MISO is pausing its previously announced plan to discontinue posting Pricing and Load, Generation, and Interchange market reports", while the FAQ still says they will eventually go | [P] [Market Reports](https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/), [FAQ](https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us) |
| 2026-01-08 to 2026-12-31 | PJM | Reserve requirements raised 20% on the largest contingency | [P] [Upcoming Changes](https://www.pjm.com/markets-and-operations/etools/upcoming-changes) |
| 2026-02-10 | PJM | API Guide v15: non-member email confirmation process, security notes | [P] [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf) |
| 2026-03-31 | MISO | BPM-010 r22: ZBR modelling, unit max MW clarifications | [P] [BPM-010](https://cdn.misoenergy.org/BPM-010%20Network%20and%20Commerical%20Models49557.zip) |
| 2026-04-28 | MISO | 2026/27 PRA posted: summer $424.30/MW-day, annual $126.19 | [S] [Enel, via sibling note](https://www.enelnorthamerica.com/insights/blogs/miso-2026-2027-capacity-auction-results) |
| 2026-04-29 | PJM | 2028/29 planning parameters. FERC ER26-1556 set $325.00 cap and $175.00 floor. ER26-455 periodic review: new VRR, CONE | [P] [parameters](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-report.pdf) |
| 2026-06 to 2026-12 | PJM | Long-term FTR auction 2027/30, rounds 1 to 4 scheduled across these months | [P] [schedule](https://www.pjm.com/-/media/DotCom/markets-ops/ftr/ftr-allocation/ftr-market-schedule/2026-ftr-arr-market-schedule.xlsx) |
| 2026-07 | PJM | 2028/29 BRA cleared at the $325.00 cap, 6,831.3 MW short of requirement, DER under Order 2222 eligible with no offers | [P] [results](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf) |
| 2026-07-12 | MISO | BPM-005 r29 annual review | [P] [BPM-005](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) |
| 2026-07-15 | MISO | Pricing correction pack for that operating day | [P] [Market Reports](https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/) |
| 2026-09-16 | PJM | Quarterly bus model update | [L] [file](https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-bus-model-updates/2026/20260916-network-model-update.xlsx) |
| 2026-09-24 | PJM | M18 r63: VRR changes, GDECs (ER26-980), non-PAI penalty (ER26-2319) | [P] [M18](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf) |
| 2026-10-01 | MISO | BPM-011 r35: Energy Efficiency resources eliminated | [P] [BPM-011](https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip) |
| 2026 | MISO | RT Market Clearing Engine rebuild "expected to be completed in 2026", plus new Market User Interface | [P] [MSE](https://www.misoenergy.org/markets-and-operations/MSE/) |
| 2026-12-01 | PJM | Regulation Redesign Phase 2, moved from 2026-10-01: RegUp and RegDn separate, 30-minute offers | [P] [FAQ](https://www.pjm.com/-/media/DotCom/markets-ops/ancillary/regulation-redesign-phase-2-faqs.pdf) |
| 2026-12-01 | PJM | Data Miner release 26.12: four new feeds (Real-Time Ancillary Service Market Results, Regulation Market Data, Regulation Prices, Regulation Preliminary Billing Data), and ancillary LMP feeds get RegUp and RegDn labels, dropping the combined ones. Train from 2026-10-01 | [P] [release notes](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx) |
| 2026-12-10 | PJM | 2029/30 BRA; 2030/31 BRA 2027-05-10 | [P] [schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) |

Brief items that needed correcting:
- MISO's "real-time data broker" is gone as a working service. Use `public-api.misoenergy.org` **[P, L]**.
- "Data Miner 2" is now "Data Miner", though the URL stays `dataminer2.pjm.com` **[P, L]**.
- PJM's DA close is 11:00 EPT and MISO's 10:30 EPT, with results due at 13:30 EPT for both **[P]**.
- `www.misoenergy.org/.../real-time--market-data/market-displays/` is 404, and on Monitoring Analytics `reports/reports.shtml` and `data/data.shtml` are 404 **[L]**. These were URLs I tried, so correct links matter more than the error.

### Inferences
- **The nearest pipeline breaks are PJM on 2026-12-01 and MISO's report retirement whenever it resumes.** Any code parsing "RTO Regulation Capability" must move to RegUp and RegDn names.
- **PJM's 2025-11-19 reload shows that history can change without a version.** `day_gen_capacity` has no `version_nbr` in its field list, so snapshot it.
- **MISO's direction of travel is keyed APIs for the same data.** A Turkey-hosted client on `docs.misoenergy.org` could lose its source when the pause ends. Plan for IP whitelisting now.
- **Compare with the baseline's date: EPTR's data model changes on 2027-01-01,** so a Tideseed release touching both markets will carry two model changes in one month.

### Gaps
- Launch date of the Data Exchange, and whether MISO has re-announced a report retirement date.
- FERC order citations for MISO's VOLL change. I have the BPM effect date, not the order, and search was exhausted.
- Whether PJM's Data Viewer, eDART or OASIS have retirement plans. I found none on [Upcoming Changes](https://www.pjm.com/markets-and-operations/etools/upcoming-changes) in the first eight items.
- Actual RT-MCE go-live date at MISO.
- PJM's market-rule changes beyond data effects, which belong to the wholesale-design notes.
