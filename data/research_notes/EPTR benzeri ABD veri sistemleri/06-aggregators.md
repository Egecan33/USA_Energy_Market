# Aggregators and client libraries for US electricity market data, and the closest equivalents of eptr2

State of knowledge as of 2026-11-01. Written for a reader who knows EPTR and eptr2 well and US market systems little. The eptr2 side of every comparison comes from `00-baseline-eptr2.md` in this folder.

Evidence tags: **[P]** confirmed by a primary source I read (operator or vendor document, source code, package index, API spec). **[L]** confirmed by my own live test on 2026-11-01, from about 18:14 UTC, read-only, no credentials, IP omitted. **[S]** secondary. Lines under "Inferences" are my reasoning, not sourced fact.

Sources for gridstatus code are permalinks to commit `e464ba1` (main on 2026-11-01 17:50 UTC, which is v0.37.0 plus the unreleased `v.Next` fixes). Sources for gridstatusio are permalinks to `409698c` (v0.16.1).

Limits of this pass, stated first because they shape everything below:
- **WebSearch was unavailable.** The session's shared budget ran out before my first query, so nothing here was found by search. Everything comes from fetching known URLs directly: repositories, PyPI and npm by exact name, sitemaps, vendor pages, live endpoints. Projects I did not already know of could be missing, and the commercial price question suffers most. It should be rerun when search returns.
- **The unauthenticated GitHub API limit ran out partway through.** Some repository dates could not be captured; those are named in the Gaps.
- **Vendor figures are vendor claims.** A vendor page tagged [P] proves the vendor says it, not that it is true.
- **This network reaches few operator hosts directly.** See the live table in the first section. That is itself a finding for Tideseed.

## What is the closest US counterpart of eptr2, and how do gridstatus and the hosted GridStatus.io API work inside?

### Takeaway
The closest counterpart is a pair from one company. `gridstatus` is the eptr2-shaped open client, reaching ten sources (nine grid operators plus EIA) through 527 `get_*` methods, while the hosted Grid Status API with `gridstatusio` has the eptr2-shaped call, `get_dataset(id, start, end)`. Neither has eptr2's cost calculators, CLI or agent skills, and the hosted side's MCP server needs an account (corrected 2026-12-28), but both go past eptr2 on version handling and archive access, because the US has no single EPTR to wrap.

### Cited Findings

#### Card: gridstatus (open-source client)

| Field | Value |
|---|---|
| Name, operator | `gridstatus`, maintained by Grid Status. Authors listed: Max Kanter, Will Koehrsen, Ryan Kladar **[P]** — [pyproject.toml](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/pyproject.toml) |
| URL | [github.com/gridstatus/gridstatus](https://github.com/gridstatus/gridstatus), [opensource.gridstatus.io](https://opensource.gridstatus.io/) |
| State on 2026-11-01 | 452 stars, 88 forks, 46 open issues, not archived, pushed the same day **[L]** — [GitHub API](https://api.github.com/repos/gridstatus/gridstatus). PyPI 0.37.0, 28 releases since 2022-10-25, last upload 2026-10-23, Python ≥3.10 and <3.15 **[L]** — [PyPI](https://pypi.org/pypi/gridstatus/json). The changelog dates v0.37.0 October 22 **[P]** — [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md) |
| Covers | Load, fuel mix, forecasts, LMPs, storage, ancillary prices, interconnection queues and more, varying by operator **[P]** — [README](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/README.md) |
| Geographic scope | CAISO, ERCOT, PJM, MISO, SPP, NYISO, ISO-NE, IESO, AESO, plus US EIA **[P]** — same source |
| Price granularity | Whatever each operator publishes: bus or node, settlement point, zone, hub; 5-minute, 15-minute, hourly. See the run table in the next section |
| History depth | "Historical availability depends on each source's retention policy" **[P]** — same source |
| Publication delay | The source's own delay. There is no storage layer in between |
| Access level | Open. "No Grid Status account; most datasets require no API key" **[P]** — same source |
| Interface, format | Python methods returning pandas DataFrames with timezone-aware columns **[P]** — same source |
| Authentication | Per source, by environment variable: `EIA_API_KEY`, `PJM_API_KEY`, `ERCOT_API_USERNAME` and `ERCOT_API_PASSWORD` plus subscription keys, `MISO_API_PRICING_SUBSCRIPTION_KEY`, `MISO_API_LOAD_GENERATION_AND_INTERCHANGE_SUBSCRIPTION_KEY`, `ISONE_API_USERNAME`, `AESO_API_KEY` **[P]** — [.env.template](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/.env.template) |
| Rate limits | The source's limits, with per-source sleeps and backoff in code (table below) |
| Licence | BSD-3-Clause for the code **[L]** — [GitHub API](https://api.github.com/repos/gridstatus/gridstatus). Rights to the data follow each operator. I did not read those terms |
| Python clients | Itself |
| Traps | Default `error="ignore"` on date ranges prints an error and continues, so a failed day can vanish from a range **[P]** — [decorators.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/decorators.py). `.env.template` writes `ISONE_APIS_PASSWORD` while code reads `ISONE_API_PASSWORD` **[P]** — [isone_api.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/isone_api/isone_api.py). More in the next section |

#### Card: Grid Status hosted API and gridstatusio

| Field | Value |
|---|---|
| Name, operator | Grid Status API, with Python client `gridstatusio` **[P]** — [README](https://github.com/gridstatus/gridstatusio/blob/409698c85c5726239532c350b66a8f868b4c5dde/README.md) |
| URL | Base `https://api.gridstatus.io/v1`, spec [openapi.json](https://api.gridstatus.io/openapi.json) (title "Grid Status API", version 1.3.0, 40 paths, public) **[L]** |
| State on 2026-11-01 | `gridstatusio` 0.16.1: 56 stars, 36 releases since 2023-03-11, last upload 2026-10-15 **[L]** — [PyPI](https://pypi.org/pypi/gridstatusio/json) |
| Covers | "550+ Energy Datasets" on Enterprise, "500+ datasets" in the client README, and an API limited to the "50 most popular datasets" on Free **[P]** — [PricingPage chunk](https://www.gridstatus.io/_mkt-assets/PricingPage-DVvwf1Gi.js), [README](https://github.com/gridstatus/gridstatusio/blob/409698c85c5726239532c350b66a8f868b4c5dde/README.md) |
| Geographic scope | CAISO, ERCOT, MISO, PJM, NYISO, ISO-NE, SPP, IESO, AESO and EIA **[P]** — [llms.txt](https://gridstatus.io/llms.txt) |
| Price granularity | Same as source, plus a "75,000+ point database" behind the nodal map **[P]** — [docs index](https://docs.gridstatus.io/llms.txt) |
| History depth | Per dataset, in `earliest_available_time_utc`. The README's sample shows `ercot_fuel_mix` from 2017-01-01 06:00 UTC **[P]** — [README](https://github.com/gridstatus/gridstatusio/blob/409698c85c5726239532c350b66a8f868b4c5dde/README.md) |
| Publication delay | No SLA found. Metadata exposes `latest_available_time_utc`, `last_checked_time_utc`, `publication_frequency` **[P]** — [gs_client.py](https://github.com/gridstatus/gridstatusio/blob/409698c85c5726239532c350b66a8f868b4c5dde/gridstatusio/gs_client.py) |
| Access level | Free account, or paid (plans below) |
| Interface, format | REST, JSON or CSV; bulk CSV on S3; Snowflake listing **[P]** — [OpenAPI](https://api.gridstatus.io/openapi.json), [bulk CSV](https://docs.gridstatus.io/developers/bulk-csv-downloads/getting-started.md), [Snowflake](https://docs.gridstatus.io/developers/snowflake-guides/getting-started.md) |
| Authentication | Key in the `x-api-key` header or `api_key` query parameter **[P]** — [llms.txt](https://gridstatus.io/llms.txt). No key returns HTTP 401 `{"detail":"Missing API Key."}` **[L]** — [datasets](https://api.gridstatus.io/v1/datasets) |
| Rate limits | Basic tier 1 per second, 30 per minute, 600 per hour. Standard tier 6, 60, 1,200. The page does not say which plan gets which tier **[P]** — [Rate Limits](https://docs.gridstatus.io/grid-status-api/rate-limits.md) |
| Licence | Client is BSD-3-Clause **[L]** — [GitHub API](https://api.github.com/repos/gridstatus/gridstatusio). Data terms could not be read: `/terms` is a JavaScript page and the docs say nothing on redistribution |
| Python clients | `gridstatusio`, with pandas, polars or plain Python return formats **[P]** — [README](https://github.com/gridstatus/gridstatusio/blob/409698c85c5726239532c350b66a8f868b4c5dde/README.md) |
| Traps | Default output is UTC only. `end_time` is exclusive, and a naive time is read as UTC, not market time **[P]** — [Handling Time](https://docs.gridstatus.io/developers/concepts/handling-time.md). The client checks PyPI on import unless `GSIO_SKIP_VERSION_CHECK=true` **[P]** — [README](https://github.com/gridstatus/gridstatusio/blob/409698c85c5726239532c350b66a8f868b4c5dde/README.md) |

#### Plans and prices

No dollar figure appears anywhere I could read. The plan table below comes from the page's own JavaScript chunk, because the page renders client-side **[P]** — [PricingPage chunk](https://www.gridstatus.io/_mkt-assets/PricingPage-DVvwf1Gi.js):

| Plan | Limits | Includes | Price signal |
|---|---|---|---|
| Free | 250 API requests a month, 500,000 rows a month, 50 most popular datasets | Pre-built dashboards, all North American ISOs | Sign up |
| Professional | 50,000,000 rows a month, unlimited requests | Nodal Price Map, Nodal Analysis, Insights subscription, custom charts, SMS and email alerts | "Request a trial" |
| Enterprise | "Custom API Limits" | 550+ datasets including "historical and proprietary data", more analytical apps, market intelligence with live calls | "Contact Sales" |

- Individual exports are limited to 10M rows on paid plans and 50,000 on free **[P]** — [Data Exporter](https://docs.gridstatus.io/data/data-exporter.md)
- `/v1/api_usage` reports `plan_name`, `limits.api_rows_returned_limit` and `limits.api_rows_per_response_limit` **[P]** — [Utility Endpoints](https://docs.gridstatus.io/developers/guides/utility-endpoints.md). A limit of −1 means none **[P]** — [README](https://github.com/gridstatus/gridstatusio/blob/409698c85c5726239532c350b66a8f868b4c5dde/README.md)
- Shift factor API access needs an Enterprise subscription **[P]** — [2026-07-08 changelog](https://docs.gridstatus.io/changelog/july-2026/8-july-add-shift-factor-exports-to-application-and-api.md). ERCOT CRR auction data is a "Premium Dataset" add-on for Enterprise **[P]** — [2026-04-27 changelog](https://docs.gridstatus.io/changelog/april-2026/27-april-release-ercot-crr-datasets.md)
- The FAQ says "We've priced Grid Status to be affordable for every type of company (and much cheaper than the competition!)" and offers academic discounts **[P, vendor claim]** — [FAQ chunk](https://www.gridstatus.io/_mkt-assets/faqData-BaPGRFGG.js)

Row-budget arithmetic, mine, using PJM's node count. One historical day-ahead hour returns 13,018 nodes **[P]** — [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md):

| Pull | Rows per day | Free (500,000 a month) lasts | Professional (50M a month) lasts |
|---|---:|---:|---:|
| PJM day-ahead, all nodes: 13,018 × 24 | 312,432 | 1.6 days | 160 days |
| PJM 5-minute, assuming the same node count: 13,018 × 288 | 3,749,184 | 3.2 hours | 13.3 days |
| One hub, 5-minute, one year: 288 × 365 = 105,120 rows a year | 288 | 4.8 hub-years | 476 hub-years |

The whole catalog as bulk CSV is "approximately 1 TB compressed", delivered through `s3://gs-catalog-csv/` with an AWS STS role that Grid Status grants **[P]** — [bulk CSV](https://docs.gridstatus.io/developers/bulk-csv-downloads/getting-started.md).

#### How gridstatus reaches each operator

There is no shared protocol. Each class is its own integration. Method counts are mine, from parsing the code with `ast`, 527 in total against eptr2's 234 keys **[P]**. Hosts and environment variables are from the same files.

| Operator | Class, `get_*` count | Hosts it depends on | Key needed | `default_timezone` | Throttle in code |
|---|---|---|---|---|---|
| CAISO | `CAISO` 67 | `oasis.caiso.com/oasisapi` (SingleZip), `www.caiso.com`, `rimspub.caiso.com` | No | US/Pacific | `sleep=5` (4 on wrappers), 3 tries, `sleep *= retry_num`, and on 429 it logs and returns None. Windows of 1D or 31D |
| ERCOT, files | `Ercot` 92 | `www.ercot.com/misapp/servlets/IceDocListJsonWS` to list, `misdownload/servlets/mirDownload` to fetch, dashboards, and `web.archive.org` for one lookup | No | US/Central | None general |
| ERCOT, API | `ErcotAPI` 35 | `api.ercot.com/api/public-reports`, `/api/public-data` (ESR), token from `ercotb2c.b2clogin.com` | Username, password, subscription keys | US/Central | `sleep_seconds=0.2`; on 429 sleeps 10×. Token 3,600 s, page 100,000, 1,000 archive links per call. Dates over 90 days old use `/archive/{emil_id}` |
| PJM | `PJM` 66 | `api.pjm.com/api/v1` (Data Miner 2), `edart.pjm.com`, `emergencyprocedures.pjm.com`, `services.pjm.com` | Yes, or it raises `ValueError` | US/Eastern | Exponential backoff on 429 and read timeouts |
| MISO, open | `MISO` 33 | `public-api.misoenergy.org/api`, `docs.misoenergy.org/marketreports` | No | EST, fixed | None general |
| MISO, API | `MISOAPI` 39 | `apim.misoenergy.org/pricing/v1`, `/lgi/v1` | Subscription keys, comma-separated list allowed | EST | `initial_sleep_seconds=1` |
| NYISO | `NYISO` 28 | `oasis-postings.prod.nysdi.com`, and `mis.nyiso.com` for fuel mix and older files | No | US/Eastern | None general |
| ISO-NE, web | `ISONE` 15 | `www.iso-ne.com/transform/csv`, `static-transform/csv/histRpts`, `/ws`, with a first request to set cookies | No | US/Eastern | None general |
| ISO-NE, API | `ISONEAPI` 41 | `webservices.iso-ne.com/api/v1.1`, HTTP Basic | Username, password | US/Eastern | `sleep_seconds=5`, retries capped at 10, backoff on 429 |
| SPP | `SPP` 39 | `portal.spp.org/file-browser-api`, `marketplace.spp.org`, `pricecontourmap.spp.org/arcgis/rest` | No | US/Central | None general |
| EIA | `EIA` 7 | `api.eia.gov/v2/`, `www.eia.gov/electricity` | Yes | n/a | Pages of 5,000 by `offset` |
| IESO | `IESO` 43 | `reports-public.ieso.ca/public` | No | EST, fixed | Initial jitter |
| AESO | `AESO` 22 | `apimgw.aeso.ca/public`, `ets.aeso.ca` | Yes for the API | America/Edmonton | Timeouts 10 s and 120 s |

Sources **[P]**: [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py), [ercot.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/ercot.py), [ercot_api.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/ercot_api/ercot_api.py), [pjm.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/pjm.py), [miso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/miso.py), [miso_api.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/miso_api.py), [nyiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/nyiso.py), [isone.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/isone.py), [isone_api.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/isone_api/isone_api.py), [spp.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/spp.py), [eia.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/eia.py), [ieso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/ieso.py), [aeso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/aeso/aeso.py)

Other mechanics worth knowing **[P]**:
- `base.py` weakens TLS for the whole process, `DEFAULT_CIPHERS = "ALL:@SECLEVEL=1"`, with the comment "this is needed to make SPP request work. restrict only to SPP" — [base.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/base.py)
- The package bundles certificate chains, because `apim.misoenergy.org` moved to a GlobalSign R46 chain on 2026-10-22 and "every request failed", and `oasis-postings` chains to the same root — [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md), [nyiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/nyiso.py)
- ERCOT's env note reads: "The ERCOT API is geo-restricted." — [.env.template](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/.env.template)

#### What answered from this network

All [L], 2026-11-01, about 18:23 UTC, non-browser client, no credentials. The machine's clock and the baseline suggest Turkey, but I did not verify the exit country. I did not alter the client to get past any block.

| Target | URL | Result |
|---|---|---|
| Grid Status spec | `https://api.gridstatus.io/openapi.json` | 200, 209,198 bytes |
| Grid Status data | `https://api.gridstatus.io/v1/datasets` | 401 `Missing API Key.`, so reachable |
| MISO fuel mix | `https://public-api.misoenergy.org/api/FuelMix` | 200 JSON, `RefId` "01-Nov-2026 - Interval 13:20 EST", `TotalMW` 70151 |
| MISO 5-minute LMP | `https://public-api.misoenergy.org/api/MarketPricing/GetRealTimeFiveMinExPost/Current` | 200, 161,631 bytes, headers `INTERVAL, CPNODE, LMP, MLC, MCC` |
| PUDL parquet | `https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/nightly/out_eia930__hourly_operations.parquet` | 200 on HEAD, 98,063,855 bytes, modified 2026-11-01 08:05 GMT |
| EIA API | `https://api.eia.gov/v2/` | 403 JSON `API_KEY_MISSING`, so reachable |
| EIA-930 file | `https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv` | 403 from Akamai on HEAD, same for `Jan_Jun`, though other `www.eia.gov` pages returned 200 |
| ERCOT web | `https://www.ercot.com/api/1/services/read/dashboards/fuel-mix.json` | 403, "Request unsuccessful. Incapsula incident ID" |
| ERCOT API | `https://api.ercot.com/api/public-reports/` | 403, same Imperva Incapsula page |
| PJM | `https://api.pjm.com/api/v1/da_hrl_lmps?rowCount=1` | 403 from `Server: rdwr` (Radware), before any key check I could see |
| ISO-NE web | `https://www.iso-ne.com/transform/csv/fiveminlmp/current?type=prelim` | 403, 47-byte page |
| ISO-NE API | `https://webservices.iso-ne.com/api/v1.1/hourlylmp/da/final/day/20261031.json` | 401, so reachable |
| SPP | `https://portal.spp.org/file-browser-api/` | Timed out; DNS resolved |
| MISO API | `https://apim.misoenergy.org/pricing/v1/day-ahead/2026-10-31/lmp-expost` | TLS verify failed, self-signed certificate in chain |
| NYISO new host | `https://oasis-postings.prod.nysdi.com/` | TLS verify failed, same error |
| CAISO, NYISO | `oasis.caiso.com`, `www.caiso.com`, `mis.nyiso.com`, `www.nyiso.com` | Local resolver failed on all four; each resolved through `dns.google` |

#### How it normalizes time and columns

- **Time.** Date arguments are "interpreted in the ISO's own local timezone" **[P]** — [README](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/README.md). `_handle_date` localizes a naive date to the class's `default_timezone` — [utils.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/utils.py). Output is timezone-aware local time, typically `Interval Start`, `Interval End`, and `Publish Time` where a publication time exists **[P]**
- **Intervals.** NYISO has an explicit map, for example real-time LMP is `("end", 5)` and day-ahead is `("start", 60)` — [nyiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/nyiso.py). This convention is where bugs live: see the 2026 fixes in the next section
- **Ranges.** `support_date_range` splits a range by a declared frequency, calls the method per chunk and concatenates. It uses its own `date_range_maker` "due to handling of localized timezones" — [decorators.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/decorators.py)
- **Support checks.** `lmp_config` declares, per market, which of `latest`, `today`, `historical` work, and raises `NotSupported` otherwise — [lmp_config.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/lmp_config.py)
- **Market names.** One enum of 15 values, including `REAL_TIME_5_MIN_EX_ANTE`, `REAL_TIME_5_MIN_EX_POST_PRELIM`, `REAL_TIME_5_MIN_EX_POST_FINAL`, `REAL_TIME_HOURLY_PRELIM`, `DAY_AHEAD_HOURLY_EX_POST`, `REAL_TIME_SCED` — [base.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/base.py)
- **LMP columns.** Mapped to `Location`, `Location Type`, `LMP`, `Energy`, `Congestion`, `Loss`, and `GHG` for CAISO (`MCE`, `MCC`, `MCL`, `MGHG`) — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py), [pjm.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/pjm.py)
- **Normalization is shallow by design.** The project calls itself "Minimally processed data fetched directly from ISO and EIA sources", and "consistent column names, timestamp formats, and DST handling" is listed as the hosted product's advantage **[P]** — [README](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/README.md)
- **The unified call is being retired.** v0.37.0 deprecates `get_lmp` on six operators in favour of per-dataset methods "which take only `date`, `end`, and `verbose` and return all locations". It also removed `save_to` and most `"latest"` support on ERCOT **[P]** — [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md)

#### The hosted call pattern

```python
client = GridStatusClient()            # reads GRIDSTATUS_API_KEY
client.list_datasets()
client.get_dataset_metadata("ercot_fuel_mix")
client.get_dataset("ercot_fuel_mix", start="2024-06-01", end="2024-06-02", limit=1000)
```

- Same request over REST: `GET /v1/datasets/{dataset_id}/query` with `start_time`, `end_time`, `publish_time`, `publish_time_start`, `publish_time_end`, `filter_column`, `filter_value`, `filter_operator`, `columns`, `resample_frequency`, `resample_by`, `resample_function`, `timezone`, `limit`, `page`, `page_size`, `cursor`, `return_format` **[P]** — [OpenAPI](https://api.gridstatus.io/openapi.json)
- `gridstatusio` wraps only part of this: `list_datasets`, `get_dataset_metadata`, `get_dataset`, `get_daily_peak_report`, `get_api_usage` **[P]** — [gs_client.py](https://github.com/gridstatus/gridstatusio/blob/409698c85c5726239532c350b66a8f868b4c5dde/gridstatusio/gs_client.py). Constraints, outages, shift factors and block pricing are REST-only
- Beyond the dataset query, the spec has `/block-pricing/{iso}`, `/reports/daily_peak/{iso}`, 18 `/constraints` paths, 7 `/outages` paths including PJM ticket search, `/pricing_locations`, `/csv-exports` **[P]** — [OpenAPI](https://api.gridstatus.io/openapi.json)
- Metadata is richer than eptr2's schema: `primary_key_columns`, `time_index_column`, `publish_time_column`, `subseries_index_column`, `table_type`, `data_frequency`, `publication_frequency`, `number_of_rows_approximate`, `is_in_snowflake`, `status`, `popularity_rank` **[P]** — [gs_client.py](https://github.com/gridstatus/gridstatusio/blob/409698c85c5726239532c350b66a8f868b4c5dde/gridstatusio/gs_client.py)
- Pagination reads from `meta.hasNextPage` and `meta.cursor`, and JSON is streamed from a Postgres server-side cursor **[P]** — [OpenAPI](https://api.gridstatus.io/openapi.json), [Pagination](https://docs.gridstatus.io/developers/concepts/pagination.md). Retries cover 429, 500, 502, 503, 504, connection errors and timeouts, default 5 tries **[P]** — [gs_client.py](https://github.com/gridstatus/gridstatusio/blob/409698c85c5726239532c350b66a8f868b4c5dde/gridstatusio/gs_client.py)
- Docstring drift: `max_retries` says default 4 where the signature says 5, and `use_cursor_pagination` says False where it says True **[P]** — same source

#### CLI and MCP

- **CLI: none shipped.** Neither package has a `[project.scripts]` section **[P]** — [gridstatus pyproject](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/pyproject.toml), [gridstatusio pyproject](https://github.com/gridstatus/gridstatusio/blob/409698c85c5726239532c350b66a8f868b4c5dde/pyproject.toml). The closest thing is a developer script with `list` and `describe`, run from a checkout through `uv run gridstatus/ercot_api/ercot_api.py` **[P]** — [ERCOT API README](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/ercot_api/README.md)
- **MCP: Grid Status runs a hosted server.** Corrected 2026-12-28 from "none found". The address is `https://api.gridstatus.io/mcp`, you sign in with an account, and the page lists 14 tools, including dataset queries and read-only SQL, limited to the data in your plan **[P]** — [Grid Status docs, MCP server](https://docs.gridstatus.io/developers/ai-agents/mcp-server.md). An anonymous call returned 401 **[L]**. No open-source MCP server was found. Older negative results, 2026-11-01 **[L]**: `mcp.gridstatus.io` does not resolve; GitHub `gridstatus/gridstatus-mcp` and `gridstatus/gridstatusio-mcp` return 404; PyPI `gridstatus-mcp` returns 404; npm `gridstatus-mcp` and `@gridstatus/mcp` return 404. The docs index had no MCP entry on that day **[P]** — [docs index](https://docs.gridstatus.io/llms.txt)
- **Agent surface it does have.** `llms.txt`, an `ai-plugin.json` manifest, an RFC 9727 `api-catalog`, a public OpenAPI spec, and a docs question interface **[L]** — [llms.txt](https://gridstatus.io/llms.txt), [ai-plugin.json](https://www.gridstatus.io/.well-known/ai-plugin.json), [api-catalog](https://www.gridstatus.io/.well-known/api-catalog)
- A "Grid Status Labs" early-access programme started 2025-09-25, with no public list of what is in it **[P]** — [changelog](https://docs.gridstatus.io/changelog/september-2025/25-september-release-grid-status-labs.md)

### Inferences
- **eptr2 wraps one API; gridstatus wraps thirteen integrations.** EPİAŞ gives eptr2 one login, one schema style and one rate limit. The US gives a client open JSON APIs, several subscription-key gateways, an Azure B2C token flow, HTTP Basic, ZIP downloads, file browsers, an ArcGIS layer and CSV archives. That difference explains why gridstatus's 527 methods look less uniform than eptr2's 234 keys, and why the company charges for the normalized layer.
- **The US market has an extra layer that Turkey does not need.** eptr2 sits directly on the operator. In the US, the hosted aggregator is a de facto private EPİAŞ: it re-publishes one schema across operators and keeps an archive.
- **For a team outside the US, the aggregator may be the only practical route.** From this network the hosted API, PUDL's S3 bucket and MISO's open API answered, while ERCOT, PJM, ISO-NE web and CAISO did not. I cannot say which refusals are geographic. Tideseed should test from a US egress before designing anything that assumes direct access.
- **Free-tier nodal pulls are not viable.** The 500,000-row Free cap covers hub work, not node work. Node-level research means Professional at least, or going to source.

### Gaps
- Dollar prices for Professional and Enterprise. The chunk has none.
- Grid Status's data licence and redistribution terms. `/terms` did not render without a browser, and the docs state nothing. This is the key commercial question for a Tideseed product built on it.
- Which plan gets which rate tier, and rows per response by plan.
- Why each operator refused this client. I did not test from a US address or with a browser, and I deliberately did not spoof one.
- Per-dataset earliest dates and real freshness of the hosted data. Both need a key.

## How do aggregators represent market runs, IDs, preliminary and final values, price corrections and report versions?

### Takeaway
Most of the real engineering in a US aggregator is here. A single interval can carry an ex-ante price, a preliminary ex-post price, a final price and a correction, and each operator names, stamps and revises these differently. Grid Status solves it with a generic publish-time query, gridstatus exposes each operator's own version scheme, and the 2026 changelog shows these conventions breaking repeatedly in production, including on 2026-11-01, the US fall-back day.

### Cited Findings

#### Which run creates which dataset

Sources **[P]** — [LMP Dataset Overviews](https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md), and code as linked. Operator-specific timing belongs to the per-ISO notes in this folder; this table shows how the aggregator exposes it.

| Operator | Run or process | Hosted dataset | When posted | Status of the value |
|---|---|---|---|---|
| ERCOT | Day-ahead market | `ercot_spp_day_ahead_hourly`, `ercot_lmp_by_bus_dam` | Not stated in these sources | Settlement price |
| ERCOT | SCED, typically every 5 minutes | `ercot_lmp_by_bus`, `ercot_lmp_by_settlement_point` | Each run | Not the settlement price |
| ERCOT | 15-minute settlement point price, from LMPs plus adders | `ercot_spp_real_time_15_min` | After the interval | Settlement price |
| ERCOT | SCED-RTD indicative pass | `ercot_indicative_lmp_by_settlement_point` | Every 5 minutes, next 12 intervals | Forecast |
| NYISO | Real-Time Commitment (RTC), every 15 minutes, ten points over 2 h 15 min ([MST 2.18](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf); 4.4.1.1 says two and a half hours) | `nyiso_lmp_real_time_15_min` | Each run | Advisory beyond the binding start |
| NYISO | Real-Time Dispatch (RTD) | `nyiso_lmp_real_time_5_min` | About 5 minutes; off-interval runs possible | Used in settlement |
| PJM | Real-time 5-minute, all location types | `pjm_lmp_real_time_5_min`. In gridstatus: feed `rt_fivemin_hrl_lmps`, falling back to `rt_unverified_fivemin_lmps` when empty | Verified feed is "delayed ~25 minutes" per the code | `row_is_current` selects the latest version on the first feed |
| PJM | "Settlements Verified" for aggregate and zonal PNodes | `pjm_settlements_verified_lmp_5_min`, `pjm_settlements_verified_lmp_hourly` | Not stated | Used for settlement; no `Bus` location type |
| PJM | IT-SCED | `pjm_lmp_it_sced_5_min` | Each run | Ties and interfaces only |
| CAISO | Fifteen Minute Market: second interval of each RTUC run | `caiso_lmp_real_time_15_min` | About 7.5, 22.5 and 37.5 minutes into the hour, and 7.5 before the first hour | Tariff timing, quoted in the guide |
| CAISO | Real-time dispatch | `caiso_lmp_real_time_5_min` | Not stated | Includes real-time balancing market locations |
| MISO | Day-ahead | `miso_lmp_day_ahead_hourly_ex_ante`, then `_ex_post` | Ex-ante early afternoon of the prior day, ex-post several hours later | Two pre-delivery prices |
| MISO | SCED, then SCED-Pricing | `miso_lmp_real_time_5_min_ex_ante`, `_ex_post_prelim`, `_ex_post_final` | Final "in three days following the market day" per the guide | Final is settled |
| ISO-NE | Real-time | `isone_lmp_real_time_5_min_prelim`, `_final`; hourly `_prelim`, `_final` | Prelim near real time | Client default moved to `_prelim` in 0.13.0, 2025-07 |
| SPP | Real-time, day-ahead, and WEIS | `spp_lmp_real_time_5_min`, `spp_lmp_real_time_by_bus`, `spp_lmp_day_ahead_hourly`, `spp_lmp_real_time_weis` | Not stated | Bus data separate from settlement locations |
| IESO | Market Renewal, since 2025-05-01 | Day-ahead and real-time LMPs, plus the Ontario Zonal Price | Day-ahead about 13:30 ET | ONZP is load-weighted and province-wide |

#### Price corrections, resettlement and versions

| Operator | Mechanism visible in the data | Source |
|---|---|---|
| ERCOT | Separate correction reports, not a rewrite. Rows carry `Price Correction Time`, `SPP Original`, `SPP Corrected`; LMP variants add `SCED Timestamp`, `LMP Original`, `LMP Corrected`. `published_after` skips what is already ingested. Retry files appear as `SPPHLZNP6905_retry_20230608_1545_csv`, and the document code must tolerate them | [P] [ercot.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/ercot.py) |
| ERCOT | Hosted separates `ercot_spp_real_time_price_corrections` and `ercot_spp_day_ahead_price_corrections` | [P] [guide](https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md) |
| ERCOT | Supplemental files can replace a disclosure months later: an April 10, 2026 file corrects Resource AS Offers for December 5, 2025 to February 2, 2026 | [P] [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md) |
| CAISO | OASIS report group `PRC_CORR_GRP` summarizes each corrected interval: trade date, market, hour ending, interval, method, reason, `Report Generated`. "A correction is typically generated several days to two weeks after the trade date" | [P] [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py) |
| CAISO | A report version is a request parameter, pinned per dataset in code, for example `"version": 12` on `schedule_by_tie` | [P] [caiso_constants.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso_constants.py) |
| PJM | Rows are versioned in place: gridstatus sets `row_is_current=TRUE` to get the latest. `rt_fivemin_hrl_lmps` falls back to `rt_unverified_fivemin_lmps` when empty, and that feed does not support `row_is_current` | [P] [pjm.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/pjm.py) |
| MISO | Separate files by status: `{date}_rt_lmp_prelim.csv` and `{date}_rt_lmp_final.csv` on `docs.misoenergy.org`, and `prelim_or_final` on the keyed API | [P] [miso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/miso.py), [miso_api.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/miso_api.py) |
| ISO-NE | Status in the URL or dataset name, `type=prelim` | [P] [isone.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/isone.py) |
| FERC EQR | "Past filings may be revised, sometimes even years after their initial submission" | [P] [PUDL EQR page](https://catalystcoop-pudl.readthedocs.io/en/nightly/data_sources/ferceqr.html) |

**Resettlement is not in these aggregators.** They carry prices, load and operations, not settlement statements. None of the 40 paths in the hosted spec concerns settlement charges **[P]** — [OpenAPI](https://api.gridstatus.io/openapi.json), though a dataset behind `/datasets` could, and I could not list those without a key. The nearest trace is ERCOT's `get_hourly_load_post_settlements` **[P]** — [ercot.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/ercot.py). Validating charges and disputes is sold as workflow software, for example PowerCore **[P, vendor claim]** — [PowerCore](https://www.yesenergy.com/products/powercore). So a price correction is visible, while a resettled charge generally is not. Turkey differs here: GDDK is published (`ra-sum`, `ra-meters`), per the [baseline](00-baseline-eptr2.md).

Hosted publish-time grammar **[P]** — [Publish Time](https://docs.gridstatus.io/developers/concepts/publish-time.md), [OpenAPI](https://api.gridstatus.io/openapi.json). The dataset must have a `publish_time_column`:

| `publish_time=` | Returns |
|---|---|
| `latest_report` | Only the most recently published report |
| `latest` | For each operating time, the most recent value |
| ISO timestamp | The report published at exactly that time |
| `latest_before` | Latest with `publish_time <= operating_time`. Needed because "some forecasts are published after the operating time they are forecasting for" |
| `latest_before:-6 hours` | Latest with `publish_time <= operating_time + offset` |
| `latest_before:-1 day@10:30:00` | Latest at or before 10:30 on the prior day; use `timezone=market` so the cut-off follows the market's clock |
| `window:-24 hours` | All vintages between the offset and the operating time |

Worked example, illustrative, for operating hour 2024-01-02 14:00 UTC:
- `latest_before:-6 hours`: cut-off 08:00 UTC the same day, so a 07:30 forecast wins over an 08:30 one.
- `latest_before:-1 day@10:30:00` with `timezone=America/Chicago`: cut-off 10:30 Central on 2024-01-01, the honest input for a day-ahead backtest.
- `latest`: returns the last revision, which leaks hindsight into a backtest.

Quality tooling **[P]**:
- `/datasets/{id}/audit` returns per market date `number_of_datapoints`, unique time values, unique subseries values and unique publish times — [OpenAPI](https://api.gridstatus.io/openapi.json)
- `/dataset-updates/{id}` lists "all updates that have occurred in chronological order" — same source

#### How IDs are defined and change over time

| Operator | Identifier | Lifecycle | Source |
|---|---|---|---|
| PJM | Numeric `pnode_id`; the `pnode` feed has `effective_date`, `termination_date`, `pnode_type`, `pnode_subtype`, `voltage_level`, `zone` | "PJM publishes one row per effective-date window". Nodes retire. gridstatus used to inner-merge on active nodes, so "any node retired after a delivery date lost its entire history". After the fix one historical hour returns 13,018 nodes, not 11,681 | [P] [pjm.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/pjm.py), [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md) |
| ERCOT | Names; `HB_` hub, `LZ_` load zone, `DC_` DC tie, `LZEW` and `LZ_DCEW` energy-weighted. Unknown names default to Resource Node. Over 18,000 buses against under 1,000 settlement points, end 2024 | Mapping from the settlement point list. Hubs and zones exist only in settlement point data, not bus data | [P] [ercot.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/ercot.py), [guide](https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md) |
| NYISO | `PTID` numeric. Prices only at reference bus, zones, external interfaces and generators, not buses | Smallest row count of the US LMP datasets | [P] [nyiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/nyiso.py), [guide](https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md) |
| ISO-NE | Location ID and name; `.H.INTERNAL_HUB` is 4000 | Not read | [P] [isone.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/isone.py) |
| CAISO | Text node IDs, for example `TH_NP15_GEN-APND` | Not read | [P] [docs](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/docs/lmp.md) |
| MISO | `CPNODE` text, for example `SIGE.CIN` | Not read | [L] [public API](https://public-api.misoenergy.org/api/MarketPricing/GetRealTimeFiveMinExPost/Current) |
| Grid Status | Own `gs_entity_id` per pricing location and constraint. `/pricing_locations` filters by `isos`, `zones`, `status`, `location_types`, `has_geo_data`; `/pricing_locations/nearby` takes latitude and longitude | Retired status added to search 2025-10-16 | [P] [OpenAPI](https://api.gridstatus.io/openapi.json), [docs index](https://docs.gridstatus.io/llms.txt) |
| EIA-930 | Balancing authority codes, subregions | EIA added `BHBA` and `SWPW` on 2026-06-22, per gridstatus | [P] [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md) |

#### Calculations the aggregators do

**1. NYISO sign flip.** "a negative congestion component results in a higher LMP value", so Grid Status flips it to keep LMP = Energy + Congestion + Loss **[P]** — [guide](https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md). In code: `df["Congestion"] *= -1`, then `df["Energy"] = (df["LMP"] - df["Loss"] - df["Congestion"]).round(2)` **[P]** — [nyiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/nyiso.py). Illustrative: raw LMP 40.00, Loss 1.00, Congestion −5.00 becomes Congestion +5.00 and Energy 34.00. Any join of raw NYISO files to hosted data must undo this.

**2. MISO energy is derived.** `df["Energy"] = df["LMP"] - df["Loss"] - df["Congestion"]` **[P]** — [miso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/miso.py). Live, interval 2026-11-01 13:20 EST **[L]** — [public API](https://public-api.misoenergy.org/api/MarketPricing/GetRealTimeFiveMinExPost/Current):

| CPNODE | LMP | MLC | MCC | Energy = LMP − MLC − MCC |
|---|---:|---:|---:|---:|
| SIGE.CIN | 27.50 | 0.61 | 0.00 | 26.89 |
| SIGE.DUFF | 27.37 | 0.48 | 0.00 | 26.89 |
| SIGE.FOWLR | 26.89 | 0.00 | 0.00 | 26.89 |

All three give the same 26.89, which is what a single system energy price with no congestion should produce.

**3. PJM unverified 5-minute energy.** That feed has no energy column, so `system_energy_price_rt = total_lmp_rt − congestion_price_rt − marginal_loss_price_rt` **[P]** — [pjm.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/pjm.py)

**4. ERCOT congestion is a proxy.** ERCOT's data has "lack of LMP components"; Grid Status shows congestion as the price at a location minus the hub, and "ERCOT ignores losses" **[P]** — [guide](https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md). Illustrative: node 35.00, hub 30.00, proxy +5.00. This is not an operator figure.

**5. ERCOT's capped and uncapped pair.** Since 2026-08-28 (NPRR1290, NPRR1323) files carry `CappedLMP` and uncapped values. The two "differ only when the price would exceed the Value of Lost Load" **[P]** — [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md)

**6. Block pricing.** `/block-pricing/{iso}` gives "the time-weighted average price for the block" per day plus `MTD` and month columns, with `pct_change` against the prior period and day-ahead, real-time and DART dataset IDs **[P]** — [OpenAPI](https://api.gridstatus.io/openapi.json). DART means day-ahead minus real-time, a spread with no Turkish equivalent as a published series.

**7. Shift factors are estimated.** `/constraints/.../shift-factors` reads a ClickHouse table `linear_estimated_shift_factors` and aggregates with mean, max, min or median **[P]** — [OpenAPI](https://api.gridstatus.io/openapi.json). So these are Grid Status's estimates, not operator values.

**8. Pull-cost arithmetic.**
- CAISO, one year in 31-day windows: 12 requests at 5 s sleep = at least 60 s before transfer time **[P for parameters]** — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py)
- EIA, one hourly series for a year: 8,760 rows at the 5,000-row maximum = 2 pages **[P]** — [EIA docs](https://www.eia.gov/opendata/documentation.php)
- PJM before the archive date (186 days for 5-minute, 731 for hourly): location filters stop working server-side, so all data downloads first **[P]** — [pjm.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/pjm.py), [decorators.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/decorators.py)

#### Time zone and daylight saving traps, from the 2026 fixes

All **[P]** — [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md), unless noted.

| Operator | What went wrong | Lesson |
|---|---|---|
| MISO | Real-time 5-minute intervals were 5 minutes late, since MISO labels each interval by its end | Check every feed's stamp convention |
| MISO | Runs on fixed EST all year **[P]** — [miso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/miso.py). Live label 13:20 EST at about 18:20 UTC, which is 12:20 Central after fall-back **[L]** | Its label equals Central time only in summer |
| NYISO | Real-time limiting constraints were 5 minutes late. Maintainers proved it from 108 of 109 isolated cases matching LBMP congestion | Stamps can be validated against another dataset |
| NYISO | A 5-minute RTD row mislabelled as 15-minute RTC gave intervals like 05:25–05:40 | Check grid alignment |
| PJM | Data Miner reads an EPT time in the repeated hour as standard time, so a request at 1:00 EDT returned the 1:00 EST hour | Filter in UTC. Two EPT-only fields remain |
| PJM | Data Miner "can keep answering a query it has served before with the result set it computed at the time", so a pull could mix old and new. The client now uses explicit `startRow`, random page sizes, a double read, and `DataMinerSnapshotMismatch`. Seen after the 2026-09-15 bus model update | Never trust `next` links |
| SPP | 2026-11-01 was a 25-hour day. Adding 24 hours to midnight ended the day at 23:00 CST | Use next local midnight |
| SPP | On fall-back, 5-minute files for the first 1 AM hour have no suffix and the second hour's end in `d` (`0100d` to `0155d`). The hourly file published in the second 1 AM hour is named `0200`, and the 2 AM one `0200d` | File names cannot be derived from clock time |
| ERCOT | `Hour Ending` strings with `*` mark the repeated hour **[P]** — [ercot.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/ercot.py). `DSTFlag` was renamed `RepeatedHourFlag` from 2026-09-01. One report lists hour ending 1 four times on 2026-11-01 | Column names change with market rules |
| ERCOT | Comment in code: "ERCOT may get the timezone offset wrong in the PublishDate" during the repeated hour **[P]** — same source | Do not trust `PublishDate` in that hour |
| CAISO | The curtailment report stepped from midnight in UTC, leaving points an hour off local midnight | Same class of bug |
| AESO | Class moved to `America/Edmonton`: Alberta stays on UTC−6 year-round from 2026-11-01, and `pytz>=2026.3` is now required | A tz database update can be a hard dependency. Checked in gridstatus only |
| CAISO | An unquoted newline in OASIS `PRC_CORR_GRP` made any range including trade date 2026-10-13 raise from 2026-10-23 | Corrections feeds break too |

On 2026-11-01 itself, the head commit is "Handle ERCOT RUC run timestamps during the repeated hour (#978)", pushed at 17:50 UTC **[L]** — [GitHub API](https://api.github.com/repos/gridstatus/gridstatus/commits/main).

Row count on a fall-back day, mine: 25 hours gives 300 five-minute intervals and 100 fifteen-minute intervals, against 288 and 96.

#### Retention and file traps

- NYISO: mis.nyiso.com stopped updating the load forecast and behind-the-meter files in October 2026, and gridstatus moved to `oasis-postings` **[P]** — [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md)
- ERCOT: the Native_Load 2026 ZIP has a central directory that disagrees with its local headers, so gridstatus falls back to the local header's CRC **[P]** — [utils.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/utils.py)
- ERCOT API: the 90-day switch to the archive route "seems to vary per dataset" **[P]** — [ercot_api.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/ercot_api/ercot_api.py)
- OASIS returns an XML ZIP instead of a CSV when no data exists, so success is not HTTP 200 alone **[P]** — [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py)

### Inferences
- **Versioning is the sharpest difference from EPTR.** In Turkey, PTF freezes at 14:00 and SMF after a 4-hour reconciliation, and later money moves through GDDK without rewriting the price (baseline). In the US, the published price itself may be corrected days to weeks later. An EPTR-style pipeline that stores one value per hour would be wrong by design.
- **Turkish mapping, my judgement, eptr2 keys from the baseline:**

| US concept | Nearest Turkish term | eptr2 key | Fit |
|---|---|---|---|
| Day-ahead LMP or SPP | PTF | `mcp` | Good, but national against nodal |
| Ex-ante vs ex-post day-ahead (MISO) | K.PTF vs PTF | `interim-mcp`, `mcp` | Partial |
| Real-time LMP | SMF | `smp` | Weak: SMF has no location and is a stack lookup |
| ERCOT 15-minute settlement point price | Pozitif, Negatif Dengesizlik Fiyatı | `mcp-smp-imb` | Role only: the price deviations settle at |
| Price correction ledger | GDDK | `ra-sum`, `ra-meter-volumes-*` | Role only: GDDK corrects settlement, not the price |
| Binding constraints, shift factors | Kısıt Maliyeti, 0 and 1 kodlu talimatlar | `congestion-cost`, `bpm-up`, `bpm-down` | Weak |
| Outage tickets | PMS | `mms` | Good |
| Load forecast vintages | Yük Tahmin Planı | `load-plan` | Partial: one version only |
| Unit-level offers (ERCOT 60-day disclosure) | None; aggregate curve only | `supply-demand` | Weak |
| FTR or CRR auctions | None; no locational price | None | None |
- **The hosted `publish_time` grammar is worth copying,** not its data. An as-of query is the single most useful idea here for any Tideseed tool, including eptr2 itself for `kgup-v1`, `kgup` and `kudup`.
- **The changelog is the best free source on US market data quality.** It records, with dates, every convention that broke. Reading it is cheaper than discovering these failures in production.

### Gaps
- Exact posting times per run, which I took only from what these aggregator sources state. The per-ISO notes should override this table.
- How PJM's `version_nbr` behaves row by row. The grep showed `row_is_current` handling only.
- Whether corrections in hosted datasets overwrite the base row, or appear only in the correction dataset. The docs do not say and I could not query without a key.
- Which public resettlement data each operator publishes. The per-ISO notes should cover this; I saw none through the aggregators.
- How Grid Status assigns `gs_entity_id` when an operator renames a node.

## What other open projects matter, and which are maintained as of 2026?

### Takeaway
PUDL is the one other project of real weight, and it now ships an agent skill, but it covers regulatory and operational filings, not ISO prices. Open Grid Emissions is active and built on PUDL. pyiso is effectively dead, EIA clients are small and mostly stale, and single-ISO packages are thin, so gridstatus has no live open-source rival in the same niche.

### Cited Findings

#### Maintenance status, all **[L]** on 2026-11-01

| Project | Stars | Licence | Last push | Latest package | Verdict |
|---|---:|---|---|---|---|
| [gridstatus](https://github.com/gridstatus/gridstatus) | 452 | BSD-3-Clause | 2026-11-01 | 0.37.0, 2026-10-23 | Active |
| [gridstatusio](https://github.com/gridstatus/gridstatusio) | 56 | BSD-3-Clause | 2026-10-15 | 0.16.1, 2026-10-15 | Active |
| [PUDL](https://github.com/catalyst-cooperative/pudl) | 612 | MIT, data CC-BY-4.0 | 2026-11-01 | v2026.10.0 on GitHub, 2026-10-14; PyPI stuck at 2025.12.1 | Active, monthly |
| [pudl-archiver](https://github.com/catalyst-cooperative/pudl-archiver) | 18 | MIT | 2026-10-29 | n/a | Active |
| [ferc-xbrl-extractor](https://github.com/catalyst-cooperative/ferc-xbrl-extractor) | 17 | MIT | 2026-10-27 | 1.11.2, 2026-10-15 | Active |
| [open-grid-emissions](https://github.com/singularity-energy/open-grid-emissions) | 94 | MIT, data CC-BY-4.0 | 2026-10-30 | Not on PyPI | Active |
| [pyiso](https://github.com/WattTime/pyiso) | 253 | Unclear on GitHub; Apache on PyPI | 2024-02-02 | 0.4.0, 2017-11-06 | Stale, not archived |
| [gridemissions](https://github.com/jdechalendar/gridemissions) | 42 | MIT | 2024-07-25 | 0.1.10, 2024 | Stale |
| [myeia](https://pypi.org/project/myeia/) | Not captured | MIT | Not captured | 0.4.8, 2025-05-16 | Quiet for 17 months |
| [eiapy](https://pypi.org/project/eiapy/) | Not captured | MIT | Not captured | 0.1.6, 2022-02-18 | Stale |
| [pyEIA](https://pypi.org/project/pyeia/) | Not captured | BSD-3-Clause | Not captured | 0.1.6, 2022-01-26 | Stale |
| [eia-client](https://pypi.org/project/eia-client/) | Not captured | Not stated | Not captured | 0.4.1, 2023-07-17 | Stale |
| [EIA-python](https://github.com/mra1385/EIA-python) | 62 | None stated | 2022-02-14 | `eia-python` 1.22, 2018-07-23 | Stale |
| [eia (R)](https://github.com/leonawicz/eia) | 52 | Other | 2025-06-20 | n/a | R, quiet |
| [ercot](https://pypi.org/project/ercot/) | n/a | None | n/a | 0.1.2, 2026-04-20; three releases that day | Unproven |
| [pycaiso](https://pypi.org/project/pycaiso/) | Not captured | Not stated | Not captured | 0.2.7, 2021-07-11 | Stale |
| [watttime](https://github.com/watttime/watttime-python-client) | 12 | MIT | 2026-10-27 | 1.4.0, 2026-07-02 | Active, carbon signal only |

Sources: [GitHub API](https://api.github.com/repos/catalyst-cooperative/pudl), [PyPI JSON](https://pypi.org/pypi/pyiso/json).

- The PyPI `ercot` package's homepage is the placeholder `github.com/yourusername/ercot`, its author is given only as "Jeff", and it needs the user's ERCOT credentials **[L]** — [PyPI](https://pypi.org/pypi/ercot/json). That is thin provenance for a package that handles a login.
- Names that are not energy packages despite looking so: PyPI `pjm` ("Manage stuff"), `miso` (particle classification), `spp`, `pyoasis`, `pudl` (Active Directory) **[L]** — [PyPI](https://pypi.org/pypi/pudl/json). Import confusion is a real risk.
- Exact-name 404s on PyPI: `pyercot`, `ercot-api`, `caiso`, `pjm-api`, `nyiso`, `isone`, `isodart`, `nyisotoolkit`, `gridstatus-mcp`, `eia-mcp`, `ercot-mcp`, `energy-mcp` **[L]**. Tested as `https://pypi.org/pypi/<name>/json`. npm: `gridstatus-mcp`, `eia-mcp`, `ercot-mcp`, `mcp-server-eia`, `gridtracker-mcp` **[L]**, tested as `https://registry.npmjs.org/<name>`. These are exact names only, so they prove little about differently named projects.
- The brief's `pnnl/ISO-DART` returned 404 under three spellings **[L]** — [GitHub API](https://api.github.com/repos/pnnl/ISO-DART), so I could not assess it.
- Comparators outside the US, for scale: `entsoe-py` 0.8.1, 2026-09-04, 92 releases; `openelectricity` 0.12.0, 2026-10-07, for Australia **[L]** — [PyPI](https://pypi.org/pypi/entsoe-py/json), [PyPI](https://pypi.org/pypi/openelectricity/json)

#### Card: PUDL (Public Utility Data Liberation)

| Field | Value |
|---|---|
| Name, operator | PUDL, by Catalyst Cooperative **[P]** — [README](https://github.com/catalyst-cooperative/pudl) |
| URL | [Data Viewer](https://data.catalyst.coop/), [Data Access](https://catalystcoop-pudl.readthedocs.io/en/nightly/data_access.html) |
| Covers | "over 300 tables from over a dozen different datasets" **[P]** — [Data Viewer](https://data.catalyst.coop/). Sources include EIA-860, 861, 923, 930, 176, 191, EPA CEMS, FERC Forms 1, 2, 6, 60, 714, FERC EQR, GridPath RA Toolkit, NREL ATB, USDA RUS 7 and 12, SEC 10-K, VCE RARE **[P]** — [Data Access](https://catalystcoop-pudl.readthedocs.io/en/nightly/data_access.html) |
| Scope | US |
| Price granularity | No ISO LMPs: "LMP" appears zero times in the release notes **[P]** — [release notes](https://raw.githubusercontent.com/catalyst-cooperative/pudl/main/docs/release_notes.rst). EQR holds contract and transaction prices |
| History | EIA-930 2015H2 to 2026H2 **[P]** — [EIA-930 page](https://catalystcoop-pudl.readthedocs.io/en/nightly/data_sources/eia930.html). EQR 2013Q3 to 2026Q2 **[P]** — [EQR page](https://catalystcoop-pudl.readthedocs.io/en/nightly/data_sources/ferceqr.html) |
| Delay | Nightly builds, plus stable releases about monthly in 2026 **[P]** — [release notes](https://raw.githubusercontent.com/catalyst-cooperative/pudl/main/docs/release_notes.rst). Nightly parquet stamped 2026-11-01 08:05 GMT **[L]** |
| Access | Open, no key |
| Interface | Parquet (primary), DuckDB (`pudl.duckdb`, 9 GB), SQLite; Data Viewer, Kaggle, S3, Zenodo **[P]** — [Data Access](https://catalystcoop-pudl.readthedocs.io/en/nightly/data_access.html) |
| Authentication | None: `aws s3 ls --no-sign-request s3://pudl.catalyst.coop/` **[P]** — same source |
| Rate limits | None stated |
| Licence | Code MIT, data CC-BY-4.0 **[P]** — [README](https://raw.githubusercontent.com/catalyst-cooperative/pudl/main/README.rst) |
| Python | `catalystcoop.pudl` for the pipeline; "No PUDL Python package required" to read the data **[P]** — [SKILL.md](https://raw.githubusercontent.com/catalyst-cooperative/agent-skills/main/skills/pudl/SKILL.md) |
| Traps | Bucket name has a dot, so DuckDB needs `URL_STYLE 'path'` or TLS fails. EIA-930 hourly tables are Parquet-only, "not browsable online" **[P]** — [Data Access](https://catalystcoop-pudl.readthedocs.io/en/nightly/data_access.html), [EIA-930 page](https://catalystcoop-pudl.readthedocs.io/en/nightly/data_sources/eia930.html) |

Inner workings **[P]**:
- Three layers: raw archives on Zenodo with DOIs through `pudl-archiver`, so that if an agency deletes a file "the data processing pipeline will still have access", then the pipeline, then outputs — [README](https://raw.githubusercontent.com/catalyst-cooperative/pudl/main/README.rst)
- Naming: `core_` and `out_` table prefixes, with `out_` recommended — [Data Access](https://catalystcoop-pudl.readthedocs.io/en/nightly/data_access.html)
- Demand imputation for EIA-930 and FERC-714 uses a tensor-completion method, made deterministic in a 2026 release — [release notes](https://raw.githubusercontent.com/catalyst-cooperative/pudl/main/docs/release_notes.rst)
- FERC EQR: "sellers report transactions and their contractual terms on timescales ranging from 5-minutes in real-time spot markets, up to multi-year PPAs". Tables: `core_ferceqr__contracts`, `__transactions`, `__quarterly_identity`, `__quarterly_index_pub`. Download size 120,570 MB. Because the raw set is about 100 GB it cannot go on Zenodo, and "every new snapshot we take overwrites the previous one" — [EQR page](https://catalystcoop-pudl.readthedocs.io/en/nightly/data_sources/ferceqr.html)
- PUDL's own note: EQR is "particularly valuable in regions like the intermountain west and southeastern US" that lack organized markets — [EQR page](https://catalystcoop-pudl.readthedocs.io/en/nightly/data_sources/ferceqr.html)

**PUDL Agent Skill.** `catalyst-cooperative/agent-skills`, MIT repo, skill licence CC-BY-4.0, described as "experimental", last updated 2026-08-15, covering discovery of tables, column meanings, data-quality caveats and Parquet loading. It names Claude Code, OpenCode and Pi as users **[P]** — [README](https://raw.githubusercontent.com/catalyst-cooperative/agent-skills/main/README.md), [SKILL.md](https://raw.githubusercontent.com/catalyst-cooperative/agent-skills/main/skills/pudl/SKILL.md), [Data Access](https://catalystcoop-pudl.readthedocs.io/en/nightly/data_access.html)

#### Card: EIA Open Data API and EIA-930

| Field | Value |
|---|---|
| Operator | US Energy Information Administration |
| URL | [Documentation](https://www.eia.gov/opendata/documentation.php), base `https://api.eia.gov/v2/` |
| Covers | Federal energy statistics. EIA-930: hourly demand, day-ahead demand forecast, net generation, by energy source from 2018-07-01, subregion demand for some BAs, interchange **[P]** — [PUDL EIA-930 page](https://catalystcoop-pudl.readthedocs.io/en/nightly/data_sources/eia930.html) |
| Scope | Lower 48 balancing authorities for EIA-930 |
| Price granularity | None in EIA-930. ICE hub data is republished for seven major hubs, updated biweekly **[P]** — [EIA wholesale](https://www.eia.gov/electricity/wholesale/) |
| History | EIA-930 from 2015H2 **[P]** — [PUDL](https://catalystcoop-pudl.readthedocs.io/en/nightly/data_sources/eia930.html) |
| Publication delay | Not established. I could not open the files or query without a key |
| Access | Free key by email registration **[P]** — [docs](https://www.eia.gov/opendata/documentation.php). No key returns 403 `API_KEY_MISSING` **[L]** |
| Interface | REST; JSON, XML; six-month CSV files |
| Authentication | `api_key=` query parameter on every call **[P]** — [docs](https://www.eia.gov/opendata/documentation.php) |
| Rate limits | 5,000-row maximum per call **[P]** — [docs](https://www.eia.gov/opendata/documentation.php). I found no published request rate |
| Licence | Not read |
| Python | `gridstatus.EIA` is the maintained route; `myeia` next |
| Traps | Each hourly dataset has "their own ragged reporting edge" **[P]** — [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md). Six-month files refused this client **[L]** |

EIA-930 demand is a calculation: a BA takes metered net generation and subtracts metered net interchange **[P]** — [PUDL](https://catalystcoop-pudl.readthedocs.io/en/nightly/data_sources/eia930.html). Illustrative: 1,000 MWh generated, 100 MWh net exported, demand 900 MWh. Generators on the distribution system, such as rooftop solar, are "typically not included", so EIA-930 load is not the same as settled load **[P]** — same source.

#### Card: Open Grid Emissions

| Field | Value |
|---|---|
| Operator | Singularity Energy **[P]** — [README](https://raw.githubusercontent.com/singularity-energy/open-grid-emissions/main/README.md) |
| URL | [Download page](https://singularity.energy/open-grid-emissions) |
| Covers | Hourly, monthly and annual generation, GHG and air pollution by balancing authority, plus generator data **[P]** — same sources |
| History | 2005 to 2025, contiguous US, Alaska and Hawaii **[P]** — [README](https://raw.githubusercontent.com/singularity-energy/open-grid-emissions/main/README.md) |
| Delay | Annual: EIA inputs come in the autumn after year-end; 2025 data published September 2026 **[P]** — same source |
| Access | Open download; dataset CC-BY-4.0 **[P]** — [download page](https://singularity.energy/open-grid-emissions) |
| Price granularity | None |
| Interface, authentication, rate limits | File download with no login on the page I read; no API or rate limit stated **[P]** — [download page](https://singularity.energy/open-grid-emissions) |
| Python | Pipeline only, `uv run python data_pipeline.py --year 2025`; depends on PUDL **[P]** — [README](https://raw.githubusercontent.com/singularity-energy/open-grid-emissions/main/README.md) |
| Traps | Methodology docs URL in the README returned 404 **[L]** — [docs](https://docs.singularity.energy/docs/open-grid-emissions) |

#### pyiso

README still advertises Travis CI and "powers the WattTime API", and its changelog ends at 0.4.0 **[P]** — [README](https://raw.githubusercontent.com/WattTime/pyiso/master/README.md).

### Inferences
- **Two open stacks, and they do not overlap.** gridstatus is market data: prices, load, forecasts. PUDL is filing data: plants, ownership, costs, emissions, contracts. A serious US analyst uses both. Turkish parallel: gridstatus is the EPTR side, and PUDL is what you would get if someone normalized EMRA and TEİAŞ filings. I know of no such Turkish project, though I did not look for one.
- **FERC EQR is the most underrated source here.** Turkey publishes bilateral quantity but no price (`bi-long`, `bi-short`). The US publishes seller-reported contract terms and transactions with prices, quarterly. It has no EPTR equivalent, and PUDL has done the hard work of making it usable.
- **Turkish mapping of the open datasets, my judgement, eptr2 keys from the baseline:**

| US dataset | Nearest Turkish data | eptr2 key | Note |
|---|---|---|---|
| EIA-930 hourly operations | Gerçek Zamanlı Üretim, Tüketim, Yük Tahmin Planı | `rt-gen`, `rt-cons`, `load-plan` | EIA-930 has no plant detail; EPTR does |
| EIA-860 generators | Lisanslı Santral Yatırımları, Santral Listesi | `lic-pp-list`, `pp-list` | |
| EIA-923 generation and fuel | UEVM | `uevm` | Monthly fuel has no Turkish equivalent |
| FERC Form 714 | UEÇM, Talep Tahmini | `uecm`, `long-term-demand-forecast` | Annual filing |
| FERC EQR | İkili Anlaşma Miktarları | `bi-long`, `bi-short` | Turkey has quantity only, no price |
| EPA CEMS, Open Grid Emissions | None found | None | |
| Interconnection queues | None on EPTR | `lic-pp-list` is the nearest | Different stage of a project |
- **gridstatus has no rival, which is a single-vendor risk.** The only maintained multi-ISO open client belongs to a company selling the hosted alternative. Its README calls out that support is "primarily focused on hosted API users". The BSD licence protects a fork, but not the maintenance effort.

### Gaps
- `NYISOToolkit` and `pjm_dataminer` both exist (HTTP 200 on their GitHub pages **[L]**), but the GitHub API limit stopped me reading their dates. The same applies to the repo rows marked "Not captured".
- Discovery of other single-ISO packages. Without search I checked only names I could guess.
- ISO-DART's current home, if it has one.
- EIA's request rate limit and data terms.

## What do professionals pay for, what does each vendor add, and at what price level?

### Takeaway
Professionals pay for what free portals lack: proprietary sensor data, deep vintaged history, curated infrastructure and project pipelines, forecasts, settlement workflow, benchmarks and PPA prices. **I could not establish a price level for any vendor.** None publishes a list price on the pages I could read, and that part of the question needs a search or a sales call.

### Cited Findings

Figures are vendor claims read on 2026-11-01 **[P, vendor claim]**. This table is a shortened card: history depth, publication delay, rate limits, data terms and Python clients are left out because these pages do not state them, except where named below.

| Vendor | Product | What the free portals lack | Delivery | Price evidence |
|---|---|---|---|---|
| **Yes Energy** | [PowerSignals](https://www.yesenergy.com/products/power-signals) | 90,000+ nodes, 9 ISOs/RTOs, 8,400 data series, FTR view | Web | Demo only |
| | [DataSignals](https://www.yesenergy.com/products/datasignals) | 750,000+ collections a day, 175M+ rows a day, 3.5+ TB, 15+ years; "consistent vintaging of time-series data, forecasts, and revisions" | API, Snowflake (DataSignals Cloud) | Demo only |
| | [QuickSignals](https://www.yesenergy.com/products/quick-signals) | 1,000+ indicators, low-latency alerts | Web | Demo only |
| | [Live Power](https://www.yesenergy.com/products/live-power) | 60-second generation, transmission and load data from "a proprietary sensor network", 600 GW monitored, 7 ISOs | Web | Demo only |
| | [Infrastructure Insights](https://www.yesenergy.com/products/infrastructure-insights) | 49,000+ generation projects, 6,800+ planned lines, 8,300+ planned substations, 2,500+ large-load projects, analyst-validated | Web | Demo only |
| | [PowerCore](https://www.yesenergy.com/products/powercore) | Bid-to-bill: bidding, scheduling, settlements, contract billing. "$9B+ gross settled and validated annually for a typical large IOU", 6,100+ disputes a year | Software | Demo only |
| | [EnCompass](https://www.yesenergy.com/products/encompass), [GridSite](https://www.yesenergy.com/products/grid-site) | Capacity expansion and production cost modelling (66 clients, 17 states), long-term price forecasts for siting | Software | Demo only |
| | [Yes Energy AI](https://www.yesenergy.com/solutions/yes-energy-ai) | "semantic context layer", evaluations, and "a secure Model Context Protocol (MCP) connection" | MCP, own agents | Demo only |
| **Hitachi Energy** | [Market Insights, "currently known as Velocity Suite"](https://www.hitachienergy.com/products-and-solutions/energy-portfolio-management/market-intelligence-services/velocity-suite) | "30+ years and 3,000+ sources"; geospatial links between assets, lines, substations, queues, prices, basis spreads, load | Cloud app | Live agent, no price |
| **Wood Mackenzie** | [Lens Power & Renewables](https://www.woodmac.com/lens/power/), [Power Trading Analytics](https://www.woodmac.com/industry/power-and-renewables/) | Congestion, curtailment risk, next-day load and price forecasts, supply stack, "Real-time generation and transmission monitoring" | Lens, "Lens Direct - API" | Demo only |
| **Argus** | [Argus US Electricity](https://www.argusmedia.com/en/solutions/products/argus-us-electricity) | Physical price assessments at 25+ hubs, peak and off-peak, forward curves, heat rates, spark spreads; "FERC-approved methodology" | Reports | Trial on request |
| **ICE** | [Electricity futures list](https://www.ice.com/products/Futures-Options/Energy/Electricity) | Traded forwards, for example "CAISO NP-15 Day-Ahead Peak Daily Fixed Price Future" | Exchange data | Not read |
| **Modo Energy** | [Pricing](https://modoenergy.com/pricing) | Storage revenue benchmarks from "a regulated benchmark administrator", bankable forecasts, Ko AI analyst, index licensing | Terminal, API, `llms.txt` | Free tier; Business and Enterprise on 36-month contracts, paid annually, through sales |
| **Amperon** | [Products](https://www.amperon.co/products) | Load, price and asset forecasts; models "retrain hourly"; 150+ customers, 25+ grids | Platform | Demo only |
| **Tyba** | [Site](https://www.tybaenergy.com/), [API docs](https://docs.tybaenergy.com/api/) | Project simulation, price forecasts, bidding and dispatch for storage; 6 GWh+ under management | Python client, web | Not public |
| **LevelTen** | [PPA Price Index Q3 2026](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026) | PPA offer prices from its marketplace | Subscriber report | Subscription, no price |
| **GridTracker** | [Interconnection.fyi](https://www.interconnection.fyi/), [MCP](https://www.gridtracker.io/mcp) | Queue, regulatory filings, data centre intelligence | Free site, paid product, remote MCP | Book a demo |
| **Power Settlements** | [Site](https://www.powersettlements.com/) | ISO/RTO bidding, scheduling, e-Tagging, "SettleCore" settlement | Software | Not public |

Details that matter:

**Yes Energy's MCP.** "Bring Yes Energy's power market data and context into the AI tools your team already uses through a secure MCP connection" **[P]** — [Yes Energy AI](https://www.yesenergy.com/solutions/yes-energy-ai). So at least one major commercial data vendor already matches eptr2's MCP surface.

**GridTracker's MCP.** Endpoint `https://www.gridtracker.io/api/mcp`. "One URL for everyone, with no API keys to manage", OAuth, read-only, works with Claude, ChatGPT and Claude Code, once "your organization has MCP access enabled". "Responses are bounded: this is a research tool, not a bulk-export API" **[P]** — [GridTracker MCP](https://www.gridtracker.io/mcp)

**Interconnection.fyi.** "Tracking 44,281 interconnection queue requests from 1995 to 2026", updated at least daily, free, with developer names locked. It is "by GridTracker, the research firm behind the interconnection data in LBNL's Queued Up (2025 and 2026 editions)" **[L]** — [Interconnection.fyi](https://www.interconnection.fyi/). Its `/pricing`, `/api` and `llms.txt` paths returned 404 **[L]**

**Tyba.** `tyba-client` 0.5.19, 2026-10-28, 96 releases since 2021-08-06 **[L]** — [PyPI](https://pypi.org/pypi/tyba-client/json). Auth is a personal access token, `TYBA_PAT`. ISO identifiers are `PJMISO, CAISO, NEISO, NYISO, ERCOT, SPPISO, MISO`, which differ from everyone else's names **[P]** — [Historical Price Service](https://docs.tybaenergy.com/api/historical.html). Forecast service offers probabilistic and "Vintaged" forecasts and day-ahead versus real-time win probabilities **[P]** — [Price Forecast Service](https://docs.tybaenergy.com/api/forecast.html). Its `generation-models` package is at 0.12.0 **[L]** — [PyPI](https://pypi.org/pypi/generation-models/json)

**Modo Energy.** Free tier has unlimited users, limited AI use and access to basic benchmarks. Business includes a "License to include Modo Energy benchmarks and indices in contracts and external publications". Forecast and regional content are paid add-ons **[P]** — [Pricing](https://modoenergy.com/pricing). API uses an `X-Token` header at `api.modo.energy` **[P]** — [Authorisation](https://developers.modoenergy.com/docs/authorization.md). The reference lists ERCOT BESS benchmarks and CAISO datasets **[P]** — [llms.txt](https://developers.modoenergy.com/llms.txt)

**LevelTen.** The index reports "the prices that wind and solar project developers have offered", so these are offers, not closed deals. Q3 2026, published 2026-10-20: Core-Markets P25 solar price $64.23/MWh, a new metric; P25 solar on the Continental Index up 4.9% **[P]** — [LevelTen](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026)

**ICE and EIA.** EIA republishes "with permission" ICE data for seven major electricity hubs, biweekly, with volumes and high and low prices **[P]** — [EIA wholesale](https://www.eia.gov/electricity/wholesale/). This is the only free sliver of the bilateral hub market I found. ICE's [Report Center](https://www.ice.com/report-center) answered 200 **[L]**, but I did not read what it publishes free.

Could not read, **[L]**:
- S&P Global: 403 "Access Denied" on [energy home](https://www.spglobal.com/energy/en/) and [electric power](https://www.spglobal.com/energy/en/commodities/electric-power).
- Enverus: the [homepage](https://www.enverus.com/) answered, but its text had no power market content, and [power and renewables](https://www.enverus.com/industry/power-and-renewables/) and [power analytics](https://www.enverus.com/solutions/energy-analytics/power-and-renewables/) returned 403.
- Vendr pages returned 404 for [Yes Energy](https://www.vendr.com/marketplace/yes-energy), [Enverus](https://www.vendr.com/marketplace/enverus) and [Wood Mackenzie](https://www.vendr.com/marketplace/wood-mackenzie).

### Inferences
- **Vendor value sorts into five layers.** (1) Sensors nobody else can see. (2) Curation: vintaged history and project pipelines. (3) Forecasts. (4) Workflow: bid-to-bill. (5) Reference prices: Argus, ICE, LevelTen, Modo. The free portals give none of the five in usable form. Grid Status competes on (2) from below.
- **Vintaging is sold as a premium feature.** Yes Energy, Tyba and Grid Status all market it. That confirms the previous section: revision history is what separates a data client from a data product.
- **Turkish parallels are few.** ICE resembles VEP and VİOP. Argus and LevelTen have no EPTR equivalent, since Turkey publishes no bilateral price. Sensor monitoring is unnecessary at the same level in Turkey, where plant-level `kgup` and `rt-gen` are public, which is an EPTR strength that US analysts pay for.
- **36-month contracts tell you the buyer.** Modo's terms suit asset owners and lenders, not individuals.

### Gaps
- **Price levels for every vendor.** I have no sourced figure, and I will not give a remembered range as if it were evidence. A rerun should look for public procurement records and practitioner reports.
- **Genscape.** The brief pairs it with Wood Mackenzie, yet "Genscape" appears zero times on Wood Mackenzie's power page **[L]**, which still lists real-time monitoring. Yes Energy sells a sensor product. I could not determine whether these are related, or who owns the Genscape assets now.
- **Enverus and S&P Global products** are unconfirmed on this pass.
- Ownership and recent acquisitions of all vendors.
- Data licensing terms of every commercial feed.

## Which eptr2 features already have a US match, and which do not?

### Takeaway
One-call access and rich discovery exist in the US, on the hosted side. Open-source settlement cost calculators, a shipped CLI and an open MCP server for ISO market data do not exist in anything I could find. A hosted archive and version-aware queries are where the US is ahead of eptr2.

### Cited Findings

eptr2 column from the [baseline](00-baseline-eptr2.md) at v1.4.0 unless noted.

| Feature | eptr2 1.4.0 | gridstatus 0.37 | Hosted plus gridstatusio | Others |
|---|---|---|---|---|
| One-call access | `EPTR2.call(key, **params)`, 234 keys | No. `get_lmp` deprecated, 527 per-dataset methods | Yes: `get_dataset(id, ...)` | Tyba client, Modo REST, EIA v2 routes |
| Typed wrappers | 236 `get_*` | Methods are the interface | No | |
| Discovery | `list`, `categories`, `search`, `describe`, machine-readable schema | `list_isos()`, `lmp_config.get_support` | `list_datasets`, metadata, public OpenAPI | PUDL Data Dictionary |
| Composite functions | 36, including hourly price and cost, bulk ranges, org activity | None across datasets | `/block-pricing`, `/reports/daily_peak`, constraint statistics, heat maps | Vendor dashboards |
| Imbalance or settlement cost calculators | 23 advertised, 54 public functions, dated per-hour rule table | None: zero `def calculate`, zero "imbalance", zero "4CP" in non-test code **[P, my grep]** | ERCOT 4CP Monitor application; no calculator endpoint in the spec **[P]** | Commercial only: Yes Energy PowerCore, Power Settlements SettleCore |
| Local archive | None in public code. `to_csv` and `to_excel` exports exist, no `parquet`, `sqlite` or `duckdb` in `src` **[P, my grep]** — [17acad6](https://github.com/Tideseed/eptr2/tree/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2) | `save_to` removed in 0.37.0; `load_folder` remains | Bulk CSV about 1 TB, Snowflake, `/csv-exports` | PUDL S3, DuckDB, Zenodo DOIs |
| CLI | 12 subcommands | None shipped; developer script for ERCOT | None | AWS CLI on PUDL's bucket |
| MCP server | 18 tools, 2 resources, open | None found | Hosted, account sign-in, 14 tools (corrected 2026-12-28) | Yes Energy, GridTracker, both commercial |
| Agent skills | 7, plus Agent Plugin | None for users | `llms.txt`, `ai-plugin.json`, RFC 9727 catalog | PUDL Agent Skill, experimental |
| As-of or vintage queries | No generic form; `kgup-v1` against `kgup` | `Publish Time` columns per dataset | Yes, full grammar | Yes Energy, Tyba |
| Rate-limit handling | No 429 retry | Per-source backoff | Retries 429 and 5xx | |
| Regulation-aware parameters | Yes, dated per hour | None | None | Inside commercial settlement tools, unverified |

- The repo `.claude/commands/code-guard.md` in both gridstatus projects is a maintainer tool, not a user skill **[P]** — [gridstatus tree](https://github.com/gridstatus/gridstatus/tree/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3)
- A private Tideseed repository, `eptr2archive`, described as an EPTR archive "in local ClickHouse", appeared in a listing made by another agent in this session. I did not verify it myself, and it is private, so it must not go into anything published.

### Inferences
- **The calculator gap is the headline.** gridstatus has none of what makes eptr2 special, and it is structurally unlikely to add it. Its stated scope is fetching data.
- **What a US cost layer would compute** is different from KÜPST. The candidates visible in these sources are ERCOT 4CP exposure and the 15-minute settlement point price with its adders. The per-ISO notes should supply the formulas. There is no single imbalance formula: each operator has its own settlement rules, which is both why it is hard and why nobody open has done it.
- **MCP is contested at the top, not the bottom.** Three commercial vendors have it, Grid Status among them (corrected 2026-12-28), launch dates unknown, and I found no open server for ISO market data.
- **Correction to the brief:** it lists a local archive among the eptr2 features to compare. The public package does not have one.

### Gaps
- Whether Grid Status plans a CLI. I found no statement. Its MCP server exists, see the 2026-12-28 correction above. Its Labs programme is opaque.
- Whether any unpublished or GitHub-only MCP wrapper of gridstatus exists. Exact-name lookups cannot rule that out.
- What the ERCOT 4CP Monitor computes in detail. I read its title only.

## Is the US market data client space crowded or open for a new tool, and where are the real gaps?

### Takeaway
Raw data access is crowded at the paid end and held by one strong open project at the free end, so a new general client would add little. The space is open above the fetch layer: settlement calculators, agent tooling over market data, an open as-of ledger of prices and corrections, and durable node identity.

### Cited Findings
- One maintained multi-ISO open client exists, at 452 stars, with 527 methods and same-day fixes on 2026-11-01 **[L]** — [GitHub API](https://api.github.com/repos/gridstatus/gridstatus)
- Its nearest open predecessor last released in 2017 **[L]** — [PyPI](https://pypi.org/pypi/pyiso/json)
- gridstatus's 0.37.0 release alone lists fixes on all of MISO, NYISO, PJM, CAISO, ERCOT, SPP, AESO, EIA, ISO-NE and IESO **[P]** — [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md)
- Paid coverage is deep: Yes Energy claims 90,000+ nodes and 175M+ rows a day **[P, vendor claim]** — [PowerSignals](https://www.yesenergy.com/products/power-signals), [DataSignals](https://www.yesenergy.com/products/datasignals)
- Non-test code in gridstatus has no calculator **[P, my grep]** — [source tree](https://github.com/gridstatus/gridstatus/tree/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus)
- All three MCP servers found are commercial **[P]** — [Yes Energy AI](https://www.yesenergy.com/solutions/yes-energy-ai), [GridTracker MCP](https://www.gridtracker.io/mcp), [Grid Status docs, MCP server](https://docs.gridstatus.io/developers/ai-agents/mcp-server.md)
- Price corrections as first-class data exist in gridstatus only for ERCOT and CAISO among the feeds I read **[P]** — [ercot.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/ercot.py), [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py)
- The open client dropped its own file output in 0.37.0 **[P]** — [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md)
- Several gridstatus operator paths need local certificate bundles and weakened TLS to work at all **[P]** — [base.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/base.py)

### Inferences

| Possible tool | Crowded? | Why | Verdict |
|---|---|---|---|
| New multi-ISO fetch client | Yes | gridstatus is BSD, free and years ahead on edge cases. The changelog shows a large recurring maintenance load | Do not build. Depend on it, or contribute |
| New hosted normalized API | Yes | Grid Status, Yes Energy and others. Needs an archive you do not own | Do not build |
| MCP server and CLI over gridstatus | Open | No shipped CLI, no open MCP. Low cost, since gridstatus does the hard part. But Grid Status already hosts an MCP server for its account holders, and licensing of hosted data is unknown | Good small entry; low defensibility |
| Agent skills for US markets | Open | PUDL's covers filings, not markets | Good, cheap, pairs with the above |
| Settlement and charge calculators | Open | Zero open options found; commercial tools sold as workflow. Mirrors eptr2's "cost layer is the real moat" | Best fit for Tideseed's existing skill |
| As-of ledger of prices and corrections | Partly open | Hosted has the query, vendors sell vintaging, no open equivalent. Needs continuous collection from day one, since history cannot be backfilled | Valuable, slow to accrue |
| Node and settlement point identity over time | Partly open | PJM's retired-node bug shows the cost. Each operator differs | Useful supporting asset |
| FERC EQR analytics | Open | PUDL did the plumbing; little sits on top | Niche but unusual |

Constraints specific to Tideseed:
- **Access.** Direct access from outside the US may fail. Plan for a US egress, and read each operator's terms before running a service.
- **Dependency.** Building on gridstatus means depending on a competitor's free product. Keep the calculator layer independent of it, taking a plain DataFrame or Parquet input.
- **Domain knowledge.** eptr2's moat came from knowing Turkish rules cold. The US has seven regimes. Start with one market, likely ERCOT, where Grid Status (4CP Monitor, RTC+B dashboard, Snowflake guides) and Modo (BESS benchmarks) both show visible product attention, which signals demand. That choice is my judgement.

### Gaps
- Market size or willingness to pay for US settlement tooling. I have no data.
- Practitioner opinion. Without search I could not read forums, so the "real gaps" here come from code and product pages only.
- ISO licence terms on redistributing data through a commercial tool.

## What changed in 2025 and 2026?

### Takeaway
Aggregators moved from fetching data to analytics and agent access, while the underlying operators kept changing hosts, schemas and market designs. ERCOT's RTC+B, MISO's gateway certificate change, NYISO's host move and SPP's western expansion each forced client changes within these two years.

### Cited Findings

| Date | Change | Evidence |
|---|---|---|
| 2025-03-11 | Grid Status adds a `_utc` suffix to dataset columns where missing, a breaking change handled in gridstatusio 0.10.0 | [P] [gridstatusio CHANGELOG](https://github.com/gridstatus/gridstatusio/blob/409698c85c5726239532c350b66a8f868b4c5dde/CHANGELOG.md) |
| 2025-03-21 | IESO added to Grid Status | [P] [docs index](https://docs.gridstatus.io/llms.txt) |
| 2025-05-01 | IESO Market Renewal: LMPs in Ontario | [P] [guide](https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md) |
| 2025-05-30 | gridstatusio 0.11.0: publish-time filtering and `timezone=market` | [P] [CHANGELOG](https://github.com/gridstatus/gridstatusio/blob/409698c85c5726239532c350b66a8f868b4c5dde/CHANGELOG.md) |
| 2025-06-06 | Audit tab; 2025-05-22 update types on dataset updates | [P] [docs index](https://docs.gridstatus.io/llms.txt) |
| 2025-07-03 | AESO data coverage released | [P] same |
| 2025-09-25, 09-26, 10-09 | Grid Status Labs, Nodal Analysis, Insights | [P] same |
| 2025-12-05 | ERCOT RTC+B dashboard launched; gridstatus staged RTC+B changes | [P] same, [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md) |
| 2026-01 | EIA API v2.1.11: to and from date logic | [P] [EIA docs](https://www.eia.gov/opendata/documentation.php) |
| 2026-02-09 | Bulk CSV downloads | [P] [docs index](https://docs.gridstatus.io/llms.txt) |
| 2026-02-27 | Pricing location endpoints in the API | [P] same |
| 2026-03 | EIA API v2.1.12: bug fixes and load tolerance | [P] [EIA docs](https://www.eia.gov/opendata/documentation.php) |
| 2026-03-13, 04-20 | gridstatus 0.35.0, 0.36.0 | [P] [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md) |
| 2026-04-01 | SWPW interval data begins with SPP's RTO West expansion, first interval 06:05 UTC | [P] [spp.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/spp.py) |
| 2026-04-27 | MISO load report layout changed; ERCOT CRR datasets released | [P] [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md), [docs index](https://docs.gridstatus.io/llms.txt) |
| 2026-05-13 | EDAM dashboard on the CAISO live page | [P] [docs index](https://docs.gridstatus.io/llms.txt) |
| 2026-06-22 | EIA begins publishing `BHBA` and `SWPW` | [P] [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md) |
| 2026-07-07 | gridstatusio 0.16.0: polars, Python return formats, `get_dataset_metadata`. Free plan row limit stated as 500k | [P] [gridstatusio CHANGELOG](https://github.com/gridstatus/gridstatusio/blob/409698c85c5726239532c350b66a8f868b4c5dde/CHANGELOG.md) |
| 2026-07-08 | Shift factor exports, Enterprise only | [P] [changelog](https://docs.gridstatus.io/changelog/july-2026/8-july-add-shift-factor-exports-to-application-and-api.md) |
| 2026-08-15 | PUDL skill last updated | [P] [SKILL.md](https://raw.githubusercontent.com/catalyst-cooperative/agent-skills/main/skills/pudl/SKILL.md) |
| 2026-08-28 (corrected 2026-12-28 from ERCOT's NPRR pages; the changelog says 08-27) | ERCOT price columns renamed `Capped*`, uncapped values added; 2026-09-01 for correction files | [P] [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md) |
| 2026-08-28, 09-18 | PJM Constraints and Outages Map, PJM Outage Explorer | [P] [docs index](https://docs.gridstatus.io/llms.txt) |
| 2026-09-15 | PJM bus model update exposes stale Data Miner pages | [P] [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md) |
| 2026-09-25 | SPP 23:00 mid-term load file changes | [P] same |
| 2026-10 | NYISO stops updating load forecast and behind-the-meter files on mis.nyiso.com | [P] same |
| 2026-10-14 | PUDL v2026.10.0 | [L] [GitHub](https://github.com/catalyst-cooperative/pudl/releases) |
| 2026-10-15 | gridstatusio 0.16.1 | [L] [PyPI](https://pypi.org/pypi/gridstatusio/json) |
| 2026-10-20 | LevelTen Q3 2026 index | [P] [LevelTen](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026) |
| 2026-10-22 | MISO moves `apim.misoenergy.org` to a new certificate chain; gridstatus 0.37.0 removes `save_to`, deprecates `get_lmp`, drops most ERCOT `latest`, removes three PJM FTR methods | [P] [CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md) |
| 2026-11-01 | US fall-back day, 25-hour day. Alberta stays on UTC−6 from this date, per gridstatus | [P] same |

Not dated: Yes Energy and GridTracker's MCP launches. Their pages carry no date.

### Inferences
- **Grid Status's 2026 work went above the data.** Most 2026 changelog items are applications: constraints, outages, nodal analysis, interconnection. Its moat is moving the same way eptr2's did, from access to analysis.
- **Host and schema churn is constant.** In one year: a new NYISO host, a MISO gateway certificate change, ERCOT renames, a PJM cache trap. Any client needs a monitored test against live endpoints, not just unit tests.

### Gaps
- The launch dates of Yes Energy's and GridTracker's MCP services.
- What changed at the commercial vendors in 2025 and 2026 beyond product pages.
