# CAISO and the Western US market data systems, mapped to EPTR

State of knowledge as of 2026-11-01. Live tests ran between about 18:15 and 19:00 UTC. The Turkish side comes from `00-baseline-eptr2.md` in this folder.

Evidence tags. **[P]** primary source I read: an operator writing about its own system, a regulation, or a government data page. **[L]** my own live test on 2026-11-01. **[S]** secondary, and each [S] names its kind:
- `[S, gridstatus]`: source code of the maintained open client, at commit [`e464ba1`](https://github.com/gridstatus/gridstatus/tree/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3) (main, 2026-11-01). Good evidence of how the API behaves, but not CAISO's own text.
- `[S, BPA]`: a Bonneville Power Administration (BPA) document about CAISO rules. BPA is a WEIM participant, so this is first-hand practice, but it is not CAISO's tariff. Many of these documents are dated, and each date is given.
- `[S, press]`: trade press or a third-party analyst.

**Three limits on this note. Read them first.**
1. **No caiso.com host could be reached from this network, so nothing about OASIS was live-tested.** Every CAISO endpoint detail below is [S]. The only CAISO-authored text I read is one letter hosted on bpa.gov. Details are in the first section.
2. **The session's web search budget was already used up when this task started.** I ran no searches. Discovery was limited to direct fetches: URLs in sibling notes, site navigation, a sitemap, and citations inside documents I read.
3. **I did not route around any block.** No third-party resolver, proxy, reader or archive was used. Another agent's `web.archive.org` copies appear in the shared search index, and I did not use them. Anything I remember but could not source is under Gaps, labelled "Unverified recollection", and is not to be treated as fact.

Reproduction: gridstatus files are at the commit above. EIA and BPA results come from files fetched on 2026-11-01. They roll forward, so a re-run will show different numbers.

## From Tideseed's network, which Western systems can actually be reached?

### Takeaway
From this network in Turkey, everything under caiso.com fails at DNS because none of CAISO's six authoritative name servers answers. OASIS, Today's Outlook, the tariff and the BPMs could not be opened. BPA, SPP's public site and EIA files work. Any CAISO pipeline needs a first test from a US-hosted runner, and that is a decision for the user, not something I worked around.

### Cited Findings

**DNS diagnosis of caiso.com, all [L], about 18:18 to 18:20 UTC**
- `dig www.caiso.com` and `dig oasis.caiso.com` through the system resolver (192.168.1.1) returned "connection timed out; no servers could be reached".
- `dig NS caiso.com @a.gtld-servers.net` worked. It delegates to `ns1`, `ns2`, `dns-a`, `dns-b`, `dns-c` and `dns-d.caiso.com`, with glue 12.200.60.228, 12.231.58.228, 45.42.16.228, 45.42.22.228, 45.42.16.229, 45.42.22.229.
- Direct UDP queries to all six timed out. TCP queries to two of them (12.200.60.228, 45.42.16.228) also timed out.
- Control: `dnsb.spp.org` answered a direct query with NOERROR, so direct DNS from this network works.
- The exact test URL `https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6&queryname=PRC_LMP&version=12&startdatetime=20261030T07:00-0000&enddatetime=20261031T07:00-0000&market_run_id=DAM&node=TH_SP15_GEN-APND` failed with `nodename nor servname provided, or not known`.
- `www.westerneim.com` failed the same way (`ENOTFOUND`).
- A sibling note hit the same wall from this machine: "caiso.com did not resolve" — `../wholesale-design.md`, line 133.

**Other hosts**

| Host or URL | Result on 2026-11-01 | Tag |
|---|---|---|
| `transmission.bpa.gov`, `www.bpa.gov` | 200, open | [L] |
| `www.eia.gov` | Python `urllib` with a plain research User-Agent: 403 Akamai. Node's default `fetch` and the context-mode fetch tool: 200. I set no browser headers. `/electricity/gridmonitor/knownissues` still failed (403, then 503) | [L] |
| `api.eia.gov/v2/electricity/rto/region-data/data/...` with no key | 403, `API_KEY_MISSING` | [L] |
| `www.spp.org`, `www.marketsplus.org` | 200 | [L] |
| `portal.spp.org`, `marketplace.spp.org` | Timed out | [L] |
| `www.oasis.oati.com` | Resolves, HTTP timed out. `oasis.oati.com` has no A record | [L] |
| `www.ferc.gov`, `elibrary.ferc.gov`, `data.ferc.gov` | 403, Cloudflare | [L] |
| `eqrreportviewer.ferc.gov`, `etariff.ferc.gov` | Timed out | [L] |
| `www.wecc.org` | 403, Cloudflare. `feature.wecc.org/soti/index.html` was 200 | [L] |
| `www.wregis.org`, `www.nerc.com`, `www.ice.com`, `ww2.arb.ca.gov` | 403, Cloudflare | [L] |
| `www.nodalexchange.com`, `www.cmegroup.com` | 403 nginx; read timed out | [L] |
| `www.cpuc.ca.gov`, `docs.cpuc.ca.gov` | DNS failure | [L] |
| `www.energy.ca.gov`, `cdec.water.ca.gov`, `www.pacificorp.com` | Timed out | [L] |
| `www.wapa.gov`; `www.nwd-wc.usace.army.mil` | TLS handshake failure; TLS certificate verify failure, both from Python | [L] |
| `api.gridstatus.io/v1/datasets` | 401, `{"detail":"Missing API Key."}`, so the host is reachable | [L] |
| `api.epa.gov/easey/...` | 403, `API_KEY_MISSING` | [L] |
| `www.govinfo.gov`, `campd.epa.gov`, `www.westernpowerpool.org`, `www.nwcouncil.org`, `www.nwrfc.noaa.gov`, `www.cbr.washington.edu/dart`, `github.com`, `pypi.org` | 200 | [L] |
| `www.federalregister.gov`, `www.ecfr.gov` | Redirected to `unblock.federalregister.gov`, not bypassed | [L] |

### Inferences
- **The failure pattern leans toward California institutions, but it is not clean.** CAISO, CPUC, CEC and CDEC all fail, while BPA, SPP, Western Power Pool and the Columbia River hosts work. PacifiCorp in Oregon also timed out, though. That fits geographic or network-level filtering, but I cannot prove it, and an outage or an upstream path problem would look the same from here.
- **gridstatus committed to main on the day of this test,** with CAISO fixes released on 2026-10-22, so OASIS is presumably serving someone. That says nothing about access from Turkey.
- **Three routes to CAISO data remain if a US runner is not wanted:** EIA-930 for load and generation, the EIA hub file for SP15 and NP15, and the hosted Grid Status API, which needs a key and whose terms I could not read. None replaces nodal LMPs except possibly the hosted API.

### Gaps
- Why CAISO's name servers stay silent, and whether a different Turkish ISP or a US-hosted runner gets through. Testing this is a user decision, because a deliberate geographic filter is not mine to route around.
- CAISO's terms of use, so I cannot say whether geographic filtering is stated policy.

## What does CAISO publish, system by system?

### Takeaway
CAISO's public layer is one big query store (OASIS), a 5-minute dashboard backed by CSV files (Today's Outlook), daily HTML and XLSX reports, and bid data held back 90 days. It is far more granular on price than EPTR, with nodal 5-minute prices, and far poorer on named plants, with no equivalent of KGÜP. CMRI is participant-only, and the DMM reports could not be read.

### Cited Findings

**Card 1. OASIS (Open Access Same-time Information System).** Turkish equivalent: EPTR's `electricity-service` market paths.
- **Operator and URL:** CAISO. API `https://oasis.caiso.com/oasisapi/SingleZip` and `/GroupZip`. Web UI `http://oasis.caiso.com/mrioasis/logon.do`. **[S, gridstatus]** — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py)
- **Covers:** prices, ancillary services, forecasts, schedules, transfers, shadow prices, fuel and GHG indices, public bids and reference data. gridstatus maps 37 datasets in `OASIS_DATASET_CONFIG` **[S, gridstatus]** — [caiso_constants.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso_constants.py). OASIS's own catalogue may be larger. I could not read it.
- **Geographic scope:** the CAISO BAA plus WEIM and EDAM areas. Transfer and forecast reports carry balancing-area IDs (`BAA_GRP_ID`, `FROM_BAA`, `TO_BAA`) **[S, gridstatus]**. A public-power analysis cites "CAISO OASIS RTPD prices for PNW WEIM BAAs" **[S, BPA-hosted]** — [PPC deck, 2026-09-22](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/20260922-ppc-markets-public.pdf)
- **Price granularity:** PNode, aggregated node (APNode), load aggregation point (LAP), and three trading hubs. Hourly DA, 15-minute FMM and HASP, 5-minute RTD **[S, gridstatus]** — same.
- **History depth:** not confirmed in general. Known floors: Imbalance Reserve and Reliability Capacity from 2026-05-01 **[S, gridstatus]** — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py)
- **Publication delay:** see the run table in the next section.
- **Access and authentication:** open. No `get_oasis_dataset` call sends a key, account or token **[S, gridstatus]** — same.
- **Interface and format:** HTTP GET returning a ZIP holding CSV (`resultformat=6`) or XML (`resultformat=5`) **[S, gridstatus]** — same.
- **Rate limits:** about 1 request per 5 seconds, per a code comment, with HTTP 429 above it. See the limits section.
- **Licence:** could not read.
- **Python clients** **[L]** — [PyPI](https://pypi.org/pypi/gridstatus/json):

| Package | Latest on 2026-11-01 | Note |
|---|---|---|
| `gridstatus` | 0.37.0, 2026-10-23 | Maintained. 67 public `get_*` methods on the `CAISO` class. Python 3.10 to 3.14. BSD-style licence text in package metadata |
| `gridstatusio` | 0.16.1, 2026-10-15 | Client for the hosted API, needs a key |
| `pycaiso` | 0.2.7, 2021-07-11 | Stale |
| `pyiso` | 0.4.0, 2017-11-06 | Stale |
| `isodata` | 0.10.0, 2022-10-24 | Older package, last release 2022 |

- **Name collision:** "OASIS" also names the FERC-mandated transmission reservation system, 18 CFR Part 37 **[P]** — [Part 37](https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/xml/CFR-2025-title18-vol1-part37.xml). BPA's is an OATI product, webSmartOASIS **[P]** — [BPA notice](https://www.bpa.gov/energy-and-services/transmission/notices/20260121-websmartoasis-5-0-release-to-production). CAISO OASIS is a market data store. They are different things.

**OASIS query catalogue, as coded by gridstatus at `e464ba1`** **[S, gridstatus]** — [caiso_constants.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso_constants.py). "Max" is the window in gridstatus's dataset config, which defaults to 31 days. Some wrapper methods still fetch day by day. None of this was tested live.

| Data | `queryname` or `groupid` | `version` | Key parameters | Max |
|---|---|---:|---|---|
| DA LMP | `PRC_LMP` | 12 | `market_run_id=DAM`, `node=` or `grp_type=ALL`, `ALL_APNODES` | 31 d one node; 1 d all nodes |
| FMM LMP | `PRC_RTPD_LMP` | 3 | `market_run_id=RTPD` | 31 d; 1 h all nodes |
| RTD LMP | `PRC_INTVL_LMP` | 3 | `market_run_id=RTM` | 31 d; 1 h all nodes |
| HASP LMP | `PRC_HASP_LMP` | 3 | `node` or `grp_type` | 1 h |
| Scheduling point and tie LMP | `PRC_SPTIE_LMP` | 5 | `market_run_id=DAM`, `RTPD`, `RTD` | 1 d DAM; 1 h others |
| AS clearing price | `PRC_AS` | 12 | `market_run_id=DAM`, `HASP`; `anc_type`, `anc_region` | 31 d |
| AS price, 15 min | `PRC_INTVL_AS` | 1 | `market_run_id=RTM` | 1 h |
| AS requirement | `AS_REQ` | 1 | `DAM`, `HASP`, `RTM`, `2DA` | 31 d |
| AS results | `AS_RESULTS` | 1 | `DAM`, `HASP`, `RTM` | 31 d |
| IR and RC price | group `DAM_CAP_PRC_GRP` | 1 | none | 1 d |
| IR requirement, IR and RC awards | groups `DAM_CAP_REQ_AWRD_GRP`, `2DA_CAP_REQ_AWRD_GRP`, `3DA_CAP_REQ_AWRD_GRP` | 1 | none | 31 d |
| Load forecast and actual | `SLD_FCST` | 1 | `7DA`, `2DA`, `DAM`, `ACTUAL`, `RTM` with `execution_type=RTPD` or `RTD` | 31 d |
| Wind and solar actual and forecast | `SLD_REN_FCST` | 1 | `ACTUAL`, `DAM`, `HASP`, `RTD`, `RTPD` | 1 d for HASP, RTD, RTPD |
| EDAM wind and solar forecast | group `EDAM_WND_SLR_FORECAST_GRP` | 1 | `resultformat=5` (XML) | Not stated |
| Load and resource schedules | `ENE_SLRS` | 1 | `DAM`, `HASP`, `RTM`, `RUC`; `tac_zone_name=ALL`, `schedule=ALL` | 31 d |
| WEIM and EDAM transfers by tie | `ENE_EIM_TRANSFER_TIE` | 4 | `baa_grp_id=ALL`; `RTD` or `RTPD` | 31 d |
| Schedule by tie | groups `DAM_`, `RUC_`, `RTPD_`, `RTD_ENE_SCH_BY_TIE_GRP` | 12 | none | 1 d |
| Transmission interface usage | `TRNS_USAGE` | 1 | `DAM`, `HASP`, `RRPD` (spelled so in the code); `ti_id`, `ti_direction` | 31 d |
| Shadow prices | `PRC_NOMOGRAM`; `PRC_RTM_NOMOGRAM`; `PRC_RTM_FLOWGATE` | 1 | First takes `DAM`, `HASP`, `RTM` | 31 d |
| Aggregated generation outages | group `AGGR_OUTAGE_SCH_GRP` | 1 | none | Fetched daily by its method |
| Public bids | groups `PUB_DAM_GRP`, `PUB_RTM_GRP` | 3 | Published after 90 days | 1 d |
| Price corrections | group `PRC_CORR_GRP` | 1 | `startdatetime` only, one trade date | 1 d |
| Gas price by fuel region | `PRC_FUEL` | 1 | `fuel_region_id=ALL` | 31 d |
| GHG allowance index | `PRC_GHG_ALLOWANCE` | 1 | none | 31 d |
| PNode to APNode map | `ATL_PNODE_MAP` | 1 | `pnode_id=ALL` | 31 d |
| Excess behind-the-meter production | `ENE_EBTMP_PERF_DATA` | 11 | Published after 3 months | 31 d |

**Card 2. Today's Outlook.** Turkish equivalent: the anonymous `dashboard/*` feeds on EPTR.
- **URL:** `https://www.caiso.com/outlook/current/{file}.csv` for today and `https://www.caiso.com/outlook/history/{yyyymmdd}/{file}.csv` for past days **[S, gridstatus]** — [caiso_constants.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso_constants.py). The base URL was updated in gridstatus v0.29.0, 2025-01-15 **[S, gridstatus]** — [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md)
- **Files gridstatus reads** **[S, gridstatus]** — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py):
  - `fuelsource.csv`, the 5-minute fuel mix.
  - `demand.csv`, with column `Current demand`.
  - `storage.csv`, with `Total batteries`, `Stand-alone batteries`, `Hybrid batteries`. Negative means charging.
  - `rtm_forecast_7day.csv`, with `Demand`, `Net Demand`, DA forecasts, resource adequacy capacity forecast, reserve requirement and resource adequacy credits.
  - `stats.txt`, JSON with `slotDate`, `gridstatus` and `Current_reserve`. Status values seen: Normal, Restricted Maintenance Operations, Flex Alert.
- **Granularity and scope:** 5 minutes, CAISO system-wide, no nodes.
- **Access, format:** open, CSV, no key. Rate limits and licence not confirmed.
- **Traps** **[S, gridstatus]** — same source:
  - "CAISO will serve cached data from cloudfront on the same url if the url has not changed", so gridstatus appends `?_=<epoch>`.
  - In spring, "caiso keeps the non-existent hour but has nulls for all other columns".
  - Extra rows can appear at the end, and a final midnight row can belong to the next day.
  - In `rtm_forecast_7day.csv`, `Time` marks interval end.
  - The "current" file may still hold the previous day.

**Card 3. Renewables and storage reporting.** Turkish equivalent: `rt-gen`, `ren-rt-gen`, `wind-forecast`.
- **Daily renewable report:** `https://www.caiso.com/documents/daily-renewable-report-{mmm-dd-yyyy}.html`, falling back to `...-corrected.html`. It is HTML with chart data held in JavaScript arrays **[S, gridstatus]** — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py)
- **Content:** 5-minute solar and wind for CAISO (RTD, FMM, IFM, actual, DA forecast) and for WEIM (RTD, FMM, base schedule, actual). Curtailment is split by Economic, SelfSchCut and OperatorInstruction, each Local or System, hourly, daily and monthly **[S, gridstatus]** — [caiso_constants.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso_constants.py)
- **Timing:** "data is released at 10 AM for the previous day" **[S, gridstatus]** — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py)
- **Legacy:** curtailment PDFs run from 2016-06-30 to 2025-05-31 only **[S, gridstatus]** — same.
- **Daily Energy Storage Report:** `daily-energy-storage-report-{slug}.html`, with several slug formats and a `-corrected` form. "The arrays contain numeric values only; they do not include timestamps", so times are rebuilt by array index from the start of the operating day. It covers awards (IFM, FMM, RTD), RUC energy awards, bids and state of charge **[S, gridstatus]** — [daily_energy_storage.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/daily_energy_storage.py)

**Card 4. Public bids.** Turkish equivalent: `supply-demand`, `dam-bid`, `dam-offer`, but delayed by months.
- `PUB_DAM_GRP` and `PUB_RTM_GRP`, version 3, resultformat 6, one day per request, publish delay 90 days **[S, gridstatus]** — [caiso_constants.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso_constants.py)
- Field list, identity masking and file size: not confirmed.

**Card 5. Outage reporting.** Turkish equivalent: PMS (`mms`), but next-day rather than within the hour.
- **Curtailed and Non-Operational Generator Prior Trade Date Report:** daily XLSX, earliest 2021-06-17, sheet `PREV_DAY_OUTAGES`. The URL is `https://www.caiso.com/documents/curtailed-non-operational-generator-prior-trade-date-report-{yyyymmdd}.xlsx`. The date format changed on 2024-05-31 and again after 2025-01-12, and 2024-06-01 has an extra "and" in the name. Columns include `OUTAGE MRID` and `CURTAILMENT START DATE TIME`. An outage repeats across days, so de-duplicate on those two **[S, gridstatus]** — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py)
- **Aggregated outages:** `AGGR_OUTAGE_SCH_GRP`, hourly MW by trading hub and fuel (Thermal, Renewable, Hydro, Not Available), with `REPORT_DATE_GMT`. ZP26 publishes only the aggregate **[S, gridstatus]** — same.

**Card 6. CMRI.** Turkish equivalent: EPİAŞ's participant market applications, which the baseline puts behind the separate CAS login rather than EPTR.
- All I could confirm: access has to be arranged. BPA customers asked about it in 2022, and BPA replied it was "working with the CAISO" to enable access **[S, BPA]** — [March 2022 workshop](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220331-eim-workshop.pdf)
- Everything else (URL, authentication, fields, API) is unconfirmed.

**Card 7. Department of Market Monitoring (DMM) reports.** No reachable DMM report. RTO Insider lists DMM as a keyword on a 2026-09-30 EDAM article **[S, press]** — [RTO Insider](https://www.rtoinsider.com/146932-pge-hours-away-edam-entry-caiso-addresses-kinks). A sibling note records the same failure — `../wholesale-design.md`, line 293. The closest thing I have is CAISO's own monthly EDAM reporting, known through press only. See the WEIM and EDAM section.

**Card 8. Static files.**
- Interconnection queue: `http://www.caiso.com/PublishedDocuments/PublicQueueReport.xlsx` **[S, gridstatus]**.
- Fuel regions: `https://www.caiso.com/documents/fuelregion_electricregiondefinitions.xlsx`, sheet `GPI_Fuel_Region` **[S, gridstatus]** — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py)
- Charge code matrix `ISOMarketChargeCodesMatrix.xls` **[S, BPA 2018]** — [EIM 101](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf)
- Average emissions rate reports `https://www.caiso.com/library/average-emissions-rate-reports` **[S, BPA 2025]** — [BPA policy](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf)

### Inferences
- **OASIS is the EPTR analogue for prices, but the shape differs.** EPTR is one REST path per dataset with a login. OASIS is one query endpoint, a `queryname` plus a pinned `version`, returning a ZIP, with no login. An `eptr2`-style wrapper would map a friendly key to `(path, queryname or groupid, version, market_run_id, price column)`.
- **"Public" in California stops at aggregates.** The named-unit data that EPTR publishes the day before (KGÜP, EAK) appears here, if at all, one day after for outages and 90 days after for bids.
- **The HTML reports are a real maintenance cost.** URL patterns changed several times, and a `-corrected` variant can silently replace a file.

### Gaps
- OASIS's official catalogue, history depth per report, and retention.
- Terms of use and redistribution rights for OASIS and Today's Outlook. For Tideseed this is the most important unanswered legal point.
- CMRI and DMM, as above.
- **Unverified recollection, check from a US network:** OASIS keeps a rolling online window of about 39 months, with older data by request. The usual name for the older daily renewables file is "Daily Renewables Watch". Neither is sourced here.

## How do the markets create the data: runs, timing, IDs, preliminary and final values, corrections, resettlement and versions?

### Takeaway
Each price series belongs to one market run, and the same run has different names in different reports, so run codes must be mapped per report. Values are not labelled preliminary and final the way K.PTF and PTF are: results publish once, may be corrected later through a separate report, and settlement is redone over many statements. Report versions are per-report numbers in the URL.

### Cited Findings

**Which run creates what** **[S, gridstatus]** — [caiso_constants.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso_constants.py), [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py)

| Run | Run code in reports | Interval | Main datasets | Turkish analogue |
|---|---|---|---|---|
| Day-ahead (IFM) | `DAM` | Hourly | `PRC_LMP`, `PRC_AS`, `ENE_SLRS`, `DAM_CAP_PRC_GRP` | GÖP, but with unit commitment by the operator |
| Residual Unit Commitment | `RUC` | Hourly | `ENE_SLRS`, `RUC_ENE_SCH_BY_TIE_GRP` | None. Nearest is TEİAŞ's pre-delivery reserve instructions |
| Hour-ahead process | `HASP` | 15 min | `PRC_HASP_LMP`, `SLD_REN_FCST`, `AS_REQ` | No direct equivalent |
| Fifteen-minute market (FMM) | `RTPD`, sometimes `RTM` with `execution_type=RTPD` | 15 min | `PRC_RTPD_LMP`, `PRC_INTVL_AS`, `ENE_EIM_TRANSFER_TIE` | GİP in role, but centrally cleared |
| Real-time dispatch (RTD) | `RTM` for `PRC_INTVL_LMP`, `RTD` for `PRC_SPTIE_LMP` and transfers | 5 min | `PRC_INTVL_LMP`, `ENE_EIM_TRANSFER_TIE` | DGP and SMF, by location |
| Actuals | `ACTUAL` | Varies | `SLD_FCST`, `SLD_REN_FCST` | `rt-cons`, `rt-gen` |

"Residual Unit Commitment" is the EDAM term, and Markets+ calls its version "Reliability Unit Commitment" **[S, BPA 2025]** — [BPA policy](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf)

**When things post, Pacific Time**

| Time | Item | Tag |
|---|---|---|
| 06:00 to 10:00, every 30 min | EDAM wind and solar forecast by BAA | [S, gridstatus], quoting the OASIS Publications Schedule |
| 07:00 | DA wind and solar forecast | [S, gridstatus] |
| 09:10 | All daily load forecasts (`DAM`, `2DA`, `7DA`) | [S, gridstatus], same schedule |
| 10:00 | Previous day's renewables and curtailment report | [S, gridstatus] |
| About 13:00 D-1 | DA results. A gridstatus comment says "after 13:00 PT". Several days in May 2026 missed the 1 pm target, with run times from about 100 minutes to over five hours | [S, gridstatus]; [S, press] — [REglobal, 2026-08-03](https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/) |
| Next day | Curtailed and non-operational generator report | [S, gridstatus] |

gridstatus stamps real-time forecasts with fixed offsets before interval start: HASP 90 minutes, RTPD 22.5, RTD 2.5 **[S, gridstatus]** — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py). Those are modelled labels, not values in the data. The location of the schedule is OASIS: Atlas Reference, Publications, OASIS Publications Schedule **[S, gridstatus]** — same.

**Inside the hour, as described by BPA in 2018** **[S, BPA 2018]** — [EIM 101](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf):
- Hourly base schedules go in at T-75, T-55 and T-40. Participants' deadline is 55 minutes before the hour, and the EIM Entity's is 40.
- The slide marks FMM runs at T-37.5 and T-22.5 and RTD ramp points at T-7.5 and T-2.5. That layout is from a chart, so read it as indicative.
- Each FMM publishes 4 to 7 advisory intervals, and each RTD 9 to 13.
- If the market fails, the fallbacks include suspending RTD, invoking real-time contingency dispatch and freezing transfers at the last RTD advisory solution.

**How IDs are built**
- **Trading hubs:** `TH_NP15_GEN-APND`, `TH_SP15_GEN-APND`, `TH_ZP26_GEN-APND` **[S, gridstatus]** — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py)
- **Classification rule used by gridstatus:** suffix `-APND` means aggregated node, prefix `DLAP_` means default load aggregation point, anything else is a node **[S, gridstatus]** — same.
- **BPA's published node file** gives real examples **[P for BPA's nodes]** — [BPA EIM Pricing Nodes](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/BPA-EIM-Pricing-Nodes.zip):

| Type | ISO or resource ID | Name | PNode ID |
|---|---|---|---|
| Generation | `CGS_5_ASHE_G01` | Columbia Generating Station | `ASHE_5_G01GNODE` |
| Generation | `ARW_2_RTLSNKRD_Z1` | Arlington Wind | `RTLSNKRD_2_Z1GNODE` |
| Generation, aggregated | `ALF_1_ALBENI_F_PLANT` | Albeni Falls | `ALF_1_ALBENI_F_PLANT-APND` |
| Load | `ELAP_BPAT_LOAD` | BPA EIM load | `ELAP_BPAT-APND` |
| Interchange | `AVRN_BPAT.AVRN_E_F_GHOST` | Tie | `BPAE_BPAT.AVRN_DGAP_AVRN-APND` |

- **The join key is not the resource ID.** A resource ID and its PNode can differ completely, as `ARW_2_RTLSNKRD_Z1` and `RTLSNKRD_2_Z1GNODE` show. Turkish `uevcb_id` has no such split.
- **IDs change.** BPA's own file carries a change log, including "Changed KVW_2_KITASVLY_Z1 resource id Pnode mapping to KITASVLY_5_Z1GNODE", within days of first issue **[P]** — same.
- **Map reference:** `ATL_PNODE_MAP` returns `APNODE_ID` to `PNODE_ID` **[S, gridstatus]** — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py). Weights are not in the fields gridstatus reads.
- **Hubs and Pnodes in Markets+** **[P]** — [Protocols v1.0](https://www.spp.org/Documents/73199/MarketsPlus%20Protocols%20-%20Combined%20-%20MPEC%20Approved%20as%20of%2020250131.pdf): a new Trading Hub is posted at least 45 calendar days before it takes effect, a modification or termination within 30 calendar days after the need is determined, and replacing a terminated Pnode does not count as a modification.
- **Other location keys:** `TAC_AREA_NAME`, `TAC_ZONE_NAME`, `ANC_REGION` (`AS_CAISO`, `AS_CAISO_EXP`, `AS_NP26`, `AS_NP26_EXP`, `AS_SP26`, `AS_SP26_EXP`), `FUEL_REGION_ID`, `BAA_GRP_ID`, `TIE_NAME` **[S, gridstatus]** — same.

**Preliminary and final**
- There is no published K.PTF-style interim price that I could find. Results publish, and corrections follow separately.
- Each real-time run publishes advisory intervals beyond its binding one, so a stored FMM or RTD forward value is not a final price **[S, BPA 2018]** — [EIM 101](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf)
- Forecast vintages are mostly not in the data. gridstatus has to derive `Publish Time` from fixed offsets for most forecasts. The exceptions are `REPORT_DATE_GMT` on aggregated outages and `MessageHeader.TimeDate` in the EDAM XML, which is why that one report is fetched as XML **[S, gridstatus]** — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py)
- Row-level audit fields exist on at least the transfer report: `OASIS_REC_STAT`, `UPD_DATE`, `UPD_BY`, `GROUP` **[S, gridstatus]** — same.

**Price corrections**
- **Report:** `PRC_CORR_GRP`, version 1, one trade date per request. Columns: `TRADE_DATE`, `HOUR_ENDING`, `INTERVAL`, `MARKET`, `AFFECTED_AREA`, `CORRECTION_METHOD`, `CORRECTION_COUNT`, `ENERGY_TYPECODE`, `CORRECTION_REASON`, `REPORT_GENERATED`. Markets include `DAM`, `RTD`, `RTPD`. Placeholder rows read "No records found for report." **[S, gridstatus]** — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py)
- **Lag:** "A correction is typically generated several days to two weeks after the trade date, so `Report Generated` is the column to use" **[S, gridstatus]** — same.
- **Windows:** until the end of the third business day after the trading day for day-ahead prices, and of the fifth for real-time prices **[P]** — [tariff 35.2, p. 2](https://www.caiso.com/documents/section-35-market-validation-and-price-correction-as-of-may-1-2026.pdf). New entrants stretch this to 10 business days: day-ahead for at most 180 days after an EDAM entity's first trading day ([33.35, p. 96](https://www.caiso.com/documents/section-33-extended-day-ahead-market-as-of-sep-11-2026.pdf)), real-time for at most 90 days after an EIM entity's first day ([29.35, p. 96](https://www.caiso.com/documents/section-29-energy-imbalance-market-as-of-sep-11-2026.pdf)) **[P]**. PacifiCorp's 180 days ended on 2026-10-28 at the latest; Portland General Electric's end on 2027-03-30 at the latest. The tariff does not say whether the longer window covers every area. Later changes need a FERC order, or a processing error logged inside the window: 20 business days, or 30 if an EDAM or EIM area was separated from the market ([35.3, pp. 2-4](https://www.caiso.com/documents/section-35-market-validation-and-price-correction-as-of-may-1-2026.pdf)) **[P]**. Read 2026-12-28; corrected from a [press report](https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/) that gave 180 days for both markets.
- **Causes reported in the first month:** incorrect shadow prices, intertie transfer capability constraint errors, GHG pricing defects, and OASIS reporting errors **[S, press]** — same.
- **Malformed output:** a correction with several reasons puts an unquoted newline in the CSV. That broke parsing of trade date 2026-10-13 from 2026-10-23 until fixed **[S, gridstatus]** — [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md)

**Settlement statements and resettlement.** Turkish analogue: the monthly settlement plus GDDK, which reaches back 12 billing periods.

| Source and date | Schedule |
|---|---|
| CAISO tariff, 2026-07-22 (in force) | T+9B and T+70B always. T+11M, T+21M and T+24M (234, 446 and 512 business days) if necessary. Invoices every Wednesday, due four business days later **[P]** — [Section 11, 11.29.7.1, p. 169; 11.29.10, pp. 189-190](https://www.caiso.com/documents/section-11-california-iso-settlements-and-billing-as-of-jul-22-2026.pdf) |
| BPA 2018 on CAISO, calendar of trading days 2018 to 2020 only | "at least 3, and up to 7, versions": T+3B, T+12B, T+55B, T+9M, T+18M, T+33M, T+36M. A slide note reads "Meter Data Due!" beside T+48B; the layout is ambiguous **[S, BPA 2018]** — [EIM 101](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf) |
| BPA 2022 on CAISO | Meter data due at T+7B for the initial statement, first recalculation at T+70B **[S, BPA 2022]** — [March 2022 workshop](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220331-eim-workshop.pdf) |
| BPA 2025 on EDAM | "settlement period of 24-months with five settlement statements" **[S, BPA 2025]** — [BPA policy](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf) |
| Markets+ Protocols v1.0 | S7, S53, S120 Calendar Days. Resettlements (`R200` means 200 days after) only for software or data error, a granted dispute, or a court or FERC order, up to 330 days, inside a 365-day tariff limit **[P]** — [Protocols](https://www.spp.org/Documents/73199/MarketsPlus%20Protocols%20-%20Combined%20-%20MPEC%20Approved%20as%20of%2020250131.pdf) |

- **Null meter substitution:** when no meter data arrives at T+7B, "it is standard practice for CAISO to substitute the null values with the Total Expected Energy". This gives limited or no uninstructed imbalance on the initial statement, trued up at T+70B **[S, BPA 2022]** — [March 2022 workshop](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220331-eim-workshop.pdf). The tariff puts this fill in the T+9B statement: total expected energy for generation, scheduled demand for load, raised by 15% when actual system demand is more than 15% above schedule **[P]** — [11.29.7.1.1, pp. 169-170](https://www.caiso.com/documents/section-11-california-iso-settlements-and-billing-as-of-jul-22-2026.pdf)
- **Cadence for a participant:** statements daily, invoices weekly from CAISO to BPA, then BPA's own monthly bill **[S, BPA 2022]** — [May 2022 workshop](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220526-eim-workshop.pdf)
- **Markets+ price correction:** if notice comes later than 23:59 five calendar days after the operating day, FERC approval is needed first. Corrected DA results keep the original unit commitment and are provided "in the same manner as the original" in a downloadable file **[P]** — [Protocols](https://www.spp.org/Documents/73199/MarketsPlus%20Protocols%20-%20Combined%20-%20MPEC%20Approved%20as%20of%2020250131.pdf)

**Report versions.** `version` is a number in the URL and differs by report: 12 for `PRC_LMP` and `PRC_AS`, 3 for `PRC_INTVL_LMP`, `PRC_RTPD_LMP`, `PRC_HASP_LMP` and public bids, 5 for `PRC_SPTIE_LMP`, 4 for `ENE_EIM_TRANSFER_TIE`, 11 for `ENE_EBTMP_PERF_DATA`, 1 for many others **[S, gridstatus]** — [caiso_constants.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso_constants.py). The EDAM XML names its schema version in its namespace, `EDAMWindAndSolarForecast_v1.xsd` **[S, gridstatus]** — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py)

### Inferences
- **The price file you download today may not be the price first published.** Unless it is shown otherwise, assume a corrected value overwrites in place. A backtest should store its own first-seen copy and join `PRC_CORR_GRP` by trade date.
- **Store the download time.** Vintage is mostly not in the data, unlike the `kgup-v1` and `kgup` pair in eptr2, so a true as-of backtest needs your own capture.
- **The 180-day window may already have lapsed.** If it started at go-live on 2026-05-01, it would run to about 2026-10-28. That date is my arithmetic, and the start date is unconfirmed.
- **Three-tier settlement looks more like GDDK than like Turkish monthly settlement.** It reruns every day for up to two years, where Turkey reruns months.

### Gaps
- Whether corrected prices overwrite values in `PRC_LMP`, and whether old values remain retrievable.
- Answered 2026-12-28: CAISO's settlement calendar is in tariff [Section 11, 11.29.7.1, p. 169](https://www.caiso.com/documents/section-11-california-iso-settlements-and-billing-as-of-jul-22-2026.pdf) **[P]**, first row of the table above.
- DA bid close time under EDAM. The 180-day window question is answered under "Price corrections" above.
- How often the network model changes PNode lists, and how retired nodes appear in history. I expect it to follow model releases, but I found no source.
- Answered 2026-12-28: HASP sets no settlement price **[P]** — [tariff 34.2.1, p. 8](https://www.caiso.com/documents/section-34-real-time-market-as-of-may-1-2026.pdf). An hourly intertie block accepted in HASP keeps its quantity and settles at the FMM price ([34.4, p. 12](https://www.caiso.com/documents/section-34-real-time-market-as-of-may-1-2026.pdf); [11.5, p. 32](https://www.caiso.com/documents/section-11-california-iso-settlements-and-billing-as-of-jul-22-2026.pdf)). The HASP schedule of a 15-minute bid is advisory, and the FMM replaces it ([34.2.2, p. 9](https://www.caiso.com/documents/section-34-real-time-market-as-of-may-1-2026.pdf)).

## What are the actual calculations, with a worked example each?

### Takeaway
Western money flows are simple at the core: position at the DA price, each later change at that run's price, and a final difference at the RTD price. Unlike Turkey there is no penalty margin built into the imbalance price, so the imbalance price is the LMP itself. The penalty-like items sit in separate charge codes. BPA publishes the formulas with charge-code numbers, which makes this the best verified layer in this note.

### Cited Findings

Conventions. "Illustrative" means my inputs with a sourced rule. Settlement signs differ by document, so each case says which is in use.

#### 1. LMP and its components (Turkish analogue: PTF, but by location)
- "LMPs are composed of the following pricing components: energy, losses, and congestion" **[S, BPA 2025]** — [BPA policy](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf)
- OASIS reports them in the `LMP_TYPE` column as `LMP`, `MCE`, `MCC`, `MCL`, `MGHG` **[S, gridstatus]** — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py)
- So: **LMP = MCE + MCC + MCL + MGHG.** I could not test this sum on data, because no OASIS row was reachable and gridstatus's example notebooks hold no decomposed sample.
- Worked example, illustrative. MCE 30.00, MCC +4.50, MCL +0.80, MGHG +2.28 gives an LMP of 37.58 $/MWh.
- In May 2026 the CAISO DA GHG component averaged about $2.28/MWh, with $0.14 in the midday block and 96% of those hours at exactly $0 **[S, press]** — [Utility Dive op-ed, 2026-06-25](https://www.utilitydive.com/news/caiso-edam-day-ahead-pacificorp-analysis/823240/)
- On EDAM launch day the GHG component was zero in all hours at PacifiCorp hubs **[S, press]** — [Noreva, 2026-05-04](https://noreva.ai/edam-launch-day-briefing/)

#### 2. Aggregated prices: hubs and load points (Turkish analogue: none, one national price)
- An APNode is "an aggregation of two or more PNodes using weighting factors" **[S, BPA 2026, on Markets+]** — [readiness workshop](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/20260312-dam-readiness-workshop-presentation.pdf)
- For Markets+: LMP_Hub = Σ(W_k × LMP_k), and the same weights apply to MCC and to the loss component, with fixed weights **[P]** — [Protocols, 4.5.5.1](https://www.spp.org/Documents/73199/MarketsPlus%20Protocols%20-%20Combined%20-%20MPEC%20Approved%20as%20of%2020250131.pdf)
- Worked example, illustrative. Nodes at 40, 38 and 25 with weights 0.5, 0.3 and 0.2 give 20.0 + 11.4 + 5.0 = **36.40 $/MWh**.

#### 3. WEIM generator: FMM, RTD and uninstructed imbalance (Turkish analogue: GİP position plus DGP plus imbalance)
Base schedules themselves are not settled. "Imbalance" means every change from them. Three charge codes hold about 70 to 80% of EIM settlement dollars **[S, BPA 2018]** — [EIM 101](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf):

| Charge code | Name | Quantity | Price |
|---|---|---|---|
| CC 64600 | FMM Instructed Imbalance Energy (IIE) | FMM schedule − base schedule | FMM LMP, MWh = MW / 4 |
| CC 64700 | RTD Instructed Imbalance Energy | RTD dispatch − FMM schedule | RTD LMP, MWh = MW / 12 |
| CC 64750 | RTD Uninstructed Imbalance Energy (UIE) | Meter − expected energy | RTD LMP, MWh = MW / 12 |

CAISO published new charge codes and renumbered some existing ones when EDAM started on 2026-05-01, so the CAISO codes in this note are the numbers in BPA's 2018 and 2022 documents, and I have not read the new list **[S, BPA 2026]** — [BP-26E Record of Decision, 2026-11-10, PDF p. 13](https://www.bpa.gov/-/media/Aep/rates-tariff/bp-26e/bp-26e-a-01-bp-26e-rod.pdf), read 2026-12-28.

BPA's customer file states the same in formula form, with column letters **[S, BPA 2022]** — [generator example workbook](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/xxxxx-cust-name-gr-gen-resource-imbalance-cc64750-64600-64700-20220513-0611-td20220106-recalc70.xlsx). The data rows in that public example are blank, so only the formulas could be read:
- `Uninstructed Imbalance Quantity = Meter − RT Expected Energy − FMM Expected Energy − Standard Ramping Energy − Base Schedule`
- `RTD UIE Amount = IF J=1 THEN 0 ELSE −1 × (Qty × RTD LMP)`
- `FMM IIE Amount = IF H=1 THEN 0 ELSE −1 × (FMM Expected Energy × FMM LMP)`
- `RTD IIE Amount = IF J=1 THEN 0 ELSE −1 × (RT Expected Energy × RTD LMP)`
- Flags H and J are set for the Oversupply Management Protocol, or for contingency reserve delivery during negative prices. Sign in this file: **negative means a payment to the customer.**

Worked example from BPA's 2018 deck, recomputed by me **[S, BPA 2018; L for the arithmetic]** — [EIM 101](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf). Base schedule 350 MW, FMM schedule 385 MW at $22.50. Here positive means a credit to the resource:

| Interval | RTD dispatch | LMP | Meter | Line | Calculation | $ |
|---|---:|---:|---:|---|---|---:|
| FMM :15 to :30 | 385 | 22.50 | | FMM IIE | +35 × 22.50 / 4 | +196.875 |
| RTD :15 to :20 | 400 | 23.50 | 405 | RTD IIE | +15 × 23.50 / 12 | +29.375 |
| RTD :20 to :25 | 355 | 20.75 | 360 | RTD IIE | −30 × 20.75 / 12 | −51.875 |
| RTD :25 to :30 | 320 | 17.50 | 310 | RTD IIE | −65 × 17.50 / 12 | −94.792 |
| RTD :15 to :20 | | | | UIE | +5 × 23.50 / 12 | +9.792 |
| RTD :20 to :25 | | | | UIE | +5 × 20.75 / 12 | +8.646 |
| RTD :25 to :30 | | | | UIE | −10 × 17.50 / 12 | −14.583 |
| **Total** | | | | | | **+83.44** |

BPA's slide shows $83.45 because it adds rounded terms. Metered energy was 89.58 MWh against 87.50 MWh of base schedule, so +2.08 MWh earned $83.44, about $40/MWh. That is above every LMP in the interval, because the unit sold 35 MW at $22.50 in the FMM and bought most of it back at $17.50 to $20.75 in RTD.

#### 4. WEIM load (Turkish analogue: imbalance on a retailer's position)
- `Imbalance Quantity = (Meter − Base Schedule) × −1` and `Customer UIE Allocation = (Quantity × Price) × −1`, with price `HourlyRTMLAPPrice` **[S, BPA 2022]** — [load example workbook](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/xxxxx-cust-name-load-uiecc-64750-20220429-0755-td20211228-recalc70.xlsx)
- Load settles hourly at the LAP price, and non-participating generation settles at its pNode **[S, BPA 2018]** — [EIM 101](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf)
- Worked example, illustrative. Base 100, meter 103, LAP $40: quantity −3, amount (−3 × 40) × −1 = **+$120**, a charge.

#### 5. Interchange
"The difference between e-Tag, typically at T-57, and any subsequent tag changes before/during hour are settled as instructed imbalance energy" **[S, BPA 2018]** — [EIM 101](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf). Worked example, illustrative: a tag changed by 20 MW for a full hour, at an average price of $30, is 20 MWh × 30 = $600 of instructed imbalance. BPA's intertie example workbook carries CC 64600 and 64700, so the applicable price depends on when the tag changed.

#### 6. Day-ahead two-settlement (Turkish analogue: GÖP plus imbalance, without the margin)
- "the award from the day-ahead solution is settled at the day-ahead LMP and is used as the financial reference point for settlement of energy in the real-time solution" **[S, BPA 2025]** — [BPA policy](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf)
- Resource: `DA Award × DA LMP + (RT Output − DA Award) × RT LMP`. Load: `−1 × (DA Cleared × DA LMP + (RT Consumption − DA Cleared) × RT LMP)` **[S, BPA 2025]** — same. BPA gives this for Markets+ and calls it simplified.
- Worked example, illustrative. Award 100 MWh at $30, output 90 MWh, RT LMP $50: 3,000 + (−10 × 50) = **$2,500**.
- **Sign trap:** BPA's simplified equation shows generator revenue as positive. The Markets+ Protocols use the opposite: "negative signs to reflect payments to Market Participants and positive signs to reflect charges" **[P]** — [Protocols, 4.5.1](https://www.spp.org/Documents/73199/MarketsPlus%20Protocols%20-%20Combined%20-%20MPEC%20Approved%20as%20of%2020250131.pdf)

The Turkish comparison, same numbers in TL: PTF 3,000, SMF 3,400, short by 10 MWh. Eq. (17) in the baseline charges 3,400 × 1.06 = 3,604 TL/MWh, while the Western rule charges the RT price itself. Turkey adds k and l, and then KÜPST past tolerance.

#### 7. Congestion rent, and EDAM's split (Turkish analogue: `congestion-cost`, but that is a cost of redispatch)
- BPA's example: a generator clears at $25, the load behind the constraint pays $35, and "the market operator will have received more money than it distributed" **[S, BPA 2025]** — [BPA policy](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf)
- "neither Markets+ nor EDAM will rely on these financial instruments", meaning Congestion Revenue Rights **[S, BPA 2025]** — same.
- EDAM has two categories. **Congestion revenue** goes to the BA where the binding constraint is modelled. **Transfer revenue** arises when the net EDAM transfer limit binds, and "is allocated equally between the two BAs, unless there is an alternative commercial arrangement". Each EDAM BA then sub-allocates under its own OATT **[S, BPA 2025]** — same.
- Worked example, illustrative, with BPA's prices. 100 MW across a binding transfer limit for one hour: 100 × (35 − 25) = $1,000 of rent, so **$500 to each BA** by default.
- Real figure: for May and June 2026 "the CAISO BAA transferred $2.67 million in congestion revenues to PacifiCorp", about 45% of the $5.96 million attributed to CAISO **[S, press, quoting the Six Cities]** — [Utility Dive, 2026-08-18](https://www.utilitydive.com/news/caiso-load-balancing-edam-cpuc-staff-powerex/828142/)

#### 8. Imbalance Reserve and Reliability Capacity (no Turkish analogue)
New DA products that went live with EDAM **[S, press]** — [Utility Dive op-ed](https://www.utilitydive.com/news/caiso-edam-day-ahead-pacificorp-analysis/823240/). Prices are nodal: Reliability Capacity (RCU, RCD) has Capacity, Congestion and Loss components, and Imbalance Reserves (IRU, IRD) have only Capacity and Congestion. So `MCP_RC = Capacity + Congestion + Loss` and `MCP_IR = Capacity + Congestion` **[S, gridstatus]** — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py). Columns: `MARGINAL_CLEARING_PRICE`, `CAPACITY_PRICE`, `CONGESTION_PRICE`, `LOSS_PRICE`. Worked example, illustrative: RCU capacity 3.00, congestion 0.50, loss 0.10 gives 3.60 $/MW. The unit is not confirmed by the sources I read.

#### 9. Resource sufficiency tests (Turkish analogue: none as a market gate)
Run per BAA after T-75, T-55 and T-40 **[S, BPA 2018, rules may have changed]** — [EIM 101](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf):
- **Balancing test:** base schedules plus interchange against the hourly demand forecast. Within 1% passes if the entity uses the ISO forecast, and the over- and under-scheduling penalty applies above a 5% delta. With its own forecast the test always "succeeds", but that penalty always applies.
- **Bid capacity test:** the INC and DEC bid range on top of base schedules against the forecast plus historical intertie deviations. Failing it automatically fails the flexible ramp test.
- **Flexible ramping sufficiency test:** checks 15, 30, 45 and 60 minute ramps from T-7.5 in each direction.
- **Feasibility test.**
- Result: "Limited EIM transfers in direction of failure".

Worked example, illustrative. Forecast 10,000 MW, schedules 9,880 MW: 1.2% off, which fails at the 1% band.

In EDAM, the RSE limits transfers for entities that fail in real time, unless they accept Assistance Energy Transfers with a penalty charge **[S, BPA 2025]** — [BPA policy](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf). On 2026-05-04 all EDAM areas passed 100% of the evaluation **[S, press]** — [Utility Dive, May 2026](https://www.utilitydive.com/news/edam-is-solid-and-stable-so-far-says-caiso/819579/)

#### 10. The closest things to KÜPST
None is a public series. All are charges on deviation:
- **CC 6045, Over/Under Scheduling Charge:** "You will get this if BPA fails the Balancing Test and you contributed to the failure", always a charge **[S, BPA 2022]** — [May 2022 workshop](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220526-eim-workshop.pdf)
- **CC 6046, Over/Under Scheduling Allocation:** a credit if the BA did not fail and the customer's "daily average absolute Uninstructed Imbalance Energy is less than 5% or 2MW (whichever is greater)" **[S, BPA 2022]** — same. This is the nearest thing to KÜPST's tolerance m, but it pays a reward rather than charging a penalty.
- **Persistent Deviation (BPA charge code 20, for dispatchable resources and load) and Intentional Deviation (BPA charge code 15, VERs only):** penalties BPA itself bills on its EIM bill, "no longer ... on the Transmission bill", so they are not CAISO charges **[P]** — [overview of data files](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/overview-detailed-data-files-examples.pdf), [May 2022 workshop](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220526-eim-workshop.pdf)
- Worked example of the 6046 test, illustrative. A customer with 100 MW of load and 4 MW of daily average absolute UIE: the limit is max(5% × 100, 2) = 5 MW, so it qualifies. I read the base of the 5% as the customer's scheduled or metered quantity, which the slide does not state.

#### 11. Neutrality, uplift and offer limits
- BPA's "Other EIM Charges" file covers "four neutrality charge codes" **[S, BPA 2022]** — [overview](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/overview-detailed-data-files-examples.pdf). Turkish analogue: Sıfır Bakiye (`zero-balance`).
- Bid cost recovery is uplift, named as such **[S, BPA 2025]** — [BPA policy](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf). Turkish analogue: Fark Tutarı (`dam-diff`). I found no formula.
- BPA refers to "the WECC soft-offer cap of $1,000 per megawatt-hour" **[S, BPA 2025]** — same.
- Markets+ offer limits: soft cap $1,000/MWh, hard cap $2,000/MWh, virtual and interchange caps $2,000/MWh, floor −$150/MWh, Flexibility Reserve Products cap $1,000/MWh **[P]** — [Protocols, 11.2.5](https://www.spp.org/Documents/73199/MarketsPlus%20Protocols%20-%20Combined%20-%20MPEC%20Approved%20as%20of%2020250131.pdf)
- Fast-start pricing: Markets+ includes it, and CAISO did not have it as of May 2025 **[S, BPA 2025]** — [BPA policy](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf)

#### 12. Derived values from live public data **[L]**
- **EIA-930 balance:** `Net Generation − Total Interchange = Demand`. First BPAT row of the file: 12,911 − 6,435 = 6,476. Positive interchange means net export.
- **BPA implied net interchange:** (VER + Hydro + Fossil/Biomass + Nuclear) − Load. At 10:15 PST on 2026-11-01: (638 + 4,938 + 1,189 + 1,152) − 7,699 = **+218 MW**. Over the 7-day file the mean was +373 MW, ranging from −1,086 to +2,174.
- **Net demand, CISO, October 2026 monthly means.** Using forecast load because reported Demand is distorted (see the non-market West section). HE12: 23,624 − 15,953 solar − 1,808 wind = **5,863 MW**. HE19: 32,317 − 160 − 2,019 = **30,138 MW**. That is 24,275 MW of swing on monthly means. Turkish analogue: `load-plan` minus `rt-gen` wind and solar.
- **Hub index:** EIA publishes a "weighted-average price" from ICE trades. Mid C Peak for delivery 2026-10-28: 25,200 MWh, high 60, low 52, weighted average 55.20, so notional $1,391,040. Turkish analogue: AOF, Σ(p × q) / Σq.
- **Forecast error:** eptr2's `calculate_wmape`, Σ|F − A| / ΣA, on EIA-930 October data: BPAT 1.33%, PACE 8.57%, NEVP 9.47%, AZPS 11.04%. CISO's 8.17% is not meaningful, for the same reason. BPAT's figure is low enough that the vintage of its forecast column needs checking.

### Inferences
- **Build the cost layer from BPA's formulas.** eptr2's moat is regulation-aware cost math. BPA's workbook headers give the Western equivalent directly, with charge-code numbers and exemption flags. A `calculate_eim_imbalance` would be a small function, with far fewer dated parameters than Turkish KÜPST.
- **The imbalance premium in the West is a spread, not a parameter.** In Turkey, k and l set a built-in wedge. In the West the cost of being wrong is the DA-to-RT spread, which can be either sign. Forecast value is therefore a market statistic to measure, not a table to look up.
- **Following dispatch can pay well above LMP,** as example 3 shows, because instructed changes are paid at each run's price. A Turkish analyst would look for that margin in instructions (YAL, YAT) and find it paid differently.
- **Congestion is a revenue line here and a cost line there.** Turkish `congestion-cost` is redispatch cost charged through the system. In the West rent accrues to BAs under each one's tariff, so the same physical constraint produces very different data.

### Gaps
- I found no sourced formula for bid cost recovery, real-time imbalance offset, flexible ramp pricing, scarcity reserve demand curves, power balance penalty prices, GHG bid adders, or market power thresholds. All sit in CAISO's tariff and BPMs, which were unreachable.
- The LMP component identity is untested on real rows.
- The 2018 sufficiency thresholds and the 2022 charge descriptions may be out of date. CAISO's RSE was reworked after 2022, per the titles BPA cites.
- **Unverified recollection:** CAISO's energy bid range is about −$150 to $1,000/MWh with a higher hard cap under FERC Order 831. A sibling note sources Order 831 itself — `../wholesale-design.md`, line 56 — but not CAISO's implementation.

## How are WEIM and EDAM data published, and what is the status of EDAM and Markets+ as of November 2026?

### Takeaway
EDAM is live with PacifiCorp since 2026-05-01 and Portland General Electric since 2026-10-01. Its data arrives through CAISO's OASIS, in new groups rather than a separate site. Markets+ is not live: Wave 1 is due 2027-10-01, no market data exists yet, and BPA's place in it is under review, with a draft decision expected in early December 2026. SPP's WEIS is gone since 2026-04-01.

### Cited Findings

**Status on 2026-11-01**

| Item | Status | Tag and source |
|---|---|---|
| WEIM | Live since 2014, 21 BAA participants as of May 2025. BPA joined 2022-05-03. EDAM participants must also be in WEIM, and CAISO says it will support WEIM "indefinitely" | [S, BPA 2025] [policy](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf); [P] [BPA EIM page](https://www.bpa.gov/learn-and-participate/projects/energy-imbalance-market); [P] [CAISO letter, 2024-12-23](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2024/241223-caiso-comments-ltr-to-bpa-re-bpa-dam-evaluation-pocess.pdf) |
| EDAM launch | 2026-05-01 with PacifiCorp (PACW and PACE) as first outside participant. DAME products went live the same day | [S, press] [Utility Dive](https://www.utilitydive.com/news/edam-is-solid-and-stable-so-far-says-caiso/819579/), [REglobal](https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/), [op-ed](https://www.utilitydive.com/news/caiso-edam-day-ahead-pacificorp-analysis/823240/) |
| PGE | Joined 2026-10-01. "went down without any hiccups" per PGE. This closes a gap in `../regional-markets.md` | [S, press] [RTO Insider, 2026-10-01](https://www.rtoinsider.com/147173-pge-edam-entry-smooth-huge-opportunities) |
| EDAM queue | 2027: BANC, LADWP, PNM, TID. 2028: IID, NV Energy, PowerWatch. Idaho Power stated intent, no signed agreement. Nevada PUC approved NV Energy's plan for fall 2028 | [S, press] [REglobal](https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/), [Utility Dive, April 2026](https://www.utilitydive.com/news/nevada-puc-nv-energy-caiso-edam-day-ahead-market/816690/) |
| Six-month review | PacifiCorp says it works well, "many operational kinks now resolved". On 2026-09-30 the market was still "grappl[ing] with new issues, many related to software", and that piece is tagged "EDAM settlement errors" | [S, press] [RTO Insider, 2026-10-22](https://www.rtoinsider.com/148953-edam-market-is-working-pacificorp-pge/), [2026-09-30](https://www.rtoinsider.com/146932-pge-hours-away-edam-entry-caiso-addresses-kinks) |
| Markets+ | Phase Two, Implementation. October 2027 go-live. Tariff approved by FERC in January 2025, Phase Two financing secured 2025-06-30 | [P] [SPP Markets+](https://www.spp.org/western-services/marketsplus/); [S, press] [REglobal](https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/) |
| Markets+ Wave 1 | 2027-10-01, "currently with five participating balancing authorities": APS, SRP, TEP, Powerex, Xcel Colorado | [P for BPA's account, 2026-03-16] [BPA letter](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/bpa-proposed-decision-to-join-Markets-plus-letter-031626.pdf) |
| Markets+ Wave 2 | 2028-10-01: Chelan PUD, Grant PUD, PSE, Tacoma Power, and BPA proposed | [P] same |
| BPA decision | The March 2026 proposal was to join Wave 2, exit WEIM "on or around October 1, 2027", and move to SPP's Reliability Coordinator by 2028-04-01. New Administrator Travis Kavulla is reviewing it "with fresh eyes", and a draft decision comes "before the end of the year" to continue or pivot to EDAM | [P] same; [P] [BPA DAM page](https://www.bpa.gov/learn-and-participate/projects/day-ahead-market) |
| BPA timing | Draft in early December 2026, final record of decision February 2027 | [S, press] [RTO Insider, 2026-10-30](https://www.rtoinsider.com/150279-bpa-to-issue-draft-day-ahead-market-decision-in-early-december/) |
| WEIS | "The WEIS program has been discontinued as part of SPP's RTO expansion, effective April 1, 2026" | [P] [SPP WEIS](https://www.spp.org/western-services/weis/) |
| SPP RTO West | Live 2026-04-01 in seven states: AZ, CO, MT, NE, NM, UT, WY. Its data systems, balancing area `SWPW` and West hubs are covered in `02-ercot-spp.md`, not here | [P] [SPP RTO Expansion](https://www.spp.org/western-services/rto-expansion/) |
| Governance | ROWE incorporated January 2026 and is preparing to oversee EDAM and WEIM | [S, press] [Utility Dive, Sept 2026](https://www.utilitydive.com/news/bpa-bonneville-markets-plus-caiso-edam-kavulla/829789/); `../regional-markets.md`, line 114 |
| Seams | CAISO and SPP presented "Western Interconnect Loading Relief" at a fourth joint workshop | [S, press] [RTO Insider, 2026-10-27](https://www.rtoinsider.com/149919-new-seams-management-process-introduced-caiso-spp) |

**Card: WEIM data.** Turkish analogue: none, since there is no multi-area market.
- **Where:** CAISO OASIS and CAISO reports. No separate WEIM data site was reachable or evidenced.
- **Prices:** ordinary LMP reports, with WEIM nodes such as `ELAP_BPAT-APND` **[P for the node]** — [BPA nodes](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/BPA-EIM-Pricing-Nodes.zip). PPC used OASIS RTPD prices for PNW WEIM BAAs **[S, BPA-hosted]** — [PPC deck](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/20260922-ppc-markets-public.pdf)
- **Transfers:** `ENE_EIM_TRANSFER_TIE` v4, 5-minute (`RTD`) and 15-minute (`RTPD`). Fields: `TIE_NAME`, `FROM_BAA`, `TO_BAA`, `DIRECTION`, `VALUE`, `MARKET_TYPE` **[S, gridstatus]** — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py). gridstatus flips imports to negative and nets them, so `DIRECTION` matters.
- **Renewables:** WEIM-wide 5-minute solar and wind in the daily renewable report **[S, gridstatus]** — [caiso_constants.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso_constants.py)
- **Benefit reports and RSE results:** exist by reference only. I could not read them.
- **Settlement:** participating resources settle directly with CAISO, and the rest flows through the EIM Entity, which sub-allocates to customers **[S, BPA 2018]**. BPA posts the non-public detail weekly on its Customer Portal **[S, BPA 2022]** — [overview](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/overview-detailed-data-files-examples.pdf)
- **Other fields:** granularity, delay, access and clients are as for OASIS.

**Card: EDAM data.** Turkish analogue: GÖP extended across areas.
- **Where:** OASIS. The web path for the forecast is Energy, EDAM, Wind and Solar Forecast **[S, gridstatus]** — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py)
- **Datasets added in gridstatus v0.37.0, 2026-10-22:** EDAM wind and solar forecast, IR and RC prices, IR requirements and awards (DAM, 2DA, 3DA), aggregated generation outages, price corrections, 15-minute AS prices **[S, gridstatus]** — [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md)
- **EDAM forecast format:** `GroupZip?resultformat=5&version=1&groupid=EDAM_WND_SLR_FORECAST_GRP`, XML, fields `INTERVAL_START_GMT`, `INTERVAL_END_GMT`, `BAA_GRP_ID`, `SOLAR`, `WIND`, hourly by BAA **[S, gridstatus]** — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py)
- **GHG in DA prices:** gridstatus notes "CAISO day-ahead LMP now includes the GHG component, which was previously always 0" **[S, gridstatus]** — [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md). I cannot tell whether "always 0" describes OASIS or an earlier gridstatus gap. Check raw `MGHG` rows before reading any break in that series as a market change.
- **Reports:** CAISO's first "Western Energy Markets Observations" came out 2026-06-01, with monthly EDAM reports promised **[S, press]** — [REglobal](https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/)
- **Transparency complaints:** CPUC staff said "it is not clear why CAISO made a 592.50 MW load adjustment" on June 11 and questioned 3,590 MW on Aug. 4. Reviewers noted CAISO reports the benefit total and allocation, "but not the underlying counterfactual results or a dollar breakdown by benefit component" **[S, press]** — [Utility Dive, 2026-08-18](https://www.utilitydive.com/news/caiso-load-balancing-edam-cpuc-staff-powerex/828142/)

**Early EDAM numbers**
- May 2026 DA energy: PACE $8.62/MWh, PACW $18.97/MWh. 17% of PACE hours were negative, with a low of −$41.78. PACW was negative in 2% of hours **[S, press]** — [op-ed](https://www.utilitydive.com/news/caiso-edam-day-ahead-pacificorp-analysis/823240/)
- Launch day: PACE low −$2.63 (HE9), high $27.48 (HE19). SP15 low −$10.88 (HE10), high $30.45 (HE20). NP15 never negative **[S, press]** — [Noreva](https://noreva.ai/edam-launch-day-briefing/)
- VEA, inside CAISO but outside California's GHG rules, averaged about $10.70/MWh in May against $19.22 at PG&E's hub **[S, press]** — [op-ed](https://www.utilitydive.com/news/caiso-edam-day-ahead-pacificorp-analysis/823240/)
- May and June gross benefits were $11.38 million, of which $5.96 million went to the CAISO BAA **[S, press]** — [Utility Dive](https://www.utilitydive.com/news/caiso-load-balancing-edam-cpuc-staff-powerex/828142/)
- July to September: the monthly gap between WEIM and EDAM prices in PACW was about $1 to $2.50/MWh. From July 1 to Sept 20, Mid-C averaged $14.1/MWh over EDAM **[S, BPA-hosted, an advocacy deck]** — [PPC](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/20260922-ppc-markets-public.pdf)
- Modelling shown to BPA on 2026-09-22: Brattle's draft has BPA's net cost down $65 million in EDAM and up $83 million in Markets+, and E3 also favours EDAM for BPA. PPC disputes these using market prices **[S, BPA-hosted]** — [Brattle](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/20260922-draft-bpa-dam-benefits-panel.pdf), [E3](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/20260922-e3-bpa-da-market-discussion.pdf), [PPC](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/20260922-ppc-markets-public.pdf)

**Design differences that will show up in data**

| Feature | EDAM | Markets+ | Tag |
|---|---|---|---|
| Operator and platform | CAISO, existing platform | SPP, new build, with its own portal | [S, press] REglobal |
| Bid close, results | Target 13:00 PT, close not confirmed | Close "no later than 10:00 PPT", results "by 13:30 PPT" | [S, press]; [P] Protocols |
| RA link | No common RA metric. RSE, with penalty via Assistance Energy Transfers | Must-offer obligation tied to WRAP | [S, BPA 2025] |
| Mitigation | Dynamic competitive path assessment, then DEB | Conduct and impact tests | [S, BPA 2025] |
| Fast-start | Not included as of 2025 | Included | [S, BPA 2025] |
| Reserve product | Imbalance Reserve, Reliability Capacity | Flexibility Reserve Products (Short-Term and Mid-Term Flex). BPA says there is no product comparable to Imbalance Reserve | [S, BPA 2025]; [P] Protocols |
| Congestion | By BA, plus transfer revenue | Rent allocation with direct path for rights holders | [S, BPA 2025] |
| Settlement | 24 months, 5 statements, through BA sub-allocation in WEIM | 12 months, 3 statements, about 40 charge codes, direct | [S, BPA 2025] |
| GHG | Dispatch-based for carbon-pricing states | Also dispatch-based, with a Marginal GHG Price and a Public GHG Report | [S, BPA 2025]; [P] Protocols |

**Card: Markets+ data (future).**
- **Operator and URL:** SPP. `https://www.marketsplus.org/`; tariff at `https://sppviewer.etariff.biz/dashboard` **[P]** — [SPP Markets+](https://www.spp.org/western-services/marketsplus/)
- **Covers:** day-ahead and real-time (RTBM). Scope: Wave 1 and 2 BAs. Nothing is published yet, so history is zero.
- **Price granularity:** Pnode, Settlement Location, Trading Hub and Resource Hub. A Settlement Location is "a location of finest granularity for calculation of settlements" **[S, BPA 2026]** — [readiness workshop](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/20260312-dam-readiness-workshop-presentation.pdf)
- **Stated postings** **[P]** — [Protocols v1.0](https://www.spp.org/Documents/73199/MarketsPlus%20Protocols%20-%20Combined%20-%20MPEC%20Approved%20as%20of%2020250131.pdf):
  - DA LMPs and MCPs post after the dispatch solution, by 13:30 PPT.
  - Violation Relaxation Limit use is reported monthly within 15 days after month end.
  - Hub changes follow the 45-day and 30-day rules above.
  - A monthly, quarterly and annual Public GHG Report goes on the METra Portal.
  - Settlement data are on the Portal for participants.
- **Access, API, rate limits, licence:** unknown. These Protocols date from 1/1/2025 and were not checked against later revisions.

### Inferences
- **Do not build on WEIS or `WACM` and `WAUW`.** Any pipeline written from pre-2026 knowledge has dead keys. The EIA reference table already shows `WACM` and `WAUW` retired on 2026-04-01 and `SWPW` activated.
- **BPA's choice decides where the Northwest prices live.** Staying with Markets+ means a separate data system from 2028, with SPP's portal alongside OASIS. A BPA move to EDAM would keep most of the West in one place. The draft due in early December is the real planning date.
- **Early EDAM is a noisy dataset.** With corrections, new products and a software change cycle, treat May to at least October 2026 as a commissioning period in any model.
- **The Mid-C premium is the number to watch.** If $14/MWh over EDAM persists, the bilateral hub and the organized price are not interchangeable, so a Tideseed product should carry both.

### Gaps
- Primary confirmation of EDAM dates from CAISO, since `caiso.com` is unreachable.
- Whether a CAISO "EDAM" price hub or BAA LAP naming standard exists. Noreva uses PACE and PACW as hub names, and I could not confirm the OASIS IDs.
- WEIM and EDAM RSE results in OASIS, and the WEIM benefit report format.
- The text of BPA's 2026-09-03 letter to ROWE. The PDF is an image scan, so I relied on Utility Dive's account.
- How many Markets+ Wave 1 participants remain today. The last list I have is from March 2026.
- RTO Insider pages are paywalled, so only the opening lines were read.

## What is available for the non-market West: BPA, WECC, and bilateral hubs such as Mid-C and Palo Verde?

### Takeaway
There is no public hourly price at Mid-C or Palo Verde. The public record is one daily peak-block index from ICE, republished by EIA in biweekly batches, plus transaction-level sales in FERC's EQR filed quarterly. Physical data is good: BPA publishes 5-minute load and generation back to 2007, and EIA-930 covers every BA hourly. EIA-930 has a serious CISO trap: batteries are hidden in "Other", and Demand includes charging.

### Cited Findings

**Card: BPA Transmission Operations Information.** Turkish equivalent: `rt-gen`, `rt-cons`, `load-plan`, `iskk`-adjacent path data.
- **Operator and URL:** BPA. `https://transmission.bpa.gov/Business/Operations/` **[L]**
- **Scope:** the BPA balancing authority, including resources that are not BPA's, and excluding "loads served by transfer, scheduled out of region, or scheduled to customers with their own BAs such as Seattle and Tacoma" **[P]** — [baltwg.txt](https://transmission.bpa.gov/Business/Operations/Wind/baltwg.txt)
- **Price:** none. These are physical data.
- **Access and interface:** open, no key, plain files over HTTP **[L]**. Rate limits: none stated, none hit. Licence: no text found. As EIA puts it, "U.S. government publications are in the public domain" **[P]** — [EIA](https://www.eia.gov/about/copyrights_reuse.php)
- **Python clients:** none found. PyPI's `bpa` is an unrelated package **[L]**.

| File, under `/Business/Operations/` | Content | Live result |
|---|---|---|
| `Wind/baltwg.txt` | Load, VER, Hydro, Fossil/Biomass, Nuclear, 5-min, rolling 7 days | 200, about 90 KB, updated about every 5 min |
| `Wind/baltwg3.txt` | Same with one more SCADA point. BPA's page describes this view as adding Net Interchange | 200, 98,667 bytes |
| `Wind/twndbspt.txt` | `WindBaseSched`, `WindBasepoint`, `Wind`, `OvrsupplyMitigation`, 5-min, 7 days | 200, 74 KB |
| `Wind/OPITabularReports/WindGenTotalLoadYTD_2026.xlsx` | Load, wind and solar with forecasts, hydro, thermal, net interchange. "Data at 5-minute increments for years 2007-present" | 200, 9.09 MB, modified 2026-11-01 08:40 UTC. `.xls` before 2022 (2021 file 19.0 MB) |
| `Paths/icf_data_summary.csv` | Flowgate actuals and TTC in wide 15-min format | 200, 2.13 MB, 69 lines, modified 08:18 UTC |
| `Misc/AreaLoad_1year.xlsx` | BA load by hour, since start of last year | 200, 333 KB |
| `Misc/SpillFlag.XLSX` | Hourly spill flag, last two years, updated daily at 11:00 PT | 200, 259 KB |
| `Misc/eia/BPATdaily3052026.csv` | BPA's own EIA-930 submission, named by day of year | 200, 6.3 KB, 31 days listed (day 275 to 305) |
| `Outages/DIR/Sun.HTM` | Daily outage report, one file per weekday | 200, modified today |
| `Wind/Solar_and_Wind_Nameplate_LIST.pdf` | Plant list by nameplate | 200, updated 2026-07-10 |

All sizes and dates **[L]**, descriptions **[P]** — [Wind page](https://transmission.bpa.gov/Business/Operations/Wind/default.aspx), [Misc page](https://transmission.bpa.gov/Business/Operations/Misc/default.aspx). Total Transmission System Load is hourly from 2007, updated monthly, and is "not a typical 'end-use' load measure" **[P]** — [TTSL](https://www.bpa.gov/energy-and-services/transmission/ttsl)

**BPA traps, on the fall-back day itself, all [L]:**
- `baltwg.txt` had 2,028 rows rather than 2,016. Every row is labelled `PDT` or `PST`, and 12 wall-clock labels (01:00 to 01:55) repeat. Labels stay unique only if you keep the suffix.
- Future rows are pre-allocated and blank, through 23:55 PST.
- Fetched at 10:24:33 PST, the file was last modified at 10:21:19 PST and its last populated row was 10:15 PST, so about 9 minutes behind real time.
- Each file has a preamble (11 lines in `baltwg.txt`) before the column row, and it names SCADA point numbers.
- Yearly history changed layout: "New data format for 2022 and beyond implemented 08/17/22" **[P]** — [Wind page](https://transmission.bpa.gov/Business/Operations/Wind/default.aspx)
- `icf_data_summary.csv` documents its own rule: spring has no empty 02:00 columns, and fall has "columns for two 1:00 hour periods".
- Date in EIA files is day-of-year: `3052026` means day 305 of 2026, with `HR1` to `HR25` columns and a `UTC0` row of timestamps.
- BPA's page says historical wind forecasts are "no longer available" **[P]** — [Wind page](https://transmission.bpa.gov/Business/Operations/Wind/default.aspx)
- `twndbspt.txt` says: "When BPA is participating in the EIM, Basepoint is the sum of all 5-min dispatches from the EIM" **[P]**. This is one of the very few public aggregates of WEIM dispatch.

**Card: FERC OASIS sites run by OATI.** Turkish equivalent: `line-capacities`, `capacity-demand`, for transmission rights.
- **What:** each transmission provider's FERC-mandated reservation system **[P]** — [18 CFR Part 37](https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/xml/CFR-2025-title18-vol1-part37.xml)
- **BPA:** webSmartOASIS 5.0 went live on 2026-01-28, followed by notices for 5.01 to 5.04, the last dated 2026-09-21 in its URL **[P]** — [BPA notice](https://www.bpa.gov/energy-and-services/transmission/notices/20260121-websmartoasis-5-0-release-to-production)
- **Test:** `www.oasis.oati.com/woa/docs/BPAT/BPATdocs/` and `/PPW/` timed out **[L]**.
- **Unknown:** access rules, formats and history.

**Card: EIA-930 Hourly Grid Monitor.** Turkish equivalent: EPTR's generation and consumption, but as a national regulator's survey.
- **Operator and URL:** EIA. `https://www.eia.gov/electricity/gridmonitor/`. All Lower 48 BAs in NERC's registry **[S, PUDL metadata]** — [sources.py](https://github.com/catalyst-cooperative/pudl/blob/main/src/pudl/metadata/sources.py)
- **Scope:** 60 BAs appeared in the file I tested.
- **Granularity:** hourly, by BA, with no price.
- **Bulk files** **[L]**: `https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv` (32.4 MB, 65 columns, 178,437 rows), `..._SUBREGION_...` (18.9 MB), `..._INTERCHANGE_...` (69.0 MB). All three were last modified 2026-11-01 15:42:23 UTC.
- **Access:** bulk CSV with no key. API at `https://api.eia.gov/v2/electricity/rto/region-data/data/` needs a free key: 403 `API_KEY_MISSING` without one **[L]**.
- **API limits:** 5,000 rows per JSON response, "300 rows if we request XML format" from the documentation. Exceeding per-second or per-hour tolerances suspends the key for a brief cool-down. I found no numeric rate on that page **[P]** — [API documentation](https://www.eia.gov/opendata/documentation.php)
- **Licence:** public domain with attribution **[P]** — [EIA copyright](https://www.eia.gov/about/copyrights_reuse.php)
- **Python clients** **[L]** — PyPI: `myeia` 0.4.8 (2025-05-16), `eia-client` 0.4.1 (2023), `eiapy` 0.1.6 (2022), `pyeia` 0.1.6 (2022); `catalystcoop.pudl` 2025.12.1 for a cleaned pipeline.

**EIA-930 findings, from the file above [L]**
- **Freshness:** the snapshot at 15:42 UTC ended at 2026-11-01 07:00 UTC for most Pacific BAs and 06:00 UTC for Mountain ones, which is local midnight. So this bulk file holds completed local days. I could not test the hourly API.
- **CISO lags one more day:** actuals ended 2026-10-31 07:00 UTC, a day behind the others. BHBA does too.
- **DST:** on 2026-11-01 CISO has 25 hour numbers, and hours 1 and 2 both read "1:00:00 AM" locally. Use the UTC column. Arizona BAs have one row fewer in the half-year (2,976 against 2,977).
- **Time zone labels:** `SWPW` is a Western BA labelled Central, and its data follows Central. `EPE`, `PNM` and `WALC` are labelled Arizona **[P]** — [reference tables](https://www.eia.gov/electricity/930-content/EIA930_Reference_Tables.xlsx)
- **New codes:** `SWPW` and `BHBA` activated 2026-04-01; `WACM` and `WAUW` retired 2026-04-01 **[P]** — same.
- **The balance holds exactly outside CISO:** |NG − TI − D| median 0 for BPAT (p99 2 MW), PACE, PACW and AZPS (p99 0).
- **It fails for CISO:** median |gap| 1,441 MW, p99 11,484 MW.

**The CISO gap explained, October 2026 means by hour ending [L]**

| HE | Forecast | Demand | Net gen | Interchange | Solar | Other | NG − TI − D |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 22,022 | 22,895 | 16,707 | −5,634 | −46 | −608 | −554 |
| 9 | 25,196 | 28,350 | 21,509 | −2,618 | 10,428 | −3,175 | −4,224 |
| 12 | 23,624 | 31,193 | 20,703 | −1,840 | 15,953 | −7,795 | −8,650 |
| 16 | 28,549 | 32,015 | 25,863 | −1,579 | 14,452 | −3,427 | −4,574 |
| 19 | 32,317 | 32,184 | 27,173 | −4,831 | 160 | +7,566 | −181 |
| 22 | 29,647 | 29,289 | 24,366 | −5,075 | −45 | +5,395 | +152 |

- `Battery Storage` is blank for CISO, while "Other Fuel Sources" swings between −7,795 and +7,566. EIA's table says of CISO: "Not yet able to report new sources" **[P]** — [reference tables](https://www.eia.gov/electricity/930-content/EIA930_Reference_Tables.xlsx)
- For hours with Other below 0 (n = 1,539, July to October), (Demand − Forecast) regressed on Other gives slope −0.969, R² 0.912. For hours with Other above 1,500 (n = 884), median Demand − Forecast is −6 MW **[L]**.

**Card: EIA wholesale hub data (ICE).** Turkish equivalent: no EPTR row. The nearest concept is AOF, for an OTC market.
- **URL:** `https://www.eia.gov/electricity/wholesale/`. Current year file: `https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx` **[L]**, 81,550 bytes, modified 2026-10-28.
- **Covers:** "daily volumes, high and low prices, and weighted-average prices", "republished, with permission", "updated biweekly", seven electricity hubs. Mid-C, SP15-1 and Palo Verde from 2001, SP15-2 and NP15 from 2009 **[P]** — [EIA wholesale](https://www.eia.gov/electricity/wholesale/)
- **Columns [L]:** Price hub, Trade date, Delivery start date, Delivery end date, High, Low, Wtd avg price, Change, Daily volume MWh, Number of trades, Number of counterparties.
- **Paired gas hubs:** Malin, PG&E Citygate, SoCal-Ehrenberg, SoCal Citygate **[P]** — same.
- **Access:** open, no key. Excel only.
- **Licence:** this needs care. EIA data is public domain, but "licensed by private individuals, companies, or organizations" material may be protected, and ICE data is republished with permission **[P]** — [EIA copyright](https://www.eia.gov/about/copyrights_reuse.php), [EIA wholesale](https://www.eia.gov/electricity/wholesale/)

**ICE hub statistics, trade dates 2025-12-26 to 2026-10-27 [L]** — [ice_electric-2026.xlsx](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx)

| Hub | Days | Mean MWh per day | Median trades | Median counterparties | Volume-weighted $/MWh | Min | Max | One-trade days |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Mid C Peak | 189 | 23,731 | 46 | 17 | 35.72 | −0.40 | 130.89 | 0 |
| Palo Verde Peak | 189 | 4,351 | 7 | 7 | 34.98 | 2.33 | 100.25 | 9 |
| SP15 EZ Gen DA LMP Peak | 187 | 19,084 | 27 | 14 | 32.29 | −2.80 | 87.38 | 1 |
| NP15 EZ Gen DA LMP Peak | 90 | 2,542 | 3 | 4 | 40.69 | 5.00 | 85.99 | 21 |

- Last rows, trade date 2026-10-27, delivery 2026-10-28: Mid C 55.20 on 25,200 MWh (57 trades), Palo Verde 27.83 on 2,400 MWh (6 trades), SP15 37.19 on 14,400 MWh, NP15 47.53 on 1,600 MWh.
- Every volume in these four hubs is a multiple of 400 MWh.
- 43 rows of Mid C are 2-day delivery packs, and one is 3 days, so a row is not always one delivery day.
- `Change` equals the difference from the previous row in only 167 of 188 Mid C cases, so do not treat it as a day-on-day delta.
- On 187 common delivery days: Mid C minus Palo Verde averaged +$0.30, and SP15 minus Palo Verde −$7.32.
- ERCOT North has no rows in this file, though the page lists it.

**Card: FERC Electric Quarterly Reports (EQR).** Turkish equivalent: `bi-long`, `bi-short`, but with prices, which Turkey does not publish.
- **Rule:** each public utility and each non-public utility above a de minimis presence files quarterly, by April 30, July 31, October 31 and January 31 **[P]** — [18 CFR 35.10b](https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/xml/CFR-2025-title18-vol1-sec35-10b.xml)
- **Content:** "contractual terms and conditions ... as well as transaction information for short-term and long-term market-based power sales and cost-based power sales" **[S, PUDL metadata]** — [sources.py](https://github.com/catalyst-cooperative/pudl/blob/main/src/pudl/metadata/sources.py)
- **Access:** `www.ferc.gov` 403, `eqrreportviewer.ferc.gov` timed out **[L]**, so format, size and exact fields are unconfirmed. PUDL keeps an archive under `ferceqr`.

**Card: WECC.** Turkish equivalent: none. WECC is a reliability entity, not a market.
- `www.wecc.org` is blocked to scripts (403) **[L]**. `https://feature.wecc.org/soti/index.html` is open, modified 2026-05-13 **[L]**, and BPA cites it as WECC's State of the Interconnection **[S, BPA 2025]** — [BPA policy](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf). I did not extract its contents.
- WECC offers no price data that I could find.

**Card: Western Resource Adequacy Program (WRAP).** Turkish equivalent: none, loosely the Capacity Mechanism's role.
- Run by Western Power Pool, `https://www.westernpowerpool.org/`, 200 **[L]**; much of the site is behind sign-in.
- BPA's plan shows forward showing data due March 2027 and binding operations in November 2027 for the 27/28 season **[S, BPA 2026]** — [readiness workshop](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/20260312-dam-readiness-workshop-presentation.pdf)
- In October 2026 WRAP added a third subregion and a new penalty mechanism **[S, press]** — [RTO Insider](https://www.rtoinsider.com/147700-wrap-approves-penalty-structure-subregion)

**Card: EPA CAMPD.** Turkish equivalent: plant-level `rt-gen`, for fossil units.
- Hourly gross load plus CO2, SO2 and NOx, from 1995, quarterly partitions to 2026q2 in PUDL. PUDL describes respondents as "Coal and high-sulfur fueled plants over 25MW", so gas coverage needs checking **[S, PUDL metadata]** — [sources.py](https://github.com/catalyst-cooperative/pudl/blob/main/src/pudl/metadata/sources.py)
- API needs a free key: 403 `API_KEY_MISSING`, pointing to `https://www.epa.gov/airmarkets/cam-api-portal` **[L]**.

**Hydro.** BPA `historical-streamflow-data` is in BPA's sitemap **[L]**. `www.nwrfc.noaa.gov` and `www.cbr.washington.edu/dart` are open **[L]**. USACE failed TLS verification from Python, and `cdec.water.ca.gov` timed out **[L]**. Contents were not extracted.

**Paid or restricted.** ICE (403), CME (timed out) and Nodal Exchange (403) could not be read **[L]**. Grid Status hosted API: 401 without a key **[L]**. Its website returned 403 to scripts, so pricing and terms are unread **[L]**.

### Inferences
- **CISO's Demand in EIA-930 appears to include battery charging, while its forecast does not.** The slope near −1 and the −6 MW median in discharge hours support this, as does EIA's note that CISO cannot yet report new sources. The physical reading is that batteries sit in "Other", netted into generation, while charging is added to demand. This is my inference. EIA does not state it in anything I could read, and the known-issues page failed.
- **Consequences:** a forecast-error model trained on CISO's Demand will learn a false midday error of about 7,500 MW. A fuel mix from this file understates batteries to nil and shows negative "Other". For load, use forecast-consistent series, or CAISO's own once reachable.
- **Mid-C is liquid and Palo Verde is thin.** Mid-C has more than five times the volume and over six times the trades. A Palo Verde print on a one-trade day is a single deal, not an index. For NP15, 36 of 90 days had high equal to low.
- **The 400 MWh multiple fits 25 MW across a 16-hour peak block.** That is my reading of contract size, from the data alone.
- **One block per day is a large limitation.** A single peak block averages the solar trough and the evening ramp together, so it cannot show the daily shape that drives Western value, and EIA's file has no off-peak series.
- **For Turkish readers, bilateral transparency is inverted.** Turkey publishes volumes the next day and never prices. The US publishes prices, with counterparty-level detail, but a quarter late.

### Gaps
- Mid-C and Palo Verde hourly or off-peak prices: no public source found. **Unverified recollection:** Powerdex publishes hourly indices, and Platts and Argus sell daily ones.
- FERC EQR format and whether downloads work from Turkey.
- EIA-930 hourly API lag, and EIA's own known-issues text.
- EIA-860, EIA-861 and EIA-923 were not tested, though EIA does refer to the Preliminary Monthly Electric Generator Inventory.
- WECC's data products and access terms.
- The physical definition of the Mid-C delivery point, and ICE contract specifications.

## What are the OASIS API limits and the common failures practitioners hit?

### Takeaway
No official limit could be read. In practice clients pace at one request every 4 to 5 seconds and use windows of 31 days for one node, one day for all nodes in DA, and one hour for all nodes in real time. The nastiest failures are quiet: "no data" comes back as HTTP 200 with an XML file inside the ZIP, and a rate-limited call can look like an empty result.

### Cited Findings
All [S, gridstatus] from [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py), [caiso_constants.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso_constants.py) and [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md) unless tagged otherwise. None was reproduced live.

**Limits**
- **Rate:** "OASIS rate-limits ~1 request per 5s". The default `sleep` is 5 seconds on OASIS calls and 4 on several others. The sleep runs after each successful call, to avoid rate limiting.
- **Above the limit:** HTTP 429 exists. `_get_oasis` retries non-200 up to 3 times, with sleeps of 5, 5 and 10 seconds as coded.
- **Silent failure:** after retries a 429 only logs a warning and returns `None`, which `get_oasis_dataset` turns into an empty DataFrame. A caller sees "no data" rather than an error.
- **Window:** `support_date_range` splits at 31 days by default.
- **All nodes:** "if querying all must use 1d frequency", then 1 hour for real-time markets, "due to limitations of OASIS api". A warning says "Only 1 hour of data will be returned for real time markets" when no end is given.
- **Per-dataset windows:** see the catalogue. One hour for `PRC_INTVL_AS`, `PRC_HASP_LMP` and RT `PRC_SPTIE_LMP`. One day for public bids, tie schedules, HASP, RTD and RTPD renewable forecasts, and IR and RC prices.
- **File sizes:** not stated. A full all-node year is many thousands of requests: 8,760 hourly requests × 5 s is about 12 hours per real-time report, before any retries. This is my arithmetic.

**Request format**
- `https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6&queryname=...&version=...&startdatetime=YYYYMMDDThh:mm-0000&enddatetime=...`
- Group form: `GroupZip?groupid=...&version=...&resultformat=6&startdatetime=...`
- Times are UTC, with the literal suffix `-0000`. One Pacific operating day is therefore 08:00 to 08:00 UTC in winter and 07:00 to 07:00 in summer.
- Multiple nodes: `node=A,B,C`.

**How "no data" looks**
- HTTP 200, with an XML error document inside the ZIP. gridstatus tests three ways: no `Content-Disposition` header, `.xml.zip;` in that header, or `.xml` anywhere in the body.
- For `PRC_CORR_GRP`, it checks `ERR_CODE` in the first 600 bytes, and treats that as "not generated yet or a transient rate limit".
- A rate limit and an ungenerated report can therefore look the same.

**Schema traps**
- **Price lives in a differently named column per report:** `MW` in `PRC_LMP`, `PRC` in `PRC_RTPD_LMP`, `VALUE` in `PRC_INTVL_LMP`.
- **Long format:** one row per `LMP_TYPE`. Pivot before use.
- **Four spellings of interval start:** `INTERVALSTARTTIME_GMT`, `INTERVAL_START_GMT`, `STARTTIME_GMT`, `START_DATE_GMT`, with matching end columns.
- **Hour convention:** in a stored gridstatus output, start `2023-04-21T13:00:00` GMT has `OPR_DT` 2023-04-21 and `OPR_HR` 7, so `OPR_HR` is hour ending in Pacific time — [CAISO Oasis notebook](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/docs/Examples/caiso/CAISO%20Oasis.ipynb)
- **Rows sort unpredictably:** that same output is out of time order, and gridstatus sorts by start.
- **Duplicates by `GROUP`:** constraint rows repeat across groups, and gridstatus collapses them into a `Groups` array (v0.35.0).
- **Run code differs by report:** see the run table.
- **Imports:** `DIRECTION = I` must be sign-flipped to net a tie.
- **Naive Pacific timestamps:** `TRADE_DATE` and `REPORT_GENERATED` in price corrections, parsed with ambiguity handling.

**Transport traps**
- **HTTPS and certificates:** gridstatus moved OASIS to HTTPS in v0.37.0 (2026-10-22), having shipped "No Verify SSL for CAISO OASIS" in v0.35.0 (2026-03-13). The code now uses `verify=True`. A comment says `urllib` "fails SSL verify on CAISO's Sectigo R46 chain with macOS system CAs", and `requests` works. Some gridstatus calls still use `http://`.
- **CDN caching:** Today's Outlook, covered above.

**DST and date bugs**
- **Fall-back 2026:** `CAISO.get_curtailment` raised `AmbiguousTimeError: Cannot infer dst time from 2026-11-01 01:00:00` for reports from 2026-10-01 onward, until fixed. The report's daily and monthly charts were stepped from midnight in UTC.
- **Month-end:** on some last days of a month the rolling chart has 12 values, not 13.
- **Spring:** see Card 2.
- **Index-only arrays:** the storage report has no timestamps, so 23- and 25-hour days need care.

**What a safe first pull looks like, untested.** From a network where CAISO resolves, one call per 5 seconds, UTC times, node `TH_SP15_GEN-APND`, one DA day. Assert a CSV is in the ZIP, assert 5 × 24 rows (23 or 25 on DST days), pivot on `LMP_TYPE`, and check LMP = MCE + MCC + MCL + MGHG to the cent. That also closes this note's largest open test.

### Inferences
- **Treat any empty OASIS response as an error until proven otherwise.** Retry with backoff, separately log XML error bodies, and never write an empty result to a store as "no data". eptr2 has a related blind spot: the baseline found no 429 handling at all.
- **Pacing makes OASIS a batch source.** All-node history is a job measured in hours per report. A single sequential worker per IP is the natural design, and a shared hosted cache has real value.
- **OASIS is slower than EPTR, and neither limit is well documented in what I could read.** The baseline observed 60 per 60 s and 3,600 per 3,600 s in EPTR headers. Five seconds per request is 12 per minute, about one-fifth of that short-window rate.

### Gaps
- CAISO's official statement of the rate limit, whether it is per IP, and the XML error codes. **Unverified recollection:** the OASIS Interface Specification documents error codes such as 1000 and 1015, and retention windows. I recall the name, not the current version.
- Actual file sizes for all-node pulls.
- GitHub issue and PR discussion: the GitHub API limit was exhausted on this shared network, and PR pages gave titles only.

## For each EPTR data type, what is the closest Western dataset?

### Takeaway
Prices, ancillary services, load, wind and solar, outages (with a delay) and transfers all have close CAISO equivalents, at finer granularity than EPTR. Plant-level plans, participant positions, trade logs and settled quantities have none, because the US keeps unit and company data confidential while publishing prices in great detail. Bilateral prices are the one area where the US publishes something Turkey does not.

### Cited Findings

How to read these tables:
- Report names are from gridstatus at `e464ba1` **[S, gridstatus]** unless tagged, and untested. Delay is what is confirmed: "unconfirmed" means it exists but I could not verify when it posts.
- **"None found" for CAISO means none in gridstatus's 37 OASIS datasets, its 67 methods, or BPA's documents.** OASIS's own catalogue could not be read, so such a row may exist. Where I give a reason for absence, it is my reading unless sourced.
- `RTM`, `RTPD`, `DAM` are `market_run_id` values.

**Day-ahead market (GÖP)**

| eptr2 key (Turkish) | Closest dataset | Exact report | Granularity | Delay | Note |
|---|---|---|---|---|---|
| `mcp` (PTF) | DA LMP | `PRC_LMP` v12 `DAM`; hubs `TH_NP15_GEN-APND`, `TH_SP15_GEN-APND`, `TH_ZP26_GEN-APND` | Hourly, each node, with components | Target 13:00 PT D-1; missed on several days in May 2026 [S, press] | Thousands of prices against one. For a single "West price" use a hub |
| `mcp`, bilateral West | ICE index via EIA | `Mid C Peak`, `Palo Verde Peak` in `ice_electric-2026.xlsx` [L] | Daily peak block | Biweekly batch; file on 2026-10-28 ended at trade date 10-27 [L] | No hourly public price |
| `interim-mcp` (K.PTF) | None found | n/a | n/a | n/a | No objection stage evidenced. Fixes come after publication via `PRC_CORR_GRP` |
| `dam-clearing` | Schedules by TAC zone | `ENE_SLRS` v1 `DAM` | Hourly, by zone | About D-1 13:00 PT [S] | No organization view |
| `dam-volume` | None found | Derive as cleared MW × LMP | n/a | n/a | No dollar series evidenced |
| `supply-demand` | Public bids | `PUB_DAM_GRP` v3 | Bid level, hourly | **90 days** | No same-day curve found. Curve shape, Turkey's D-1 strength, is a 90-day-old study here |
| `dam-bid`, `dam-offer` | Public bids | `PUB_DAM_GRP` v3 | Bid level | 90 days | As above |
| `pi-bid`, `pi-offer` | Probably self-schedules in public bids | Field unconfirmed | Unconfirmed | 90 days | Not verified |
| `dam-block-*`, `dam-flexible-*` | **No equivalent, by design** | n/a | n/a | n/a | The operator commits units from hourly offers and resource limits [S, BPA 2025]. There is no block or flexible order to report |
| `dam-diff` (Fark Tutarı) | Bid cost recovery | None found on OASIS | Unconfirmed | Unconfirmed | Named in BPA's text; likely in DMM reports |

**Intraday (GİP)**

| eptr2 key | Closest dataset | Exact report | Granularity | Delay | Note |
|---|---|---|---|---|---|
| `wap` (AOF) | FMM LMP | `PRC_RTPD_LMP` v3 `RTPD`; advisory view `PRC_HASP_LMP` v3 | 15 min, each node | Unconfirmed, within the hour | **No continuous intraday exchange at the ISO.** Trading stops being bilateral and is cleared by the operator |
| `idm-qty`, `idm-volume` | None public | n/a | n/a | n/a | Scheduled change is `ENE_SLRS` `HASP` in aggregate |
| `idm-log` | **No public equivalent** | FERC EQR is the nearest | Transaction | Up to about a month after quarter end [P] | Exchange trade logs are private and paid |
| `idm-mm-*` | High and Low in ICE file | `ice_electric-2026.xlsx` [L] | Daily block | Biweekly | Day-ahead block only |
| `idm-ob-qty`, `idm-summary`, `idm-contract-list`, `idm-order-history` | **No public equivalent** | n/a | n/a | n/a | No public central order book |

**Balancing, imbalance, congestion (DGP)**

| eptr2 key | Closest dataset | Exact report | Granularity | Delay | Note |
|---|---|---|---|---|---|
| `smp` (SMF) | RTD LMP | `PRC_INTVL_LMP` v3 `RTM` | 5 min, each node | Unconfirmed, near real time | Settlement price directly. A set of prices instead of one stack position |
| `smp-dir` | **No equivalent** | n/a | n/a | n/a | No system direction concept in nodal pricing. Read MCC and net transfers instead |
| `mcp-smp-imb` | Join of three | `PRC_LMP` + `PRC_RTPD_LMP` + `PRC_INTVL_LMP` | Node | As each | No pos and neg imbalance price, since no margin exists |
| `bpm-up`, `bpm-down` | Aggregates only | `ENE_SLRS` `RTM`; curtailment by reason in daily renewable report | By zone; hourly | Report D+1, 10:00 PT | No unit-level instructions found |
| `bpm-orders` | None public | Participant data | n/a | n/a | BPA customers get files by portal [S, BPA] |
| `imb-qty`, `imb-vol`, `imb-qty-g` | None public | n/a | n/a | n/a | Settlement data is confidential to the party |
| KÜPST (no key) | CC 6045, CC 6046; BPA charge codes 15, 20 | Not public | Hourly or 5 min | Statement cycle | Rule-based. See calculations, part 10 |
| `congestion-cost` | Shadow prices and MCC | `PRC_NOMOGRAM`, `PRC_RTM_NOMOGRAM`, `PRC_RTM_FLOWGATE`; MCC in LMP | Constraint, interval | Unconfirmed | Richer than Turkey: price of each constraint. No total cost by city |
| `iskk` | MCL in each LMP | `LMP_TYPE=MCL` | Each node, interval | With the LMP | Losses priced by location, not one factor |
| `zero-balance` | Four neutrality codes | Not public | Daily or monthly | Statement cycle | [S, BPA 2022] |

**Generation**

| eptr2 key | Closest dataset | Exact report | Granularity | Delay | Note |
|---|---|---|---|---|---|
| `kgup`, `kgup-v1`, `dpp-bulk` | **No unit-level equivalent found** | Aggregate: `ENE_SLRS` `DAM`. BPA: `twndbspt.txt` wind base schedule [L] | Zone; BA | D-1; about 5 min | The largest Turkish advantage. Self-schedules may appear in bids after 90 days |
| `kudup` | None | n/a | n/a | n/a | No post-intraday plan. Base schedules in WEIM are not public |
| `eak` | Aggregated outage MW; RA forecast | `AGGR_OUTAGE_SCH_GRP`; `rtm_forecast_7day.csv` | Hub and fuel; system 5 min | Has `REPORT_DATE_GMT` | No unit availability |
| `rt-gen` by source | Fuel mix | `fuelsource.csv` for CAISO; EIA-930 all BAs [L]; `baltwg.txt` for BPA [L] | 5 min; hourly; 5 min | Live; 1 to 2 days in bulk [L]; about 9 min [L] | CISO EIA fuel data has the battery issue |
| `rt-gen` by plant, `rt-gen-bulk` | EPA CAMPD | API with free key | Hourly, unit, fossil | Quarterly partitions | Gross load. No renewable plant series found |
| `uevm` | None public | n/a | n/a | n/a | Metered data is confidential. **Unverified:** EIA-923 is monthly by plant |
| `lic-pp-list` | Queue and inventory | `PublicQueueReport.xlsx`; EIA-860M; BPA nameplate list [L] | Project | Monthly; July 2026 for BPA | Not license-based |

**Consumption and bilateral**

| eptr2 key | Closest dataset | Exact report | Granularity | Delay | Note |
|---|---|---|---|---|---|
| `rt-cons` | Actual demand | `demand.csv`; `SLD_FCST` `ACTUAL`; EIA-930 `Demand`; `baltwg.txt` `Load` [L] | 5 min; hourly | Near live; bulk 1 to 2 days [L] | CISO's EIA Demand appears to include charging |
| `load-plan` | Load forecast | `SLD_FCST` `DAM`, `2DA`, `7DA`, `RTM` with `execution_type` | Hourly, 15 and 5 min, by `TAC_AREA_NAME` | 09:10 PT for daily forecasts [S] | Better than EPTR: several horizons |
| `uecm`, `st-uecm`, `su-uecm` | None public | n/a | n/a | n/a | Settlement meter data is confidential |
| `long-term-demand-forecast` | CEC forecast, unreachable | n/a | n/a | n/a | `energy.ca.gov` timed out [L] |
| `bi-long`, `bi-short` | FERC EQR; ICE aggregate | EQR filing | Transaction, **with price** | Quarterly, due April 30, July 31, Oct 31, Jan 31 [P] | Inverted against Turkey: price known, but late |
| `bi-euas` | No close analogue | BPA Provider of Choice contracts begin 2028-10-01 [S, BPA] | n/a | n/a | Regulated federal sales, on BPA's own rates |

**Renewables**

| eptr2 key | Closest dataset | Exact report | Granularity | Delay | Note |
|---|---|---|---|---|---|
| `ren-rt-gen` | Solar and wind actual | `SLD_REN_FCST` `ACTUAL`; daily renewable report | Hourly; 5 min | D+1 10:00 PT for the report | Not a scheme fleet, the whole fleet |
| `wind-forecast` | Wind and solar forecast | `SLD_REN_FCST` `DAM`, `HASP`, `RTPD`, `RTD`; `EDAM_WND_SLR_FORECAST_GRP` by BAA | Hourly to 5 min | 07:00 PT for DA; 06:00 to 10:00 for EDAM | No quantile bands evidenced, unlike RİTM |
| Curtailment (no EPTR key) | Curtailment by reason | Daily renewable report | Hourly | D+1 | **The West is ahead:** reason-coded curtailment |
| `ren-unit-cost`, `ren-lic-cost`, `ren-income`, `ren-total-cost`, `ren-ul-*` | **No equivalent found** | n/a | n/a | n/a | I found no central support fund in anything I read. YEKDEM has no Western analogue here |
| `ren-capacity` | Nameplate lists | BPA list [L]; EIA-860M | Plant | July 2026; monthly | |

**Ancillary, capacity, outages, transmission, participants**

| eptr2 key | Closest dataset | Exact report | Granularity | Delay | Note |
|---|---|---|---|---|---|
| `anc-pfk`, `anc-sfk` | AS clearing price | `PRC_AS` v12; `PRC_INTVL_AS` v1 | Hourly DA, 15 min; AS region. `RU`, `RD`, `SR`, `NR`, `RMU`, `RMD` | With DA results | Regulation is nearest SFK. I could not confirm a PFK analogue |
| `anc-pf-qty`, `anc-sf-qty` | AS quantities | `AS_RESULTS`, `AS_REQ` | Hourly, region | Unconfirmed | |
| No EPTR key | Imbalance Reserve, Reliability Capacity | `DAM_CAP_PRC_GRP`, `DAM_CAP_REQ_AWRD_GRP` | Hourly, nodal price; awards by BAA | From 2026-05-01 | New product, no Turkish analogue |
| Capacity mechanism (not on EPTR) | RA forecast, WRAP | `rtm_forecast_7day.csv` RA columns; no auction | System | Daily | Bilateral by obligation, no central payment list found |
| `mms` (PMS) | Generator outage report | `curtailed-non-operational-generator-prior-trade-date-report-{yyyymmdd}.xlsx` | Event, resource | **Next day** | Turkey is faster: `mms` is near immediate. BPA `Outages/DIR/*.HTM` [L] |
| `planned-outages`, `unplanned-outages` | None found | n/a | n/a | n/a | Distribution outages are a utility matter |
| `line-capacities` | Interface usage | `TRNS_USAGE` v1; BPA `icf_data_summary.csv` TTC [L] | Hourly; 15 min | Unconfirmed; daily | |
| `capacity-demand` | FERC OASIS ATC | OATI sites, timed out [L] | Hourly | Unconfirmed | No auction like Turkish borders |
| `nominal-capacity` | Schedules by tie, EIM transfers | `DAM_ENE_SCH_BY_TIE_GRP`; `ENE_EIM_TRANSFER_TIE` v4 | Hourly; 15 and 5 min | Near real time for transfers | Far better than M+1 |
| `tcat-*` | No forward NTC list found | n/a | n/a | n/a | **Unverified:** CRR auction reports |
| `market-participants`, `gen-org`, `gen-uevcb`, `pp-list` | Node maps | `ATL_PNODE_MAP`; BPA nodes file [P] | Node | Unconfirmed | Resource-to-owner lists not evidenced |
| `eic-x-org-list`, `eic-w-org-list` | BA codes | EIA-930 Reference Tables [L] | BA | Updated 2026-11-01 | `BAA_GRP_ID` in OASIS |

**Derivatives, gas, certificates, hydro, carbon**

| eptr2 key | Closest dataset | Exact report | Granularity | Delay | Note |
|---|---|---|---|---|---|
| `vep-*`, VİOP | ICE, CME, Nodal | All blocked or paid [L] | Contract | n/a | **No public forward curve.** The ISO runs no futures market |
| `ng-drp`, `ng-spot-prices` | Gas index by fuel region; ICE gas hubs | `PRC_FUEL` v1; EIA wholesale file [P] | Daily, by region | Unconfirmed | CAISO publishes the input used in its market |
| `ng-*` flows | None in this scope | n/a | n/a | n/a | Pipeline data sits elsewhere |
| `yek-g-*` | WREGIS | `www.wregis.org` blocked [L] | Unconfirmed | Unconfirmed | Name known, access unknown |
| `dams-*` | BPA spill flag; DART; NWRFC | `Misc/SpillFlag.XLSX` [L] | Hourly | Daily 11:00 PT | Scattered across agencies |
| No EPTR row | GHG allowance index | `PRC_GHG_ALLOWANCE` v1, field `GHG_PRC_IDX` | Daily | Unconfirmed | Compare the future Turkish ETS |

**Where the West beats EPTR and where it loses**

| West is stronger | Turkey is stronger |
|---|---|
| Nodal prices with components, 5-minute | Plant-level plans the day before (KGÜP, EAK) |
| Constraint shadow prices | Same-day curve and depth of bids |
| Several forecast horizons | Near-immediate named outage messages |
| Reason-coded curtailment | One account and one catalogue |
| Bilateral prices via EQR, late | Exchange trade log, order data, forward market |
| No-login public access | Settled quantities, by month |

### Inferences
- **The confidentiality line is drawn differently.** Art. 6(4) of the Turkish transparency regulation, in the baseline, allows identity-revealing data if it matters to the market as a whole. The US position, on this evidence, publishes the price outcome in depth and hides the participant. Tideseed's "what is this plant going to do" product has no Western equivalent input, while its "what is the price doing" product has a richer one.
- **The gap most likely to surprise Turkish users is the absence of a same-day supply curve.** Ninety days changes it from a trading input into a research input.
- **The 2027 Turkish list narrows org-level data, and the West shows the end point of that road.** Nothing company-level is public, and analysts infer behaviour from EQR, CEMS and bids. That is a useful comparison for the baseline's org-level risk.

### Gaps
- Every "unconfirmed" delay above needs a timed capture from a reachable network. Publication delays in this table are not measured for CAISO, unlike the baseline's EPTR dashboards.
- `CRR` data, `ENE_EA` expected energy, `PRC_CNSTR` and other reports I recall but gridstatus does not wrap. **Unverified recollection.**
- A PFK analogue. **Unverified:** frequency response in CAISO may be a separate procurement.

## What changed in 2025 and 2026?

### Takeaway
2026 reshaped the Western market map: SPP's RTO reached the West and WEIS ended on 2026-04-01, EDAM and new day-ahead products began on 2026-05-01, and PGE joined on 2026-10-01. Data consumers saw new OASIS groups, HTTPS changes, new BA codes, and a temporary widening of price correction windows. The biggest pending dates are BPA's decision and Markets+ Wave 1.

### Cited Findings

| Date | Change | Evidence |
|---|---|---|
| 2025-01-13 | Curtailed generator report URL date format changed again, after 2025-01-12 | [S, gridstatus] [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py) |
| 2025-01-15 | gridstatus v0.29.0 updates Today's Outlook base URL. CAISO's own change date unknown | [S, gridstatus] [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md) |
| 2025-01 | FERC approves Markets+ tariff | [S, press] [REglobal](https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/) |
| 2025-04-22 | Markets+ funding agreement and mechanism approved by FERC | [P] [SPP](https://www.spp.org/western-services/marketsplus/) |
| 2025-05-09 | BPA Day-Ahead Market Policy and Record of Decision, toward Markets+ | [P] [BPA policy](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf) |
| 2025-05-31 | Last curtailment PDF. HTML renewable report replaces it | [S, gridstatus] [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py) |
| 2025-06-30 | Markets+ Phase Two begins with secured financing. USD 150 million per REglobal | [P] [SPP](https://www.spp.org/western-services/marketsplus/); [S, press] |
| 2025-10-27 | Markets+ Phase Two funder list: APS, BPA, Chelan, Grant, Powerex, PSE, SRP, Tacoma, Tri-State, TEP, Xcel/PSCo | [P] [SPP](https://www.spp.org/western-services/marketsplus/) |
| 2026-01 | ROWE incorporated | [S, sibling] `../regional-markets.md`, line 114 |
| 2026-01-28 | BPA webSmartOASIS 5.0 live, 08:10 Pacific | [P] [BPA notice](https://www.bpa.gov/energy-and-services/transmission/notices/20260121-websmartoasis-5-0-release-to-production) |
| 2026-02-27 | "More Pacific Northwest entities commit to join Markets+" | [P] [SPP headline](https://www.spp.org/western-services/marketsplus/) |
| 2026-03-13 | gridstatus v0.35.0 ships "No Verify SSL for CAISO OASIS", and converts constraint `GROUP` to arrays | [S, gridstatus] [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md) |
| 2026-03-16 | BPA proposes joining Markets+ Wave 2, target 2028-10-01 | [P] [BPA letter](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/bpa-proposed-decision-to-join-Markets-plus-letter-031626.pdf) |
| 2026-04-01 | SPP RTO West live. **WEIS discontinued.** EIA codes `SWPW`, `BHBA` added, `WACM`, `WAUW` retired | [P] [SPP](https://www.spp.org/western-services/rto-expansion/), [WEIS](https://www.spp.org/western-services/weis/), [EIA tables](https://www.eia.gov/electricity/930-content/EIA930_Reference_Tables.xlsx) |
| 2026-04 | Nevada PUC approves NV Energy's EDAM plan for fall 2028 | [S, press] [Utility Dive](https://www.utilitydive.com/news/nevada-puc-nv-energy-caiso-edam-day-ahead-market/816690/) |
| 2026-04-20 | gridstatus v0.36.0 adds Daily Storage Report and 7-Day RA Outlook | [S, gridstatus] [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md) |
| 2026-05-01 | **EDAM and DAME live** with PacifiCorp. IR and RC data start. The day-ahead price correction window can be 10 business days for at most 180 days after each EDAM entity's first day (corrected 2026-12-28; real-time has its own rule, 90 days after EIM entry) | [P] [tariff 33.35](https://www.caiso.com/documents/section-33-extended-day-ahead-market-as-of-sep-11-2026.pdf), [29.35](https://www.caiso.com/documents/section-29-energy-imbalance-market-as-of-sep-11-2026.pdf); [S, press] [Utility Dive](https://www.utilitydive.com/news/edam-is-solid-and-stable-so-far-says-caiso/819579/), [REglobal](https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/); [S, gridstatus] |
| 2026-06-01 | First "Western Energy Markets Observations" report | [S, press] [REglobal](https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/) |
| 2026-06-29 | Travis Kavulla joins BPA as Administrator | [S, press] [Utility Dive](https://www.utilitydive.com/news/bpa-bonneville-markets-plus-caiso-edam-kavulla/829789/) |
| 2026-08-12 | CPUC staff question EDAM load adjustments | [S, press] [Utility Dive](https://www.utilitydive.com/news/caiso-load-balancing-edam-cpuc-staff-powerex/828142/) |
| 2026-09-03 | Kavulla letter to ROWE sets governance criteria for a possible EDAM move | [S, press] [Utility Dive](https://www.utilitydive.com/news/bpa-bonneville-markets-plus-caiso-edam-kavulla/829789/) |
| 2026-10-01 | **PGE joins EDAM** | [S, press] [RTO Insider](https://www.rtoinsider.com/147173-pge-edam-entry-smooth-huge-opportunities) |
| 2026-10-22 | gridstatus v0.37.0: EDAM forecast, IR and RC, outages, price corrections. OASIS over HTTPS. DA GHG component added | [S, gridstatus] [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md) |
| 2026-10-23 | Multi-reason price correction for trade date 2026-10-13 breaks CSV parsing | [S, gridstatus] same |
| 2026-10-27 | CAISO and SPP present Western Interconnect Loading Relief | [S, press] [RTO Insider](https://www.rtoinsider.com/149919-new-seams-management-process-introduced-caiso-spp) |
| 2026-11-01 | US clocks fall back. Live BPA and EIA handling recorded above | [L] |
| Early 2026-12 | BPA draft day-ahead decision. Final in February 2027 | [S, press] [RTO Insider](https://www.rtoinsider.com/150279-bpa-to-issue-draft-day-ahead-market-decision-in-early-december/) |
| 2027 | EDAM: BANC, LADWP, PNM, TID planned | [S, press] [REglobal](https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/) |
| 2027-10-01 | Markets+ Wave 1. BPA's proposed WEIM exit date, under review | [P] [BPA letter](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/bpa-proposed-decision-to-join-Markets-plus-letter-031626.pdf) |
| 2027-11 | WRAP binding operations begin | [S, BPA 2026] [readiness workshop](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/20260312-dam-readiness-workshop-presentation.pdf) |
| 2028-04-01 | BPA's proposed latest date to move to SPP's Reliability Coordinator | [P] [BPA letter](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/bpa-proposed-decision-to-join-Markets-plus-letter-031626.pdf) |
| 2028-10-01 | Markets+ Wave 2. NV Energy in EDAM in fall 2028 | [P] same; [S, press] |

### Inferences
- **Date many of these by client release, not CAISO notice.** Where a date comes from a gridstatus changelog, it is when the client changed, not when CAISO did. CAISO's release calendar was unreachable.
- **A maintained client is now close to a required dependency or reference.** The volume of 2025 and 2026 CAISO fixes shows how often the surface moves. eptr2's own changelog shows the same pattern in Turkey.
- **Plan schema migrations around 2027-10-01 and 2028-10-01.** Both can move BAs out of WEIM reports, into a separate system.

### Gaps
- CAISO's own release notes and OASIS version history for 2025 and 2026.
- Answered 2026-12-28: the price correction extension has no single start date. It is counted from each entrant's first day; see "Price corrections" above.
- Any 2026 changes to OASIS rate limits or retention.
- The DMM 2025 annual report and any 2026 quarterly reports, none of which were reachable.
