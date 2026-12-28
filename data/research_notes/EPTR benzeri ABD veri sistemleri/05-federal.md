# US federal and cross-market energy data systems, and the legal basis for market transparency

State of knowledge as of 2026-11-01. All live tests ran on 2026-11-01 between about 18:15 and 18:45 UTC. ISO-level systems (PJM, MISO, ERCOT and so on) belong to the sibling notes; here they appear only where a federal system mirrors them.

Evidence tags. **[P]** primary source I read directly (statute, CFR, Federal Register text, agency page, agency PDF). **[A]** primary page read through a dated Internet Archive snapshot, because the live site refused my client at that moment; the snapshot date is given. **[L]** my own live test against the operator's endpoint. **[L-PUDL]** a number I computed myself from Catalyst Cooperative's open PUDL Parquet copy of the primary data: the arithmetic is mine, the copy is a secondary processing of the primary filing. **[S]** secondary, or a primary page seen only through a search-result summary. Lines under "Inferences" are my reasoning, not sourced fact.

Delay codes follow the baseline: D = delivery or operating day, M = month, Y = year, H = hour, and I add Q = calendar quarter. So M+2 means about two months after the month ends.

How access was handled. I registered nowhere, logged in nowhere, and used no key. I did not use api.data.gov's public `DEMO_KEY`, and I did not look for keys embedded in web apps. When a host refused me I recorded the refusal and did not try to get around it. I used Internet Archive snapshots for public EIA and FERC pages while those hosts refused my client. Partway through, this session's web search budget ran out and the harness said not to route around that through proxies or archive services, so I stopped using archive snapshots at that point and fetched only direct URLs I already held. Unanswered items are listed under "Gaps".

## What do the federal systems offer, and how does each one work inside?

### Takeaway
There is no US EPTR. Federal data is a set of separate collections, each built for its own legal purpose: EIA for statistics, FERC for rate filing, EPA for emissions compliance, DOE for emergencies, NERC for reliability. Nothing federal publishes a market price at hourly national level; the closest things are quarterly-lagged EQR transaction records and ISO mirrors. What the US gives you instead is a depth Turkey does not have: lagged, named, price-bearing, unit-level transaction records, which reconciled to reported net generation within 1% in my one-plant test.

### Cited Findings

#### Access test results, 2026-11-01 (no account, no key)

| Host and request | Time (UTC) | Result |
|---|---|---|
| `GET https://api.eia.gov/v2/` and `.../v2/electricity/rto/region-data/data/?frequency=hourly&data[0]=value&facets[respondent][]=US48&facets[type][]=D&length=2` | 18:15 | 403 JSON `API_KEY_MISSING`, "No api_key was supplied. Please register for one at https://www.eia.gov/opendata/register.php" **[L]** |
| `www.eia.gov/*`, `api.eia.gov/bulk/*` (HEAD and GET) | 18:15 to 18:16 | 403 `AkamaiGHost`, "Access Denied". The bulk denial names `www.eia.gov/opendata/bulk/...` as the denied path **[L]** |
| Same hosts, same client and User-Agent as the 18:16 test | About 18:40 to 18:43 | 200. The block was temporary. Cause not established **[L]** |
| `https://ir.eia.gov/ngs/ngs.html`, `wngsr.csv`, `wngsr.json`, `ngshistory.xls` | 18:15 to 18:32 | 200 through a redirect to a signed URL, see the gas section **[L]** |
| `www.ferc.gov`, `elibrary.ferc.gov/eLibrary/search`, `data.ferc.gov` | 18:16, 18:42 | 403 Cloudflare, repeated **[L]** |
| `eqrreportviewer.ferc.gov`, `ecollection.ferc.gov`, `forms.ferc.gov` | 18:16 to 18:17 | Timed out at 25 s **[L]** |
| `https://api.epa.gov/easey/camd-services/bulk-files`, `.../streaming-services/emissions/apportioned/hourly?...`, `.../facilities-mgmt/facilities/3` | 18:18 | 403 JSON `API_KEY_MISSING`, "An API Key is required but was not provided" **[L]** |
| `https://campd.epa.gov/`, `https://www.epa.gov/*` | 18:18 | 200 **[L]** |
| `https://publicreporting.cftc.gov/resource/72hh-3qpy.json?...` | 18:18 | 200, no token needed **[L]** |
| `https://doe417.pnnl.gov/` | 18:18 | 200, a 481-byte JavaScript app shell **[L]** |
| `https://www.oe.netl.doe.gov/` (the old OE-417 host) | 18:18 | DNS failure **[L]** |
| `https://www.nerc.com/pa/RAPA/gads/...` | 18:32 | 200; page model points to the new `/programs/...` path. Old `.../rrm/TLR/Pages/TLR-Logs.aspx` gave 404 **[L]** |
| `https://www.cmegroup.com/...` settlements and daily bulletin | 18:32, 18:42 | 403 `AkamaiGHost` **[L]** |
| `https://oasis.pjm.com/`, `https://www.oasis.oati.com/` | One attempt each | Timed out **[L]** |
| `www.federalregister.gov` document pages by script | 18:20 | "Request Access" page: "programmatic access to these sites is limited to access to our extensive developer APIs". The API itself works, and so does govinfo.gov **[L]** |

#### EIA Open Data API v2 and bulk files

- **Operator and URL.** U.S. Energy Information Administration. [Documentation](https://www.eia.gov/opendata/documentation.php), [FAQs](https://www.eia.gov/opendata/faqs.php), [home](https://www.eia.gov/opendata/index.php).
- **Coverage.** Over 2 million series ("2M+ data series") **[A, 2026-10-11]** — [docs](https://www.eia.gov/opendata/documentation.php). Electricity child routes include `retail-sales`, `electric-power-operational-data`, `rto`, `state-electricity-profiles`, `operating-generator-capacity`, `facility-fuel` **[A]** — same source.
- **Geographic scope.** US. The `rto` route carries the contiguous-US BAs of EIA-930 **[P]** — [FR 2026-03-23](https://www.govinfo.gov/content/pkg/FR-2026-03-23/html/2026-05643.htm).
- **Access.** Free key by registration. Registration also binds you to an "API Terms of Service Agreement" **[P]** — [home](https://www.eia.gov/opendata/index.php). I did not read those terms.
- **Interface and auth.** REST, JSON by default, XML with `out=xml`. Key in `api_key` query parameter **[A]** — [docs](https://www.eia.gov/opendata/documentation.php). The `gridstatus` client instead sends `X-Api-Key` and a JSON `X-Params` header **[P]** — [eia.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/eia.py).
- **Paging.** Maximum 5,000 rows in JSON, 300 in XML. Past that the API returns as many rows as it can plus a `warning: "parameter out of range"` body rather than an error **[A]** — [docs](https://www.eia.gov/opendata/documentation.php). `gridstatus` notes "pagination breaks if not sorted because api doesn't return in stable order across requests", so always pass `sort` **[P]** — [eia.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/eia.py).
- **Rate limits.** Exact rules are unpublished "due to cybersecurity concerns". Guidance: "if you keep your sustained rate less than ~9,000 per hour and your burst rate beneath 5 per second, your key won't be throttled or temporarily disabled". A ban lasts "between a few seconds and a number of minutes" **[P]** — [FAQs](https://www.eia.gov/opendata/faqs.php).
- **Update behaviour.** APIv2 "directly accesses our public-facing databases. It is updated constantly and not at regular intervals", and APIv1's `update` field is gone **[P]** — [FAQs](https://www.eia.gov/opendata/faqs.php).
- **Bulk files.** Key-free ZIPs. "The API Bulk Download Update runs twice daily at 5 a.m. and 3 p.m. eastern time", available 30 to 45 minutes later **[P]** — [home](https://www.eia.gov/opendata/index.php).
- **Live sizes [L]** — [manifest](https://api.eia.gov/bulk/manifest.txt): `EBA.zip` 700,430,735 bytes, last updated 2026-11-01T05:03:40-05:00; `ELEC.zip` 301,669,563; `NG.zip` 4,443,272. The manifest lists 29 datasets, including `AEO.2026` and `NUC_STATUS`.
- **Trap.** The manifest titles `EBA` "U.S. Electric System Operating Data (Older Than 7 Days)" **[L]**, so the bulk file is not a substitute for the latest week.
- **Licence.** Public domain. Acknowledge as "Source: U.S. Energy Information Administration (Oct 2008)" style with a date. A "Protected materials" clause says items "contributed or licensed by private individuals, companies, or organizations" may need permission **[A, 2026-10-25]** — [copyright](https://www.eia.gov/about/copyrights_reuse.php).
- **Python clients [L]** — PyPI, 2026-11-01: [`gridstatus`](https://pypi.org/pypi/gridstatus/json) 0.37.0 (2026-10-23, BSD), with `list_routes`, `list_facets`, `get_dataset`, `get_grid_monitor`, `get_daily_spots_and_futures`, `get_henry_hub_natural_gas_spot_prices`, `get_facility_fuel`, `get_generators` **[P]** — [eia.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/eia.py). [`myeia`](https://pypi.org/pypi/myeia/json) 0.4.8 (2025-05-16, MIT). [`eiapy`](https://pypi.org/pypi/eiapy/json) 0.1.6 (2022-02-18, MIT, stale). [`pyiso`](https://pypi.org/pypi/pyiso/json) 0.4.0 (2017-11-06, stale).
- **Name collisions on PyPI [L].** [`pudl`](https://pypi.org/pypi/pudl/json) is an Active Directory client, the real package is [`catalystcoop.pudl`](https://pypi.org/pypi/catalystcoop.pudl/json). [`camd`](https://pypi.org/pypi/camd/json) is materials-science software. [`pycot`](https://pypi.org/pypi/pycot/json) is "Cursor On Target".

#### EIA-930 and the Hourly Electric Grid Monitor (the closest thing to `rt-gen`, `rt-cons`, `load-plan`)

- **Operator.** EIA, under OMB 1905-0129 (Electric Power Surveys), form approval to 07/31/2029 **[A, 2026-09-16]** — [instructions](https://www.eia.gov/survey/form/eia_930/instructions.pdf).
- **Covers.** Hourly demand, day-ahead demand forecast, net generation, net generation by energy source, total and neighbour-by-neighbour interchange, demand by subregion **[A]** — same source.
- **Scope.** "63 Balancing Authorities (BAs) in the contiguous United States" **[P]** — [FR 2026-03-23](https://www.govinfo.gov/content/pkg/FR-2026-03-23/html/2026-05643.htm). EIA's own portal says 64 **[P]** — [portal](https://www.eia.gov/electricity/wholesalemarkets/). Discrepancy unresolved.
- **Price granularity.** None. No prices in this dataset.
- **History.** 2015-07-01 onward, 6,231,842 BA-hours and 72 BA codes as of 2026-09-06 **[L-PUDL]** — [hourly operations](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_eia930__hourly_operations.parquet). Generation by source and subregion demand from 2018-07-01 **[S]** — [PUDL EIA-930 docs](https://docs.catalyst.coop/pudl/en/nightly/data_sources/eia930.html).
- **Access.** Six-month CSVs are key-free, API needs a key **[L]**. A plain fetch of the Grid Monitor "about" page returned only navigation text, so I did not read its dashboards **[L]**.
- **API routes.** `electricity/rto/region-data`, `fuel-type-data`, `interchange-data`, `region-sub-ba-data` **[P]** — [eia.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/eia.py).
- **Files, live [L].** [`EIA930_BALANCE_2026_Jul_Dec.csv`](https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv) 32.4 MB so far, `INTERCHANGE` 69.0 MB, `SUBREGION` 18.9 MB, `2026_Jan_Jun` balance 47.1 MB. All three current files had `Last-Modified` 2026-11-01 15:42 GMT.
- **Columns, live [L].** "Balancing Authority", "Data Date", "Hour Number", "Local Time at End of Hour", "UTC Time at End of Hour", "Demand Forecast (MW)", "Demand (MW)", "Net Generation (MW)", "Total Interchange (MW)", "Sum(Valid DIBAs) (MW)", then "(Imputed)" and "(Adjusted)" variants, then one column per energy source with the same variants.

**Who files what, and when [A]** — [instructions](https://www.eia.gov/survey/form/eia_930/instructions.pdf):

| Item | Rule |
|---|---|
| Same-day file | Hourly demand, "no later than within 60 minutes of the end of the operating hour", voluntary within 30 minutes. Generation-only BAs are exempt |
| Daily file | By 7:00 a.m. Eastern Prevailing Time. Yesterday's forecast for today, yesterday's demand, net generation, generation by source |
| Neighbour interchange | "Two-days-prior-to-today's hourly net metered tie line flow with each directly, physically connected balancing authority" |
| Subregion demand | "As soon as available, within one month after the operating day" |
| Time convention | "Hourly integrated values in megawatts by hour ending time". UTC stamp, for example hour ending 1:00 AM EST on March 1, 2017 is `2017-03-01T06:00:00.000Z` |
| DST | Fields HR1 to HR25. On changeover days use the offset stated in the form |
| Expected revision | Submit best estimates on time, "correct the data with a resubmission within 3 days or as soon as the actual data is available" |
| Unexpected revision | "When unexpected reporting errors exceed 10 MWh for any hour, resubmit corrected data... within 30 days" |
| Physical basis | "Ownership and dispatch are irrelevant". EIA says it wants electric system operations "in as purely a physical way as possible" |
| Storage | Electricity into storage is excluded from demand and shown as negative net generation; if a BA cannot do that it uses code `DS` |
| Energy codes | COL, NG, NUC, OIL, WAT, PS, SUN, SNB, WND, WNB, BAT, OES, GEO, OTH, UNK. `SYS` for total |
| BA code | Two to four characters, the ID "used to uniquely identify balancing authorities in the industry's e-tag interchange scheduling system" |

**The calculation.** The form expects demand, net generation and tie flow to "balance hourly" **[A]** — same source. From the live numbers the sign is: Demand = Net generation − Total interchange, with positive interchange meaning net export.

Worked example, ERCO, 2026-07-15 21:00 UTC **[L-PUDL]** — [hourly operations](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_eia930__hourly_operations.parquet):
- Net generation 65,771 minus interchange 822 gives 64,949, which equals reported demand.
- By source: gas 27,532, solar 18,899, coal 8,756, wind 7,848, nuclear 4,996, other 52, hydro 0, battery −2,311. Sum 65,772, one off the total by rounding.
- Day-ahead forecast was 71,385, so forecast error was +6,436 MW, or +9.91% of actual.

The balance does not hold everywhere. July 2026, reported values, test |NG − TI − D| > 1% of D **[L-PUDL]**:

| BA | Mean demand (MWh/h) | Mean (NG−TI−D)/D | Range | Hours failing 1% |
|---|---:|---:|---:|---:|
| PJM | 115,070 | +3.02% | −2.85% to +7.67% | 88.58% |
| MISO | 93,166 | +2.01% | +1.23% to +3.09% | 99.87% |
| CISO | 31,470 | −11.27% | −39.77% to −0.11% | 99.60% |
| TVA | 22,862 | −0.46% | −1.55% to +0.31% | 23.12% |
| SWPP | 43,347 | +0.06% | −0.01% to +12.49% | 0.67% |
| ERCO | 69,184 | 0.00% | 0.00% to +0.01% | 0.00% |

Across all BA codes that month: 60 appear, 53 have demand data, and 8 failed in over half their hours. Those 8 hold 41.9% of total mean demand. 38 codes show zero failing hours, a count that can include the 7 with no demand data **[L-PUDL]**. Adjusted columns barely changed this: 88.58% for PJM and 100.00% for MISO on adjusted data **[L-PUDL]**.

**Preliminary and final.** There is no labelled final state. I compared two PUDL vintages for June 2025, `v2025.9.1` and `stable` (2026-10-14), across ERCO, PJM, MISO, CISO: 720 hours each, and zero changed values in demand, net generation or interchange **[L-PUDL]**. That shows only that nothing moved between those two copies; it says nothing about revisions in the first weeks.

**IDs and how they change.** The BA list churns. Last data dates **[L-PUDL]**: GRMA 2018-05-03, OVEC 2018-12-01, NSB 2020-01-08, EEI 2020-02-29, AEC 2021-09-01, GLHB 2022-09-01, GRIF 2023-11-01, HGMA 2025-06-01, WWA 2025-10-01, WACM and WAUW 2026-04-01. The cause of the 2026 stops is unconfirmed here.

**Energy source break.** New wind, solar, hydro and storage columns replaced `wind`, `solar`, `hydro`, taking effect from 2024half2, so comparing 2025 solar with 2023 solar needs aggregation **[S]** — [PUDL EIA-930 docs](https://docs.catalyst.coop/pudl/en/nightly/data_sources/eia930.html).

**Interchange asymmetry.** "Entity A might report receiving 100 MWh of energy from entity B, while entity B only reports sending 50 MWh", so reported interchange need not conserve energy **[S]** — same source.

**Practical traps.**
- Today, 2026-11-01, is the fall-back day, so one local day has 25 hours.
- Header says "MW", but the form defines hourly integrated values, so values read as MWh.
- At 18:43 UTC the CSV tail showed the last filled demand row for ERCO, PJM, MISO, ISNE, TVA at data date 10/31, hour 24, but CISO at 10/30 **[L]**. Lag differs by BA.
- Local-time columns have gaps and duplicates at DST, and BA reporting time zones may not match location, so use UTC **[S]** — [PUDL docs](https://docs.catalyst.coop/pudl/en/nightly/data_sources/eia930.html).

#### EIA-860, EIA-860M, EIA-860S (plant and generator master data; Turkish `gen-uevcb`, `pp-list`, `lic-pp-list`)

- **Covers.** Existing and planned generators, with boilers, cooling and environmental equipment. "Data are collected from all existing units and from planned units scheduled for initial commercial operation within ten years" **[P]** — [FR 2025-08-28](https://www.govinfo.gov/content/pkg/FR-2025-08-28/html/2025-16450.htm).
- **Threshold.** Total nameplate of 1 MW or more, grid connected **[A, 2026-10-11]** — [860 instructions](https://www.eia.gov/survey/form/eia_860/instructions.pdf).
- **Prices.** None.
- **History.** 2001 to 2025 in PUDL **[S]** — [PUDL 860 docs](https://docs.catalyst.coop/pudl/en/nightly/data_sources/eia860.html).
- **Timing.** Filing runs from the first business day of January to the last business day of February, status as of December 31 **[A]** — [860 instructions](https://www.eia.gov/survey/form/eia_860/instructions.pdf). Final 2025 data released 2026-09-10; next is "June 2027, Early release 2026 data" **[A, 2026-10-24]** — [860 page](https://www.eia.gov/electricity/data/eia860/). So annual is Y+0.7 final, Y+0.5 early.
- **Monthly.** 860M tracks proposed generators due within 12 months and existing ones with changes within one month, about 508 respondents **[P]** — [FR 2025-08-28](https://www.govinfo.gov/content/pkg/FR-2025-08-28/html/2025-16450.htm). Release dated 2026-09-24, next 2026-10-23 **[A, 2026-10-20]** — [860M page](https://www.eia.gov/electricity/data/eia860m/).
- **Format.** ZIP of Excel. [`eia8602025.zip`](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip) 23.6 MB, modified 2026-09-10 **[L]**.
- **IDs.** "The EIA Plant Code is generated and provided by EIA upon the initial submission". Generator ID: "restricted to five characters and cannot be changed once provided to EIA". "Each generator must be uniquely identified within a plant. The EIA cannot use the same generator ID for the new generator that was used for the generator that was replaced". New wind and solar get "a unique generator ID... for each installation phase" **[A]** — [860 instructions](https://www.eia.gov/survey/form/eia_860/instructions.pdf). So the key is (plant code, generator ID), the same shape as `pp_id` plus UEVÇB.
- **Scale.** Latest PUDL slice dated 2026-01-01: 18,011 plants, 38,245 generators, of which OP 26,267, RE 7,318, SB 1,577, P 684, OS 540 **[L-PUDL]** — [generators](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_eia860__scd_generators.parquet).
- **Correction example.** 860M February 2025 was re-released on 2025-04-03 to remove three duplicate generators, GEN10 to GEN12, at Trumbull Energy Center, plant 66918 **[A]** — [860M page](https://www.eia.gov/electricity/data/eia860m/).
- **New in 2026.** EIA-860S, a state air-permit inventory aimed at backup generators, approved by OMB as an emergency collection on 2026-02-12 and now proposed as "an annual voluntary standby form". Reasons given include the "unprecedented surge in electricity demand" and "40 emergency orders issued by DOE under section 202(c)... since January 2025" **[P]** — [FR 2026-07-21](https://www.govinfo.gov/content/pkg/FR-2026-07-21/html/2026-14660.htm).

#### EIA-861 and EIA-861M (retail; Turkish `st-uecm`, `su-uecm`, partly `uecm`)

- **Covers.** Annual retail sale, distribution, transmission and generation by utility, including efficiency and demand response. 861S is a short form; those utilities file the full form "once every eight years". 861M is a sample of about 650 **[P]** — [FR 2025-08-28](https://www.govinfo.gov/content/pkg/FR-2025-08-28/html/2025-16450.htm).
- **Timing.** Final 2025 data on 2026-10-07; next is "August 2027 (early release data)" **[A, 2026-10-24]** — [861 page](https://www.eia.gov/electricity/data/eia861/).
- **Prices.** Average retail price by state and sector via `electricity/retail-sales`, with revenue, sales and customer counts **[A]** — [docs](https://www.eia.gov/opendata/documentation.php).

#### EIA-923 (generation, fuel, stocks; the closest thing to `uevm` plus fuel burn)

- **Covers.** Generation, fuel consumption, fossil stocks and receipts "at the power plant and prime mover level". Monthly about 3,034 plants, annual final adds about 9,528 **[A, late October 2026]** — [923 page](https://www.eia.gov/electricity/data/eia923/).
- **Prices.** Fuel cost in Schedule 2, partly protected, see below.
- **History.** Utility plants from 1970, nonutility from 1999 **[A]** — same source. Coverage 2001 to 2026 in PUDL **[S]** — [PUDL 923 docs](https://docs.catalyst.coop/pudl/en/nightly/data_sources/eia923.html).
- **Due date.** Monthly respondents "by the last day of the month following the reporting period" **[A, 2026-09-28]** — [923 instructions](https://www.eia.gov/survey/form/eia_923/instructions.pdf).
- **Release.** "Monthly (M) release date: October 23, 2026 for August 2026 data". "Annual release date: September 14, 2026; Final release 2025 data". Next monthly: end of November **[A]** — [923 page](https://www.eia.gov/electricity/data/eia923/). So monthly is about M+2. The live ZIP was modified 2026-10-22 and the 2025 ZIP 2026-09-11 **[L]**, one to three days before the page's stated dates.
- **Files.** [`f923_2026.zip`](https://www.eia.gov/electricity/data/eia923/xls/f923_2026.zip) 15.7 MB, [`f923_2025.zip`](https://www.eia.gov/electricity/data/eia923/xls/f923_2025.zip) 23.3 MB **[L]**. Older years move to `archive/xls/`, so URLs change **[A]**.
- **Confidentiality.** Protected: "Total Delivered Cost" at nonutility plants and "Commodity Cost" for all plants in Schedule 2. Stocks in Schedule 4 are withheld "until 3 months after it was collected". "All other information reported on Form EIA-923 is public information and may be publicly released in company identifiable form" **[A]** — [923 instructions](https://www.eia.gov/survey/form/eia_923/instructions.pdf).

**Revision policy [A, 2026-10-11]** — [Technical notes](https://www.eia.gov/electricity/monthly/pdf/technotes.pdf):
- "All monthly survey data are first disseminated as preliminary. These data are revised after the prior year's data are finalized and are disseminated as revised preliminary."
- After final, further revisions are considered "if they make a difference of 1 percent or greater at the national level".
- Estimation is cutoff sampling with model-based ratio estimation, and "data 'missing' due to nonresponse, and data 'missing' due to being out-of-sample are treated in the same manner".
- A regression relates each month's data to annual census regressors. New annual regressors cause "slight revisions to estimated monthly results".

**Measured preliminary-to-final effect [L-PUDL].** March 2025 plant-level net generation, vintage `v2025.9.1` (monthly data) against `stable` (final):

| Measure | Value |
|---|---:|
| Plants, preliminary | 3,154 |
| Plants, final | 13,761 |
| MWh, preliminary | 227,376,257 |
| MWh, final | 270,198,813 |
| Preliminary as share of final | 84.15% |
| Plants in both | 3,151 |
| Their total, preliminary to final | 227,329,902 to 227,324,438 |
| Sum of absolute plant revisions | 448,523 MWh, or 0.197% |
| Plants changed by over 0.5 MWh | 90 |
| Plants changed by over 5% | 38 |

Sources: [v2025.9.1](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/v2025.9.1/core_eia923__monthly_generation_fuel.parquet), [stable](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_eia923__monthly_generation_fuel.parquet). The plant-level totals exclude whatever state-level estimates EIA carries for out-of-sample plants, which I did not check.

**Trap found live.** Plant 3 (Barry, Alabama) has no row at all for June 2025 in PUDL's generation-fuel table, between May and July rows, while CEMS shows 1,049,992 MWh gross that month **[L-PUDL]**. I could not tell whether that gap is in EIA's file or PUDL's. Always test for missing plant-months before summing a year.

**Correction example.** May 2014 nuclear was revised from 62,116 GWh to 62,947 GWh in a re-release dated 2014-08-11 **[A, 2026-08-24]** — [corrections](https://www.eia.gov/electricity/data/eia923/correction.php). "2023 data re-released: August 19, 2025" **[A]** — [923 page](https://www.eia.gov/electricity/data/eia923/).

#### EIA wholesale price pages (the only federal place with electricity prices by hub)

**ICE hub files.**
- "Republished, with permission, from data collected by the Intercontinental Exchange (ICE) and are updated biweekly". Seven major electricity hubs and their gas hubs. "Daily volumes, high and low prices, and weighted-average prices" **[A, 2026-10-29]** — [wholesale page](https://www.eia.gov/electricity/wholesale/).
- History: Mid-C, PJM West, SP15-1, Palo Verde, Mass Hub from 2001; Indiana Hub 2006; SP15-2 and NP15 2009; ERCOT North 2014; gas from March 2014 **[A]** — same source.
- Delay example: posted 2026-10-15 with data through 2026-10-13 **[A]** — [What's New](https://www.eia.gov/about/new/).
- Live: [`ice_electric-2026.xlsx`](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx) 81,550 bytes, modified 2026-10-28 **[L]**.
- Limit: "If a certain hub or time period does not appear, EIA does not have access to it... The data and methodology would have to be obtained directly from ICE" **[A]**.
- Licence: the "with permission" wording plus EIA's "Protected materials" clause means I would not assume public-domain status for these files. That is my reading.

**Wholesale Electricity Market Portal.**
- Launched March 2024 for the seven RTOs. Day-ahead LMP, real-time LMP, actual and forecast load, fuel mix, interchange, temperature **[P]** — [portal](https://www.eia.gov/electricity/wholesalemarkets/).
- "The most frequently the Portal will update data is hourly." "Data are available via the dashboards... as well as via flat files for bulk download. Data are not currently available via the API" **[P]** — same source.
- File naming as listed in a 2025-08-19 snapshot: `csv/pjm_lmp_da_hr_zones_2025.csv`, `csv/ercot_lmp_da_hr_hubs_2024.csv`, `csv/pjm_lmp_rt_5min_zones_2024Q4.csv`, `csv/ercot_lmp_rt_15min_hubs_2024Q2.csv`, `csv/nyiso_gen_all_5min_2023Q2.csv` **[A]** — [data page](https://www.eia.gov/electricity/wholesalemarkets/data.php).
- Live: two named files return `application/octet-stream`, both `Last-Modified` 2025-06-24 **[L]**.
- **Soft 404 trap.** My guessed 2026 names (`pjm_lmp_da_hr_hubs_2026.csv`, `ercot_lmp_da_hr_hubs_2026.csv`) returned HTTP 200 with `text/html` and 55,902 bytes **[L]**. The status code proves nothing; check `Content-Type`.

**Today in Energy Daily Prices.** "Prices are updated each weekday (excluding federal holidays), typically between 7:30 and 8:30 a.m.", with regional gas, electricity and spark spread. Sources: "CME Group, Refinitiv, an LSEG business, SNL Energy, AAA Fuel Gauge Report" **[P]** — [prices page](https://www.eia.gov/todayinenergy/prices.php). `gridstatus` parses this page in `get_daily_spots_and_futures` **[P]** — [eia.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/eia.py).

#### FERC Electric Quarterly Report (EQR)

- **Operator.** FERC. Rule: [18 CFR 35.10b](https://www.law.cornell.edu/cfr/text/18/35.10b). Current guidance: [Order 917 page](https://www.ferc.gov/order-917) **[A, 2026-05-07]**.
- **Covers.** Contract data and transaction data for market-based and cost-based sales, and transmission contracts **[P]** — [Order 917](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm).
- **Scope.** National, except ERCOT: FPA 220 "shall not apply" to transactions within ERCOT **[P]** — [16 USC 824t(f)](https://www.law.cornell.edu/uscode/text/16/824t). Entities selling within ERCOT, or solely in Alaska or Hawaii, fall outside "non-public utility" **[P]** — [35.10b(a)](https://www.law.cornell.edu/cfr/text/18/35.10b).
- **Who files.** Every public utility, plus non-public utilities above 4,000,000 MWh of annual wholesale sales, on the three-year average from EIA-861 **[P]** — [35.10b(b)](https://www.law.cornell.edu/cfr/text/18/35.10b). Excludes co-op sales to members and certain long-term cost-based statutory sales **[P]** — [35.10b(c)](https://www.law.cornell.edu/cfr/text/18/35.10b). Filing is a condition of keeping market-based rate authority **[P]** — [Order 917 P 2](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm).
- **Price granularity.** Per transaction, at the reported point of delivery. In ISO markets the increment follows settlement, including five-minute rows **[P]** — Order 917 P 92.
- **History.** EQR began in 2002 **[P]** — Order 917 P 2. FERC plans to convert 2013 Q3 onward to the new format; earlier data it declined to migrate **[P]** — Order 917 PP 45, 49.
- **Volume.** PUDL holds 52 quarterly files, 125.42 GB, 2013q3 to 2026q2, last modified 2026-09-02. Rows: 17,295,315 in 2013q3 and 151,747,687 in 2026q2, a factor of 8.77 **[L]** — [PUDL bucket](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/ferceqr/core_ferceqr__transactions/2026q2.parquet). 4,019 companies in 2026q1 identity data **[L]**.
- **Access.** Public but FERC's hosts refused me or timed out **[L]**. PUDL mirrors it without an account, CC-BY-4.0 **[L]** — [datapackage](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/ferceqr/ferceqr_parquet_datapackage.json).
- **Privacy trap.** PUDL's `core_ferceqr__quarterly_identity` carries individual contact names, phones and emails **[L]**. Keep those out of any product.
- **Licence.** FERC's own reuse terms not read.

**Timing, and a trap in the CFR.** The CFR text at Cornell already reads July 31 for Q1, October 31 for Q2, January 31 for Q3, April 30 for Q4 **[P]** — [35.10b](https://www.law.cornell.edu/cfr/text/18/35.10b). But FERC says it "will not implement this change until the new XBRL-CSV system is operational" **[P]** — Order 917 P 64. Staff confirmed "the 2026 Q2 EQR filings, which are due by July 31, 2026" **[A]** — [Order 917 page](https://www.ferc.gov/order-917). So today's real deadline is one month after the quarter, and the CFR describes a future state. "The Commission has not yet set forth a timeline" **[A]** — same source.

**Order 917, in force 2026-05-26 [P]** — [91 FR 14306](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm), [staff guidance notice](https://www.govinfo.gov/content/pkg/FR-2026-05-08/html/2026-09191.htm):

| Item | Change | Para |
|---|---|---|
| Standard | XBRL-CSV replaces the current system; timeline depends on technical conferences | 35 to 39 |
| Window | Four months after quarter end, with optional rolling append, once the system is live | 64 to 67 |
| RTO reports | New 35.10b(d): each RTO/ISO prepares transaction data reports for its participants, initial by end of next quarter, revised three months later | 86 to 89 |
| Refile dates | If a revised report causes a refile: Q1 by Oct 31, Q2 by Jan 31, Q3 by Apr 30, Q4 by Jul 31 | 90 |
| Settlement cycle | MISO quarterly report expected to combine S55 and S105 data | 93 |
| Mapping | RTOs must map settlement billing elements to product names and publish the mapping | 38 |
| Five-minute data | Retained, because aggregation "may hinder" oversight | 92 |
| Refiling | Must refile material errors. "Material" stays undefined. 12-quarter horizon kept, 20 rejected | 109 to 116 |
| Removed now | Capacity reassignments (Field 30), index publisher fields (13, 71 to 74, Appendix G), exchange or broker field (54), `BA-Billing Adjustment` class | 117 to 136 |
| Dictionary | v3.5 until the new system, then v4.0 | 117 to 118 |
| Precision | Quantity and price rise to ten decimals | 338 |
| Standardized quantity | Required for all contracts, not only those from 2013-07-01 | 341 |
| Price changes | Each price change is a separate line, not aggregated | 315 |

Resettlements: FERC accepts that some "cannot be reported meaningfully in the EQR, because the resettled data may span multiple quarters and the data may be aggregated or netted" **[P]** — Order 917 P 113. So EQR never fully catches an ISO's late resettlements.

**Key fields, v3.5 [A, 2026-09-17]** — [Data Dictionary](https://www.ferc.gov/sites/default/files/2020-11/Data_Dictionary_V3_5_Clean.pdf):
- Field 53 Trade Date, 56 Time Zone, 57 PODBA, 58 PODSL, 64 Transaction Quantity, 65 Price, 66 Rate Units, 67 Standardized Quantity, 68 Standardized Price, 69 Total Transmission Charge, 70 Total Transaction Charge.
- Price "cannot be averaged or otherwise aggregated".
- Identity: Field 70 = Field 64 × Field 65 + Field 69.
- Time zones include standard, daylight and prevailing codes: ES, ED, EP, CS, CD, CP, MS, MD, MP, PS, PD, PP, AS, AD, AP.

**What it looks like [L]**, first 2,000,000 rows of 2026q2 (alphabetically early sellers, 180 sellers, so not a random sample) — [transactions](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/ferceqr/core_ferceqr__transactions/2026q2.parquet):
- Product: ENERGY 1,880,737 rows; SPINNING RESERVE 46,380; OTHER 35,306; REGULATION & FREQUENCY RESPONSE 24,542; SUPPLEMENTAL RESERVE 10,789; FUEL CHARGE 1,420; UPLIFT 602; CAPACITY 178.
- Increment: `5` 1,866,958; `H` 119,646; month, day and year rows few.
- Time zone: EP 1,086,560; ED 738,766; CD 87,895; ES 52,441; CP 23,756; MP 10,288.
- Top customers: PJM Settlement 836,084; ISO-NE plus ISO New England 736,500 under two spellings; NYISO 249,379; Southwest Power Pool 111,572 under two spellings; Google Energy 50,335.
- Identity check on ENERGY rows: Quantity × Price + Transmission = Total Charge in 100.0% of rows within 1% plus $0.02. 21.36% have negative quantity, 3.02% negative price.
- Rows name the node, for example `NEWARKEC18 KV   CTG11`.

**Worked example: two-settlement arithmetic in EQR, Newark Energy Center, hour beginning 2026-06-06 16:00 EP [L]:**

| Node | Day-ahead `H` MWh at $58.33 | Real-time `5` MWh, 12 rows | Real-time average $ |
|---|---:|---:|---:|
| CTG11 | 206.18 | −20.16 | 33.02 |
| CTG12 | 206.18 | −19.93 | 32.28 |
| STG10 | 228.94 | −27.63 | 37.42 |
| Total | 641.30 | −67.72 | |

- Implied metered output: 641.30 − 67.72 = 573.58 MWh.
- Revenue: 641.30 × 58.33 = $37,407.03, plus real-time −$2,342.94, gives $35,064.09, an average of $61.13/MWh.
- Rule shape: Revenue = q_DA × LMP_DA + (q_actual − q_DA) × LMP_RT. Reading the 5-minute rows as deviations from day-ahead is my inference, and the reconciliation below supports it.

#### FERC Form 1

- **Who and when.** Major electric utilities and licensees, due April 18 **[P]** — [18 CFR 141.1](https://www.law.cornell.edu/cfr/text/18/141.1).
- **Format.** XBRL now, Visual FoxPro historically. 1994 to 2025 in PUDL **[S]** — [PUDL Form 1 docs](https://docs.catalyst.coop/pudl/en/nightly/data_sources/ferc1.html). "Historical VFP" downloads are listed by FERC **[A]** — [FERC page](https://www.ferc.gov/general-information-0/electric-industry-forms/form-1-1-f-3-q-electric-historical-vfp-data).
- **Inner workings.** New XBRL filings reach "FERC's RSS feed on a rolling basis. Revisions and late filings typically continue to trickle in for months" **[S]** — same PUDL page.
- **Use.** Annual plant cost and fuel, utility finances. No market prices.

#### FERC Form 714

- **Who and when.** Every electric utility operating a BA, plus planning areas with peak above 200 MW. Due each June 1 **[P]** — [18 CFR 141.51](https://www.law.cornell.edu/cfr/text/18/141.51).
- **Covers.** Hourly demand by BA or planning area, annual demand forecast, respondent table with EIA codes **[S]** — [PUDL 714 docs](https://docs.catalyst.coop/pudl/en/nightly/data_sources/ferc714.html).
- **History and format.** 2006 to 2010 in a 2021 CSV archive of 13 files, 56 MB; 2011 onward "on the e-Forms portal" after the XBRL upgrade of October 2021 **[A]** — [Form 714 data page](https://www.ferc.gov/industries-data/electric/general-information/electric-industry-forms/form-no-714-annual-electric/data).
- **Live.** 19,520,949 rows from 2006-01-01 to 2026-01-01 **[L-PUDL]** — [hourly demand](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_ferc714__hourly_planning_area_demand.parquet).
- **ID trap.** One EIA code maps to several respondents: EIA 14725 appears as PJM Interconnection plus six PJM hub respondents that have no XBRL ID **[L-PUDL]** — [respondents](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_ferc714__respondent_id.parquet).

Check against EIA-930, 2025. Form 714 is by report year; EIA-930 is the 8,760 hours from 2025-01-01 06:00 UTC, so the windows differ by a few hours **[L-PUDL]**:

| Respondent | Form 714 TWh | EIA-930 TWh | Ratio |
|---|---:|---:|---:|
| PJM | 828.14 | 841.19 | 0.9845 |
| CAISO | 226.76 | 222.98 | 1.0170 |

#### FERC Form 552, Data.FERC.gov, eLibrary

- **Form 552.** See the gas section.
- **Data.FERC.gov.** FERC says it launched this site with market-based rate data, annual charges data and Form 552 data **[S]** — [FERC announcement](https://ferc.gov/news-events/news/ferc-launches-new-data-website-datafercgov). I could not read it: 403 **[L]**. FERC's site navigation also lists an "Open Data Portal" **[A, 2026-05-07]** — [FERC page](https://www.ferc.gov/order-917).
- **eLibrary.** The docket system at `elibrary.ferc.gov/eLibrary/search`; subscribe by docket through eSubscription **[P]** — [FR 2026-05-08](https://www.govinfo.gov/content/pkg/FR-2026-05-08/html/2026-09191.htm). Blocked for my client **[L]**. Dockets that matter here: RM23-9 (Order 917), ER02-2001 (EQR), IC25-17 (FERC-920), IC26-5 (FERC-552 and 549E), PL03-3 (price indices) **[P]** — same FR notices. FERC estimates the EQR collection at 14,688 responses and 265,853 burden hours a year **[P]** — [FR 2026-02-17](https://www.govinfo.gov/content/pkg/FR-2026-02-17/html/2026-03012.htm).

#### OASIS (Open Access Same-Time Information System; Turkish `line-capacities`, `capacity-demand`, `nominal-capacity`)

- **Operator.** Each transmission provider, alone or jointly, or a delegated ISO or similar "Responsible Party" **[P]** — [18 CFR 37.5(a)](https://www.law.cornell.edu/cfr/text/18/37.5). So there is no single URL.
- **Covers.** Transfer capability, transmission products and prices, ancillary offerings, requests and responses, schedules, other communications, study times **[P]** — [18 CFR 37.6](https://www.law.cornell.edu/cfr/text/18/37.6).
- **Definitions.** ATC is capability "remaining in the physical transmission network for further commercial activity over and above already committed uses"; TTC, CBM and TRM are defined alongside **[P]** — same source.
- **Update rule.** Posted capability updates when reservations change or "whenever the estimate for the path changes by more than 10 percent", and "all updating of hourly information shall be made on the hour". Non-firm posted for 30 days by hour and days **[P]** — same source.
- **Retention trap.** Audit data stays online 90 days, ATC and TTC only 20 days, then five years on request **[P]** — [18 CFR 37.7](https://www.law.cornell.edu/cfr/text/18/37.7). Scrape daily or lose it.
- **Automated access is protected.** A Responsible Party "may not deny or restrict access to an OASIS user merely because that user makes automated computer-to-computer file transfers or queries, or extensive requests for data" **[P]** — [18 CFR 37.5(c)](https://www.law.cornell.edu/cfr/text/18/37.5). It may limit "grossly inefficient" access, notifying FERC within two business days **[P]** — 37.5(d).
- **Live test.** Two nodes timed out **[L]**. No data read.

#### EPA CAMPD

See the next question for the card and the comparison with UEVM.

#### EPA eGRID

- **Covers.** "Almost all electric power generated in the United States": emissions, rates, generation, heat input, resource mix **[P]** — [eGRID](https://www.epa.gov/egrid).
- **Timing.** Latest is 2023 data: released 2025-01-15, Revision 1 2025-01-17, Revision 2 2025-06-12 **[L]** — [download page](https://www.epa.gov/egrid/download-data). So data year plus about 13 months at best. The home page, last updated 2026-09-21, still calls 2023 the latest **[L]** — [eGRID](https://www.epa.gov/egrid).
- **Format.** XLSX plus PDF technical guide **[L]** — download page.
- **Licence.** "Under the public domain and is available for use both non-commercially and commercially" **[P]** — [eGRID Q&A](https://www.epa.gov/egrid/egrid-questions-and-answers).
- **Calculation.** Grid gross loss is an estimate of energy lost in supply, "about 5%" nationally, published for each interconnection, using EIA's method **[P]** — same source. This is the nearest federal parallel to `iskk`, but annual and interconnection-wide. I did not read the technical guide, so I give no emission-rate formula here.

#### NERC GADS and other NERC data

- **Operator and URL.** NERC, [GADS page](https://www.nerc.com/programs/reliability-assessment--performance-analysis/generating-availability-data-system).
- **Covers.** Performance of generating equipment. Started 1982, building on collection from 1963 **[L]** — same page.
- **Who reports.** Mandatory for registered entities: conventional units of 20 MW or more; wind plants of 75 MW or more with commercial operation from 2005-01-01; solar plants of 20 MW or more. Category 2 Generator Owners not until registration effective May 2026 or later **[L]** — same page.
- **Access.** Reporting access needs a webCARES digital certificate **[L]**. Unit data is confidential.
- **Key primary evidence.** On 2025-12-18 NERC refused the SPP Market Monitoring Unit's second request for unit-specific GADS data, stating GADS is Confidential Information under Section 1500 of its Rules of Procedure, that the data was sought for market monitoring rather than reliability, and that "generation outage data is already available" **[P]** — [NERC letter](https://www.nerc.com/globalassets/programs/rapa/gads/response-to-request-for-confidential-information_dec2025.pdf).
- **Later.** On 2026-02-05 NERC remanded the appeal for notice and comment by affected entities, with at least 21 days' notice before any release **[P]** — [NERC appeal decision](https://www.nerc.com/globalassets/programs/rapa/gads/feb.-5-2026-response-to-spp-mmu-appeal-under-section-1503-rop.pdf). I found no outcome.
- **Public reports.** I could not confirm the current location of NERC's public statistics or TLR logs. The old TLR path gives 404 **[L]**.

#### DOE-417 (formerly OE-417; nearest to Turkish outage events, narrowly)

- **Operator and URL.** DOE; hosted at [doe417.pnnl.gov](https://doe417.pnnl.gov/) (Pacific Northwest National Laboratory host). The old `oe.netl.doe.gov` host no longer resolves **[L]**.
- **Covers.** Emergency incidents and disturbances, filed under "Section 13(b) of the Federal Energy Administration Act of 1974" **[L]** — [app bundle](https://doe417.pnnl.gov/assets/index-DByRIFD9.js).
- **History and files.** "Annual Summaries" for 2000 to 2025, PDF, plus spreadsheet: `.xls` before 2024, `.xlsx` from 2024, named `{year}_Annual_Summary.{ext}` **[L]** — same bundle. I did not locate the download path that the app calls.
- **Filing timing [L]** — same bundle:

| Boxes | Examples | Deadline |
|---|---|---|
| 1 to 9 | Physical attack with major impact, voltage reduction of 3% or more, public appeals | Within 1 hour |
| 10 to 13 | Loss of service to over 50,000 customers for 1 hour or more, fuel supply emergencies | Within 6 hours |
| 14 | Attempted cyber compromise | End of next calendar day |
| 15 to 27 | System reports | Later of 24 hours or end of next business day (4:00 p.m. local) |
| Final | Schedule 2 and final status | Within 72 hours |

- **Confidentiality.** Lines C, D and Schedule 2 are withheld where FOIA exemptions apply **[L]** — same bundle.
- **Trap.** The site is a JavaScript app, so a plain fetch gets a 481-byte shell **[L]**.

#### PUDL (cross-market data layer; closest open analogue to what eptr2 does)

- **Operator.** Catalyst Cooperative, [PUDL docs](https://docs.catalyst.coop/pudl/en/nightly/data_access.html).
- **Covers.** EIA-860, 861, 923, 930, EPA CEMS, FERC 1, 2, 6, 60, 714, EQR and others **[P]** — same source.
- **Access.** Anonymous public bucket, listing allowed **[L]** — [bucket](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_epacems__hourly_emissions.parquet). `stable/` had 422 objects from release dated 2026-10-14, and 34 prefixes including monthly vintages **[L]**.
- **Licence.** CC-BY-4.0 for the EQR package **[L]** — [datapackage](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/ferceqr/ferceqr_parquet_datapackage.json). Client package is MIT **[L]**.
- **Why it matters.** Dated vintages let me measure revisions, as in the EIA-923 table above, and Parquet range reads let one query touch a 4.9 GB file for a single plant. My multi-query scripts took about 13 to 45 s in total **[L]**.
- **Coverage as of 2026-10-14 release [L-PUDL]:** CEMS to 2026-07-01, EIA-930 to 2026-09-06, EIA-923 to June 2026 (`incremental_ytd`), Form 714 to end-2025, EQR to 2026q2.

### Inferences
- **The federal layer is a slow truth layer, not a trading feed.** Fast rows are EIA-930 and weekly gas; everything with unit detail or a price arrives one month to a year later.
- **`Last-Modified` is a change detector, not a publication time.** EIA-923 ZIPs carry stamps one to three days before the page's stated release, and WNGSR files carry a stamp 55 minutes before the 10:30 release. Poll headers to detect a new file, but do not record the stamp as the moment the market could see it.
- **The biggest measurement issue in EIA-930 is not noise.** A persistent +3% in PJM and −11% in CISO look like definitional differences between what those BAs report as demand and as generation, such as behind-the-meter or settlement-only resources. I could not confirm a cause, and reading CISO's −39.77% minimum as storage-related is a guess. Any balance-based pipeline should test by BA, not assume ERCO's clean identity.
- **Order 917 lengthens public lag.** A four-month window, when it arrives, shifts public availability by about three months in exchange for better settled data, unless sellers use rolling append.
- **For a Tideseed "eptr2 for US federal", three clients cover most value:** EIA API v2 with bulk fallback, EPA CAM with a key, and PUDL for EQR and vintages. There is no single ticket concept: EIA and EPA each use their own key, CFTC needs none.

### Gaps
- EIA API v2 itself: I could not test any data route without a key, so all route behaviour is documentation or client code.
- EIA API Terms of Service and FERC, CFTC, EPA CAMPD reuse terms: not read. Redistribution by a commercial product needs checking, especially ICE-sourced and LSEG-sourced series.
- EIA's own definition of the "(Adjusted)" columns. The imputation itself is documented (corrected 2026-12-28) **[P]** — [About the EIA-930 data, "Imputation"](https://www.eia.gov/electricity/930-content/about.html). Hourly BA values are published as reported. Demand that is missing, negative, zero or at least 1.5 times the BA's past maximum takes the forecast, then the previous hour, then the same hour of the day before; net generation follows the last two steps, and anomalous total interchange becomes 0. In the six-month file the adjusted value equals the imputed one where there is one and the reported one elsewhere **[L]**.
- Why `www.eia.gov` returned 403 at 18:15 to 18:16 UTC and 200 by about 18:40, and whether a browser would be served by FERC, CME or Williams. I did not test any of that.
- FERC's EQR native download format, as its hosts were unreachable. PUDL's parquet is what I saw.
- 2026 flat files on the EIA Portal. Two 2025-era files were last modified 2025-06-24, and whether later files exist is unconfirmed.

## How close is EPA CAMPD to a plant-level generation feed such as UEVM or real-time generation by plant?

### Takeaway
Very close in shape, not in level or timing. CAMPD gives hourly unit-level gross load, which tracked settled sales at 0.9997 hourly correlation in my one plant test and ran about 3% to 7% above net on the plants tested. But it arrives quarterly, so it behaves like a late UEVM rather than a real-time feed, and it only covers fuel-burning units, so wind, solar, hydro and nuclear are absent. On generation, the best one-plant UEVM stand-in is actually EQR, which landed within 0.6% of EIA-923 net.

### Cited Findings

#### CAMPD card

- **Operator.** EPA. The CAM API Portal now names the "Industrial Power & Processing Division (IPPD)" **[P]** — [CAM API portal](https://www.epa.gov/power-sector/cam-api-portal). The eGRID citation still names "Clean Air and Power Division" **[P]** — [eGRID Q&A](https://www.epa.gov/egrid/egrid-questions-and-answers), and older pages say Clean Air Markets Division **[P]** — [cam-api-examples](https://raw.githubusercontent.com/USEPA/cam-api-examples/main/README.md).
- **URL.** [campd.epa.gov](https://campd.epa.gov/), [CAM API portal](https://www.epa.gov/power-sector/cam-api-portal).
- **Covers.** "Allowance, compliance, emissions and facility/unit attributes data collected under EPA's federal market-based trading programs" **[P]** — portal. Hourly CO2, SO2, NOx and gross load **[S]** — [PUDL CEMS docs](https://docs.catalyst.coop/pudl/en/nightly/data_sources/epacems.html).
- **Scope.** Units in scope of 40 CFR Part 75; exemptions cover retired units, old simple-cycle turbines, some non-utility units, generators of 25 MW or less, and more **[S]** — same PUDL page.
- **Prices.** None.
- **History.** 1995 Q1 to 2026 Q2 in PUDL, 1,017,999,168 rows in 10,180 row groups, maximum stamp 2026-07-01 **[L-PUDL]** — [CEMS](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_epacems__hourly_emissions.parquet).
- **Access.** Web app open. API needs a key, tested: 403 `API_KEY_MISSING` **[L]**.
- **Interface.** REST with Swagger for streaming, CAMD services (bulk), emissions, facilities, monitoring plans, QA, master data **[P]** — portal, for example [streaming swagger](https://api.epa.gov/easey/streaming-services/swagger). EPA's README tells users wanting a year of hourly data to use the bulk demo rather than streaming **[P]** — [README](https://raw.githubusercontent.com/USEPA/cam-api-examples/main/README.md).
- **Auth.** A data.gov key via `X-Api-Key` header or `api_key` query **[P]** — [api.data.gov manual](https://api.data.gov/docs/developer-manual/).
- **Rate limits.** Defaults: 1,000 requests per hour per key, "may vary by service". `DEMO_KEY`: 30 per hour and 50 per day per IP. I did not use it **[P]** — same source. CAM-specific limits unconfirmed.
- **Two data states.** "The data obtained through CAMPD and the supporting APIs come from the raw data submitted to ECMPS and have emissions data that are apportioned for units with complex configurations, whereas the emissions data found in ECMPS are raw reported data without apportionment" **[P]** — portal.
- **Python.** EPA's own Python and R [examples](https://github.com/USEPA/cam-api-examples), not a package **[P]**. PUDL for parquet.

#### How the numbers are made

- **Filing.** Electronic report "within 30 days following the end of each calendar quarter" **[P]** — [40 CFR 75.64](https://www.law.cornell.edu/cfr/text/40/75.64). "EPA releases the hourly CEMS data on a quarterly basis, with a lag of 2-3 months" **[S]** — [PUDL docs](https://docs.catalyst.coop/pudl/en/nightly/data_sources/epacems.html). Consistent with Q2 2026 data in a release dated 2026-10-14 **[L-PUDL]**.
- **Hourly record.** "Hourly gross unit load (rounded to nearest MWge)", or steam load; unit operating time as a fraction of the hour **[P]** — [40 CFR 75.57](https://www.law.cornell.edu/cfr/text/40/75.57). Note "MWge": gross, electrical.
- **CO2.** E_h = K × C_h × Q_h, with K = 5.7 × 10⁻⁷ tons/scf per %CO2, C_h wet-basis %CO2, Q_h wet flow in scfh (Eq. F-11) **[P]** — [Appendix F](https://www.law.cornell.edu/cfr/text/40/appendix-F_to_part_75).
- **Heat input from stack.** HI = Q_w × (1/F_c) × (%CO2w/100) (Eq. F-15) **[P]** — same source.
- **Heat input from gas meter.** HI_g = (Q_g × GCV_g) / 10⁶ (Eq. F-20) **[P]** — same source.
- **Missing data.** Tiered by monitor availability. For SO2, at 95.0% or better a gap of 24 hours or less uses the mean of the hour before and after. At 90.0% to 95.0% the same applies only to gaps of 8 hours or less, and longer gaps use lookback rules **[P]** — [40 CFR 75.33](https://www.law.cornell.edu/cfr/text/40/75.33). So a substitute value is a compliance estimate, not a measurement.

Worked example of Eq. F-11, illustrative: 11% CO2 and 80,000,000 scfh give 5.7 × 10⁻⁷ × 11 × 80,000,000 = 501.6 tons/hour.

Measurement codes, W. A. Parish (EIA 3470), 2025, 70,080 unit-hours **[L-PUDL]**: CO2 `Measured` 43,154 (61.58%), null 26,248 (37.45%), `Measured and Substitute` 663, `Substitute` 15. Every unit has 8,760 rows, and the null share lines up with the units' average operating time, so nulls appear to be non-operating hours.

Trap from the same plant, 2025-07-15 20:00 UTC: unit WAP6 shows gross load 0 with 278.6 MMBtu of heat input **[L-PUDL]**. Zero load does not mean zero burn, so do not divide without a guard.

#### Level: gross against net

| Plant, EIA ID | Year | CEMS gross MWh | EIA-923 net MWh | Net/gross |
|---|---|---:|---:|---:|
| W. A. Parish, 3470 (TX) | 2025 | 16,750,702 | 15,578,685 | 0.9300 |
| Forney, 55480 (TX) | 2025 | 10,258,688 | 9,979,672 | 0.9728 |
| Barry, 3 (AL), excluding June | 2025 | 12,818,724 | 12,486,289 | 0.9741 |

All **[L-PUDL]**. By month the ratio was stable: Parish 0.923 to 0.938, Forney 0.962 to 0.977, Barry 0.968 to 0.984. Barry's raw annual figure, 0.9003, is wrong because June 2025 has no EIA-923 row, as noted earlier.

Heat input agrees closely. Forney, July 2025: 7,804,684 MMBtu in CEMS against 7,782,264 in EIA-923 **[L-PUDL]**.

#### Shape and hour stamp: ERCOT coal, July 2025

CEMS gross for 9 of 11 ERCOT coal plants, summed by hour, against EIA-930 ERCO coal, lag test on 744 hours **[L-PUDL]**:

| CEMS stamp shifted by | Correlation | Mean absolute error after scaling (MWh) |
|---:|---:|---:|
| −2 h | 0.6201 | 855 |
| −1 h | 0.7716 | 653 |
| 0 | 0.9150 | 410 |
| **+1 h** | **0.9857** | **178** |
| +2 h | 0.9244 | 388 |

- The best fit at +1 hour shows PUDL's CEMS stamp behaves as hour-beginning while EIA-930 is hour-ending **[L-PUDL]**. Joining on the raw timestamps drops correlation from 0.986 to 0.915 and more than doubles the error.
- Error at the best lag is 2.17% of mean hourly coal output, 8,210 MWh.
- Monthly: EIA-930 coal 6,108,014, EIA-923 coal for the 11 mapped plants 6,006,881, CEMS gross 7,032,197. So EIA-930/923 is 1.0168 and CEMS/923 is 1.1707, with the caveat that CEMS includes gas burned in the same units.

#### Three-way reconciliation: one plant, one month

Newark Energy Center, EIA plant 58079, NJ, PJM, June 2026 **[L, L-PUDL]** — [EQR](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/ferceqr/core_ferceqr__transactions/2026q2.parquet), [CEMS](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_epacems__hourly_emissions.parquet), [EIA-923](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_eia923__monthly_generation_fuel.parquet):

| Source | Definition | MWh |
|---|---|---:|
| EQR day-ahead `H` | Settled day-ahead sale, three nodes | 189,502.0 |
| EQR real-time `5` | Net deviations | +3,258.3 |
| **EQR total** | **Settled energy to PJM Settlement** | **192,760.3** |
| EIA-923 | CA 71,059 + CT 120,529, status `incremental_ytd` | **191,588** |
| CEMS | Units U001 95,099 + U002 103,499, gross | **198,598** |

- EQR/EIA-923 = 1.0061. EIA-923/CEMS = 0.9647. EQR/CEMS = 0.9706.
- Hourly correlation of EQR against CEMS, over 439 hours: 0.9997 when aligned as EP + 4 h = UTC; 0.617 at +3 h and 0.613 at +5 h.
- Value: $10,144,215 energy, average $52.63/MWh.
- Same plant, June 2025: EIA-923/CEMS = 174,703 / 180,398 = 0.9684, close to June 2026's 0.9647.
- EQR reports three generator nodes while CEMS has two emission units. My reading is that the steam turbine has no stack of its own and CEMS gross already includes its output, since totals match only on that basis.

#### Comparison with Turkish plant data

| Feature | `rt-gen` by plant | `uevm` | CAMPD | EIA-923 | EQR |
|---|---|---|---|---|---|
| Unit of account | Plant, `pp_id` | Plant, `pp_id` | Emission unit | Plant and prime mover | Seller, delivery point, often node |
| Period | Hour | Hour | Hour | Month | 5 minute or hour in ISOs |
| Basis | Operational | Settled metered | Gross, monitored | Net, reported | Settled sale |
| Delay | D+1 | M+1 | About 2 to 3 months after quarter end | About M+2 | 1 to 2 months after quarter end today |
| Fuel coverage | All | All | Fuel-burning only | All at 1 MW+ | Sellers filing EQR, not ERCOT |
| Named plant | Yes | Yes | Yes | Yes | Yes where node is reported |

Turkish delays come from the [baseline](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html) (`rt-gen` plant D+1, `uevm` M+1).

### Inferences
- **Use a two-step method for US plant truth.** Take hourly shape from CEMS, then scale to net by a plant-specific monthly factor from EIA-923. On the plants tested the factor was stable within about 1.5 percentage points across months.
- **CAMPD should map to `uevm` conceptually, not `rt-gen`.** Its value is hour-by-hour unit truth with a long delay. EPİAŞ's plant-level `rt-gen` at D+1 has no public US federal equivalent, and from the baseline's list that remains true for anything at plant level before delivery.
- **EQR is a stronger UEVM analogue than the brief assumed, but only where sellers report by node.** My result rests on one plant. Sellers may report aggregated across nodes or by zone, and I did not measure how common node-level reporting is.
- **Baseline hypothesis answered: company-level positions are public in the US, with a lag.** EQR shows seller, customer, node, quantity, and price. Turkey publishes bilateral volume but no price, and its 2027 list drops organization-level wording.

### Gaps
- Time basis of raw CAMPD hours. PUDL behaviour shows hour-beginning, and PUDL's docs as I read them did not state whether the source is local standard or local prevailing time. I could not read CAMPD itself without a key.
- Gross-load treatment in combined cycles across the fleet. It worked for two plants tested, and PUDL warns EPA and EIA units are not one-to-one **[S]** — [PUDL CEMS docs](https://docs.catalyst.coop/pudl/en/nightly/data_sources/epacems.html). I did not survey it.
- Share of US generation covered by CEMS. I did not run a fleet total, to keep requests small.
- EPA's resubmission process and how often quarters are restated. I did not compare CEMS vintages.
- EPA-EIA crosswalk primary repository: my guessed raw README path returned 404 **[L]**. I used PUDL's copy: 44,833 rows through report year 2024, 1,572 EPA plant IDs, 1,590 EIA plant IDs, 722 rows where the IDs differ, for example EPA 7258 to EIA 7268 and EPA 562 to EIA 57068 **[L-PUDL]** — [crosswalk](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_epa__assn_eia_epacamd.parquet). So never assume `plant_id_epa` equals `plant_id_eia`.

## What is the legal basis for US transparency, and how does it compare with Turkey's single-platform obligation?

### Takeaway
US transparency is layered, jurisdiction-limited, and leans on private publishers by statute. FPA 220 tells FERC to rely on price publishers "to the maximum extent possible" and allows a federal system only if they fail. Turkey does the opposite: one regulation, one operator, and a regulator-written list of 151 rows. The US gets deeper disclosure, such as priced bilateral transactions, but slower, and it has a hard boundary at ERCOT.

### Cited Findings

#### The chain of authority

| Year | Instrument | What it did | Source |
|---|---|---|---|
| FPA 205(c) | Statute | Rates, terms and conditions on file and public. FERC treats EQR as the way public utilities meet this | [P] [Order 917 P 2](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm) |
| 1996 | Order 889, 61 FR 21736 | Created OASIS and standards of conduct, for "information, provided by electronic means, about available transmission capacity, prices" | [P] [Order 889](https://www.govinfo.gov/content/pkg/FR-1996-05-10/html/96-10693.htm) |
| 2002 | Order 2001, 67 FR 31044 | Established EQR, renaming the "Index of Customers" and replacing Quarterly Transaction Reports. FERC refused aggregation and noted reports "already create a lag of 30-120 days. This lag reduces any potential harm to competitors" | [P] [Order 2001](https://www.govinfo.gov/content/pkg/FR-2002-05-08/html/02-10806.htm) |
| 2005 | EPAct 2005 sec. 1281, adds FPA 220 | Directs FERC to facilitate price transparency | [P] [16 USC 824t](https://www.law.cornell.edu/uscode/text/16/824t) |
| 2005 | EPAct adds NGA 23 | Same for physical gas | [P] [15 USC 717t-2](https://www.law.cornell.edu/uscode/text/15/717t-2) |
| 2008 | Order 704, 73 FR 1014 | New Form 552: buyers and sellers above a de minimis volume "report aggregate volumes of relevant transactions in an annual filing" | [P] [Order 704](https://www.govinfo.gov/content/pkg/FR-2008-01-04/html/E7-25478.htm) |
| 2008 | Order 719, 73 FR 64100 | Offer and bid data lag cut to three months, identities masked | [P] [Order 719](https://www.govinfo.gov/content/pkg/FR-2008-10-28/html/E8-25246.htm) |
| 2008, 2011 | Order 720, then vacated | Major non-interstate pipelines to post scheduling at points of 15,000 MMBtu/day or more; struck down | [P] [Order 720](https://www.govinfo.gov/content/pkg/FR-2008-12-02/html/E8-28097.htm), [5th Cir.](https://www.ca5.uscourts.gov/Opinions/pub/10/10-60066-CV0.wpd.pdf) |
| 2012 | Order 760, 77 FR 26674 | RTOs deliver offers, awards, resource outputs, shift factors, FTRs to FERC, "on an ongoing, non-public basis" | [P] [Order 760](https://www.govinfo.gov/content/pkg/FR-2012-05-07/html/2012-9847.htm) |
| 2012 | Order 768, 77 FR 61896 | Extends EQR under FPA 220 to non-public utilities above 4,000,000 MWh | [P] [Order 768](https://www.govinfo.gov/content/pkg/FR-2012-10-11/html/2012-23746.htm) |
| 2018 | Order 844, 83 FR 18134 | Uplift and operator-commitment reports | [P] [Order 844](https://www.govinfo.gov/content/pkg/FR-2018-04-25/html/2018-08609.htm) |
| 2026 | Order 917, 91 FR 14306 | XBRL-CSV, RTO reports, new window | [P] [Order 917](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm) |

#### FPA section 220, the operative words **[P]** — [16 USC 824t](https://www.law.cornell.edu/uscode/text/16/824t)

- (a)(1): FERC "is directed to facilitate price transparency in markets for the sale and transmission of electric energy in interstate commerce, having due regard for the public interest, the integrity of those markets, fair competition, and the protection of consumers".
- (a)(2): rules "shall provide for the dissemination, on a timely basis, of information about the availability and prices of wholesale electric energy and transmission service to the Commission, State commissions, buyers and sellers... and the public".
- (a)(4): FERC "shall consider the degree of price transparency provided by existing price publishers and providers of trade processing services, and shall rely on such publishers and services to the maximum extent possible. The Commission may establish an electronic information system if it determines that existing price publications are not adequately providing price discovery or market transparency".
- (b)(1): exempts information that "would, if disclosed, be detrimental to the operation of an effective market or jeopardize system security".
- (b)(2): guards against "potential collusion or other anticompetitive behaviors that can be facilitated by untimely public disclosure of transaction-specific information".
- (c)(2): no effect on CFTC's exclusive jurisdiction.
- (d): no reporting duty for entities with "a de minimis market presence".
- (f): "shall not apply to a transaction... within" ERCOT's area.

#### Offer disclosure and RTO transparency rules **[P]** — [18 CFR 35.28](https://www.law.cornell.edu/cfr/text/18/35.28)

- (g)(5)(i): each RTO or ISO "must release its offer and bid data within three months", unless FERC approves a different period.
- (g)(5)(ii): it "must mask the identity of market participants", and "may propose a time period for eventual unmasking".
- Order 719's original logic allowed "a four-month lag period or some other mechanism to delay the release of a report if the release were otherwise to occur in the same season" for collusion concerns **[P]** — [Order 719](https://www.govinfo.gov/content/pkg/FR-2008-10-28/html/E8-25246.htm).
- (g)(4): RTOs deliver market data to FERC on an ongoing basis. Order 760 makes this non-public.
- (g)(10)(i): uplift by zone, day and category on a public site within 20 calendar days of month end; zones with under four resources are aggregated. Resource-level monthly uplift within 90 days.
- (g)(10)(ii): each operator-initiated commitment within 30 calendar days: size, zone, reason, start time.

#### Gas parallels

- NGA 23(a)(1) and (2) mirror FPA 220 for physical gas **[P]** — [15 USC 717t-2](https://www.law.cornell.edu/uscode/text/15/717t-2).
- Interstate pipelines must post capacity, design capacity and scheduled amounts at each point **[P]** — [18 CFR 284.13(d)](https://www.law.cornell.edu/cfr/text/18/284.13).
- Limit found by the courts: Order 720's posting rule covered pipelines delivering "more than 50 million MMBtu per year". The Fifth Circuit on 2011-10-24 held that Orders 720 and 720-A "exceed the scope of FERC's authority under the Natural Gas Act" and vacated them **[P]** — [opinion](https://www.ca5.uscourts.gov/Opinions/pub/10/10-60066-CV0.wpd.pdf).

#### Price reporting and critical infrastructure limits

- A seller that reports to price publishers must report accurately under the Policy Statement in PL03-3 **[P]** — [18 CFR 35.41(c)](https://www.law.cornell.edu/cfr/text/18/35.41).
- FERC withdrew its proposal to codify a safe harbor for data providers on 2025-11-25, saying formal amendment "is not necessary to promote reporting of transactions to price index developers at this time" **[P]** — [90 FR 53250](https://www.govinfo.gov/content/pkg/FR-2025-11-25/html/2025-20897.htm).
- CEII covers engineering or vulnerability detail exempt from FOIA, but "does not simply give the general location of the critical infrastructure" **[P]** — [18 CFR 388.113](https://www.law.cornell.edu/cfr/text/18/388.113).

#### Compared with Turkey

Turkish items below are as recorded in the baseline, from [RG 33168](https://www.resmigazete.gov.tr/eskiler/2026/02/20260214-5.htm), [Decision 14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf), [Decision 14967](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-11.pdf).

| Feature | Turkey | United States |
|---|---|---|
| Duty holder | One operator: EPİAŞ must run the platform, Art. 6(1) | Many: each transmission provider, RTO, agency, filer |
| Data list | Board decision lists 151 rows from 2027, each with source, granularity, timing | No list. Each form and tariff defines its own |
| Statutory stance | State-mandated platform | FPA 220(a)(4): rely on private publishers first |
| Access | One account, one ticket | No common login. Keys per agency or none |
| Regional limit | National | ERCOT outside FPA 220; intrastate gas outside NGA posting |
| Offers | Curves and block volumes D-1 in aggregate | Unit offers, masked, within three months |
| Bilateral price | Not published | Published in EQR with lag, with counterparty names |
| Company positions | Org view today, wording absent from 2027 list | Public through EQR |
| Unit forward plan | KGÜP and EAK D-1 | None public |
| Outages | Named, MMS; new Inside Information Platform, 30 MW and 50 MW thresholds, 1 hour | Named plant outage feed is not federal. GADS is confidential; DOE-417 covers only serious events |
| Commercial limit | Art. 6(4) trade secrets, Art. 6(5) concerted action | 220(b): market harm, security, collusion |
| Fees | Art. 6(7) lets EPİAŞ charge for added services | Federal data I read is free. Private publisher and exchange prices not checked |

### Inferences
- **The two systems make opposite bets on timing against depth.** Turkey publishes aggregate data fast and little identity. The US publishes identity and price, but only after a lag. FERC said so directly in Order 2001: the lag is what reduces harm to competitors, and it refused aggregation.
- **Turkey's 2027 wording moves further from the US on company data.** If org-level rows lapse, EQR-style analysis has no Turkish counterpart.
- **The Fifth Circuit case is a live warning for any US data product.** Federal transparency stops at jurisdiction, so intrastate flows and ERCOT need separate sources.
- **Order 917 also removes some public data.** Index publisher and broker fields went on 2026-05-26. That is small, but it reduces what EQR says about how trades were done.

### Gaps
- What each RTO's masked-offer lag actually is today. Sibling notes should hold that.
- Whether FERC has revisited interstate-side provisions of Order 720 since 2011. My search budget ended.

## What is the status of these sources after the 2025 budget and staffing changes?

### Takeaway
EIA's core power and gas statistics are still publishing, on schedule in the releases I could see, but with about 30% fewer people on a flat budget. The damage is at the edges: one survey dropped, a standalone international outlook folded, several reports delayed in 2025, and a push to modernize with fewer staff. The 2025 funding lapse stopped CFTC's COT publication from 2025-10-03 until catch-up began on 2025-11-19. FERC reorganized and began a major EQR redesign. EPA's eGRID has not moved past 2023 data.

### Cited Findings

| Date | Event | Evidence |
|---|---|---|
| 2025-01-15, 01-17, 06-12 | eGRID2023 release and two revisions | [L] [EPA](https://www.epa.gov/egrid/download-data) |
| 2025-05 | EIA reported to have lost more than 100 of about 350 staff | [S] [ProPublica](https://www.propublica.org/article/the-latest-trump-and-doge-casualty-energy-data) |
| 2025-05-02 | EPA reorganization announced | [S] [ABC News](https://www.goodmorningamerica.com/amp/news/story/epa-administrator-lee-zeldin-announces-significant-agency-reorganization-121412176) |
| 2025-08 | Reports of delays on uranium, solar shipment and biofuel data, and on the international outlook. EIA did not confirm cause | [S] [Reuters via EnergyNow](https://energynow.com/2025/08/us-energy-data-agency-after-staff-cuts-delays-reports-on-uranium-international-outlook) |
| 2025-08-28 | EIA proposes three-year extension of its ten electric surveys and to end Form EIA-63B, whose value "no longer exceeds the burden" | [P] [FR](https://www.govinfo.gov/content/pkg/FR-2025-08-28/html/2025-16450.htm) |
| 2025-10-01 to 11-12 | Funding lapse interrupts COT processing and publication | [P] [CFTC](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalSpecialAnnouncements/index.htm) |
| 2025-10-05 | FERC disbands Office of Energy Policy and Innovation, creates Office of Technical Reporting and Economics | [P] [Order 916](https://www.govinfo.gov/content/pkg/FR-2026-02-02/html/2026-02033.htm) |
| 2025-11-19 | First COT catch-up publication | [P] [CFTC](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalSpecialAnnouncements/index.htm) |
| 2025-11-25 | FERC withdraws the safe harbor NOPR for price index data providers | [P] [FR](https://www.govinfo.gov/content/pkg/FR-2025-11-25/html/2025-20897.htm) |
| 2025-12-09 | CFTC moves the backlog target to 2025-12-29, from 2026-01-23 | [P] [Release 9147-25](https://www.cftc.gov/PressRoom/PressReleases/9147-25) |
| 2026-02-02 | Order 916 moves delegations to the new office | [P] [FR](https://www.govinfo.gov/content/pkg/FR-2026-02-02/html/2026-02033.htm) |
| 2026-02-12 | OMB gives emergency approval for EIA-860S | [P] [FR](https://www.govinfo.gov/content/pkg/FR-2026-03-06/html/2026-04458.htm) |
| 2026-03-19, 05-26 | Order 917 issued, effective | [P] [FR](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm) |
| 2026-03-23 | EIA confirms ending EIA-63B and adds five spinning reserve questions to EIA-930A, Schedule 5 | [P] [FR](https://www.govinfo.gov/content/pkg/FR-2026-03-23/html/2026-05643.htm) |
| 2026-04-08 | AEO2026 released, with data tables labelled "Counterfactual Baseline case" | [A, 2026-10-25] [AEO](https://www.eia.gov/outlooks/aeo/) |
| 2026-04 | FY2027 request: EIA $135.37m | [P] [DOE FY2027](https://www.energy.gov/documents/doe-fy-2027-volume-2-eia) |
| 2026-05-05 | CFTC asks whether COT should be more frequent and more recent, comments to 2026-06-04 | [P] [91 FR 24207](https://www.govinfo.gov/content/pkg/FR-2026-05-05/html/2026-08743.htm) |
| 2026-07-21 | EIA seeks to keep EIA-860S as a voluntary standby form, respondent estimate 56 to 150 | [P] [FR](https://www.govinfo.gov/content/pkg/FR-2026-07-21/html/2026-14660.htm) |
| 2026-09-21 | eGRID home page still shows 2023 data as latest | [L] [EPA](https://www.epa.gov/egrid) |

**EIA budget, primary figures [P]** — [DOE FY2027 EIA justification](https://www.energy.gov/documents/doe-fy-2027-volume-2-eia):

| Line | FY2025 enacted | FY2026 enacted | FY2027 request |
|---|---:|---:|---:|
| National Energy Information System ($K) | 135,000 | 135,000 | 135,370 |
| Federal FTEs | 353 | 246 | 246 |
| Salaries and benefits ($K) | n/a | 64,813 | 56,040 |

- FTEs fell 30.3% from FY2025 to FY2026. FY2027 salaries fall 13.5% against FY2026, with staffing held and "No COLA for FY 2027".
- FY2027 funds moving "to a new platform and discontinuing antiquated information-technology and data processing systems".
- Intended direction: international analysis embedded in outlooks "instead of being relegated to a standalone International Energy Outlook (IEO) that was published every two years or as resources permitted".
- Pilot surveys in FY2027 "include data centers, critical minerals, emerging technologies, and reindustrializing sectors".
- Secondary context: an estimated 35% staff loss since FY24, and a flat budget as about 2.5% lost purchasing power **[S]** — [ASA analysis](https://www.amstat.org/docs/default-source/amstat-documents/the-nations-data-at-risk-2025/energy-information-administration.pdf).

**What is still running, on evidence I saw.** EIA-923 monthly (August 2026 data on 2026-10-23), EIA-860 final (2026-09-10), 861 final (2026-10-07), 860M monthly, WNGSR weekly (2026-10-29), Henry Hub spot weekly, ICE biweekly (2026-10-28), EIA-930 daily (2026-11-01), all **[L, A]**, as cited in their cards. Forms EIA-860, 923 and 930 show approval through 07/31/2029 **[A]** — [930](https://www.eia.gov/survey/form/eia_930/instructions.pdf), [923](https://www.eia.gov/survey/form/eia_923/instructions.pdf).

**Marked suspended on EIA's survey list.** EIA-1605 and EIA-191L **[A, 2026-10-24]** — [surveys](https://www.eia.gov/survey/).

**Retired or broken for an analyst.**
- EIA's NYMEX series: "(Futures prices after April 5, 2024, are not available)" **[A, 2026-10-12]** — [futures table](https://www.eia.gov/dnav/ng/ng_pri_fut_s1_d.htm). This predates the 2025 cuts.
- Old OE-417 host gone **[L]**.
- NERC moved its pages to a new structure; the old TLR log path gives 404 **[L]**.
- `electricity/wholesalemarkets` flat files tested date to 2025-06-24 **[L]**.

**COT review, what is on the table [P]** — [91 FR 24207](https://www.govinfo.gov/content/pkg/FR-2026-05-05/html/2026-08743.htm): whether to keep the schedule, on what frequency, whether more frequent publication raises risks, whether to keep Tuesday data on Friday, and whether to publish Friday data as of Wednesday close. I found no outcome.

### Inferences
- **Treat EIA as stable but thinner.** Salaries falling 13.5% under a flat total, while the platform migrates, is the risk window for FY2027: expect ID, route and file-layout changes rather than dropped core surveys. That is my reading, and the budget document names no specific product cut.
- **The 2025 lapse is the design case for failure handling.** Any weekly gas or positioning pipeline needs to handle a multi-week gap and then a burst of catch-up reports.
- **Do not build on the AEO "reference case" label.** The 2026 tables are named differently from earlier editions, so code keyed on old labels may break.

### Gaps
- How EIA itself handled the October to November 2025 lapse, including whether WNGSR ever missed a date. The schedule page shows only holiday changes. My search budget ended before I could check.
- A list of EIA products cancelled or reduced in 2026. Searching "discontinued" and "suspended" on What's New found nothing, but that page only covers recent weeks.
- EPA's final position on Part 75 and CAMPD after its reorganization, the 2026 MATS and carbon rules that the Federal Register returned, and any Greenhouse Gas Reporting Program outcome. I saw the titles but did not read them.
- Whether eGRID with 2024 data is planned.
- CFTC and FERC staffing figures, and any effect on EQR processing.
- DOE's organizational home for DOE-417 after 2025. Two guessed `energy.gov` pages returned 404 **[L]**.

## EPTR also covers gas: what are the gas equivalents, and what is free and what is paid?

### Takeaway
US gas transparency has a strong free core: weekly storage, pipeline flows by point, and weekly positioning. The price layer is where free data thins out. Daily hub prices and forward curves come from private publishers and exchanges, and EIA's own free series is either sourced from a private vendor or, for futures, stopped in April 2024. In what I read there is no equivalent of EPİAŞ's `ng-drp` as a public reference price run by a market operator.

### Cited Findings

#### EIA Weekly Natural Gas Storage Report (WNGSR; closest to `ng-tr-stock-amount`, though survey-based)

- **URL.** [Report](https://ir.eia.gov/ngs/ngs.html), [CSV](https://ir.eia.gov/ngs/wngsr.csv), [JSON](https://ir.eia.gov/ngs/wngsr.json), [history](https://ir.eia.gov/ngs/ngshistory.xls), [5-year stats](https://ir.eia.gov/ngs/ngsstats.xls).
- **Timing.** Thursdays 10:30 a.m. ET, with holiday exceptions **[P]** — [schedule](https://ir.eia.gov/ngs/schedule.html). Stocks "as of 9:00 a.m. Central Standard Time (CST) Friday of the previous week" **[P]** — [methodology](https://ir.eia.gov/ngs/methodology.html). So Friday snapshot, published six days later.
- **Scope.** Lower 48, five regions, South Central split salt and nonsalt **[P]** — same source.
- **History.** Back to 12/31/1993 **[P]** — [notes](https://ir.eia.gov/ngs/notes.html).
- **Access.** Open, no key. Public domain as EIA data.
- **Release mechanism [L].** `ir.eia.gov/ngs/*` redirects to `ir.eia.gov/secure/ngs/*?Policy=...&Signature=...&Key-Pair-Id=...`. The Policy I received decodes to a window from 2026-10-29T14:30:00Z, which is exactly 10:30 a.m. EDT, to 2026-11-05T14:20:00Z. File `Last-Modified` was 13:35:15 GMT, 55 minutes before release.
- **JSON [L].** Series IDs such as `png.nw2_epg0_swo_r48_bcf.w`, with calculated fields and `revision_flag_*` and `reclassification_flag_*` for each. 7,198 bytes.
- **CSV traps [L].** UTF-8 BOM, CRLF, quoted thousands separators, sparse empty columns, and a footer note. Use the JSON.

**How the estimate is made [P]** — [methodology](https://ir.eia.gov/ngs/methodology.html), last updated 2018-09-10:
- Frame: EIA-191 monthly report, about 410 storage fields. Six strata: East, Midwest, Mountain, Pacific, South Central Salt, South Central Nonsalt.
- Sample: stratified, probability proportional to size, target relative standard error of no more than 5% per stratum. "About 80 to 85 respondents", "typically accounting for at least 90%" of volumes. Pacific is a census of eight operators.
- Each reporter: r_i,t = weekly stock w_i,t ÷ its 12-month moving average of EIA-191 monthly stock.
- Each stratum: R_k,t is the median of r_i,t, and C_k,T the median coefficient of seasonal variation.
- Each non-reporter j is estimated from its own moving average, R_k,t, and p(j) = c_j,T / C_k,T.
- Stratum total: reported volumes plus estimated volumes.
- Rounding: "independent rounding for all published weekly estimates".
- EIA-191 is "available on a 60 day lag".

The non-reporter equation is a graphic, not text. The form that satisfies both limiting cases EIA states (c_j = 0 gives the moving average, c_j = C_k gives R × moving average) is ŵ_j,t = m̄_j,T × [1 + p(j) × (R_k,t − 1)]. This is **my reconstruction**, so check it against the graphic before relying on it. Illustrative: m̄ = 10 Bcf, R = 1.20, c_j = 0.15, C_k = 0.30 give p = 0.5 and ŵ = 11.0 Bcf.

**Revisions [P]** — [revision policy](https://ir.eia.gov/ngs/revisions.html), last updated 2017-01-26:
- Respondents are asked to revise when a change exceeds 500 MMcf.
- Published revision when the net change is at least 4 Bcf at regional or Lower 48 level. The threshold was 7 Bcf before implementation in November 2015.
- Out-of-cycle release when data changes reach at least 10 Bcf: notice between 1:00 and 1:10 p.m. ET, release at 2:00 p.m. ET.
- Reclassification between base and working gas: if reportable, at 4 Bcf or more, implied flow excludes it, so implied flow = net change − reportable reclassification **[P]** — [notes](https://ir.eia.gov/ngs/notes.html).

**Five-year average [P]** — [methodology](https://ir.eia.gov/ngs/methodology.html): daily linear interpolation between report days, then the mean of the same calendar day in the five prior years. Year-ago values are also interpolated, "As such, they do not match published data for the prior year". In symbols, my rendering of the described method: I_t = E_s + ((t − s) / 7) × (E_{s+7} − E_s).

**Worked example, real release of 2026-10-29, week ending 2026-10-23 [L]** — [CSV](https://ir.eia.gov/ngs/wngsr.csv):

| Region | 10/23/26 | 10/16/26 | Net change | Implied flow | Year ago | 5-year avg |
|---|---:|---:|---:|---:|---:|---:|
| East | 913 | 900 | 13 | 13 | 911 | 892 |
| Midwest | 1,088 | 1,065 | 23 | 23 | 1,081 | 1,068 |
| Mountain | 258 | 257 | 1 | 1 | 285 | 248 |
| Pacific | 297 | 297 | 0 | 0 | 315 | 281 |
| South Central | 1,168 | 1,125 | 43 | 43 | 1,278 | 1,196 |
| Salt | 274 | 251 | 23 | 23 | 334 | 310 |
| Nonsalt | 894 | 875 | 19 | 19 | 945 | 886 |
| Total | 3,724 | 3,644 | 80 | 80 | 3,871 | 3,686 |

- 3,724 − 3,644 = 80 Bcf.
- Against year ago: (3,724 − 3,871) / 3,871 = −3.80%, published −3.8.
- Against 5-year: (3,724 − 3,686) / 3,686 = +1.03%, published 1.0.
- Independent rounding shows here: Salt 23 + Nonsalt 19 = 42, while South Central is 43.
- Implied flow equals net change, so no reportable reclassification this week.
- 2025-10-23 is a Thursday, while report days are Fridays, which is why year-ago is interpolated.

#### Other free EIA gas data

- **Henry Hub spot.** Daily from 1997, on [dnav](https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm). Release Date 10/21/2026, next 10/28/2026, last value at snapshot 3.10 for 2026-10-20 **[A, 2026-10-24]**. So published weekly, about one day after the latest price. Spot source: "Refinitiv, an LSEG business" **[A, 2026-09-26]** — [definitions](https://www.eia.gov/dnav/ng/TblDefs/ng_pri_fut_tbldef2.asp). [`RNGWHHDd.xls`](https://www.eia.gov/dnav/ng/hist_xls/RNGWHHDd.xls) 376,832 bytes, modified 2026-10-28 16:57 GMT **[L]**. `gridstatus` reads it through API route `natural-gas/pri/fut`, using `US/Central` **[P]** — [eia.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/eia.py).
- **NYMEX futures on EIA.** Stopped: see previous question. Spot continues on that page, but contracts 1 to 4 show 1994 to 2024 **[A]** — [table](https://www.eia.gov/dnav/ng/ng_pri_fut_s1_d.htm).
- **EIA-191, 176, 914, 757.** Monthly storage, annual supply, monthly production, plant survey respectively **[A]** — [survey list](https://www.eia.gov/survey/).
- **ICE gas hub data.** Daily volumes, high, low, weighted average, seven hubs, biweekly, back to March 2014 **[A]** — [wholesale](https://www.eia.gov/electricity/wholesale/). The page's current-year link I found is electricity only; historical covers both **[L]**.
- **Natural Gas Weekly Update** page exists **[A]** — [link](https://www.eia.gov/naturalgas/weekly/).

#### Interstate pipeline electronic bulletin boards (closest to `ng-tr-actual-entry-amount`, `ng-tr-actual-exit-amount`)

- **Rule [P]** — [18 CFR 284.13(d)(1)](https://www.law.cornell.edu/cfr/text/18/284.13): each interstate pipeline must post on its website "and in downloadable file formats" availability "at receipt points, on the mainline, at delivery points, and in storage fields", "the total design capacity of each point or segment", "the amount scheduled at each point or segment whenever capacity is scheduled", and "all planned and actual service outages".
- **No-notice volumes.** "Posted at each receipt and delivery point before 11:30 a.m. central clock time three days after the day of gas flow", best estimate. Updates "within ten business days after the month of gas flow" **[P]** — same source.
- **Other.** Annual peak-day capacity filing by March 1 **[P]** — (d)(2). Index of customers, location codes **[P]** — 284.13(c), (f).
- **Standards.** NAESB WGQ Version 4.0, dated 2023-09-29 **[P]** — [18 CFR 284.12](https://www.law.cornell.edu/cfr/text/18/284.12).
- **Scope limit.** Interstate only, see the Fifth Circuit case.
- **No single EBB.** Each pipeline runs its own.

Live tests, no login, one request each **[L]**:

| Pipeline site | Result |
|---|---|
| [Enbridge InfoPost](https://infopost.enbridge.com/InfoPost/) | 200 |
| [TC eConnects InfoPost](https://ebb.tceconnects.com/infopost/) | 200 |
| [Williams 1Line](https://www.1line.williams.com/Transco/index.html) | 403 from an Azure gateway |
| [Kinder Morgan](https://pipeline2.kindermorgan.com/) | TLS failed with Python's default CA store, "unable to get local issuer certificate" |

Turkish note: BOTAŞ's single system compares to dozens of US pipelines here, so a US `ng-tr-*` means a separate scraper per pipeline.

#### CFTC Commitments of Traders (closest to `ng-vgp-open-positions`, and to `vep-open-positions` for power)

- **Operator and URL.** CFTC. [COT page](https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm), [API](https://publicreporting.cftc.gov/).
- **Timing.** Tuesday positions, "generally published each Friday at 3:30 pm Eastern Time". Firms report Wednesday morning, then CFTC "corrects and verifies" **[P]** — COT page. Live: rows updated 2026-10-30T19:30:23Z, flat file 19:27:46Z, 2026-10-27 report **[L]**.
- **Coverage.** Markets "in which 20 or more traders hold positions equal to or above the reporting levels" **[P]**.
- **Access.** Free, no token on my test **[L]**.
- **Socrata datasets [L].** [`72hh-3qpy`](https://publicreporting.cftc.gov/resource/72hh-3qpy.json) Disaggregated Futures Only, `kh3c-gbw2` Disaggregated Combined, `6dca-aqww` Legacy Futures Only, `jun7-fc8e` Legacy Combined, `yw9f-hn96` TFF Combined.
- **Flat files [L].** [`f_disagg.txt`](https://www.cftc.gov/dea/newcot/f_disagg.txt) 459,372 bytes, [`fut_disagg_txt_2026.zip`](https://www.cftc.gov/files/dea/history/fut_disagg_txt_2026.zip) 2,078,387 bytes.
- **Categories.** Producer/Merchant/Processor/User, Swap Dealers, Managed Money, Other Reportables **[P]** — [Disaggregated notes](https://www.cftc.gov/MarketReports/CommitmentsofTraders/DisaggregatedExplanatoryNotes/index.htm).
- **Calculation.** Nonreportable = open interest − reportable **[P]** — [explanatory notes](https://www.cftc.gov/MarketReports/CommitmentsofTraders/ExplanatoryNotes/index.htm). Combined reports convert options by delta factors from exchanges: a long put of 500 at delta 0.50 is 250 short **[P]** — same source.
- **Python.** [`cot-reports`](https://pypi.org/pypi/cot-reports/json) 0.1.3 (2023-12-29, MIT) **[L]**.
- **Field trap [L].** `swap__positions_short_all` has a double underscore, and `prod_merc_positions_long` has no `_all`. 194 fields.

Worked example, NYMEX natural gas, code 023651, report date 2026-10-27, contracts of 10,000 MMBtu **[L]** — [query](https://publicreporting.cftc.gov/resource/72hh-3qpy.json?$limit=1&$where=cftc_contract_market_code='023651'&$order=report_date_as_yyyy_mm_dd%20DESC):

| Class | Long | Short | Spread |
|---|---:|---:|---:|
| Producer/Merchant | 240,118 | 243,634 | |
| Swap dealers | 261,708 | 21,754 | 118,426 |
| Managed money | 198,900 | 405,217 | 526,012 |
| Other reportable | 70,554 | 119,401 | 207,768 |
| Nonreportable | 57,557 | 38,831 | |

- Long side: 240,118 + 261,708 + 118,426 + 198,900 + 526,012 + 70,554 + 207,768 = 1,623,486, plus 57,557 nonreportable = 1,681,043 = open interest.
- Short side reaches the same 1,681,043. Spread columns count on both sides.
- Managed money net: 198,900 − 405,217 = −206,317 contracts, or −2,063 TBtu.

Power is included. Top electricity markets on 2026-10-27 **[L]**: PJM Western Hub RT Peak Mini on ICE, open interest 402,808; ERCOT North 345KV Hub RT 7x8 on ICE, 289,445; PJM Western Hub DAP on Nodal Exchange, 260,099 — [query](https://publicreporting.cftc.gov/resource/72hh-3qpy.json).

Swaps: 17 CFR Part 43 sets real-time public dissemination, with time delays, for example 15 minutes in the provisions I read **[P]** — [17 CFR 43.5](https://www.law.cornell.edu/cfr/text/17/43.5). I read only fragments, and did not test an SDR feed.

#### FERC Form 552

- **Who and when.** Buyers and sellers of physical gas, unless both sales and purchases are under 2,200,000 MMBtu. Due May 1 **[P]** — [18 CFR 260.401](https://www.law.cornell.edu/cfr/text/18/260.401).
- **Status.** Three-year extension "with no changes" in 2026 **[P]** — [FR 2026-03-31](https://www.govinfo.gov/content/pkg/FR-2026-03-31/html/2026-06203.htm).
- **Access.** Data at a FERC URL given in [90 FR 53250](https://www.govinfo.gov/content/pkg/FR-2025-11-25/html/2025-20897.htm) and on Data.FERC.gov **[S]**. Blocked for me **[L]**.
- **Use.** Annual view of how much trade feeds price indices. I did not read the form itself.

#### Free against paid

| Need | Free | Paid or licensed | Evidence level |
|---|---|---|---|
| Weekly storage | WNGSR | | P, L |
| Monthly storage, production | EIA-191, 914 | | A |
| Point flows | Each pipeline EBB | Commercial aggregators not checked | P, L |
| Positioning | COT | | P, L |
| Henry Hub spot | EIA, weekly, sourced from LSEG | LSEG directly | A |
| Hub spot, daily index | EIA ICE subset, biweekly | ICE and index publishers | A |
| Henry Hub futures | Not on EIA since 2024-04-05 | CME; access to its pages refused on my test | A, L |
| Who publishes indices | EQR Appendix G named Argus Media, Energy Intelligence, Intelligence Press, Platts, Bloomberg, Powerdex, SNL Energy | Subscriptions | A |

EQR filers citing those in 2026q1: P 21 rows from 16 companies, AM 10, PDX 8, IP 5, SNL 3, B 3 **[L]** — [index table](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/ferceqr/core_ferceqr__quarterly_index_pub/2026q1.parquet). This reporting was dropped by Order 917 from 2026 Q2, so 2026q1 may be close to the last full view.

### Inferences
- **WNGSR and `ng-tr-stock-amount` are different things.** EPTR's row is a D+1 stock figure in the gas transmission group, listed in the baseline with flows and linepack, not underground storage. EIA's is underground storage, a statistical estimate six days old with published sampling logic. Use WNGSR as the closest public stock signal, not as a like-for-like match.
- **Do not cache the WNGSR signed URL.** Fetch the stable `/ngs/` path and follow the redirect each time. The redirect design suggests EIA pre-loads files and opens them at release; I did not test that, and never tried to read before release.
- **Henry Hub is the US `ng-drp` only in economic role.** It reaches EIA from a private vendor, and any product built on it needs a licence check.
- **EBB is the gas gap.** A cross-pipeline flow dataset is what a Tideseed-style open client could add, as no federal aggregation exists in what I read, and the formats follow common NAESB standards.

### Gaps
- CME prices, delay rules and data licences. CME refused my requests, and my search budget ended before finding an alternative primary source.
- Subscription terms for Platts, NGI, Argus and the like. Not checked.
- Licensing status of EIA's Refinitiv-sourced Henry Hub series. EIA's reuse page does not address it directly.
- COT API limits. No figure found. Part 43 and SDR feeds not tested.
- Whether any pipeline EBB offers a real API rather than downloadable files.
- The WNGSR equation graphics themselves.

## For each Turkish data type in the baseline, what is the closest dataset here?

### Takeaway
Across the baseline's data types, federal data has a real match for consumption, realized generation, master data, storage and positioning. It has a lagged match, through EQR, for prices, positions, bilateral trades and ancillary sales. It has no public equivalent for pre-delivery plant plans, intraday order flow, system direction, deviation penalties or support-scheme accounting. Where a type has no federal row, the ISO sibling notes may still have one.

### Cited Findings

Sources for route names, timing and rules are in the cards above and are not repeated per row. Turkish keys and delays are from the baseline. "EQR" delay means about one month after quarter end today, since the Q2 deadline was 2026-07-31, and 3 to 9 months after delivery in effect. After XBRL-CSV goes live, four months after quarter end. "None" means no public federal equivalent, and the reason is given.

**Day-ahead market**

| eptr2 key | Closest federal or cross-market dataset | Exact report or endpoint | Granularity | Delay |
|---|---|---|---|---|
| `mcp` | RTO day-ahead LMP mirrored by EIA; hub trade prices; seller-level LMP in EQR | Portal `csv/*_lmp_da_hr_*`; `ice_electric-2026.xlsx`; EQR `price` with increment `H` | Hour by zone or hub; daily hub; hour by node | Portal stale on test; ICE biweekly; EQR |
| `interim-mcp` | None | | | Provisional-final publication is an ISO process, not federal |
| `dam-clearing` | Seller's day-ahead sale to the RTO | EQR `transaction_quantity`, increment `H`, customer = RTO | Hour by node, named company | EQR |
| `dam-volume` | Sum of charges | EQR `total_transaction_charge` | Any aggregation | EQR |
| `supply-demand` | None federal | FERC receives offers non-publicly, 35.28(g)(4). Public only via ISO masked offer files, 35.28(g)(5) | Unit, masked | Within three months |
| `dam-bid`, `dam-offer`, `pi-bid`, `pi-offer` | None federal | As above | | Three months |
| `dam-block-*`, `dam-flexible-*` | None | Order types are ISO-specific. No federal report | | |
| `dam-diff` | Uplift reports | ISO site under 35.28(g)(10)(i) | Zone, day, category; resource, month | 20 days; 90 days |

**Intraday market**

| eptr2 key | Closest | Exact | Granularity | Delay |
|---|---|---|---|---|
| `wap` | Daily weighted average at hubs | `ice_electric-2026.xlsx` | Daily hub | Biweekly |
| `idm-qty`, `idm-volume` | None for continuous intraday. Hub daily volumes | ICE file | Daily | Biweekly |
| `idm-log` | Swap tape is the nearest concept | 17 CFR Part 43 SDR feeds, untested | Trade | Minutes |
| `idm-mm-*`, `idm-ob-qty` | ICE high and low only | ICE file | Daily | Biweekly |
| `idm-summary`, `idm-contract-list`, `idm-order-history` | None | No public order book is published federally | | |

**Balancing, imbalance, congestion**

| eptr2 key | Closest | Exact | Granularity | Delay |
|---|---|---|---|---|
| `smp` | Real-time LMP mirror; seller RT price | Portal `csv/*_lmp_rt_5min_*`; EQR increment `5` | 5 min by zone, hub or node | Portal stale on test; EQR |
| `smp-dir` | None | Nodal pricing has no single system direction in any federal dataset | | |
| `mcp-smp-imb` | None | No designed imbalance price. RT deviations settle at RT LMP, as the Newark example shows | | |
| `bpm-up`, `bpm-down`, `bpm-orders` | Operator-initiated commitments are the nearest public item | ISO site, 35.28(g)(10)(ii) | Each commitment | 30 days |
| `imb-qty`, `imb-vol` | RT deviation rows | EQR increment `5` | 5 min, by seller | EQR |
| `imb-qty-g` | None | No balancing group concept in federal data | | |
| KÜPST | None | No federal rule or dataset. Deviation is priced by market, not by tolerance | | |
| `congestion-cost` | None federal today. FERC's agenda mentions better congestion data reporting outside RTOs | [Reg agenda](https://www.govinfo.gov/content/pkg/FR-2026-08-14/html/2026-16616.htm); locational spread derivable from LMPs | | |
| `iskk` | Grid gross loss | eGRID | Annual, interconnection | Y+1 or later |
| `zero-balance` | Uplift totals are the closest | ISO site | Zone, day | 20 days |

**Generation**

| eptr2 key | Closest | Exact | Granularity | Delay |
|---|---|---|---|---|
| `kgup`, `kgup-v1`, `dpp-bulk` | None before delivery. After the fact, EQR `H` rows show the day-ahead position | EQR | Hour by node | EQR |
| `kudup` | None | | | |
| `eak` | None by unit. GADS is confidential; NERC denied even a market monitor. Nameplate only in EIA-860 | EIA-860 | Annual | Y+0.5 |
| `rt-gen` by source | EIA-930 fuel mix | `electricity/rto/fuel-type-data` | Hour by BA | By 7:00 a.m. ET next day |
| `rt-gen` by plant, `rt-gen-bulk` | CAMPD | `streaming-services/emissions/apportioned/hourly`, CAMD bulk | Hour by unit, fuel only | About Q+3 months |
| `uevm` | EIA-923; EQR | `electricity/facility-fuel`, `f923_YYYY.zip`; EQR sum | Month; hour | About M+2; EQR |
| `lic-pp-list` | EIA-860, 860M | `electricity/operating-generator-capacity` | Generator | Monthly, annual |

**Consumption and bilateral**

| eptr2 key | Closest | Exact | Granularity | Delay |
|---|---|---|---|---|
| `rt-cons` | EIA-930 demand | `electricity/rto/region-data`, type D | Hour by BA | Filed by H+1; EIA display time not measured |
| `load-plan` | EIA-930 forecast | `electricity/rto/region-data`, type DF | Hour by BA | Daily file |
| `uecm` | Form 714; EIA-861M | `core_ferc714__hourly_planning_area_demand`; `electricity/retail-sales` | Hour by area; month by state | Y+0.4; about M+2 |
| `st-uecm`, `su-uecm` | EIA-861 | EIA-861 detailed data files | Utility, annual | Y+0.8 |
| `long-term-demand-forecast` | Form 714 forecast; AEO | `core_ferc714__yearly_planning_area_demand_forecast` | Annual | Annual |
| `bi-long`, `bi-short` | EQR bilateral rows, **richer than EPTR**: price and counterparty included | EQR, customer not an RTO | Transaction | EQR |
| `bi-euas` | EQR long-term rows | `term_name`, contract table | Contract | EQR |

**Renewables**

| eptr2 key | Closest | Exact | Granularity | Delay |
|---|---|---|---|---|
| `ren-rt-gen` | EIA-930 wind and solar by BA | `fuel-type-data`, codes SUN, SNB, WND, WNB | Hour by BA | D+1 |
| `ren-uevm` | EIA-923 by energy source | `f923` | Month by plant | About M+2 |
| `ren-ul-gen`, `ren-ul-cost` | None | No federal feed-in scheme ledger in anything I read | | |
| `ren-unit-cost`, `ren-lic-cost`, `ren-income`, `ren-total-cost` | None | YEKDEM is a Turkish scheme; no federal analogue dataset | | |
| `ren-capacity`, `ren-participant-list` | EIA-860 wind and solar schedules | `core_eia860__scd_generators_wind`, `_solar` | Generator | Annual |
| `wind-forecast` | None federal | | | |

**Ancillary, capacity, outages, transmission, participants**

| eptr2 key | Closest | Exact | Granularity | Delay |
|---|---|---|---|---|
| `anc-pfk`, `anc-pf-qty`, `anc-sfk`, `anc-sf-qty` | EQR ancillary products | `product_name` REGULATION & FREQUENCY RESPONSE, SPINNING RESERVE, SUPPLEMENTAL RESERVE | 5 min or hour, by seller | EQR |
| Spinning reserve targets | EIA-930A Schedule 5, new | Five annual questions | BA, annual | Not yet seen published |
| Capacity mechanism | EQR `CAPACITY` | `rate_units` per MW-month | Seller | EQR |
| `mms` | EIA `NUC_STATUS` for nuclear only; DOE-417 | [bulk manifest](https://api.eia.gov/bulk/manifest.txt); annual summaries | Daily, plant detail not checked; event | Daily; annual |
| `planned-outages`, `unplanned-outages` | DOE-417 for large events | `{year}_Annual_Summary` | Event | Annual |
| `line-capacities` | OASIS ATC, TTC | 18 CFR 37.6(b) | Path, hour | Current, retained 20 days |
| `capacity-demand` | OASIS requests | 37.6(e) | Request | Current |
| `nominal-capacity` | OASIS schedules; EIA-930 tie flows | 37.6(f); `interchange-data` | Hour | D+2 for neighbour flows |
| `tcat-pre-month-forecast`, `tcat-pre-year-forecast` | OASIS month and season postings | 37.6(b)(3) | Month, up to 10 years | Current |
| `market-participants`, `gen-org`, `gen-uevcb`, `pp-list` | EIA-860, EIA-861, EQR identity | Generator and plant tables | Plant, generator, filer | Annual, quarterly |
| `eic-x-org-list`, `eic-w-org-list` | E-tag BA code as used in EIA-930 | Code field | BA | Annual check |

**Derivatives, gas, certificates, hydro**

| eptr2 key | Closest | Exact | Granularity | Delay |
|---|---|---|---|---|
| `vep-ggf` | None free. Exchange settlements | CME and ICE, access untested or refused | Contract | Paid; unverified |
| `vep-open-positions`, `vep-matching-quantity` | COT for power markets | `72hh-3qpy`, for example `0643DF` | Contract, trader class | Tuesday data on Friday |
| VİOP | CME, ICE, Nodal contracts in COT | Same | Contract | Weekly |
| `ng-drp` | Henry Hub spot, private | `RNGWHHDd.xls` | Daily | Weekly |
| `ng-spot-prices` | EIA ICE subset | Historical file; current-year gas file not located | Daily, seven hubs | Biweekly |
| `ng-balancing-price` | None national. Pipeline tariffs | EBB | Pipeline | Varies |
| `ng-wrp` | None. Weekly average derivable | `natural-gas/pri/fut` | Week | Weekly |
| `ng-system-direction`, `ng-imbalance-system` | None national. Each pipeline's notices | EBB, 284.13(d) | Pipeline | Varies |
| `ng-vgp-*` | COT for open interest. Prices paid | `72hh-3qpy` code 023651 | Contract | Weekly |
| `ng-tr-actual-entry-amount`, `ng-tr-actual-exit-amount` | EBB point volumes | 284.13(d)(1) | Point | Scheduled amounts whenever capacity is scheduled; no-notice volumes before 11:30 CT, three days after gas flow |
| `ng-tr-stock-amount` | WNGSR and EIA-191 are the nearest stock signal, for storage not linepack. No linepack dataset found | `wngsr.json` | Region, week | Six days |
| `yek-g-*` | None federal in what I read | | | |
| `dams-active-fullness`, `dams-water-energy-provision` | None in EIA; hydro output in EIA-923 only | Other agencies not researched | | |

### Inferences
- **A US mapping splits into three tiers:** match (EIA-930, 860, 923, COT, WNGSR), lagged match (EQR, CAMPD), none (plans, order flow, penalties, support accounting).
- **The missing tier is a structural result, not a data gap.** With nodal LMP there is no KÜPST or single-price direction to publish, so a port of eptr2's cost layer must change its core: a per-tariff settlement table instead of a national tolerance table.
- **Tideseed's cost layer has a natural US counterpart in EQR.** The Newark example shows realized value by hour can be rebuilt per node, which is something EPTR users cannot do with bilateral prices at all.

### Gaps
- `electricity/rto/*` delay as served by the API rather than files. No key.
- Fuel-type and hub file schemas for the ICE XLSX. I checked headers only by size and date.
- Hydro reservoir data from USACE or Reclamation, and regional REC trackers for `yek-g-*`. Out of scope here and not researched.
- Whether EPA or EIA publish any near-real-time plant output. Nothing I read does.
- Per-row checks against each ISO are for the sibling notes.
