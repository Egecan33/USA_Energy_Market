---
type: report
title: Data Miner API Guide
publisher: PJM Interconnection
year: 2026
url: https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.ashx
importance: core
fulltext: true
pillars:
- data-analytics
- regional-markets
tags:
- pillar/data-analytics
- pillar/regional-markets
signal: 3
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[PJM Interconnection]] (2026). *Data Miner API Guide*.

[Source](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.ashx)

## Summary

This is [[PJM Interconnection|PJM]]'s own user guide to the Data Miner API, version 15, revised 10 February 2026. It covers registration and keys, the filter attributes of each data feed, query tips, archived data, sample calls and code in curl, Python, C# and VBA.

Access needs a PJM Tools username and a subscription key. Non-members must confirm by email that they will use the data for internal business only. Commercial use, including publishing or making derivatives, requires PJM membership, at least as an Associate Member.

Each feed has a metadata call and a search call. A search returns at most 50,000 rows, so larger pulls loop over startRow using the reported total row count. A date range must stay within about a year. A date without the word 'exact' returns the whole day, even if a time is given.

Price data has two regimes. Hourly real-time and day-ahead [[Locational Marginal Pricing|LMPs]] older than 731 days, and five-minute real-time LMPs older than 186 days, are archived. Archived queries need a date range inside one UTC calendar year, accept no custom sort, and filter only on dates, type, row_is_current and version_nbr, so a single [[Pricing Node|pricing node]] cannot be requested. One request may not span both regimes.

LMP rows are versioned, and the row_is_current flag selects the latest or older versions. The guide also records 2025 security changes: responses to download=true stopped arriving compressed from 9 September, and GET requests with a body were to be rejected from 1 November. It is a reference manual: it describes query rules, not data quality, and it gives short field lists without defining most fields.

## Question

How does a user register for, query and page through [[PJM Interconnection|PJM]]'s Data Miner API, and what limits apply to recent and archived data?

## Method

Read all 65 extracted pages, including the feed attribute lists, code samples, appendix and [[Data Vintage|revision history]]. The document is a vendor-style manual written by [[PJM Interconnection|PJM]], the data owner. Screenshots of the portal are not in the extracted text. No API call was made to test any rule described here.

## Findings

- [[PJM Interconnection|PJM]] limits what users may do with Data Miner data. The guide says the data is for internal use only and that redistributing it, or anything derived from it, is strictly prohibited without a PJM membership (p.3). (p. 3)
  > data contained in or derived from Data Miner is strictly prohibited without a PJM membership.
- Commercial use of PJM Data Miner data, including publishing it and making derivatives, requires PJM membership, with an Associate Membership as the minimum. A non-member asking for API access must email PJM a statement that the data will be used for internal business purposes only (p.5). (p. 5)
  > An Associate Membership is required at a minimum.
- Every Data Miner feed has two calls: a metadata call with no inputs, at api.pjm.com/api/v1/<feed short name>/metadata, and a search call at api.pjm.com/api/v1/<feed short name>? that takes optional filters, sort and field lists (pp.10, 61). (p. 10)
  > The “metadata” API does not contain any attributes
- A Data Miner search returns at most 50,000 rows per fetch, so larger pulls must loop. The tips say the next startRow is 1 + rowCount (p.49). PJM's C# sample generalises this: startRow = page index × page size + 1 with the index starting at 0, and pages = total rows ÷ page size, rounded up (pp.55-56). The total comes back with the first response, in the X-TotalRows header when download=true (pp.13, 50). (p. 49)
  > Startrow value should be 1+rowcount for
- A Data Miner date range is limited to about one year per request, but the guide words the limit three ways: within 366 days (p.10), less than 366 days (p.49) and 365 continuous days for standard data (p.51). The error message itself says the range cannot exceed 366 days (p.11). (p. 11)
  > Date range cannot exceed 366 days.
- A Data Miner date filter with a single date and time but no upper bound ignores the time and returns the full day. To get one timestamp the value must end with the word 'exact', for example 01/26/2017 04:00:00 exact (p.11). (p. 11)
  > If there is no upper bound, this query will ignore the time
- Data Miner time fields come in pairs: names ending in _ept use Eastern Prevailing Time, which switches between standard and daylight time, and names ending in _utc use Coordinated Universal Time. A field with 'beginning' marks the start of the interval, so an hourly value stamped 1000 covers 1000 to 1059 (p.11). (p. 11)
  > this is a date-[[Extrinsic Value|time value]] using Eastern Prevailing Time (i.e. Eastern Standard Time or
- PJM's [[Locational Marginal Pricing|LMP]] data in Data Miner is versioned. Setting row_is_current to true returns only the latest version, false returns older versions and all returns every version; version_nbr gives the version number of each row (p.50). (p. 50)
  > LMP data is versioned. Set parameter ‘row_is_current’ to ‘true’ to retrieve latest version data only.
- Three Data Miner price feeds are archived on a rolling date set on UTC fields: real-time hourly LMPs and day-ahead hourly LMPs after 731 days (about two years), and real-time five-minute LMPs after 186 days (about six months) (p.51). (p. 51)
  > The archived date for this feed is current date – 186
- Archived PJM LMP queries are less flexible than recent ones. The start and end dates must fall in the same UTC calendar year, custom sort and order are refused, and filters work only on dates, type, row_is_current and version_nbr, so a query by pnode_id returns an error (p.52). A single request may not span archived and standard data (p.51). (p. 52)
  > Historic data API requests will have no sorting and order capabilities.
- Real-time five-minute LMPs cannot be filtered by zone because of data volume. PJM's workaround takes two calls: get the pnode_id values for the zone from the pnode feed, then pass those ids to the five-minute feed (p.53). The type filter is also not allowed on this feed, for standard or archived data (p.52). Read together, and this is the miner's inference, archived five-minute prices cannot be narrowed by node, zone or type at all. (p. 53)
  > (This will require two API calls as Zone filters are
- PJM publishes real-time prices at several stages under different feed names. The appendix lists Real-Time Five Minute LMPs (rt_fivemin_hrl_lmps) and Settlements Verified Five Minute LMPs (rt_fivemin_mnt_lmps) (pp.63-64), and the attribute section also covers unverified five-minute and hourly feeds (pp.44, 47). The guide does not explain how the values differ between them. (p. 64)
  > Settlements Verified Five Minute LMPs
- PJM's energy_market_offers feed lists offers by unit code: up to ten MW and price pairs, a bid slope flag, no-load cost, cold, intermediate and hot start costs, maximum daily starts, minimum run time, and economic maximum and minimum output (p.20). The guide does not say how the unit code relates to a real plant or how long after the operating day offers appear. (p. 20)
  > no_load_cost, cold_start_cost, inter_start_cost, hot_start_cost,
- Data Miner's gen_specific_uplift_credit feed reports [[Uplift|uplift]] credits by named generator, zone, [[Pricing Node|pricing node]] and credit category (p.23). Companion feeds give [[Demand Response|demand response]] uplift credits by provider (p.19) and uplift credits and charges by zone (p.48). (p. 23)
  > feed are:uplift_credit_date, generator, zone, pnode_id, credit_category, uplift_credit, run_date_ept
- PJM offers a five-minute marginal emissions feed, fivemin_marginal_emissions, with marginal CO2, SO2 and NOx rates by pricing node (p.21). The feed does not appear in the guide's appendix of feed names. No units or method are given. (p. 21)
  > marginal_co2_rate, marginal_so2_rate, marginal_nox_rate
- Two PJM [[Long-Term Load Forecast|load forecast]] feeds carry the time each forecast was evaluated as well as the hour it is for: load_frcstd_7_day and load_frcstd_hist (p.26). That pairing is what a point-in-time back test needs, though this use is the miner's inference and the guide does not say how far back the history goes or how many forecast runs are kept. (p. 26)
  > feed are:evaluated_at_utc, evaluated_at_ept, forecast_hour_beginning_utc,
- PJM tightened Data Miner security in 2025. From 9 September, download=true responses were no longer sent in gzip, so code should check the Content-Encoding header. From 1 November, HTTP GET requests with a body were to be rejected. TLS 1.2 is required in general for all PJM tools (p.50). (p. 50)
  > On September 9th, the download=true was impacted causing the response to no longer be sent in gzip

## Mental Models

- **Two data regimes behind one endpoint:** The same [[Locational Marginal Pricing|LMP]] feed follows different rules on each side of a rolling archive date: 731 days for hourly prices, 186 days for five-minute prices (p.51). A script should compute the cutoff, split any request that crosses it, and use the restricted query form for the older part. The metadata call returns archiveCutoffDays (p.52).
- **Look up identifiers first, then query prices:** [[PJM Interconnection|PJM]]'s own workaround for zone-level five-minute prices is to pull node ids from the pnode feed and pass them to the price feed (p.53). Filtering by pnode_id rather than by name is also the faster route, and sorting should use the same field as the filter (pp.49-50).
- **Page by the reported total:** Read the total row count from the first response, divide by page size and round up, then set startRow to page index × page size + 1 for each call. This is how PJM's C# samples do it (pp.55-59).

## Limitations

- The guide is a manual by the data owner. It documents query rules, not accuracy, latency or gaps in the data.
- Field lists are given by name only. Most fields have no definition or unit, and readers are sent to the API portal for more.
- The feed name appendix is incomplete. By the miner's count the attribute section has 113 numbered feed entries, one of them a repeat (off_cost_ops, pp.34-35), while the appendix maps 70 short names.
- The text has internal slips: the date limit is worded three ways, 5MinutesAgo is described as the current timestamp minus 5 seconds (p.10), and the solar_gen field list names wind_generation_mw (p.45).
- The tips on p.50 still say download=true responses are sent in gzip, while the 2025 security note below them says this stopped. The later note was treated as current.
- The training host is spelled two ways, apitrain.pjm.com (p.53) and api-train.pjm.com (p.54).
- The guide mentions no limit on the number of requests per minute, so silence here is not evidence that none applies.

## Implications

- Capture five-minute real-time [[Locational Marginal Pricing|LMPs]] for the nodes of interest while they are under 186 days old, when they can still be filtered by pnode_id.
- Store row_is_current and version_nbr with every LMP row, so that later revisions can be told apart from the values used at the time.
- Convert and store times in UTC, because archive cutoffs and same-year checks follow UTC fields.
- Settle [[PJM Interconnection|PJM]] membership before publishing charts, datasets or paid products derived from Data Miner.
- Test for the Content-Encoding header instead of assuming compressed responses.

## Concepts

- [[Data Redistribution Restriction]]
- [[Extract Transform Load Pipeline]]
- API Pagination
- Rolling Archive Window
- [[Data Vintage]]
- [[Price Correction]]
- [[Pricing Node]]
- [[Locational Marginal Pricing]]
- [[Real-Time Market]]
- [[Day-Ahead Market]]
- [[Hour-Ending Convention]]
- [[Uplift]]
- [[Start-Up Cost]]
- [[Merit Order]]
- [[Short-Term Load Forecast]]
- [[As-Of Query]]
- [[Publish Time]]
