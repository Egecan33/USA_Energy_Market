---
id: gridstatus
track: veriye-dokunma
title: "gridstatus: one client for multiple operators"
minutes: 20
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "gridstatus README"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/README.md"
    section: "Kapsam, erişim, tarih yorumu, açık ve barındırılan ürün farkı"
    date: "2026-11-01"
  - title: "gridstatus CHANGELOG"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md"
    section: "v0.37.0 (get_lmp, save_to), PJM 13,018 düğüm düzeltmesi, ERCOT Capped sütunları, MISO sertifikası"
    date: "2026-10-22"
  - title: "gridstatus PyPI sayfası, sürüm listesi"
    url: "https://pypi.org/project/gridstatus/"
    section: "Son sürüm 0.37.0, 2026-12-28'de okundu"
    date: "2026-10-23"
  - title: "gridstatus kaynak kodu: decorators.py"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/decorators.py"
    section: "support_date_range, varsayılan error=\"ignore\", date_range_maker"
  - title: "gridstatus kaynak kodu: nyiso.py"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/nyiso.py"
    section: "Congestion işaret çevirimi, Energy türetimi, aralık etiketi haritası"
  - title: "gridstatus kaynak kodu: miso.py"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/miso.py"
    section: "Energy = LMP - Loss - Congestion, sabit EST"
  - title: "gridstatus kaynak kodu: pjm.py"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/pjm.py"
    section: "rt_unverified_fivemin_lmps enerji türetimi, row_is_current, arşiv tarihi"
  - title: "gridstatus kaynak kodu: caiso.py"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py"
    section: "MCE, MCC, MCL, MGHG eşlemesi, sleep=5, 31 günlük pencere"
  - title: "gridstatus .env.template"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/.env.template"
    section: "Operatör başına kimlik değişkenleri, ERCOT coğrafi kısıt notu"
  - title: "Grid Status API OpenAPI spesifikasyonu, sürüm 1.3.0"
    url: "https://api.gridstatus.io/openapi.json"
    section: "/v1/datasets/{dataset_id}/query parametreleri, /datasets/{id}/audit, block-pricing, shift-factors"
    date: "2026-12-28"
  - title: "Grid Status: MCP Server"
    url: "https://docs.gridstatus.io/developers/ai-agents/mcp-server.md"
    section: "Adres, oturum açma, araç listesi"
    date: "2026-12-28"
  - title: "gridstatusio README ve gs_client.py"
    url: "https://github.com/gridstatus/gridstatusio/blob/409698c85c5726239532c350b66a8f868b4c5dde/gridstatusio/gs_client.py"
    section: "get_dataset, üst veri alanları, max_retries=5, sayfalama"
  - title: "Grid Status: LMP Dataset Overviews"
    url: "https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md"
    section: "NYISO işareti, ERCOT tıkanıklık vekili, veri kümesi adları"
  - title: "Grid Status: Handling Time"
    url: "https://docs.gridstatus.io/developers/concepts/handling-time.md"
    section: "Varsayılan UTC, end_time hariç, saatsiz tarih UTC sayılır"
  - title: "Grid Status: Publish Time"
    url: "https://docs.gridstatus.io/developers/concepts/publish-time.md"
    section: "publish_time parametresinin biçimleri"
  - title: "Grid Status: Rate Limits"
    url: "https://docs.gridstatus.io/grid-status-api/rate-limits.md"
    section: "Basic ve Standard sınıfları"
  - title: "Grid Status: Data Exporter"
    url: "https://docs.gridstatus.io/data/data-exporter.md"
    section: "Dışa aktarım sınırları: 50,000 ve 10M satır"
  - title: "Grid Status fiyat sayfası JavaScript parçası"
    url: "https://www.gridstatus.io/_mkt-assets/PricingPage-DVvwf1Gi.js"
    section: "Free, Professional ve Enterprise sınırları. 2026-11-01'de okundu, 2026-12-28'de 404"
    date: "2026-11-01"
  - title: "Grid Status Terms of Use"
    url: "https://www.gridstatus.io/legal/terms_of_use.pdf"
    section: "§1.1.1, §1.2, §4.1, §4.2, §4.4"
    date: "2026-04-02"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "50,000 satır sınırı, anahtar, üye olmayan başvurusu"
  - title: "PJM Data Miner 2 Historic Data Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-historic-data-guide.pdf"
    section: "Arşiv eşikleri 186 ve 731 gün, arşiv filtreleri, sınırı aşan sorgu hatası"
  - title: "PJM Bus Model"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-bus-model-updates/lmp-bus-model.xlsx"
    section: "14,098 bara: 11,793 LOAD, 2,153 GEN, 152 EHV"
    date: "2026-09-16"
  - title: "PJM Data Miner 2 sayfası"
    url: "https://www.pjm.com/markets-and-operations/etools/data-miner-2"
    section: "Dakikada 600 bağlantı üye, 6 bağlantı üye olmayan"
  - title: "NYISO Market Administration and Control Area Services Tariff (MST)"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§2.18 (Marcy referans barası), §17.1.1 (LBMP bileşenleri)"
    date: "2026-12-07"
  - title: "EIA: NYISO 5 dakikalık bölge fiyatları, 2025 1. çeyrek"
    url: "https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_rt_5min_zones_2025Q1.csv"
    section: "11 bölge için LMP, Congestion ve Loss sütunları"
    date: "2025-06-24"
  - title: "EIA: NYISO 5 dakikalık bölge fiyatları, 2025 2. çeyrek"
    url: "https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_rt_5min_zones_2025Q2.csv"
    section: "Aynı sütunlar, 2025-06-23'e kadar"
  - title: "MISO Real-Time Five Minute Ex-Post LMP, açık API"
    url: "https://public-api.misoenergy.org/api/MarketPricing/GetRealTimeFiveMinExPost/Current"
    section: "INTERVAL, CPNODE, LMP, MLC, MCC; aralık 2026-12-28 07:00 EST"
    date: "2026-12-28"
  - title: "EIA Open Data API belgesi"
    url: "https://www.eia.gov/opendata/documentation.php"
    section: "Çağrı başına 5,000 satır, api_key"
  - title: "PUDL Data Access"
    url: "https://docs.catalyst.coop/pudl/en/nightly/data_access.html"
    section: "Kapsanan kaynaklar, Parquet, DuckDB, anonim S3"
quiz:
  - q: "A raw NYISO row: LBMP 52.00, Marginal Cost Losses 1.50, Marginal Cost Congestion -4.00 dollars/MWh. What normalized Energy keeps the identity LMP = Energy + Congestion + Loss?"
    choices: ["46.50", "50.50", "54.50", "48.50"]
    answer: 0
    why: "The published sign is reversed, so Congestion first becomes +4.00. Energy = 52.00 - 1.50 - 4.00 = 46.50. 54.50 is what you get by subtracting without flipping the sign: 4.00 dollars of congestion ends up added to energy. The reversed sign holds in all 37,327 congested intervals of the EIA file used in this lesson."
  - q: "On the Free plan you pull the 5-minute series for 100 nodes. How many days of data does the 500,000-row monthly quota cover?"
    choices: ["5.8 days", "17.4 days", "30 days", "208 days"]
    answer: 1
    why: "Rows per day are 100 x 288 = 28,800. 500,000 / 28,800 = 17.4 days. A full 30-day month needs 864,000 rows, which overshoots the quota by 72.8 percent. What hits the limit is node count times interval length, not the number of requests."
  - q: "On the hosted API you send start=\"2026-11-01\", end=\"2026-11-02\" for ERCOT. Dates without a time count as UTC, and the end is exclusive. Which Central window do you get?"
    choices: ["Nov 1 00:00 to Nov 2 00:00, 25 hours", "Oct 31 19:00 CDT to Nov 1 18:00 CST, 24 hours", "Nov 1 05:00 to Nov 2 06:00, 25 hours", "Oct 31 18:00 CDT to Nov 1 19:00 CST, 26 hours"]
    answer: 1
    why: "00:00 UTC on Nov 1 is 19:00 CDT the evening before. 00:00 UTC on Nov 2 is 18:00 CST, because the clocks have fallen back. The window is 24 hours. It misses the last 6 hours of the market day and takes 5 hours from the day before. The right window runs from 05:00Z to 06:00Z and is 25 hours long."
  - q: "In PJM you need 5-minute data for a single pnode from 200 days ago. What is the problem?"
    choices: ["Data older than 186 days is deleted", "The data is in the archive, and an archive query cannot filter by pnode, so every row of that type downloads", "A non-member account cannot reach the archive", "This data survives only as hourly"]
    answer: 1
    why: "rt_fivemin_hrl_lmps moves to the archive after 186 days. An archive query filters only by date, type, row_is_current and version_nbr. The client filters after downloading. With the 14,098 buses of the bus model one day is 4,060,224 rows: 82 calls and 13.7 minutes at the non-member rate. You only want 288 rows from that day."
  - q: "You requested three days in Central time: October 31, November 1 and November 2, 2026. One hub, 5-minute. You saw no error, but 576 rows came back. What is the most likely explanation?"
    choices: ["The full result really is 576 rows", "The hub produced no price over those three days", "One chunk of the date range failed, and the default error=\"ignore\" printed the error and carried on: a whole day is missing", "300 rows were counted twice because the clocks fell back"]
    answer: 2
    why: "The expected count is 288 + 300 + 288 = 876. The missing 300 rows match the 25-hour November 1 exactly. support_date_range splits the range into chunks, and the default error=\"ignore\" skips a failed chunk. Staged with 0.37.0, exactly this gives 576 rows. So compare the result with the expected row count, and do not take the presence of rows as success."
---

`gridstatus` is an open-source Python client that reads public data from US grid operators in a single package. The US has no single market data platform. The seven ISOs/RTOs (Independent System Operators and Regional Transmission Organizations, the independent bodies that run the wholesale market and the transmission grid) and the federal statistics agency EIA (Energy Information Administration) each use their own servers, authentication and clock rules. `gridstatus` hides these differences behind operator classes. The same company's hosted Grid Status API goes further and converts the data into one schema in its own archive. Knowing the pair matters, because in US market analysis the expensive mistakes often come from the data pull rather than the model: congestion with the wrong sign, a day that silently drops out, UTC mistaken for local time, a row quota that runs out mid-month. This lesson works each of these four out with numbers.

## How it works

### Two products, one company

| | `gridstatus` | Grid Status API and `gridstatusio` |
|---|---|---|
| Status, 2026-12-28 | 0.37.0, PyPI upload 2026-10-23 | `gridstatusio` 0.16.1, 2026-10-15. API spec 1.3.0 |
| Data path | Straight from your machine to the operator. No storage in between | From the archive on Grid Status servers |
| Access | No Grid Status account needed. Keys depend on the operator | Free or paid account, `x-api-key` header |
| Output | pandas DataFrame, timezone-aware columns | JSON or CSV over REST. pandas, polars, plain Python. Bulk CSV, Snowflake |
| History | Each operator's retention period | `earliest_available_time_utc` per dataset |
| Normalization | Deliberately shallow: "Minimally processed data" | Consistent column names, timestamps and DST handling |
| Code license | BSD-3-Clause | BSD-3-Clause. Data is governed by the terms of use |

DST is daylight saving time. The README lists consistent columns and DST handling as the advantage of the hosted product. That is the layer the company sells.

### Every operator is its own integration

There is no shared protocol across operators. Open JSON APIs, subscription-key gateways, an Azure B2C token flow, HTTP Basic, ZIP downloads, file browsers, an ArcGIS layer and CSV archives sit side by side. The counts below come from parsing the 0.37.0 code with `ast`. On the US side there are 11 classes and 462 `get_*` methods. The package total is 527.

| Operator | Class, `get_*` | Main host | Key | `default_timezone` | Throttling in the code |
|---|---|---|---|---|---|
| CAISO | `CAISO` 67 | `oasis.caiso.com/oasisapi` | None | US/Pacific | `sleep=5`, 3 retries, window of 1 or 31 days |
| ERCOT, files | `Ercot` 92 | `www.ercot.com/misapp`, `misdownload` | None | US/Central | No general rule |
| ERCOT, API | `ErcotAPI` 35 | `api.ercot.com/api/public-reports` | Username, password, subscription key | US/Central | `0.2` seconds. Token 3,600 seconds, page 100,000 rows |
| PJM | `PJM` 66 | `api.pjm.com/api/v1` (Data Miner 2) | Yes, `ValueError` without one | US/Eastern | Exponential backoff on 429 and timeouts |
| MISO, open | `MISO` 33 | `public-api.misoenergy.org/api` | None | EST, fixed | No general rule |
| MISO, API | `MISOAPI` 39 | `apim.misoenergy.org/pricing/v1` | Subscription key | EST | `1` second, 3 retries |
| NYISO | `NYISO` 28 | `oasis-postings.prod.nysdi.com`, `mis.nyiso.com` for fuel mix and older files | None | US/Eastern | No general rule |
| ISO-NE, web | `ISONE` 15 | `www.iso-ne.com/transform/csv` | None, session cookie first | US/Eastern | No general rule |
| ISO-NE, API | `ISONEAPI` 41 | `webservices.iso-ne.com/api/v1.1` | Username, password | US/Eastern | `5` seconds, 3 retries. The setting is capped at 10 |
| SPP | `SPP` 39 | `portal.spp.org/file-browser-api`, `marketplace.spp.org` | None | US/Central | No general rule |
| EIA | `EIA` 7 | `api.eia.gov/v2/` | Yes | US/Central, for Henry Hub | 5,000-row pages via `offset` |

HTTP 429 is the "too many requests" response. Credentials such as `ERCOT_API_USERNAME` are read from environment variables.

### What normalization does and does not do

- **Dates.** A date without a time is converted to the operator's local time. The output usually has `Interval Start`, `Interval End` and, where it exists, `Publish Time`.
- **Interval labels.** For NYISO the code has an explicit map: real-time LMP `("end", 5)`, day-ahead `("start", 60)`. Most errors start here. MISO's 5-minute intervals showed up 5 minutes late until 0.37.0, because MISO labels an interval by its end. NYISO's real-time limiting constraints still have the same shift in 0.37.0. That fix is only on the `main` branch.
- **Date ranges.** `support_date_range` splits a range into chunks, calls the method for each chunk and joins the results.
- **Support checks.** `lmp_config` declares which of `latest`, `today` and `historical` works for each market. It raises `NotSupported` for the ones that do not.
- **Market names.** A single enum carries 15 values, for example `REAL_TIME_5_MIN_EX_POST_FINAL` and `DAY_AHEAD_HOURLY_EX_POST`.
- **LMP columns.** `Location`, `Location Type`, `LMP`, `Energy`, `Congestion`, `Loss`. CAISO adds `GHG`.

v0.37.0 (2026-10-22) started deprecating the unified `get_lmp` call for six operators. The new methods are per dataset, take only `date`, `end` and `verbose`, and return all locations. The same release removed the `save_to` option and most of the `"latest"` support for ERCOT. So the "one call, every operator" pattern does not hold for new code.

### The hosted call

```python
client = GridStatusClient()            # reads GRIDSTATUS_API_KEY
client.list_datasets()
client.get_dataset_metadata("ercot_fuel_mix")
client.get_dataset("ercot_fuel_mix", start="2024-06-01", end="2024-06-02", limit=1000)
```

The REST equivalent of this call is a `GET /v1/datasets/{dataset_id}/query` request. Its parameters include `start_time`, `end_time`, `publish_time`, `filter_column`, `filter_value`, `columns`, `resample_frequency`, `timezone`, `limit`, `cursor` and `return_format`. Pagination moves through `meta.hasNextPage` and `meta.cursor`. The client retries on 429, 500, 502, 503, 504, connection errors and timeouts, with 5 retries by default.

`gridstatusio` wraps only part of the API. Constraints, outages, shift factors (the sensitivity of flow on a line to an injection at a node) and block prices come only through REST. The `publish_time` parameter returns the version of a forecast that was known at a given moment. The details are in the "Runs, versions and timestamp traps" lesson.

### Limits you will use in the calculations

| Plan | Rows per month | Requests per month | Datasets | Rows per export |
|---|---:|---:|---|---:|
| Free | 500,000 | 250 | 50 popular datasets | 50,000 |
| Professional | 50,000,000 | Unlimited | Page gives no number | 10M |
| Enterprise | Custom | Custom | 550+ | 10M |

The plan quotas were read from the pricing page code on 2026-11-01. By 2026-12-28 that file was gone and the page refused the test network. Two items could be checked again: the 500,000 rows in the client changelog, and the export limits in the documentation. The other quotas are not verified for December, so check your own before you plan a pull. The page showed no dollar price. Rate limits come in two tiers: Basic is 1 per second, 30 per minute and 600 per hour. Standard is 6 per second, 60 per minute and 1,200 per hour. The documentation does not say which plan falls into which tier. `/v1/api_usage` returns your own limits, and −1 means unlimited.

### The tools around it

- **CLI and MCP.** Neither package installs a CLI. Grid Status runs a hosted MCP (Model Context Protocol, the standard AI agents use to connect to outside tools) server at `https://api.gridstatus.io/mcp`. You sign in with your account instead of a key. It lists 14 tools, including dataset queries and read-only SQL, and reaches only the data in your plan. Yes Energy and GridTracker also offer MCP access to their customers.
- **PUDL (Public Utility Data Liberation).** A Catalyst Cooperative project. It provides EIA-860, EIA-923, EIA-930, EPA CEMS, FERC Form 1 and 714, and FERC EQR (Electric Quarterly Report, sellers' filings of contracts and transactions) data as Parquet with no key. It carries no ISO LMP files. `gridstatus` is mostly market data, PUDL is filing data. They overlap in EIA-930 and EIA-923. This repository's `usgrid` client reads both sources.
- **Others.** Open Grid Emissions publishes hourly emissions for 2005-2025. `pyiso` is no longer maintained: its last release is 0.4.0 from 2017. The research for this lesson found no other maintained open client for several ISOs. That is single-vendor risk: the code can be forked under the BSD license, the maintenance effort cannot.
- **What professionals pay for.** Paid providers sell what the free portals lack: their own sensor data (Yes Energy Live Power), versioned history (Yes Energy DataSignals), forecasts (Amperon), workflow from bid to bill (Yes Energy PowerCore) and reference prices (Argus, LevelTen, Modo). Their product pages showed no list price on 2026-12-28.

::: dikkat
**Hosted data cannot be republished.** The Grid Status [Terms of Use](https://www.gridstatus.io/legal/terms_of_use.pdf) (2026-04-02) license internal use and derived output (§1.1.1). They prohibit building a competing product (§1.2), require derivative work to be different enough that it cannot be reverse engineered (§4.2), and require attribution (§4.4). This is an engineering reading, not legal advice. The open `gridstatus` client is not under these terms, but then each operator's own terms apply. PJM, for example, prohibits republication by non-members.
:::

## Calculation

This lesson uses four calculations.

### 1. The LMP component identity

LMP (Locational Marginal Price) is the price of the next megawatt at a location. The normalized table tries to keep the same identity in every market.

::: formul
$$LMP_{i,t} = E_{i,t} + C_{i,t} + L_{i,t} + G_{i,t}$$

$$E_{i,t} = LMP_{i,t} - L_{i,t} - C_{i,t}$$

$$C_{i,t} = -\,C^{ham}_{i,t} \quad \text{(NYISO)}$$

$$C^{vekil}_{i,t} = P_{i,t} - P_{hub,t} \quad \text{(ERCOT)}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $LMP_{i,t}$ | Price at location $i$ in interval $t$ | \$/MWh | The operator's price file |
| $E_{i,t}$ | Energy component, normalized `Energy` | \$/MWh | Published by PJM, ISO-NE, SPP and CAISO. Derived by `gridstatus` for MISO and NYISO |
| $C_{i,t}$ | Congestion component, normalized `Congestion` | \$/MWh | `nyiso.py`, `miso.py`, `pjm.py` |
| $L_{i,t}$ | Marginal loss component, normalized `Loss` | \$/MWh | Same |
| $G_{i,t}$ | Greenhouse gas component. CAISO only, 0 elsewhere | \$/MWh | `caiso.py`, `MGHG` |
| $C^{ham}_{i,t}$ | `Marginal Cost Congestion` in the NYISO file | \$/MWh | NYISO MST §17.1.1, `nyiso.py` |
| $P_{i,t}$, $P_{hub,t}$ | ERCOT location and hub prices. Their difference is a Grid Status proxy, not operator data | \$/MWh | LMP Dataset Overviews |

This is where the markets diverge:

| Market | Raw fields | Rule |
|---|---|---|
| PJM | `total_lmp_*`, `system_energy_price_*`, `congestion_price_*`, `marginal_loss_price_*` | Components are published. The `rt_unverified_fivemin_lmps` feed has no energy, so it is derived with the second formula |
| MISO | `LMP`, `MLC`, `MCC` | Energy is not published and is derived with the second formula |
| SPP | `LMP`, `MLC`, `MCC`, `MEC` | Energy is in the `MEC` column |
| ISO-NE | `LMP`, `Energy Component`, `Congestion Component`, `Loss Component` | Components are summed |
| NYISO | `LBMP`, `Marginal Cost Losses`, `Marginal Cost Congestion` | The sign is flipped, then energy is derived. Code: `df["Congestion"] *= -1` |
| CAISO | `MCE`, `MCC`, `MCL`, `MGHG` | The fourth term is not zero |
| ERCOT | No components | Congestion is only a proxy. The guide says "ERCOT ignores losses" |

The NYISO tariff (§17.1.1) adds the congestion term. In the published file, though, a negative value means a higher LMP. EIA's copy of NYISO's 5-minute zone prices proves it. Energy must be the same in all 11 zones, so only the right sign gives equal values. From 2025-01-01 to 2025-06-23, congestion differed between zones by at least 5 cents in 37,327 intervals. The reversed sign gives the same energy within 2 cents in all of them. The tariff's sign gives it in none.

Since 2026-08-28 (NPRR1290, NPRR1323), three ERCOT real-time reports carry a `Capped` price column next to an uncapped one: system lambda, LMP by bus and reserve prices. Settlement point prices kept their names. According to the client changelog, the two values diverge only when the price exceeds the Value of Lost Load (the value of unserved load). Two hosted fields are calculated values and do not belong to the operator: `/block-pricing/{iso}` gives the time-weighted average for a block, and `/constraints/.../shift-factors` reads a Grid Status estimate from the `linear_estimated_shift_factors` table.

::: dikkat
**Components are not comparable across operators.** The reference for PJM and MISO shifts with load in every interval. NYISO's reference is fixed: the Marcy 345 kV bus. The same number means different things in the two markets. The clean comparison is the LMP difference between two nodes in the same market and the same interval. If you join a raw NYISO file with hosted data, undo the sign flip.
:::

### 2. Row budget

::: formul
$$R = N \sum_{d=1}^{D} \frac{60\,H_d}{\Delta t}$$

$$T_Q = \frac{Q}{R_{gun}}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $R$ | Rows returned | rows | Definition |
| $N$ | Number of locations | locations | PJM: one historical day-ahead hour has 13,018 nodes, CHANGELOG |
| $D$ | Number of days | days | The query |
| $H_d$ | Hours in the day: 24, 23 in spring, 25 in fall | hours | Calendar |
| $\Delta t$ | Interval length | minutes | Dataset: 5, 15 or 60 |
| $Q$ | Monthly row quota | rows/month | Pricing page code |
| $R_{gun}$ | Rows in one day | rows/day | From the formula |
| $T_Q$ | Length of data the quota covers | days | From the formula |

### 3. Direct pull time

::: formul
$$n = \left\lceil \frac{R}{p} \right\rceil$$

$$T_{hiz} = \frac{n}{r} \qquad T_{bekle} = n\,s$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $n$ | Number of calls | calls | Ceiling function |
| $p$ | Rows per call | rows/call | PJM 50,000. EIA 5,000. ERCOT API page 100,000 |
| $r$ | Allowed call rate | calls/minute | PJM: 600 for members, 6 for non-members |
| $s$ | Wait between calls | seconds | CAISO `sleep=5` |
| $T$ | Lower-bound time, excluding transfer | minutes or seconds | From the formula |

PJM adds one more rule. `rt_fivemin_hrl_lmps` moves to the archive after 186 days, and `rt_hrl_lmps` and `da_hrl_lmps` after 731 days. An archive query must stay inside a single UTC calendar year, cannot be sorted, and filters only by date, type, `row_is_current` and `version_nbr`. A query that breaks the limit returns an error. So for older data the location filter does not run on the server, and everything downloads first.

### 4. Time window and completeness

::: formul
$$H_d = \frac{t^{UTC}_{d+1} - t^{UTC}_{d}}{3600}$$

$$t^{bas} = t^{etiket} - \Delta t \quad \text{(end-label)}$$

$$K = \frac{R_{gelen}}{R_{beklenen}}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $t^{UTC}_d$ | Local midnight of day $d$, in UTC | seconds | Time zone database |
| $t^{etiket}$ | Interval label in the file | time | `nyiso.py` map, MISO fix |
| $t^{bas}$ | True start of the interval in an end-labeled feed | time | Same |
| $R_{gelen}$, $R_{beklenen}$ | Rows returned, and rows there should be under section 2 | rows | From the formula |
| $K$ | Completeness ratio, should be 1 | ratio | Definition |

Two different assumptions collide here. `gridstatus` treats a date without a time as the operator's local time. The hosted API treats a time-less value as UTC, returns output in UTC by default, and excludes `end_time` from the range.

## Example

::: ornek
**What kind of numbers these are.** The MISO rows in part A are live data from 2026-12-28 07:00 EST. The NYISO rows are real prices for 2025-01-01, 00:05 to 00:10 Eastern, from EIA's file. The ERCOT row is illustrative. Parts B and C are illustrations built with real limits and real node counts. The calendar in D and E is real, and the 576-row result is illustrative. The calculations were run in Python.

**A. Rebuild the components.**

| Row | Raw LMP | Loss | Raw Congestion | Normalized Congestion | Energy |
|---|---:|---:|---:|---:|---:|
| MISO `INDIANA.HUB` | 19.32 | 1.23 | 0.10 | 0.10 | **17.99** |
| MISO `ARKANSAS.HUB` | 17.61 | −0.44 | 0.06 | 0.06 | **17.99** |
| MISO `MINN.HUB` | 16.00 | −1.66 | −0.33 | −0.33 | **17.99** |
| NYISO West zone | 36.65 | −3.10 | 0.00 | 0.00 | **39.75** |
| NYISO New York City zone | 44.78 | 1.83 | −3.19 | +3.19 | **39.76** |

1. All three MISO hubs give the same 17.99, and so do all 2,660 nodes in that file. A single system energy price should do exactly that. It is a quick data health check.
2. In the New York City row, 39.76 + 3.19 + 1.83 = 44.78, so the identity holds. The one-cent gap to the West zone is rounding.
3. If you do not flip the sign, you get 44.78 − 1.83 − (−3.19) = 46.14. Energy then looks larger than the LMP and 6.39 dollars above the West zone.
4. ERCOT, illustrative: if the node is 35.00 dollars and the hub 30.00 dollars, proxy congestion is +5.00 dollars. This is not an operator figure.

**B. Row budget.** For PJM day-ahead, $N$ = 13,018. That the node count stays the same in 5-minute data is an assumption.

| Pull | Rows/day | Free (500,000) lasts | Professional (50M) lasts |
|---|---:|---:|---:|
| Day-ahead, all nodes: 13,018 × 24 | 312,432 | 1.6 days | 160.0 days |
| 5-minute, all nodes: 13,018 × 288 | 3,749,184 | 3.2 hours | 13.3 days |
| One hub, 5-minute, one year: 288 × 365 = 105,120 rows/year | 288 | 4.8 hub-years | 476 hub-years |

1. Day-ahead, all nodes, 30 days: 9,372,960 rows. That is 18.7 times the Free quota and 18.7 percent of the Professional quota.
2. Day-ahead, all nodes, 365 days: 114,037,680 rows. That is 2.28 times the Professional quota.
3. 5-minute, all nodes, 365 days: 1,368,452,160 rows. That equals 27.4 months of Professional quota.
4. The upshot: Free is for hub work. Node work needs at least Professional, or going to the source.

**C. PJM direct, non-member account.** The Bus Model of 2026-09-16 lists 14,098 buses. The rate is 6 × 50,000 = 300,000 rows a minute.

1. One 5-minute day: 14,098 × 288 = 4,060,224 rows.
2. Calls: ⌈4,060,224 / 50,000⌉ = 82. Time is 82 / 6 = 13.7 minutes. Looking at rows alone gives 13.5 minutes, but calls come in whole numbers. At the member rate it is 0.14 minutes.
3. Now the last 365 days of a single pnode. The first 186 days are live: 186 × 288 = 53,568 rows, 2 calls.
4. The remaining 179 days are in the archive and cannot be filtered by pnode: 179 × 4,060,224 = 726,780,096 rows, 14,536 calls, **40.4 hours**. Zones, hubs and aggregates would add to this. The `type` filter cuts it: 6.2 hours for the 2,153 `GEN` buses, 33.8 hours for the 11,793 `LOAD` buses.
5. The rows you actually want from those 179 days are 51,552. That is 0.007 percent of what you download. At the member rate the same job takes 0.4 hours.
6. The same series on the hosted API is 105,120 rows, 21 percent of the Free quota. This holds only if the `pjm_lmp_real_time_5_min` dataset is in your plan and its history goes back that far. Neither was checked with a key.

Two small checks: in CAISO, one year with a 31-day window is ⌈365 / 31⌉ = 12 requests, which takes at least 60 seconds excluding transfer with the 5-second wait. In EIA, one year of an hourly series is ⌈8,760 / 5,000⌉ = 2 pages.

**D. The UTC trap on a 25-hour day.** On 2026-11-01 US clocks fell back. The ERCOT day is in Central time.

| Step | Start | End | Length |
|---|---|---|---|
| Requested market day, Central | 11-01 00:00 CDT | 11-02 00:00 CST | 25 hours |
| Same day, UTC | 11-01 05:00Z | 11-02 06:00Z | 25 hours |
| How `start="2026-11-01", end="2026-11-02"` is read | 11-01 00:00Z | 11-02 00:00Z | 24 hours |
| That reading in Central | 10-31 19:00 CDT | 11-01 18:00 CST | 24 hours |

1. The time-less call takes only 19 hours of the market day.
2. The last 6 hours are missing, and 5 hours come from the day before.
3. The right window runs from 05:00Z to 06:00Z. You should expect 300 intervals in 5-minute data and 100 in 15-minute data, not 288 and 96. The spring transition day (2026-03-08) is 276 intervals at 5 minutes.

The MISO label is a separate trap. `07:00 EST` is a fixed offset and equals 12:00 UTC. In December that is 06:00 Central. In summer, 07:00 EST matches 07:00 CDT. Because the label marks the end, the interval starts at 06:55 EST.

**E. Completeness.** One hub, 5-minute, Central. October 31, November 1 and November 2, 2026.

1. Expected: 288 + 300 + 288 = **876** rows.
2. The call returns 576 rows without an error. $K$ = 576 / 876 = 65.8 percent.
3. The missing 300 rows match November 1 exactly. The default `error="ignore"` printed that chunk's error and carried on. A forced error on that day in the 0.37.0 decorator gives the same 576 rows.
4. A real case: ISO-NE's preliminary hourly real-time file for 2026-10-15 holds 23 of 24 hours, because hour ending 14 is missing. Release 0.37.0 reads the preliminary file, so $K$ is 95.8 percent. The final file is complete.
5. The fix: do not leave the `error` parameter at its default, and compare every pull with $R_{beklenen}$. For hosted data, `/datasets/{id}/audit` gives `number_of_datapoints` per market day.
:::

::: dikkat
**The code's own traps.** On date ranges the default `error="ignore"` prints the error and carries on. `.env.template` writes `ISONE_APIS_PASSWORD`, while the code reads `ISONE_API_PASSWORD`. `base.py` weakens TLS for the whole process for SPP (`ALL:@SECLEVEL=1`), so do not open other sensitive connections in the same process. A PJM key is hard-coded in the code. Do not use it; get your own key. Release 0.37.0 cannot reach MISO's keyed gateway: MISO changed its certificate chain on 2026-10-22, and as of 2026-12-28 the fix is still only on the `main` branch. Wait for the next release or install from `main`.
:::

::: dikkat
**Retired nodes erase history.** `gridstatus` used to join only on active PJM nodes. A node retired after the delivery date lost its entire history. After the fix, a historical hour returns 13,018 nodes instead of 11,681: 1,337 nodes, or 10.3 percent. If you have an older dataset, recheck it with this release.
:::

## Where to find it in the data

::: veri
**Normalized LMP, open client.** Columns `Interval Start`, `Interval End`, `Location`, `Location Type`, `LMP`, `Energy`, `Congestion`, `Loss`, plus `GHG` in CAISO.

**Hosted datasets.** `GET https://api.gridstatus.io/v1/datasets/{dataset_id}/query`. Example IDs: `pjm_lmp_real_time_5_min`, `nyiso_lmp_real_time_5_min`, `miso_lmp_real_time_5_min_ex_post_final`, `ercot_spp_real_time_15_min`, `caiso_lmp_real_time_5_min`, `spp_lmp_day_ahead_hourly`, `isone_lmp_real_time_5_min_final`.

**Dataset metadata.** `get_dataset_metadata` returns these fields: `earliest_available_time_utc`, `latest_available_time_utc`, `publication_frequency`, `publish_time_column`, `time_index_column`, `primary_key_columns`, `number_of_rows_approximate`.

**Quota.** `/v1/api_usage`: `plan_name`, `limits.api_rows_returned_limit`, `limits.api_rows_per_response_limit`.

**Completeness.** `/datasets/{id}/audit`: `number_of_datapoints`, and counts of unique times, subseries and publish times.

**Raw MISO row.** `https://public-api.misoenergy.org/api/MarketPricing/GetRealTimeFiveMinExPost/Current`: `INTERVAL`, `CPNODE`, `LMP`, `MLC`, `MCC`.

**What this lesson tested.** The method counts, defaults and date-range behavior were read or run in the 0.37.0 package. The hosted client calls are taken from the documentation and were not run with a key. The hosts were probed without a key on 2026-12-28. The results belong to a single test network, whose exit country was not confirmed:

| Target | Result |
|---|---|
| `api.gridstatus.io/openapi.json` | 200 |
| `api.gridstatus.io/v1/datasets` and `/mcp` | 401, reachable, needs a key or a sign-in |
| MISO open API | 200, 2,660 nodes |
| EIA API | 403 `API_KEY_MISSING`, reachable |
| ISO-NE `/transform/csv/` | 403 on a direct call. The client first opens a public page to get a session cookie |
| `webservices.iso-ne.com` | 401, reachable |
| PJM API, ERCOT web and API | 403 |
| `oasis-postings.prod.nysdi.com` (NYISO) | 403 |
| SPP portal | No connection |
| `oasis.caiso.com`, `mis.nyiso.com` | Local DNS did not resolve |

The `gridstatus` `.env.template` file says "The ERCOT API is geo-restricted." Whether the other refusals are geographic is unknown. From a US network the picture was different: on 2026-11-02 `usgrid`, which calls `gridstatus` 0.37, pulled day-ahead prices from ISO-NE, MISO, CAISO, NYISO, SPP and ERCOT ([test record](https://github.com/Egecan33/USA_Energy_Market/blob/main/docs/usgrid.md)). Run the same test from your own exit point before designing a pipeline.
:::
