# Market data systems of NYISO, ISO New England and the non-RTO Southeast, mapped to EPTR

State of knowledge as of 2026-11-01 (tests ran about 18:13 to 18:52 UTC, which is 13:13 to 13:52 EST). The US left daylight saving time that morning.

Evidence tags, as in the baseline: **[P]** primary source I read (tariff, market rule, operator document). **[L]** my own live test on 2026-11-01. **[S]** secondary, including open-source client code and third-party catalogues. **[X]** I tried and was refused or could not reach it. Lines under "Inferences" are my reasoning.

Delay codes follow the baseline: D is the delivery day, so D-1 is the day before, D+1 the day after, M+1 the month after. Times are Eastern Prevailing Time unless stated.

**Read this first: NYISO was not live-tested.** Every NYISO file, web page and report below comes from NYISO's tariff, its market monitor, or client code, not from a live NYISO data file. The ISO-NE and EIA results are live. See the access table in the NYISO section. No search engine was available for most of this work either: the shared search budget ran out after two NYISO queries, so anything I could not reach by a known URL is listed as a gap.

## What does NYISO publish? Check the public MIS CSV archive, OASIS, the Decision Support System and ICAP results.

### Takeaway
NYISO publishes prices, load, reserves, constraints and uplift openly, by zone and by generator bus, and its public file archive appears to be moving from `mis.nyiso.com` to a new OASIS on `prod.nysdi.com` during 2025 and 2026. From this Turkish network neither host served a single data file: `*.nyiso.com` did not resolve and the new file host answered "Request blocked". Tideseed should test that from its own production network before planning any NYISO feed.

### Cited Findings

**Access status from this machine, 2026-11-01**

| Host | Result | Tag |
|---|---|---|
| `mis.nyiso.com`, `www.nyiso.com`, `dss.nyiso.com`, `icap.nyiso.com`, `oasis.nyiso.com`, `api.nyiso.com` | System DNS failed for all. The home router (192.168.1.1) timed out on `nyiso.com` while answering `iso-ne.com` and `example.org`. `/etc/hosts` held no entry and no proxy was set | [X] |
| Same hosts, one diagnostic lookup at public DNS (`dns.google`) | Answers exist. `mis` A 204.152.46.69; `dss` A 204.152.46.65; `oasis` CNAME `oasis.prod.nysdi.com`; `icap` CNAME `icap.prod.nysdi.com`; `api` CNAME `api.prod.nysdi.com`; `www` CNAME `prod.earch-wcm.com` | [L] |
| Resolver override to reach those addresses | Refused by this session's permission system as a containment escape. I did not retry it by any route, and no request ever reached `mis.nyiso.com` or `www.nyiso.com` | [X] |
| `https://oasis-postings.prod.nysdi.com/` and 6 file paths including `/LOAD_NAME/CSV/load.csv` | HTTP 403 from CloudFront, edge `IST50-P1`: "Request blocked". The text does not say whether the cause is geography or a WAF rule. I changed nothing to get past it | [X] |
| `https://oasis.prod.nysdi.com/` | HTTP 200, a 581-byte single-page app shell titled "OASIS", last modified 2026-10-01. Its JS asset path returned the same shell, so I learned nothing about the report list | [L] |
| `https://api.prod.nysdi.com/`, `https://icap.prod.nysdi.com/` | Connection refused | [X] |
| `https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf` | HTTP 200, 1,094 pages, "Document Published On: 10/29/2026". This is the source for all [P] NYISO facts below | [L] |

All `prod.nysdi.com` and `etariff.biz` requests above used normal system DNS and normal certificate checks, with no override. I learned the `api` and `icap` host names from the diagnostic lookup, before the override was refused.

**Card N1: Public MIS archive**

| Field | Value | Tag and source |
|---|---|---|
| Operator, URL | NYISO, `http://mis.nyiso.com/public/` | [S] [gridstatus nyiso.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py) |
| Covers | About sixty report families: LBMP, ancillary prices, load forecast, actual load, fuel mix, ATC/TTC, outages, constraints, interface flows, PAR flows, Lake Erie circulation, bid data, capacity reports, uplift, reference names | [S] [apis.io catalogue](https://apis.io/apis/nyiso/nyiso-mis-public-data/) |
| Scope and granularity | New York Control Area. 11 load zones for billing, 4 external zones, and bus-level generator prices. Hourly day-ahead, 5-minute real-time | [P] [MST 17.1.5](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| Access | Anonymous, no key, no account, per a third-party probe on 2026-07-27 that got 200 on five daily CSVs and a monthly zip | [S] [apis.io](https://apis.io/apis/nyiso/nyiso-mis-public-data/) |
| Interface | File path convention, not REST. `csv/{dataset}/{YYYYMMDD}{dataset}{_zone or _gen}.csv` and monthly `csv/{dataset}/{YYYYMM01}{name}_csv.zip`. NYISO publishes no OpenAPI or JSON contract | [S] [gridstatus](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py), [apis.io](https://apis.io/apis/nyiso/nyiso-mis-public-data/) |
| Rate limits, licence | I found none stated. The catalogue says no licence click-through | [S] [apis.io](https://apis.io/apis/nyiso/nyiso-mis-public-data/) |
| Python | `gridstatus` 0.37.0, released 2026-10-23, `NYISO` class. `pyiso` 0.4.0 dates from 2017. LLNL ISO-DART also lists a NYISO client | [L] [PyPI gridstatus](https://pypi.org/pypi/gridstatus/json), [PyPI pyiso](https://pypi.org/pypi/pyiso/json), [ISO-DART docs](https://software.llnl.gov/ISO-DART/user-guide/data-formats.html) |

**Card N2: New OASIS and `oasis-postings`**

| Field | Value | Tag and source |
|---|---|---|
| URLs | `https://oasis-postings.prod.nysdi.com/{FOLDER}/CSV/{YYYY/MM/DD}/{filename}-{YYYYMMDD}.csv`, plus `{FOLDER}/CSV/current.csv`, plus static `GENERATOR_NAME/CSV/generatorname.csv`, `LOAD_NAME/CSV/load.csv`, `GENERATION_MAINTENANCE_REPORT/CSV/gen_maint_report.csv`. The client cites `https://oasis.prod.nysdi.com/AREA_CONTROL_ERROR` as a source page | [S] [gridstatus](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py) |
| Status | `gridstatus` now reads most series from this host. A code comment says the load forecast "switches only where mis.nyiso.com stopped", at 2026-10-12 | [S] same |
| History | First file dates the client reads from this host: `DAM_LBMP_ZONE` and `DAM_LBMP_GEN` 1999-11-18, `RT_TW_LBMP_ZONE` and `_GEN` 1999-11-18, `RT_ACTUAL_LOAD` 2001-05-26, `RT_ASP` 2005-01-05, `RT_LBMP_GEN` 2007-01-01, `RT_LBMP_ZONE` 2025-12-06, `DAM_ASP` 2026-03-29, `ISO_LF` 2026-10-12 | [S] same |
| Traps | No equivalent of the old P-7 list page, so post time comes from the `Last-Modified` header. The certificate chains to GlobalSign Root R46, which urllib's default store often lacks. ACE zips exist here only from 2026-09 | [S] same |

**Card N3: Decision Support System.** I could not open anything. `dss.nyiso.com` has a public DNS answer, and no document I read describes the system. Treated as unconfirmed under Gaps.

**Card N4: ICAP results.** `icap.nyiso.com` points to `icap.prod.nysdi.com`, which refused the connection **[X]**. The client pulls monthly capacity market reports from yearly document folders, `nyiso.com/documents/20142/{year_code}`, with a hand-kept table of year codes through 2026 (56195933 for 2026) **[S]** — [gridstatus](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py). The market has three auctions **[S]** — same. Corrected 2026-12-28 from "four localities": there are three Localities, Zone J, Zone K and the G-J group, plus the statewide area **[P]** — [MST 2.12](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf). Rules: LSEs must take part in the ICAP Spot Market Auction, and the ISO buys against a demand curve **[P]** — [MST 5.14.1.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf). Spot averaged $6.25/kW-month in NYC and $3.37 elsewhere in Q1 2026 **[S]** — [Q1 2026 monitor report](https://www.potomaceconomics.com/wp-content/uploads/2026/07/NYISO-Quarterly-Report_2026Q1_revised_7-20-2026.pdf).

**Report catalogue (names from client code [S], meaning from tariff [P] where stated)** — [gridstatus](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py)

| Data | MIS dataset | New folder | Timestamp convention | Turkish equivalent |
|---|---|---|---|---|
| Day-ahead LBMP | `damlbmp` (`_zone`, `_gen`) | `DAM_LBMP_ZONE`, `DAM_LBMP_GEN` | Start of 60 min | PTF |
| Real-time LBMP, 5-min | `realtime` (`_zone`, `_gen`) | `RT_LBMP_ZONE`, `RT_LBMP_GEN` | End of 5 min | SMF, roughly |
| Hourly time-weighted RT | `rtlbmp` | `RT_TW_LBMP_ZONE`, `RT_TW_LBMP_GEN` | Start of 60 min | none |
| Hour-ahead | custom report `ham_lbmp_gen` | not listed | not stated | none |
| Ancillary prices | `damasp`, `rtasp` | `DAM_ASP`, `RT_ASP` | Start | PFK, SFK prices |
| Actual load | `pal`, `palIntegrated` | `RT_ACTUAL_LOAD`, `INT_RT_ACT_LOAD` | Instantaneous; start of 60 min | `rt-cons` |
| Load forecast | `isolf` | `ISO_LF` | Start of 60 min | `load-plan` |
| Fuel mix | `rtfuelmix` | not listed | Instantaneous | `rt-gen` by source |
| Constraints | `LimitingConstraints`, `DAMLimitingConstraints` | `LIMITING_CONSTRAINTS`, `DAM_LIMITING_CONSTRAINTS` | End of 5 min; start of 60 min | `congestion-cost`, loosely |
| Interface limits and flows | `ExternalLimitsFlows` | `INTERFACE_LIMITS_FLOWS` | Start of 5 min | `line-capacities` |
| Real-time events | `RealTimeEvents` | `REAL_TIME_EVENT` | Instantaneous | none |
| BTM solar | `btmactualforecast`, `btmdaforecast`, `btminstalledcapacitytracking` | `BTM_ACTUAL_FORECAST`, `BTM_DA_FORECAST`, `BTM_INSTALLED_CAPACITY_TRACKING` | Start of 60 min; daily | unlicensed generation, loosely |
| Area control error | `ace_data` | `AREA_CONTROL_ERROR` zip | About 6-second, monthly archive | none |

**Which process creates what, and when** **[P]** — [MST](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf)
- Day-ahead: bids and LSE load forecasts due by 5 a.m. on the day before dispatch, fuel price updates by 4:45 a.m. (4.2.1.1).
- Security Constrained Unit Commitment, SCUC, sets day-ahead LBMPs. "By 11 a.m." the ISO posts the schedule, and "All schedules shall be considered proprietary" (4.2.5, 17.1).
- Real-Time Dispatch, RTD, runs every five minutes over five time points. Only the first is binding and the rest are advisory (17.1.2.1.1).
- RTD sets real-time LBMPs, and Real-Time Commitment, RTC, can set them at proxy buses under certain conditions (17.1).
- RTC runs every 15 minutes over ten points, 15 minutes apart. Corrected 2026-12-28: MST 2.18 gives a period of two hours and fifteen minutes, while MST 4.4.1.1 and the monitor say two and a half hours **[P]** — [MST](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf). It commits quick-start units and schedules external transactions **[S]** — [2025 monitor report](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf).
- A daily real-time file mixes rows: 5-minute RTD up to the latest interval, then 15-minute RTC after it **[S]** — [gridstatus](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py).

**IDs** 
- PTIDs identify locations. Tariff examples: external zones HQ 61844, NPX 61845, OH 61846, PJM 61847, with proxy buses `HQ_GEN_WHEEL` 23651, `N.E._GEN_SANDY_POND` 24062, `O.H._GEN_PROXY` 24063, `PJM_GEN_KEYSTONE` 24065 **[P]** — [MST 17.1.5](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf)
- Reference lists are `generatorname.csv` and `load.csv`. Gold Book sheets carry both a Generator PTID and an Aggregation PTID. The reference bus appears in the generator file as `NYISO_LBMP_REFERENCE` **[S]** — [gridstatus](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py)
- I found no document on how PTIDs change over time.

**Preliminary, final, corrections, resettlement** **[P]** — [MST Att. E and 7.4](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf)
- A price is treated as correct unless reserved. Notice to reserve a real-time price is due by 17:00 on the calendar day after the operating day. For a day-ahead price, notice is due before the operating day starts (20.3).
- A reserved price must be corrected within 2 business days (day-ahead) or 4 business days (real-time). After that, only FERC or a court can order a change (20.3).
- Errors count if the calculation is wrong, the wrong resource set the price, or the price was not posted in time (20.1).
- If recalculation is impractical, NYISO may draw on electrically similar points, surrounding intervals, RTC, day-ahead or RTD prices (20.2).
- Settlement: open for review for 5 months from the initial invoice. Generator and tie-line meters can be challenged for 55 days. Advisory settlement data comes within 90 days. A corrected invoice comes about 120 days after the initial one. LSE bus meter data closes around day 150 (7.4.1).
- Invoices are weekly and monthly (7.2.2).
- Uplift reports: zonal, daily by category, within 20 calendar days of month end. **Resource-specific, monthly total for each generator, within 90 days.** Both are updated about 120 days after the initial invoice. An operator-initiated commitment report is also required (4.1.3.2 to 4.1.3.4).

**Time and file traps** **[S]** — [gridstatus](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py)
- Files carry a `Time Zone` column of EDT or EST where present. Otherwise the repeated hour must be inferred per location.
- About the last ten days are plain CSV. Older days sit in the monthly zip **[P]** — [MIS list P-2A](https://mis.nyiso.com/public/P-2Alist.htm), ten daily files on 2026-12-28 (corrected 2026-12-28 from 7 days, the client's figure).
- The load forecast is published daily. NYISO's list shows stamps between 07:10 and 08:25 EST from 2026-12-18 to 2026-12-28 **[P]** — [MIS list P-7](https://mis.nyiso.com/public/P-7list.htm) (corrected 2026-12-28 from "7:55 a.m.", the client's figure).
- Some columns labelled MWH are really MW.
- BTM solar estimates arrive about 8 hours after the operating day.
- The congestion column sign is inverted. See the calculations section.

### Inferences
- **The move to `prod.nysdi.com` looks like a platform replacement, not a mirror.** `oasis`, `icap` and `api` all point there. A pipeline hard-coded to `mis.nyiso.com` may already be stale for some series.
- **The access failures may be location-based, but I cannot prove it.** Three hosts failed in three different ways. The common factor is this network, and the CloudFront edge was Istanbul. Check NYISO's terms and ask NYISO before designing around it.
- **EPTR comparison.** `All schedules shall be considered proprietary` is the opposite of KGÜP. Prices are richer than Turkey, unit plans far poorer.

### Gaps
- **No live NYISO data file was read.** So I could not confirm column names, delay after the hour or retention first-hand. Update 2026-12-28: the congestion sign is confirmed, see the sign trap in the calculations section. MIS still updates `isolf` and the two behind-the-meter files, by NYISO's own list pages, read from another network ([P-7](https://mis.nyiso.com/public/P-7list.htm)).
- **DSS.** I could not confirm what it holds, whether it needs an account, or whether it still runs. The two NYISO searches I got did not address it.
- **`api.nyiso.com`.** A hostname exists. I do not know if it is a public API.
- **Bid data file names.** The tariff sets the rule, and the catalogue lists "bid data", but I could not confirm the paths.
- **NYISO website terms and any redistribution licence.** Unread, because the site was unreachable. NYISO manuals (Day-Ahead Scheduling, Transmission and Dispatching, Accounting and Billing) were unreachable for the same reason.
- **Cause of the 403 and the DNS timeout.** Needs a test from another network, with the user's agreement.

## What does ISO-NE publish? Check ISO Express, the ISO Express web services API, disclosure reports and Forward Capacity Market results, plus day-ahead ancillary services.

### Takeaway
ISO-NE is the most open system tested: anyone can download nodal day-ahead and real-time prices, disclosure files and a named-asset uplift report as plain CSV with no account, and the REST API of about 90 resource groups adds only convenience behind a login. The catch is contractual, not technical: the site terms warn that non-personal use may infringe copyright, so Tideseed needs a licence answer before republishing.

### Cited Findings

**Card I1: ISO Express public CSV**

| Field | Value | Tag and source |
|---|---|---|
| Operator, URL | ISO New England, `https://www.iso-ne.com/isoexpress/`. Files under `/static-transform/csv/histRpts/...` and `/transform/csv/...` | [L] |
| Scope | Six New England states' control area. On 2026-10-01: 1,207 locations, being 1,139 network nodes, 32 hub nodes, 20 demand response zones, 8 load zones, 7 external nodes, 1 hub | [L] [DA file](https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261001.csv) |
| Granularity | Node, zone, hub. Hourly DA, 5-minute and hourly RT. Each row holds LMP plus energy, congestion and loss components | [L] same |
| Access | Open, no login. Static paths needed no cookie. I made every valid `/transform/csv/` call after one public page load had set session cookies, as the client does, so whether cookies are required is untested. My one cold call timed out, but that path later proved invalid (404) | [L], [S] [gridstatus isone.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/isone.py) |
| Format | Quoted CSV with row tags: `C` comment, `H` two header rows, `D` data, `T` trailer with line count | [L] |
| File size | DA or RT daily file about 2.4 MB, 28,968 data rows for 24 hours | [L] |
| Rate limits | None documented. Terms bar use that would "overburden" servers | [P] [legal page](https://www.iso-ne.com/legal-privacy) |
| Licence | "Any duplication of the Content or non-personal use may violate copyright, trademark, and other laws." Separately, public market information "may be made available to the public at large" with fees possible for handling | [P] [legal page](https://www.iso-ne.com/legal-privacy), [Information Policy 3.0(a)](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/attach_d/attachment_d.pdf) |
| Python | `gridstatus` `ISONE` class for public files. A code comment points to a separate `ISONEAPI` method, which I did not read | [S] [isone.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/isone.py) |

**Card I2: Web Services API v1.1**

| Field | Value | Tag and source |
|---|---|---|
| Base | `https://webservices.iso-ne.com/api/v1.1`, deployed November 2013 | [P] [web services page](https://www.iso-ne.com/participate/support/web-services-data) |
| Auth | HTTP Basic over TLS. Anonymous call to `/hourlylmp/da/final/day/20261001/location/4000.json` returned 401 with `Basic realm="DataSourceRealm"`. The WADL also returned 401. Documentation is public | [L] [docs](https://webservices.iso-ne.com/docs/v1.1/) |
| Account | Apply through ISO's Requests to Access Software and Systems page. I did not apply | [P] [web services page](https://www.iso-ne.com/participate/support/web-services-data) |
| Formats | XML and JSON, by file extension or Accept header | [P] [docs](https://webservices.iso-ne.com/docs/v1.1/) |
| Coverage | About 90 top-level resource groups and 490 distinct paths by my parse, including `hourlylmp`, `fiveminutelmp`, `daasreservedata`, `daasstrikeprices`, `genfuelmix`, `outages`, `fcmmra`, `fcmara`, `hbfcmara`, `ftrauctionresults`, `dayaheadconstraints`, `realtimeconstraints`, `fiveminuteconstraints`, `fifteenminuteconstraints`, `actualinterchange`, `sevendaywindpowerforecast`, `ncpc`, `monthlyassetncpc`, `locations` | [L] [docs](https://webservices.iso-ne.com/docs/v1.1/) |
| Rate limits | None in the documentation: zero hits for rate, throttle, quota | [L] same |
| Pattern | `/current`, `/day/{day}`, `/month/{month}`, `/info` | [P] same |

**Card I3: Disclosure reports.** See the offers section. **Card I4: FCM results and Card I5: DA ancillary** follow below.

**Catalogue with delay measured at 13:27 EST on 2026-11-01** **[L]**, from links on each [ISO Express report page](https://www.iso-ne.com/isoexpress/web/reports/pricing)

| Report | Path pattern | Newest date | Delay seen |
|---|---|---|---|
| DA hourly LMP | `/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_YYYYMMDD.csv` | 2026-11-02 | D-1, about 13:00 |
| RT 5-min preliminary | `/transform/csv/fiveminlmp/current?type=prelim`; `/static-transform/csv/histRpts/5min-rt-prelim/lmp_5min_YYYYMMDD_00-04.csv` | Today | Near real time, 4-hour files |
| RT hourly preliminary | `/transform/csv/hourlylmp/current?type=prelim&market=rt`; `.../rt-lmp/lmp_rt_prelim_YYYYMMDD.csv` | 2026-10-31 | About 00:07 on D+1 |
| RT hourly final | `.../rt-lmp/lmp_rt_final_YYYYMMDD.csv` | 2026-10-29 | Usually next business day, 10:45 to 16:30; see the test below |
| RT 5-min final | `.../5min-rt-final/lmp_5min_YYYYMMDD_00-04.csv` | 2026-10-29 | Same |
| LMP indices | `/transform/csv/monthlylmpindex?year=2026`, `weeklylmpindex` | 2026 | Periodic |
| DA reserves | `/transform/csv/daasreservedata?start=&end=` | 2026-11-02 | D-1 |
| DA strike | `/transform/csv/daasstrikeprices?start=&end=` | 2026-11-02 | D-1, calculated 10:30 |
| RT reserves final | `/transform/csv/finalhourlyreserveprice?start=&end=` | 2026-10-29 | Next business day |
| Regulation final | `/transform/csv/fiveminrcp?type=final&start=&end=` | 2026-10-29 | Next business day |
| Cleared DA demand | `/transform/csv/hourlydayaheaddemand?start=&end=` | 2026-11-02 | D-1 |
| System load | `/transform/csv/hourlysystemdemand?start=&end=` | Today | Same day |
| Zonal load and BTM solar | `/transform/csv/fiveminuteestimatedzonalload?start=&end=` | Today | Same day |
| Load forecast | `/transform/csv/reliabilityregionloadforecast?start=` | 2026-11-03 | Published 09:11 for D+1 |
| Fuel mix | `/transform/csv/genfuelmix?start=` | Today | Same day, with `Marginal Flag` |
| Wind, solar forecast | `/transform/csv/wphf?start=`, `/transform/csv/sphf?start=` | Today | Daily, 8 days |
| Transmission outages | `/transform/csv/outages?outageType=short-term&start=` and `long-term` | Today | Hourly stamps |
| Maintenance schedule | `/transform/csv/ams?start=` | Today | Daily, 2-year window |
| Transfer limits | `/transform/csv/totaltransfercapability?start=` | 2026-11-08 | Forward, by interface |
| NCPC by zone | `/transform/csv/loadzonencpc?start=` | 2026-10-26 | About D+6 |
| NCPC by named asset | `/transform/csv/monthlyassetncpc?month=` | 2026-06 | About 4 months |
| Capacity scarcity | `/transform/csv/cscr?start=`; `/transform/csv/performancescore?type=final&month=` | 2026-10-29; 2026-09 | Days; month |
| Wholesale load cost | `/transform/csv/whlsecost/hourly?month=&locationId=` | 2026-09 | Month after |
| Nodal load weights | `.../nodalload/nodalloadweights_{zone}_YYYYMM.csv` | 2026-09 | Rule says about the 20th of next month [P]; file stamped 2026-10-20 [L] |

**History in the static paths, bracketed** **[L]**
- DA LMP: 2016-01-01 exists, 2004-01-01 does not.
- RT hourly final: 2020-01-01 exists, 2017-01-01 does not.
- RT 5-minute final: 2024-01-01 exists, 2020-01-01 does not.
- DA offers: 2016-01-01 exists (generated 2023-04-19), 2003-04-01 does not.

Those are brackets, not exact floors.

**Which process creates what** **[P]** — [Market Rule 1, Sections III.1 to III.3](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf)
- Day-ahead offers and bids run to 10:30 a.m. on the day before (III.1.10.1A).
- Results are posted no later than 1:30 p.m., or later for software failures (III.1.10.8(b)).
- Sampled generation stamps: 12:42, 12:52, 12:52, 12:52, 13:00, 13:03, 13:05, 13:05, and 13:24 EST on 2026-11-01, plus an outlier at 14:42 on 2026-09-14 **[L]**.
- Real-time prices run every five minutes on the State Estimator solution (III.2.5).
- DA and DA ancillary are co-optimized: the rule calls for "a joint optimization method" (III.2.6.1).
- Settlement interval: 5 minutes RT, hourly DA and DA ancillary (III.3.2.1).

**IDs**
- `Location ID` is numeric: 4000 Hub, 4001 to 4008 load zones (`.Z.MAINE`, `.Z.NEWHAMPSHIRE`, `.Z.VERMONT`, `.Z.CONNECTICUT`, `.Z.RHODEISLAND`, `.Z.SEMASS`, `.Z.WCMASS`, `.Z.NEMASSBOST`), 4010 to 4018 external nodes, 6352 to 6385 hub nodes, 7600 upward DR zones **[L]** — [DA file](https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261001.csv)
- Reserve zone 7000 is the system row in reserve files. I read that from the column, not from a definition **[L]** — [reserve file](https://www.iso-ne.com/transform/csv/daasreservedata?start=20261102&end=20261102)
- Names carry prefixes such as `UN.`, `LD.`, `HC.`, `DR.`, and some have trailing spaces, for example `HC.VERNONHL13.8    ` **[L]**.
- The client warns that Location seems more unique than Location ID **[S]** — [isone.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/isone.py)
- ISO-NE may reconfigure zones and external nodes after consulting participants and filing with FERC **[P]** — [III.2.7(g), (i)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf)
- The TTC report lists interfaces as columns, including `HydroQuebec New England Clean Energy Connect`, so an added interface changes the file schema **[L]** — [TTC report](https://www.iso-ne.com/transform/csv/totaltransfercapability?start=20261102)

**Preliminary versus final, tested** **[L]**: same file family, 10 days in October 2026, joined on location name and hour.

| Operating day | Prelim generated | Final generated | Location-hours compared | Changed | Max change |
|---|---|---|---|---|---|
| Thu 10-29 | 10-30 00:07 | 10-30 12:15 | 28,968 | 0 | 0 |
| Wed 10-28 | 10-29 00:07 | 10-29 12:55 | 28,968 | 0 | 0 |
| Tue 10-27 | 10-28 00:07 | 10-28 11:58 | 28,968 | 0 | 0 |
| Mon 10-26 | 10-27 00:07 | 10-28 10:45 | 28,968 | 0 | 0 |
| Fri 10-23 | 10-24 00:07 | Mon 10-26 13:05 | 28,968 | 0 | 0 |
| Thu 10-22 | 10-23 00:07 | 10-23 13:39 | 28,968 | 0 | 0 |
| Wed 10-21 | 10-22 00:07 | 10-22 15:36 | 28,968 | 2 | $0.11 |
| Tue 10-20 | 10-21 00:07 | 10-21 15:57 | 26,554 | 0 | 0 |
| Fri 10-16 | 10-17 00:07 | Mon 10-19 12:38 | 28,968 | 0 | 0 |
| Thu 10-15 | 10-16 00:07 | 10-16 11:50 | 27,761 | 0 | 0 |

The Hub never changed. Final came on the next business day in 9 of 10 samples, while Monday 10-26 took until Wednesday. An earlier sample, 10-01, finalized at 16:30 on 10-02. Saturday 10-24 and Sunday 10-25 finalized on Monday 10-26. Two days joined on fewer rows because their preliminary files lack whole hours: HE17 and HE18 on 10-20, HE14 on 10-15. Each missing hour is 1,207 rows, and the final files have all 24 hours **[L]** ([10-20](https://www.iso-ne.com/static-transform/csv/histRpts/rt-lmp/lmp_rt_prelim_20261020.csv), [10-15](https://www.iso-ne.com/static-transform/csv/histRpts/rt-lmp/lmp_rt_prelim_20261015.csv), traced 2026-12-28).

**Correction rules** **[P]** — [Market Rule 1](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf)
- RT prices post as provisional. Final comes "as soon as practicable" and "shall not exceed five business days" (III.2.9A(a)).
- Beyond that, ISO-NE must make an emergency FERC filing (III.2.9A(a)).
- DA results are "final when published" unless a notice goes up before 12:01 a.m. of the operating day. Corrected results are due within 3 business days (III.2.9B).
- Software and operator decisions affecting schedule or dispatch are "not subject to retroactive correction and resettlement" (III.3.7(b)).
- Meter data: the Correction Limit is 101 days from the last operating day of the month (III.3.6.1). Revised data recalculates energy, NCPC, regulation, reserves, ARR, FCM and more (III.3.6.3).
- Only asset meter readings, coincident peak values and internal bilateral transactions can be revised (III.3.6.2).
- Billing runs twice weekly for hourly charges and monthly for non-hourly. Resettlements appear in the monthly statement issued the first Monday after the 9th **[P]** — [Billing Policy 2.2](https://www.iso-ne.com/static-assets/documents/2017/09/sect_i_ex_id.pdf)

**File traps** **[L]**
- **Preliminary and final schemas differ.** Prelim columns are `Date, Hour Ending, Location, LMP, Energy, Congestion, Loss`. Final columns are `Date, Hour Ending, Location ID, Location Name, Location Type, Locational Marginal Price, Energy Component, Congestion Component, Marginal Loss Component`.
- **Two kinds of missing.** A future offers file returns HTTP 200 with the 31-byte body "No data exists for this period." A not-yet-final RT file returns HTTP 404 with an HTML page.
- **DST day has 25 rows per location,** with hour label `02X`. Today's DA file has 30,175 rows and 25 hour labels. Hub prices were $37.10 at `02` and $39.49 at `02X` — [file](https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261101.csv). The client also handles a missing hour at the spring change **[S]** — [isone.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/isone.py)
- **The report stamp changes zone** between EDT and EST, as seen on 2026-10-31 and 2026-11-01.
- **Quoted and unquoted hour.** The RT file writes `01` unquoted, the DA file `"01"`. CSV parsers handle both, but a naive split will not.
- **Slow disclosure reads.** Three requests timed out on 2026-11-01: `hbdayaheadenergyoffer_20260701.csv` at 25 s, `hbdaasenergyoffer` at 35 s, and `hbdayaheaddemandbid_20260731.csv` at 40 s. The July 31 offers file showed a generation stamp equal to my request minute, so files may build on first access. Use long timeouts and retries.

**Card I4: FCM results.** 
- Results table for all 18 auctions, by commitment period, is public. Latest: FCA 18, February 2024, for 2027/28, cleared 31,556 MW at $3.580/kW-month across all zones and interfaces **[P]** — [key stats](https://www.iso-ne.com/about/key-stats/markets)
- Earlier: FCA 17 $2.590, FCA 16 $2.591 (Rest of Pool), FCA 10 $7.030, FCA 8 $15.000 new and $7.025 existing **[P]** — same
- Masked bids and offers: annual reconfiguration `/transform/csv/hbfcmara?cp=2026&ara=ARA1`, 228 rows; monthly `/transform/csv/hbfcmmra?month=202607`, 384 rows. Columns include Masked Resource ID, Masked Lead Participant ID, Masked Capacity Zone ID, Bid Offer Type, and 5 MW-price segments **[L]** — [ARA file](https://www.iso-ne.com/transform/csv/hbfcmara?cp=2026&ara=ARA1)
- ISO Express pages for `fca-results`, `fcm-ra-bp-results` and `fcm-delist-bids` carried no direct file links, so file names there are unconfirmed **[L]**.
- FERC accepted a prompt market with an annual auction four weeks before each June-to-May period, on 2026-03-30 in ER26-925, so FCA 18 was the last forward auction **[S, colleague note citing the order]** — [FERC order](https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf). The Market Rule pages are stamped effective March 31, 2026 under that docket **[P]** — [III.13](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf)

**Card I5: Day-ahead ancillary services (DASI)**
- Live since March 2025 **[S]** — [EMM comments](https://www.potomaceconomics.com/wp-content/uploads/2026/08/EMM-Comments-on-DAAS-Reforms_8-06-2026.pdf). First file I pulled: delivery 2025-03-01, calculated 2025-02-28 14:03 **[L]** — [file](https://www.iso-ne.com/transform/csv/daasstrikeprices?start=20250301&end=20250301)
- Products: TMSR, TMNSR, TMOR and Energy Imbalance Reserve, sold as call options on the RT Hub **[P]** — [III.3.2.1(q)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf)
- `daasreservedata` columns: spin, ten-minute and thirty-minute requirements, Forecasted MW Requirement, FER Demand Quantity, four clearing prices (TMSR, ten-minute, thirty-minute, FER), four designated MW **[L]** — [file](https://www.iso-ne.com/transform/csv/daasreservedata?start=20261102&end=20261102)
- `daasstrikeprices` columns: Calculation Time, Load Forecast, 10th, 25th, 75th, 90th percentile RT Hub LMP, GMM Calculated Strike Price, Floor, Strike Price, Expected RT Hub LMP, Expected Closeout, and two override columns **[L]** — [file](https://www.iso-ne.com/transform/csv/daasstrikeprices?start=20261102&end=20261102)
- The estimate uses a Gaussian Mixture Model that runs at 5:30 a.m. and again at 10:30 a.m. **[S]** — [EMM comments](https://www.potomaceconomics.com/wp-content/uploads/2026/08/EMM-Comments-on-DAAS-Reforms_8-06-2026.pdf)
- Offer files `hbdaasenergyoffer`, `hbdaasardOffer`, `hbdaasdrroffer` run to 2026-07-31 **[L]**.

### Inferences
- **`Preliminary` is nearly `final` on normal days.** In this sample only 2 of 286,059 joined location-hours moved. For Tideseed, using prelim for real-time work and swapping to final next business day looks safe, but 10 October days do not prove it for stressed periods.
- **A US analog to eptr2 is cheaper to build here than in Turkey for prices,** since no login is needed. The legal review is the main cost.
- **Hub-based ancillary options are close to nothing in Turkish design.** Their closest relative is an SFK reserve payment with a call option written on top.

### Gaps
- Actual rate limits on the API, since I hold no credentials.
- Whether web services and CSV share any license, or whether ISO-NE offers a data redistribution agreement. I found no such text.
- `Manual M-11`, `M-28` and the settlement timeline of the Data Reconciliation Process were not read.
- Exact start of each static archive.
- File names behind the FCA results and CCP release pages.

## What exists in the Southeast and other non-RTO regions, where no central market runs? Check SEEM, utility OASIS sites, TVA, Southern and Duke, and explain how anyone gets prices there.

### Takeaway
There is no Southeast clearing price. Vertically integrated utilities dispatch their own fleets, so the public record is four thin layers: SEEM's 15-minute non-firm trades, EIA-930 hourly operations with no price, FERC's quarterly EQR for actual transaction prices, and utility OASIS sites for transmission. EIA's hub list has no Southeast point, while the non-RTO West does have traded hubs.

### Cited Findings

**Card S1: SEEM**

| Field | Value | Tag and source |
|---|---|---|
| Operator | Southeast Energy Exchange Market, members with a third-party administrator and auditor. Potomac Economics is the Independent Market Auditor | [P] [FAQ](https://southeastenergymarket.com/faq/), [2025 audit](https://southeastenergymarket.com/wp-content/uploads/2025-Annual-Report.pdf) |
| Covers | About two dozen utilities, 12 states from Florida to Missouri, over 180,000 MW | [P] [FERC settlement release](https://southeastenergymarket.com/wp-content/uploads/FERC-Accepts-Southeast-Energy-Exchange-Market-Settlement.pdf) |
| Product | 15-minute non-firm energy over unused transmission. Minimum 4 MW. Launched November 2022 | [P] [FAQ](https://southeastenergymarket.com/faq/) |
| Transmission charge | Non-Firm Energy Exchange Transmission Service at $0/MWh; losses are separate | [P] [Market Rules](https://southeastenergymarket.com/wp-content/uploads/SEEM-Market-Rules-1.pdf) |
| Timing | Bids and offers from 7 days to 15 minutes before the interval; ATC, loss factors 15 minutes before the hour | [P] [BPM 3.6.1](https://southeastenergymarket.com/wp-content/uploads/SEEM-Business-Practices-Manual.pdf) |
| Volume | 1,303,000 MWh in 2025; 109,000 MWh a month, up from 88,000; May 2025 record 132,878 MWh; cumulative savings over $30m to May 2026 | [P] [2025 audit](https://southeastenergymarket.com/wp-content/uploads/2025-Annual-Report.pdf) |
| Price range | Segment average prices of $20 to $90/MWh in 2025. Prices track fuel | [P] same |
| Access | "Public Data" sits behind a free account: `/reports/` redirects to sign-in, and that page lists access to Public Data as a reason to register, adding "anyone can view Public Data". I did not register | [L] [my-account](https://southeastenergymarket.com/my-account/) |
| Licence, limits, Python | Unread (a "Privacy and Terms" page exists); none stated; no client found | [X] |

Public reports required **[P]** — [Market Rules V](https://southeastenergymarket.com/wp-content/uploads/SEEM-Market-Rules-1.pdf), May 2024 PDF:

| Report | Posted | Contents |
|---|---|---|
| Hourly | 15 minutes after the clock hour | Number of bids and offers, MWh offered, sold, bid, purchased, trade count, bidders, offerors. **No price field in this text** |
| Daily | By 6:00 a.m. Central | Same by hour for prior day, plus weighted average match price per hour |
| Monthly | By midnight of 5th business day | Min, max, average match price, energy, benefit, network map changes, ATC by interval and unused ATC, implied marginal benefit of each ATC limit |
| Monthly, 4-month lag | Same report | Masked bids and offers by interval, matched pairs with price, counterparty counts |

- Under the settlement FERC accepted on 2026-01-05, "SEEM will publicly post the average hourly price data for transactions made on the platform during the prior hour" **[P]** — [release](https://southeastenergymarket.com/wp-content/uploads/FERC-Accepts-Southeast-Energy-Exchange-Market-Settlement.pdf)
- Retention: 3 months retrievable in real time, 5 years offline, then deleted monthly on a rolling basis **[P]** — [Market Rules VI.A](https://southeastenergymarket.com/wp-content/uploads/SEEM-Market-Rules-1.pdf)
- All FERC reporting such as EQR continues to apply to SEEM trades **[P]** — [FAQ](https://southeastenergymarket.com/faq/)
- Bid-offer spreads under $3 likely failed on losses. Spreads above $3 likely failed on transmission or participant constraints **[P]** — [2025 audit](https://southeastenergymarket.com/wp-content/uploads/2025-Annual-Report.pdf)
- Top-20 one-segment paths: 625,062 MWh SEEM against 661,223 MWh OASIS hourly reservations from April 2025 to April 2026, so bilateral hourly trade is about the same size on those paths **[P]** — same

**Card S2: Utility OASIS**
- At least two Southeast providers, LG&E/KU and Santee Cooper, host tariff documents on OATI webOASIS, at paths such as `https://www.oasis.oati.com/woa/docs/LGEE/LGEEdocs/...` and `.../SC/SCdocs/...` **[P]** — [SEEM TSP contact list](https://southeastenergymarket.com/wp-content/uploads/SEEM-TSP-NFEETS-Contacts-and-Links-2.pdf)
- Each transmission provider calculates ATC by its own tariff method and posts it on OASIS **[P]** — [Market Rules IV](https://southeastenergymarket.com/wp-content/uploads/SEEM-Market-Rules-1.pdf)
- Listed providers: AECI, Dominion Energy South Carolina, Duke Carolinas, Duke Progress, Duke Florida, JEA, LG&E/KU, MEAG, Georgia Transmission, Santee Cooper, Seminole, Southern, Tampa Electric, TVA **[P]** — [same list](https://southeastenergymarket.com/wp-content/uploads/SEEM-TSP-NFEETS-Contacts-and-Links-2.pdf)
- `www.oasis.oati.com` gave ConnectTimeout from this network on the root and on SOCO, DUK and TVA paths **[X]**. So content, login rules and limits are untested.

**Card S3: TVA, Southern, Duke**
- `www.tva.com` returned 403 with a browser challenge on 3 pages **[X]**. `duke-energy.com` gave a connection error **[X]**. `southerncompany.com` returned 200 on the homepage, and I looked no further **[L]**.
- Each appears in EIA-930 as a balancing authority: `SOCO`, `TVA`, `DUK`, `CPLE`, `CPLW` **[L]** — below.

**Card S4: FERC Electric Quarterly Reports**

| Field | Value | Tag and source |
|---|---|---|
| Legal basis | 18 CFR 35.10b. Each public utility, and non-public utilities above 4,000,000 MWh of annual wholesale sales, file quarterly | [P] [CFR text](https://www.govinfo.gov/content/pkg/CFR-2024-title18-vol1/xml/CFR-2024-title18-vol1-sec35-10b.xml) |
| Delay | Filed by April 30, July 31, October 31, January 31 | [P] same |
| Content | Sellers report transactions and contract terms, from 5-minute spot up to multi-year PPAs. "Particularly valuable" in the southeastern US | [S] [PUDL EQR page](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferceqr.html) |
| Size, revision | Raw about 100 GB, transactions table about 80 GB compressed. "Past filings may be revised, sometimes even years after" | [S] same |
| Python | `catalystcoop.pudl` 2025.12.1, tables `core_ferceqr__transactions`, `__contracts`, `__quarterly_identity`, `__quarterly_index_pub`, 2013Q3 onward | [L] [PyPI](https://pypi.org/pypi/catalystcoop.pudl/json), [S] [PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferceqr.html) |
| Access | `www.ferc.gov` returned Cloudflare "you have been blocked" and `eqrreportviewer.ferc.gov` timed out, from this network | [X] |

**Card S5: FERC Form 714.** Filed by balancing and planning areas with peak above 200 MW. Holds hourly demand by area and an annual forecast. XBRL since 2021 **[S]** — [PUDL 714 page](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferc714.html)

**Card S6: EIA-930 Hourly Grid Monitor**

| Field | Value | Tag and source |
|---|---|---|
| URL | `https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv`, API at `api.eia.gov` | [L] |
| Scope | 60 balancing authorities, including Southeast `SOCO`, `TVA`, `DUK`, `CPLE`, `CPLW`, `SC`, `SCEG`, `FPL`, `FPC`, `TEC`, `SEC`, `JEA`, `FMPP`, `TAL`, `GVL`, `HST`, `LGEE`, `AECI`, `SEPA`, `YAD` | [L] [file](https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv) |
| Content | Hourly demand forecast, demand, net generation, interchange, generation by fuel, raw and imputed and adjusted, 65 columns. No price | [L] same |
| Size, delay | 32.4 MB, 178,437 rows. Modified 2026-11-01 15:42 GMT; last demand row ended 00:00 local that day, so about 14 to 15 hours old at my check | [L] same |
| Access | Bulk file open. A sibling test in this session got `API_KEY_MISSING` from the API, so API needs a free key | [L] |
| Check | Demand = net generation − interchange: it depends on the balancing authority. From 1 July to 27 December 2026 it was exact in all 4,297 SOCO hours, 4,271 of 4,272 DUK hours and 4,273 of 4,295 FPL hours, but in only 279 of 4,297 TVA hours, and TVA was more than 100 MW off in 1,555. Corrected 2026-12-28 from "TVA off by 1 MW", which was one row | [L] same, file dated 2026-12-27 |
| Trap | UTC offset differs by BA for the same local midnight: SOCO and TVA 05:00 UTC, DUK and FPL 04:00 UTC | [L] same |

**Card S7: EIA ICE hub data.** Republished from ICE, updated biweekly. EIA's text says seven major hubs, while its table lists eight regions: New England Mass Hub, PJM West, Indiana Hub, ERCOT North, Mid-C, NP-15, Palo Verde, SP-15. EIA's table has **no Southeast entry and no New York entry**. Mass Hub, Mid-C, Palo Verde, PJM West, SP15-1 date from 2001 **[P]** — [EIA wholesale page](https://www.eia.gov/electricity/wholesale/)

**How anyone gets a Southeast price** 

| Need | Best public route | Delay | Tag |
|---|---|---|---|
| Latest indication | SEEM prior-hour average, if live | Hour+ | [P] rule; live status unknown |
| Hourly by day | SEEM daily report weighted average | D+1, 06:00 Central | [P] |
| Monthly range | SEEM monthly report | 5th business day | [P] |
| Actual bilateral price, named seller | FERC EQR | Up to 1 month after quarter end | [P], [S] |
| Traded index | None public. EIA has no Southeast hub | n/a | [P] |
| System load and fuel | EIA-930 | Hours to a day | [L] |

**Other non-RTO regions.** The West has what the Southeast lacks: Mid-C and Palo Verde are ICE hubs with public EIA series back to 2001 **[P]** — [EIA](https://www.eia.gov/electricity/wholesale/). BPA publishes balancing authority load and renewable generation **[L]** — [BPA page](https://transmission.bpa.gov/business/operations/wind/). EIA-930 covers western areas including `BPAT`, `PACE`, `PACW`, `AZPS`, `SRP`, `PSEI` **[L]**. Western organized markets are in another researcher's scope.

### Inferences
- **EPTR comparison, in reverse.** Turkey publishes plant-level bilateral volumes and hides prices. The Southeast's EQR publishes bilateral prices with named sellers, months late, and has no plant plans at all.
- **SEEM is the only Southeast dataset that behaves like GİP.** Same 15-minute feel, but it is a platform clearing at a split-the-spread price, not a price-time order book.
- **SEEM's own auditor is pointing at day-ahead and hour-ahead extensions.** If that happens the region gets its first real forward price signal. For now the recommendation needs legal review of OATTs.
- **For a data product, EQR is the moat here,** the way the regulation cost table is in eptr2. It is ugly, large and revised, so cleaning it has real value.

### Gaps
- **Whether the SEEM hourly price feed is live, and its format.** The 2024 rules PDF predates the settlement and it sits behind an account I did not create.
- **OATI webOASIS content, access tiers and limits.** Unreachable.
- **TVA, Southern and Duke operational data** beyond EIA-930. Unreachable or not found. From memory, not verified: Form 714 historically carried an hourly system lambda, Southern has run an energy auction, and PURPA avoided cost filings give a state-level price signal. Each should be checked before use.
- **FERC EQR raw download path and any terms.** Blocked here.
- **Paid sources** such as Platts or ICE indices for "Into Southern" or "Into TVA": I could not check them.

## When are offers and bids released in NYISO and ISO-NE, at what lag and masking?

### Takeaway
Both release all bids and offers with no names, three to four months late, with stable masked IDs. NYISO's rule is "three months after the Bids are submitted", while ISO-NE's is the first day of the fourth month after, so its lag runs 93 to 123 days.

### Cited Findings

| Item | NYISO | ISO-NE |
|---|---|---|
| Rule | MST 6.3 | Information Policy 3.0(a) |
| Text | "shall make public Bid information from the Energy, Capacity and Ancillary Services markets, including Bids submitted for Virtual Transactions, but not the names of the bidders making any of these Bids, three months after the Bids are submitted" | "shall publish each month's bid and offer information for all markets on its website on the first day of the fourth calendar month following the month during which the applicable demand bids and supply offers were in effect (e.g., bid and offer data for January would be released on May 1)" |
| Masking | No bidder names; "in a way that permits third parties to track each individual bidder's Bids over time" | Must not reveal "the specific load or supply asset, its owners, or the name of the entity", but must allow "the tracking of each individual entity's bids and offers over time" |
| Rule date | Effective 2010-06-30 | Policy stamped effective 2024-07-26, ER24-138-000 |
| Before release | Confidential Information | Confidential; meter, bid and offer data limited to owners |
| Tag | [P] [MST 6.3](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) | [P] [Attachment D](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/attach_d/attachment_d.pdf) |

- Older sources are out of date on this. A search summary, whose underlying pages I could not open, attributes a six-month rule and masked generator locations to older NYISO filings, and a cut to three months to FERC Order 719 **[S]** — among the results: [NYISO filing 1](https://www.nyiso.com/documents/20142/1391047/ResponsetoBrodskyCahillCompleteDocument.pdf/a5c4d276-5208-b322-681e-469ff0dfe0eb), [NYISO filing 2](https://www.nyiso.com/documents/20142/1392225/nyiso_answr_mtn_lv_112806.pdf/10ca6b74-0459-ebb3-4946-bb3bedbcca35), [Troutman](https://www.troutmanenergyreport.com/?p=1207). The MST text above governs. Whether generator location is still masked is unconfirmed.

**ISO-NE release, tested on the actual release day** **[L]**

| File | Result on 2026-11-01 |
|---|---|
| `hbdayaheadenergyoffer_20260601.csv` | 200, 1.42 MB, modified 2026-10-01 16:08 GMT |
| `hbdayaheadenergyoffer_20260630.csv` | 200, modified 2026-10-01 16:31 GMT |
| `hbdayaheadenergyoffer_20260731.csv` | 200, 1.43 MB, "Report generated: 11/01/2026 13:26:58 EST" |
| `hbdayaheadenergyoffer_20260801.csv` | 200, body "No data exists for this period." |

So July opened on Nov 1 and August did not, exactly as the rule says. Lag is 93 days for the last day of a month and 123 days for the first.

**ISO-NE disclosure files, all to 2026-07-31** **[L]**, from [ISO Express](https://www.iso-ne.com/isoexpress/web/reports/pricing)

| Report | Path |
|---|---|
| DA energy offers | `/static-transform/csv/histRpts/da-energy-offer/hbdayaheadenergyoffer_YYYYMMDD.csv` |
| RT energy offers | `/static-transform/csv/histRpts/rt-energy-offer/hbrealtimeenergyoffer_YYYYMMDD.csv` |
| DA demand bids | `/static-transform/csv//histRpts/da-dmd-bid/hbdayaheaddemandbid_YYYYMMDD.csv` (double slash as linked) |
| DA, RT import and export | `.../da-import-export/hbdayaheadimpexp_YYYYMMDD.csv`, `.../rt-import-export/hbrealtimeimpexp_YYYYMMDD.csv` |
| DA, RT ARD bids | `.../da-ard/hbdayaheadardbid_YYYYMMDD.csv`, `.../rt-ard/hbrealtimeardbid_YYYYMMDD.csv` |
| Regulation offers | `/transform/csv/hbregulationoffer?start=YYYYMMDD` |
| DA ancillary offers | `/transform/csv/hbdaasenergyoffer?start=&end=`, `hbdaasardOffer`, `hbdaasdrroffer` |
| FCM | `/transform/csv/hbfcmara?cp=&ara=`, `/transform/csv/hbfcmmra?month=` |

**What one DA offer row holds** **[L]**, 2026-07-31, 8,856 rows, 110 participants, 369 assets:
- Identity: `Masked Lead Participant ID`, `Masked Asset ID`.
- Physical: `Must Take Energy`, `Maximum Daily Energy Available`, `Economic Maximum`, `Economic Minimum`, `Claim 10`, `Claim 30`, `Unit Status` (ECONOMIC 4,660; MUST_RUN 3,318; UNAVAILABLE 878), `Max Daily Award Limit`.
- Commercial: `Cold`, `Intermediate`, `Hot Startup Price`, `No Load Price`, and up to 10 `Segment Price` and `MW` pairs.
- Offers as low as −$150.00 appear.

**Mask stability, tested** **[L]**:

| Comparison | Shared | Share of July 31 set |
|---|---|---|
| Assets, 2026-07-31 vs 2026-06-01 | 365 of 369 | 98.9% |
| Participants, same dates | 107 of 110 | 97.3% |
| Assets, 2026-07-31 vs 2025-07-01 | 355 of 369 | 96.2% |
| Participants, same dates | 100 of 110 | 90.9% |
| Asset-participant pairs, same dates | 341 of 369 | 92.4% |
| Assets, DA vs RT, same day | 369 of 369 | 100% |

So IDs persist across months and across files. Pairs change a little more than assets, which fits assets changing hands.

**Exposed exceptions: named data that is public** 
- ISO-NE `monthlyassetncpc?month=202606` names each asset, for example `MANCHESTER 10/10A CC`, with Day-Ahead and Real-Time Credit by day, 717 rows **[L]** — [file](https://www.iso-ne.com/transform/csv/monthlyassetncpc?month=202606)
- NYISO's Resource-Specific Uplift Report gives total uplift to each generator monthly, by 90 days after month end **[P]** — [MST 4.1.3.3](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf)
- SEEM's masked data follows a four-month lag too, removing participants and source and sink **[P]** — [Market Rules V.A](https://southeastenergymarket.com/wp-content/uploads/SEEM-Market-Rules-1.pdf)

### Inferences
- **Masking is weaker than it looks.** A masked asset with a stable ID, a distinctive Economic Maximum, and a named NCPC credit on matching days can likely be matched to a real plant. I have not done this. It may also be a sensitive use, so check terms first.
- **These files are a merit-order reconstruction kit, three months late.** That is the US substitute for `supply-demand`, `dam-bid`, `dam-offer` and block-order studies.
- **Backfill pipelines should run on the 1st of each month.** For ISO-NE that is the day the new month appears, and the first read may be slow.

### Gaps
- NYISO's posting cadence (monthly batch or rolling), its file names, its mask persistence, and whether the bid data shows location.
- Whether ISO-NE's asset-level masked IDs ever reset. I tested one year only.

## How does each price and payment get calculated, with worked examples?

### Takeaway
Both ISOs price energy the same way: a reference price plus a marginal loss term plus a congestion term from shadow prices, then zones and hubs are weighted averages of nodes. Only the third layer can be recomputed by an analyst, and ISO-NE's identities held exactly in live data, with the one catch that NYISO's published congestion column has the opposite sign from its tariff formula.

### Cited Findings

Conventions: "Live" uses real data pulled 2026-11-01. "Illustrative" uses my own numbers with a sourced rule.

#### 1. LBMP, NYISO (closest to PTF and SMF, but by location)

**Rule** **[P]** — [MST 17.1.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf), effective 2026-09-16:

- γᵢ = λᴿ + γᴸᵢ + γᶜᵢ, where λᴿ is the system marginal price at the Reference Bus
- γᴸᵢ = (DFᵢ − 1) × λᴿ, with delivery factor DFᵢ = 1 − ∂L/∂Pᵢ, L being NYCA losses and Pᵢ injection at bus i
- γᶜᵢ = −Σₖ GFᵢₖ × μₖ, with GF the shift factor on constraint k and μ its shadow price, capped at the Transmission Shortage Cost

Fast-start units that bid flexible get start-up and minimum generation costs added to their incremental cost for pricing (17.1). Storage withdrawals count as negative generation and can set price (17.1).

**Example, illustrative.** λᴿ = 40, DF = 0.97, one constraint with GF = −0.20, μ = 50:
- Loss term: (0.97 − 1) × 40 = −1.20
- Congestion: −(−0.20 × 50) = +10.00
- LBMP = 40 − 1.20 + 10.00 = **48.80**

**Sign trap.** The tariff adds γᶜ. But the client says: "In NYISO raw data, a negative congestion number means a higher LMP", so it flips the sign to get LMP = Energy + Loss + Congestion **[S]** — [gridstatus](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py). So in that example the file would show about −10.00. Confirmed 2026-12-28. NYISO's LBMP deck writes LBMP = Energy + Loss − Congestion **[P]** — [deck, pp. 8 and 32](https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6), read from another network. EIA's copy of the real-time zone prices agrees: in all 37,327 five-minute intervals from 2025-01-01 to 2025-06-23 where congestion differed between zones by at least 5 cents, only the reversed sign gave all 11 zones the same energy price within 2 cents **[L]** — [2025 Q1](https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_rt_5min_zones_2025Q1.csv), [2025 Q2](https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_rt_5min_zones_2025Q2.csv). Day-ahead gives the same result in all 9,312 such hours from 2024-01-01 to 2025-06-24 **[L]** — [2025](https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv), [2024](https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2024.csv).

**Zones** **[P]** — [MST 17.1.5](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf): each zone's energy, loss and congestion components are load-weighted averages of load bus components, with weights summing to one. Illustrative: buses at 48.80 and 42.00 with weights 0.6 and 0.4 give 0.6 × 48.80 + 0.4 × 42.00 = **46.08**.

**Shadow price cap.** Transmission shortage uses a six-step curve, with steps at $200/MWh and $350/MWh among others, on a constraint reliability margin normally 20 MW **[P]** — [MST 17.1.4](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf)

#### 2. LMP, ISO-NE

**Rule** **[P]** — [III.2.5, III.2.6.1](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf): the cost of serving the next increment of load, being offer price plus congestion effect plus loss effect. RT also adds effects from reserves and Reserve Constraint Penalty Factors. In a Minimum Generation Emergency, RT prices go to the Energy Offer Floor (III.2.5(c)).

**Live tests** **[L]**:
- LMP = energy + congestion + loss held on all 28,968 DA rows and all 28,968 RT rows for 2026-10-01, zero error.
- Energy component is identical at all 1,207 locations within each hour, in both markets.
- Hub, HE08 DA: 45.56 = 45.27 + 0.08 + 0.21.

Sources: [DA file](https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261001.csv), [RT file](https://www.iso-ne.com/static-transform/csv/histRpts/rt-lmp/lmp_rt_final_20261001.csv)

**That day's spread** **[L]**: Hub averaged $43.38 DA and $32.34 RT. Extremes: DA −$8.27 to $59.19, RT −$69.50 to $44.33. RT congestion reached −$99.94 at one node.

#### 3. Hub Price

**Rule**: "the arithmetic average of the Locational Marginal Prices of the nodes that comprise the Hub" **[P]** — [III.2.8(b)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf)

**Live** **[L]**, 32 nodes, 2026-10-01:

| Market, hour | Mean of 32 hub nodes | Published |
|---|---:|---:|
| DA HE08 | 45.5562 | 45.56 |
| DA HE18 | 56.5681 | 56.57 |
| RT HE08 | 39.2175 | 39.22 |
| RT HE18 | 32.6222 | 32.62 |

#### 4. Real-time hourly from 5-minute prices

**Rule**: 5-minute prices "will be integrated to determine the nodal Real-Time Prices for that hour" **[P]** — [III.2.5(b)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf)

**Live** **[L]**, Hub, 2026-10-29, 12 intervals per hour:

| Hour | Mean of 12 | Published | Difference | 5-min range |
|---|---:|---:|---:|---|
| HE17 | 36.5483 | 36.54 | +0.0083 | 28.66 to 55.74 |
| HE18 | 57.4042 | 57.41 | −0.0058 | 50.84 to 74.19 |
| HE19 | 60.5567 | 60.56 | −0.0033 | 40.29 to 74.19 |
| HE20 | 43.7208 | 43.72 | +0.0008 | 38.16 to 54.20 |

The simple mean lands within a cent, but HE17 is not a plain rounding of it, so "integrated" hides a component-level step. Resolved 2026-12-28: energy, congestion and loss are each averaged over the 12 intervals and rounded to a cent, then added. That reproduced all 9,656 location-hours checked, HE17 to HE20 on 2026-10-15 and 2026-10-29 **[L]**. Sources: [5-min file](https://www.iso-ne.com/static-transform/csv/histRpts/5min-rt-final/lmp_5min_20261029_16-20.csv), [hourly file](https://www.iso-ne.com/static-transform/csv/histRpts/rt-lmp/lmp_rt_final_20261029.csv)

#### 5. Zonal price, ISO-NE

**Rule**: load-weighted average of nodes. DA weights use historical patterns. RT weights use actual State Estimator load distribution. Weights post around the 20th of the next month **[P]** — [III.2.7(a), (j)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf)

**Live** **[L]**, Vermont (4003), RT, 2026-09-01, hourly weights file:

| Hour | Nodes | Load, MW | Recomputed | Published | Simple mean |
|---|---:|---:|---:|---:|---:|
| HE01 | 40 | 485 | 58.702 | 58.75 | 58.734 |
| HE13 | 34 | 361 | 84.105 | 84.21 | 83.863 |
| HE18 | 38 | 554 | 38.767 | 38.81 | 38.724 |

Close, not exact: gaps of $0.04 to $0.11. The weights file is hourly and whole-MW, while the real calculation is 5-minute, so an analyst can approximate but not reproduce zonal prices. Sources: [weights](https://www.iso-ne.com/static-transform/csv/histRpts/nodalload/nodalloadweights_4003_202609.csv), [prices](https://www.iso-ne.com/static-transform/csv/histRpts/rt-lmp/lmp_rt_final_20260901.csv)

#### 6. Two-settlement (no EPTR equivalent, replaces the imbalance formula)

**Rule, NYISO**: DA sales settle at the DA hourly LBMP times the schedule (4.2.6). Everything not scheduled DA, including deviations, takes the Real-Time Market Settlement (4.5) **[P]** — [MST](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf). ISO-NE's structure matches, with 5-minute RT settlement **[P]** — [III.3.2.1](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf)

**Example, live prices, simplified to one hour** **[L]**: Hub 2026-10-01 HE08, DA 45.56, RT 39.22. A generator clears 100 MWh DA, produces 90:
- DA revenue: 100 × 45.56 = 4,556.00
- RT shortfall bought back: (90 − 100) × 39.22 = −392.20
- Net: **4,163.80**

There is one RT price for both directions. Short and long positions see the same number, with no k and l margins, no V, no B and no KÜPST. I did not study how uplift allocation treats deviations, so this covers the energy price only.

#### 7. Reserve pricing

**ISO-NE RT, rule** **[P]** — [III.2.7A](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf): price is zero unless redispatch is needed. Then it is the highest opportunity cost among redispatched resources: LMP minus the offer price. In shortage, penalty factors apply:

| Requirement | Penalty factor |
|---|---:|
| Zonal Reserve | $250/MWh |
| Minimum Total Reserve | $1,000/MWh |
| Total Reserve, with Replacement | $250/MWh |
| Ten-Minute Reserve | $1,500/MWh |
| Ten-Minute Spinning | $50/MWh |

Capability cascades down from TMSR to TMNSR to TMOR, and price cascades up. So a full system shortage in the top product could stack to 50 + 1,500 + 1,000 + 250 = **$2,800/MWh**. That sum is my reading of the cascade.

**NYISO, rule** **[P]** — [Rate Schedule 4, 15.4.6](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf), effective 2026-09-16, ER25-2382-002. Demand curves by requirement, each with a posted hourly target:

| Requirement | Price at or under target |
|---|---:|
| Total Spinning | $775/MW |
| Eastern group Spinning; Southeastern group Spinning | $40/MW each |
| NYC Spinning; Long Island Spinning | $25/MW each |
| Total 10-Minute | $750/MW below target less uncertainty requirement; $40/MWh in the uncertainty band |
| Eastern group 10-Minute | $775/MW below that level; $40/MWh in the band |
| Southeastern group 10-Minute | $40/MW |

A Regulation demand curve steps $775/MW below target less 80 MW and $525/MW between target less 80 and target less 25 **[P]** — [Rate Schedule 3](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf). Further 30-minute rows exist that I did not transcribe.

#### 8. Day-ahead ancillary options, ISO-NE

**Strike** **[P]** — [III.1.8.2](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf), page stamped effective 2026-11-01:

Strike = max( max(forecast expected RT Hub + $10, 0), floor )

The floor is set daily from the marginal cost of "an efficient, distillate-fired combustion turbine generator, reflecting regional emissions costs and the lowest-priced distillate fuel available".

**FER** **[P]** — [III.1.8.4](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf): FER = load forecast − max(forecast wind and solar RT supply − wind and solar forecast to clear DA, 0)

**Settlement** **[P]** — [III.3.2.1(q)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf):
- Credit: each MWh of obligation earns the clearing price. EIR earns the FER price.
- Close-out charge: max(hourly RT Hub − Strike, 0) per MWh of obligation.
- Credits are charged to load by Real-Time Load Obligation share.

**Live, the floor's arrival** **[L]**, hour ending 18 — [strike files](https://www.iso-ne.com/transform/csv/daasstrikeprices?start=20261102&end=20261102):

| Delivery | Calculated | GMM strike | Floor | Strike | Expected RT Hub | Expected close-out |
|---|---|---:|---:|---:|---:|---:|
| 2026-10-20 | 10-19 10:31 | blank | blank | 71.16 | 61.24 | 5.30 |
| 2026-10-21 | 10-20 10:31 | blank | blank | 73.08 | 65.72 | n/r |
| 2026-10-22 | 10-21 10:31 | 61.02 | 0.00 | 61.02 | 51.08 | n/r |
| 2026-10-23 | 10-22 10:31 | 73.86 | 270.17 | 270.17 | 63.85 | n/r |
| 2026-10-25 | 10-24 10:31 | 69.68 | 280.51 | 280.51 | 59.83 | 0.00 |
| 2026-10-31 | 10-30 10:30 | 59.19 | 265.88 | 265.88 | 49.02 | 0.01 |
| 2026-11-02 | 11-01 10:31 | 83.15 | 272.93 | 272.93 | 73.26 | 0.06 |

(n/r: not recorded in my run.) One day's strike is flat across all hours once the floor binds.

**Example, live 2026-11-02 HE19** **[L]**, TMSR price $10.09, TMSR designated 343.2 MW, strike 272.93, GMM 76.06:
- Hourly credit to TMSR suppliers: 343.2 × 10.09 = **$3,462.89**
- Implied renewables term in FER: 14,360 forecast − 13,591.2 FER = 768.8 MW
- If RT Hub were $120: close-out at the floor strike is 0. Under the GMM strike it would be 120 − 76.06 = $43.94/MWh, or $15,080 on those 343.2 MW.

**Offer mitigation in this market** **[S]** — [EMM comments](https://www.potomaceconomics.com/wp-content/uploads/2026/08/EMM-Comments-on-DAAS-Reforms_8-06-2026.pdf): conduct threshold = max(2 × expected close-out, $2/MWh) + 1.5 × avoidable input cost. Impact threshold = 150% of the median hourly gap between conduct thresholds and benchmarks, and ISO-NE proposed a $3/MWh floor.

#### 9. NCPC and BPCG (the US version of Fark Tutarı)

**Purpose.** Both guarantee a resource its offered costs when market revenue falls short. 

**NYISO DA BPCG** **[P]** — [MST 18.2.2.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf): max( Σₕ [incremental bid cost + min-generation cost + start-up cost − LBMP revenue − net ancillary revenue], 0 ). The PDF text layer scrambles this equation, so I rebuilt it from its defined terms: E (scheduled MWh), MGH, C, MGC, SUC, LBMP, NASR. Each type of BPCG is calculated and paid independently of the others (Attachment C, PDF p. 605).

Illustrative: start-up 10,000 + min gen 30,000 + incremental 20,000 = 60,000 cost. LBMP revenue 55,000, ancillary 1,000. BPCG = max(60,000 − 56,000, 0) = **$4,000**.

**NYISO DAMAP**: a supplemental payment to a Supplier who buys out of a DA schedule so that a balancing payment offsets its DA margin **[P]** — [MST definitions](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf)

**ISO-NE NCPC** has the same structure, calculated per Appendix F: DA credits, RT commitment credits and RT dispatch credits, each from eligible quantity, cost and revenue **[P]** — [Appendix F, effective 2026-11-01](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_f.pdf). `loadzonencpc` reports credits by type: Economic, High Voltage, Low Voltage, LSCPR, SCR, Performance Audit, RRPOC, DLOC **[L]** — [file](https://www.iso-ne.com/transform/csv/loadzonencpc?start=20261026). ISO-NE must also post an operator-initiated commitment report within 30 days of month end **[P]** — [III.F.4.3](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_f.pdf)

#### 10. Capacity, ISO-NE

**Base**: monthly payment for a Capacity Supply Obligation (CSO) **[P]** — [III.13.7.1](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf). Illustrative at FCA 18: 100 MW × $3.580/kW-month = **$358,000** a month.

**Performance, for each 5-minute scarcity interval** **[P]** — [III.13.7.2](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf):
- Balancing Ratio = min( (Load + Reserve Requirement) / Total CSO, 1.0 )
- Score = Actual Capacity Provided − CSO × Balancing Ratio. It can be negative, and resources with no CSO score too.
- Payment = Score × Rate

Rate by period **[P]** — III.13.7.2.5: $2,000 from 2018-06-01, $3,500 from 2021-06-01, $5,455 from 2024-06-01, $9,337 from 2025-06-01 to 2026-08-31, then **$3,500**.

Illustrative. CSO 100 MW, ratio 0.80, provided 60 MW: Score = 60 − 80 = −20 MW, or −1.667 MWh over 5 minutes (my reading of the units). Payment at $3,500 is **−$5,833**. The same interval at $9,337 was −$15,562.

Monthly losses stop at Auction Starting Price × CSO, and an annual stop-loss also applies (III.13.7.3). Live: `cscr` for 2026-10-29 returned no events, and `performancescore` for 2026-09 no rows **[L]**.

#### 11. Capacity, NYISO

**Rule** **[P]** — [MST 5.14.1.2](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf): a line through a reference point at 100% of the requirement and $0 at a set surplus level, capped at 1.5 times monthly levelized peaker cost. Curves are reset every four years (5.14.1.2.2). Prices are in $/kW-month of ICAP, later translated into Unforced Capacity terms.

Winter 2026-27 points, effective 2026-08-25, ER26-2959-000 **[P]**:

| Locality | Max | At 100% | $0 point |
|---|---:|---:|---:|
| NYCA | $14.16 | $4.13 | 112% |
| G-J | $13.23 | $3.69 | 115% |
| NYC | $21.10 | $10.18 | 118% |
| Long Island | $30.82 | $8.36 | 118% |

**Example, calculated from the table**: P(x) = ref × (zero − x) / (zero − 100):
- NYCA at 105%: 4.13 × 7/12 = **$2.41/kW-month**
- NYC at 105%: 10.18 × 13/18 = **$7.35/kW-month**
- NYCA hits its max at x = 112 − 12 × 14.16/4.13 = **70.9%**

#### 12. SEEM price

**Rule** **[P]** — [Market Rules IV.C](https://southeastenergymarket.com/wp-content/uploads/SEEM-Market-Rules-1.pdf):
- The algorithm maximizes total benefit: (Bid − Offer) × MW, less transmission losses on the contract path.
- Energy Exchange Price = average(Bid, Offer) + ½ × net Losses, where net Losses = Losses paid by Seller − Losses paid by Buyer.
- If the price exceeds an Offer's stated maximum, it is pushed down to that cap, shifting benefit to the Buyer. Total benefit stays the same.

Illustrative: Bid 40, Offer 30, seller losses 1.00, buyer losses 0.50: 35 + ½ × 0.50 = **$35.25/MWh**.

### Inferences
- **Layer 3 is much thinner here than in Turkey.** Using the baseline's three layers, US energy prices are all layer 1 (optimized). Reserves are close to layer 2 (administered curves in shortage), and there is almost no layer 3 tariff-style energy charge. eptr2's cost calculators have no direct US twin; their nearest analogs are NCPC allocation and PfP.
- **The strike floor changed the product.** With the strike near $270 in late October 2026 against an expected Hub that never passed $73.26 in the days checked, expected close-out cost fell from about $5 to about zero in the sampled rows. So what suppliers sell moved from a near-the-money option to a tail option.
- **The strike is not simply expected Hub + $10 in these columns.** See Gaps.
- **A PfP rate that fell 62.5% on 2026-09-01** changes the value of winter availability. Any model holding $9,337 is wrong from this date.

### Gaps
- **Strike vs. Expected RT Hub.** The gap is not a flat $10: 2026-07-16 ranged $6.18 to $12.13 (mean $9.60), 2026-10-20 $3.95 to $11.55 (mean $9.51), and GMM on 2026-11-02 $6.79 to $12.09 (mean $9.81) **[L]**. Rule says $10 above "a forecast of the expected hourly Real-Time Hub Price". The published column may be a different estimate. Unresolved.
- **Why HE17 hourly differs from the rounded mean** by more than rounding.
- **The floor's inputs**: heat rate, emissions cost, fuel price. III.1.8.2(c) says ISO-NE will describe them, and I did not find that document.
- **EIR clearing formula and FER price formula** (III.2.6.2) were not transcribed.
- **NCPC formula details** and allocation in Appendix F. I read the structure, not each equation.
- **NYISO ICAP auction clearing.** I read the demand curve, not how the strip and monthly auctions interact.

## How do EPTR's key data types map to these systems?

### Takeaway
Prices map well and improve on EPTR, since both ISOs give nodal components at 5-minute resolution. Plant plans, named outages, order books, intraday trades and company volumes have no public equivalent, because schedules are proprietary and offers appear only after three to four months, with IDs masked.

### Cited Findings

Sources for this section are those already cited: NYISO names from [gridstatus](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py) [S]; rules from the [MST](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) [P]; ISO-NE names from live [ISO Express](https://www.iso-ne.com/isoexpress/web/reports/pricing) and [API docs](https://webservices.iso-ne.com/docs/v1.1/) [L]; Southeast from [SEEM rules](https://southeastenergymarket.com/wp-content/uploads/SEEM-Market-Rules-1.pdf) [P], [EIA-930](https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv) [L] and [PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferceqr.html) [S]. "None" means I found no public equivalent, and the reason is given. NYISO delays are tariff deadlines, not measurements.

**Day-ahead market (GÖP)**

| eptr2 key | NYISO | ISO-NE | Southeast |
|---|---|---|---|
| `mcp`, `ptf` (PTF) | `damlbmp_zone`, `_gen`. Hourly, zone and bus. By 11:00 D-1 | `WW_DALMP_ISO_YYYYMMDD.csv`; API `hourlylmp/da/final`. Hourly, 1,207 locations. About 13:00 D-1 | None. No DA market. EQR day-ahead bilateral trades, quarterly |
| `interim-mcp` | None as a dataset. Price may be "reserved" before the operating day; notice only | None as a dataset. Provisional notice before 12:01 a.m.; corrected in 3 business days | None |
| `dam-clearing` | Not confirmed by name | `hourlydayaheaddemand`; API `dayaheadhourlydemand`. Hourly, system. D-1. Company view: none, masked | None |
| `dam-volume` | None. Derive from price × quantity | None. Derive | None |
| `supply-demand` | None. Rebuild from bid data at 3 months | None. Rebuild from offers at 3 to 4 months. No single curve exists under nodal clearing | None |
| `dam-bid`, `dam-offer` | Bid data at 3 months, masked | `hbdayaheaddemandbid`, `hbdayaheadenergyoffer`. M+3 to M+4 | SEEM masked bids, 4 months, intra-hour only |
| `pi-bid`, `pi-offer` | Self-committed offers are Bids under the tariff; fields in the posted file not confirmed | `Must Take Energy`, `Unit Status=MUST_RUN`; lagged | None |
| `dam-block-*` | None. No block orders: three-part offers instead (start-up, min-gen, incremental) | None. Three-part fields in `hbdayaheadenergyoffer`: start-up, no-load, 10 segments | None. SEEM has All or Nothing flag |
| `dam-flexible-*` | None | None | None |
| `dam-diff` | Zonal Uplift Report by 20 days after month. BPCG, DAMAP | `loadzonencpc` about D+6; `ncpc/daily` by type | None |

**Intraday market (GİP).** These markets have no continuous intraday trading. RT is a central dispatch.

| eptr2 key | NYISO | ISO-NE | Southeast |
|---|---|---|---|
| `wap` | None. Nearest: RTC 15-minute rows in `realtime` file | None | SEEM daily weighted average match price, hourly, D+1. Nearest real analog |
| `idm-qty`, `idm-volume` | None | None | SEEM hourly and daily MWh sold, 15 min after hour |
| `idm-log` | None | None | SEEM matched pairs, masked, 4 months |
| `idm-mm-*` | None | None | SEEM monthly min, max, average |
| `idm-ob-qty` | None | None | SEEM bid and offer counts, MWh by hour |
| `idm-summary`, `idm-contract-list`, `idm-order-history` | None | None | SEEM monthly report; order detail only masked at 4 months |

**Balancing (DGP)**

| eptr2 key | NYISO | ISO-NE | Southeast |
|---|---|---|---|
| `smp`, `smf` (SMF) | `realtime_zone`, `_gen`. 5-min, each RTD. `rtlbmp` hourly | `lmp_5min_*`, `lmp_rt_prelim_*`, `lmp_rt_final_*`; API `fiveminutelmp`, `hourlylmp`. 5-min, near real time; final next business day | None |
| `smp-dir` | None. No direction concept; check `RealTimeEvents` and reserve prices | None. `Marginal Flag` in `genfuelmix` shows the marginal fuel | None |
| `mcp-smp-imb` | None. One RT price both ways | None. Same | None |
| `bpm-up`, `bpm-down` | None. Dispatch is confidential; masked bids show price only | None. Same | None |
| `bpm-orders`, `bpm-orders-w-avg` | Operator-initiated commitment report (4.1.3.4) | `operator-initiated-commitments` report, within 30 days | None |
| `imb-qty`, `imb-vol` | None published | None; `whlsecost/hourly` gives zonal RT load obligation and cost, M+1 | None |
| `imb-qty-g` | None. I found no balancing group (DSG) concept in the text I read | None. Same | None |
| KÜPST | None. No plan-deviation charge found | None. Same | None |
| `congestion-cost` | `LimitingConstraints`, `DAMLimitingConstraints`, 5-min and hourly, plus congestion in LBMP | `dayaheadconstraints`, `realtimeconstraints`, `fiveminuteconstraints`, `fifteenminuteconstraints`, plus component | SEEM implied marginal benefit of ATC limits, monthly |
| `iskk` | Loss component in LBMP | `Marginal Loss Component`; each node | Provider-specific loss rates |
| `zero-balance` | Residual loss payments (17.2) and uplift allocation | NCPC allocation | None |

**Generation**

| eptr2 key | NYISO | ISO-NE | Southeast |
|---|---|---|---|
| `kgup`, `kgup-v1`, `dpp-bulk` | **None.** "All schedules shall be considered proprietary" (4.2.5) | **None.** Only masked offers later; system totals in `morningreport` | **None.** Integrated utility dispatch |
| `kudup` | None | None | None |
| `eak` | None by unit. Forecast outage MW, `gen_maint_report.csv`, 30 days | System: `nextdayoperationalcapacityreport`, `forecastcapacity`; asset: `seasonal-claimed-capability` report | None |
| `rt-gen` by source | `rtfuelmix` | `genfuelmix`, same day; `daily-gen-fuel-type` | EIA-930 by BA and fuel, hourly, about D+1 in bulk |
| `rt-gen` by plant, `rt-gen-bulk` | None | None | None. EPA hourly CEMS is listed by [PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/index.html), untested |
| `uevm` | None by plant | None by plant | None |
| `lic-pp-list` | Gold Book yearly, interconnection queue | CELT Report, interconnection queue | EIA-860 |

**Consumption and bilateral**

| eptr2 key | NYISO | ISO-NE | Southeast |
|---|---|---|---|
| `rt-cons` | `pal` 5-min zonal; `palIntegrated` hourly | `fiveminutesystemload`, `hourlysystemdemand`, `fiveminuteestimatedzonalload` with BTM solar | EIA-930 demand, hourly |
| `load-plan` | `isolf`, published daily between 07:10 and 08:25 EST ([MIS list P-7](https://mis.nyiso.com/public/P-7list.htm), read 2026-12-28) | `reliabilityregionloadforecast` 09:11 for D+1; `hourlyloadforecast`, `sevendayforecast` | EIA-930 demand forecast |
| `uecm` | Not confirmed by name | `whlsecost/hourly` RTLO, M+1 | Form 714 hourly, yearly |
| `st-uecm`, `su-uecm` | None | None | None found. EIA-861 is annual |
| `long-term-demand-forecast` | Gold Book | CELT Report, named in the Information Policy | Form 714 forecast |
| `bi-long`, `bi-short` | None | None. Internal bilaterals are private | **EQR has them with prices and named sellers,** quarterly |
| `bi-euas` | None | None | None identified |

**Renewables**

| eptr2 key | NYISO | ISO-NE | Southeast |
|---|---|---|---|
| `ren-rt-gen` | `rtfuelmix` wind, solar lines; BTM solar | `genfuelmix` wind, solar | EIA-930 wind, solar columns |
| `ren-uevm`, `ren-unit-cost`, `ren-lic-cost`, `ren-income`, `ren-total-cost`, `ren-capacity`, `ren-participant-list` | None. No central support scheme in the ISO data I read | None. Same | None |
| `ren-ul-gen`, `ren-ul-cost` | `btmactualforecast` estimate about 8 h after D, volume only | BTM solar in `fiveminuteestimatedzonalload`, volume only | None |
| `wind-forecast` | Not confirmed | `wphf`, `sphf`; API `sevendaywindpowerforecast`, daily for 8 days | None |

**Ancillary, capacity, outages, transmission, participants**

| eptr2 key | NYISO | ISO-NE | Southeast |
|---|---|---|---|
| `anc-pfk`, `anc-pf-qty` | None. No primary frequency market found | None | None |
| `anc-sfk`, `anc-sf-qty` | Regulation in `damasp`, `rtasp`. DA hourly, RT 5-min | `fiveminrcp`; offers `hbregulationoffer` | None |
| Reserves (no Turkish row) | `damasp`, `rtasp` | `daasreservedata`, `daasstrikeprices`, `fiveminreserveprice`, `finalhourlyreserveprice` | None |
| Capacity mechanism | ICAP Spot, strip, monthly auctions, monthly reports | FCA results, `hbfcmara`, `hbfcmmra`, `performancescore`. Prompt auction from 2028 | None found |
| `mms` | None named. `gen_maint_report.csv` aggregate | None named. Generators masked | None |
| `planned-outages`, `unplanned-outages` (transmission here, distribution in Turkey) | Outage files per catalogue | `outages` short-term and long-term with station and equipment, and actual start and end; `ams` | OASIS, unverified |
| `line-capacities` | `ExternalLimitsFlows`, 5-min; ATC/TTC | `totaltransfercapability`, forward 7 days, by interface | OASIS ATC; SEEM ATC monthly |
| `tcat-pre-month-forecast`, `tcat-pre-year-forecast` | Long-term ATC/TTC, per catalogue | `totaltransfercapability`, about 7 days ahead. Nothing monthly or yearly confirmed | OASIS, unverified |
| `capacity-demand` | None. Scheduling is implicit; TCC auctions separate | None. Implicit; `ftrauctionresults`, `ftrauctionclearingprices` | OASIS transmission requests, unverified |
| `nominal-capacity` | `ExternalLimitsFlows` | `fiveminuteexternalflow`, `actualinterchange`, `hourlybainterchange` | EIA-930 total interchange |
| `market-participants`, `gen-org`, `gen-uevcb`, `pp-list` | `generatorname.csv`, `load.csv` with PTID | `locations`; asset names in `monthlyassetncpc` | EIA-860, EQR identity table |
| `eic-x-org-list`, `eic-w-org-list` | None. PTID instead | None. Location ID instead | None. EIA BA codes |

**Derivatives, gas, certificates, hydro**

| eptr2 key | NYISO | ISO-NE | Southeast |
|---|---|---|---|
| `vep-*`, VİOP | None on ISO systems. TCC only | None on ISO systems. FTR only. EIA republishes ICE `Nepool MH DA LMP Peak` biweekly | None. No public hub |
| Gas `ng-*` | None | EIA republishes Algonquin Citygates | None on these systems |
| `yek-g-wap`, `yek-g-match-quantity`, `yek-g-trade-volume`, `yek-g-issued` | None on ISO systems | None on ISO systems | None |
| `dams-*` | None found | None found | None found. TVA unreachable |

### Inferences
- **Three EPTR strengths have no US twin here:** plant-level forward plans, named real-time outages, and organization-level volumes. If the 2027 list drops org-level data as the baseline warns, Turkey moves toward the US norm on that one.
- **Nearest thing to a full US eptr2 for ISO-NE** is the 138 ISO Express page IDs I counted, some of them menu nodes, over two URL families plus one calendar rule for disclosure.
- **For NYISO the key question is host choice,** then folder names. Build the client on `oasis-postings` naming, with MIS as a fallback for old dates, as `gridstatus` does.

### Gaps
- Rows marked "Not confirmed" for NYISO. I could not read MIS's own list.
- Whether any row labelled None has a paid or members-only equivalent.
- I did not check NEPOOL GIS or NYGATS for certificates, or ICE and Nodal for futures, since those sites are out of the assigned systems and I had no search.

## What changed in 2025 and 2026?

### Takeaway
ISO-NE changed the most: day-ahead ancillary services (March 2025), the end of forward capacity auctions (March 2026), a lower performance rate (September 2026) and a new strike floor (October 2026). NYISO's main data change is the host migration, and SEEM's is an hourly price disclosure won through settlement.

### Cited Findings

| Date | Market | Change | Evidence |
|---|---|---|---|
| 2025-03-01 | ISO-NE | First delivery day in DA ancillary strike file | [L] [file](https://www.iso-ne.com/transform/csv/daasstrikeprices?start=20250301&end=20250301); [S] [EMM](https://www.potomaceconomics.com/wp-content/uploads/2026/08/EMM-Comments-on-DAAS-Reforms_8-06-2026.pdf) |
| 2025-03-18 | SEEM | FERC unanimously reaffirmed approval | [S] colleague note; [P] release says "reaffirmed its authorization in 2025" |
| 2025-06-01 | ISO-NE | PfP rate $9,337/MWh | [P] [III.13.7.2.5](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf) |
| 2025 | NYISO | Separate summer and winter ICAP curves by Capability Period from 2025-26 | [P] [MST 5.14.1.2](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| 2025-12 | NYISO | `oasis-postings` becomes source for `realtime_zone` from 2025-12-06, BTM files from 2025-12-22 to 24 | [S] [gridstatus](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py) |
| 2026-01-05 | SEEM | FERC accepted settlement: prior-hour average price to be public; opponents withdraw | [P] [release](https://southeastenergymarket.com/wp-content/uploads/FERC-Accepts-Southeast-Energy-Exchange-Market-Settlement.pdf) |
| 2026-03-29 | NYISO | `DAM_ASP` read from new host from this date | [S] [gridstatus](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py) |
| 2026-03-30, 03-31 | ISO-NE | Prompt capacity market accepted, effective next day | [S] colleague note citing [order](https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf); [P] page stamps |
| 2026-07-16 | ISO-NE | DASI reforms filed, ER26-3176-000: FER on forecast wind and solar, higher strike, $3 impact floor | [S] [EMM](https://www.potomaceconomics.com/wp-content/uploads/2026/08/EMM-Comments-on-DAAS-Reforms_8-06-2026.pdf) |
| 2026-08-25 | NYISO | Special winter 2026-27 ICAP curves, ER26-2959-000 | [P] [MST 5.14.1.2.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| 2026-09-01 | ISO-NE | PfP rate falls to $3,500/MWh | [P] [III.13.7.2.5](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf) |
| 2026-09 | NYISO | ACE zips available on new host | [S] [gridstatus](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py) |
| 2026-09-16 | NYISO | Att. B and 4.4 restated under ER26-2567-002; Rate Schedules 3 and 4 under ER25-2382-002 | [P] page stamps; filings unread |
| 2026-10-01 | NYISO | OASIS front end file last modified | [L] [oasis.prod.nysdi.com](https://oasis.prod.nysdi.com/) |
| 2026-10-01 | ISO-NE | Market Rule pages under ER26-3379-000 | [P] page stamps; filing unread |
| 2026-10-12 | NYISO | The client reads `isolf` from the new host, because its comment says MIS stopped. NYISO's own list shows `isolf` updated on MIS on 2026-12-28 at 07:15 EST, so MIS has not stopped (corrected 2026-12-28) | [S] [gridstatus](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py); [P] [MIS list P-7](https://mis.nyiso.com/public/P-7list.htm) |
| 2026-10-22, 10-23 | ISO-NE | GMM columns appear on delivery 10-22 (floor 0.00); floor live 10-23 at $270.17 | [L] strike files |
| 2026-10-28 | NYISO | MST 4.1 restated, ER26-3648-000 | [P] page stamp; filing unread |
| 2026-11-01 | ISO-NE | Market Rule 1 and Appendix F stamped ER26-105-000. US standard time returns, first 25-hour file | [P], [L] |

**All MST page stamps dated 2025 or later, by my parse of the PDF** **[P]** — [MST](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf). 19 date and docket pairs: 2025-02-03 ER25-642-000; 2025-03-01 ER25-1462-000; 2025-10-31 ER19-2276-007, ER26-1265-000; 2025-12-24 ER26-235-000; 2026-02-18 ER26-844-000; 2026-03-16 ER26-570-000, -001; 2026-05-01 ER25-1812-000; 2026-06-28 ER26-1431-000; 2026-07-21 ER26-3266-000; 2026-08-01 ER26-2987-000; 2026-08-25 ER26-2959-000; 2026-08-27 ER25-2680-002; 2026-09-16 ER25-2382-002, ER25-1998-002, ER26-2567-002; 2026-10-21 ER26-3586-000; 2026-10-28 ER26-3648-000.

**Ahead** 
- NYISO's Dynamic Reserve project is targeted for 2028, and the monitor criticises its design **[S]** — [2025 monitor report](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)
- ISO-NE's first prompt auction falls around spring 2028, by a colleague's inference **[S]**.
- The SEEM auditor recommends assessing longer trading horizons **[P]** — [2025 audit](https://southeastenergymarket.com/wp-content/uploads/2025-Annual-Report.pdf)

### Inferences
- **Dates that break pipelines**: ISO-NE strike rows flat by hour from 2026-10-23, GMM and Floor columns newly filled from 2026-10-22, PfP rate step on 2026-09-01, and NYISO source switches at each folder's first date.
- **A one-line warning for a Tideseed US product**: these rules change often, by docket, with page-level effective dates, which is the same pattern as Turkey's dated parameter table. A dated per-tariff table is the right design.

### Gaps
- **Effective date conflict on the strike floor.** Data shows it live for delivery on 2026-10-23, while the rule page carries "November 1, 2026 – Docket No. ER26-105-000", and the reform filing is ER26-3176-000. Resolved 2026-12-28: FERC accepted the floor in ER26-3176-000 on 2026-09-14, effective 2026-10-22 **[P]** — [196 FERC ¶ 61,198, P 20 and 62](https://www.iso-ne.com/static-assets/documents/100039/er26-3176-000.pdf). The floor is set daily and was $161.13 for delivery on 2026-12-28 **[L]**.
- **What ER26-105-000 changed.** It stamps most of Market Rule 1 and Appendix F, and I did not identify its subject.
- **Each NYISO docket's subject.** Stamps prove a page changed, not why.
- **NYISO's own notice on the MIS retirement** and any cutover dates. The evidence is client code only.
