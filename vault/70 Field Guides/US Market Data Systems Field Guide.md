---
type: guide
title: US Market Data Systems Field Guide
aliases: [EPTR to US Data Map]
pillars: [data-analytics]
tags: [pillar/data-analytics]
status: draft
created: 2026-11-04
updated: 2026-12-28
as_of: 2026-11-04
sources:
  - "data/reports/EPTR benzeri ABD veri sistemleri.md"
  - "docs/handoff/eptr-recovery.md"
  - "data/research_notes/EPTR benzeri ABD veri sistemleri/07-verification.md"
  - "data/research_notes/EPTR benzeri ABD veri sistemleri/17-verification-calc-a.md"
  - "data/research_notes/EPTR benzeri ABD veri sistemleri/18-verification-calc-b.md"
---

## The Short Version

- The US has no single counterpart to Turkey's EPTR transparency platform. What [[Energy Exchange Istanbul|EPİAŞ]] serves behind one login is spread over four layers in the US: seven operator portals for prices and operations; [[Energy Information Administration|EIA]], [[Federal Energy Regulatory Commission|FERC]], [[Environmental Protection Agency|EPA]], [[Commodity Futures Trading Commission|CFTC]] and the [[Nuclear Regulatory Commission|NRC]] for slower physical records and transaction filings; open code ([[Grid Status|gridstatus]], [[Public Utility Data Liberation Project|PUDL]]) that wraps both; and paid vendors such as [[Yes Energy]] that sell sensors, vintage archives and settlement software.
- The closest thing to `eptr2` is not one product but a pair from one company. Open-source `gridstatus` 0.37.0 reaches nine operators and EIA through 527 `get_*` methods in 13 classes. The hosted Grid Status API and its `gridstatusio` client offer `get_dataset(id, ...)`, which is the real twin of eptr2's `call(key, **params)`. Neither has eptr2's cost calculators.
- The US is far ahead on price. Hourly day-ahead and 5-minute real-time prices are public for every node, split into energy, [[Transmission Congestion|congestion]] and loss components.
- Turkey is ahead on plans. No US market was found that publishes a unit-level schedule before delivery the way KGÜP (the final day-ahead generation schedule [[Per-Unit Voltage|per unit]]) does. There is no continuous intraday market and no separate imbalance price.
- There is no D-1 counterpart to EAK (available capacity per unit), but named, MW-level unit status does come out after the fact: [[Electric Reliability Council of Texas|ERCOT]] at D+3, and nuclear units through EIA on the same weekday morning.
- The hardest limit for Tideseed is access and licensing, not data. ERCOT blocks addresses outside the US, [[PJM Interconnection|PJM]] forbids non-members from republishing its data, and Grid Status's terms bar use in a competing product.
- Every live result was taken on 2026-11-01 from a Turkish network, without keys. Nothing was tested from inside the US, so not one live row was read from the data hosts of ERCOT, [[California Independent System Operator|CAISO]], NYISO or [[Southwest Power Pool|SPP]], or from PJM's API.
- The answer to "what is the US EPTR?" is a lag curve, not a product name. Turkey publishes plans before delivery. The US releases information in steps after delivery: aggregates at D+2, named outages at D+3, named detail at D+60, [[Masked Offer Data|masked offers]] at about 90 days, priced transactions a quarter plus a month later.
- The open gap worth building is the calculation layer: a dated settlement rule table by tariff and docket, plus an as-of ledger like Grid Status's publish-time grammar. Vintages cannot be backfilled, so the ledger has to start on day one.

This guide is the English version of the Turkish report `data/reports/EPTR benzeri ABD veri sistemleri.md`. For the broader US data landscape (layers, lags, worked examples on [[Hourly and Daily Balancing Authority Operations Report|EIA-930]] and [[Electric Quarterly Report|EQR]], vendor money, live debates), read [[Energy Data and Analytics Field Guide]] first. This guide narrows to one question: which US systems play the role of EPTR and `eptr2`, and how each EPTR dataset maps to US public data.

## How to Read This Guide

The research date is 2026-11-01. The calculations were researched the same day and recovered and re-checked on 2026-11-02 ([recovery record](../../docs/handoff/eptr-recovery.md)). Where a primary text could not be opened, or a dispute could not be resolved, the relevant section says so.

Evidence tags, following the verification note `07-verification.md`:

- **[L]** a live, read-only request made by the research team on 2026-11-01.
- **[P]** a primary source that was read: statute, tariff, manual, operator file.
- **[S]** a secondary source: client code, vendor text, press, or an operator page seen only through a search summary. Client code counts as primary only for the client's own behaviour.

Only [L] and [P] count as confirmed. A claim resting on [S] alone should be treated as unproven until someone reads the primary text.

D is the delivery day, D-1 the day before, M+1 the following month. These match the G and A codes in [[Energy Market Regulatory Authority of Turkey|EPDK]]'s lists. Times are the operator's local time unless stated.

Turkish terms used below: EPTR is [[Energy Exchange Istanbul|EPİAŞ]]'s transparency platform and `eptr2` is Tideseed's Python client for it. PTF is the day-ahead clearing price and K.PTF its interim version. GÖP is the [[Day-Ahead Market|day-ahead market]], GİP the continuous intraday market and AOF its weighted average price. DGP is the balancing power market and SMF its system marginal price. KGÜP is the final day-ahead generation schedule [[Per-Unit Voltage|per unit]], KUDÜP the finalised settlement-period schedule after intraday trading, and EAK the available [[Installed Capacity Rating|installed capacity]] per unit. UEVM and UEÇM are settlement-basis metered generation and consumption, and UEVÇB is the settlement unit that carries them. GDDK is the retroactive settlement adjustment. PMS (MMS in eptr2) is the outage messaging system. Others are glossed where they first appear.

## Four Layers Instead of One Account

### The law points the other way

In Turkey the job sits with one body. Article 6(1) of the [2026 regulation](https://www.resmigazete.gov.tr/eskiler/2026/02/20260214-5.htm) gives the transparency platform to [[Energy Exchange Istanbul|EPİAŞ]], and [Decision 14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf) lists 151 rows, effective 2027-01-01, each with its source, resolution and publication time **[P]**.

US law starts from the opposite end. [FPA 220(a)(4)](https://www.law.cornell.edu/uscode/text/16/824t) ([[Federal Power Act Section 220]]) tells [[Federal Energy Regulatory Commission|FERC]] to rely on existing price publishers "to the maximum extent possible" and allows a federal electronic system only if they fall short. Subsection (f) of the same section excludes transactions inside ERCOT **[P]**. So there is no common list, no common login and no single publisher. Each form and each tariff defines its own data.

Federal rules still set a few floors. [18 CFR 35.28](https://www.law.cornell.edu/cfr/text/18/35.28) ([[18 CFR 35.28]]) requires [[Independent System Operator|ISOs]] and [[Regional Transmission Organization|RTOs]] to publish offer and bid data within three months with identities masked; to post uplift by zone, day and category within 20 days of month end, and resource-level monthly totals within 90 days; and to disclose every operator-initiated commitment within 30 days **[P]**. [18 CFR 37.5](https://www.law.cornell.edu/cfr/text/18/37.5) puts [[Open Access Same-Time Information System|OASIS]] on transmission providers, singly or jointly, so there is not even one OASIS address **[P]**. Texas goes its own way. [16 TAC §25.506](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506) sets a dated publication calendar. It is the US text most like Decision 14968, though much shorter **[P]**.

### The map is split too

[[PJM Interconnection|PJM]], [[Midcontinent Independent System Operator|MISO]], [[Electric Reliability Council of Texas|ERCOT]], [[Southwest Power Pool|SPP]], [[California Independent System Operator|CAISO]], [[New York Independent System Operator|NYISO]] and [[ISO New England|ISO-NE]] run [[Organized Wholesale Market|organized markets]]. The Southeast and part of the West have no central clearing. The [EIA-930 reference table](https://www.eia.gov/electricity/930-content/EIA930_Reference_Tables.xlsx) lists 81 codes: 68 active and 13 retired. Of the 68 active, 60 are in the US and 8 in neighbouring countries. Of the 60 US codes, 53 report demand and 7 are generation-only **[P]**. The counts of 63 and 64 in older notes look stale; use 60. Alaska, Hawaii and Puerto Rico have no market and sit outside the [[Hourly and Daily Balancing Authority Operations Report|EIA-930]] regions.

| Layer | Systems | What it gives | Typical lag |
|---|---|---|---|
| ISO/RTO portals | Data Miner, Market Reports, EMIL, SPP Portal, OASIS, MIS, ISO Express | Nodal prices, load, fuel mix, constraints, [[Masked Offer Data\|masked offers]], uplift | Minutes to four months |
| Federal sources | [[Energy Information Administration\|EIA]], FERC, [[Environmental Protection Agency\|EPA]], [[Commodity Futures Trading Commission\|CFTC]], [[Nuclear Regulatory Commission\|NRC]], [[US Department of Energy\|DOE]] | Named plants, priced transactions, positions by trader class | Hours to a quarter |
| Open code | `gridstatus`, [[Public Utility Data Liberation Project\|PUDL]], Open Grid Emissions | A common vocabulary, versioned copies | The source's own lag |
| Commercial vendors | [[Yes Energy]], Hitachi, [[Wood Mackenzie]], Argus, ICE, Modo, [[Tyba]] | Sensors, vintage archives, forecasts, [[Bid-to-Bill Software\|bid-to-bill software]], reference prices | Depends on the vendor |

### US terms and their nearest Turkish concepts

Most of these pairings are similar roles, not the same calculation.

| US term | Meaning | Nearest Turkish concept |
|---|---|---|
| [[Day-Ahead Market\|Day-ahead (DA) market]] | Next-day clearing on a full network model | GÖP, but with nodal prices instead of one price |
| [[Real-Time Market\|Real-time (RT) market]] | 5-minute dispatch [[And Pricing\|and pricing]] | SMF and DGP together, with no separate imbalance price |
| [[Locational Marginal Pricing\|LMP]] (LBMP at NYISO) | A node's price in \$/MWh | PTF in DA and SMF in RT, but by location |
| Pnode, [[Pricing Node\|CPNode]], [[Settlement Point]], PTID | Price-location identifiers | Loosely UEVÇB, but a network point, not a licensed unit |
| Hub | Fixed-weight average of nodal prices | None; Turkey has one price |
| [[Virtual Bidding\|Virtual]] (INC, DEC, UTC) | Financial DA position settled against RT | None |
| [[Uplift]] ([[Operating Reserve]], [[Revenue Sufficiency Guarantee\|RSG]], [[Bid Production Cost Guarantee\|BPCG]], [[Net Commitment Period Compensation\|NCPC]]) | Cost recovery for units the operator commits | In spirit, the Fark Tutarı (difference amount) |
| [[Financial Transmission Right\|FTR]], ARR, TCC, CRR | Tradable rights to DA [[Congestion Revenue\|congestion revenue]] between two nodes | None |
| [[Reliability Pricing Model\|RPM]], [[Planning Resource Auction\|PRA]], [[Installed Capacity Rating\|ICAP]], [[Forward Capacity Market\|FCM]] | Capacity auctions | The [[Capacity Mechanism\|capacity mechanism]], but cleared by auction |
| Resettlement (S7, S55, S105 and so on) | Scheduled recalculation of a past day | GDDK, but by day and on a fixed calendar |

## Seven Operators, Seven Interfaces for the Same Price

[[PJM Interconnection|PJM]] uses one REST API, [[Midcontinent Independent System Operator|MISO]] static files plus JSON, [[Electric Reliability Council of Texas|ERCOT]] a catalogue plus API, [[Southwest Power Pool|SPP]] a file tree, [[California Independent System Operator|CAISO]] one query endpoint, NYISO file paths, and [[ISO New England|ISO-NE]] CSV files plus a login-only API. A PJM client deals with paging, keys and archive rules. A MISO client deals with file names, what the date in a name means, and `.xls` header rows. eptr2's call [[Pattern Energy|pattern]] fits PJM and ERCOT. MISO and SPP need a file-resolver layer first.

| Operator | Main public systems | Scale | Access and limits | Price resolution | Publication lag |
|---|---|---|---|---|---|
| PJM | [Data Miner](https://www.pjm.com/markets-and-operations/etools/data-miner-2), Data Viewer, [[Reliability Pricing Model\|RPM]] and FTR files | 112 feeds, 14,098 buses, 12 hubs | Free key and PJM account; 600 connections a minute for members, 6 for non-members; 50,000 rows a call | DA hourly, RT 5-minute, by pnode | DA 13:30 EPT on D-1; unverified RT every 5 minutes |
| MISO | [Market Reports](https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/), [`public-api`](https://public-api.misoenergy.org/), [Data Exchange](https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us) | 235 report names, 2,628 CPNodes | Files and JSON open; Data Exchange with a key at 100 calls a minute and 24,000 a day, non-US access by IP whitelist only | DA hourly, RT 5-minute | Ex-ante 13:30 EPT, ex-post by 16:30; RT prelim D+1, final about D+4 |
| ERCOT | [EMIL](http://web.archive.org/web/20261022062255/https://www.ercot.com/mp/data-products/), [Public API](https://developer.ercot.com/applications/pubapi/user-guide/using-api/), 60-day disclosure | At least 208 product IDs; 18,000+ buses, fewer than 1,000 settlement points | Free key and Bearer token; 30 requests a minute; 1,000 files per download; non-US restricted | [[Day-Ahead Market\|DAM]] hourly, [[Security-Constrained Economic Dispatch\|SCED]] [[Locational Marginal Pricing\|LMP]] about 5-minute, settlement price 15-minute | Per run; disclosures at D+2, D+3, D+7, D+60; latency not measurable |
| SPP | [Portal and FTP](https://www.spp.org/Documents/28853/SPP%20Public%20Data%20Access%2020230707.pdf) | 63 reports, 21 charts; balancing areas `SPP` and `SWPW` | Anonymous web and FTP; no documented REST; no stated limit | DA hourly, RTBM 5-minute | DA after 13:00 CPT; RTBM about 5 minutes before the interval ends |
| CAISO | [[Open Access Same-Time Information System\|OASIS]], Today's Outlook, daily reports **[S]** | 3 trading hubs, [[Pricing Node\|PNode]], APNode, LAP; [[Energy Imbalance Market\|WEIM]] and EDAM areas | CSV or XML inside ZIP; key not confirmed; one request per 5 seconds only in a code comment | DA hourly, FMM 15-minute, RTD 5-minute | DA target 13:00 PT; RT not measured |
| NYISO | MIS archive, `oasis-postings` **[S]** | 11 load zones, 4 external zones, generator buses | Anonymous file paths; no REST contract; no limit found | DA hourly, RT 5-minute | DA 11:00 on D-1 (tariff); RT every RTD run |
| ISO-NE | [ISO Express](https://www.iso-ne.com/isoexpress/), [Web Services](https://webservices.iso-ne.com/docs/v1.1/) | 1,207 locations; about 90 resource groups, 490 paths | CSV open, `/transform/csv/` needs a session cookie; API needs an approved login | DA hourly, RT 5-minute | DA about 13:00; RT prelim near real time; final mostly next business day |

The second table puts the internals side by side. Run names, price statuses and revision methods are not shared between operators. A pipeline that stores one value per hour, EPTR-style, is wrong by design in the US.

| Operator | DA close, results | Run chain | Price statuses | Revision trail | Location ID | Settlement cycle |
|---|---|---|---|---|---|---|
| PJM | 11:00, 13:30 EPT | RSC, SPD, SFT; RT SCED, LPC, IT SCED | Unverified, verified, settlements verified | `version_nbr`, `row_is_current` | `pnode_id`, quarterly model | Weekly and monthly bills, corrections for two years |
| MISO | 10:30, 13:30 EPT | [[Security-Constrained Unit Commitment\|SCUC]], SCED, SCED-Pricing; UDS, Ex-Post Calculator | Ex-ante, prelim ex-post, final ex-post | Separate files, prelim deleted, correction packages | EPNode, CPNode | S7, S14, S55, S105 |
| ERCOT | 10:00, no later than 13:30 CPT ([Section 4](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx) §4.5.1, §4.5.2, pp. 4-85, 4-90) **[P]** | DAM, [[Reliability Unit Commitment\|RUC]], SCED, RTD indicative | SCED LMP, 15-minute [[Settlement Point]] Price | NP4-196-M, NP4-197-M: original and corrected | Settlement Point, Electrical Bus, Resource Name | DA on business day 2; RT on days 5, 55 and 180, day 365 at the latest ([Section 9](https://www.ercot.com/files/docs/2023/06/01/09-120126_Nodal.docx)) **[P]** |
| SPP | 09:30, 13:00 CPT | DA SCED, DA RUC, RTBM SCED; separate dispatch [[And Pricing\|and pricing]] solutions | One posting, flagged estimated or corrected | File reposted, no version field | PNode, Settlement Location, masked RCode | S7, S53, S120, `R<ddd>` up to 330 days |
| CAISO **[S]** | 10:00, 13:00 PT ([Appendix A](https://www.caiso.com/documents/appendix-a-master-definition-supplement-as-of-may-29-2026.pdf), "Market Close", PDF p. 128) **[P]** | [[Improved Forest Management\|IFM]], RUC, HASP, FMM, RTD | Binding and advisory intervals | `PRC_CORR_GRP` | Resource ID and PNode separate | T+9B, T+70B; if needed T+11M, T+21M, T+24M ([Section 11](https://www.caiso.com/documents/section-11-california-iso-settlements-and-billing-as-of-jul-22-2026.pdf) 11.29.7.1) **[P]** |
| NYISO | 05:00, 11:00 | SCUC, [[Real-Time Co-Optimization\|RTC]], RTD | Price treated as correct unless reserved | Notice process in the tariff | PTID | Open five months, corrected bill around day 120 |
| ISO-NE | 10:30, 13:30 | Simultaneous DA optimization; RT 5-minute | Prelim, final | Separate files, different schema | Location ID | Meter correction limit 101 days |

### Identity and time rules are the client's real work

In Turkey a `uevcb_id` identifies a unit on its own. In the US the unit, the price point and the company are separate identifiers, and the links between them are often unpublished. PJM treats coordinates as [[Critical Energy Infrastructure Information|CEII]]. At CAISO you cannot infer the resource-to-[[Node-to-Plant Mapping|node mapping]] from name similarity. The time base also varies by operator, so each feed's labelling rule has to be checked on its own.

| Operator | ID example | Change trail | Time base | Daylight-saving marker |
|---|---|---|---|---|
| PJM | `pnode_id` integer; type and subtype fields | Quarterly model (2026: March 11, June 10, Sept. 16); `effective_date`, `termination_date` | `_ept` local, key on `datetime_beginning_utc` | Filter by UTC; Data Miner reads the [[Repeated Hour\|repeated hour]] as standard time **[S]** |
| MISO | EPNode `U WEC PORTWAS0 PWASH_PW1`, CPNode `AMIL.BWSS_SF` | Quarterly, on the 1st of the month; `Dead_Node_Report` | EST all year, interval-ending label | None; the 2026-11-01 file holds 24 hours |
| ERCOT | Prefixes `HB_`, `LZ_`, `DC_`; types `RES`, `LZ`, `HUB` | NP4-160-SG mapping list | Texas prevailing time, with offset | Flag name varies by report: `DSTFlag` in NP4-190-CD and NP6-905-CD, `repeatHourFlag` in NP6-788-CD ([API spec](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json)); `*` inside `Hour Ending` |
| SPP | Settlement Location up to 25 characters; RCode `1_` offer, `0_` bid | New hub 45 days ahead; mapping file keeps no history | GMT column, `Interval` is interval-ending | `d` suffix in the file name |
| CAISO **[S]** | `TH_SP15_GEN-APND`; `DLAP_` prefix, `-APND` suffix | `ATL_PNODE_MAP`, weights not read | Query in UTC, `-0000` suffix; `OPR_HR` hour ending | Empty row left in spring |
| NYISO | PTID, for example `PJM_GEN_KEYSTONE` 24065 | No document found | `Time Zone` column EDT or EST | Repeated hour resolved by location **[S]** |
| ISO-NE | `Location ID`: 4000 Hub, 4001 to 4008 load zones | Zone changes by [[Federal Energy Regulatory Commission\|FERC]] filing | Local; report stamp switches between EDT and EST | `02X` hour label |

Sources: the [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf), [BPM-010](https://cdn.misoenergy.org/BPM-010%20Network%20and%20Commerical%20Models49557.zip), [Data Guide v36](https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip), the [MST](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) and a live [ISO-NE file](https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261101.csv) **[P, L]**. These rules break in production. A 25-hour day has $25 \times 12 = 300$ five-minute intervals instead of 288, and `gridstatus`'s latest commit on 2026-11-01 fixed exactly that kind of ERCOT repeated-hour bug **[L]**. The same client once returned 11,681 nodes instead of 13,018 for a historical hour because it joined retired nodes wrongly ([CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md)) **[P]**. See also [[Hour-Ending Convention]].

### PJM: one API, in-row versions, a narrow door for non-members

[Data Miner](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-availability) is PJM's public data store. The API root is `https://api.pjm.com/api/v1/`, the auth header is `Ocp-Apim-Subscription-Key`, and each feed has `/<feed>` and `/<feed>/metadata` endpoints ([API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf)) **[P]**. The key does the job of [[Energy Exchange Istanbul|EPİAŞ]]'s TGT login ticket. A non-member also confirms internal use to PJM by email.

The non-member limit makes bulk pulls slow. Six connections a minute at 50,000 rows each is 300,000 rows a minute. At the scale of the [Bus Model](https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-bus-model-updates/lmp-bus-model.xlsx), one day of 5-minute nodal data is

$$R = N_{bus} \times I = 14{,}098 \times 288 = 4{,}060{,}224 \text{ rows}, \qquad t = \frac{R}{6 \times 50{,}000\ \text{rows/min}} \approx 13.5 \text{ min}$$

where $N_{bus}$ is the number of buses and $I$ the 5-minute intervals in a day. The verification note repeated this arithmetic; the real row count was not measured. The bus count was taken again on 2026-12-28 from PJM's file of 2026-09-16; the earlier 14,099 included the header row **[L]**.

The daily cycle is fixed by [M11 rev. 138](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf), effective 2026-12-01 **[P]**. The window closes at 11:00 EPT on D-1. RSC does mixed-integer commitment over a 48-hour horizon, SPD produces dispatch and LMPs with a linear program, and SFT feeds constraints from the AC contingency check back to SPD. Results come out before 13:30 as `da_hrl_lmps`. In real time, RT SCED dispatches every 5 minutes, LPC reprices the same case with integer relaxation for fast-start units, and IT SCED produces `five_min_itsced_lmps` with a two-hour look-ahead. EPTR has no counterpart to that forward price.

The same RT price passes through three states: `rt_unverified_fivemin_lmps`, then verified `rt_fivemin_hrl_lmps` and `rt_hrl_lmps`, then at month close `rt_fivemin_mnt_lmps` and `rt_da_monthly_lmps`. That the last step arrives on the fourth business day of the month is confirmed only by a 2018 [release note](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx). The 2025-11-19 release changed this field and the new text could not be read. Revisions live inside the feed: a query that does not filter on `row_is_current` can double count. Hourly LMPs move to the archive after 731 days and 5-minute LMPs after 186 days. An archive query must stay inside one UTC calendar year, cannot be sorted and cannot be filtered by pnode ([Historic Data Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-historic-data-guide.pdf)) **[P]**. The `_ept` fields follow daylight saving, so the time key must be `datetime_beginning_utc`. Data Miner can serve a previously computed result set again; `gridstatus` checks `totalRows` on each page and raises `DataMinerSnapshotMismatch` ([CHANGELOG](https://github.com/gridstatus/gridstatus/blob/main/CHANGELOG.md)) **[S]**.

PJM lists in its own words what it withholds: single-generator output, nodal load, RPM commitments, unit outages, unmasked offers, coordinates and shape files ([Data Availability](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-availability)) **[P]**. Offers open masked after four months. [M33 §6.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m33.pdf) requires published aggregates to cover more than three participants and at least a transmission zone, and fuel mix to hold at least three sources per category. Two named datasets are open all the same. The `gen_specific_uplift_credit` feed carries a `generator` field, and [FTR results](https://www.pjm.com/-/media/DotCom/markets-ops/ftr/annual-ftr-auction/2026-2027/2026-2027-annual-auction-round-1-results.xlsx) carry a `Participant` column. The 2026/27 annual round 1 file has 117,990 rows and 244 participants **[L]**.

### MISO: open files and JSON work, the keyed channel is closed abroad

MISO has three channels. Static files on `docs.misoenergy.org` and JSON on `public-api.misoenergy.org` need no key and work from Turkey **[L]**. The old data broker is gone. The [notice](https://www.misoenergy.org/markets-and-operations/rtdataapis/) says "As of December 12, 2025, these data feeds are available in JSON format only", and the old URL returns 200 with `{"error": "no data", ...}` **[P, L]**. `public-api` resembles EPTR's anonymous `dashboard/*` feeds: `FuelMix`, `RealTimeTotalLoad`, `GetRealTimeFiveMinExPost/{Current,Rolling}`, `BindingConstraints/RealTime`, `RealTimeRSGCommitments`, with a courtesy limit of once a minute. Price history reaches back to yesterday at most, and `Rolling` grows to 25 MB by afternoon **[L]**.

On the file side there is no directory listing; you build the name. Daily files start on 2023-01-01, and monthly ZIPs go back to 2005-04 **[L]**. The nastiest trap is what the date in the name means: `20261030_da_bc.xls` is market day 10/31, `20261030_rt_pbc.csv` is 10/29, and `20261030_da_expost_lmp.csv` is 10/30 **[L]**. Hours are EST all year, so from March to November HE1 is 01:00 to 02:00 local time. The `INTERVAL` label is interval-ending: averaging the labels 00:05 through 01:00 reproduced HE1 in the prelim file within 0.005 at all 2,628 nodes, while averaging 00:00 through 00:55 drifted by up to \$17.58 **[L]**.

MISO publishes two DA prices. SCED produces the [[Ex-Ante Price|ex-ante price]], SCED-Pricing produces the [[Ex-Post Price|ex-post price]], and settlement uses only ex-post ([BPM-002 r27](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip)) **[P]**. This is not the K.PTF-to-PTF relationship. K.PTF is an early run of the same price; ex-ante and ex-post are two different pricing methods. In the 2026-11-01 DA, 39,963 of 63,072 node-hours differed by at least half a cent, with a mean difference of \$0.071 and a maximum of \$2.53 **[L]**. In RT, prelim prices come out by noon on D+1 and final prices by 17:00 EST on the fifth business day; in live samples final arrived at D+4. When final arrives the prelim file is deleted, so anyone who wants to measure revisions has to copy it every day **[L]**. Later corrections come in named packages such as "July 15 2026 Pricing Correction" ([Market Reports](https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/)) **[P]**. Every day is resettled at S7, S14, S55 and S105, with a 120-day dispute limit and a one-year resettlement limit ([BPM-005 r29](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip)) **[P]**. This is the closest structure to GDDK, but it runs daily on a calendar rather than monthly.

Data Exchange is not real time: data refresh once a day, DA at about 18:45 GMT and RT at about 08:45 GMT. MISO points to the API as the "correct" value; Market Reports files are one-off snapshots. The [FAQ](https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us) is plain about outside access: IPs are whitelisted, and "We do not provide global access otherwise" **[P]**. With the right CA store, both hosts returned 403 from Azure Application Gateway **[L]**. Python's default store lacks GlobalSign Root R46, so a TLS error shows first; there is no network interception **[L]**. MISO [paused](https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/) its plan to remove reports from the site, but the same FAQ still says it "will eventually discontinue" them, and neither text is dated **[P]**. One of the two nodal price channels that work from Turkey depends on that plan; the other is ISO-NE.

Offer files open on exactly day 90: `20260803_da_co.zip` returned 200 with a 2026-11-01 07:04:44 GMT stamp, and `20260804_da_co.zip` returned 404 **[L]**. Unit codes are masked but stable across days. FTR results are named: the November 2026 MPMA file holds 121,159 rows and 147 participants **[L]**. [[Uplift]] is named too: `_Total_Uplift_by_Resource.xlsx` gives the CPNode name **[L]**.

### ERCOT: the interface closest to eptr2, but closed to Turkey

ERCOT is structurally the most EPTR-like system. Its [EMIL](http://web.archive.org/web/20261022062255/https://www.ercot.com/mp/data-products/) catalogue gives every product a fixed ID, frequency, rule and retention period, and the [Public API](https://developer.ercot.com/applications/pubapi/user-guide/using-api/) serves the same products as paged JSON under `https://api.ercot.com/api/public-reports/{emilId}/{artifact}` **[P]**. The difference is at the door. [Known Limitations](https://developer.ercot.com/applications/pubapi/known-limits/) says "regions outside the United States of America are restricted", and in testing 19 of 19 ERCOT hosts and paths returned 403; only `developer.ercot.com` was open **[P, L]**. Everything in this subsection comes from documents, the open spec and client code. No ERCOT data row was read live.

Authentication has two parts: `Ocp-Apim-Subscription-Key` and an `Authorization: Bearer` token from Azure B2C. The token lives one hour and cannot be refreshed. EPİAŞ's two-hour TGT works with a single header. Unlike EPTR, ERCOT publishes its limits: 30 requests a minute, 429 above that, and 1,000 files per historical download. Retention varies by product: `np6-788-cd` 5 days, `np6-905-cd` 7 days, `np4-190-cd` 31 days, the 60-day disclosures 1,462 days ([archived copy](http://web.archive.org/web/20261022044344/https://www.ercot.com/mp/data-products/data-product-details?id=NP6-788-CD)). The API archive promises at least seven years ([release notes](https://developer.ercot.com/applications/pubapi/relnotes/)) **[P]**. The real catalogue is the `GET /` response, because the open [OpenAPI file](https://github.com/ercot/api-specs/blob/main/pubapi/pubapi-apim-api.json) was last committed on 2024-02-21 and lacks the RTC+B products. A 200 response does not guarantee data: between 2026-06 and 2026-08, NP6-331-CD, NP5-525-CD and NP3-914-EX returned `totalRecords: 0` while MIS kept publishing ([issue 146](https://github.com/ercot/api-specs/issues/146)) **[P]**.

The price chain has two steps. SCED normally produces an LMP every 5 minutes (NP6-788-CD), and settlement uses the 15-minute Settlement Point Price (NP6-905-CD). The [Grid Status guide](https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md) says ERCOT data have no LMP components and that "ERCOT ignores losses", and it approximates [[Transmission Congestion|congestion]] by the difference from the hub **[S]**. Corrections do not overwrite; they become separate products. NP4-196-M and NP4-197-M carry original and corrected values side by side, and in EWS [`value1` is the original and `value2` the corrected](https://developer.ercot.com/applications/ews/Market%20Information%20Messages/Market%20LMPs%2C%20SPPs%2C%20Price%20Corrected%20LMPs%20and%20Price%20Corrected%20SPPs/) price **[P]**. [RTC+B](https://developer.ercot.com/applications/pubapi/relnotes/) went live on 2025-12-05 ([[ERCOT RTC+B Go-Live]]): SCED co-optimizes energy and [[Ancillary Service|ancillary services]], the [[Operating Reserve Demand Curve|ORDC]] ended, batteries moved to a single ESR model, and charging MW left the demand figure ([issue 121](https://github.com/ercot/api-specs/issues/121)) **[P]**. That date is a [[Series Break|schema break]] in every multi-year ERCOT series. The DAM close time and the settlement cycle sit in the Nodal Protocols, which could not be read because the files were blocked.

The deepest named data in the US is here. It is released with a lag, and its rules come from Texas law, not a FERC tariff:

| When | What | Form | Reports (name mapping) |
|---|---|---|---|
| D+2 | Energy and ancillary offer curves, resource output, actual load, bid curves | Aggregate | NP3-907-EX, NP3-908-ER, NP3-909-ER, NP3-910-ER, NP3-911-ER |
| D+3 | The highest-priced offer selected in each interval, with company name | By company | NP3-914-EX, NP3-915-EX |
| No later than 3 business days after the outage ends | Forced outages and derates: name, rating, MW available during the outage, start, end, reason | By resource name | NP1-346-ER; D+3 in practice **[S]** |
| D+7 | Offers above the clearing price when it exceeds 50 × the gas index | By company | NP3-987-EX |
| D+60 | Offer curves, resource output, dynamic schedule, State Estimator flows | By company and resource name | NP3-965-ER, NP3-966-ER, NP3-991-EX |

The table's rules come from [§25.506](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506); the forced-outage subsection was added on 2025-05-28 **[P]**. That NP1-346-ER posts on the third day after each operating day comes from a search summary of [ERCOT notice M-C012723-01](https://www.ercot.com/services/comm/mkt_notices/M-C012723-01) and from client code **[S]**. NP3-965-ER holds HSL, LSL, Base Point and Telemetered Net Output, and Settlement Metered [[Net Energy for Load|Net Energy]] is 15-minute and by resource (`/np3-965-er/60_sced_smne_gen_res`). The file itself was not read, and its unit is not stated **[P]**. The [[Construction and Operations Plan|COP]] file `60_cop_all_updates` carries status, HSL, LSL and ancillary fields but no MW schedule field. That finding rests on the 2024 spec, from before RTC+B **[P]**. See [[60-Day Disclosure Report]].

### SPP: no REST, the real interface is a file tree

SPP's [Public Data Access](https://www.spp.org/Documents/28853/SPP%20Public%20Data%20Access%2020230707.pdf) document is explicit: "Programmatic (API) access to public data is via FTP". [Data Guide v36](https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip) (2026-09-17) gives the Portal and FTP path for every report **[P]**. The `file-browser-api` that `gridstatus` uses is undocumented, and SPP calls access outside its official interfaces "neither supported nor encouraged" ([Interfaces guide](https://www.spp.org/media/2598/spp-system-interfaces-stakeholder-reference-guide.pdf)) **[P]**. An eptr2-like client for SPP is therefore a catalogue and parser layer, not a key mapping. The data hosts timed out from Turkey, for unknown reasons **[L]**.

The calendar is fixed by [Protocols 121](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) (2026-11-03). DA closes at 09:30 CPT, dispatch results come by 13:00 with LMPs and MCPs after that, DA RUC starts by 13:45 or 45 minutes after the DA results, whichever is later, and RTBM runs every 5 minutes, posting LMPs about 5 minutes before the interval ends. SCED produces two independent solutions: settlement MW come from the dispatch solution and prices from the pricing solution **[P]**. Turkey has no equivalent, because PTF comes from a single clearing. The late-correction threshold is sharp: if notice comes after 17:00 on the fifth business day after the operating day, SPP needs FERC approval. Statements arrive at S7, S53 and S120, resettlement runs up to 330 days, and billing is weekly.

The file traps show up in SPP's own samples **[P, L]**. Some headers have a leading space (` NSI`), date formats change from file to file, `TCR_REF_PRICES_*` is pipe-delimited with no header row, and `Interval` is interval-ending. One day of `RTBM-LMP-DAILY-BUS` is 248.7 MB and 2.59 million rows. Files such as `RAMP_SHARING.csv` are overwritten, and daily load files are deleted after the annual summary. `SL_to_Pnode_to_Zone_with_Area.csv` has a date column but keeps no dates: all 296,791 rows end on 12/31/2999, so the user has to keep old mappings. Since 2026-04-01 `SPP` is not the only area: [[SPP RTO West|RTO West]] brought [`SWPW`](https://www.spp.org/western-services/rto-expansion/), [[System Energy Price|MEC]] differs by area, and `BAA` has to be part of every key. [WEIS](https://www.spp.org/western-services/weis/) ended the same day.

### CAISO: one query endpoint, all endpoint knowledge second-hand

`caiso.com` failed at DNS from the Turkish network: none of its six authoritative name servers answered **[L]**. Every endpoint fact here therefore comes from [`gridstatus` code](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py), BPA documents or the press, and should not count as confirmed **[S]**. The claims that OASIS needs no key and that bid data open after 90 days stayed open in the verification note.

Unlike EPTR, OASIS is a single endpoint: `https://oasis.caiso.com/oasisapi/SingleZip` takes a `queryname`, a fixed `version` and a `market_run_id`, and returns CSV or XML inside a ZIP. `gridstatus` defines 37 datasets; OASIS's own catalogue could not be read. The version number differs by report (`PRC_LMP` 12, `PRC_INTVL_LMP` 3, `ENE_EIM_TRANSFER_TIE` 4), and the same run has different names in different reports: the 5-minute RTD is `RTM` in `PRC_INTVL_LMP` and `RTD` in `PRC_SPTIE_LMP`. The price column changes too: `MW` in `PRC_LMP`, `PRC` in `PRC_RTPD_LMP`, `VALUE` in `PRC_INTVL_LMP`. Windows are narrow: 31 days for one node, one day for all nodes in DA, one hour in RT. A code comment gives the limit as one request per 5 seconds, which puts a full-node RT year at about 12 hours per report ($8{,}760 \times 5\ \text{s}$).

The worst failure is silent. A "no data" answer comes back as HTTP 200 with XML inside the ZIP, and in `gridstatus` a 429 that survives retries turns into an empty DataFrame, so a rate limit and a report not yet produced look the same. Treat an empty OASIS response as an error. Corrections are tracked through the `PRC_CORR_GRP` report. The normal window is 3 business days for DAM and 5 for [[Real-Time Market|RTM]] ([Section 35](https://www.caiso.com/documents/section-35-market-validation-and-price-correction-as-of-may-1-2026.pdf) 35.2, PDF p. 2) **[P]**. For a new area it is 10 business days: in DAM for at most 180 days after an EDAM entry ([33.35](https://www.caiso.com/documents/section-33-extended-day-ahead-market-as-of-sep-11-2026.pdf)), in RTM for at most 90 days after an EIM entry ([29.35](https://www.caiso.com/documents/section-29-energy-imbalance-market-as-of-sep-11-2026.pdf)) **[P]**. Whether a [[Price Correction|corrected price]] overwrites the old one is unknown. Resource ID and PNode are separate identifiers: in the [BPA file](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/BPA-EIM-Pricing-Nodes.zip) the PNode of resource `ARW_2_RTLSNKRD_Z1` is `RTLSNKRD_2_Z1GNODE` **[P]**. WEIM and EDAM data come through OASIS, not a separate site. That [[Extended Day-Ahead Market|EDAM]] started on 2026-05-01 with [[PacifiCorp]] and that [[Portland General Electric|PGE]] joined on 2026-10-01 could not be read from a primary text **[S]**.

### NYISO: a move between two hosts, and no data file read

No live NYISO data file was read. `*.nyiso.com` failed at DNS, and `oasis-postings.prod.nysdi.com` returned 403 from CloudFront edge `IST50-P1` **[L]**. What is known comes from the [MST tariff](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) **[P]** and [`gridstatus` code](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py) **[S]**. The old archive is a naming rule, not REST: `csv/{dataset}/{YYYYMMDD}{dataset}{_zone or _gen}.csv`, plain CSV for about the last ten days ([list P-2A](https://mis.nyiso.com/public/P-2Alist.htm), ten daily files on 2026-12-28) **[P]** and monthly ZIPs before that. `gridstatus` now reads most series from the new host with the pattern `{FOLDER}/CSV/{YYYY/MM/DD}/{filename}-{YYYYMMDD}.csv`. [PR #960](https://github.com/gridstatus/gridstatus/pull/960) and [#961](https://github.com/gridstatus/gridstatus/pull/961) say MIS stopped updating `isolf` and two BTM files in October 2026 **[S]**. NYISO's own lists ([P-7](https://mis.nyiso.com/public/P-7list.htm), [P-70A](https://mis.nyiso.com/public/P-70Alist.htm), [P-70C](https://mis.nyiso.com/public/P-70Clist.htm)) show all three updated on 2026-12-27 or 2026-12-28, so MIS has not stopped **[P]**. Release 0.37.0 reads the fuel mix from MIS; by 2026-12-28 the main branch had moved that to the new host too **[S]**. No official NYISO notice of the move was found, so a full migration is unconfirmed.

The tariff side is clear **[P]**. Bids close at 05:00, SCUC sets the DA LBMP, and results are out by 11:00. The clause "All schedules shall be considered proprietary" is the exact opposite of KGÜP. Even so, MST 4.2.5 makes NYISO post the statewide day-ahead energy schedule and the total operating capability forecast on OASIS. So a statewide total of KGÜP and EAK exists at D-1, under an unknown file name. RTD runs every 5 minutes over five time points, and only the first is binding. RTC runs every 15 minutes over ten points, 15 minutes apart; the tariff gives this period as two hours and fifteen minutes in §2.18 and as two and a half hours in §4.4.1.1 (read 2026-12-28) **[P]**. It commits quick-start units and schedules external transactions **[S]**. Price corrections work by reservation: notice is due by 17:00 the next day for RT and before the operating day starts for DA, then corrections follow within 2 business days for DA and 4 for RT. After that a price changes only by FERC or court order. Bids are released without names after three months (MST 6.3); the files were not seen. The Resource-Specific Uplift Report must give each generator's monthly total within 90 days. One trap: according to `gridstatus`, negative congestion in the raw file means a higher LMP, and the client flips the sign **[S]**.

### ISO-NE: the most open system from Turkey, with one cookie

The whole CSV catalogue works from Turkey, but a cold request gets 403. Any public page, such as [`/isoexpress/web/reports/pricing`](https://www.iso-ne.com/isoexpress/web/reports/pricing), sets the cookies `dtCookie`, `AWSALB`, `AWSALBCORS` and `isox_token`. In the same session, seven of seven `/transform/csv/` reports returned 200 `text/csv` with no login **[L]**. `/static-transform/csv/histRpts/...` needs no cookie. Which cookie carries the permission was not tested. [Web Services v1.1](https://webservices.iso-ne.com/docs/v1.1/) uses HTTP Basic, accounts open [on application](https://www.iso-ne.com/participate/support/web-services-data), and the document states no limit **[L, P]**.

DA offers close at 10:30 and results come by 13:30 at the latest. Sampled file stamps ran from 12:42 to 13:24, with one outlier at 14:42 ([Market Rule 1](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf), [[ISO-NE Market Rule 1]]) **[P, L]**. Every row carries LMP, energy, congestion and loss. On 2026-10-01, across 1,207 locations, 28,968 DA rows and 28,968 RT rows, the identity LMP = energy + congestion + loss held with zero error **[L]**. The file format is row-tagged: `C` comment, `H` header, `D` data, `T` trailer. Prelim and final schemas differ. A future-dated offer file returns 200 with "No data exists for this period.", and an RT file that is not yet final returns 404. On the day daylight saving ends the hour label becomes `02X`.

The gap between prelim and final could be measured. Over 10 days in October 2026, 286,059 merged location-hours showed only 2 changes, the largest \$0.11, and the Hub never changed. Final came on the next business day on 9 of the 10 days **[L]**. That is reassuring for calm days and proves nothing about stressed ones. The rule's upper bound is five business days, after which an emergency FERC filing is needed **[P]**. Disclosure under [Attachment D](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/attach_d/attachment_d.pdf) falls on the first day of the fourth calendar month after the operating month, so the lag ranges from 90 to 123 days. Schedule on the 1st of the month, not on a day count **[P]**. Masked identities are durable: between 2025-07-01 and 2026-07-31, 355 of 369 assets and 100 of 110 participants kept the same IDs **[L]**. Some data sits outside the mask. [`monthlyassetncpc`](https://www.iso-ne.com/transform/csv/monthlyassetncpc?month=202606) names the asset, for example a \$5,579.39 RT credit for `MANCHESTER 10/10A CC` on 2026-06-01 **[L]**. See [[Net Commitment Period Compensation]].

### No clearing price in the Southeast and the non-market West

In the Southeast, price shows up in four thin layers **[P]**. [SEEM](https://southeastenergymarket.com/faq/) ([[Southeast Energy Exchange Market]]) is a 15-minute non-firm energy platform with a 4 MW minimum. It handled 1,303,000 MWh in 2025 ([2025 audit report](https://southeastenergymarket.com/wp-content/uploads/2025-Annual-Report.pdf)). It is not an order book; in role it resembles Turkey's GİP. Its [Market Rules](https://southeastenergymarket.com/wp-content/uploads/SEEM-Market-Rules-1.pdf) require volume in an hourly report 15 minutes later, an hourly weighted average price in a daily report at 06:00 CT on D+1, and ranges plus masked orders with a four-month lag in a monthly report. "Public Data" sits behind a free [account](https://southeastenergymarket.com/my-account/) **[L]**. A [settlement](https://southeastenergymarket.com/wp-content/uploads/FERC-Accepts-Southeast-Energy-Exchange-Market-Settlement.pdf) that FERC accepted on 2026-01-05 makes the previous hour's average price public. [WRI](https://www.wri.org/technical-perspectives/southeast-energy-market-missed-cost-savings) says posting has begun; we did not see it **[S]**. The rest is [[Hourly and Daily Balancing Authority Operations Report|EIA-930]] operating data, [[Electric Quarterly Report|FERC EQR]] transaction records and OASIS sites on [[Open Access Technology International|OATI]]. The OASIS sites timed out from Turkey **[L]**. [[Energy Information Administration|EIA]]'s hub file has no Southeast entry.

In the non-market West, physical data is good and price is weak. [BPA](https://transmission.bpa.gov/Business/Operations/) ([[Bonneville Power Administration]]) publishes load and generation as keyless flat files. [`baltwg.txt`](https://transmission.bpa.gov/Business/Operations/Wind/baltwg.txt) is a 5-minute, seven-day rolling file that was about 9 minutes behind at test time, and annual files [go back to 2007](https://transmission.bpa.gov/Business/Operations/Wind/default.aspx) **[L, P]**. No public hourly price was found for [[Mid-Columbia|Mid-C]] or [[Palo Verde]]. The open records are EIA's daily peak blocks, published every two weeks, and the EQR **[L]**. [[Markets+]] is not live yet: [SPP](https://www.spp.org/western-services/marketsplus/) targets October 2027, and no market data has been published **[P]**.

## The Federal Layer Is Slow but Named

Federal data is not a platform. Each collection was built for its own legal purpose: [[Energy Information Administration|EIA]] for statistics, [[Federal Energy Regulatory Commission|FERC]] for tariff filing, [[Environmental Protection Agency|EPA]] for emissions compliance, [[US Department of Energy|DOE]] for emergencies, [[North American Electric Reliability Corporation|NERC]] for reliability. The fast rows are EIA-930 and the weekly gas data. Anything carrying unit detail or price arrives a month to a year late. The [[Energy Data and Analytics Field Guide]] covers these datasets in general; this section keeps to what matters for the EPTR mapping and what the 2026-11-01 tests found.

| Source | EPTR counterpart | Coverage and resolution | Lag | Access, test |
|---|---|---|---|---|
| [EIA-930](https://www.eia.gov/electricity/gridmonitor/) | `rt-gen`, `rt-cons`, `load-plan` | 60 US BAs; hourly demand, DA forecast, [[Net Generation\|net generation]], generation by source, interchange; no price | Demand filed within H+1, daily file at 07:00 ET, neighbour flows two days behind | CSV without key, API with free key **[L]** |
| [EIA-860](https://www.eia.gov/electricity/data/eia860/), [860M](https://www.eia.gov/electricity/data/eia860m/) | `pp-list`, `lic-pp-list` | Generators of 1 MW and up; keys are plant code and generator ID | Final 2025 annual data on 2026-09-10; 860M monthly | ZIP without key **[L]** |
| [EIA-923](https://www.eia.gov/electricity/data/eia923/) | `uevm`, fuel consumption | Plant and prime mover, monthly | About M+2; August 2026 data on 2026-10-23 | ZIP without key **[L]** |
| [`NUC_STATUS`](https://www.eia.gov/opendata/bulk/NUC_STATUS.zip) | `eak`, `mms` for nuclear | Every reactor; daily capacity, outage MW, percent; since 2007 | Same morning on weekdays | ZIP without key **[L]** |
| [EIA ICE file](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx) | [[Trading Hub\|Hub price]]; in role, AOF | Seven products, daily [[On-Peak Block\|peak block]]; no Texas | Every two weeks | Excel without key, mind the licence **[L]** |
| [FERC EQR](https://www.law.cornell.edu/cfr/text/18/35.10b) | `bi-long`, `bi-short`, partly `uevm` | Seller, customer, node, quantity, price; [[Electric Reliability Council of Texas\|ERCOT]] excluded | Quarter end plus about 1 month, [[Public Utility Data Liberation Project\|PUDL]] copy about 2 months | FERC hosts 403 or timeout, PUDL open **[L]** |
| [FERC Form 714](https://www.law.cornell.edu/cfr/text/18/141.51) | `uecm`, long-term demand | BA and planning area, hourly, annual filing | June 1 each year | Through PUDL **[L]** |
| [OASIS](https://www.law.cornell.edu/cfr/text/18/37.6) | `line-capacities`, `capacity-demand` | Each transmission provider separately; [[Available Transfer Capability\|ATC]], TTC, reservations | Current; ATC and TTC online for only 20 days | Hosts tried timed out **[L]** |
| [EPA CAMPD](https://campd.epa.gov/) | Plant `rt-gen`, `uevm` in shape | Fuel-burning units, hourly [[Gross Load\|gross load]], emissions | Filed within 30 days of quarter end | Web open, API with free key **[L]** |
| [NRC report](https://www.nrc.gov/documents-reports/document-collections/events-reports-associated-with/power-reactor-status-reports/PowerReactorStatusForLast365Days.txt) | `rt-gen`, `eak` for nuclear | Reactor, percent power, last 365 days | Same morning on weekdays | 200, then 403; do not schedule without a fallback **[L]** |
| [CFTC COT](https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm) | `vep-open-positions`, `ng-vgp-open-positions` | Power and gas futures, by trader class | Tuesday positions, Friday 15:30 ET | No token needed **[L]** |
| [WNGSR](https://ir.eia.gov/ngs/ngs.html) | Close to `ng-tr-stock-amount` | Underground storage, by region, weekly | Friday snapshot, published Thursday 10:30 ET | Open **[L]** |
| [Pipeline EBB](https://www.law.cornell.edu/cfr/text/18/284.13) | `ng-tr-actual-*` | Each [[Interstate Natural Gas Pipeline\|interstate pipeline]] separately, by point | Scheduled quantities immediately, no-notice in three days | Varies by pipeline **[L]** |
| [NERC GADS](https://www.nerc.com/programs/reliability-assessment--performance-analysis/generating-availability-data-system) | Unit-level EAK | Unit performance | Not published | Confidential **[P]** |

**EIA-930** ([[Hourly and Daily Balancing Authority Operations Report]]) is a survey, not a market feed. Under the [form instructions](https://www.eia.gov/survey/form/eia_930/instructions.pdf) a BA files demand within 60 minutes of the hour's end, the previous day's generation and forecast by 07:00 ET, and interchange with neighbours two days behind. It corrects unexpected errors above 10 MWh within 30 days **[P]**. There is no labelled final status. Demand is net generation minus interchange, but the balance does not hold everywhere. In July 2026 the 1% deviation threshold was exceeded in 88.58% of hours for [[PJM Interconnection|PJM]], 99.87% for [[Midcontinent Independent System Operator|MISO]] and 99.60% for [[California Independent System Operator|CISO]], against 0.00% for ERCO ([computed from the PUDL copy](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_eia930__hourly_operations.parquet)) **[L]**. In CISO `Battery Storage` is empty, `Other` swings between −7,795 and +7,566 MW, and demand appears to include charging. That reading is our inference; EIA's explanation could not be read. A forecasting model trained on CISO demand will learn a fake midday error of about 7,500 MW. Bulk-file traps exist too: the `EBA` bulk package carries the heading ["Older Than 7 Days"](https://www.eia.gov/opendata/bulk/manifest.txt), and the six-month CSV advances by completed local days, not by hour **[L]**. The API returns at most 5,000 rows per JSON call, and the official guide asks users to stay under 9,000 requests an hour and 5 a second ([FAQ](https://www.eia.gov/opendata/faqs.php)) **[P]**.

**EIA-923** ([[Power Plant Operations Report]]) is the closest nationwide public counterpart of UEVM, but it is monthly and late. The monthly survey covers about 3,034 plants. The rest enter in the annual final, and EIA estimates them in the meantime ([technical notes](https://www.eia.gov/electricity/monthly/pdf/technotes.pdf)) **[P]**. In March 2025 the monthly vintage was 84.15% of the final total, yet the 3,151 plants present in both barely moved, from 227,329,902 MWh to 227,324,438 MWh **[L]**. The gap is coverage, not revision. The PUDL table has no June 2025 row for Plant 3 (Barry), and whether the gap comes from EIA or PUDL could not be determined. Look for missing plant-months before summing a year **[L]**.

**FERC EQR** ([[Electric Quarterly Report]]) publishes what Turkey does not: the price of bilateral trades. Public utilities, and non-public sellers above 4,000,000 MWh a year, file contract and transaction rows. For [[Independent System Operator|ISO]] sales the rows follow the settlement increment, 5-minute rows included ([Order 917](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm), [[FERC Order 917]]) **[P]**. The [2026q2 file](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/ferceqr/core_ferceqr__transactions/2026q2.parquet) has 151,747,687 rows, against 17,295,315 in 2013q3 **[L]**. A row gives the seller, the customer, often the node, the quantity and the price. In the ENERGY rows of the first 2 million, quantity × price + transmission = total charge held for 100.0% of rows at a tolerance of 1% plus \$0.02 **[L]**. A June 2026 reconciliation for Newark Energy Center, using PUDL copies, shows what the source can do: EQR 192,760.3 MWh, EIA-923 191,588 MWh, CEMS gross 198,598 MWh, an EQR/EIA-923 ratio of 1.0061, and an hourly correlation of 0.9997 between EQR and CEMS **[L]**. That is one plant; how common nodal reporting is was not measured.

The filing calendar has a trap. The [current CFR](https://www.law.cornell.edu/cfr/text/18/35.10b) ([[18 CFR 35.10b]]) shows the new dates, but FERC will not apply the change until the new [[Extensible Business Reporting Language|XBRL-CSV]] system is running. Today's deadline is 30 to 31 days after quarter end; once the system is live it becomes 120 to 123 days **[P]**. PUDL's 2026q2 copy was updated 64 days after quarter end **[L]**. EQR excludes ERCOT by statute, and ERCOT's SMNE file covers only ERCOT, so neither substitutes for the other. PUDL's `core_ferceqr__quarterly_identity` table holds personal names, phone numbers and email addresses; keep it out of any product **[L]**.

**EPA [[Clean Air Markets Program Data|CAMPD]]** is hourly, unit-level and named, but it measures gross output and covers only fuel-burning units ([[Continuous Emissions Monitoring System]]). The rule is filing within 30 days of quarter end ([40 CFR 75.64](https://www.law.cornell.edu/cfr/text/40/75.64)) **[P]**. At the plants tested, the [[Net-to-Gross Ratio|net-to-gross ratio]] ran from 0.93 to 0.974. The PUDL copy's timestamp behaves like hour-beginning while EIA-930 is hour-ending: shifting by one hour raised the correlation in an ERCOT coal comparison from 0.915 to 0.986 **[L]**. EPA and EIA plant codes do not always match. Taking the hourly shape from CEMS and the level from EIA-923 makes sense, but the result is a late approximation, not UEVM.

**Nuclear** is the cleanest exception. `NUC_STATUS` carries 107 generator series and needs no key. For 2026-10-30, the US total was

$$C_{avail} = C - O = 100{,}056.7 - 17{,}542.627 = 82{,}514.073 \text{ MW}, \qquad \frac{O}{C} = 17.53\%$$

where $C$ is reported capacity (MW) and $O$ outage MW. For Oconee 1, $890.0 - 115.7 = 774.3$ MW **[L]**. The file stamped 2026-10-30 08:06 EDT already held that day.

On price, the federal layer is surprisingly thin. The [Wholesale Portal](https://www.eia.gov/electricity/wholesalemarkets/) still loads, but its files froze on 2025-06-24, and the 2026 file name returns 200 with HTML. Check the content type, not the status code **[L]**. The ICE file has no [[ERCOT North Hub|ERCOT North]] row, though the page names it. Its 2026 row counts are [[PJM Western Hub|PJM West]] 192, [[Mid-Columbia|Mid-C]] 189, [[Palo Verde]] 189, [[South Path 15 Trading Hub|SP15]] 187, [[New England Power Pool|Nepool]] 172, [[North Path 15 Trading Hub|NP15]] 90 and Indiana 41 **[L]**. The page publishes ICE data "with permission", so do not assume it is public domain.

**Gas**: the core of transparency is free, the price layer is not. [WNGSR](https://ir.eia.gov/ngs/methodology.html) is a statistical estimate. The 2026-10-29 report put Lower 48 storage at 3,724 Bcf, a weekly change of +80 Bcf **[L]**. The fixed `/ngs/` address redirects to a signed URL on every request, and the signature window opens at publication, 10:30 ET; do not store the signed URL **[L]**. Pipeline EBBs publish point-level data by rule, but [18 CFR 284.13](https://www.law.cornell.edu/cfr/text/18/284.13) leaves each pipeline separate, so replacing [[BOTAŞ]]'s single system takes dozens of scrapers **[P]**. [[Henry Hub]] spot appears weekly at EIA, sourced from LSEG, and EIA stopped carrying [[New York Mercantile Exchange|NYMEX]] futures on 2024-04-05 **[P, L]**. No [[Reference Price|reference price]] published by a market operator, like Turkey's `ng-drp`, was found. CFTC COT ([[Commitments of Traders Report]]) includes power contracts: on 2026-10-27 [[Open Interest|open interest]] in PJM Western Hub RT Peak Mini was 402,808 contracts **[L]**.

**Other analyst needs** missing from the notes were found during verification and answered without a key **[L]**: water data from [USACE CWMS](https://cwms-data.usace.army.mil/cwms-data/offices?format=json), [Reclamation RISE](https://data.usbr.gov/rise/api/) and [USGS](https://waterservices.usgs.gov/nwis/iv/?format=json&sites=14105700&parameterCd=00060&period=PT2H); weather from [NWS](https://api.weather.gov/) and [HRRR](https://noaa-hrrr-bdp-pds.s3.amazonaws.com/index.html); distribution outages from [EAGLE-I](https://eagle-i.doe.gov/) and [ODIN](https://odin.ornl.gov/); the wind fleet from [USWTDB](https://energy.usgs.gov/api/uswtdb/v1/turbines?limit=1); retail tariffs from [OpenEI USURDB](https://apps.openei.org/USURDB/). Access was tested; contents were not read in detail.

Institutional risk belongs in the picture. EIA's FTE count fell from 353 to 246 between 2025 and 2026 (−30.3%), the FY2027 salary line falls 13.5%, and the platform is being moved ([DOE budget](https://www.energy.gov/documents/doe-fy-2027-volume-2-eia)) **[P]**. Our reading, not EIA's: the likely break is not a survey ending but routes and file layouts changing.

## The eptr2 Counterpart Is a Pair: gridstatus and the Hosted Grid Status API

[eptr2](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/README.md) wraps one API: one login, one schema style, 234 keys. [`gridstatus`](https://github.com/gridstatus/gridstatus) wraps 13 separate integrations: open JSON, subscription-key gateways, an Azure B2C token flow, HTTP Basic, ZIP downloads, file browsers and CSV archives. The method counts show the fragmentation: [[Electric Reliability Council of Texas|ERCOT]] 92 plus `ErcotAPI` 35, [[California Independent System Operator|CAISO]] 67, [[PJM Interconnection|PJM]] 66, IESO 43, `ISONEAPI` 41, [[Southwest Power Pool|SPP]] 39, `MISOAPI` 39, [[Midcontinent Independent System Operator|MISO]] 33, NYISO 28, AESO 22, [[ISO New England|ISO-NE]] 15, [[Energy Information Administration|EIA]] 7, for 527 in total **[P]**. The version is 0.37.0; the changelog says 2026-10-22 and the PyPI upload 2026-10-23T03:34 UTC. The code is BSD-3-Clause, with 452 GitHub stars and a push on 2026-11-01 itself **[L]**. The same figures for eptr2 are 36 stars, version 1.4.0 and Apache-2.0 **[L, P]**.

`gridstatus` is the nearest open equivalent, but its [[Pattern Energy|pattern]] differs. It offers one method per dataset instead of one call. [v0.37.0](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md) marked the unified `get_lmp` for removal in six operators and deleted `save_to`. There is no storage layer; latency and limits are the source's own. Normalisation is deliberately shallow, and the [README](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/README.md) presents consistent columns and DST handling as the hosted product's advantage **[P]**. The true twin of eptr2's `call(key, **params)` is `get_dataset(id, start, end)` in [`gridstatusio`](https://github.com/gridstatus/gridstatusio/blob/409698c85c5726239532c350b66a8f868b4c5dde/README.md); the [OpenAPI](https://api.gridstatus.io/openapi.json) lists 40 paths **[L]**. The [publish-time grammar](https://docs.gridstatus.io/developers/concepts/publish-time.md) is the one idea worth copying. With `latest_report`, `latest`, `latest_before:-1 day@10:30:00` and `window:-24 hours` you can ask what value was known at a past moment. eptr2 has no general form of this, only the `kgup-v1` and `kgup` pair.

Four warnings matter directly to Tideseed:

1. The 0.37.0 release on PyPI cannot reach MISO's keyed gateway. The package ships GlobalSign Root R3, `apim.misoenergy.org` moved to Root R46, and `openssl` verification fails with code 19. The fix is only on `main` **[L]**. This matters only from a US or whitelisted IP.
2. The default `error="ignore"` [silently drops a failed day](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/decorators.py) from a date range **[P]**.
3. [`base.py`](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/base.py) sets TLS to `ALL:@SECLEVEL=1` for the whole process for SPP **[P]**.
4. `pjm.py` carries a hard-coded PJM key. It was not used and must not go into a Tideseed product **[P]**.

The hosted API's Free plan allows 250 requests and 500,000 rows a month; Professional allows 50 million rows. No price is published [anywhere](https://www.gridstatus.io/_mkt-assets/PricingPage-DVvwf1Gi.js) **[L]**. PJM all-node DA is 312,432 rows a day, so the Free plan runs out in 1.6 days. The real limit is the [terms dated 2026-04-02](https://www.gridstatus.io/legal/terms_of_use.pdf) **[P]**: §1.2 bars use for a "competing service or product", §4.1 treats the data as [[Grid Status]]'s trade secret, §4.2 requires derivatives to be different enough that they cannot be reverse engineered, and §4.4 requires attribution. On an engineering reading (not legal advice), the API supports internal analysis and sufficiently transformed output. It cannot be the base of a US data product that Tideseed redistributes. The open code is not bound by these terms, but then each operator's own terms apply.

| Feature | eptr2 1.4.0 | `gridstatus` 0.37.0 | Hosted API and `gridstatusio` | Others |
|---|---|---|---|---|
| Single call | `EPTR2.call`, 234 keys | None; 527 separate methods | `get_dataset(id, ...)` | [[Tyba]], Modo REST, EIA v2 |
| Discovery | `list`, `search`, `describe`, machine-readable schema | `list_isos()`, `lmp_config` | `list_datasets`, metadata, OpenAPI | [[Public Utility Data Liberation Project\|PUDL]] Data Dictionary |
| Composite functions | 36 | None | `/block-pricing`, `/reports/daily_peak`, constraint statistics | Vendor dashboards |
| Cost calculators | 54 public functions, with an hourly dated rule table | None | None; an ERCOT [[Four Coincident Peak\|4CP]] Monitor app exists | Commercial only: PowerCore, SettleCore |
| Local archive | None | `save_to` removed | Bulk CSV about 1 TB, [[Snowflake]] | PUDL S3, DuckDB, Zenodo |
| CLI | 12 subcommands | None | None | [[Amazon\|AWS]] CLI for PUDL |
| MCP | 18 tools, 2 resources | None | None | [[Yes Energy]], [[GridTracker]] commercial; thin open wrappers since 2026-08 |
| Agent skills | 7 | None | `llms.txt`, `ai-plugin.json` | PUDL skill, experimental |
| [[As-Of Query\|As-of query]] | No general form | `Publish Time` in datasets | Full grammar | Yes Energy, Tyba |
| 429 handling | None | Backoff per source | Retries on 429 and 5xx | |
| Regulatory parameters | Dated by the hour | None | None | In commercial tools, not verified |

The eptr2 column was counted from the code in [`costs.py`](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/costs.py), [`cli.py`](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/cli.py) and [`mcp/server.py`](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/mcp/server.py) **[P]**. The MCP row corrects the first note. Open repositories now exist: `pipeworx-io/mcp-pjm`, `mcp-miso`, `mcp-spp`, `jalcodev/gridhub-mcp`, `Tume-AI/tume-ai-mcp`, `inframaporg/mcp`, `aeso-mcp` on PyPI and four EIA servers. Most appeared between 2026-08 and 2026-10 with 0 to 3 stars. None was run, and no open, self-hostable project covering the major [[Independent System Operator|ISOs]] with [[Locational Marginal Pricing|LMPs]] was found **[L]**. Grid Status's [`llms.txt`](https://www.gridstatus.io/llms.txt) does not mention "MCP" **[L]**.

Other open projects do a different job. [PUDL](https://docs.catalyst.coop/pudl/en/nightly/data_access.html) is filing data, not market data. It serves [[Annual Electric Generator Report|EIA-860]], 861, 923 and 930, [[Continuous Emissions Monitoring System|EPA CEMS]], [[Federal Energy Regulatory Commission|FERC]] forms and the [[Electric Quarterly Report|EQR]] as Parquet on keyless S3. The code is MIT and the data CC-BY-4.0; it has no LMPs **[P, L]**. Its dated releases are useful for measuring revisions; the [[Power Plant Operations Report|EIA-923]] comparison above came from them. An experimental [PUDL skill](https://raw.githubusercontent.com/catalyst-cooperative/agent-skills/main/skills/pudl/SKILL.md) lives under `catalyst-cooperative/agent-skills` **[P]**. [Open Grid Emissions](https://singularity.energy/open-grid-emissions) produces hourly emissions data. [`pyiso`](https://pypi.org/pypi/pyiso/json) stopped in 2017 and still turns up in old links **[L]**. There is only one maintained multi-ISO open client, and its owner sells the hosted alternative. The BSD licence protects a fork; it does not protect the maintenance work.

## The Paid Layer Sells Five Things the Portals Don't

No vendor publishing a list price was found. The figures below are vendor claims and were not verified **[S]**. The value splits into five layers: sensors nobody else can see, vintage history and project pipelines, forecasts, [[Bid-to-Bill Software|bid-to-bill]] workflow, and reference prices. [[Grid Status]] competes from below in the second layer.

| Vendor | Product | What the portals don't give | Delivery | Price [[Signal Energy\|signal]] |
|---|---|---|---|---|
| [[Yes Energy]] | [DataSignals](https://www.yesenergy.com/products/datasignals), [PowerSignals](https://www.yesenergy.com/products/power-signals) | 175M+ rows a day, 15+ years, vintage series; 90,000+ nodes | API, [[Snowflake]], web | Demo |
| Yes Energy | [Live Power](https://www.yesenergy.com/products/live-power) | 60-second sensor data, 600 GW, 7 [[Independent System Operator\|ISOs]] | Web | Demo |
| Yes Energy | [PowerCore](https://www.yesenergy.com/products/powercore) | Bid-to-bill, settlement validation, disputes | Software | Demo |
| Yes Energy | [Yes Energy AI](https://www.yesenergy.com/solutions/yes-energy-ai) | Secure MCP connection | MCP | Demo |
| [[Hitachi Energy]] | [Market Insights (Velocity Suite)](https://www.hitachienergy.com/products-and-solutions/energy-portfolio-management/market-intelligence-services/velocity-suite) | 30+ years, 3,000+ sources, geographic links | Cloud | No price |
| [[Wood Mackenzie]] | [Lens Power](https://www.woodmac.com/lens/power/) | [[Transmission Congestion\|Congestion]], forecasts, real-time monitoring | Lens, API | Demo |
| [[Argus Media\|Argus]] | [US Electricity](https://www.argusmedia.com/en/solutions/products/argus-us-electricity) | Physical prices at 25+ hubs, forward curves | Report | Trial |
| [[Intercontinental Exchange\|ICE]] | [Electricity futures](https://www.ice.com/products/Futures-Options/Energy/Electricity) | Traded forwards | Exchange data | Not read |
| [[Modo Energy]] | [Plans](https://modoenergy.com/pricing) | Storage revenue benchmarks | Terminal, API | Paid plans, 36 months |
| [[Tyba]] | [API](https://docs.tybaenergy.com/api/) | Project simulation, vintage price forecasts | Python, web | Unpublished |
| [[LevelTen Energy\|LevelTen]] | [PPA Index](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026) | [[Power Purchase Agreement\|PPA]] offer prices | Subscriber report | Subscription |
| [[GridTracker]] | [MCP](https://www.gridtracker.io/mcp), [Interconnection.fyi](https://www.interconnection.fyi/) | Queue and regulatory data | Web, remote MCP | Demo |
| [[Power Settlements]] | [Site](https://www.powersettlements.com/) | Bidding, e-Tagging, SettleCore settlement | Software | Unpublished |

The power products of [[S&P Global]] and [[Enverus]] could not be read, Vendr pages returned 404, and the current owner of the [[Genscape]] assets could not be determined **[L]**. Seen from Turkey the most interesting row is Live Power: what US analysts pay sensor vendors for, EPTR already publishes through KGÜP and plant-level `rt-gen`. See [[Proprietary Sensor Network]].

## Same Data, Seven Names, and US Data EPTR Lacks

The first table gives each operator's name for datasets that do the same job. These names are the US counterparts of eptr2's keys and the starting point of a key dictionary for any client.

| Operator | DA price | RT price | Load | Fuel mix | [[Masked Offer Data\|Masked offers]] | [[Uplift]] by resource |
|---|---|---|---|---|---|---|
| [[PJM Interconnection\|PJM]] | `da_hrl_lmps` | `rt_fivemin_hrl_lmps` | `inst_load` | `gen_by_fuel` | `energy_market_offers`, 4 months | `gen_specific_uplift_credit` |
| [[Midcontinent Independent System Operator\|MISO]] | `_da_expost_lmp.csv` | `GetRealTimeFiveMinExPost`, `_rt_lmp_final.csv` | `/api/RealTimeTotalLoad` | `/api/FuelMix` | `_da_co.zip`, 90 days | `_Total_Uplift_by_Resource.xlsx` |
| [[Electric Reliability Council of Texas\|ERCOT]] | NP4-190-CD | NP6-905-CD, NP6-788-CD | NP6-345-CD | Fuel mix dashboard | NP3-966-ER, named, D+60 | Not confirmed |
| [[Southwest Power Pool\|SPP]] | `DA-LMP-SL` | `RTBM-LMP-SL` | `Actual` in `OP-STLF` | `GenMix2Hour_SPP` | `DA-ENERGY-OFFERS`, 90 days | Resource Uplift report, naming not read |
| [[California Independent System Operator\|CAISO]] **[S]** | `PRC_LMP` | `PRC_INTVL_LMP` | `demand.csv` | `fuelsource.csv` | `PUB_DAM_GRP`, 90 days, not confirmed | Not found |
| NYISO | `damlbmp` | `realtime` | `pal` | `rtfuelmix` | Bid data, 3 months, file not seen | Resource-Specific Uplift Report |
| [[ISO New England\|ISO-NE]] | `WW_DALMP_ISO_YYYYMMDD.csv` | `lmp_5min_*` | `hourlysystemdemand` | `genfuelmix` | `hbdayaheadenergyoffer`, 90 to 123 days | `monthlyassetncpc` |

The second table looks the other way. Where Turkey publishes plan data, the US analyst uses these instead, and they are the main inputs of any US product.

| US data | Example | Seen from Turkey |
|---|---|---|
| [[Locational Marginal Pricing\|LMP]] components | PJM energy, [[Transmission Congestion\|congestion]] and loss columns; MISO LMP, [[Marginal Congestion Component\|MCC]], [[Marginal Loss Component\|MLC]] | In Turkey congestion sits outside the price, in code-1 instructions |
| [[Shadow Price\|Shadow prices]], binding constraints | PJM `rt_marginal_value`, MISO `_rt_bc.xls`, ERCOT NP6-86-CD | Congestion cost is published only as a city total |
| Named FTR results | PJM `Participant`, MISO `MarketParticipant` | The only US market data where `org_id`-style naming survives |
| Virtual trades | SPP `DA-VC`, MISO I and D inside `_bids_cb.zip` | No counterpart |
| Forward prices | PJM `five_min_itsced_lmps`, ERCOT RTD indicative, SPP `MDFC-LMP-SL` | EPTR publishes no price forecast |
| Named offer curves | ERCOT NP3-965-ER, NP3-966-ER, D+60 | GÖP and DGP offers are not published by plant |
| Masked offers with stable IDs | ISO-NE `Masked Asset ID`, MISO `Unit Code` | A three-month merit-order study, not a trading [[Signal Energy\|signal]] |
| Priced bilateral trades | [[Electric Quarterly Report\|FERC EQR]] | Turkey publishes only bilateral volume |
| Curtailment by cause | CAISO daily renewable report **[S]** | No EPTR key |
| Scarcity curves | SPP Scarcity Demand Curve, ERCOT NP4-212-CD | No counterpart |
| Capacity auctions | PJM [[Reliability Pricing Model\|RPM]], MISO [[Planning Resource Auction\|PRA]], ISO-NE [[Forward Capacity Auction\|FCA]], NYISO [[Installed Capacity Rating\|ICAP]] | [[TEİAŞ]] payment lists, outside EPTR |

## Price Matches, Plans Don't: the EPTR-to-US Map

"No counterpart" hides several different situations, so the table uses five statuses:

- **Exists**: a US dataset does the same job. This is the nearest thing to an exact match, though resolution and definitions still differ.
- **Partial**: an approximate match, available only in one region, for one fuel or at aggregate level.
- **Delayed**: the object exists but is released after delivery ([[Electric Reliability Council of Texas|ERCOT]] D+60, for example).
- **Private**: the object exists but sits in participant statements or is confidential (dispatch, imbalance quantities). Private data is never a public equivalent.
- **None**: the market design has no such object (GİP, system direction).

The evidence column uses the [L], [P] and [S] tags. Negative rows rest on the texts that were read; a single file could overturn one.

| EPTR dataset (eptr2 key) | Closest US counterpart | Resolution, lag | Status | Evidence |
|---|---|---|---|---|
| **Day-ahead** | | | | |
| PTF (`mcp`) | DA [[Locational Marginal Pricing\|LMP]]: [[PJM Interconnection\|PJM]] `da_hrl_lmps`, [[Midcontinent Independent System Operator\|MISO]] `_da_expost_lmp.csv`, [[ISO New England\|ISO-NE]] `WW_DALMP_ISO`. For a single zonal price, the [[System Energy Price\|energy component]] | Hourly, nodal; D-1, between NYISO 11:00 and MISO 16:30 EPT | Exists | L [MISO](https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv), [ISO-NE](https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261001.csv); [[California Independent System Operator\|CAISO]] S |
| K.PTF (`interim-mcp`) | No counterpart. MISO ex-ante looks similar but is a separate method. NYISO and ISO-NE have only a notice process | D-1 | None | P [BPM-002](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) |
| GÖP matching (`dam-clearing`) | Zone totals: MISO `_da_ex_rg.xlsx`, ERCOT NP4-192-CD, ISO-NE `hourlydayaheaddemand`, NYISO statewide total. By company: ERCOT NP3-966-ER, [[Electric Quarterly Report\|EQR]] | Hourly, D-1; company level D+60 or quarterly | Exists; Delayed for company level | L, P [MST](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| GÖP volume (`dam-volume`) | No published total; derive price × quantity. [[Monitoring Analytics\|PJM IMM]] report, MISO `_sr_ctsl.pdf` | Monthly or by report | Partial | P |
| Supply-demand (`supply-demand`) | No D-1 curve. Rebuilt from [[Masked Offer Data\|masked offers]]; ERCOT aggregate curve NP3-907-EX | MISO, [[Southwest Power Pool\|SPP]] 90 days; NYISO 3 months; PJM 4 months; ISO-NE 90 to 123 days; ERCOT D+2 | Delayed | L MISO, ISO-NE; P others |
| Bid volumes (`dam-bid`, `dam-offer`, `pi-*`) | MISO `_bids_cb.zip` (type F fixed), SPP `Cleared Fixed Demand Bid`, ISO-NE `Must Take Energy` | Bid level; SPP fixed demand D-1, others delayed | Delayed | L, P |
| Block, flexible (`dam-block-*`, `dam-flexible-*`) | Not in the design: [[Security-Constrained Unit Commitment\|SCUC]] solves commitment from three-part offers. ERCOT Energy Only Offers carry a block indicator | ERCOT D+60 | None | P |
| GÖP difference amount (`dam-diff`) | [[Uplift]]: PJM `gen_specific_uplift_credit`, MISO `_Total_Uplift_by_Resource.xlsx`, ISO-NE `monthlyassetncpc`, SPP Make Whole | Zone and day in 20 days, resource monthly in 90; rule [35.28](https://www.law.cornell.edu/cfr/text/18/35.28) | Exists, and named unlike EPTR | L, P |
| **Intraday** | | | | |
| GİP (`wap`, `idm-*`) | No US operator runs continuous intraday. In role: forward prices (`five_min_itsced_lmps`, `GetExAnteLmp`, CAISO FMM) and the [SEEM](https://southeastenergymarket.com/faq/) 15-minute platform | [[Southeast Energy Exchange Market\|SEEM]] hourly average at D+1 | None | P, negative finding |
| **Balancing** | | | | |
| SMF (`smp`) | RT LMP: PJM `rt_fivemin_hrl_lmps`, MISO `GetRealTimeFiveMinExPost`, ERCOT NP6-905-CD, SPP `RTBM-LMP-SL`, ISO-NE `lmp_5min_*` | 5-minute, nodal; ERCOT settlement 15-minute; within minutes | Exists, but as an LP output, not a position in an offer stack | L MISO, ISO-NE; P others |
| System direction (`smp-dir`) | Not in the design. Near indicators: [[Area Control Error\|ACE]], shadow prices, ISO-NE `Marginal Flag` | MISO ACE 30 seconds | None | P, L |
| Imbalance price (`mcp-smp-imb`) | None. Deviations settle directly at the RT LMP, with no k, l, V or B parameters; the charge is the DA-to-RT difference | Nodal, RT | None | P; ERCOT [§6.6.3.1-6.6.3.3](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), pp. 6-167 to 6-187 |
| YAL, YAT, instructions (`bpm-*`) | Unit dispatch is confidential. ERCOT Base Point, operator commitment reports, MISO `RealTimeRSGCommitments` | ERCOT 5-minute, D+60; reports within 30 days | Private | P, L |
| Imbalance (`imb-qty`, `imb-vol`, `imb-qty-g`) | In participant statements. EQR `5` rows show deviations by seller. No balancing-group (DSG) concept found | 5-minute, quarterly | Private | P, L |
| KÜPST (no key) | No public series. As rules: SPP URD charge, MISO Excessive/Deficient Energy Deployment Charge, CAISO CC 6045 and 6046 | Participant statement | Private | P; CAISO S |
| [[Transmission Congestion\|Congestion cost]] (`congestion-cost`) | PJM `da_marginal_value`, MISO `_da_bc.xls`, SPP Congestion by Constraint, ISO-NE `realtimeconstraints`, ERCOT NP6-86-CD | By constraint and interval; totals in [[Independent Market Monitor\|IMM]] reports | Exists, richer than EPTR | L, P |
| Loss factor İSKK (`iskk`) | The [[Marginal Loss Component\|marginal loss component]] inside the LMP. ERCOT has no component. [[Emissions and Generation Resource Integrated Database\|eGRID]] annual grid gross loss | Nodal, by interval | Exists | L, P; ERCOT S |
| Zero balance (`zero-balance`) | SPP [[Revenue Neutrality Uplift]], MISO `SRW Revenue Neutrality Uplift`, ISO-NE [[Net Commitment Period Compensation\|NCPC]] allocation; no PJM feed found | Report | Partial | P |
| GDDK (`ra-*`) | Price corrections: ERCOT NP4-197-M, CAISO `PRC_CORR_GRP`, MISO packages. Settlement corrections are in private statements | By event | Partial | P; CAISO S |
| **Generation** | | | | |
| KGÜP, unit D-1 (`kgup`, `kgup-v1`, `dpp-bulk`) | Not found. NYISO says "All schedules shall be considered proprietary" | Nothing before delivery | None | P; CAISO S |
| KGÜP, aggregate | NYISO statewide DA schedule total, CAISO `ENE_SLRS` | State, zone; D-1 | Partial | P; CAISO S |
| KGÜP, after the fact | ERCOT `60_cop_all_updates`, NP3-966-ER [[Day-Ahead Market\|DAM]] awards | Resource, hourly; [[Construction and Operations Plan\|COP]] has no MW plan; D+60 | Delayed | P |
| KUDÜP (`kudup`) | ERCOT Base Point, which is an instruction, not a plan | 5-minute, D+60 | Delayed | P |
| EAK, unit (`eak`) | ERCOT [NP1-346-ER](https://www.ercot.com/services/comm/mkt_notices/M-C012723-01), CAISO Curtailed and Non-Operational Generator reports, [[Energy Information Administration\|EIA]] `NUC_STATUS` | Named, MW; D+3, same morning plus D+1, weekday same morning; after the fact only | Partial | P and S; S; L |
| EAK, whole fleet | ERCOT HSL, NP3-965-ER | Resource, 5-minute, D+60 | Delayed | P |
| EAK, aggregate | PJM `day_gen_capacity`, MISO offered ECOMAX, ISO-NE `nextdayoperationalcapacityreport` | System; D-1 or close to it | Exists | Notes, not retested |
| PMS (`mms`) | No within-the-hour counterpart. Named, same day to D+3, in CAISO and ERCOT; aggregate only in PJM, MISO, NYISO, ISO-NE and SPP; daily for nuclear from EIA and [[Nuclear Regulatory Commission\|NRC]] | Event, resource | Partial | P, L; CAISO S |
| Generation by source (`rt-gen`) | PJM `gen_by_fuel`, MISO `/api/FuelMix`, ISO-NE `genfuelmix`, SPP GenMix, [[Hourly and Daily Balancing Authority Operations Report\|EIA-930]] for all BAs | 5-minute to hourly; minutes to D+1 | Exists | L MISO, ISO-NE, EIA; P others |
| Generation by plant (`rt-gen`, `rt-gen-bulk`) | NRC and EIA for nuclear; ERCOT Telemetered Net Output; [[Environmental Protection Agency\|EPA]] [[Clean Air Markets Program Data\|CAMPD]] [[Gross Load\|gross load]] | Reactor daily; resource 5-minute at D+60; unit hourly, quarterly | Partial | L; P |
| UEVM (`uevm`) | ERCOT SMNE; elsewhere [[Power Plant Operations Report\|EIA-923]], EPA CAMPD, and EQR where nodes are reported. SMNE and EQR coverage do not overlap | 15-minute at D+60; monthly M+2; hourly quarterly; transactions quarter plus 1 month | Delayed | P; L EIA, EQR |
| Licensed plants (`lic-pp-list`) | [[Annual Electric Generator Report\|EIA-860]], 860M, PJM [[Reliability Pricing Model\|RPM]] resource list, operator queues | Generator, monthly and annual | Exists | L, P |
| **Consumption and bilateral** | | | | |
| RT consumption (`rt-cons`) | PJM `inst_load`, MISO `/api/RealTimeTotalLoad`, ISO-NE `fiveminutesystemload`, CAISO `demand.csv`, EIA-930 Demand | 5-minute, by area; EIA-930 hourly | Exists | L MISO, ISO-NE, EIA |
| [[Long-Term Load Forecast\|Load forecast]] (`load-plan`) | PJM `load_frcstd_7_day`, ERCOT NP3-565-CD, CAISO `SLD_FCST`, NYISO `isolf`, ISO-NE `reliabilityregionloadforecast` | Several horizons, up to 7 days | Exists, with more horizons than EPTR | L ISO-NE; P; CAISO, NYISO S |
| UEÇM (`uecm`) | PJM `hrl_load_metered`, ISO-NE `whlsecost/hourly`, [[FERC Form 714]], [[Annual Electric Power Industry Report\|EIA-861M]]. No meter-point data | Zone hourly, M+1; annual | Partial | P, L |
| Eligible consumers (`st-uecm`, `su-uecm`) | Not in the [[Independent System Operator\|ISO]]; retail is a state matter. EIA-861 by utility | Annual | None | P |
| Long-term demand | PJM Load Report, ISO-NE CELT, NYISO Gold Book, [[Federal Energy Regulatory Commission\|FERC]] 714, EIA [[Annual Energy Outlook\|AEO]] | Annual | Exists | P |
| Bilateral contracts (`bi-long`, `bi-short`) | Schedules inside the ISO are confidential. [EQR](https://www.law.cornell.edu/cfr/text/18/35.10b) publishes them with seller, customer and price; ERCOT excluded | Transaction; quarter plus 1 month | Exists, richer than EPTR but late | L, P |
| EÜAŞ bilateral (`bi-euas`) | No close counterpart; EQR long-term contract rows | Contract, quarterly | Partial | P |
| **Renewables** | | | | |
| YEKDEM cost (`ren-*`) | No central support pool found | None | None | P, negative finding |
| YEKDEM generation (`ren-rt-gen`) | Whole fleet: MISO `getwindactual`, PJM `wind_gen`, EIA-930 SUN and WND codes | 5-minute to hourly | Exists | L, P |
| RİTM wind forecast (`wind-forecast`) | PJM `hourly_wind_power_forecast`, MISO `getwindforecast`, ERCOT NP4-732-CD, SPP STRF, ISO-NE `wphf` | Hourly and 5-minute; no Q5 to Q95 in the feeds read | Exists | L, P |
| Unlicensed generation (`ren-ul-*`) | NYISO `btmactualforecast`, ISO-NE zonal [[Behind-the-Meter Solar\|BTM solar]]; volume only | Forecast, same day or D+1 | Partial | L ISO-NE; NYISO S |
| **[[Ancillary Service\|Ancillary services]], capacity, transmission** | | | | |
| PFK, primary frequency (`anc-pfk`, `anc-pf-qty`) | No priced primary frequency product found; the closest is [[Synchronized Reserve\|spinning reserve]] | Hourly DA, 5-minute RT | None | P |
| SFK, secondary frequency (`anc-sfk`, `anc-sf-qty`) | [[Frequency Regulation\|Regulation]]: PJM `reg_prices`, MISO `GetAncillaryServicesMcp`, ERCOT NP4-188-CD, SPP `DA-MCP`, ISO-NE `fiveminrcp` | Hourly DA, 5-minute RT | Exists | L, P |
| [[Capacity Mechanism\|Capacity mechanism]] (outside EPTR) | PJM RPM, MISO [[Planning Resource Auction\|PRA]], NYISO [[Installed Capacity Rating\|ICAP]], ISO-NE [[Forward Capacity Market\|FCM]]; ERCOT is energy-only with no auction | \$/MW-day or \$/kW-month; per auction | Exists, by auction | L, P |
| Distribution outages (`planned-outages`) | [EAGLE-I](https://eagle-i.doe.gov/), [ODIN](https://odin.ornl.gov/), [[US Department of Energy\|DOE]]-417 for major events | Access tested, contents not read | Partial | L |
| Line capacity (`line-capacities`, `tcat-*`) | [[Open Access Same-Time Information System\|OASIS]] [[Available Transfer Capability\|ATC]] and TTC, ISO-NE `totaltransfercapability`, PJM `transfer_limits_and_flows` | Hourly; 7 days ahead; OASIS keeps 20 days | Exists | L ISO-NE; P |
| Capacity demand (`capacity-demand`) | No border auction. OASIS reservations; congestion rights through [[Financial Transmission Right\|FTRs]] | By request | Partial | P |
| Nominated capacity (`nominal-capacity`) | PJM `rt_scheduled_interchange`, MISO `GetNsi`, EIA-930 interchange | 5-minute to hourly; faster than EPTR's M+1 | Exists | P, L |
| Participant and UEVÇB lists | EIA-860 plant code and generator ID, PJM `pnode`, ERCOT NP4-160-SG, NYISO `generatorname.csv`. No single register | Reference | Partial | P |
| EIC codes (`eic-*`) | None. BA codes come from the [[Electronic Tag\|e-Tag]] system | Reference | None | P |
| **Futures, gas, certificates, hydro** | | | | |
| VEP ([[Energy Exchange Istanbul\|EPİAŞ]] power futures), [[VİOP Electricity Futures\|VİOP]] (Borsa İstanbul futures) | ISOs run no futures. [[Intercontinental Exchange\|ICE]], [[Nodal Exchange\|Nodal]], [[CME Group\|CME]]; the ISO's forward product is the FTR. [COT](https://publicreporting.cftc.gov/resource/72hh-3qpy.json) gives [[Open Interest\|open interest]]; settlement prices could not be confirmed for free | Weekly | Partial | L |
| GRF ([[Gas Daily\|gas daily]] [[Reference Price\|reference price]]), SGP (spot gas) (`ng-drp`, `ng-spot-prices`) | [[Henry Hub]] spot (source LSEG), EIA's ICE gas subset. No operator reference price | Daily; published weekly and every two weeks | Partial | P |
| Gas balancing, system direction | Nothing national; each pipeline's tariff | By pipeline | None | P |
| VGP, gas futures (`ng-vgp-*`) | [[Commitments of Traders Report\|COT]] open interest; prices are paid | Weekly | Partial | L |
| Gas flow, stock (`ng-tr-*`) | EBB point volumes; WNGSR gives storage, not [[Line Pack\|linepack]] | By point; weekly | Partial | P, L |
| [[Renewable Energy Resource Guarantee Certificate\|YEK-G]], guarantees of origin (`yek-g-*`) | Regional registries: [[PJM Generation Attribute Tracking System\|PJM GATS]], CleanCounts, [[NEPOOL Generation Information System\|NEPOOL GIS]], [[Western Renewable Energy Generation Information System\|WREGIS]], NYGATS, Texas [[Renewable Energy Certificate\|REC]]. No public price found | Registry | Partial | L GATS; others not read |
| Dams (`dams-*`) | [USACE CWMS](https://cwms-data.usace.army.mil/cwms-data/offices?format=json), [RISE](https://data.usbr.gov/rise/api/), USGS, [[Bonneville Power Administration\|BPA]] spill flag. This is water data, not plant MW | Instant to daily | Partial | L |

## Calculations: in the US the Price Is the Dual of an Optimization, in Turkey the Deviation Charge Is a Fixed Formula



An LMP is not an offer. It is a dual variable of a cost minimization: the system cost of serving 1 MW more load at that bus. PTF (Turkey's [[Day-Ahead Market|day-ahead market]] clearing price) is instead a decision variable in the GÖP (day-ahead market) MIQP model. SMF (the system marginal price of balancing) is [[TEİAŞ]]'s reading of an offer stack, and the imbalance price and KÜPST (the [[Uplift Deviation Rate|deviation charge]] for licensed renewables and others) are fixed formulas written on top of those two prices. Everything else follows from this. In the US a deviation settles at the RT LMP with no wedge, and the network constraint sits inside the price. In Turkey a deviation passes through k, l, V, B and KÜPST, and the constraint is booked as instruction cost into the zero-balance account. The US carries its [[Computational Load|computational load]] inside the price; Turkey carries it after the price.

**How to read this chapter.** Each calculation covers seven things: what it produces and who pays, the formula and its terms, the source and effective date, how markets differ, a step-by-step numeric example, where the result is published, and the Turkish equivalent. When one of these is covered under another calculation, the entry points there. Evidence tags are the ones used throughout this guide: **[P]** a primary source that was read, **[L]** a live read-only test, **[S]** a secondary source. In an **illustrative** example the team chose the inputs and only the rule comes from the source. A **live** example uses real data read on 2026-11-01. Unless stated otherwise, prices are \$/MWh, power is MW and money is \$. A dated quantity is converted at the exchange rate of its own date: USDTRY 49.774 for 2026-11-01 (3,633.99 / 73.01), and TEİAŞ's parameter of 46.2878 for June 2026.

**Three general caveats.** [[Electric Reliability Council of Texas|ERCOT]]'s Nodal Protocols returned 403, and [[California Independent System Operator|CAISO]]'s tariff and BPMs gave DNS errors, so no formula for either market should be treated as settled. The exception is the text read on 2026-12-28. For CAISO it is the DA times, the offer caps (F14), the settlement calendar (S25) and the [[Price Correction|price correction]] windows. For ERCOT it is energy prices and imbalance (F7, F9, S1, S6), offer caps (F14), the settlement calendar (S25), the ASDC curve (R2) and the real-time settlement of reserves (R3). In [[Southwest Power Pool|SPP]] the text in force on 2026-12-28 is [v121](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) of 2026-11-03; it replaced v120. The "a" versions, such as [v120a](https://www.spp.org/Documents/78066/Integrated%20Marketplace%20Protocols%20120a.zip), carry changes awaiting [[Federal Energy Regulatory Commission|FERC]] approval, so use them only for pending text. FERC's 2025 and 2026 orders could not be read, so every date in those years comes from operator documents or monitoring reports. The verification tables at the end of the chapter record which formula was compared with primary text and which example was rerun.

### Price: SCUC decides who runs, SCED decides at what price

Five [[Independent System Operator|ISOs]] ([[PJM Interconnection|PJM]], [[Midcontinent Independent System Operator|MISO]], SPP, NYISO, [[ISO New England|ISO-NE]]) solve the same two problems. [[Security-Constrained Unit Commitment|SCUC]] is a mixed-integer program that chooses units. [[Security-Constrained Economic Dispatch|SCED]] is a linear program that fixes those choices, and its dual variables are the prices. In these five markets, whose rule text could be read, the price is computed, not read off an offer stack.

#### F1. SCUC: which units run

**What it produces, who pays.** An on/off decision and an initial dispatch for every unit and hour. No payment comes directly out of SCUC. The decision passes to SCED, and a unit whose market revenue does not cover its offered cost receives make-whole, funded by the market.

**Formula.** The general form, from MISO's published objective function and constraint list:

$$
\min_{u,v,p,r}\ \sum_{t}\sum_{g}\Big[SU_g v_{g,t}+NL_g u_{g,t}+\sum_{s}c_{g,s}\,p_{g,s,t}+\sum_{a}\rho^{a}_{g,t}\,r^{a}_{g,t}\Big]-\sum_{t}\sum_{d}\sum_{s}B_{d,s}\,q_{d,s,t}+\Pi
$$

$$
\sum_{g}\sum_{s}p_{g,s,t}+\text{imports}+\text{virtual supply}=\sum_{d}\text{fixed demand}\,(1+\ell)+\sum_{d}\sum_{s}q_{d,s,t}+\text{exports}+\text{virtual demand}\qquad(\lambda_t)
$$

$$
\sum_{i}S_{i,k}\,(\text{net injection}_{i,t})\le F_k\qquad(\mu_{k,t})
$$

$$
\sum_{s}p_{g,s,t}+\sum_{a\in up}r^{a}_{g,t}\le P^{\max}_{g}u_{g,t},\qquad\sum_{s}p_{g,s,t}-r^{down}_{g,t}\ge P^{\min}_{g}u_{g,t}
$$

$$
v_{g,t}\ge u_{g,t}-u_{g,t-1},\qquad\sum_{\tau=t}^{t+UT_g-1}u_{g,\tau}\ge UT_g\,v_{g,t},\qquad\sum_{g}r^{a}_{g,t}\ge R^{a}_{t}
$$

$t$ is the hour, $g$ the resource, $u_{g,t}\in\{0,1\}$ on/off, $v_{g,t}\in\{0,1\}$ the start flag, $p_{g,s,t}$ the MW cleared on offer segment $s$, $r^{a}_{g,t}$ the MW of reserve product $a$, $SU_g$ the start-up offer (\$/start), $NL_g$ the no-load offer (\$/h), $c_{g,s}$ the energy offer (\$/MWh), $\rho^{a}_{g,t}$ the reserve offer (\$/MWh), $B_{d,s}$ the demand bid value (\$/MWh), $q_{d,s,t}$ the cleared demand MW, $\Pi$ the penalty cost of relaxed constraints, $\ell$ the loss rate, $S_{i,k}$ the shift factor of bus $i$ on constraint $k$, $F_k$ its MW limit, $R^{a}_{t}$ the reserve requirement, and $UT_g$ the minimum run time in hours. Ramp, minimum down time, maximum starts and energy limits are also constraints. The lower-limit row corrects an error in an earlier note: energy minus down reserve cannot fall below $P^{\min}$, which is MISO's text (`ClearedEnergy − ClearedRegRes1 ≥ On*MinLimit − MinLimitViolation`).

**Source.** [MISO BPM-002 r27](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip), effective 2026-09-30, Attachment B §4.1, §4.2.5.1, §7.2.1.2, §7.2.1.4 **[P]**. For PJM's stages, [OA Sch. 1 §2.6(a)](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf), effective 2023-06-01 **[P]**.

**Across markets.** MISO publishes the whole model in Attachments B (day-ahead), C (reliability) and D (real-time). PJM runs three stages: Resource Scheduling and Commitment, a more constrained second stage that also runs the TPS test, and Scheduling Pricing and Dispatch. Virtual bids enter day-ahead clearing in PJM, MISO, SPP, NYISO and ISO-NE **[P]**. ERCOT's and CAISO's clearing models were not read.

**Example (illustrative).** Three hours, 30 MW of reserve each hour, load 260, 420 and 300 MW. G1: 100-300 MW, \$20, no-load \$500/h, start \$3,000, initially on. G2: 60-200 MW, \$35, no-load \$300/h, start \$1,200, off, minimum run 2 hours. G3: 20-100 MW, \$60, no-load \$100/h, start \$200, off. The MILP and a scan of all 512 commitments give the same answer: total cost \$25,600, G1 on all three hours (260, 300, 240 MW), G2 on in hours two and three (120, 60 MW), G3 off. SCED prices are \$20, \$35 and \$20. Hand check: G1 costs $800\times20+3\times500=\$17{,}500$, G2 costs $180\times35+2\times300+1{,}200=\$8{,}100$, total \$25,600. G2 earns $120\times35+60\times20=\$5{,}400$, so it receives **\$2,700 of make-whole**. G1 earns \$20,500 against a cost of \$17,500 and receives none.

**Published data.** No public price file showed unit-level commitment. SPP sends day-ahead RUC results to participants (Protocols §4.3.2.3) **[P]**.

**Turkish equivalent.** None directly: KGÜP (the final daily generation schedule) is the participant's own plan. The closest calculation is GÖP clearing in T1. GÖP maximizes surplus, and the price is a variable in the model. SCUC minimizes offered cost, and the price does not appear in the model at all. GÖP has no network, reserves, minimum run times or start costs; participants embed these in their block orders.

#### F2. SCED: MW and price

**What it produces, who pays.** A MW base point and reserve assignment per resource, and the shadow prices that become LMPs. Load pays this price and generators receive it.

**Formula.** With the binaries fixed, the problem is an LP:

$$
\min_{p,r}\ \sum_{g}\sum_{s}c_{g,s}\,p_{g,s}+\sum_{g}\sum_{a}\rho^{a}_{g}\,r^{a}_{g}-\sum_{a}\sum_{m}V^{a}_{m}\,x^{a}_{m}+\Pi
$$

$V^{a}_{m}$ is the value of step $m$ of the demand curve for reserve product $a$ (\$/MWh), and $x^{a}_{m}$ the MW cleared on that step. In real time the constraints also include ramp from current output. PJM's starting-point rule:

$$
ATM=\min\big(\max(\text{previous dispatch},\ SE-RR^{dn}\times5),\ SE+RR^{up}\times5\big)
$$

$ATM$ is the Achievable Target MW, $SE$ the state estimator output (MW), and $RR$ the [[Ramp Rate|ramp rate]] (MW/min).

**Source.** [PJM M11 Rev. 138](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf), effective 2026-12-01, §2.5.3.1, §2.5.3.3 (ATM, PDF p. 61) **[P]**. BPM-002 r27 Attachment B §6.1 **[P]**.

**Across markets.**

| ISO | RT engine | Look-ahead | Dispatch [[And Pricing\|and pricing]] split |
|---|---|---|---|
| PJM | ASO, IT SCED, RT SCED, LPC | IT SCED is a 2-hour multi-interval run; RT SCED has a single target time | RT SCED dispatches, LPC prices **[P]** |
| MISO | UDS 5-minute targets | Look-Ahead Commitment | SCED, then SCED-Pricing **[P]** |
| SPP | RTBM SCED, 5 minutes | Intra-Day RUC | Dispatch and pricing solutions run independently **[P]** |
| NYISO | RTC, RTD | Each RTD has 5 time points over 50 to 60 minutes; only the first binds | Passes 1 and 2; pass 3 is not used **[P]** |
| ISO-NE | UDS, then the LMP program | | Pricing uses the State Estimator's outcome for the interval **[P]** |
| ERCOT | SCED, co-optimizing energy and AS since 2025-12-05 **[S]** | Not read | SCED dispatches; a separate pricing run only yields the RDPA ([§6.5.7.3.1(2)](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), section from p. 6-78) **[P]** |

The reliability layer differs too. In PJM, offers reopen after day-ahead close until 14:15, then the RAC runs, and intraday runs at 09:00, 14:15 and 18:00 line up with the gas cycle. In MISO, rebids run from 13:30 to 14:30 EPT and the Post-DA RAC runs until 18:00. In SPP the day-ahead RUC starts by 13:45 CPT and the Intra-Day RUC runs at least every four hours. NYISO's RTC evaluates in 15-minute steps **[P]**. Gate closures and result times are in the market-mechanics table of the systems chapters.

**Example.** F1's prices of \$20, \$35 and \$20 are the balance duals of the LP with commitment fixed. The networked example is in F3.

**Published data.** Base points are confidential (the ERCOT 60-day exception is covered in the systems chapters). The system marginal value appears as `sced_system_lambda` in ERCOT (`NP6-322-CD`) and as the [[System Energy Price|energy component]] elsewhere **[P]**.

**Turkish equivalent.** The Art. 109 stack reading in T2. TEİAŞ walks one stack up to NTH (the net instruction quantity) once an hour, while SCED solves an LP every 5 minutes. F21 shows that on a single bus the two give the same number.

#### F3. LMP: from the dual to its components

**What it produces, who pays.** One price per bus and interval. Load pays it on withdrawal, generators receive it on injection, and virtual and bilateral positions settle on price differences. See [[Locational Marginal Pricing]].

**Formula.** The lossless ISO form:

$$
C^{*}(d)=\min_{g}\sum_i c_i g_i\quad\text{subject to}\quad\sum_i g_i=\sum_i d_i\ (\lambda),\quad\sum_i S_{i,k}(g_i-d_i)\le F_k\ (\mu_k\ge0),\quad0\le g_i\le\bar g_i
$$

$$
\mathcal{L}=\sum_i c_ig_i+\lambda\Big(\sum_i d_i-\sum_i g_i\Big)+\sum_k\mu_k\Big(\sum_i S_{i,k}(g_i-d_i)-F_k\Big)+\dots
$$

The envelope theorem gives the price at bus $i$:

$$
LMP_i=\frac{\partial C^{*}}{\partial d_i}=\lambda-\sum_k S_{i,k}\,\mu_k,\qquad MCC_i=-\sum_k S_{i,k}\mu_k
$$

For a [[Marginal Unit|marginal generator]], $c_i=LMP_i$. With $n$ binding constraints, $n+1$ marginal resources are needed, and the duals can be solved by hand from these equations. Moving the reference from a single bus to a weighted set $w$:

$$
S^{(w)}_{i,k}=S^{(r)}_{i,k}-\sum_j w_jS^{(r)}_{j,k},\qquad\lambda^{(w)}=\sum_j w_j\,LMP_j
$$

$c_i$ is in \$/MWh; $g_i$, $d_i$ and $F_k$ in MW; $S_{i,k}$ is dimensionless; $\lambda$ and $\mu_k$ are in \$/MWh. The published three-part identity is $LMP_i=MEC_r+MCC_i+MLC_i$. In NYISO's notation it is $\gamma_i=\lambda_R+\gamma_{Li}+\gamma_{Ci}$, with $\gamma_{Li}=(DF_i-1)\lambda_R$, $DF_i=1-\partial L/\partial P_i$ and $\gamma_{Ci}=-\sum_{k}GF_{ik}\mu_k$.

**Source.** BPM-002 r27 §5.1.1, equations 5-1 to 5-9, PDF pp. 197-202 **[P]**. [NYISO MST](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) §2.18, §17.1.1, effective 2026-09-16 **[P]**. SPP Protocols §4.5.3.1 **[P]**. PJM and ISO-NE state the identity in words ([OA Sch. 1 §2.5(c)](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf), [MR1 III.2.5(a)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf)); PJM's component formula is written in neither M11 nor the OA **[P]**.

**Across markets.** Components cannot be compared across ISOs, because the reference and the sign change.

| ISO | Published identity | Reference | Congestion sign |
|---|---|---|---|
| PJM | `total_lmp = system_energy_price + congestion_price + marginal_loss_price` | Load-weighted [[Reference Point\|reference bus]] that changes with load | Component adds to LMP **[S]** |
| MISO | LMP = MEC + [[Marginal Congestion Component\|MCC]] + MLC | Fixed market-load distributed reference; DA weights are fixed demand bids, RT weights the short-term forecast | Adds **[P, L]** |
| SPP | LMP = MEC + MLC + MCC, MEC by BA area | Distributed load bus | Adds **[P]** |
| NYISO | Tariff: $\gamma_i=\lambda_R+\gamma_{Li}+\gamma_{Ci}$ | Fixed bus: Marcy 345 kV | **Posted congestion has the opposite sign:** LBMP = energy + loss − congestion **[P]**. Tested 2026-12-28 on EIA's copies of NYISO's zone prices: only the reversed sign gives every zone the same energy price, in 9,312 of 9,312 congested day-ahead hours (January 2024 to June 2025) and 37,327 of 37,327 real-time intervals of 2025 ([EIA day-ahead file](https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv)) |
| ISO-NE | LMP = Energy + Congestion + Marginal Loss | One energy value per hour across 1,207 locations **[L]** | Adds **[L]** |
| ERCOT | LMP only; no component fields | Could not be read | Not published **[P]** |
| CAISO | LMP = MCE + MCC + MCL + MGHG | Could not be read | Could not be read **[S]** |

MISO also changes the order of calculation by market. In the day-ahead, LMP is the [[Shadow Price|shadow price]] and $MCC_i=LMP_i-MEC_r-MLC_i$ is the remainder (5-10). In real time, MEC is the shadow price and LMP is the sum (5-11) **[P]**.

**Example (illustrative).** A triangle with equal reactances. At bus 1, unit A offers 500 MW at \$20. At bus 2, unit B offers 300 MW at \$40. Load is 100 MW at bus 2 and 300 MW at bus 3. Line 1-3 is limited to 200 MW. Steps:

1. In an equal-[[Impedance|reactance]] triangle, 2/3 of the MW sent from bus 1 to bus 3 flows on the direct line and 1/3 goes around: $F_{13}=\tfrac23P_1+\tfrac13P_2$.
2. With $F_{13}=200$, $g_A+g_B=400$, $P_1=g_A$ and $P_2=g_B-100$: $\tfrac13g_A+100=200$, so $g_A=300$ and $g_B=100$.
3. Both units are partly loaded and marginal: $20=\lambda-\tfrac23\mu$ and $40=\lambda-\tfrac13\mu$.
4. Subtracting gives $\tfrac13\mu=20$, so $\mu=60$ and $\lambda=60$. **LMPs are \$20, \$40 and \$60.**

Bus 3 pays \$60 although nobody offered above \$40. To serve 1 MW more there, B rises by 2 MW and A falls by 1 MW: $2\times40-20=60$. Changing the reference changes the components, not the LMP:

| Reference | Energy | MCC 1 | MCC 2 | MCC 3 | LMP |
|---|---:|---:|---:|---:|---|
| Bus 3 | 60 | −40 | −20 | 0 | 20, 40, 60 |
| Bus 1 | 20 | 0 | +20 | +40 | 20, 40, 60 |
| Load-weighted (0.25, 0.75) | 55 | −35 | −15 | +5 | 20, 40, 60 |

Live check **[L]**: the ISO-NE day-ahead file for 2026-11-02 has 28,968 rows and 1,207 locations, a single energy value each hour, and a largest $|LMP-E-C-L|$ of 0.0. `.H.INTERNAL_HUB` HE18 is $67.85+0.01+0.62=68.48$. In MISO's day-ahead ex-post file for 2026-11-01, LMP − MCC − MLC gives one value across all 2,628 nodes for HE18: \$60.74. `INDIANA.HUB` HE18 is $60.74+5.72+1.90=68.36$. A parser that finds more than one MEC in an hour has a faulty join.

**Published data.** ISO-NE `WW_DALMP_ISO_YYYYMMDD.csv`, `lmp_rt_final_*` and `lmp_5min_*`, with `Locational Marginal Price`, `Energy Component`, `Congestion Component`, `Marginal Loss Component` **[L]**. MISO `YYYYMMDD_da_expost_lmp.csv`, `_da_exante_lmp.csv` and `_rt_lmp_final.csv`, with `LMP`, `MCC` and `MLC` rows; there is no MEC row **[L]**. PJM `da_hrl_lmps`, `rt_hrl_lmps` and `rt_fivemin_hrl_lmps`, with `total_lmp_da`, `system_energy_price_da`, `congestion_price_da`, `marginal_loss_price_da` **[S]**. SPP `DA-LMP-SL` and `RTBM-LMP-SL`, with `LMP`, `MLC`, `MCC`, `MEC` **[S]**. NYISO `damlbmp` and `realtime` **[S]**. ERCOT `NP6-788-CD`, `NP6-787-CD`, and `NP6-86-CD` for shadow prices **[P]**. CAISO `PRC_LMP` and `PRC_INTVL_LMP`, with `MCE`, `MCC`, `MCL`, `MGHG` **[S]**.

**Turkish equivalent.** PTF is the case $\mu=0$: every bus gets $\lambda$. The KPTF (provisional PTF) zonal check in the DUY (Electricity Market Balancing and Settlement [[Frequency Regulation|Regulation]]) leaves a zonal split on paper, and that is the closest Turkish counterpart to the congestion component. PTF is a primal variable that must satisfy rules g and h; the LMP is a dual that needs no acceptance rule.

#### F4. Marginal losses and the loss surplus

**What it produces, who pays.** The loss component of every LMP, and a surplus. When every MW is priced at the marginal rate, roughly twice the true cost of quadratic losses is collected, and the surplus is refunded. In PJM the refund goes to real-time load and exports; NYISO calls these "residual loss payments" **[P]**. See [[Marginal Loss Component]].

**Formula.** The balance becomes $\sum_ig_i-\sum_id_i-L(g-d)=0$, and the same derivative gives:

$$
LMP_i=\lambda\Big(1-\frac{\partial L}{\partial P_i}\Big)-\sum_kS_{i,k}\mu_k=\lambda\,DF_i-\sum_kS_{i,k}\mu_k
$$

$$
L=\sum_kr_kf_k^2,\quad f_k=\sum_iS_{i,k}P_i,\quad LF_i=\sum_k2r_kf_kS_{i,k},\quad\sum_iLF_iP_i=2L
$$

If no constraint binds, the surplus is $\sum_iLMP_i(d_i-g_i)=\lambda L$. In MISO's form, against a distributed reference:

$$
MLC_i=-MLSF_i\times MEC_r,\qquad MLSF_i=\frac{\partial\,Loss}{\partial P_i}
$$

$LF_i$ is the marginal loss factor and $DF_i=1-LF_i$ the delivery factor; both are dimensionless. $r_k$ is in MW/MW², $f_k$ and $P_i$ in MW.

**Source.** BPM-002 r27 §5.1.1.1, equations 5-5 and 5-6 **[P]**. NYISO MST §17.1.1, §17.2.1.2 **[P]**. SPP §4.5.3.1.1 **[P]**. PJM's refund: [M28 Rev. 105](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) §9.4, effective 2026-12-01 **[P]**. The factor-of-2 result was checked by algebra and by an exact nonlinear solve, for quadratic losses with no binding constraint. PJM's loss sensitivity formula was not found.

**Across markets.** PJM, MISO, SPP, NYISO and ISO-NE publish a loss component. NYISO references losses to Marcy, the others to distributed load. ERCOT's LMP reports have no loss field **[P]**; the phrase "ERCOT ignores losses" comes from a [[Grid Status]] guide **[S]**.

**Example (illustrative).** The F3 network with $r=5\times10^{-5}$ MW/MW² on every line. With no binding constraint, A produces 404.438 MW, line flows are 168.146, 236.292 and 68.146 MW, and losses are 4.4375 MW. $DF_1=0.97637$ and $DF_2=0.99319$. A is marginal, so $\lambda=20/0.97637=20.484$ at bus 3 and $20.484\times0.99319=20.344$ at bus 2. The load-weighted MEC is $0.25\times20.344+0.75\times20.484=20.449$. MLCs are −0.4491, −0.1047 and +0.0349, and MISO's equation 5-5 gives the same numbers. Load pays \$8,179.65, the generator receives \$8,088.75, and the surplus of \$90.90 equals $\lambda L=20.484\times4.4375$. $\sum LF_iP_i=8.875=2L$. With line 1-3 limited to 200 MW, $g=(296.999;\ 106.002)$, losses are 3.0009 MW, $\lambda=60.036$, $\mu=58.253$, and LMPs are 20, 40 and 60.036.

**Published data.** In the F3 files: `Marginal Loss Component`, `MLC`, `marginal_loss_price_da`, `Marginal Cost Losses`, `MCL`.

**Turkish equivalent.** İSKK (`iskk`, the transmission loss coefficient). Turkey treats losses as a quantity adjustment in settlement, with one coefficient for everyone in an hour and no locational [[Signal Energy|signal]]. The İSKK equation was not worked, and that gap is also recorded in the baseline note.

#### F5. Congestion surplus

**What it produces, who pays.** When a constraint binds, load pays more than generators receive. The difference funds FTRs (H4 and H5). See [[Financial Transmission Right]].

**Formula.**

$$
\text{Surplus}=\sum_iLMP_i(d_i-g_i)=\sum_k\mu_kF_k
$$

**Source.** It follows from complementary slackness, and was checked by algebra for a lossless dispatch at its limits. [Monitoring Analytics 2025 SOM Section 11](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec11.pdf) says the same thing, "load pays more for energy than generation is paid", and adds that "CLMPs are just an artificial deconstruction of LMP based on a selected reference bus" **[S]**.

**Across markets.** The identity is the same everywhere. How it is distributed depends on FTR rules (H4 and H5).

**Example (illustrative).** F3: load pays $100\times40+300\times60=\$22{,}000$, generators receive $300\times20+100\times40=\$10{,}000$, and the surplus of \$12,000 equals $\mu F=60\times200$.

**Published data.** Prices are in the F3 files; shadow prices in `da_marginal_value`, MISO `_da_bc.xls` and ERCOT `NP6-86-CD`. Position data is confidential.

**Turkish equivalent.** None. In Turkey congestion is a cost, not a surplus, and it is booked to the zero-balance account (F20).

#### F6. Hub price

**What it produces, who pays.** A liquid trading point. Bilateral contracts, futures and virtual bids reference it. A physical unit is not paid at the hub unless it chooses to settle there. See [[Trading Hub]].

**Formula.**

$$
LMP_{Hub}=\sum_{i=1}^{I}W_i\,LMP_i,\qquad\sum_iW_i=1,\qquad MCC_{Hub}=\sum_iW_iMCC_i,\qquad MLC_{Hub}=\sum_iW_iMLC_i
$$

$W_i$ is the dimensionless weight of node $i$; the MEC does not change.

**Source.** BPM-002 r27 §5.1.2, equation 5-12 **[P]**. MR1 III.2.8(b), effective 2026-11-01 **[P]**. [PJM LMP Hub Definitions](https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-hub-definitions.xlsx), updated 2026-09-16 **[L]**.

**Across markets.** In MISO most hubs have fixed weights, and the ARR hubs use load-zone style weights. ISO-NE's hub is an arithmetic mean. SPP sets the weights when a hub is created (§4.3.1). PJM has 12 hubs, with weights in the `bus_pnode_factor` field of `agg_definitions`; `AEP GEN HUB`, for example, has 25 buses. NYISO's tariff has no hub, and settlement runs through 11 internal zones. ERCOT gives a `settlementPointType` field, but its weights could not be read. CAISO has hubs such as `TH_SP15_GEN-APND` **[S]**.

**Example (illustrative).** Four nodes with MEC \$30. MLCs 0.40, −0.25, 0.10, −0.60. MCCs 5.00, 2.00, −1.50, −3.00. LMPs 35.40, 31.75, 28.60, 26.40. With weights 0.40, 0.30, 0.20, 0.10 the hub is $14.16+9.525+5.72+2.64=\$32.045$ (MCC 2.00, MLC 0.045). With equal weights it is \$30.5375.

**Published data.** ISO-NE `.H.INTERNAL_HUB`; MISO rows with `Type = Hub` (`INDIANA.HUB`, `MINN.HUB`, `TEXAS.HUB`) **[L]**; ERCOT `NP6-905-CD` **[P]**.

**Turkish equivalent.** Not needed. PTF is a nationwide hub price, so Turkey has no [[Basis Risk|basis risk]] between delivery points. In the US a hub does the same job for a region, but it stays a contract reference: a physical unit is paid the LMP at its own node.

#### F7. Load zone and load-weighted aggregates

**What it produces, who pays.** The price paid by retail suppliers and non-nodal load.

**Formula.**

$$
LMP_{Zone,j}=\sum_{i=1}^{I}W_iLMP_i,\qquad W_i=\frac{D_i}{\sum_iD_i}
$$

$D_i$ is the load at bus $i$ (MW). NYISO writes it by component: $\gamma_{Z_j}=\lambda_R+\gamma_{L,Z_j}+\gamma_{C,Z_j}$.

**Source.** BPM-002 r27 §5.1.3, equation 5-13 **[P]**. NYISO MST §17.1.5 **[P]**; the tariff text prints the congestion term as $\gamma_{Li}$, which we read as a typesetting error. M28 Rev. 105 §3 **[P]**.

**Across markets.** In MISO the weights are fixed for the whole day and come from the 24-hour State Estimator average seven days before the operating day, so the zone price does not reflect that day's load shape. PJM has Residual Metered Load aggregates, and DA factors default to the final RT factors. NYISO weights by load within the zone. ERCOT's Load Zone formula is in [Nodal Protocols Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), 6.6.1.2, p. 6-142 (text of 2026-12-01, read 2026-12-28) **[P]**; the formula text is not reproduced here.

**Example (illustrative).** F6's nodes with loads of 120, 300, 60 and 20 MW give weights of 0.24, 0.60, 0.12 and 0.04. The zone is $8.496+19.05+3.432+1.056=\$32.034$, with MLC −0.066 and MCC 2.10. In NYISO the same value appears as −2.10 in the `Marginal Cost Congestion` column, and LBMP = 30 − 0.066 + 2.10.

**Published data.** MISO `Type = Loadzone`; ISO-NE `.Z.MAINE`, `.Z.NEMASSBOST` **[L]**. In the 2026-11-02 DA, HE18, ISO-NE's eight zones ranged from \$65.62 (Maine) to \$69.09 (NEMA-Boston) **[L]**.

**Turkish equivalent.** PTF is not weighted by location. The closest idea is the profile coefficient (`multiple-factor`) and the portfolio average. The profile coefficient calculation was not worked.

#### F8. Hourly RT price from 5-minute prices

**What it produces, who pays.** In PJM and MISO the hourly RT price is what load actually pays; for generators it is only a reference. MISO settles load on `RT_LMP_EN`. PJM spreads load's hourly MWh flat across the 12 intervals, so load pays the same average.

**Formula.**

$$
LMP^{RT}_{hour}=\frac{\sum_{y}\tau_y\,LMP_y}{\sum_{y}\tau_y}
$$

$\tau_y$ is the length of interval $y$ in minutes. With 12 clean intervals this is the simple mean. In MISO a missing interval's weight moves to the last or next successful interval; when one interval inside the hour is missing, its two neighbours split the weight, so without 12:25 the 12:20 and 12:30 intervals count 7.5 minutes each.

**Source.** BPM-002 r27 §9.1.5.1, PDF p. 321 **[P]**. [MS-OP-029 r61](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip), effective 2026-11-11, PDF pp. 190, 193 **[P]**. M28 Rev. 105 §1A.1, PDF p. 18 **[P]**. MR1 III.2.5(b) **[P]**.

**Across markets.** PJM, MISO, SPP, NYISO and ISO-NE settle generators by interval. Load in PJM and MISO effectively settles on the hourly average. SPP and NYISO settle load by interval, and ISO-NE does so for Load Assets with 5-minute meters. ERCOT uses 15 minutes **[S]**.

**Example (live).** ISO-NE hub, HE18 on 2026-10-15, twelve prices: 74.84, 64.17, 62.56, 64.44, 90.14, 96.24, 96.24, 95.40, 101.92, 104.73, 99.57, 83.78. The mean is \$86.1692, and the published final hourly price is \$86.17. Across 1,207 locations the mean gap is \$0.004, and 99.9% are within one cent **[L]**. Within the hour, prices run from \$62.56 to \$104.73; the hourly number hides that range.

**Published data.** ISO-NE `lmp_5min_YYYYMMDD_HH-HH.csv` and `lmp_rt_final_YYYYMMDD.csv` **[L]**; PJM `rt_fivemin_hrl_lmps`, `rt_hrl_lmps` **[S]**; MISO `YYYYMMDD_rt_lmp_final.csv` **[S]**.

**Turkish equivalent.** There is no sub-hourly SMF series today. From 2027-01-01 at the earliest, the DGP (balancing power market) moves to 15 minutes, and the imbalance formula takes $SMF_N=\max(SMF_ç)$ and $SMF_P=\min(SMF_ç)$ over the sub-periods. That is the opposite choice: US load settles on the average, while Turkey will settle each side on its worst sub-period.

#### F9. ERCOT RT price: what has been verified

**What it produces, who pays.** A 15-minute Settlement Point Price for resource nodes, load zones and hubs. Schedules and trades settle at it. Metered generation gets a meter price weighted by base point (S6), and metered load in a Load Zone pays RTSPPEW, a version weighted by energy (§6.6.3.2, p. 6-182). See [[Settlement Point]].

**Formula.** The equation in force since RTC is in [Nodal Protocols, Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx) §6.6.1.1 (edition of 2026-12-01, p. 6-139; read 2026-12-28) **[P]**. For a resource node:

$$
RTSPP=\max\Big[-251,\ \sum_yRNWF_y\,(RTLMP_y+RTRDPA_y)\Big]
$$

The pre-RTC form is confirmed only by [a search summary of a 2018 ERCOT document](https://www.ercot.com/files/docs/2018/11/28/911NPRR-01_Improved_Calculation_of_Real-Time_LMPs_at_Logical_Resource_Nodes_for_On-Line_Combined_Cycle_Generation_Resources_112818.doc) **[S]**:

$$
RTSPP_{\text{pre-RTC}}=\max\Big[-251,\ \sum_yRNWF_y\,RTLMP_y+RTORPA+RTORDPA\Big],\qquad RNWF_y=\frac{TLMP_y}{\sum_yTLMP_y}
$$

$TLMP_y$ is the length of SCED interval $y$ in seconds, $RTORPA$ the ORDC adder and $RTORDPA$ the reliability deployment adder, both in \$/MWh and time-weighted. $RTRDPA_y$ is the energy RDPA after RTC. The bus weights inside a hub or a Load Zone were not read. Other verified points: the ORDC adder ended and ASDCs replaced it **[S]**; RDPA remains and is split by product, and ERCOT's `RT15MinPriceAdders` message carries `RTRDPA`, `RTRDPRU`, `RTRDPRD`, `RTRDPRRS`, `RTRDPECRS` and `RTRDPNS` but no ORDC field **[P]**. The AS RDPA is the MCPC difference between an actual and a counterfactual run **[S]**. The sign is in the protocol: the pricing-run price minus the dispatch price, when positive (6.5.7.3.1(2)(o) and (p), read 2026-12-28) **[P]**.

**Source.** [ERCOT API spec](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json), [EWS message](https://developer.ercot.com/applications/ews/Market%20Information%20Messages/RT%2015-Minute%20Price%20Adders/) **[P]**. [Potomac 2025 ERCOT SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf), PDF pp. 27, 30, 165, 168 **[S]**.

**Across markets.** The other ISOs settle at 5 minutes under [[FERC Order No. 825|Order 825]]. ERCOT answers to the [[Public Utility Commission of Texas|PUCT]], and ERCOT does not appear in the text of Order 825 **[P]**.

**Example (structure only, illustrative).** Three SCED intervals of 298, 302 and 300 seconds, LMPs of 28.40, 31.10 and 190.00, and adders of 12.50 and 3.00 in the third interval. The weighted LMP is 83.1727, the adders 4.1667 and 1.00, total \$88.34. If the scarcity value moves into the LMP, the third LMP becomes 202.50, RDPA stays at 1.00, and the total is still \$88.34. The example shows one thing: with the same value, moving the adder into the LMP does not change the 15-minute price. A tool that joins pre- and post-RTC series double counts the ORDC; a tool that drops all adders misses the RDPA.

**Published data.** `NP6-905-CD` (`settlementPointPrice`), `NP6-788-CD` (`LMP`, `SCEDTimestamp`), `NP6-787-CD`, `NP6-322-CD`, `NP6-86-CD`, `NP4-190-CD`, and `NP6-970-CD` for RTD indicative prices **[P]**.

**Turkish equivalent.** The old ORDC adder is the closest US relative of the Turkish imbalance wedge: both add an administrative amount to the market price. The trigger differs: the adder looks at reserves, while k and l look at the system direction.

#### F10. Fast-start pricing and the composite offer

**What it produces, who pays.** An LMP used in settlement that can exceed the marginal cost of the dispatch run. Load pays more for energy and less in uplift, and inframarginal generators earn more. See [[Fast-Start Pricing]].

**Formula.** In the [[Pricing Run|pricing run]], an eligible fast-start unit's commitment is relaxed to $0\le u\le1$, and its offer becomes:

$$
c^{comp}_{g,s}=c_{g,s}+\frac{SU_g}{P^{\max}_g\,MRT_g}+\frac{NL_g}{P^{\max}_g}\quad(\text{PJM, ISO-NE}),\qquad c^{comp}_{g,s}=c_{g,s}+\frac{SU_g}{P^{\max}_g\,MRT_g}+\frac{NL_g}{P^{\max}_g\,MRT_g}\quad(\text{SPP})
$$

$SU_g$ in \$, $NL_g$ in \$/h, $P^{\max}_g$ in MW, $MRT_g$ in hours. With $MRT=1$ the two forms are equal. The start term applies only for the minimum run time.

**Source.** [OA Sch. 1 §2.2, §2.2A](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf), effective 2021-09-01 and 2022-05-01 **[P]**. M11 Rev. 138 §2.1, §2.7.1, PDF pp. 69-70 **[P]**. MR1 III.2.4, PDF p. 105 **[P]**. SPP Protocols 121 §3.1.1, PDF pp. 42-45 **[P]**.

**Across markets.**

| ISO | Eligibility | Cost | Does an offline unit set price? |
|---|---|---|---|
| PJM | Notification plus start ≤ 1 hour, and minimum run or minimum down time ≤ 1 hour | Composite, MRT rounded up to 1/12 hour | No |
| MISO | Start, synchronize and inject within 10 minutes; minimum run ≤ 1 hour; no fuel limit | $On\times(SU/N+NL)$ in the objective, $On$ continuous | Yes, if the requirement is not met or GSF ≥ 6% |
| NYISO | Responds within 30 minutes, minimum run ≤ 1 hour | Adjusted Dispatch Cost: minimum average offer cost | Yes, in the second pass |
| ISO-NE | Rapid Response Pricing Asset | Composite, MRT floor of 15 minutes, capped at \$2,000 | Not stated in III.2.4 |
| SPP | FSR committed by SPP | Composite, MRT rounded to the interval | Not in the text read |
| ERCOT, CAISO | Could not be read | | |

NYISO's monitor recommends removing offline fast-start pricing and writes that this would raise the 2025 average LBMP on Long Island by up to \$3.7/MWh **[S]**.

**Example (illustrative).** Load 220 MW. A: online, \$30, 0-200 MW. F: fast start, \$50, EcoMin 50, EcoMax 100 MW, no-load \$500/h, start \$1,000, minimum run 1 hour. Dispatch: F cannot go below 50 MW and A alone is not enough, so F runs at 50 MW and A at 170 MW. A is the only unit that can move, so **LMP = \$30**. Pricing: the composite is $50+\frac{1{,}000}{100\times1}+\frac{500}{100}=\$65$. EcoMin is relaxed, A goes to 200 MW and F to 20 MW, and **LMP = \$65**. Dispatch does not change, only the price does. With an MRT of 15 minutes in ISO-NE, the same unit would give $50+1{,}000/(100\times0.25)+5=\$95$. A separate example: SU \$100, NL \$50/h, $P^{\max}$ 10 MW, offer \$15 and MRT 0.5 hour give **\$40** in PJM and ISO-NE and **\$45** in SPP.

**Published data.** The settled LMP is the pricing run's value and sits in the F3 fields. In SPP's text the dispatch price is the DLMP. MISO publishes both (F11).

**Turkish equivalent.** The GÖP block order and the Fark Tutarı (difference amount). GÖP does the reverse: cost is embedded in the block price, a block may be accepted paradoxically, and the shortfall is charged to the other side. Turkey keeps the price low and makes a side payment; fast-start pricing raises the price and trims uplift.

#### F11. ELMP, ex-ante and ex-post

**What it produces, who pays.** In MISO, two prices for every node and interval. Ex-ante comes from the SCED that dispatches, ex-post from SCED-Pricing. **Settlement uses ex-post.** See [[Extended Locational Marginal Pricing]] and [[Non-Convexity]].

**Formula.** A simplified SCED-Pricing and the convex hull price:

$$
\min\sum_r\sum_sc_{r,s}p_{r,s}+\sum_{r\in FSR}On_r\Big(\frac{SU_r}{N_r}+NL_r\Big)+\dots\quad\text{subject to}\quad0\le On_r\le1,\quad On_rMin_r\le p_r\le On_rMax_r
$$

$$
\lambda^{CH}=\arg\max_{\lambda}\Big\{\lambda D+\sum_g\min_{(u,p)\in X_g}\big[C_g(u,p)-\lambda p\big]\Big\}
$$

$N_r$ is the minimum run time rounded up (hours), $X_g$ the unit's true non-convex feasible set, $C_g$ its cost, and $D$ the load (MW). The difference between the optimal cost and this maximum is the duality gap.

**Source.** BPM-002 r27 §4.3, §5, §5.1, Attachment B §7, §7.1.2, §7.2.1.1, §7.2.1.4 **[P]**. MS-OP-029 r61 **[P]**.

**Across markets.** MISO publishes both ex-ante and ex-post. PJM computes the price in LPC from estimated conditions and the last approved SCED solution. NYISO computes ex ante. ISO-NE bases the price on the State Estimator's outcome for the interval. In SPP the dispatch solution gives the DLMP and the pricing solution the LMP. In ERCOT the counterfactual run behind RDPA is the closest thing to a pricing run **[P, S]**.

**Example.** F10: the LP gives $On=0.2$, $p_F=20$ and a price of \$65. A grid search over the Lagrangian dual finds the same \$65 and a dual value of \$7,300. The true cost is \$9,100, so the **duality gap is \$1,800**. Live **[L]**: MISO day-ahead for 2026-11-01, 2,628 nodes × 24 hours. Ex-post and ex-ante differ in 63.4% of rows, by a mean of \$0.045 across all rows and a maximum of \$2.53. Averaged over the differing rows only, the gap is \$0.071 ($0.045/0.634$). `INDIANA.HUB` HE18 was \$68.27 ex-ante and \$68.36 ex-post.

**Published data.** `YYYYMMDD_da_exante_lmp.csv`, `YYYYMMDD_da_expost_lmp.csv` **[L]**.

**Turkish equivalent.** K.PTF (the provisional PTF) and PTF look similar, but the mechanism differs. K.PTF becomes PTF at the end of the objection window and changes only for an operator error. MISO's two prices come from two separate optimizations on purpose.

#### F12. Lost opportunity cost

**What it produces, who pays.** A credit to a resource that dispatch holds below the point the pricing LMP would justify, so that it keeps following instructions. In PJM it is part of the Operating Reserve credit and is recovered through [[Operating Reserve]] charges. See [[Lost Opportunity Cost]].

**Formula.** PJM's Dispatch Differential LOC, for every 5-minute interval:

$$
LOC=\max\big(R^{price}-R^{disp},\ 0\big)
$$

$$
R^{price}=Q^{exp}\,LMP-\int_0^{Q^{exp}}\text{offer},\qquad R^{disp}=\max\big(Q^{disp}LMP,\ Q^{meter}LMP\big)-\min\Big(\int_0^{Q^{disp}}\text{offer},\ \int_0^{Q^{meter}}\text{offer}\Big)
$$

$Q^{exp}$ is the Desired MW at the LMP, $Q^{disp}$ the SCED set point, and $Q^{meter}$ the 5-minute metered MW. Amounts are per interval.

**Source.** M28 Rev. 105 §5.2.9, PDF pp. 64-65 **[P]**.

**Across markets.** PJM's reserve versions are separate: Synchronized Reserve LOC. NYISO has DAMAP and BPCG (S10, S12), MISO has RSG and RT_PV_MWP, and SPP has make-whole.

**Example.** F10, LMP \$65. A wants 200 MW, and dispatch holds it at 170 MW. $R^{price}=200\times65-200\times30=\$7{,}000$ and $R^{disp}=170\times65-170\times30=\$5{,}950$, so **LOC = \$1,050** as an hourly equivalent, or \$87.50 per interval. F's make-whole is $4{,}000-3{,}250=\$750$. The total of \$1,800 equals the duality gap.

| Price | Load pays | F make-whole | A LOC | Total uplift |
|---|---:|---:|---:|---:|
| \$30, dispatch | \$6,600 | \$2,500 | \$0 | \$2,500 |
| \$65, pricing | \$14,300 | \$750 | \$1,050 | \$1,800 |

Uplift fell by \$700, and load's energy bill rose by \$7,700. Fast-start pricing moves much more money than it saves in uplift. That total uplift equals the duality gap is seen in this one example; it is not a proof.

**Published data.** The credit is a settlement line item. The aggregate is in the monitor's report; unit amounts are confidential.

**Turkish equivalent.** There is no LOC. A unit given a down instruction has already sold at PTF, and in an energy surplus it pays $\min(\text{offer},SMF)$, otherwise its own offer (T2), so it keeps the spread itself. The closest rule is the ÜFB of a GÖP block (the side payment for a paradoxically accepted block), which covers a loss, not a forgone profit.

#### F13. Co-optimizing energy and reserves; scarcity pricing

**What it produces, who pays.** A reserve price and an LMP that mirror each other. If one MW of energy costs one MW of reserve, the LMP rises by the reserve's value. Load pays this through energy, and reserve sellers receive the MCP. See [[Co-Optimization]] and [[Scarcity Pricing]].

**Formula.** For a unit at its capacity limit carrying both, with capacity dual $\pi$:

$$
\lambda-c=\pi,\qquad MCP-\rho=\pi\quad\Longrightarrow\quad MCP=\rho+(\lambda-c)
$$

In scarcity the MCP equals the demand curve step $V$, and for the unit moving from reserve to energy, $\lambda=c+V-\rho$. $c$ is the energy offer, $\rho$ the reserve offer and $V$ the curve value, all in \$/MWh.

**Source.** OA Sch. 1 §2.5(a) **[P]**. M11 Rev. 138 §2.9, §4.3.3 **[P]**. [Order 825](https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf) and [18 CFR 35.28(g)(1)(iv)(A)](https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28) require shortage pricing "for any interval in which a shortage of energy or operating reserves is indicated during the pricing of resources for that interval" **[P]**. The trigger is the pricing run, not metered reality. That is why in PJM only 102 of the 2,330 RT SCED intervals that showed a shortage produced shortage pricing.

**Across markets.** The full demand-curve mathematics is in R1 to R8. PJM's steps are \$850 and \$300, and the energy component ceiling is \$3,700. MISO's VOLL is \$10,000. ISO-NE's RCPFs are \$250, \$1,000, \$250, \$1,500 and \$50. ERCOT has used a sloped ASDC since 2025-12-05 **[S]**; System Lambda and reserve prices stop at VOLL, \$5,000 ([Nodal Protocols §6.5.7.3(14)(d)](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx)) **[P]**. See also [[Operating Reserve Demand Curve]].

**Example (illustrative).** A: \$20, 100 MW, at most 30 MW of reserve. B: \$50, 100 MW, at most 20 MW of reserve. Reserve demand is 25 MW at \$850 and 10 MW more at \$300.

| Load | gA | gB | sA | sB | Reserve | LMP | MCP | Reading |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 150 | 85 | 65 | 15 | 20 | 35 | 50 | 30 | B marginal; reserve comes from A's \$50 − \$20 margin, offer \$0 |
| 170 | 90 | 80 | 10 | 20 | 30 | 320 | 300 | The \$300 step is short; $20+300$ |
| 178 | 98 | 80 | 2 | 20 | 22 | 870 | 850 | The \$850 step is short; $20+850$ |

A small \$20 unit sets an \$870 price while nobody offers above \$50. PJM's ceiling is $2{,}000+2\times850=3{,}700$.

**Published data.** The LMP carries scarcity in every field. Reserve prices: ERCOT `MCPC` in `/np4-188-cd/dam_clear_price_for_cap` **[P]**; the others are in section R.

**Turkish equivalent.** PFK and SFK (primary and secondary frequency control) are separate auctions (R12). There is no in-optimization opportunity-cost link between reserves and PTF, and no scarcity adder. In a tight hour PTF stops at 4,500 TL/MWh and bids are curtailed pro rata. The closest Turkish scarcity signal is the 1.05 multiplier in the imbalance price's ceiling case.

#### F14. Offer cap and floor

**What it produces, who pays.** The offer value that can enter the price. A unit above the cap may still run; the difference is recovered through make-whole and paid by the market. See [[FERC Order 831]] and [[Offer Capping]].

**Formula.**

$$
c^{LMP}_g=\min\Big(c_g,\ \max\big(1{,}000,\ \min(\hat c_g,\ 2{,}000)\big)\Big)
$$

$c_g$ is the submitted incremental offer and $\hat c_g$ the verified cost-based offer (\$/MWh). Without a verified cost, the internal cap is \$1,000.

**Source.** [Order 831, 81 FR 87770](https://www.govinfo.gov/content/pkg/FR-2016-12-05/pdf/2016-28320.pdf) **[P]**. M11 Rev. 138 §2.7.4, §2.9, PDF pp. 71, 75 **[P]**.

**Across markets.**

| ISO | Offer cap and LMP cap | Offer floor |
|---|---|---|
| PJM | \$1,000, \$2,000 if verified; energy component ceiling of \$3,700 in scarcity **[P]** | No numeric value found in M11 or the OA |
| MISO | \$1,000 soft, \$2,000 hard; offers up to \$9,999.99 accepted **[P]** | −\$500 **[P]** |
| NYISO | \$1,000, \$2,000 if verified **[P]** | −\$1,000 **[P]** |
| ISO-NE | \$1,000, \$2,000 if verified **[P]** | [−\$150](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_1/sect_i.pdf); the External Transaction Floor is the same, −\$1,000 for Coordinated External Transactions **[P]** |
| SPP | In force (v121, 2026-11-03, §8.2.2.3(12), §8.2.5): \$1,000 Safety-Net; a verified offer is **capped** at \$2,000 and the excess goes to make-whole. "Not capped for dispatch" in v120a is pending text **[P]** | −\$500 **[P]** |
| ERCOT | \$5,000 day-ahead, \$2,000 real-time; the day-ahead cap and VOLL fall to \$2,000 if PNM exceeds 3 × CONE ([Nodal Protocols §4.4.11, pp. 4-78 and 4-79](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx); [16 TAC §25.509](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509)). System Lambda stops at VOLL, but congestion can lift one bus above it ([§6.5.7.3(14)(d)](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx)) **[P]** | −\$250 ([§4.4.9.3.1(2), p. 4-48](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx)); the real-time settlement point price is floored too, at −\$251 ([§6.6.1.1, p. 6-139](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx)) **[P]** |
| CAISO | \$1,000 soft, \$2,000 hard ([tariff Appendix A, PDF pp. 206 and 102](https://www.caiso.com/documents/appendix-a-master-definition-supplement-as-of-may-29-2026.pdf)) **[P]** | −\$150 ([Section 39, PDF p. 5](https://www.caiso.com/documents/section-39-market-power-mitigation-procedures-as-of-may-1-2026.pdf)) **[P]** |

**Example (illustrative).**

| Offer | Verified cost | Offer entering the price |
|---:|---:|---:|
| 850 | None | 850 |
| 1,500 | None | 1,000 |
| 1,500 | 1,350 | 1,350 |
| 1,800 | 1,900 | 1,800 |
| 2,400 | 2,400 | 2,000 |

In the last row, for 100 MW over one hour, $100\times(2{,}400-2{,}000)=\$40{,}000$ is recovered outside the LMP.

**Published data.** Offers appear in delayed, masked files; the cap's effect shows in the price.

**Turkish equivalent.** 4,500 TL/MWh in GÖP (\$90.41 at the 2026-11-01 rate), $4{,}500\times(1+\min(k,l))=4{,}635$ in GİP (the intraday market), and a floor of 0. Under the rule the cap derives from a peaking unit's fixed cost, and it falls by 20% if GÖP touches the cap for 20 hours in a month, but a transitional article of the [Usul ve Esaslar](https://www.epias.com.tr/wp-content/uploads/2023/07/Gun-Oncesi-Piyasasinda-ve-Dengeleme-Guc-Piyasasinda-Asgari-ve-Azami-Fiyat-Limitlerinin-Belirlenmesine-Iliskin-Usul-ve-Esaslar.docx) (procedures and principles) suspends that rule **[P]**. In practice it is an administrative number: 2,700 (2023-07-04), 3,000 (2024-07-01), 3,400 (2025-04-05), 4,500 (2026-04-04) **[L]**. The difference from the US cap is that there is no route above it with a verified cost.

#### F15. Cost-based offer

**What it produces, who pays.** A reference for what a unit's offer would be under competition. PJM uses it as the post-mitigation offer; the others use it as a reference level.

**Formula.** PJM, with a quadratic heat input curve:

$$
IC(MW)=(2a\,MW+b)\times PF\times(TFRC+VOM),\qquad\text{Cost offer}=IC+\min(0.10\,IC,\ 100)
$$

If $IC\le2{,}000$ the total cannot exceed 2,000; if $IC>2{,}000$ the offer is $IC$. $a$ is in [[Million British Thermal Units|MMBtu]]/MW²h, $b$ in MMBtu/MWh, $PF$ is the performance factor, $TFRC$ the total fuel-related cost (\$/MMBtu), and $VOM$ variable operation and maintenance (\$/MMBtu in the M15 example).

**Source.** [OA Sch. 1 §6.4.2(a)(ii)](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf), effective 2026-05-26 **[P]**. [M15 Rev. 50](https://www.pjm.com/-/media/DotCom/documents/manuals/m15.pdf), effective 2026-12-01, Attachment B.2 **[P]**, read 2026-12-28.

**Across markets.** MISO uses a five-method Reference Level (BPM-009 r25 §6.9), NYISO a reference level with opportunity cost (MST §23.3.1), SPP a participant-submitted Mitigated Energy Offer Curve, and ERCOT a mitigated offer cap **[S]**.

**Example.** In M15's units: $IC(50)=(2\times0.00156391\times50+9.6894)\times14.433=\$142.10$, where $PF(TFRC+VOM)=14.433$ was back-solved from the manual's table. The cost of the next MW block is $(27{,}381-11{,}476)/110=\$144.59$. Ceiling: \$30 → \$33.00; \$142.10 → \$156.31; \$1,000 → \$1,100; \$1,500 → \$1,600; \$1,950 → \$2,000; \$2,300 → \$2,300.

**Published data.** Not published. The Fuel Cost Policy and the cost offer are confidential.

**Turkish equivalent.** The SMB and DMB parameters of the [[Capacity Mechanism|capacity mechanism]] (K20). These are regulatory parameters for capacity payments and do not limit a unit's offer. Turkey has no unit-specific cost offer.

#### F16. Three pivotal supplier test

**What it produces, who pays.** A pass or fail for each supplier and binding constraint. A failing supplier's units dispatched for the constraint drop to their cost offer. No payment comes out of the test, but the price at that location falls for everyone. See [[Three Pivotal Supplier Test]].

**Formula.** Suppliers are ranked by effective supply, and the top two are in every test:

$$
RSI3_j=\frac{\sum_{i=1}^{n}S_i-\sum_{i=1}^{2}S_i-S_j}{D},\qquad RSI3_j\le1.0\Rightarrow\text{fail}
$$

The relevant market is supply above the $|dfax|$ threshold that meets:

$$
\text{effective cost}\le1.5\times\text{cost-based clearing price},\qquad\text{Effective Cost}=\left|\frac{\text{Energy Price}+\text{Loss Price}+\text{Congestion Price}-\text{Incremental Cost}}{dfax}\right|
$$

$S_i$ is [[Effective Megawatt|effective MW]], $D$ the MW needed to relieve the constraint, $n$ the number of suppliers, and $dfax$ the unit's distribution factor on the constraint.

**Source.** OA Sch. 1 §6.4.1(e)-(f), effective 2026-05-26, PDF p. 452 **[P]**. M11 Rev. 138 §3.4, PDF pp. 96-97, and §2.17, PDF p. 81 **[P]**. M11 writes the equation for Regulation; applying it to energy is our reading. M11 gives the Effective Cost equation as one that "can be approximated".

**Across markets.** The energy TPS runs in the second day-ahead stage and in IT SCED; the Regulation TPS runs in ASO. MISO uses a pivotal test only to define an area: an NCA requires a constraint binding more than 500 hours a year and at least one [[Pivotal Supplier|pivotal supplier]]. ISO-NE combines a structural and a behavioural test (F17).

**Example (illustrative).** System energy price \$30; 60 effective MW needed. Units (owner, MW, cost, dfax): A 200, \$70, 0.30; A 100, \$90, 0.30; B 150, \$75, 0.30; C 100, \$60, 0.30; D 80, \$66, 0.25; E 60, \$69, 0.25; F 40, \$60, 0.25; G 100, \$80, 0.02. G drops out because its dfax is below 3%. Effective cost order: C \$100, F \$120, A \$133.33, D \$144, B \$150, E \$156, A \$200. Cumulative supply reaches 30, 40 and 100 MW, so clearing is \$133.33 and the cutoff \$200. Effective supply by owner: A 90, B 45, C 30, D 20, E 15, F 10, total 210 MW.

| $j$ | Calculation | RSI3 | Result |
|---|---|---:|---|
| C | $(210-90-45-30)/60$ | 0.750 | Fail |
| D | $(210-90-45-20)/60$ | 0.917 | Fail |
| E | $(210-90-45-15)/60$ | 1.000 | Fail, the test is "≤" |
| F | $(210-90-45-10)/60$ | 1.083 | Pass |

A, B, C, D and E are capped; F is not. Price effect: the F3 network with line 1-3 limited to 200 MW and line 2-3 to 150 MW, load of 100 MW at bus 2 and 380 MW at bus 3, and a 150 MW unit C at bus 3 with a cost of \$55. With C offering \$300, output is 250, 200 and 30 MW, LMPs are 20, 40 and 300, and load pays \$118,000. Capped at \$60.50 (cost plus 10%), dispatch does not change, bus 3 becomes \$60.50, and the bill falls to \$26,990.

**Published data.** PJM shows the result to the participant in Markets Gateway. Monitor summary: in 2025, the marginal unit had local market power in 16.0% of RT marginal unit intervals ([SOM Section 3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf)) **[S]**.

**Turkish equivalent.** There is no structural test. Under a single price, a local pivotal position shows up not as a price but as a tag-1 (constraint) instruction. The market manipulation regulation (2026-06-01) works after the event.

#### F17. Conduct and impact tests

**What it produces, who pays.** If both tests fail, the offer is replaced by a reference level or default offer. No payment arises; the mitigated offer sets the price. See [[Conduct and Impact Test]] and [[Market Power Mitigation]].

**Formula.** MISO Broad Constrained Area and Narrow Constrained Area:

$$
\text{Conduct: }c_g>R_g+\min(3.00\,R_g,\ 100)\ \text{ and }\ c_g\ge25;\qquad\text{Impact: }LMP^{as}-LMP^{mit}>\min(2.00\,LMP^{mit},\ 100)
$$

$$
T^{NCA}=\frac{\text{Net Annual Fixed Cost}}{\text{Constrained Hours}},\qquad\text{Constrained Hours}\le2{,}000
$$

ISO-NE:

$$
\text{General, pivotal suppliers and RT only: }c>R+\min(3R,100),\ c\ge25;\quad\Delta LMP>\min(2\,LMP,100)
$$

$$
\text{Constrained area: }c>R+\min(0.5R,25);\quad\Delta LMP>\min(0.5\,LMP,25)
$$

$R_g$ is the reference level (\$/MWh), Net Annual Fixed Cost the fixed cost of a new [[Peaking Power Plant|peaker]] net of market and capacity revenue (\$/MW-year), and Constrained Hours the prior 12 months. In ISO-NE a resource is in a constrained area in real time if it sits on the import-constrained side of a binding constraint, and in the day-ahead if its node's LMP exceeds the hub by more than \$25. The base of the percentage impact line is assumed to be the mitigated price; III.A.5.3 and III.A.5.4 were not read.

**Source.** [BPM-009 r25](https://cdn.misoenergy.org/BPM-009%20Market%20Monitoring%20and%20Mitigation49600.zip), effective 2026-07-09, §6.4, §7.1, §7.2, §8.1, PDF pp. 34-35, 47, 50 **[P]**. [ISO-NE Appendix A](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_a.pdf) III.A.5.2.1, III.A.5.2.2, III.A.5.5.1, III.A.5.5.2, effective 2026-10-22, ER26-3176-000 **[P]**. NYISO MST §23.3.1.2.1.1, §23.3.2.1.1 **[P]**. SPP §8.2.2.3, §8.2.2.7, §8.2.2.9 **[P]**.

**Across markets.** NYISO's general threshold is the same as MISO's. In SPP, for a resource through the local market power gate, conduct is 25% above the Mitigated Offer (17.5% in a Frequently Constrained Area) and impact is \$25; v120a's "percentage or \$5" text is pending. PJM has no conduct test. ISO-NE, with its pivotal gate, is a hybrid between the two families. SPP is not the tightest: ISO-NE's constrained-area conduct line is tighter above $R=\$100$, and its impact line is tighter below an LMP of \$50. ERCOT works in two steps: first a pass with only competitive constraints, then offers are limited to the greater of the first-pass price and the mitigated offer cap **[S]**.

**Example (illustrative).** F16's pocket, reference \$55. BPM-009's own example: the conduct line is \$128 for a reference of \$32 and \$135 for \$35.

| Rule | Offer | Conduct line | Impact | Impact line | Result | Bus 3 LMP |
|---|---:|---:|---:|---:|---|---:|
| MISO broad | \$300 | \$155 | \$245 | \$100 | Mitigated to \$55 | \$55.00 |
| MISO broad | \$150 | \$155 | \$95 | \$100 | Stands | \$150.00 |
| SPP, not [[Forward Capacity Auction\|FCA]] | \$300 | \$68.75 | \$245 | \$25 | Mitigated | \$55.00 |
| SPP, FCA | \$300 | \$64.625 | \$245 | \$25 | Mitigated | \$55.00 |
| ISO-NE general | \$150 | \$155 | \$95 | \$100 | Stands | \$150.00 |
| ISO-NE constrained | \$150 | \$80 | \$95 | \$25 | Mitigated to \$55 | \$55.00 |
| PJM, failed TPS | \$300 | None | None | None | Cost + 10% | \$60.50 |

At \$55 dispatch changes too: B drops out, A goes to 350 MW and C to 130 MW, and load pays \$24,650. At \$150 load pays \$61,000. MISO NCA example: a net fixed cost of \$75,000/MW-year gives a threshold of \$50 at 1,500 hours and \$37.50 at the 2,000-hour limit.

**Published data.** Mitigation is confidential by unit. In ERCOT's shadow price record, `CCTStatus` shows the constraint's competitiveness test **[P]**.

**Turkish equivalent.** [Decision 14910](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf): for non-hydro plants, the gap between the highest and lowest offer in one direction may not exceed 50% of the lowest up offer or the highest down offer, that is $\max YALTF-\min YALTF\le0.5\min YALTF$ **[P]**. It measures an offer against the same plant's other offers, not against cost; there is no impact test, and it does not apply to GÖP.

#### F18. Negative LMP

**What it produces, who pays.** A price below zero. A generator injecting at that point pays the market, and load withdrawing there is paid. See [[Negative Pricing]].

**Formula.** No new formula is needed. The same identity has three routes:

$$
(1)\ LMP_i=c_m<0\qquad(2)\ \sum_kS_{i,k}\mu_k>\lambda\qquad(3)\ \mu_k=\text{[[Transmission Constraint Penalty Factor|penalty factor]]}
$$

In an equal-reactance triangle with one binding constraint, $LMP_1=2LMP_2-LMP_3$.

**Source.** Floors are in F14. Penalty factors: PJM M11 Rev. 138 §2.17, PDF p. 81: DA dispatch \$30,000, DA pricing \$2,000, RT both runs \$2,000 **[P]**. NYISO MST §17.1.4: a six-step curve of \$200, \$350, \$600, \$1,500, \$2,500 and \$4,000, and a two-step \$100, \$250 curve for Identified Facilities **[P]**. In an ISO-NE Minimum Generation Emergency, prices are set to the Energy Offer Floor (MR1 III.2.5(c)) **[P]**. Potomac: in ERCOT, 35% of RT capacity in 2025 was offered at \$0 or below, because of the [[Production Tax Credit|PTC]] **[S]**.

**Across markets.** A floor binds offers, not the LMP.

**Example (illustrative).** Route 1: load 1,100 MW, inflexible nuclear 900 MW, wind at −\$25 and gas at +\$25. Wind runs 200 MW, the LMP is −\$25, and nuclear receives −\$22,500. With a hypothetical \$30 credit, wind nets +\$5. Route 2: W at bus 1 at \$5, B at bus 2 at \$15, C at bus 3 at \$40, load of 400 MW at bus 3, line 1-3 limited to 100 MW. B rises to 300 MW and C to 100 MW. From $15=40-\tfrac13\mu$, $\mu=75$, and bus 1 is $40-\tfrac23\times75=$ **−\$10**. Every offer is positive. Route 3: with $\mu=\$2{,}000$, a shift factor of 0.40 and an MEC of \$30, the LMP is $30-800=$ **−\$770**, below every floor. Live **[L]**: MISO's day-ahead for 2026-11-01 had 193 negative node-hours, the lowest −\$22.09; ISO-NE's day-ahead for 2026-11-02 had none.

**Published data.** The same price fields. Negative values carry no flag, and a loader should not treat them as errors.

**Turkish equivalent.** PTF and SMF cannot go below 0. The positive-imbalance price can turn negative through the formula: if $\min(NPTF,SMF_P)<V$, the long side pays $B(1+l)$. On 2026-11-01 at 09:00, with PTF 1,995 and SMF 0, it was −106 TL/MWh **[L]**. The difference: however deep the surplus, the charge is a fixed 106 TL, and GÖP never pays consumers.

#### F19. Time index and the 25-hour day

**What it produces, who pays.** The UTC instant of every price. A wrong index silently shifts the price by an hour and breaks all of settlement.

**Formula.** MISO, date $d$, [[Hour-Ending Convention|hour ending]] $h$, every day of the year:

$$
t^{UTC}_{start}=d+(h-1)\text{ h}+5\text{ h},\qquad t^{UTC}_{end}=t^{UTC}_{start}+1\text{ h}
$$

ISO-NE's hour labels are local Eastern time, and the [[Repeated Hour|repeated hour]] is `02X`. Resolve the label with the DST fold, not with `int(hour)`.

**Source.** Live files **[L]**. BPM-002 r27 PDF p. 37: gate times are in EPT, file hours in EST **[P]**. Field names from [gridstatus](https://github.com/gridstatus/gridstatus) **[S]**.

**Across markets.** ISO-NE: 25 hours on the DST-end day, `02X`. MISO: EST all year, 24 hours. PJM `datetime_beginning_utc`, SPP `GMTIntervalEnd` in the price files, which marks the end of the interval, CAISO `INTERVALSTARTTIME_GMT`, NYISO a `Time Zone` column, ERCOT `DSTFlag` in NP4-190-CD and NP6-905-CD and `repeatHourFlag` in NP6-788-CD ([API spec](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json)).

**Example (live).** MISO HE18 on 2026-07-15 runs 17:00-18:00 EST, which is 18:00-19:00 EDT: in summer, MISO's HE18 is PJM's and ISO-NE's HE19. ISO-NE `.H.INTERNAL_HUB` on 2026-11-01: HE01 \$40.33, HE02 \$37.10, HE02X \$39.49, HE03 \$39.33. That day's file has 30,175 rows, which is the right count, not a duplicate **[L]**.

**Published data.** The fields above and the identifier table in the systems chapters.

**Turkish equivalent.** PTF and SMF run on one fixed offset, and dashboard timestamps carry `+03:00` **[L]**. DUY Art. 60(5) keeps the 23- and 25-hour rules on paper.

#### T1. PTF: GÖP clearing

**What it produces, who pays.** A single hourly price under [[Energy Exchange Istanbul|EPİAŞ]] DUY Art. 58 to 60. A single provisional price (KPTF) is computed ignoring zonal limits; if the flow fits, it becomes NPTF (the final PTF).

**Formula.** The model is a mixed-integer quadratic program (MIQP). The text states the objective in words; the notation below is ours:

$$
\max_{x,y,z,p}\ \sum_t\sum_{o}\text{Surplus}_{o,t}(x_{o,t})+\sum_by_b\,\text{Surplus}_b+\sum_f\sum_tz_{f,t}\,\text{Surplus}_{f,t}
$$

Constraints: (a) supply equals demand in every period, (b) hourly orders clear on the line at $p_t$, (c, d) blocks are all-or-nothing, with linking rules, (e, f) flexible orders are all-or-nothing with at most one start, and (g) a block whose price is in the money must be accepted:

$$
P_b\le\frac{\sum_t\delta_{bt}\,p_t\,Q_{bt}}{\sum_t\delta_{bt}\,Q_{bt}}\ \Rightarrow\ y_b=1,
$$

mirrored for buy blocks, and (h) the same for flexible orders. Curtailment Ratio $=(Demand(P_{\max})-Supply(P_{\max}))/Demand(P_{\max})$. $x$ is hourly acceptance, $y_b$ block acceptance, $z$ the flexible start, $p_t$ the price, $P_b$ the block price (TL/MWh), $Q_{bt}$ the block quantity, and $\delta_{bt}$ the hour indicator.

**Source.** [EPİAŞ PTF method](https://www.epias.com.tr/wp-content/uploads/2025/03/Gun-Oncesi-Elektrik-Piyasasi-PTF-Belirleme-Yontemi.pdf), revised 2025-02-20 **[P]**. [DUY](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.12985.pdf) Art. 58-60 **[P]**.

**Example (illustrative).** $S(p)=10{,}000+4p$, $D_1=26{,}000-p$, $D_2=27{,}000-p$. A sell block of 1,000 MWh in each of two hours at 3,150 TL. A flexible sell order of 500 MWh at 3,050 TL.

| Block | Flexible | PTF 1 | PTF 2 | Block-weighted PTF | Surplus (TL) | Rules g, h |
|---|---|---:|---:|---:|---:|---|
| No | None | 3,200 | 3,400 | 3,300 | 163,750,000 | Both fail |
| No | S1 | 3,100 | 3,400 | 3,250 | 163,800,000 | g fails |
| No | S2 | 3,200 | 3,300 | 3,250 | 163,900,000 | g fails |
| Yes | None | 3,000 | 3,200 | 3,100 | 163,850,000 | h fails |
| Yes | S1 | 2,900 | 3,200 | 3,050 | 163,800,000 | Pass |
| **Yes** | **S2** | **3,000** | **3,100** | **3,050** | **163,900,000** | **Selected** |

For S1: $10{,}000+4p+1{,}000=26{,}000-p$, so $p=3{,}000$. The block is accepted paradoxically: $1{,}000(3{,}000-3{,}150)+1{,}000(3{,}100-3{,}150)=-200{,}000$ TL. "No block, flexible in S2" ties on surplus, but rule g forbids it because 3,150 < 3,250. The 200,000 TL becomes the Fark Tutarı (S17).

**Published data.** `mcp`, `interim-mcp`, `supply-demand`, `dam-block-*`, `dam-flexible-*`, `dam-diff`.

**US equivalent.** F1, F2 and F3. The US design needs no acceptance rule for the price, but non-convexity comes back as uplift.

#### T2. SMF and instruction payment

**What it produces, who pays.** TEİAŞ produces SMF and the system direction within 4 hours after each period ends. Instruction payments depend on this price.

**Formula.** Art. 101 and 109, in an energy deficit:

$$
NTH=\Big|\sum YALM-\sum YATM\Big|,\qquad SMF=\min\Big\{p:\ \sum_{o:\,p_o\le p}q_o\ge NTH\Big\}
$$

In a surplus the stack is read from the highest down offer, and the lowest price that covers NTH is taken; in balance, $SMF=NPTF$. Instructions tagged 0, 1 and 2 all enter NTH, so a constraint instruction moves SMF. Payment under Art. 103 and 106:

$$
YALF=\begin{cases}\max(YALTF,\ SMF)&\text{energy deficit}\\YALTF&\text{balanced or surplus}\end{cases}\qquad YATF=\begin{cases}\min(YATTF,\ SMF)&\text{energy surplus}\\YATTF&\text{balanced or deficit}\end{cases}
$$

$YALM$ and $YATM$ are the up and down instruction quantities (MWh), and $YALTF$ and $YATTF$ the offer prices (TL/MWh). This payment rule does not distinguish tags, so the common statement that "tag-1 instructions are paid as bid" is wrong. An offer does not need to be instructed to set SMF (Art. 109(2)); since 2026-10-19, uninstructed cold or hot reserve offers under Art. 72(3) are excluded. For an undelivered instruction a second price, YGSMF, is computed (Art. 102/A, 105/A). Emergency instructions settle at the period's highest up or lowest down price, or failing that at the previous month's average offer (Art. 75(2)).

**Source.** DUY Art. 68, 70, 75, 78, 101, 103, 106, 109 and [RG 33405](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-2.pdf) **[P]**.

**Example (illustrative).** Final PTF 3,000. Up stack: A 3,100 × 100, B 3,200 × 150, C 3,350 × 200, D 3,600 × 300. Accepted: A 100, B 150, C 100, and D 50 for a constraint; down: Z 120 at 2,900. $\sum YALM=400$, $\sum YATM=120$, a deficit, so NTH = 280. The stack reaches 100, 250 and 450: NTH falls inside C, so **SMF = 3,350**. With tag 0 alone, NTH would be 230 and SMF 3,200. A, B and C receive 3,350, D receives its own 3,600, and Z pays its own 2,900. When the direction flips: with SMF 2,500 in a surplus, a down offer of 2,900 pays 2,500 and a down offer of 2,400 pays 2,400; in a surplus, an up offer of 3,100 receives 3,100.

**Published data.** `smp`, `smp-dir`, `bpm-up`, `bpm-down`. Live 2026-11-01: at 09:00 SMF 0 and PTF 1,995; at 15:00 SMF 3,634 and PTF 3,191 **[L]**.

**US equivalent.** F2 and F3. The US pays one price at a node in real time; Turkey mixes SMF and the unit's own offer.

#### T3. AOF: the GİP weighted average

**What it produces, who pays.** A volume-weighted price for each GİP contract. Nobody pays at this price; it is published as a reference.

**Formula.** $AOF_c=\sum_ip_iq_i/\sum_iq_i$. $p_i$ is the trade price (the price of the order that entered the book first, Art. 66/F), and $q_i$ is in lots (0.1 MWh).

**Source.** [Decision 14968, row 16](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf) **[P]**.

**Example (illustrative).** 100 lots at 3,000, 300 lots at 3,100, 100 lots at 2,950: $(300{,}000+930{,}000+295{,}000)/500=3{,}050$, volume 50 MWh. eptr2's TAD (the volume-weighted mean absolute deviation from AOF) is 60 **[L]**.

**Published data.** `wap`, `idm-log`.

**US equivalent.** None. No continuous intraday market was found.

#### F20. Same network, two designs: single zone with redispatch, and LMP

**What it produces, who pays.** Money flows side by side. On the PTF side all energy sells at one price and redispatch is socialized. On the LMP side the price is nodal and the [[Congestion Revenue|congestion surplus]] goes to rights holders.

**Formula.** Volume and cost of clearing an overload $\Delta F$ by shifting $x$ MW from $a$ to $b$:

$$
x=\frac{\Delta F}{S_{a,k}-S_{b,k}},\qquad\text{Constraint cost}=x\,(O^{up}_b-O^{dn}_a)
$$

$O^{up}$ is the up offer and $O^{dn}$ the down offer (price per MWh).

**Source.** F3, F5, T1, T2 and the Turkish `congestion-cost` definition (the total cost of tag-1 instructions) **[P]**.

**Across markets.** GÖP maximizes surplus; US day-ahead minimizes cost. GÖP is an MIQP; the US uses a MILP and an LP. The price is a decision variable in one and a dual in the other. GÖP has no network; the US has a full network with contingencies. In GÖP participants commit units; in the US the ISO does. Losses sit in İSKK rather than in the price; in the US they are a marginal component. Reserves are a separate auction in Turkey and co-optimized in the US.

**Example (illustrative).** The F3 network, with offers in \$ for comparison. Single zone: A clears all 400 MW at \$20. Line 1-3 flow is $\tfrac23\times400+\tfrac13\times(-100)=233.33$, an overload of 33.33 MW. Moving one MW from bus 1 to bus 2 cuts the overload by $\tfrac23-\tfrac13$, so $x=100$ MW. B is bought up 100 MW at \$40 and A bought back 100 MW at \$20, a constraint cost of \$2,000. Net up minus down is 0, so the system is balanced and SMF = PTF = 20.

| Item | Single zone + redispatch | LMP |
|---|---:|---:|
| A revenue | \$6,000 | \$6,000 |
| B revenue | \$4,000 | \$4,000 |
| Load energy bill | \$8,000 | \$22,000 |
| Socialized constraint cost | \$2,000 | \$0 |
| Rent to rights holders | \$0 | \$12,000 |
| Production cost | \$10,000 | \$10,000 |

Production cost is the same; money flows are not. If the rights return to load, load's net bill under LMP is also \$10,000. If A's down offer is below PTF, A keeps a margin that LMP would not give it.

**Published data.** `mcp`, `congestion-cost`, `bpm-up`, `bpm-down`, `zero-balance`; against them, the F3 files.

**Turkish equivalent.** This calculation is the comparison itself. In Turkey the locational signal stays inside KGÜP, instructions and the city-level `congestion-cost`.

#### F21. The SMF stack and the RT dual

**What it produces, who pays.** SMF prices the net balancing need; the RT LMP pays every MW the same nodal price.

**Formula.** On a single bus, the SMF of T2 is the dual of this LP:

$$
\min_{0\le x_o\le q_o}\ \sum_op_ox_o\quad\text{subject to}\quad\sum_ox_o=NTH\quad(\lambda)
$$

**Source.** Art. 109 **[P]**, OA Sch. 1 §2.5, BPM-002 §5.1.1.4 **[P]**.

**Across markets.**

| | SMF | US RT LMP |
|---|---|---|
| Computed | After delivery, within 4 hours | Every 5 minutes |
| Method | Stack reading at NTH | LP dual |
| Does setting price need an instruction? | No | Must be in the optimization and marginal |
| Period | Hour; DGP 15 minutes in 2027 at the earliest | 5 minutes |
| Payment | SMF or own offer, by direction | One price at the node |
| Constraint actions | Enter NTH, no separate tag in payment | Inside the price |
| Deviation | Wedge and KÜPST | RT LMP, no wedge |

**Example.** The T2 stack, NTH 280. The stack reading gives 3,350, and the LP dual also gives 3,350, with MW of 100, 150, 30 and 0. They agree on price and part ways on payment and MW: in T2's actual instructions C has 100 MW and D 50 MW, and D receives its own 3,600. A networked LP would explain this with a shadow price and a higher LMP at D's node.

**Published data.** T2 and F3.

**Turkish equivalent.** A shortcut for a US reader: SMF is a single-node, after-the-fact SCED price with mixed payment rules.

### Settlement: two lines in the US, a wedged imbalance price in Turkey

Every ISO we verified runs the same two-line account, the [[Two-Settlement System|two-settlement system]]. The day-ahead (DA) position settles at the DA price. Actual output minus the DA position settles at the real-time (RT) price. A plant that sells 100 MWh and produces 94.6 MWh is paid for 100 MWh in the DA market and buys the missing 5.4 MWh back in RT. There is no separate imbalance price. The word "imbalance" misleads a Turkish reader here. In the US, RT is not a side market where leftovers are cleared. It is the second market itself, and a deviation trades at the price the ISO pays everyone.

#### S1. Generator

**What it produces, who pays.** The generator's net hourly energy revenue. The ISO pays the settlement, and collects when the balancing term is negative.

**Formula.** The general form, written as a credit:

$$
Net_{g,h}=q^{DA}_{g,h}\,\lambda^{DA}_{g,h}+\sum_{i=1}^{12}\big(q^{RT}_{g,i}-q^{DA}_{g,h}\big)\,\lambda^{RT}_{g,i}\,\frac{1}{12},\qquad\lambda=\pi^E+\pi^C+\pi^L
$$

PJM writes the same thing as a charge, for withdrawals minus injections, with one line per price component:

$$
\text{Balancing Spot Market Energy Charge}_i=\frac{(W^{RT}_i-W^{DA}_i)\,\pi^{E,RT}_i}{12}-\frac{(I^{RT}_i-I^{DA}_i)\,\pi^{E,RT}_i}{12}
$$

$q^{DA}_{g,h}$ is the MWh cleared DA. It is spread flat over the 12 intervals, so it reads as MW. $q^{RT}_{g,i}$ is the interval average output in MW. $\lambda$ is in \$/MWh. $1/12$ is the hours per interval and turns MW × \$/MWh into \$. $W$ is withdrawal and $I$ injection, both MW. $\pi^E$, $\pi^C$ and $\pi^L$ are the system energy, congestion and loss components.

**Source.** [M28 Rev. 105](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf), effective 2026-12-01, §1A.1, §3.8, §8.2.1, PDF pp. 28-29, 94-95 **[P]**.

**Across markets.**

| ISO | Written form | Sign | Difference |
|---|---|---|---|
| PJM | Three lines: energy, congestion, losses | Charge positive | A generator may submit hourly or 5-minute meter data **[P]** |
| MISO | DA: `DA_ASSET_EN_HR` $=\sum_{CN}[\text{DA\_ASSET\_VOL}\times\text{DA\_LMP\_EN}+\text{DA\_ESR\_REBATE}]$. RT: `RT_ASM_NXE_CPN` $=\sum_i[(\text{NXE}_i+\text{SCHD\_OFFSET\_VOL})\,\text{RT\_LMP\_EN\_INT}/12](-1)+\dots$ | Charge positive, supply negative | Generator RT energy is not in `RT_ASSET_EN`. It sits in `RT_ASM_NXE` and `RT_ASM_EXE` **[P]** |
| SPP | `#RtEnergy5minAmt` $=\text{RtLmp5minPrc}\times[(\text{RtBillMtr}-\text{DaClrd})+(\text{RtToaBillMtr}-\text{DaToaClrd})-\sum_t\text{RtEnFin}]/12$ | Charge positive | One LMP line. Bilateral schedules net inside the amount **[P]** |
| NYISO | $(\min(AE_{iu},RTS_{iu})-DAS_{hu})\times LBMP^{RT}_{iu}\times S_i/3600$. When LBMP is negative or reserves are picked up, $AE_{iu}$ replaces the $\min$ | Credit positive | Payment is capped at the RT schedule plus Compensable Overgeneration **[P]** |
| ISO-NE | Real-Time Adjusted [[Total Interchange\|Net Interchange]] Deviation by location × each LMP component | Generation positive | Settlement interval is 5 minutes **[P]** |
| ERCOT | Hub: `RTEIAMT` $=-RTSPP\times(SSSK+DAEP+RTQQEP-SSSR-DAES-RTQQES)/4$. A Load Zone adds metered load at a separate price ($RTSPPEW$); a Resource Node adds metered generation at the meter price (S6) | Charge positive | 15 minutes, one SPP line. $DAEP$, $DAES$: DA purchases and sales; $RTQQEP$, $RTQQES$: trades bought and sold; $SSSK$, $SSSR$: self-schedules; all in MW ([§6.6.3.1-6.6.3.3](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), pp. 6-167 to 6-187) **[P]** |
| CAISO | Three layers, see S4 | Varies by document | Via [[Bonneville Power Administration\|BPA]] **[S]** |

Sources: [MS-OP-029 r61](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) B.1.4, D.1, D.25; [SPP Guide 3.1](https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip) §2.6, §2.7.1, published 2026-09-18; NYISO MST §4.5.2.1.1-2; MR1 III.3.2.1(d),(g).

**Example (illustrative, PJM form).** A plant cleared 100 MW DA at \$50.00 (energy 46, congestion 3, loss 1). It then ran below schedule while the price rose. RT LMPs over the hour were 48, 47, 50, 62, 70, 75, 72, 66, 58, 52, 50, 49 \$/MWh, with congestion 2, 2, 2, 8, 12, 14, 13, 9, 5, 3, 2, 2 and loss 1.00 throughout. Output was 100, 100, 100, 90, 90, 85, 85, 90, 95, 100, 100, 100 MW.

1. DA credit: $100\times50.00=\$5{,}000.00$.
2. Balancing is $(q^{RT}_i-100)\lambda_i/12$ interval by interval. Interval 6: $(85-100)\times75/12=-\$93.75$. The 12 intervals sum to −\$372.92.
3. By component: energy −\$307.50, congestion −\$60.00, loss −\$5.42. Same total.
4. Net $5{,}000.00-372.92=$ **\$4,627.08**, or \$48.92/MWh on 94.583 metered MWh.
5. In each tariff's own sign, the same amount is a +\$372.92 charge in MISO, SPP and PJM and a −\$372.92 credit in NYISO and ISO-NE. A data product needs a per-ISO map of sign and charge type.

**Published data.** PJM bill lines "Spot Market Energy (Day-ahead)", "(Balancing)", "Transmission Congestion", "Transmission Losses" ([M29](https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf)) **[P]**. MISO `DA_ASSET_EN`, `RT_ASM_NXE`, `RT_ASM_EXE` **[P]**. Amounts are participant-specific everywhere. Prices are public. Live identity checks **[L]**: ISO-NE DA for 2026-10-30, 28,968 rows, no error above one cent; MISO ex-ante HE18 on 2026-10-30, LMP − MCC − MLC equal to 69.68 at all three hubs.

**Turkish equivalent.** A GÖP (day-ahead market) sale plus EDT, the energy imbalance amount (T4). Three differences. The US applies one price to every deviation, while Turkey prices surplus and deficit separately. The US settles nodally every 5 minutes, Turkey hourly and nationally. Turkey measures the deviation on the balance-responsible party's net position, the US by bus or asset.

#### S2. Load-serving entity

**What it produces, who pays.** The [[Load-Serving Entity|LSE]]'s hourly energy bill. The LSE pays the ISO.

**Formula.**

$$
Cost_{L,h}=D^{DA}_h\,\lambda^{DA}_{z,h}+\sum_{i=1}^{12}\big(D^{RT}_h-D^{DA}_h\big)\,\lambda^{RT}_{z,i}\,\frac{1}{12},\qquad D^{RT}_h=(1-\phi_{EDC,h})\,Q^{InSchedule}_h
$$

$D^{DA}_h$ is cleared demand plus decrement bids, MWh. $D^{RT}_h$ is RT load with losses removed, MWh. $\phi_{EDC,h}$ is a dimensionless loss factor: total transmission losses divided by total load including losses. $Q^{InSchedule}_h$ is the load responsibility including losses, MWh. $\lambda_z$ is the load aggregate or zone LMP. Losses are removed because the LMP already carries a loss component.

**Source.** M28 Rev. 105 §1A.1, §3.4, §3.8, PDF pp. 18, 24-29 **[P]**.

**Across markets.** In PJM the hourly quantity is spread flat across the 5-minute prices, so load pays the simple mean of the hour. MISO `RT_ASSET_EN_HR` $=\sum_{CN}[\text{RT\_ASSET\_VOL}\times\text{RT\_LMP\_EN}+\text{FOA\_LOAD\_ADJ}]$ is volume × the hourly price. SPP uses the same line as the generator, with a 5-minute determinant. NYISO is $(AEW_{icz}-DAS_{hcz})\,LBMP^{RT}_{iz}\,S_i/3600$, by RTD interval and Load Zone. ISO-NE settles a Load Asset with a 5-minute meter interval by interval, and an hourly meter on a flat profile **[P]**.

**Example (illustrative, PJM).** InSchedule 1,060 MWh, factor 0.02: $D^{RT}=0.98\times1{,}060=1{,}038.80$. DA $1{,}000\times52.00=\$52{,}000.00$. Balancing is 38.8 MWh × the \$60.25 zone average = \$2,337.70. Total **\$54,337.70**, or \$52.31/MWh against an RT average of \$60.25.

A second example adds intra-hour load shape. DA 300 MW at \$60.00. RT load runs between 298 and 318 MW, with an hourly mean of 308.6667 MW. The 12-interval RT price averages \$74.00. The correct charge treats load as flat: $(308.6667-300)\times74=$ **\$641.33**, net **\$18,641.33**. Multiplying each interval's MW by its own price gives \$697.92 and inflates the bill by \$56.58. PJM load pays the simple mean, not the load-weighted \$74.18.

**Published data.** The S1 lines, plus "Transmission Losses credits" and FTR credits. The zone price is in F7.

**Turkish equivalent.** The supplier's GÖP purchase, with the gap to UEÇM (metered consumption) settled through imbalance. A US LSE pays no wedge. Buying too little costs the full RT price, and the second cost comes through uplift (S13). From 2027-01-01 a Turkish supplier's forecast error also enters KÜPST (T5).

#### S3. Virtual trader

**What it produces, who pays.** The profit on a DA position that closes automatically in RT. No asset stands behind it. An INC sells DA and buys back in RT. A DEC buys DA and sells back in RT. See [[Virtual Bidding]].

**Formula.**

$$
\Pi^{INC}=\sum_h\Big[q_h\lambda^{DA}_{n,h}-\sum_iq_h\lambda^{RT}_{n,i}\tfrac{1}{12}\Big]-\text{uplift},\qquad\Pi^{DEC}=\sum_h\Big[\sum_iq_h\lambda^{RT}_{n,i}\tfrac{1}{12}-q_h\lambda^{DA}_{n,h}\Big]-\text{uplift}
$$

MISO and SPP write two charge types on a signed volume:

$$
\text{DA\_VIRT\_EN\_HR}=\sum(\text{DA\_VSCHD}\times\text{DA\_LMP\_EN}),\qquad\#\text{RtVEnergy5minAmt}=\Big(\text{RtLmp5minPrc}\times\sum_t\frac{\text{DaClrdVHrlyQty}}{12}\Big)(-1)
$$

$q_h$ is the virtual MWh cleared at node $n$.

**Source.** MS-OP-029 r61 B.13, D.17, effective 2026-11-11 **[P]**. SPP Guide 3.1 §2.6.3, §2.7.3 **[P]**. M28 §3.3, §5.3.1, §5.3.2.4-5 **[P]**. MR1 III.3.2.1(a) **[P]**.

**Across markets.** PJM also has UTCs, which pay only the source-to-sink congestion difference (H9). NYISO's text is written for Load Zones. Uplift shares differ sharply. PJM charges DECs the DA Operating Reserve rate and both sides the deviation rate. MISO puts virtuals into `DDC_NDL_VIRT_VOL`. The ISO-NE monitor links over-allocation of NCPC to deviations with virtual volume of about 11% of load, against 14% to 31% in NYISO and MISO ([EMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf), PDF p. 24) **[S]**.

**Example (illustrative).** INC 50 MW, DA \$50.00, RT average \$58.25: $50\times(50.00-58.25)=-\$412.50$. DEC 30 MW at a hub, DA \$44.00, RT \$54.25: $30\times10.25=+\$307.50$. PJM's H1 2026 average deviation rate is $1.288+0.958+0.875=\$3.121$/MWh. After uplift the INC makes **−\$568.55** and the DEC **+\$213.87**.

**Published data.** MISO `DA_VIRT_EN`, `RT_VIRT_EN`; SPP `DaVEnergyHrlyAmt`, `RtVEnergy5minAmt` **[P]**. NYISO publishes bids anonymously after three months **[P]**.

**Turkish equivalent.** None exactly. The nearest behaviour is buying in GÖP and selling in GİP (the intraday market). A Turkish trader left open at delivery pays the wedged imbalance price. A US virtual pays no wedge beyond uplift.

#### S4. CAISO WEIM: three layers of imbalance

**What it produces, who pays.** RT settlement across the 15-minute market, 5-minute dispatch and the meter, in the Western [[Energy Imbalance Market]]. CAISO's own text could not be read. The source is BPA.

**Formula.**

$$
FMM\ IIE=\frac{(q^{FMM}-q^{BS})\lambda^{FMM}}{4},\qquad RTD\ IIE_i=\frac{(q^{RTD}_i-q^{FMM})\lambda^{RTD}_i}{12},\qquad UIE_i=\frac{(q^{meter}_i-q^{RTD}_i)\lambda^{RTD}_i}{12}
$$

$q^{BS}$ is the base schedule, $q^{FMM}$ the 15-minute schedule, $q^{RTD}_i$ the 5-minute dispatch and $q^{meter}_i$ the meter, all MW. $\lambda$ is the LMP of that run, \$/MWh. Dividing by 4 or 12 turns MW into MWh.

**Source.** [BPA EIM 101, 2018-09-13](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf), PDF pp. 75, 95-96; charge codes from [BPA May 2022](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220526-eim-workshop.pdf) p. 39 **[S]**. CC 64600, 64700, 64750. CAISO published new charge codes and renumbered some existing ones when EDAM started on 2026-05-01 ([BPA BP-26E Record of Decision, 2026-11-10](https://www.bpa.gov/-/media/Aep/rates-tariff/bp-26e/bp-26e-a-01-bp-26e-rod.pdf), PDF p. 13), so the CC numbers in this guide are the ones in BPA's 2018 and 2022 documents, and the new list was not read **[S]**.

**Across markets.** There are three layers because a financially binding 15-minute run sits between the base schedule and 5-minute dispatch. The DA layer that [[Extended Day-Ahead Market|EDAM]] adds could not be read.

**Example (BPA inputs, recomputed).** Base 350 MW, FMM 385 MW at \$22.50: FMM IIE $35\times22.50/4=+196.875$. Dispatch 400, 355, 320 MW at 23.50, 20.75, 17.50 \$/MWh: RTD IIE +29.375, −51.875, −94.792. Meter 405, 360, 310 MW: UIE +9.792, +8.646, −14.583. Total **+\$83.44** (BPA prints \$83.45 from rounded terms).

**Published data.** CC 64600, 64700, 64750; [[Open Access Same-Time Information System|OASIS]] `PRC_INTVL_LMP`, `PRC_RTPD_LMP`, `PRC_LMP` **[S]**.

**Turkish equivalent.** The chain KGÜP (final day-ahead production plan), then KUDÜP (final production plan after GİP), then delivery. The layering logic is similar, the price is not. Here every layer settles at an LMP with no multiplier. Turkey puts the whole final gap into one imbalance price.

#### S5. Interval length: 5 minutes against hourly integration

**What it produces, who pays.** A resource's RT payment. Interval length decides whether a unit that responds in an expensive minute gets the expensive price.

**Formula.**

$$
Pay^{5min}=\sum_{i=1}^{12}q_i\lambda_i\frac{1}{12},\qquad Pay^{hourly}=\Big(\frac{1}{12}\sum_iq_i\Big)\Big(\frac{1}{12}\sum_i\lambda_i\Big),\qquad Pay^{5min}-Pay^{hourly}=\text{cov}(q,\lambda)
$$

$q_i$ is in MW and $\lambda_i$ in \$/MWh. The covariance is the population covariance over the 12 intervals, and gives hourly \$. Flat load is unaffected. A peaking unit is.

**Source.** [Order 825, 81 FR 42882](https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf) **[P]**, [18 CFR 35.28(g)(1)(vi)](https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28) **[P]**. M28 §1A.1, MS-OP-029 D.1, D.25, SPP Guide §2.7.1, NYISO MST §4.5.2-3, MR1 III.3.2.1.1 **[P]**. The rule entered PJM's manual in M28 Rev. 79, 2018-04-01. Go-live dates were not verified for PJM or MISO.

**Across markets.** See the table in F8. In PJM an hourly meter is shaped with telemetry or the state estimator. If the two disagree by more than 20% and more than 10 MWh, the hour falls back to a flat profile. ISO-NE uses the same test. ERCOT is the only ISO whose settlement interval is longer than its dispatch interval (S6).

**Example (illustrative).** LMP is \$30 in nine intervals and \$300 in three. A fast unit runs 60 MW in those three intervals only: 15 MWh at a cost of \$90/MWh. At 5 minutes it earns $3\times60\times300/12=$ **\$4,500.00**. Hourly it earns $15\times97.50=$ **\$1,462.50**. The \$3,037.50 difference equals the covariance. Margin falls from \$3,150.00 to \$112.50. A flat 100 MW load pays \$9,750.00 under both methods.

**Published data.** PJM `rt_fivemin_hrl_lmps`, `rt_hrl_lmps` **[S]**. MISO's public `rt_lmp_final` file is hourly **[L]**, so generator revenue needs the 5-minute series.

**Turkish equivalent.** Everything is hourly today. From 2027-01-01 at the earliest, $SMF_N$ and $SMF_P$ will apply the worst sub-period price of an hour to the whole hour's imbalance. That is the reverse of Order 825's logic.

#### S6. ERCOT 15-minute interval

**What it produces, who pays.** The 15-minute settlement point price and the payment built on it. Schedules and trades settle at the RTSPP of F9. Metered generation gets a meter price weighted by base point ([Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx) §6.6.3.1(4), edition of 2026-12-01) **[P]**:

$$
RTRMPR=\max\Big[-251,\ \sum_yw_y\,RTLMP_y+RTRDP\Big],\qquad w_y=\frac{b_y\,TLMP_y}{\sum_yb_y\,TLMP_y},\qquad b_y=\max\Big(0.001,\ \sum_r\max(0,\,BP_{r,y})\Big)
$$

$BP_{r,y}$ is the base point SCED gave resource $r$ behind the meter, in MW, and $RTRDP$ is the energy RDPA averaged by seconds only. So "MWh × RTSPP" is not a general rule. ERCOT training summaries show, at a hub, a negated-price term on DAM purchases, and at a Load Zone a second term priced at the energy-weighted RTSPPEW ([2024_09](https://www.ercot.com/files/docs/2024/05/14/2024_09_Settlement_Energy_and_PTP_Obligations.pdf)) **[S]**.

**Example (illustrative).** Three 5-minute runs at \$25, \$40 and \$310, no adder. The time-weighted price is \$125.00, so a 10 MWh trade receives \$1,250.00. A generator with base points of 0, 36 and 84 MW produces the same 10 MWh as 0, 3 and 7 MWh. Its meter price is $(0.001\times25+36\times40+84\times310)/120.001=$ \$228.9983, and it receives **\$2,289.98**. The 5-minute value is \$2,290.00; the two cents come from the 0.001 MW minimum. Generation that follows dispatch is paid for the spike, and a trade is not. Before 2026-12-28 this guide also gave the generator \$1,250.00, which was wrong.

**Published data.** `NP6-905-CD`. Not tested, because ERCOT's network is closed to Turkey.

**Turkish equivalent.** The planned 15-minute DGP (balancing power market) period. `wind-forecast` is already 15-minute.

#### T4. Imbalance price, quantity and amount

**What it produces, who pays.** The balance-responsible party's hourly surplus or deficit quantity and its TL amount. The long side is paid (or pays, when prices are low), and the short side pays.

**Formula.** DUY (Balancing and Settlement Regulation) Art. 110(1), equation (17), effective 2026-01-01:

$$
EDT(-)=\begin{cases}EDM(-)\times AFL\times1.05\times(1+k)&\max(NPTF,SMF_N)=AFL\\EDM(-)\times\max(V,NPTF,SMF_N)\times(1+k)&\text{otherwise}\end{cases}
$$

$$
EDT(+)=\begin{cases}EDM(+)\times(-1)\times B\times(1+l)&\min(NPTF,SMF_P)<V\\EDM(+)\times\min(NPTF,SMF_P)\times(1-l)&\text{otherwise}\end{cases}
$$

$$
SMF_N=\max_c SMF_c,\qquad SMF_P=\min_c SMF_c
$$

$$
EDM=\sum(UEVM-UEÇM)+UEİAM+GİPM+VEPM+\Big(\sum SAM-\sum SSM\Big)+\Big(\sum KEYATM-\sum KEYALM\Big)
$$

$$
EDTA=\sum\sum\max(EDT(+);0),\qquad EDTB=\sum\sum EDT(-)-\sum\sum\min(EDT(+);0)
$$

$NPTF$ is the final PTF (day-ahead clearing price), $AFL$ the maximum price limit, and $c$ the 15-minute DGP sub-periods within the hour (all TL/MWh). $k$ and $l$ are the wedge coefficients, $V$ a threshold and $B$ the low-price amount. $UEVM$ is settlement injection and $UEÇM$ withdrawal. $UEİAM$ is net bilaterals, $GİPM$ and $VEPM$ net intraday and futures purchases, $SAM$ and $SSM$ GÖP purchases and sales, and $KEYATM$ and $KEYALM$ delivered down and up instructions (all MWh). $EDM$ is the imbalance quantity; positive means the party is long. $EDT$ is the imbalance amount, $EDTA$ the monthly receivable and $EDTB$ the payable. The 15-minute rule cannot start before 2027-01-01, so today $SMF_N=SMF_P=SMF$ (system marginal price). The period-by-period form of EDTA and EDTB took effect on 2026-10-19.

| Parameter | `pre_2026` | 2026-01-01 to 10-31 | From 2026-11-01 |
|---:|---|---|---|
| Formula | neg $=\max(PTF,SMF)(1+k)$; pos $=\min(PTF,SMF)(1-l)$ | Equation 17 | Equation 17 |
| k, l in energy deficit | 0.03; 0.03 | 0.06; 0.03 | 0.06; 0.03 |
| k, l in energy surplus | 0.03; 0.03 | 0.03; 0.06 | 0.03; 0.06 |
| k, l when balanced | 0.03; 0.03 | 0.03; 0.03 | 0.03; 0.03 |
| V (TL/MWh) | None | 150 | 100 |
| B (TL/MWh) | None | 100 | 100 |
| AFL (TL/MWh) | Not in the formula | 3,400; 4,500 from 2026-04-04 | 4,500 |

Group tolerance (Art. 111(3)-(5)):

$$
PH=\max(NAM,NSM),\quad NAM=UEVM+\max(TAM-TSM,0),\quad NSM=UEÇM+\max(TSM-TAM,0),\quad DO=\Big|\frac{BEDM}{PH}\Big|
$$

$TAM=VEPAM+KEYATM+İAAM+SAM+GİPAM$ (total purchases) and $TSM=VEPSM+KEYALM+İASM+SSM+GİPSM$ (total sales), MWh. $BEDM$ is the individual imbalance and $DO$ its ratio to $PH$. If DO ≤ 10%, the individual imbalance stays in the group. Above that, the part up to 10% of PH stays and the rest settles under Art. 110(1).

**Source.** [RG 33122](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-1.htm), [RG 33405](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-2.pdf), [DUY](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.12985.pdf) Art. 110, 111 **[P]**. k and l from [Decision 14030](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-19.pdf), V = 100 from [Decision 14911](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf) **[P]**. The pre-2026 k, l and the AFL dates rest only on the [eptr2 `costs.py`](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/costs.py) code. One caveat: Decisions 14030, 14029 and 14911 are scanned documents. The verification note did not reread them, and the parameters match eptr2.

**Example (illustrative, eptr2 1.4.0, all 12 rows recomputed).** The shorthand "max(PTF, SMF)(1 + k)" drops two branches. At the ceiling the wedge is 11.3% of AFL, not 6%.

| Case | Contract | PTF | SMF | Pos | Neg |
|---|---|---:|---:|---:|---:|
| Deficit, current | PH26110110 | 3,000 | 3,400 | 2,910.00 | 3,604.00 |
| Surplus, current | PH26110110 | 3,000 | 2,500 | 2,350.00 | 3,090.00 |
| Tie, balanced | PH26110110 | 3,000 | 3,000 | 2,910.00 | 3,090.00 |
| Tie, "Enerji Açığı" (deficit) | PH26110110 | 3,000 | 3,000 | 2,910.00 | 3,180.00 |
| Tie, "Enerji Fazlası" (surplus) | PH26110110 | 3,000 | 3,000 | 2,820.00 | 3,090.00 |
| SMF at ceiling | PH26110110 | 4,000 | 4,500 | 3,880.00 | 5,008.50 |
| Below V, surplus | PH26110112 | 80 | 50 | −106.00 | 103.00 |
| V sensitivity, last 26_01 day | PH26103112 | 120 | 130 | −103.00 | 159.00 |
| Same prices, first 26_02 day | PH26110112 | 120 | 130 | 116.40 | 137.80 |
| At the old ceiling | PH26031512 | 3,400 | 3,400 | 3,298.00 | 3,784.20 |
| Pre-2026, deficit | PH25123112 | 3,000 | 3,400 | 2,910.00 | 3,502.00 |
| Pre-2026, surplus | PH25123112 | 3,000 | 2,500 | 2,425.00 | 3,090.00 |

Ceiling row: $4{,}500\times1.05\times1.06=5{,}008.50$. Below-V row: the long side pays $100\times1.06=106$, and the short side pays $\max(100,80,50)\times1.03=103$. eptr2 reads direction from the prices when PTF and SMF differ. On a tie it uses the given label, and otherwise treats SMF at the ceiling as a deficit, which is why the old-ceiling row carries k = 0.06.

Live, 2026-11-01 **[L]**. Direction was read from the sign of the dashboard's YAL + YAT (up and down instructions), which is our reading. No published imbalance price was available to compare.

| Hour | PTF | SMF | YAL | YAT | Direction | Pos | Neg |
|---|---:|---:|---:|---:|---|---:|---:|
| 00:00 | 3,633.99 | 2,600.00 | 0 | −288.7 | Surplus | 2,444.00 | 3,743.01 |
| 07:00 | 3,449.00 | 3,449.00 | 104.5 | −186.8 | Surplus | 3,242.06 | 3,552.47 |
| 09:00 | 1,995.00 | 0.00 | 0 | −2,380.8 | Surplus | −106.00 | 2,054.85 |
| 12:00 | 324.99 | 100.00 | 0 | −250.3 | Surplus | 94.00 | 334.74 |
| 13:00 | 2,018.88 | 2,981.00 | 456.5 | −21.9 | Deficit | 1,958.31 | 3,159.86 |
| 14:00 | 3,455.26 | 3,455.26 | 741.8 | −11.7 | Deficit | 3,351.60 | 3,662.58 |
| 15:00 | 3,191.00 | 3,634.00 | 932.6 | −171.8 | Deficit | 3,095.27 | 3,852.04 |

At 14:00, with PTF equal to SMF, the direction moves the short price by 103.66 TL/MWh: 3,558.92 without `system_direction`, 3,662.58 with it.

EDTA rule (illustrative): +10 MWh at 2,910, +5 MWh at −106 and −8 MWh at 3,604. The monthly-sum form gives EDTA 28,570 and EDTB 28,832. The period-by-period form gives 29,100 and 29,362. The net is −262 TL both ways.

Group tolerance: 88 MWh produced against 100 MWh sold, PH 100, DO 12%. So 10 MWh stays in the group and 2 MWh is individual. eptr2 uses 5% × production on the same input and gets a 4.4 MWh tolerance. That 5% has no source in the code.

Portfolio netting, with costs measured against PTF 3,000 (604 TL/MWh short, 90 TL/MWh long): plant A at −20 MWh and plant B at +15 MWh cost $20\times604+15\times90=13{,}430$ TL separately. Netted to −5 MWh they cost $5\times604=3{,}020$ TL, a 77.5% saving.

**Published data.** `mcp-smp-imb`, `imb-qty`, `imb-vol`, `imb-qty-g`.

**US equivalent.** None. A deviation settles directly at the RT LMP through S1.

#### T5. KÜPST

**What it produces, who pays.** The amount a plant pays for not producing what was expected of it. KÜPST is the charge for deviating from the production plan. The plant pays, and the amount goes into the zero balance (T7). Each MWh above tolerance pays both the wedge and KÜPST.

**Formula.**

$$
BUDÜP=KUDÜP+\Big(\sum YALM-\sum YATM\Big)+SRDM+SFHM
$$

$$
UDÜPS=\big|(UEVM-UEÇM)-BUDÜP\big|,\qquad KÜPSM=\begin{cases}UDÜPS-m\times BUDÜP&UDÜPS>m\times BUDÜP\\0&\text{otherwise}\end{cases}
$$

$$
KÜPST_p=\sum\sum\sum KÜPSM\times\max(750,\ NPTF,\ SMF)\times n
$$

$BUDÜP$ is the expected plan and $KUDÜP$ the finalized plan. $YALM$ and $YATM$ are delivered up and down instructions. $SRDM$ is the secondary frequency imbalance and $SFHM$ the limited frequency sensitivity reserve (all MWh). $UDÜPS$ is the deviation and $KÜPSM$ the charged quantity, MWh. $m$ is the tolerance and $n$ the multiplier. The 750 TL/MWh floor took effect on 2025-01-01 through RG 32755. Under Decision 14029, $UDÜPS=|UEVM-BUDÜP|$. The UEÇM term arrived on 2026-11-01. An unlicensed plant counts generation only, a multi-source plant uses its main source's tolerance, and a community uses a capacity-weighted tolerance.

| Category | m, n (Decision 14029, 2026-01 to 10) | m, n (Decision 14907, from 2026-11-01) |
|---|---|---|
| Wind | 0.15; 0.05, 0.08 at ≥ 30 faults | Same |
| Solar | 0.08; 0.05, 0.08 at ≥ 30 faults | Same |
| Other renewable | 0.05; 0.05, 0.08 at ≥ 30 faults | Same |
| Other source | 0.05; 0.05, 0.08 at ≥ 25 faults | Same |
| Generation with storage | 0.05; 0.10 | Same |
| Unlicensed, transmission | 0.20; 0.02 by plant | Same |
| Unlicensed, distribution | None | 0.25; 0.01 by participant |
| [[Standalone Storage\|Standalone storage]] | None | 0.20; 0.02 |
| Consumption, DUY 17(2)(a)-(ç) | None | 0.75; 0.01, from 2027-01-01 |
| Other consumption | None | 0.30; 0.01, from 2027-01-01 |

**Source.** [Decision 14907, RG 33405](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf), read equation by equation from the page image **[P]**. [Decision 14029](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-18.pdf) **[P]**.

**Example (eptr2 `calculate_kupst_cost_by_contract`, PH26110110, PTF 3,000, SMF 3,400, plan 100, actual 70, price base 3,400).**

| Category | Tolerance (MWh) | KÜPSM (MWh) | Unit (TL/MWh) | KÜPST (TL) |
|---|---:|---:|---:|---:|
| Wind | 15 | 15 | 170 | 2,550 |
| Wind, fault multiplier | 15 | 15 | 272 | 4,080 |
| Solar | 8 | 22 | 170 | 3,740 |
| Other | 5 | 25 | 170 | 4,250 |
| Generation with storage | 5 | 25 | 340 | 8,500 |
| Unlicensed, transmission | 20 | 10 | 68 | 680 |
| Unlicensed, distribution | 25 | 5 | 34 | 170 |
| Standalone storage | 20 | 10 | 68 | 680 |

Floor: PTF 100, SMF 200, wind. The base is 750, the unit 37.5, and KÜPST 562.50 TL. Why BUDÜP matters: a wind plant with KUDÜP 100 follows a 20 MWh up instruction and meters UEVM 118. BUDÜP is 120 and KÜPSM is 0. `calculate_kupsm(actual, KUDÜP)` wrongly gives 3. eptr2 is right only when the caller passes BUDÜP. Total cost for one hour, wind, plan 100, actual 70: imbalance $30\times604=18{,}120$ TL (604 is the short price 3,604 less PTF), KÜPST 2,550, total 20,670 TL.

**Published data.** No EPTR endpoint.

**US equivalent.** S8 (SPP URD) is the closest, term by term. S12 prices the same miss under five rules.

#### S7. Same plant, same deviation: Turkey and PJM side by side

**What it produces, who pays.** The [[Generator Net Revenue|net revenue]] of one thermal plant that sells 100 MWh and deviates, under both rule books. The plant receives or pays in both cases.

**Formula.** Turkey, 2026-11-01 parameters. The ceiling and low-price branches do not bind in this example:

$$
Net^{TR}=q^{GÖP}PTF+EDM^{+}P^{+}-EDM^{-}P^{-}-KÜPST
$$

$$
P^{-}=\max(V,PTF,SMF)(1+k),\quad P^{+}=\min(PTF,SMF)(1-l),\quad KÜPST=\max\big(|(UEVM-UEÇM)-BUDÜP|-m\,BUDÜP,\ 0\big)\max(750,PTF,SMF)\,n
$$

PJM:

$$
Net^{PJM}=q^{DA}\lambda^{DA}+(q^{RT}-q^{DA})\lambda^{RT}-\mathbb{1}\big[|\Delta|/q^{DA}>5\%\ \wedge\ |\Delta|\ge5\big]\,|\Delta|\,\rho
$$

$\Delta=q^{RT}-q^{DA}$ (MWh). $\rho$ is the sum of the deviation and LOC rates: East region H1 2026 averages $1.288+0.958+0.875=3.121$ \$/MWh. For Turkey, UEÇM is 0, BUDÜP 100 MWh, $V=100$, $k=0.06$ and $l=0.03$ in a deficit, $k=0.03$ and $l=0.06$ in a surplus, and $m=0.05$, $n=0.05$.

**Source.** T4, T5, M28 §3.8, §5.3.2 **[P]**, [Monitor Q2 2026 Table 4-13](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf), PDF p. 16 **[S]**.

**Across markets.** MISO, SPP and NYISO share the same single-price base, plus the items in S12.

**Example (illustrative).** PTF 3,000 TL. SMF 3,400 or 2,500 TL. For PJM, DA LMP = PTF and RT LMP = SMF, at 49.7739 TL/\$ (2026-11-01): 3,000 TL = \$60.27, 3,400 TL = \$68.31, 2,500 TL = \$50.23. Using the same numbers is a modelling device: SMF is an hourly national stack price, while an RT LMP is a 5-minute nodal price.

| Step (30 MWh short, system short) | Turkey | PJM |
|---|---:|---:|
| 100 MWh DA sale | +300,000 TL | +\$6,027 |
| Deviation price | $3{,}400\times1.06=3{,}604$ TL | \$68.31 |
| Settle −30 MWh | −108,120 TL | −\$2,049 |
| Threshold | $30-5=25$ MWh, tolerance deducted | 30 MWh, cliff |
| Extra charge | $25\times3{,}400\times0.05=-4{,}250$ TL | $30\times3.121=-\$94$ |
| **Net** | **187,630 TL** | **\$3,884 = 193,340 TL** |

| Case | Turkey net TL | PJM net TL | Difference TL | TL per deviated MWh |
|---|---:|---:|---:|---:|
| Short, system short (SMF 3,400) | 187,630 | 193,340 | −5,710 | −190 |
| Short, system long (SMF 2,500) | 203,550 | 220,340 | −16,790 | −560 |
| Long, system short (SMF 3,400) | 383,050 | 397,340 | −14,290 | −476 |
| Long, system long (SMF 2,500) | 366,750 | 370,340 | −3,590 | −120 |
| 3 MWh short, within tolerance | 289,188 | 289,800 | −612 | −204 |

The widest gap is where the deviation **helps**. A plant that is short while the system is long reduces the surplus. PJM lets it buy back at the low RT price, so it earns 220,340 TL, more than selling 70 MWh at PTF (210,000 TL). In Turkey the short side pays 3,090 TL, above PTF, however far SMF falls. The Turkish rule is a one-way ratchet: the deviation cannot beat the DA price. That removes both the reward for a helpful deviation and imbalance speculation. We found no regulatory statement on whether removing speculation was the aim.

Floating k equivalent, on a 3,400 TL RT price: a quiet day 0.00%; the [[Regional Transmission Organization|RTO]] deviation rate alone (\$1.288) 1.89%; the three rates (\$3.121) 4.57%. In Turkey this deviation costs k = 6% plus KÜPST 4.17%, a total of 10.17%. At average rates the PJM wedge is about half of Turkey's. PJM's rates would have to add up to \$6.94 to match it. \$3.121 is a simple mean of daily rates, and the money is concentrated: January 2026 holds \$91.0 million of the \$144.5 million in first-half LOC credits (Table 4-6, PDF p. 13) **[S]**. A typical day is most likely below the mean. The Dispatch Differential LOC rate (average \$0.002) is not included. This guide does not use the maximum column of the monitor's table: the H1 2026 RTO deviation maximum (0.017) is below that rate's own mean (1.288) and repeats the Canceled Resources row. The [Q3 2026 report](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec4.pdf) has the same fault (Table 4-15, PDF p. 18). The West region rate is \$2.197.

**Published data.** Turkey: `mcp-smp-imb`, `imb-qty`, `imb-vol`; no endpoint for KÜPST. PJM: `rt_fivemin_hrl_lmps`, with the rates in the monitor's table. The Turkish price and KÜPST figures match eptr2 1.4.0 **[L]**.

**Turkish equivalent.** This calculation is the comparison.

#### S8. SPP Uninstructed Resource Deviation

**What it produces, who pays.** A 5-minute charge on a resource outside its Operating Tolerance. The resource pays. The proceeds go to Asset Owners by RT [[Load-Ratio Share|load ratio share]]. The same URD MWh also enter the RUC make-whole distribution.

**Formula.**

$$
\text{RtURD5minAmt}=\begin{cases}\dfrac{(|URD|-Tol)\,|\text{RtLmp5minPrc}|}{12}&|URD|>Tol\ \text{and XmptDev5minFlg}=0\\0&\text{otherwise}\end{cases}
$$

$$
Tol=\begin{cases}\min(20,\ \max(5,\ 0.05\,P^{\max}))&P^{\max}>50\text{ MW}\\0.10\,P^{\max}&P^{\max}\le50\text{ MW}\end{cases},\qquad\text{RtURDDistHrlyAmt}=\text{RtURDBaaHrlyAmt}\times\text{RtLoadRatioShareHrlyFct}\times(-1)
$$

$URD$ is actual average MW minus the ramped Setpoint average, MW. $P^{\max}$ is the RTBM Maximum Emergency limit, MW. $Tol$ is in MW. The LMP is taken in absolute value. Block DR uses its Economic limit, and storage the larger of its charge and discharge limits.

**Source.** [SPP Protocols v121](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) §4.4.4.1, PDF pp. 207-209, 2026-11-03 **[P]**. Guide 3.1 §2.7.40-41, PDF pp. 374-375, 396 **[P]**. The sentence is absent from v108 (2024-07-16) and present in v110 (2025-01-21). v109 was not checked.

**Across markets.** See the S12 table.

**Example (illustrative).** A 200 MW resource has a 150 MW Setpoint. Output sags to 125 MW mid-hour. Tolerance is 5% × 200 = 10 MW. Interval 4: output 130, URD 20, excess 10 MW, LMP \$52: $10\times52/12=\$43.33$. Intervals 5 to 8 add \$75.00, \$77.50, \$58.00 and \$20.83. The rest are zero. Hourly total **\$274.67**. 8.917 MWh of URD enter the RUC distribution. An Asset Owner with a 12% load ratio share receives \$32.96.

**Published data.** `RtURD5minAmt`, `RtURDHrlyAmt`, `RtURDDistHrlyAmt`, private statements **[P]**. No public series found.

**Turkish equivalent.** KÜPST. The structure is the same. At equal tolerance SPP charges $1/0.05=20$ times as much.

| Term | KÜPST | SPP URD |
|---|---|---|
| Reference | BUDÜP, the plan after instructions | Ramped Setpoint, the instruction itself |
| Deviation | $\lvert(UEVM-UEÇM)-BUDÜP\rvert$ | $\lvert URD\rvert$ |
| Tolerance | $m\times BUDÜP$; thermal 5%, wind 15%, solar 8% | 5% of $P^{\max}$, between 5 and 20 MW; 10% below 50 MW |
| Excess only | Yes | Yes |
| Price base | $\max(750,NPTF,SMF)$ | $\lvert LMP\rvert$ |
| Coefficient | 0.05; 0.08 with faults; 0.10 with storage | 1 |
| Period | Hour | 5 minutes |
| Where the money goes | SBDT (zero balance) | Load, by load ratio share |
| On top of energy settlement? | Yes | Yes |

#### S9. MISO Excessive and Deficient Energy

**What it produces, who pays.** MISO sets a Failure to Follow Dispatch flag when a resource has at least 4 consecutive bad intervals in an hour. Energy above the upper threshold is underpaid, congestion is charged on energy off dispatch, regulation and short-term reserve payments are clawed back, and the volume enters the RT RSG distribution. The resource pays.

**Formula.** Generation Resource, per interval:

$$
Band_i=\min\Big(30,\ \max\big(6,\ \min(5\,RT\_RR_i,\ 12\%\times AVG\_SP)\big)\Big)
$$

$$
EXE\_T_i=AVG\_SP_i+Band_i-\min(RAMP\_ADJ,0),\qquad DFE\_T_i=AVG\_SP_i-Band_i-\max(RAMP\_ADJ,0)
$$

$$
EXE\_INT=\max(-RES\_LP\_VOL-EXE\_T_i,0),\qquad DFE\_INT=\max\big(DFE\_T_i-\max(-RES\_LP\_VOL,0),0\big)
$$

$$
FFDF\_HRLY=1\iff\text{EXE\_INT or DFE\_INT is non-zero in at least 4 consecutive intervals of the hour}
$$

Only when the flag is set:

$$
NXE_i=\min(-RES\_LP\_VOL,\ EXE\_T_i),\qquad EXP_i=\min\big(RT\_LMP\_EN\_INT,\ \max(Offer@AVG\_BP,0)\big)
$$

$$
RT\_ASM\_EXE\_CPN=\sum_i\big(EXE_i\times EXP_i\times(-1)+EEW_i\times EWP_i\big)/12
$$

$$
FFDF\_CH_i=\begin{cases}-LMP\_CC\times EXE_i/12&EXE_i\ne0,\ LMP\_CC<0\\LMP\_CC\times DFE_i/12&DFE_i\ne0,\ LMP\_CC>0\end{cases}
$$

`AVG_SP` is the average setpoint (MW), `RT_RR` the ramp rate (MW/min), `RAMP_ADJ` the shared ramp adjustment, `RES_LP_VOL` the profiled volume (negative for injection), `LMP_CC` the congestion component (\$/MWh), and `EEW`, `EWP` the storage excess withdrawal volume and price. A Dispatchable Intermittent Resource uses 4% and a single interval.

**Source.** MS-OP-031 r51 §D.3, §E.1, effective 2026-12-01, PDF pp. 25, 33-38, 124 **[P]**. MS-OP-029 r61 D.24-D.26, effective 2026-11-11 **[P]**.

**Across markets.** The only ISO that first tests persistence and then cuts the energy payment by direction. Apart from balancing, the only direct cost of running short is the congestion term, and only when it is positive.

**Example (illustrative).** Setpoint 200 MW, ramp 4 MW/min. Band $\min(30,\max(6,\min(20,24)))=20$, so DFE_T is 180 and EXE_T 220. In intervals 4 to 8 output is 176, 172, 170, 171 and 178 MW. DFE_INT is 4, 8, 10, 9 and 2: five in a row, so FFDF = 1. Hourly DFE is $33/12=2.750$ MWh. With LMP_CC of 9, 10, 10, 10 and 9, FFDF_CH is $(36+80+100+90+18)/12=324/12=$ **\$27.00**. Over-generation variant: 240 MW for 5 intervals and 205 MW for the rest, EXE_T 220, LMP \$55, offer \$38. The 20 MW above threshold earn \$38 instead of \$55, and the payment falls from \$12,077.08 to \$11,935.42, a cut of **\$141.67**. Split variant: six bad intervals as 3 + 3 never reach 4, so FFDF is 0.

**Published data.** `FFDF_HRLY`, `RT_ASM_EXE`, `RT_ASM_NXE`, `RT_FFDF_CHG_HR` **[P]**. No public series found.

**Turkish equivalent.** The excess-energy cut resembles a positive imbalance. The nearest thing to the persistence flag is the loading of the SMF to YGSMF gap in Art. 102/A and 105/A, and the 85%, 80% and 70% delivery ratios in [Decision 14908](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf).

#### S10. NYISO persistent undergeneration and Compensable Overgeneration

**What it produces, who pays.** A per-interval charge on a Supplier below its base point, and unpaid energy for one above it.

**Formula.**

$$
Charge=EnergyDiff\times\max(MPRC^{DAM},MPRC^{RT})\times\frac{S}{3600},\qquad EnergyDiff=\begin{cases}[[BP]]-Actual&\text{above tolerance}\\0&\text{negative or within tolerance}\end{cases}
$$

$BP$ is the RTD Base Point (MW), $Actual$ the energy supplied (MW), $MPRC$ the regulation capacity price (\$/MW-hour) and $S$ seconds. The tolerance is a fixed 3% of UOL plus a dynamic part (time constant initially 15 minutes). The price is the **regulation** price, not energy. On the long side, payment is capped at $RTS_{iu}$: the RT schedule plus 3% of UOL.

**Source.** NYISO MST Rate Schedule 3-A §15.3A.1, §15.3A.1.1, PDF p. 455, §2.3, §4.5.2.1.1 **[P]**. A Fixed Block Unit that has reached 70% of UOL and a Supplier providing regulation are outside the rule. Wind and solar are exempt.

**Across markets.** The only charge priced from a reserve product. The text does not say the tolerance is deducted, so we read it as a cliff.

**Example (illustrative, no dynamic tolerance).** UOL 300, BP 250, actual 230, regulation \$12 DA and \$18 RT, 5-minute interval. Tolerance 9 MW, difference 20 MW, charge $20\times18\times300/3600=$ **\$30.00** per interval. At 8 MW short the charge is zero. Over-generation: schedule 250, actual 270, DA 200, LBMP \$45. $RTS=259$, payment $(259-200)\times45/12=$ **\$221.25**, and the top 11 MW, worth \$41.25, go unpaid.

**Published data.** Private statements.

**Turkish equivalent.** KÜPST in form, but KÜPST deducts its tolerance. On the long side Turkey pays $\min(NPTF,SMF)(1-l)$. NYISO pays nothing above 3%.

#### S11. PJM and ISO-NE: no penalty, the MWh join the uplift allocation

**What it produces, who pays.** Deviation MWh that carry the Balancing Operating Reserve rate. There is no separate penalty line.

**Formula.** PJM, 5-minute interval:

$$
Dev_i=\begin{cases}|MW^{RT}_i-MW^{ref}_i|&\text{off dispatch and }|MW^{RT}_i-MW^{ref}_i|/MW^{ref}_i>5\%\\0&\text{otherwise}\end{cases}
$$

$$
Dev^{gen}_h=\frac{1}{12}\sum_{i=1}^{12}Dev_i,\qquad\text{assessed}=\begin{cases}Dev^{gen}_h&Dev^{gen}_h\ge5\text{ MWh}\\0&\text{otherwise}\end{cases}
$$

$MW^{ref}$ is the ramp-limited desired MW when the unit is more than 10% off dispatch, the dispatch LMP desired MW when more than 20% off, and the DA schedule MW when the unit tripped, did not run, or cannot be dispatched. ISO-NE, hourly: $Dev=|\text{meter}-\text{Desired Dispatch Point}|$, set to 0 below 5% of DDP or 5 MWh.

**Source.** M28 Rev. 105 §5.3.2.3, PDF pp. 68-69 **[P]**. [ISO-NE Appendix F](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_f.pdf) §III.F.3.2, effective 2026-11-01 **[P]**.

**Across markets.** Both tests are cliffs: inside the band the deviation is zero, outside it counts in full. SPP and KÜPST count only the excess. "Less than 5 MWh" means exactly 5.000 MWh is assessed.

**Example (illustrative, PJM, a non-dispatchable unit with a 100 MW DA schedule).** A steady 5 MW deviation is 5.0%, not above 5%: 0. A steady 6 MW: 6.000 MWh. 10 MW in 5 intervals: 4.167 MWh hourly, below 5: 0. 10 MW in 6 intervals: 5.000 MWh. 30 MW for the whole hour: $30\times3.121=$ **\$93.63**.

**Published data.** "Operating Reserve (Balancing) charges" **[P]**. Rates in the monitor's table.

**Turkish equivalent.** The cost-sharing part of the wedge. PJM's rate mirrors k: in Turkey k is fixed and the pool varies, in PJM the pool is set and the rate varies.

#### S12. The same miss under every rule

**What it produces, who pays.** Compares S8 to S11 and T5 on one miss. ERCOT and CAISO are not in the table, because their formulas could not be read. ERCOT has a Base Point Deviation Charge, with proceeds going to load by load ratio share. The 2026 table of contents shows the section renamed "Set Point Deviation Charge" ([NPRR 285](https://www.ercot.com/files/docs/2010/10/13/285nprr_01_generation_resource_base_point_deviation_charge_c.doc), [Protocols](https://www.ercot.com/files/docs/2026/05/29/June-1-2026-Nodal-Protocols.pdf)) **[S]**. In CAISO, a dispatch deviation settles at the RTD LMP through CC 64750. CC 6045 is the charge for failing the Balancing Test. CC 6046 is a credit paid when daily average absolute UIE stays below 5% or 2 MW, whichever is greater **[S]**. So in the West the nearest thing to KÜPST's tolerance is a credit, not a charge.

**Example (illustrative).** A 100 MW plant misses its instruction by 30 MW for a full hour. RT LMP \$68.31, positive congestion \$8.00, regulation \$18.00.

| Rule | Tolerance | MWh charged | Rate | Direct cost | \$/MWh |
|---|---|---:|---:|---:|---:|
| SPP URD | 5 MW, excess | 25 | 68.31 | **\$1,707.75** | 56.92 |
| NYISO | 3 MW, cliff | 30 | 18.00 | **\$540.00** | 18.00 |
| MISO FFDF_CH | 12 MW, excess | 18 | 8.00 | **\$144.00** | 4.80 |
| PJM deviation | Cliff, 5% and 5 MWh | 30 | 3.121 | **\$93.63** | 3.12 |
| KÜPST, same \$ price | 5 MW, excess | 25 | 3.4155 | **\$85.39** | 2.85 |

All of these sit on top of the normal balancing line. KÜPST being a twentieth of SPP is misleading. Turkey also applies the k wedge to the same 30 MWh (\$4.10/MWh), and SPP charges even a 5-minute excursion. The wedge has no peer inside an RTO. The nearest is the Order 890 tiers in S27.

#### Uplift scale

[[Uplift]] arises because one price cannot pay a unit that has start-up and no-load costs. Every ISO computes the same quantity, $\max(0,\text{as-offered cost}-\text{market revenue})$. They differ in the netting window, in who pays, and in which deviations count.

| ISO | Item | Amount | Source |
|---|---|---:|---|
| PJM | Energy uplift credits, 2025 | \$764.8 million, +183.4% | [Monitor 2025 §4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec4.pdf) **[S]** |
| MISO | DA RSG, 2025 | \$47.8 million, +55% | [Potomac 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf) **[S]** |
| NYISO | Guarantee payments, 2025 | \$81 million, +102% | [Potomac 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf) **[S]** |
| SPP | Make-whole, 2025 | \$257 million, 54% RUC | [SPP MMU 2025](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf) **[S]** |
| SPP | Revenue neutrality, 2025 | \$290 million | Same **[S]** |
| ERCOT | RUC make-whole, 2025 | Over \$21 million; clawbacks \$4.5 million | Potomac 2025 ERCOT, PDF p. 99 **[S]** |

#### S13. PJM operating reserve credit and charge

**What it produces, who pays.** A make-whole credit for a resource that loses money following PJM. The DA credit is charged to cleared DA demand, DECs, UTC sinks and exports. The balancing credit goes either to deviations or to RT load plus exports, depending on why the unit ran. PJM's BORCA analysis makes that call.

**Formula.**

$$
DA\ OR\ Credit_{u,d}=\max\Big(\sum_hOffer^{DA}_{u,h}-\sum_hq^{DA}_{u,h}\lambda^{DA}_{u,h},\ 0\Big)
$$

$$
BOR\ Credit_{u,seg}=\max\Big(\sum_{i\in seg}Offer^{RT}_{u,i}-V^{DA}-V^{Bal}-C^{DA\,OR}-R^{SR}-R^{[[Non-Synchronized Reserve|NSR]]}-R^{Sec}+MRNO-C^{React},\ 0\Big)
$$

$$
DA\ OR\ Offset=\max(DA\ OR\ Target-BOR\ Target,\ 0)
$$

$$
Rate^{dev}_{r,d}=\frac{Credits^{dev}_{r,d}}{\sum_pDev_{p,r,d}},\qquad Charge^{dev}_{p,r,d}=Rate^{dev}_{r,d}\times Dev_{p,r,d}
$$

$$
Dev^W_{p,loc,h}=\frac{1}{12}\sum_i\Big|D^{DA}+DEC^{DA}+UTC^{DA}+X^{DA}-D^{RT}-X^{RT}-LR^{DA}\Big|_i
$$

$Offer$ is the start, no-load and energy offer (\$). $V^{DA}$ and $V^{Bal}$ are DA and [[Real-Time Market|balancing market]] value. $C^{DA\,OR}$ is the DA credit already paid. $R$ is reserve revenue above cost, by product. $MRNO$ is the Market Revenue Neutrality Offset and $C^{React}$ the reactive make-whole (all \$). $D$ is demand, $DEC$ decrements, $UTC$ UTCs at the sink, $X$ exports and $LR$ DA [[Demand Response|load response]] (MW). $seg$ is an operating segment, and $r$ is RTO, East or West. Withdrawal deviations are computed "separately for each zone, hub and interface", so long and short positions in the same zone net. H1 2026 rates (\$/MWh, mean of daily rates): RTO reliability 1.471; East reliability 0.036; RTO deviation 1.288; East deviation 0.958; West deviation 0.034; LOC 0.875; DD LOC 0.002.

**Source.** M28 Rev. 105 §5.2.1, §5.3.1-5.3.2.5, PDF pp. 47-53, 66-71 **[P]**. Monitor Q2 2026 Tables 4-13, 4-14 **[S]**.

**Across markets.** S15 to S20. PJM computes ten separate rates.

**Example (illustrative, HiGHS).** Unit A: 0-60 MW at \$20. B: 0-40 MW at \$35. C: 20-50 MW at \$50, no-load \$200/h, start \$1,000. DA demand 70, 90, 98, 80 MW: C stays off, cost \$8,230, LMP \$35 every hour. RT demand 72, 92, 112, 82 MW: C starts in hour 3 only, at its 20 MW minimum. A runs 60, B 32, C 20, and cost is \$10,430. With C fixed, B is marginal and the LMP is **\$35**. C earns $20\times35=\$700$ against a cost of $1{,}000+200+20\times50=\$2{,}200$, so its credit is **\$1,500**. Daily deviations: LSE-1 14, LSE-2 6, an INC 6 and an off-dispatch generator 4, total 30 MWh. The rate is **\$50.00/MWh**, giving \$700, \$300, \$300 and \$200. If BORCA calls it reliability, the same \$1,500 falls on 358 MWh of load and exports at **\$4.19/MWh**. The classification moves real money.

**Published data.** "Operating Reserve (Day-ahead)" and "(Balancing)" lines **[P]**. PJM `gen_specific_uplift_credit` **[L]**, covered earlier. Under [[18 CFR 35.28]], reports come at 20 days by zone and 90 days by resource.

**Turkish equivalent.** Fark Tutarı, the DAM side payment (T6). Same idea, with two limits: it covers GÖP only, and it is allocated by volume, never by deviation. Turkey has no RT commitment make-whole. An instructed unit receives the T2 energy payment, and start costs are not a settlement item.

#### S14. PJM LOC, fast-start uplift and the DA offset

**What it produces, who pays.** A credit for a unit held below its profitable output; see [[Lost Opportunity Cost]]. LOC goes to balancing deviations. Dispatch Differential LOC goes to RT load and exports.

**Formula.**

$$
LOC\ Credit_{u,i}=\max\Big(\frac{LOC\ Dev_{u,i}\times\lambda^{RT}_{u,i}-Total\ LOC\ Offer_{u,i}}{12},\ 0\Big)
$$

The Dispatch Differential form is in F12. $LOC\ Dev$ is the desired MW at the last offer minus actual MW.

**Source.** M28 Rev. 105 §5.2.6, §5.2.9, PDF pp. 56-61, 64-65 **[P]**. M11 §2.1, §2.7 **[P]**.

**Example (illustrative).** Hour 3 of S13, with C as a fast-start unit under [[Fast-Start Pricing|fast-start pricing]]. Composite offer $50+1{,}000/(50\times1)+200/50=\$74$. The pricing run dispatches A 60, B 40, C 12 at an LMP of \$74. C receives $20\times74=\$1{,}480$ and its make-whole falls to \$720. B is held at 32 MW but would want 40 MW at \$74. Pricing RAC is $40\times39=\$1{,}560$, dispatch RAC $32\times39=\$1{,}248$, and DDLOC **\$312**. Out-of-market payments total \$1,032, but every MWh in the hour now pays \$74 instead of \$35. LOC: a 40 MW cut, LMP \$62, offer \$45: \$56.67 per interval, **\$680.00** for the hour. Offset: DA target \$1,000, BOR target \$400, offset \$600, DA credit **\$400**.

**Published data.** Monitor categories "Lost Opportunity Cost" and "Dispatch Differential".

**Turkish equivalent.** See F12.

#### S15. MISO Revenue Sufficiency Guarantee

**What it produces, who pays.** Recovery of Total Production Cost for a unit MISO commits; see [[Revenue Sufficiency Guarantee]]. DA RSG goes to DA withdrawals. RT RSG goes to three buckets.

**Formula.**

$$
DA\_ASOF\_MWP=\max(\text{Total Production Cost}-DA\_RSG\_EN\_VAL\_TOTAL,\ 0)
$$

$$
RT\_ASOF\_MWP=\max(\text{Total Production Cost}-RT\_RSG\_EN\_VAL\_CP,\ 0)\times(\text{full payment criteria})
$$

$$
RT\_RSG\_DIST1\_HR=CMC\_DIST+DDC\_DIST+VLR\_DIST
$$

$$
MISO\_DDC\_RATE=\frac{DDC\_CREDIT}{\max(MISO\_DDC\_DEV\_VOL+[[System Headroom|HEADROOM]],\ ECON\_COM\_CAP\_VOL)},\qquad DDC\_DIST=DDC\_DEV\_VOL\times MISO\_DDC\_RATE
$$

CMC is the Constraint Management Charge, DDC the Day-Ahead Deviation and Headroom Charge, and VLR Voltage and Local Reliability. `DDC_DEV_VOL` is the Asset Owner's net positive deviation (MWh). `HEADROOM` is the maximum dispatch of RAC-committed units minus output and reserves (MWh). `ECON_COM_CAP_VOL` is economically committed capacity (MWh). Amounts are in \$. Since MS-OP-029 r61 (effective 2026-11-11, docket ER26-3755-000) the capacity deviation at the notification deadline uses the larger of two day-ahead sums, energy + regulation + spinning + supplemental or energy + short-term reserve, instead of adding all five. Settlements for earlier days keep the old sum.

**Source.** MS-OP-029 r61 B.11-B.12, D.14-D.15, PDF pp. 298-307 **[P]**. MS-OP-031 r51 §D.7, PDF p. 49 **[P]**.

**Across markets.** Netting is daily in DA and by Commitment Period in RT. RT RSG not collected in the first pass moves to a second pass, then to RNU by load ratio share.

**Example (illustrative).** DDC credit \$1,500, deviation 300 MWh, headroom 50, economic capacity 200: rate $1{,}500/\max(350,200)=$ **\$4.2857/MWh**. An Asset Owner with 30 MWh pays **\$128.57**.

**Published data.** `DA_RSG_MWP`, `RT_RSG_MWP`, `DA_RSG_DIST`, `RT_RSG_DIST1`, `MISO_DDC_RATE` **[P]**. A guessed public file name returned 404 **[L]**.

**Turkish equivalent.** Fark Tutarı for the DA part. Nothing for the RT part.

#### S16. MISO Price Volatility Make-Whole

**What it produces, who pays.** Protection for a resource that follows the 5-minute signal.

**Formula.**

$$
RT\_PV\_MWP\_HR=\sum_{Asset}\big[DA\_MAP\cdot PERF\_FCT\cdot RR\_FCT+RTORSGP\cdot PERF\_FCT\cdot RR\_FCT\big]
$$

`DA_MAP` is the sum of energy, regulation, spinning, supplemental, DRC, URC and STR contributions. It is capped at zero with MIN, because a payment is negative in MISO's sign. `RTORSGP` is revenue contributions minus cost, with the same cap. `PERF_FCT` is the eligible hourly share, given how closely the resource followed dispatch. It is 1 above a performance ratio of 80%, 0 below 20%, and linear between. `RR_FCT` is the time-weighted real-time ramp rate divided by the day-ahead ramp rate, held between 0 and 1. Both factors are 1 during a manual redispatch. Amounts are in \$.

**Source.** MS-OP-029 r61 D.16.3, PDF p. 322, effective 2026-11-11 **[P]**. Factors: MS-OP-031 r51 §D.8.3-D.8.4, PDF pp. 104-109, effective 2026-12-01 **[P]**, read 2026-12-28.

**Example (illustrative).** DA_MAP −\$400, RTORSGP 0, both factors 1: \$400 in MISO's sign. With PERF_FCT 0.75: \$300.

**Published data.** `RT_PV_MWP` is private. Its uplift sits inside RNU as `MISO_PV_MWP_UPLIFT`.

**Turkish equivalent.** None.

#### S17. ISO-NE NCPC

**What it produces, who pays.** DA and RT make-whole, [[Net Commitment Period Compensation]]. Allocation depends on the credit category.

**Formula.**

$$
DA\ NCPC_u=\max\Big(0,\ \sum_hCost^{\text{Energy and DA AS}}_{u,h}-\sum_h(\lambda^{DA}_h+FER\ Price_h)q_{u,h}-DA\ AS\ Revenue\Big)
$$

$$
RT\ Commitment\ NCPC=\max(0,\ Cost_{MinRun}-Rev_{MinRun})+\big[\max(0,\text{maximum net revenue})-\text{actual net revenue}\big]_{\text{after MinRun}}
$$

$FER\ Price$ is the Forecast Energy Requirement Price (\$/MWh), part of the Day-Ahead Price. Costs and revenues are in \$, $q$ in MWh.

**Source.** ISO-NE Appendix F §III.F.2.1.5-6, §III.F.2.2.2.5, §III.F.3.1.2, §III.F.3.2, effective 2026-11-01 **[P]**.

**Across markets.** Remaining DA NCPC goes by share of Day-Ahead Load Obligation, which includes DECs. The RT credit is split at Minimum Run Time. After that the unit is paid against its best stopping point. Several RT categories go to RT Load Obligation, local second contingency to §III.F.3.3, and the rest by share of absolute deviations.

**Example (illustrative).** Cost \$2,200, revenue \$700: NCPC **\$1,500**.

**Published data.** Zonal NCPC Report at 20 days, Resource-Specific NCPC Report at 90 days, Operator-Initiated Commitment Report (§III.F.4) **[P]**. Live `monthlyassetncpc`, covered earlier **[L]**.

**Turkish equivalent.** Fark Tutarı. The resource-level report has no EPTR counterpart.

#### S18. NYISO BPCG and DAMAP

**What it produces, who pays.** A daily guarantee of offered production cost, the [[Bid Production Cost Guarantee]], and a payment that protects the DA margin when NYISO moves a unit down, the [[Day-Ahead Margin Assurance Payment]].

**Formula.** DA BPCG:

$$
BPCG^{DA}_g=\max\Big(\sum_{h=1}^{N}\Big[\int_{MGH_{gh}}^{EH_{gh}}C_{gh}\,dE+MGC_{gh}MGH_{gh}+SUC_{gh}NSUH_{gh}-LBMP_{gh}EH_{gh}-NASR_{gh}\Big],\ 0\Big)
$$

DAMAP, for a unit scheduled to inject:

$$
DMAP_h=\max\Big(0,\ \sum_{i\in h}CDMAP_i\Big),\qquad CDMAP_i=CDMAP^{en}_i+\sum_pCDMAP^{res}_{ip}+CDMAP^{reg}_i
$$

$$
CDMAP^{en}_i=\Big[(DAS-LL_i)RTP_i-\int_{LL_i}^{DAS}DAB\,dq\Big]\frac{S_i}{3600}\quad\text{if }RTS_i<DAS
$$

$$
CDMAP^{en}_i=\min\Big\{\Big[(DAS-UL_i)RTP_i+\int_{DAS}^{UL_i}RTB\,dq\Big]\frac{S_i}{3600},\ 0\Big\}\quad\text{if }RTS_i\ge DAS
$$

$EH$ is DA energy and $MGH$ the minimum generation segment (MWh). $C$ is the incremental bid and $MGC$ the Minimum Generation Bid (\$/MWh). $SUC$ is the Start-Up Bid, $NSUH$ the number of starts, and $NASR$ net [[Ancillary Service|ancillary service]] revenue (\$). $DAS$ is the DA schedule, $RTS$ the RT schedule, $RTP$ the RT price, and $DAB$, $RTB$ the DA and RT bids. $EOP$ is the Economic Operating Point and $AE$ actual energy. $UL_i=\min(RTS_i,\max(AE_i,EOP_i))$. If $RTS_i<EOP_i$, $LL_i=\max(\min(\max(RTS_i,\min(AE_i,EOP_i)),DAS),0)$; otherwise $LL_i=\max(\min(RTS_i,\max(AE_i,EOP_i),DAS),0)$. The integral notation is our rendering, because the PDF text layer scrambles the layout. In BPCG, $EH$ as the upper and $MGH$ as the lower limit is confirmed from the text layer.

**Source.** NYISO MST Attachment C §18.2.2, PDF p. 607; Attachment J §25.1-25.3, effective 2025-10-31, ER26-1265-000 **[P]**. §25.4 and §25.5 limit the payment and were not read.

**Across markets.** The DA guarantee nets the whole day. RT BPCG carries eligibility rules by bid mode. DAMAP is the counterpart of PJM's DA LOC and MISO's DA_MAP.

**Example (illustrative).** BPCG: minimum generation \$1,000, no-load \$200, start \$1,000, revenue \$700, net AS \$100: $\max(2{,}200-700-100,0)=$ **\$1,400**. DAMAP with flat bids: DA 100 MW at \$40. Nine intervals moved down to 70 MW at RTP \$60: $(30\times60-30\times40)/12=+\$50.00$ each. Three intervals at 130 MW, RTP \$50, RT bid \$45: $\min(-30\times50+30\times45,0)/12=-\$12.50$ each. Hour $450-37.50=$ **\$412.50**.

**Published data.** Monitor categories DAM, RT and DAMAP **[S]**.

**Turkish equivalent.** Fark Tutarı. DAMAP has no counterpart: a plant instructed down pays $\min(\text{offer},SMF)$ or its own offer.

#### S19. SPP make-whole and its distribution

**What it produces, who pays.** A DA Make Whole Payment funded by DA load obligation, and a RUC Make Whole Payment funded by RTBM deviations.

**Formula.**

$$
\#\text{RtMwpDistHrlyAmt}=\text{RtMwpBaaDistRate}\times(\text{RtDevHrlyQty}+\text{RtDcTieMwpDistAdjHrlyQty})
$$

$$
\text{RtDevHrlyQty}=\text{RtNetSlDev}+\text{RtMinLimitDev}+\text{RtMaxLimitDev}+\text{RtOutageDev}+\text{RtStatusDev}+\text{RtRucScDev}+\text{RtRucCommitDev}+\text{RtURDDev}
$$

$$
\text{RtMwpBaaDistRate}=\frac{\sum\text{make-whole}-\text{local reliability payments}}{\sum\text{all Asset Owner RTBM MW deviations}}
$$

The eight terms are deviation MWh by type. A change in operating limits also counts as a deviation. The rate is in \$/MWh.

**Source.** SPP Guide 3.1 §2.6.12-13, §2.7.8, §2.7.10, 2026-09-18 **[P]**.

**Across markets.** Since [[SPP RTO West|RTO West]], rates are by [[Balancing Authority|balancing authority area]] (East, West) and carry a [[Direct Current Tie|DC tie]] adjustment.

**Example (partly real).** RUC make-whole was 54% of \$257 million in 2025, a daily average of \$380,219 **[S]**. On an **assumed** 400,000 MWh of daily deviations the rate is \$0.9505/MWh, and an Asset Owner with 1,500 MWh pays **\$1,425.82**.

**Published data.** `RtMwpDistHrlyAmt`, `DaMwpMpAmt` are private. Aggregates are in the [[Independent Market Monitor|MMU]] report.

**Turkish equivalent.** T6.

#### S20. ERCOT RUC, CAISO BCR and the netting window

**What it produces, who pays.** ERCOT's [[Reliability Unit Commitment|RUC]] guarantee and the clawback of excess revenue. ERCOT charges the cost first to QSEs short of capacity, and the rest to all QSEs by load ratio share **[S]**.

**Formula (structure only; the RUC section of the Protocols was not read).**

$$
\text{Make-whole}=\max(\text{Guarantee}-\text{Revenue},\ 0),\qquad\text{Clawback}=\max(\text{Revenue}-\text{Guarantee},\ 0)
$$

All terms in \$.

**Source.** Potomac 2025 ERCOT SOM, PDF pp. 99-102 **[S]**. [Notice M-C110525-01](https://www.ercot.com/services/comm/mkt_notices/M-C110525-01) says the `RUCCBFR` and `RUCCBFC` factors were removed and the clawback is 100% **[S]**. The two texts conflict on scope: one speaks of opt-out resources, the other of the whole charge. This was not resolved.

**Across markets.** No clawback was found in the PJM, MISO, SPP, NYISO or ISO-NE texts. The CAISO [[Bid Cost Recovery|BCR]] formula was not found. BPA gives only that WEIM uplifts are spread by metered demand, and the codes (6478, 64770, 67740, 69850) **[S]**.

**Example (illustrative).** Guarantee \$2,000. Revenue \$1,400: make-whole **\$600**. Revenue \$2,600: clawback **\$600**. The netting window changes the money. A unit costs \$2,200 and earns \$700 in the morning, and costs \$1,800 and earns \$2,800 in the evening. By commitment or segment (MISO RT, PJM balancing, ISO-NE MinRun, SPP RUC) it is paid \$1,500. With daily netting (NYISO DA, MISO DA) it is paid **\$500**.

**Published data.** Not verified for ERCOT.

**Turkish equivalent.** None. By symmetry, the nearest is YEKBED, the YEKDEM (renewable support scheme) difference payment, which can be negative (D10).

#### T6. Fark Tutarı

**What it produces, who pays.** The GÖP side payment for rounding, block and flexible orders. Sell-order uplift (SFT) falls on GÖP buyers by purchase share, buy-order uplift (AFT) on sellers by sales share, and the rounding residual (YFT) on both sides by volume.

**Formula.** The text defines the unit amount. The procedure's equations are images, so the form below is rebuilt from the defined terms:

$$
AOPTF=\frac{\sum PTF\times q}{\sum q},\qquad ÜFB_b=\max(P_b-AOPTF,\ 0),\qquad FT_i=SFT\times\frac{\text{Purchases}_i}{\sum\text{Purchases}}
$$

$AOPTF$ is the weighted PTF over the accepted hours (TL/MWh). $ÜFB$ is the unit amount that keeps producer surplus non-negative (TL/MWh). $P_b$ is the block's offer price, $q$ is MWh, and $FT_i$ is buyer $i$'s share (TL).

**Source.** DUY Art. 53/A **[P]**. [Procedures and Principles Art. 12](https://www.epias.com.tr/wp-content/uploads/2022/09/Gun-Oncesi-Piyasasi-Tekliflerinin-Yapisi-ve-Tekliflerin-Degerlendirilmes....docx) (2022 copy) **[P]**. [Fark Tutarı Procedure](https://www.epias.com.tr/wp-content/uploads/2019/08/Fark-Tutar%C4%B1-Prosed%C3%BCr%C3%BC_v2_09.08.2019.docx) **[P]**.

**Example (illustrative).** The T1 block: $3{,}150-3{,}050=100$ TL/MWh on 2,000 MWh, 200,000 TL. A buyer with 10% of GÖP purchases pays 20,000 TL.

**Published data.** `dam-diff`.

**US equivalent.** S13 to S20. Fark Tutarı applies only in GÖP and has no deviation-based allocation.

#### S21. Congestion rent and FTR funding

**What it produces, who pays.** The money load pays above what generators receive because of constraints, the [[Transmission Congestion|congestion]] rent. It goes to [[Financial Transmission Right|FTR]] holders in proportion to target allocations.

**Formula.**

$$
CR_h=\sum_n(W_{n,h}-I_{n,h})\,\pi^C_{n,h}=\sum_k\mu_{k,h}F^{\max}_k,\qquad TA_{f,h}=Q_f\,(\pi^C_{sink,h}-\pi^C_{source,h})
$$

$$
Credit_{f,h}=\begin{cases}TA_{f,h}&\sum TA^{+}\le CR_h\\TA_{f,h}\times CR_h/\sum TA^{+}&\sum TA^{+}>CR_h\end{cases},\qquad Excess_h=\max\Big(CR_h-\sum TA^{+},\ 0\Big)
$$

$W$ and $I$ are withdrawal and injection (MWh). $\pi^C$ is the congestion component (\$/MWh). $\mu_k$ is the shadow price (\$/MWh) and $F^{\max}_k$ the limit (MW). $Q_f$ is the FTR quantity (MW) and $TA$ the [[Target Allocation|target allocation]] (\$). The second equality holds for lossless dispatch that respects the limits.

**Source.** M28 Rev. 105 §8.1, §8.4, §8.4.2-8.4.4, PDF pp. 92, 97-100 **[P]**.

**Across markets.**

| ISO | Rent goes to | Shortfall | Surplus |
|---|---|---|---|
| PJM | FTR holders, hourly, pro rata | Pro rata within the hour; Congestion Credit Deficiency carried; any year-end remainder is uplift to FTR holders | Five stages: month, prior months, carry-forward, ARR shortfall, ARR holders **[P]** |
| MISO | `FTR_HR_ALC`, then monthly and annual allocation | `FTR_GUL` uplift, `FTR_FFG` full funding guarantee | Excess congestion fund **[P]** |
| SPP | TCR holders, fully funded within the hour | Daily pro rata uplift to TCR holders | Carried to month end, then the ARR path **[P]** |
| NYISO | TCC holders; Net Congestion Rents = Rents − TCC Payments − O/R-t-S and U/D (Formula [[N-1 Criterion\|N-1]]) | Same formula | Net rent monthly to Transmission Owners ([OATT Att. N](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf)) **[P]** |
| ISO-NE | FTR holders, **monthly**, DA plus RT Congestion Revenue | Pro rata within the month | Carried to year end (MR1 III.5.2.5-6) **[P]** |
| ERCOT, CAISO | Not verified | | |

**Example (illustrative, HiGHS).** Three buses with equal reactance. G1 at bus 1, \$20, 400 MW. G2 at bus 2, \$45, 300 MW. Load of 300 MW at bus 3. Line 1-3 has a 120 MW limit, with shift factors 2/3 and 1/3. Dispatch is G1 60 and G2 240 MW, with $\mu=\$75$. LMPs are 20, 45 and 70. Load pays \$21,000, generators receive $60\times20+240\times45=\$12{,}000$, and the rent is **\$9,000** $=75\times120$. A feasible FTR book: 100 MW 1→3 (\$5,000) and 80 MW 2→3 (\$2,000). Line flow is 93.3 MW, the total \$7,000 is fully funded, and **\$2,000 is surplus**. An oversold book: 150 MW 1→3 and 120 MW 2→3. Flow is 140 MW, targets total \$10,500, the ratio is 0.8571, and credits are **\$6,428.57** and **\$2,571.43**. Selling more FTRs than the network can carry is the source of underfunding (see [[FTR Payout Ratio]]).

**Published data.** PJM "Transmission Congestion" lines; MISO `FTR_HR_ALC`, `FTR_FFG`, `FTR_GUL`; SPP `TcrFundHrlyAmt`, `TcrUpliftDlyAmt` **[P]**. Binding constraints are public.

**Turkish equivalent.** No rent and no FTRs. `congestion-cost` is covered in S22.

#### S22. Balancing congestion and the Turkish alternative

**What it produces, who pays.** The change in rent between DA and RT. In PJM it is charged to RT load plus exports.

**Formula.**

$$
BC_i=\sum_n\Big[\frac{(W^{RT}_{n,i}-W^{DA}_n)-(I^{RT}_{n,i}-I^{DA}_n)}{12}\Big]\pi^{C,RT}_{n,i}+\text{explicit}+\text{inadvertent}+JOA+\text{pseudo-tie refund}
$$

Quantities in MW, prices in \$/MWh, result in \$.

**Source.** M28 Rev. 105 §8.2.1, §8.4.5-6, PDF pp. 92-95, 100-101 **[P]**.

**Across markets.** ISO-NE adds RT Congestion Revenue to the same monthly FTR pool, so an RT shortfall reduces FTR payouts. PJM shields FTR holders from RT shortfalls. In MISO, `MISO_RT_HR_CG_FND` feeds [[Revenue Adequacy|FTR funding]]. So an FTR valuation model cannot be carried from one ISO to another.

**Example (illustrative).** The S21 network, with the line derated to 110 MW in RT. G1 runs 30 and G2 270 MW, and LMPs do not change. Balancing to generators is $-30\times20+30\times45=+\$750$. RT rent is \$8,250, \$750 below DA. PJM charges this to 300 MWh at **\$2.50/MWh**.

Turkey on the same network: all 300 MW clear at bus 1 at a \$20 PTF. TEİAŞ (the transmission system operator) moves 240 MW to bus 2, with an up price of \$45 and down price of \$20. The tag-1 (constraint) instruction cost is $240\times25=$ **\$6,000**. Consumers pay $6{,}000+6{,}000=\$12{,}000$. On the nodal side, \$21,000 gross less the \$9,000 returned through ARRs and FTRs is also **\$12,000**. The physical cost is the same. What changes is who sees the \$75/MWh shadow price and who owns the rent.

**Published data.** "Transmission Congestion (Balancing)" **[P]**.

**Turkish equivalent.** The tag-1 instruction cost, `congestion-cost`, flows into SBDT (T7).

#### S23. Marginal loss surplus refund

**What it produces, who pays.** The surplus from pricing losses at the margin; see [[Marginal Loss Component]]. It goes back to load and exports in PJM, to loss pools in MISO and SPP, and to Marginal Loss Revenue Load Obligation in ISO-NE.

**Formula.** Two buses, quadratic losses, no constraint, and the PJM and MISO refunds:

$$
\lambda_A=\lambda_B(1-2rf),\qquad Surplus=L_B\lambda_B-\sum_gq_g\lambda_g=rf^2\lambda_B
$$

$$
Credit_{p,h}=TotalLossCharges_h\times\frac{Load_{p,h}+Exports_{p,h}}{\text{Total Load}_h+Exports_h}
$$

$$
RT\_LOSS\_DIST\_HR=\sum_{assets}(MISO\_LOSS\_SURPLUS\times LP\_FCT\times LP\_LRS\_FCT)
$$

$$
LP\_FCT=\frac{LP\_LOSS\_MLC}{MISO\_LOSS\_MLC},\quad LP\_LRS\_FCT=\frac{WDR\_MTR}{LP\_WDR\_MTR},\quad LP\_LOSS\_MLC=\min\Big(\sum_{LP}MLC\_ASSET+IMPORT\_LOSS\_FCT,\ 0\Big)
$$

$r$ is the line resistance term (1/MW) and $f$ the flow (MW). $L_B$ is load at bus B (MWh), $q_g$ generator output and $\lambda$ the LMP (\$/MWh). `RT_OCL` is over-collected losses (\$). `WDR_MTR` is metered withdrawal (MWh). $MLC\_ASSET=(SCLD\_GEN-WDR\_MTR)\times RT\_LMP\_LS$.

**Source.** M28 Rev. 105 §9.4, p. 110 **[P]**. MS-OP-029 r61 D.2, pp. 194-202 **[P]**. SPP Guide §2.7.20 **[P]**. MR1 III.3.2.1(j)-(m) **[P]**.

**Across markets.** PJM has one pool. MISO uses a pool factor, then load ratio. SPP has Settlement Area pools plus a BA pool for hubs and external interfaces. NYISO calls it "Residual Loss Payment". In ISO-NE a participant can assign a bilateral transaction to this obligation.

**Example (illustrative, exact KKT).** G_A costs $20a+0.01a^2$ and G_B $30b+0.01b^2$. Load is 1,000 MW at B, and losses are $5\times10^{-5}a^2$. G_A runs 698.43 MW and G_B 325.96 MW. Losses are 24.39 MWh: 3.49% on average, 6.98% at the margin. LMP_B is \$36.5192 and LMP_A \$33.9686. Load pays \$36,519.21, generators receive \$35,628.50, and the surplus is **\$890.71**, equal to $24.39\times36.5192$. PJM refunds \$0.8907/MWh: \$534.43 to a 600 MWh LSE, \$267.21 to a 300 MWh LSE and \$89.07 to a 100 MWh export. MISO, with pool factors 0.75 and 0.25 and the first pool split 60/40 by withdrawals: \$400.82, \$267.21 and \$222.68.

**Published data.** "Transmission Losses credits", `RT_LOSS_DIST`, `LP_FCT` **[P]**.

**Turkish equivalent.** İSKK, the transmission loss coefficient, is a quantity factor. It does not price at the margin and creates no surplus.

#### S24. Revenue neutrality and residuals

**What it produces, who pays.** Whatever is left after everything else. The ISO closes every period at zero; see [[Revenue Neutrality Uplift]].

**Formula.**

$$
Residual_{c,h}=(CustomerPayments_h-ISOPayments_h)\times\frac{WithdrawalUnits_{c,h}}{TotalWithdrawalUnits_h}
$$

$$
\#\text{RtRnuSppDistRate}_d=\frac{\text{RtRnuSppDlyAmt}_d}{\text{RtSppDlyQty}_d},\qquad\#\text{RtRnuHrlyAmt}_{a,s,h}=\Big(Rate_d\times\sum_b\text{RtSlHrlyQty}_{a,s,b,h}\Big)(-1)
$$

$$
MISO\_DA\_RI=MISO\_DA\_EC+DA\_FIN\_LS\_HR-DA\_OCL-MISO\_DA\_CC
$$

$$
MISO\_RT\_RI=MISO\_RT\_EC+RT\_FIN\_LS\_HR-RT\_OCL-DA\_OCL-MISO\_RT\_CC+MISO\_NI\_HR
$$

The first is NYISO (hourly; positive means paid to the customer). The second is SPP (daily). The third and fourth are MISO. EC is total energy charges, CC congestion, OCL over-collected losses, FIN_LS financial schedule losses and NI net inadvertent (all \$). SPP's `RtSlHrlyQty` counts generation, load, interchange and virtual MWh as positive.

**Source.** NYISO [[Open Access Transmission Tariff|OATT]] §6.1.8 Rate Schedule 1 **[P]**. SPP Guide §2.10, p. 784 **[P]**. MS-OP-029 r61 D.13, pp. 253-262 **[P]**.

**Across markets.** SPP's base is all market activity, MISO's RNU uses load ratio share, NYISO uses Withdrawal Billing Units. No general residual line was found in PJM. ERCOT's RENA formula was not verified.

**Example (illustrative).** A NYISO hour: customers paid \$4,250,000 and Suppliers received \$4,180,000, a residual of \$70,000. A customer with 120,000 of 600,000 MWh receives **\$14,000**. An SPP day: −\$800,000 over 40,000,000 MWh of activity, a rate of −\$0.02. An Asset Owner with 250,000 MWh pays **\$5,000**.

**Published data.** MISO `RT_RNU`, SPP `RtRnuHrlyAmt`, NYISO Rate Schedule 1 **[P]**.

**Turkish equivalent.** T7.

#### T7. Zero balance adjustment amount

**What it produces, who pays.** SBDT, the monthly amount that keeps the market operator from making a profit or a loss. A shortfall is TEİAŞ's debt, a surplus its receivable (Art. 113).

**Formula.** DUY equation (21):

$$
SBDT=\sum(KEYATT-KEYALT)-\sum EDT+\sum KÜPST
$$

$KEYATT$ and $KEYALT$ are the accepted down and up instruction amounts (TL), tags 0 and 1 only. $EDT$ is read here as the balance-responsible parties' net receivable. That sign reading is ours.

**Source.** [RG 31027](https://www.resmigazete.gov.tr/eskiler/2020/02/20200202-1.htm), DUY Art. 113 **[P]**.

**Example (illustrative).** KEYATT 1.0 million, KEYALT 1.5 million, ΣEDT −0.8 million, ΣKÜPST 0.1 million: $(1.0-1.5)+0.8+0.1=+0.4$ million TL, collected by TEİAŞ.

**Published data.** `zero-balance`.

**US equivalent.** S24. SBDT folds all of the US residual layers into one monthly number. Congestion, the wedge and KÜPST all net here and cannot be separated by category.

#### S25. Calendar and resettlement

**What it produces, who pays.** The recalculated amount for an operating day. Only the difference is billed.

**Formula.**

$$
Incremental_v=Amount_v-Amount_{v-1},\qquad\text{Meter Correction Charge}=\text{Tie MWh}\times\bar\lambda^{\text{load-weighted}}+\text{Gen MWh}\times\bar\lambda^{\text{gen-weighted}}
$$

$v$ is the statement version. $\bar\lambda$ is the monthly weighted RT LMP (\$/MWh). The load-weighted one is RTO-wide, the generation-weighted one specific to the pnode.

**Source and differences across markets.**

| ISO | Meter | First cash | Statements | Final limit |
|---|---|---|---|---|
| PJM | InSchedule and Power Meter daily | Weekly bill on Tuesday, due in three days | Monthly bill on business day 5; load reconciliation two months later | Meter errors two years after measurement **[P]** |
| MISO | Final before S105 | Billed at S7 | S7, S14, S55, S105 | Disputes 120 days, resettlement one year **[P]** |
| SPP | Noon on day 4 for S7, day 48 for S53, day 110 for S120 | Weekly | S7, S53, S120; R-statements | Resettlement 330 days, tariff 365 days **[P]** |
| NYISO | Generator and tie 55 days plus 5; LSE day 70 | Weekly and monthly | Advisory on day 90, corrected invoice around day 120 | Five-month review window **[P]** |
| ISO-NE | Correction Limit 101 days after month end | Not read | [[Data Reconciliation]], Requested Billing Adjustment | III.3.7(f) **[P]** |
| ERCOT | True-Up needs interval meter data: 99% of the ESI IDs with a BUSIDRRQ profile, and 90% at each meter reading entity with at least 20 of them | DA statement and invoice on business day 2; payment on the second bank business day after the invoice | RT Initial on day 5, Final on day 55, True-Up on day 180 (or the next business day) | True-Up by day 365 at the latest **[P]** |
| CAISO | Submission by T+7B (BPA, 2022) **[S]**; generation data missing at T+9B is replaced by expected energy | Invoice every Wednesday, due 4 business days later | T+9B and T+70B always; T+11M, T+21M, T+24M (234, 446, 512 business days) if necessary | After T+24M only the Governing Board or FERC **[P]** |

Sources: M29 §1.1, M28 §3.9, §12.1; [BPM-005 r29](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) §2, §2.20.5, effective 2026-07-12; SPP v121 §4.5.11-12; MST §7.2, §7.4.1; MR1 III.3.6-3.7. ERCOT: [Section 9](https://www.ercot.com/files/docs/2023/06/01/09-120126_Nodal.docx), text of 2026-12-01, pp. 9-5 to 9-20; a day is a calendar day unless the text says otherwise. CAISO: [Section 11](https://www.caiso.com/documents/section-11-california-iso-settlements-and-billing-as-of-jul-22-2026.pdf) 11.29.7.1 and 11.29.10, text of 2026-07-22, PDF pp. 169-173 and 189-190. Both were read on 2026-12-28. The T+3B to T+36M list that BPA showed in 2018 applies only to trading days of 2018-2020 (11.29.7.4).

**Example (illustrative).** A 100 MW hour at \$40.00 in MISO. S7: 96.0 MWh, \$3,840.00. S14: unchanged, increment \$0. S55: 99.0 MWh, increment +\$120.00. S105: 98.5 MWh, increment **−\$20.00**. A PJM meter correction: tie +12 MWh at \$41.20 and generation −4 MWh at \$38.75: $494.40-155.00=$ **\$339.40**.

**Published data.** Statement versions are private. Prices can change too: `rt_lmp_prelim`, `rt_lmp_final`, `rt_unverified_fivemin_lmps`. ERCOT prices become final on the second business day after the operating day: DA at 10:00 ([§4.5.2(6)](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx), p. 4-93), RT at 16:00 ([§6.3(7)](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx)) **[P]**. After that, a change is up to the ERCOT Board.

**Turkish equivalent.** Preliminary notice on the 11th of the month, final on the 15th (Art. 132/A). Objections within 60 days (Art. 133(1)), going back 12 billing periods (Art. 133(5),(7)). GDDK, the retroactive adjustment, recalculates the month (Art. 134). Turkey pays once a month on one calculation. The US pays weekly on estimates and then corrects, so a [[Extract Transform Load Pipeline|data pipeline]] must version by statement.

#### S26. PJM load reconciliation

**What it produces, who pays.** The true-up of an LSE's estimated hourly load to the meter, two months later.

**Formula.**

$$
R^{E}_h=\frac{\Delta kWh_h}{1{,}000}(1-\phi_h)\,\pi^{E,RT}_h,\quad R^{C}_h=\frac{\Delta kWh_h}{1{,}000}(1-\phi_h)\,\pi^{C,RT}_h,\quad R^{L}_h=\frac{\Delta kWh_h}{1{,}000}(1-\phi_h)\,\pi^{L,RT}_h
$$

$\Delta kWh$ is the scheduled minus metered difference (kWh). $\phi$ is the EDC loss factor (dimensionless). $\pi^{E,RT}$, $\pi^{C,RT}$ and $\pi^{L,RT}$ are the hourly RT system energy, congestion and loss prices (\$/MWh). $R$ is in \$.

**Source.** M28 §3.4, §3.9, PDF pp. 24, 29 **[P]** for energy. The congestion and loss terms are our inference from the same lag in §8.3 and §9.3 and the §3.9 [[Pattern Energy|pattern]].

**Across markets.** MISO and SPP do this inside S55, S105 or S120. PJM uses a separate line and prices the MWh difference at the system energy price.

**Example (illustrative).** Δ 2,000 kWh, $\phi=0.02$, energy \$48.00, congestion \$6.00, loss \$1.50: 1.96 MWh; **\$94.08**, \$11.76 and \$2.94, total \$108.78.

**Published data.** Prices are public, the reconciliation is private. Line: Load Reconciliation.

**Turkish equivalent.** GDDK. Turkey recalculates the month. PJM prices only the MWh difference.

#### S27. Why the US does not use k

Inside an RTO the RT LMP already is the marginal cost of a deviation. [[FERC Order 890|Order 890]] ¶670 says so ([Order 890](https://www.govinfo.gov/content/pkg/FR-2007-03-15/pdf/E7-3636.pdf)): "LMP-based markets can provide an efficient and nondiscriminatory means of settling imbalances" **[P]**. The coefficient is not dead in the US. It lives on outside RTOs, in pro forma OATT Schedules 4 and 9:

| Band | Share of schedule | Settlement |
|---|---|---|
| 1 | Up to 1.5%, or 2 MW if larger | 100% of incremental or decremental cost, netted monthly |
| 2 | 1.5% to 7.5%, or 2 to 10 MW | 110% of incremental cost when under-scheduled, 90% of decremental cost when over-scheduled |
| 3 | Above 7.5% or above 10 MW | 125% and 75% |

$$
P^{-}=c^{inc}\times\{1.00;\ 1.10;\ 1.25\},\qquad P^{+}=c^{dec}\times\{1.00;\ 0.90;\ 0.75\}
$$

$c^{inc}$ and $c^{dec}$ are the incremental and decremental cost references (\$/MWh). In Turkish notation, $1+k$ is 1.10 or 1.25 and $1-l$ is 0.90 or 0.75. Both rules scale a cost reference by a fixed coefficient. The Turkish k varies with direction, the Order 890 coefficient with size. Intermittent resources are exempt from band 3 and pay band 2 instead (¶636, ¶663-667). NYISO OATT Schedule 4 keeps the service name, with no coefficient (§6.4.1) **[P]**.

US counterparts of what k does in Turkey (our mapping): the [[Day-Ahead to Real-Time Spread|DA-RT spread]] keeps self-balancing cheap; deviation uplift rates cover system cost; S8 to S11 deter plan errors; S24 keeps the operator neutral. Applying k to virtuals would hit exactly the position that brings prices together ([[Price Convergence]]).

### Reserves and scarcity: the same MW cannot be sold twice

This chapter rests on the [reserves research note](../../data/research_notes/EPTR%20benzeri%20ABD%20veri%20sistemleri/12-calc-reserves-scarcity-as.md) and on [calculation audit A](../../data/research_notes/EPTR%20benzeri%20ABD%20veri%20sistemleri/17-verification-calc-a.md), which corrects it. Parameters are as of 2026-11-01, and the illustrative calculations below were rerun during the report's recovery. Evidence tags: **[P]** is a primary text read during the earlier research (law, tariff, manual, operator file); it does not mean every tariff was downloaded again in this round. **[S]** is a secondary source (client code, vendor text, press, a market monitor's summary). **[L]** is a live read-only test made by the research team. Unless stated otherwise, the optimization equations are reduced models that explain the tariff, not the operator's production formulation.

#### R1. The old ERCOT ORDC: a probability added on top of the price

The [[Operating Reserve Demand Curve]] (ORDC) priced online and offline reserve alongside energy. A generator selling energy collected the online adder inside the LMP; a QSE (qualified scheduling entity) long on reserve collected it through the AS imbalance settlement. The formula below is the historical one from the 2013 ERCOT/Hogan study. It is not a complete copy of the production parameters in force through the end of 2025.

$$
\pi_j(R)=\begin{cases}1-\Phi((R-X-\mu_j)/\sigma_j)&R\ge X\\1&R<X\end{cases},\quad
\mu_S=0.5\mu,\quad\sigma_S=\sigma/\sqrt2,\quad\mu_{NS}=\mu,\quad\sigma_{NS}=\sigma
$$

$$
v=VOLL-\lambda,\qquad P_{NS}=0.5\,v\,\pi_{NS}(R_{SNS}),\qquad
P_S=0.5\,v\,\pi_S(R_S)+P_{NS}
$$

$R_S$ is online reserve; $R_{SNS}$ is online reserve plus offline reserve that can arrive within 30 minutes; $X$ is the minimum contingency level; $\mu,\sigma$ are the mean and standard deviation of the reserve forecast error. All are in MW. $\Phi$ is the standard normal distribution function. $VOLL$ (the [[Value of Lost Load]]), $\lambda$ (system lambda), $P_S$ and $P_{NS}$ are in \$/MWh. The 0.5 weights split the hour into two half-hours. Subtracting lambda in $v$ keeps the energy price at VOLL when both probabilities equal 1.

**Source.** [ERCOT/Hogan, 2013-03-21, pp. 8, 17 and 27](https://lmpmarketdesign.com/papers/Back_Cast_of_Interim_Solution_B_Improve_Real_Time_Scarcity_Pricing_Whitepaper.pdf) **[P]**. Later values, confirmed 2026-12-28: $X=3{,}000$ MW and VOLL \$5,000 from 2022-01-01, and a [[Loss of Load Probability|LOLP]] mean shifted by $0.5\sigma$ in two steps, in 2019 and 2020 ([ERCOT 2026 biennial report, PDF p. 54](https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf) **[P]**). ERCOT plots the last seasonal $\mu,\sigma$ but prints no numbers. The example mixes a 2013 $\mu,\sigma$ with $X=2{,}000$ and VOLL \$5,000, which never applied together.

**Example.** Historical $\mu=-270.54$, $\sigma=1{,}284.96$; illustrative $X=2{,}000$, $VOLL=5{,}000$, $\lambda=60$, $R_S=4{,}000$, $R_{SNS}=4{,}800$. Then $v=4{,}940$, $\pi_{NS}=0.00843$, $\pi_S=0.00939$; $P_{NS}=20.83$, $P_S=44.01$, and the energy price is **\$104.01/MWh**. Twenty MW of long reserve is worth about **\$220.06** for 15 minutes. Round only at the end.

**Data and Turkey.** Historical [[Carbon Removal|CDR]] fields are `SystemLambda`, `RTORPA`, `RTOFFPA`, `RTOLCAP`, `RTOFFCAP`, `RTORDPA`, in report 13221. Do not assume they match the current API schema. Turkey has no counterpart that adds a probability-based reserve price into PTF (the day-ahead clearing price) or SMF (the system marginal price of the balancing market).

#### R2. RTC+B: the ASDC price moves inside the optimization

[The ERCOT IMM 2025 report, Appendix A](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) says [[Real-Time Co-Optimization]] removed the ORDC adder on 2025-12-05 and that [[Ancillary Service Demand Curve|ancillary service demand curves]] (ASDCs) replaced it **[S]**. The curve itself is in [Nodal Protocols Section 4](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx), 4.4.12, pp. 4-80 to 4-84, text of 2026-12-01, read 2026-12-28 **[P]**. With a demand curve $D_p(q)$ for each product and $Q_p$ the reserve procured of that product, the economic model is:

$$
\min\left[\sum_i c_i g_i+\sum_{i,p}o_{ip}r_{ip}-\sum_p\int_0^{Q_p}D_p(q)\,dq\right],\quad
\sum_i g_i=L,\quad\sum_i r_{ip}=Q_p,\quad g_i+\sum_p r_{ip}\le\bar P_i
$$

$g,r,Q,L,\bar P$ are in MW, $c$ in \$/MWh, $o$ and $D$ in \$/MW-h. Over one hour the objective is in dollars; in a five-minute interval every cost scales by 1/12. Load pays the energy and AS cost; providers receive the award. Above 3,000 MW the up-reserve curves together equal the AORDC. That is not a rule for summing each product's prices at the same MW: each MW step of the AORDC belongs to one product. For total up-reserve $R$:

$$
AORDC(R)=\begin{cases}VOLL&R<3{,}000\\\left[1-\Phi\left(\dfrac{R-3{,}000-\mu^*}{\sigma^*}\right)\right]VOLL&R\ge3{,}000\end{cases}
$$

$\mu^*=675$ and $\sigma^*=1{,}524$ MW at a VOLL of \$5,000; 532 and 1,634 at \$2,000 ([ERCOT parameter file, 2025-09-22](https://www.ercot.com/files/docs/2025/09/22/Aggregate-Operating-Reserve-Demand-Curve-AORDC-Regression-Fit-Parameters-for-RTC-B-Go-Live.xlsx) **[P]**).

| $R$, MW | 3,000 | 4,000 | 5,000 | 6,000 | 7,000 | 8,000 | 9,000 | 10,000 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| VOLL \$5,000 | 3,355.43 | 2,077.82 | 961.54 | 317.78 | 72.82 | 11.35 | 1.19 | 0.08 |
| VOLL \$2,000 | 1,255.26 | 774.56 | 368.97 | 130.94 | 33.80 | 6.25 | 0.82 | 0.08 |

Every step left after the AS Plan goes to Non-Spin until the price falls to \$0.01, at 10,702 MW (10,749 at a VOLL of \$2,000). The \$15/MW-h floor covers only the part of each curve that serves the AS Plan. System Lambda and the reserve prices are capped at VOLL; a bus LMP above VOLL becomes the greater of VOLL and LMP − (System Lambda − VOLL) ([Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), 6.5.7.3(14)(d) **[P]**). Corrected 2026-12-28: the monitor's 10,000 MW is a filter in the fit, not the end of the curve.

**Example.** Illustrative energy blocks: 50,000 MW at \$25, 8,000 at \$60, 1,500 at \$300, 500 at \$1,000. Reserve is one aggregate product priced on the AORDC at a VOLL of \$5,000, with an illustrative AS Plan of 8,600 MW. At 51,800 MW of load the joint solution holds 8,200 MW of reserve at the \$15 floor, and the LMP is **\$75**. At 53,800 MW it dispatches 50,000 and 3,800 MW of energy and holds 6,200 MW of reserve at \$243.89, so the LMP is **\$303.89**. At 59,400 MW it holds 600 MW at \$5,000. The marginal offer of \$300 would give \$5,300, and the cap makes it **\$5,000**. Corrected 2026-12-28; the earlier version used an invented stepped curve. These are not ERCOT price forecasts.

**Data.** Reports found in client code during the research: 24893 (`ASType`, `DemandCurvePoint`, `Quantity`, `Price`, `RepeatedHourFlag`), and 24891 and 24898 for the RT MCPC **[S]**. The files themselves could not be read. Turkey's separate PFK/SFK (primary and secondary frequency control) tenders do not pass a price into PTF through a shared capacity constraint like this.

#### R3. Two AS settlements and RDPA

The real-time Reg-Up amount of a QSE for one 15-minute interval, in dollars, positive when the QSE pays ([Nodal Protocols Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), 6.7.2.2, p. 6-323, text of 2026-12-01, read 2026-12-28 **[P]**):

$$
RTRUIMBAMT_q=-\left[\sum_r\left(RTRUREV_{q,r}-\tfrac14PCRUR_{r,q}P\right)-\tfrac14DASARUQ_qP+\tfrac14(RUTP_q-RUTS_q)P\right]
$$

$$
RTRUREV_{q,r}=\tfrac14RTRUAWD_{q,r}\,RTMCPCRUR_{q,r},\qquad P=\sum_yRNWF_y(RTMCPCRUS_y+RTRDPARUS_y)
$$

$P$ is the 15-minute Reg-Up price in \$/MW-h: each SCED interval's MCPC plus its deployment adder, weighted by the interval's share of time ($RNWF$). $RTRUAWD$ and $PCRUR$ are the real-time and day-ahead awards of resource $r$, $DASARUQ$ the self-arranged quantity, $RUTP$ and $RUTS$ trades bought and sold, all in MW. $RTMCPCRUR$ is the same price weighted by award. For a plain resource award this is $\tfrac14(Q^{RT}-Q^{DA})P$ received. Reg-Down, [[Responsive Reserve Service|RRS]], Non-Spin and [[ERCOT Contingency Reserve Service|ECRS]] use the same form (6.7.2.3 to 6.7.2.6). A day-ahead award with no resource behind it is charged back in full. Load carries the net by load ratio share (6.7.3, p. 6-343). The day-ahead leg, award times day-ahead MCPC, rests on [IMM Appendix A, p. A-4](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) **[S]**.

The [[Reliability Deployment Price Adder]] (RDPA) is the price of the pricing run minus the price of the dispatch, when that is positive (6.5.7.3.1(2)(o) and (p) **[P]**). During [[Firm Load Shed|firm load shed]] under [[Energy Emergency Alert|EEA]] Level 3 it is VOLL minus the SCED price. Corrected 2026-12-28; the earlier version gave a simplified hourly formula and an unverified sign.

Example: 50 MW day-ahead, 40 MW real-time, at the IMM's [[Regulation Up and Regulation Down|Reg-Up]] averages for 2025-12-05 through 2026-02 of \$3.57 and \$1.20. The day-ahead credit is \$178.50. Each interval charges $-(12.00-15.00)=\$3.00$, so \$12.00 for the hour, and $178.50-12.00=$ **\$166.50/h**. This is an illustrative position priced at average prices, not the settlement of a real hour. Turkey's reserve products have no real-time buy-back leg like this.

#### R4. PJM's nested reserves and their caps

[[Synchronized Reserve]] also counts toward the primary and 30-minute requirements, so the price of the higher-quality product carries the duals of more than one constraint:

$$
SR^{rel}=k_t\,LSC,\quad PR^{rel}=1.5\,SR^{rel},\quad M30^{rel}=\max(PR^{rel},3{,}000,G^{largest})
$$

$$
D_s(q)=\begin{cases}850&q\le s^{rel}\\300&s^{rel}<q\le s^{rel}+190+a\\0&\text{otherwise}\end{cases}
$$

$$
SecRMCP=\pi_{30},\quad NSRMCP=\min(\pi_{30}+\pi_{PR},1{,}275),\quad
SRMCP=\min(\pi_{30}+\pi_{PR}+\pi_{SR},1{,}700)
$$

$LSC$ is the largest single contingency, $G^{largest}$ the largest gas contingency, $a$ the additional heavy-load reserve; all in MW. $s$ is each of the three requirements; $\pi$ is the dual of the matching constraint in \$/MW-h. Source: [M11 Rev.138, 2026-12-01, §2.8–2.9, §4.3–4.4.5](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf) **[P]**. The multiplier $k_t=1.20$ dates from 2026-01-09 and is an operating setting taken from [IMM Q2 2026 §10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf) **[S]**; the manual's table states a single LSC. M11 also contains a "greater of" sentence on how locational prices stack; the simple RTO cap is shown here.

**Example.** With LSC 1,210 MW and the 1.20 multiplier, SR is 1,452, PR 2,178 and M30 3,000 MW. If $\pi_{SR}=850$, $\pi_{PR}=850$ and $\pi_{30}=300$, raw sync is 2,000, capped sync **1,700**, non-sync **1,150**, secondary **300**. With a marginal energy offer of \$35 and a zero AS offer, the energy component is **\$2,035/MWh**: the caps limit what reserve is paid, not LMP ([PJM, 2023-03-07, pp.4-6](https://www.pjm.com/-/media/DotCom/markets-ops/energy/real-time/reserve-shortage-pricing-paper.pdf) **[P]**). Corrected 2026-12-28 from \$1,735. A five-minute payment for 100 MW of sync is $100\times1{,}700/12=$ **\$14,166.67**. The \$2,000 energy offer cap plus \$1,700 gives \$3,700 in the system energy component; the node's congestion and loss are added on top. PJM applies the \$3,700 ceiling to the result of the pricing run (LPC), outside the optimization ([IMM Q3 2026 §3, PDF p.130](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec3.pdf) **[S]**, read 2026-12-28). M11's "greater of" sentence does not lift the reserve caps: the tariff states them without it ([OA Schedule 1, §3.2.3A(d), .001(c), .01(d)](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf) **[P]**, read 2026-12-28).

**Settlement.** [M28 Rev.105, §6.2–6.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) **[P]**:

$$
C^{DA}=Q^{DA}SRMCP^{DA},\quad C^{Bal}_i=(Q^{cap}_i-Q^{DA})\,SRMCP_i^{RT}/12
$$

$$
Q_i^{cap}=\min\{Q_i^{RT},\max[\min(EcoMax,SRMax)-MW_i^{RT},0]\}
$$

In an interval without an event, payment is limited to actual headroom. Day-ahead 40 MW × \$6 = \$240; real-time assignment 50 MW but headroom only 45 MW, at \$8: the balancing credit is \$40 and the total **\$280**. Load's share of the cost:

$$
Charge_p=\left(\sum C^{DA}+\sum C^{Bal}-Shortfall\right)\frac{LRS_p\,Q^{tot}-Q_p^{buy}+Q_p^{sell}}{Q^{tot}}
$$

$LRS$ is the load ratio share and $Q^{tot}$ the total assignment (day-ahead if real-time is zero); a bilateral reserve purchase reduces the share. With \$10,000 of cost, a 10% load share, 1,000 MW total and a 20 MW purchase: $8\%\times10{,}000=$ **\$800**. Retroactive penalties and LOC ([[Lost Opportunity Cost]]) are calculated separately and are not in this example. Prices are in `reserve_market_results`; assignments and invoices are private. This is the closest US counterpart to Turkey's PKB/SKB (primary and [[Secondary Reserve|secondary reserve]] capacity prices), but here there is DA-RT netting.

#### R5. MISO: the same VOLL does two different jobs

[BPM-002 r27, 2026-09-30, §5.2.2–5.2.5](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) **[P]**:

$$
ORDC(R)=\begin{cases}0&R\ge Req\\600&MSSC\le R<Req\\\min\{6{,}000,\max[1{,}100,35{,}000\,LOLP(R)]\}&R<MSSC\end{cases}
$$

$R$, $Req$ and $MSSC$ ([[Most Severe Single Contingency|most severe single contingency]]) are in MW; the curve is in \$/MW-h. The curve follows [Tariff Schedule 28 §III (46.0.0, effective 2026-08-04)](https://docs.misoenergy.org/miso12-legalcontent/Schedule_28_-_Demand_Curves_for_Operating_Reserve_and_Regulating_Reserve.pdf) **[P]**, read 2026-12-28: a flat \$600 between the MSSC and the requirement, with LOLP only below the MSSC. Corrected 2026-12-28; the earlier formula applied LOLP over the whole shortage range. System VOLL of **\$35,000** scales the curve. Pricing VOLL of **\$10,000/MWh** caps the price and is the EEA3 administrative price. They are not interchangeable. A circuit breaker steps down to \$5,000 and then \$2,000 in a long scarcity. An older \$3,500 value in Appendix D conflicts with the current main section; the main section was used. Schedule 28 names the LOLP curve but prints no table of it; MISO charted it in its [filing of 2026-06-01, PDF p. 18](https://cdn.misoenergy.org/2026-06-01%20Docket%20No.%20ER26-2705-000761282.pdf) **[P]**.

$$
MCP_{REG}=OR+RS+RR+[[Gas-to-Oil Ratio|GOR]]+GRS,\quad MCP_{SPIN,G}=OR+RS+GOR+GRS,\quad MCP_{SUPP,G}=OR+GOR
$$

$OR$ is the dual of total operating reserve, $RS$ of regulation plus spin, $RR$ of regulation, and $GOR,GRS$ of the generation minimums. Demand-side spin and supplemental drop the generation minimums. The Regulating Reserve curve is $\max(100,MonthlyPeakerProxy)$. Since 2026-08-04 the Reg+Spin price is \$98 for any shortage, and up-ramp runs from \$5 to \$96 (zone minimum \$20). STR has six steps by cleared MW: \$500 below 2,500 MW, \$478 to 2,600, \$434 to 2,800, \$394 to 2,900, \$393 to 3,000, and \$100 from there to the requirement ([Schedule 28 §V, §VI, §VIII](https://docs.misoenergy.org/miso12-legalcontent/Schedule_28_-_Demand_Curves_for_Operating_Reserve_and_Regulating_Reserve.pdf) **[P]**). Corrected 2026-12-28 from \$65 and \$98, \$5 and \$100. BPM-002 r27 still prints the old Reg+Spin (PDF p. 219) and up-ramp (p. 220) values; the tariff schedule governs. Any portion of a requirement that is met is priced at zero.

**Published example.** Load 1,475 MW; two 800 MW units; 50 MW regulation, 100 MW reg plus spin, 150 MW total reserve. BPM §5.2.5.2 was re-solved with HiGHS: G1 675 MW, G2 800 MW; G1 reserves 50 reg + 50 spin + 25 supplemental, leaving 25 MW short. $OR=1{,}100$, $RS=0$, $RR=1$; regulation **\$1,101**, spin and supplemental **\$1,100**, LMP **\$1,117**. One more MW of load adds \$20 of energy, saves \$3 of supplemental and adds \$1,100 of reserve shortage: $20-3+1{,}100=1{,}117$. Audit A reproduced every published value with its own LP.

Data files are `*_asm_expost_damcp.csv`, `*_asm_rtmcp_prelim.csv` and `*_asm_rtmcp_final.csv`, with `GENREGMCP`, `GENSPINMCP`, `GENSUPPMCP`, the demand variants, and RT `REGMILEAGEMCP`. The 2026-10-30 prelim file was marked "Not settlement quality data" **[L, earlier test]**. Turkey's administrative price limit is not a risk curve like this.

#### R6. NYISO: quality and geography cascade together

[MST §15.3.7 and §15.4.4–15.4.7, pages dated 2026-09-16](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) **[P]**. For [[New York Control Area|NYCA]]/West, $P_{30}=SP_1$, $P_{10}=SP_1+SP_2$, $P_{Spin}=SP_1+SP_2+SP_3$. East carries three more duals, SENY three more, NYC three more; Long Island adds its own duals 13–15 on top of the first nine. The price never falls as MW quality rises.

$d=T-q$ is the shortfall against target $T$ and $U$ the uncertainty requirement, both in MW. The NYCA 30-minute curve:

| $d$ range, MW | Price, \$/MW-h |
|---|---:|
| $d\le0$ | 0 |
| $(0,U)$ | 20 |
| $[U,U+200)$ | 40 |
| $[U+200,U+325)$ | 100 |
| $[U+325,U+380)$ | 175 |
| $[U+380,U+435)$ | 225 |
| $[U+435,U+490)$ | 300 |
| $[U+490,U+545)$ | 375 |
| $[U+545,U+600)$ | 500 |
| $[U+600,U+655)$ | 625 |
| $[U+655,\infty)$ | 750 |

Total spin is \$775. Total 10-minute is \$40 in the uncertainty band and \$750 for deeper shortfall. East 10-minute is \$40/\$775; East and SENY spin \$40; NYC/LI spin \$25. East 30-minute is \$20/\$40; SENY 30-minute is \$20 in the uncertainty band, \$40 in the middle band and \$500 below the additional SENY target. NYC/LI 10- and 30-minute are \$20/\$25. Regulation shortfall is priced at \$25 for 0–25 MW, \$525 for 25–80 MW and \$775 at 80 MW and above. The uncertainty requirement aims to cover the net effect of forecast errors with 95% probability; it is not a realized reserve quantity.

**Example.** $T=2{,}620$, $U=150$, $q=2{,}100$: $d=520$, which falls in $U+325\le d<U+380$, so \$175. A 10-minute shortfall of 60 MW within the 100 MW uncertainty band: \$40. West 30-minute is **\$175**, West 10-minute and spin **\$215**, and with an extra East 30-minute dual of \$20, East spin is **\$235**. The marginal West spinner offers energy at \$70 and reserve at zero: LMP **\$285**. Prices are in `damasp` and `rtasp`. Turkey has no quality-and-zone dual cascade between PFK and SFK.

#### R7. ISO-NE: reserve penalties, the DASI strike and capacity are separate calculations

[Market Rule 1 III.2.7A and III.3.2.1(q), pages dated 2026-11-01](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) **[P]**. The [[Reserve Penalty Factor|Reserve Constraint Penalty Factors]] are: minimum total \$1,000, ten-minute \$1,500, zone \$250, total including replacement \$250, spin \$50, all \$/MW-h. The nested prices:

$$
P_{[[Thirty-Minute Reserve|TMOR]]}=\pi_{MinTot},\quad P_{TMNSR}=\pi_{10}+P_{TMOR},\quad P_{TMSR}=\pi_{Spin}+P_{TMNSR}
$$

In this short example minimum total and total are treated as alternatives; the separate \$250 and \$1,000 terms are not summed automatically. If all three requirements are short the prices are \$1,000, \$2,500 and **\$2,550**; with a zone dual of \$250 on top, **\$2,800**. Without scarcity the price is the highest unit-specific opportunity cost of redispatch. The capacity scarcity trigger is the minimum total, ten-minute or zonal penalty, not the spin or replacement-total penalty alone. There is an exception when the ramp limit does not bind energy dispatch.

For DASI (the [[Day-Ahead Ancillary Service|Day-Ahead Ancillary Services]] Initiative), $Q$ is the hourly obligation in MWh, $\hat P_h$ the forecast real-time hub price, and $F_d$ the daily cost floor of an efficient [[Middle Distillate|distillate]] CT including emissions, all in \$/MWh:

$$
K_h=\max(\hat P_h+10,\ 0,\ F_d),\quad Credit=Q\,P^{DA},\quad Closeout=Q\max(P_h^{hub,RT}-K_h,0)
$$

100 MWh × \$18 = \$1,800. Forecast \$62, floor \$110, real-time \$260: the strike is \$110 and the close-out \$15,000, so the net is **−\$13,200**. If the unit runs at a cost of \$100/MWh its [[Inframarginal Rent|energy margin]] is \$16,000 and the total **+\$2,800**. Load carries the DA credits and the opposite-direction close-out through its RT load obligation share. Public reports give the prices; without the private obligation this invoice cannot be reproduced. Turkey has no hub-strike option tied to a reserve award. The capacity performance calculation is in K9.

#### R8. SPP, and the limit of the CAISO evidence

[SPP Protocols v121, 2026-11-03, §4.1.5 and §8.2.5](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) **[P]**:

$$
P^{CR}=F^{CR}(1{,}000+100),\quad
P^{Reg}=\min\{600,\max[MC\,I_{cap},F^{Reg}B]\},\quad
B=\operatorname{avg}\frac{SU+MRT(NL+E_{min})}{P_{min}}
$$

$SU$ is in \$/start, $MRT$ (minimum run time) in hours, $NL$ and $E_{min}$ in \$/h; $B$ is the period total of the cost-based reference, in \$/MW. Read the section's hourly demand-price application together with the relevant market period. $I_{cap}$ is 1 only in capacity scarcity and 0 in ramp scarcity. The [[Contingency Reserve|contingency reserve]] (CR) factor is 0.25 up to half of the reserve-sharing requirement above BAACRM, 0.5 between half and all of it, and 1 beyond. For regulation shortfall of 0–30%, 30–50%, 50–70%, 70–80% and 80–90% the factor is 1, 2, 3, 4 and 5; above 90% the price is \$600. Balancing-authority and zone curves can stack.

The ramp reference is the same cost term divided by $P_{max}$. At shortfalls of 5%, 10%, 15%, 25%, 40% and above, the levels are 1/6, 1/3, 1/2, 2/3, 5/6 and 1, with an up minimum of \$10 and a down minimum of \$0. For uncertainty the factors at 5%, 10%, 15%, 20% and above are 0.05, 0.35, 0.55, 0.70 and 0.95, with a minimum of \$10. Audit A confirmed the CR factors 0.25 and 0.5 and the 0.05 to 0.95 uncertainty factors; the regulation factors 1 to 5 (v121 PDF pp. 90-92) and the ramp levels (pp. 77-78) were compared with the Protocols text on 2026-12-28 and match.

**Example.** For a 900 MW requirement, shortfalls of 300, 600 and 1,000 MW put the CR price at **\$275, \$550 and \$1,100**. With $B=64$, a 40% regulation shortfall prices at **\$128**, 85% at **\$320**, 95% at **\$600**. The ramp reference $(9{,}000+800+2{,}000)/100=118$ gives steps of \$19.67, \$39.33, \$59, \$78.67, \$98.33 and \$118. Uncertainty prices are \$10, \$22.40, \$35.20, \$44.80 and \$60.80. Data are in `rtbm-mcp`, `da-mcp` and `operating-reserves`; the actual files could not be read from the earlier network.

**CAISO:** current penalty values were not verified. Only the generic $P=c_m+penalty$ example from [Harvey's 2020 presentation](https://lmpmarketdesign.com/papers/ScarcityPricingBackgroundDiscussionHarvey-Presentation-Dec11_2020.pdf) **[S]** can be shown: $125+500=$ **\$625**. That is not a current CAISO parameter. The names `PRC_AS`, `AS_REQ` and `AS_RESULTS` come from client code **[S]**. On the Turkish side, SPP's cost reference resembles the SMB/DMB construction, but the product paid and the price trigger differ.

#### R9. The price identity of co-optimization

Adding a reserve ramp limit to the joint energy and reserve model of F13 gives:

$$
\lambda=c_i+\nu_i,\qquad\mu=o_i+\nu_i+\kappa_i,\qquad
\boxed{\mu=o_i+(\lambda-c_i)+\kappa_i}
$$

$\lambda$ is the LMP and $\mu$ the reserve price; $c_i$ and $o_i$ are unit $i$'s energy and reserve offers. $\nu_i$ is the dual of the unit's MW capacity constraint and $\kappa_i$ the dual of its reserve offer limit; all prices are in \$/MW-h (\$/MWh for energy). If $0<g_i$, $0<r_i<\bar r_i$ and the relevant energy limits do not bind, $\kappa_i=0$, and the reserve price is the offer plus the energy margin given up. On a partially used shortage step, $\mu=p_k$ and $\lambda=c_i+p_k-o_i$. The simple identity does not apply to a unit that produces neither product or sits at a limit. [MISO BPM-002 §5.2](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) states that the joint MCP includes opportunity cost **[P]**; the equation is derived from LP duality, not quoted from that text. See [[Co-Optimization]].

**HiGHS example.** Units A/B/C: 600/400/200 MW, energy offers \$20/\$35/\$80, reserve offers \$1/\$2/\$3, reserve limits 100/100/60 MW. Requirement 150 MW; the first 50 MW of shortfall is priced at \$300 and anything beyond at \$1,000.

| Load MW | Energy A/B/C | Reserve A/B/C | Short MW | LMP | Reserve price |
|---:|---|---|---:|---:|---:|
| 700 | 600/100/0 | 0/100/50 | 0 | 35 | 3 |
| 950 | 600/310/40 | 0/90/60 | 0 | 80 | 47 |
| 1,060 | 600/320/140 | 0/80/60 | 10 | 333 | 300 |
| 1,120 | 600/380/140 | 0/20/60 | 70 | 1,033 | 1,000 |
| 1,170 | 600/400/170 | 0/0/30 | 120 | 1,077 | 1,000 |

At 950 MW no reserve offer exceeds \$3, yet the price is \$47: holding one more MW of B back and running C instead costs \$45 of energy margin, plus B's \$2 reserve offer. Each price was checked by raising load or the reserve requirement by 0.001 MW and re-solving. In Turkey, because the tender is separate, a provider has to guess this margin in its bid; if PTF later rises, nothing compensates it automatically.

#### R10. PJM regulation: effective MW, mileage and performance

Sources: [M11 Rev.138 §3.1, §3.5–3.10, PDF pp. 86-87, 97-111](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf), [M12 Rev.58 §4.4.5, PDF pp. 47-48](https://www.pjm.com/-/media/DotCom/documents/manuals/m12.pdf), [M28 Rev.105 §4.2–4.3, PDF pp. 32-43](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf), all effective 2026-12-01 **[P]**. [[FERC Order 755|Order 755]] ([Federal Register](https://www.govinfo.gov/content/pkg/FR-2011-10-31/pdf/2011-27622.pdf)) requires the capacity payment to include marginal opportunity cost and the performance payment to reflect the service actually tracked. That does not mean every ISO uses the same equation.

Since 2026-12-01 PJM buys two products, RegUp and RegDn. One signal is split at zero: RegUp resources follow the part above zero, RegDn resources the part below, and a resource assigned both follows all of it. Each product has its own requirement, offers, clearing, prices, score and mileage ratio, so the formulas below run once per product; only the LOC credit is one sum per resource. From 2025-10-01 to 2026-11-30 there was a single product, and for those days they run once.

$$
M=\sum_i|Reg_i-Reg_{i-1}|,\quad
Rank_r=\frac{CapOffer_r+LOC_r+MileOffer_r\,HistMileage}{PS_r^{hist}},\quad EffMW_r=MW_r\,PS_r^{hist}
$$

$$
RMCP=\max_{cleared}Rank_r,\quad RMMCP=\max_{cleared}\frac{MileOffer_r\,HistMileage}{PS_r^{hist}},\quad RMCCP=RMCP-RMMCP
$$

This is a simple merit-order price example, not the full set of network constraints in the joint ASO/LPC. $PS^{hist}$ is the historical [[Regulation Performance Score|performance score]] over the last 200 operating intervals; $HistMileage$ is the 30-day [[Regulation Mileage|mileage]] ratio, $\Delta MW/MW$. Capability offers and LOC are in \$/MW-h; the mileage offer is in \$/ΔMW. The actual score, from 10-second samples:

$$
\bar S=\frac1n\sum|S_i|,\quad PS=1-\frac1n\sum_i\frac{|R_i-S_i|}{0.5\bar S+0.5\,AReg}
$$

$S$ is the signal, $R$ the response and $AReg$ the assignment, all in MW. Below a score of 25% a product earns no clearing price credit. LOC is zero when the score is below 25%; with both products assigned, the test uses their MW-weighted average score. The five-minute credits ([[Regulation Market Capability Clearing Price|RMCCP]] and [[Regulation Market Performance Clearing Price|RMMCP]]):

$$
C^{cap}=MW\,PS\,RMCCP/12,\quad C^{mile}=MW\,PS\,(M_t/M^{hist})\,RMMCP/12
$$

$$
LOC_{r,t}=PS_{r,t}\int_{SP}^{D^{lmp}}(LMP-c_r(q))\,dq,\quad
RR^{reduced}=\max(0,RR^{econ}-AREG/5\text{ min})
$$

$$
C^{LOC}=\max\{(Offer+OC^{intra}+OC^{shoulder})/12-C^{cap}-C^{mile},0\}
$$

$SP$ is the regulation setpoint, which Rev.105 adjusts for how far the signal leaned up or down in the interval; $D^{lmp}$ is the desired MW reached from the previous desired MW at the tracking ramp; the $OC$ terms are the relevant lost energy margins. A single "LMP minus cost" therefore does not replace the full shoulder and ramp calculation. In the LOC credit $Offer$, $C^{cap}$ and $C^{mile}$ are the RegUp and RegDn amounts added together, and self-scheduled regulation gets none. Load pays the capability and mileage credits by its share of each product's obligation, which is its load ratio share adjusted for bilateral trades, and the LOC credits by its share of net regulation purchases.

**Example (one product).** Historic mileage 12. R1: 200 MW, score 0.95, capability offer \$18, mileage \$0.10, LOC 0 → rank 20.2105. R4: 100 MW, 0.90, \$30, \$0.05, \$8 → 42.8889. R2: 150 MW, 0.85, \$25, \$0.05, \$20 → 53.6471. R5: 60 MW, 0.92, \$60, \$0.02, 0 → 65.4783. R3: 200 MW, 0.80, \$15, \$0.02, \$45 → 75.30. Against a 550 effective MW requirement, the first four supply 462.7 and R3 covers the remaining 87.3 effective MW. RMCP is **\$75.30**, RMMCP **\$1.26316**, RMCCP **\$74.03684**. With an actual score of 0.93 and a mileage ratio of 1.15, R1 receives \$1,147.57 + \$22.52 = **\$1,170.09 per five minutes**. With signal samples 10, 10, 8, 6, 7, 9 and responses 9, 9.5, 8, 5, 6.5, 8.5, and $AReg=10$, the score is **0.93636**.

**Design history.** From 2025-10-01 to 2026-11-30: a single signal and one product, half-hourly clearing, and a precision-only score. The old Reg D rule $EffMW=MW\,PS\,MBF$ no longer applies. Under it, 1 MW with score 1, MBF 0.5 and a \$2 offer meant 0.5 effective MW at \$4 per effective MW. The split into RegUp and RegDn ([[PJM Regulation Phase 2]]) is in force since 2026-12-01 (M11 Rev.138, M28 Rev.105). Corrected 2026-12-28; the first version knew it only as a plan. A price or credit series splits from one product into two on that date. The IMM criticizes both the LOC and the score definitions; the operator's rule and the monitor's proposal are kept apart. Data: `ancillary_services_fivemin_hrl`, `reg_zone_prelim_bill`. Turkey has SKB and bilateral KS (participation) arrangements, but no mileage.

#### R11. NYISO, MISO and SPP regulation are not the same payment

**NYISO.** [MST §15.3.4–15.3.5, 2026-09-16](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) **[P]**:

$$
P^{cap}=SP^{Reg}-Bid_m^{Move}\,MM,\quad K_{PI}=(PI-PSF)/(1-PSF)
$$

$$
Pay^{DA}=Q^{DA}P^{cap,DA},\quad Bal_i=(Q_i^{RT}-Q^{DA})P_i^{cap,RT}\Delta t_i,\quad
Pay_i^{Move}=P_i^{Move}\,Move_i\,K_{PI,i}
$$

$$
Charge_i=-1.1(1-K_{PI,i})[RTRinc_i\,P_i^{RT}+(RTRcap_i-RTRinc_i)\max(P^{DA},P_i^{RT})]\Delta t_i
$$

$MM$ is the historical movement multiplier; $Move$ the absolute movement of six-second instructions ($\Delta MW$); $PI$ the performance index; $PSF$ the payment scaling factor; $RTRinc$ the part of the real-time assignment above day-ahead; $RTRcap$ total real-time MW. $\Delta t$ is in hours. With 30 MW DA = RT, a DA price of \$14, RT \$12, $Move=40$, a movement price of \$0.30, $PI=0.90$ and $PSF=0$, five minutes pay \$35 of capacity, \$10.80 of movement and a −\$3.85 performance charge: **\$41.95** in total. Where PJM underpays, NYISO claws back with a 1.1 factor.

**MISO.** [BPM-002 r27 §5.2.3](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip), [MS-OP-029 r61, 2026-11-11, D.18](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) **[P]**:

$$
Offer^{Reg}=Offer^{cap}+f\,Offer^{mile},\quad MCP^{mile}=\max_{eligible\ cleared}Offer_r^{mile}
$$

$$
RT\_REG\_AMT=\sum_i(Q_i^{RT}-Q^{DA})P_i^{RT}/12,\quad
ADD\_MIL\_AMT=\sum_i ADD\_MIL\_VOL_i\,P_i^{mile}
$$

$$
RT\_ASM\_REG=-RT\_REG\_AMT-ADD\_MIL\_AMT+MIL\_UNDP\_AMT-RT\_MIL\_TOT\_MWP
$$

The last line uses MISO's charge-positive sign; there are also an undeployed mileage charge and a mileage make-whole. $f$ is the monthly deployment factor. At the 2026-10-30 HE1 EST prices (DA \$18.98, RT prelim \$15.47, mileage \$0.99), an illustrative 50 MW DA, 40 MW RT and 10 units of added mileage give $949-154.70+9.90=$ **\$804.20**, excluding undeployment and make-whole. `REGMILEAGEMCP` exists only in real time.

**SPP.** [v121 §4.5.5, PDF pp. 234-236](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) **[P]**: energy and contingency ramp are removed from four-second telemetry. $t$ is the sample count and $O$ is in MW:

$$
O_t^{Reg}=O_t^{tele}-O_0-t\,\Delta E/75-t\,\Delta CR/150
$$

Against directional up or down instructions, movements in the wrong direction count as negative and are summed into the relevant mileage; an interval's result is not allowed below zero. Discarding the signal's direction changes and subtracting only the first and last output is not a mileage calculation. Start at 100 MW, energy +50, CR +10, first telemetry 100.9: $0.9-50/75-10/150=$ **0.16667 MW** of regulation movement. Four samples of 0.2 MW each in the right direction give **0.8 MW** of mileage, even if net output returns to its start. The full payment formula in Settlement Guide §2.7.4–2.7.5 and Attachment AE was not read, so no dollar result is given. The ISO-NE and CAISO regulation formulas also remain open verification work.

#### R12. Demand response: baseline first, then net benefit

[PJM OA Schedule 1 §3.3A.2–3.3A.3, 2026-02-02](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf) **[P]**. The weekday [[Customer Baseline]] (CBL) is the average of the highest four of the five eligible weekdays in the last 45 days, ranked by event-hour consumption. Holidays, event days and very-low-usage days drop out; weekends and holidays use the highest two of three. The symmetric same-day adjustment:

$$
CBL_h=\frac14\sum_{d\in D^4}L_{d,h},\quad
[[State Agreement Approach|SAA]]=\frac13\sum_{h\in W}(L_h^{event}-CBL_h),\quad Red_h=CBL_h+SAA-L_h^{meter}
$$

$W$ is the three hours ending one hour before the event. If $L$ is in kWh, divide by 1,000 before pricing. Event at HE15–16; for $W$, CBL 882.5/930/960 and same-day load 920/960/1,000: SAA is **35.833 kWh**. Event-hour CBL 1,001.25/992.5 and meter 700/720 → reductions of **337.083 and 308.333 kWh**. At \$85 and \$92: **\$57.02**. The baseline cannot be derived from public prices without the private meter data. The Turkish baseline method decision was not read in detail, so no one-to-one match is drawn.

[[FERC Order 745|Order 745]], [76 FR 16658](https://www.govinfo.gov/content/pkg/FR-2011-03-24/pdf/2011-6490.pdf), and [18 CFR 35.28(g)(1)(v)](https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28) **[P]** require a [[Net Benefits Test]] before [[Economic Demand Response|economic DR]] is paid the LMP. $L$ is initial load in MWh, $d$ the DR, $P_0,P_1$ the price before and after in \$/MWh:

$$
Cost_{remaining}/MWh=L\,P_1/(L-d),\quad Benefit\iff(P_0-P_1)(L-d)>P_1\,d
$$

90 MWh, \$40 → \$38 and 5 MWh of DR: the remaining load pays \$40.235/MWh, a net cost. 100 MWh, \$50 → \$45 and 5 MWh of DR: **\$47.368/MWh**, a net benefit. For the monthly threshold on the supply curve, $P(x)=xP'(x)$; the percentage fall in price must exceed the percentage fall in billing units. SPP's fit:

$$
P(x)=A+Bx+Cx^2+Dx^3+e^{Fx+G},\quad FAF=Futures_{study}/Spot_{reference},\quad FAO=0.1\,O+0.9\,FAF\,O
$$

Source: [SPP NBT method](https://www.spp.org/documents/31617/Net%20Benefits%20Test%20Documentation%20and%20History.pdf) **[P]**. $x$ is quantity; the coefficients' units depend on the quantity scale used. PJM scales 85% of the prior year's same-month offers by the forward/spot ratio, SPP 90%. PJM's coal mix is 20% Powder River, 50% [[Northern Appalachia]], 30% [[Central Appalachia]]. (M11's words say "reference spot to study forward", while its example uses forward over spot, as here.) ISO-NE uses $DRTP=P_{th}\,FPI_c/FPI_h$; the stray minus sign in the PDF is the fraction bar. SPP's **November 2026 threshold is \$29.18/MWh**, in the [monthly results file](https://www.spp.org/documents/78008/Net%20Benefit%20Test%20Results%20Summary_All_hours_Nov2026.docx) **[P]**.

PJM [M28 Rev. 105 §11](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf): $Credit=Q^{DA}LMP^{DA}$, but zero when the price is below the threshold; the real-time difference settles at RT LMP. 10 MWh × \$62 = **\$620**; with a \$30 threshold, a \$25 price pays nothing. The charge is spread over the benefiting zones by load plus export share: a 1,200/30,000 share is **\$24.80**. The allocation zones are those whose load-weighted LMP is at or above the NBT ($Z=\{z:\overline{LMP}_z\ge NBT\}$, Rev. 105 PDF pp. 121, 123), the same test as the credit; one day-ahead sentence on p. 120 still says "greater than". Corrected 2026-12-28 from a strict test. In MISO the cost below the threshold shifts to the LSE behind the DR; ISO-NE raises a low offer to the threshold. The same test does not produce the same dispatch in every market.

#### T8. PFK/SFK capacity, the SFK refund and non-delivery

[Ancillary Services Regulation (Yan Hizmetler Yönetmeliği) Art. 18–19, 26–31](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.24112.pdf); equations from the [2017-11-26 Official Gazette images](https://www.resmigazete.gov.tr/eskiler/2017/11/20171126-8.htm) and the [2025-12-29 amendment to Art. 28](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-3.htm) **[P]**:

$$
PFKT_{p,f}=\sum_{y,s}PRM_{p,f,y,s}\,PKB_{f,s}\,KS_{p,f,y,s},\quad
SFKT_{p,f}=\sum_{y,s}SRM_{p,f,y,s}\,SKB_{f,s}\,KS_{p,f,y,s}
$$

$[[Planning Reserve Margin|PRM]],SRM$ are the primary and secondary reserve MW provided; $PKB,SKB$ the capacity prices in TL/MW-h; $KS$ is 1 if participation is verified and 0 otherwise. In a normal tender the price is the highest accepted offer; reserve added later is paid its own offer. With offers of 200, 250 and 300 TL, 300 clears; 50 MW participating in 23 of 24 hours earns **345,000 TL**. Public price and volume fields are `anc-pfk`, `anc-pf-qty`, `anc-sfk` and `anc-sf-qty`; the unit invoice is private.

For the energy deviation that SFK creates through [[Automatic Generation Control|AGC]]:

$$
DM=\frac1{900}\sum_{i=1}^{900}\left(Pgen_i-\frac{MAXC_i+MINC_i}{2}\right)Ksfk_i\times1\,h,\quad
GÖDM=\operatorname{clip}(DM,-Rsfk\times1h,Rsfk\times1h)
$$

$$
DGÖ=\sum_{y,u}GÖDM_{y,u}\{(NPTF_u-NEDF_u)NDK_u+(NPTF_u-PEDF_u)PDK_u\}
$$

$Pgen,MAXC,MINC,Rsfk$ are in MW; $Ksfk$ indicates a response within tolerance; there are 900 four-second samples per hour. The hour multiplier makes visible that the regulation uses an hourly MW average as MWh. $NDK,PDK$ equal 1 when the unit's SFK deviation and the participant's imbalance point the same way. $NEDF,PEDF$ (the negative and positive imbalance prices) are computed **with all the 2026 branches of T4**; the floor, the ceiling and the 1.05 term are not dropped. $GÖDM=-12$ MWh, PTF 3,000, SMF 3,400, $k=0.06$: NEDF is 3,604 and the refund **7,248 TL**. +8 MWh, SMF 2,500, $l=0.06$: PEDF 2,350, refund **5,200 TL**. A raw deviation of −62 MWh on 40 MW of reserve is clipped to −40 MWh. PFK has no such SFK refund.

Non-delivery comes on top of losing the capacity payment:

$$
YGB=\max\left(PKB\,YGPRM/4,\ TEM\,YGPRM/TYGRM\right)
$$

For SFK use $SKB$ and $YGSRM$. $YGPRM$ is the obligation MW not delivered, $TEM$ the cost in TL of procuring replacement reserve, $TYGRM$ the total MW not delivered. 50 MW at 300 TL: the floor is 3,750 TL. With TEM 90,000 and TYGRM 120: **37,500 TL**. Saying "the penalty is always 25%" drops the replacement-cost branch. A daily tender closing at D-1 10:30 with hourly and block offers from 2027-01-01 is written in the [2025-01-21 amendment](https://www.resmigazete.gov.tr/eskiler/2025/01/20250121-5.htm); it is not presented as today's process.

#### T9. Demand-side participation: capacity and activation are two prices

[2024-12-17 Art. 31/B–31/G](https://www.resmigazete.gov.tr/eskiler/2024/12/20241217-24.htm) and [2026-10-19 Art. 31/E(3)](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-4.htm) **[P]**:

$$
KBÖT=TTKKM\,TTKKB\,h/KAS+n\,TTKKM\,TTKKB\,ATS
$$

$$
ABÖT=\sum_s(TTKAYM_s\,TTKAB_s+TTKTM_s\,AFL_s\,k_s),\qquad
TTKÖT=KBÖT(1-c/p)+ABÖT
$$

$$
TTKYGB=\sum_{h,s}TTKARM_{h,s}\,TTKAB_{h,s}\,p_{h,s}\,k^{breach}
$$

$TTKKM$ is the MW contracted and $TTKKB$ its own bid in TL/MW-h; $h$ is the maximum activation hours on the minimum critical days; $KAS$ the number of critical months; $n$ the days above the minimum; $ATS$ hours per day. $TTKAYM$ is the MWh reduced and $TTKAB$ the price in TL/MWh from the highest accepted activation offer; $TTKTM$ is test MWh and $k_s$ a test indicator. $c/p$ is the ratio of hours not delivered to instructed hours. The $p$ in the penalty equation is a different variable: a non-delivery indicator. The repeat factor $k^{breach}$ runs 1, 1, 2, 3, and the fourth breach also brings removal.

20 MW × 3,000 TL, $h=30$, $KAS=3$, $n=0$: capacity **600,000 TL**. 160 MWh × 5,000 TL: activation **800,000 TL**. One of eight instructed hours not delivered: **1,325,000 TL**. If 20 MW was missed for two hours at the first breach, the penalty is **200,000 TL**; at the fourth, **600,000 TL** plus removal. Instead of the monthly NBT that governs US economic DR, Turkey has a critical-day capacity product with TEİAŞ (the transmission operator) activation. The public publication and the detail of the baseline-consumption method decision were not verified in the research.


### Capacity: installed MW and reliable MW are not the same

This chapter rests on the [capacity research note](../../data/research_notes/EPTR%20benzeri%20ABD%20veri%20sistemleri/13-calc-capacity-adequacy.md) and [audit B](../../data/research_notes/EPTR%20benzeri%20ABD%20veri%20sistemleri/18-verification-calc-b.md). Units are not converted into one another here: going between \$/MW-day and \$/kW-month needs the factor 1,000 and the day count carried explicitly. A capacity price means nothing outside its [[Delivery Year|delivery year]] and its accreditation.

#### K1. PJM's reliability requirement and the FRR discrepancy

[M18 Rev.63, 2026-09-24, §2.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf) and [M20A Rev.3, 2026-06-24, §2.9–2.11](https://www.pjm.com/-/media/DotCom/documents/manuals/m20a.pdf) **[P]**:

$$
IRM=ICAP_{fleet}/L^{solved}-1-CBOT,\quad F_{pool}=\sum_r AUCAP_r/\sum_r ICAP_r,\quad FPR=(1+IRM)\,F_{pool}
$$

$$
RR_{RTO}=L^{forecast}FPR-\sum FRRObligation+Adj_{EE}-Adj_{[[Price Responsive Demand|PRD]]},\quad
RR_{LDA}=[[Unforced Capacity|UCAP]]^{internal}+CETO-MinInt_{FRR}+Adj_{EE}-Adj_{PRD}
$$

$[[Installed Capacity Rating|ICAP]]$ is installed capacity in MW; $[[Accredited Unforced Capacity|AUCAP]]$ accredited unforced capacity in MW; $L^{solved}$ the 50/50 peak the fleet can carry at 0.1 day/year LOLE; $CBOT$ the contribution of ties, 0.015. $F_{pool}$ is the [[Pool-Wide Accredited UCAP Factor]] and the [[Forecast Pool Requirement]] ($FPR$) is dimensionless. The [[Fixed Resource Requirement]] (FRR) obligation belongs to an entity that meets its own capacity requirement outside the auction; $EE$ and $PRD$ are the energy-efficiency and price-responsive demand adjustments. [[Capacity Emergency Transfer Objective|CETO]] is the import an LDA needs for reliability, in MW; [[Capacity Emergency Transfer Limit|CETL]] is the import it can carry. They are not the same number.

**2029/30 example.** $(203{,}004/166{,}521-1)-0.015=0.2041$; the published IRM is 20.4%. $1.204\times0.7668=0.92323$; the published FPR is 0.9232. $171{,}915.5\times0.9232=158{,}712.39$ UCAP MW. But the "adjusted for FRR" row in the [planning workbook](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx) **shows the same 158,712.4 without subtracting the 10,932.904 MW FRR obligation**. The 2028/29 file did subtract it. The audit's alternative is $158{,}712.4-10{,}932.904=147{,}779.496$ MW; **this is not a new curve PJM has published**. Clearing [[Reliability Pricing Model|RPM]]-only supply against the posted demand curve, which includes FRR, is off by about 10.9 GW. Keep the discrepancy visible until PJM reposts or explains. Audit B adds that the 2026-10-26 workbook revision added final FRR obligations and revised DOM CONE and VRR for Virginia rejoining RGGI, and that PJM says updated VRR curves come 30 days before the BRA, pending [[Interim Resource Adequacy Service|IRAS]] (ER26-3515).

Data in `Planning Parameters`: `IRM`, `Pool-Wide Accredited UCAP Factor`, `FPR`, `Preliminary Forecast Peak Load`, `Reliability Requirement adjusted for FRR`, `CETO`, `CETL`. No published Turkish counterpart was found that derives the budget from a MW reliability target.

#### K2. Gross CONE, E&AS and Net CONE

[M18 §3.3 and OATT Attachment DD §5.10](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf) **[P]**. The [[Cost of New Entry]] (CONE) is the annual cost of the reference new CT; EAS is its expected [[Net Energy for Load|net energy]] and AS margin (the [[Energy and Ancillary Services Offset]]). Both are in \$/ICAP-MW-year. The annual update:

$$
\Delta I=0.15\,\Delta QCEW_{2371}+0.10\,\Delta PPI_{materials}+0.46\,\Delta PPI_{turbines}+0.29\,\Delta GDPdeflator
$$

$$
CONE_{a,y}=CONE_{a,y-1}(1+\Delta I_{a,y}),\quad
CONE_{5,y}=CONE_{5,y-1}(1+\Delta I_{5,y})\,ALF_y
$$

$$
CONE_{RTO}=\tfrac15\sum_a CONE_a,\quad EAS_{RTO}=P_{67}\{EAS_z\},\quad
NetCONE^{ICAP}=(CONE-EAS)/365,\quad NetCONE^{UCAP}=NetCONE^{ICAP}/R_{ref}
$$

The indices track labor, materials, turbine and general price changes. $ALF$ is the Area 5 asset-life adjustment (1.025 for 2029/30); $P_{67}$ is the 67th percentile of the zonal EAS values; $R_{ref}$ is the reference CT's accreditation. Each zone's EAS is the average of three historical-year simulations set on forward prices. The index weights are not a real project WACC standing in for a full financing model.

2029/30: CONE **\$233,111**, EAS **\$137,559**, difference \$95,552/MW-year. Divided by 365: **\$261.7863/ICAP-MW-day**; divided by 0.76: **\$344.4557/UCAP-MW-day**. The capacity payment does not take this [[Net Cost of New Entry|Net CONE]] directly; it feeds the curve and the performance rate. Turkey's SMB/DMB (fixed and variable cost components) use a representative cost too, but do not reduce expected market revenue to a single ex ante annual price anchor the way this does.

#### K3. VRR, the collar and what a posted point means

[Attachment DD §5.10(a)(i), effective 2026-04-29](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf) **[P]**. For 2028/29–2029/30, with CONE and EAS in daily ICAP units, the [[Variable Resource Requirement Curve]] is:

$$
P_1=\max(1.15\,CONE-0.75\,EAS,\ 0.2\,CONE)/R_{ref},\quad Q_1=0.99\,RR
$$

$$
P_2=P_1/2,\ Q_2=1.015\,RR,\ P_3=0,\ Q_3=1.06\,RR,\quad
P^{cap}=\min(256.75/R_{ref},P_1),\quad P^{floor}=138.25/R_{ref}
$$

$$
P^0(Q)=\begin{cases}P_1&Q\le Q_1\\P_1-(P_1-P_2)(Q-Q_1)/(Q_2-Q_1)&Q_1<Q\le Q_2\\P_2(Q_3-Q)/(Q_3-Q_2)&Q_2<Q\le Q_3\\0&Q>Q_3\end{cases}
$$

Where the collar applies, $P(Q)=\max(P^{floor},\min(P^{cap},P^0(Q)))$. That does not mean the extended floor obliges the purchase of unlimited MW; clearing quantity limits are part of the tariff.

**Example.** With the K2 inputs, $P_1=594.4787$, $P_2=297.2394$, cap **337.8289** and floor **181.9079** \$/UCAP-MW-day. Using the posted RR of 158,712.4: $Q_1=157{,}125.276$, $Q_2=161{,}093.086$, $Q_3=168{,}235.144$. The cap meets the curve at **160,551.26** and the floor at **163,864.27 MW**. Exactly at the requirement the uncapped price is 475.5830 and the capped price 337.8289. **In the FRR-subtracted scenario**, RR is 147,779.496; the intersections are **149,491.69** and **152,576.48**, the kink **149,996.19** and the end point **156,646.27 MW**. Prices do not change; the quantity axis does.

Read literally, the tariff's point 2 sentence applies a second accreditation division; the posted workbook divides once. This guide follows the posted values and does not hide the reading dispute. "Point (b)" is not a kink in every LDA: if the cap sits below the kink, that point disappears, and the labels recur in the PRD table. A parser cannot rely on the row name alone. Turkey has a PTF ceiling but no capacity demand curve that falls as quantity rises.

#### K4. Accredited UCAP and the offer cap

[2026 ELCC/RRS, 2026-10-30, Table 23 and related sections](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf) **[P]**:

$$
AUCAP_r=\min(CIR_r,\ C_r\,R_c\,PA_r),\qquad PA_r=\frac{\sum_{h,b}\rho_{h,b}A_{r,h,b}}{\sum_{h,b}\rho_{h,b}A_{c,h,b}}
$$

$[[Capacity Interconnection Right|CIR]]$ is the capacity interconnection right in MW; $C$ is ICAP or effective nameplate; $R_c$ the [[ELCC Class Rating|class rating]]; $PA$ the resource performance adjustment; $\rho$ the risk weight of an hour and temperature bin; $A$ availability. For DR, nominated ICAP and the related exceptions apply; the full detail of M21B was not read. A 600 MW CC × 75% × 1.02 = **459 MW UCAP**; unless CIR is lower, at \$337.83 and 365 days that is **\$56.60 million/year**. At the same UCAP price, 4-hour storage at 57% earns \$192.56 and [[Single-Axis Tracking|tracking solar]] at 7% earns \$23.65 per installed MW-day. A class rating is not a [[Capacity Factor|capacity factor]].

For the existing-resource offer cap, [Attachment DD §6.4, §6.8 and M18 §5.4](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf) **[P]**:

$$
ACR=AF(AOML+AAE+AFAE+AME+AVE+ATFI+ACC+ACLE)+ARPIR+APIR+CPQR
$$

$$
MSOC=\max(ACR-PPMR,\ CPQR),\quad NetACR^{UCAP}=(GrossACR-NetEAS)/(R_c\,PA_r)
$$

Bring all terms to the same annual installed-MW basis first, then divide by 365 for a daily price and then by accreditation. In the [[Avoidable Cost Rate]] (ACR), $AF$ is 1.10 plus a 10-year Handy-Whitman inflation adjustment. AOML is labor, AAE administration, AFAE fuel availability, AME maintenance, AVE variable expense, ATFI taxes, fees and insurance, ACC carrying charges, ACLE corporate expense; ARPIR is the investment-recovery adjustment, APIR investment × [[Capital Recovery Factor|capital recovery factor]], CPQR performance risk, and PPMR projected market revenue. Do not add the risk cost twice. The result is the [[Market Seller Offer Cap]] (MSOC).

**Example.** The first eight cost lines total \$33,500/MW-year, AF 1.15, APIR \$3,000, CPQR \$4,000, ARPIR 0: ACR is **\$45,525**. Market revenue \$35,000 leaves \$10,525, above the \$4,000 risk floor. Divided by 365 and by 0.765: **\$37.69/UCAP-MW-day**. With the default CC gross ACR of \$128.427 per daily ICAP MW and a default EAS of \$110: **\$24.09**. Unit caps are private; the default workbook is public. Turkey has no capacity offer auction and no such cap, and KKO/EAK (the capacity use rate and available installed capacity) are not the same risk-based accreditation.

#### K5. The auction, locational prices and load's daily bill

[M18 §5, §7, §9.2.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf) and [Attachment DD §5.12](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf) **[P]**. The reduced model maximizes $\sum_jP_jd_j-\sum_io_ix_i$: $x_i$ is cleared UCAP MW, $o_i$ the offer in \$/MW-day, $d_j$ VRR demand in MW. With $\lambda$ the dual of system balance and $\mu_L$ the duals of the nested [[Locational Deliverability Area|LDA]] constraints:

$$
RCP_L=\lambda+\sum_{L'\supseteq L}\mu_{L'}
$$

Each modeled LDA has its own VRR curve. Using only the hard floor $\sum_{i\in L}x_i\ge RR_L-CETL_L$ can over-clear local MW. The research's simple hard-floor LP gave **\$150 system + \$30 LDA** and 450 MW local; the audit, with a local demand curve that values the last 50 MW at \$25, found **400 MW** at the same prices. This is a correction of model scope, not a claim to reproduce a real auction.

**The actual [[2028-2029 Base Residual Auction|2028/29 BRA]].** [Results report, 2026-07-14](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf) **[P]**: 138,317.8 MW RPM, 10,863.8 FRR, 149,181.6 total; published shortfall 6,831.3 UCAP MW. Every LDA cleared at **\$325/MW-day**, an annual RPM value of $138{,}317.8\times325\times365=$ **\$16.41 billion**. For the 2026/27 IRM, a later report shows 18.6% while that period's own report shows **19.1% / FPR 0.917**; the audit uses the latter for that auction, and the difference is unexplained. The 2026-10-29 Reliability Backstop filing is a **proposal**; its 15-year offer terms should not be treated as a settled auction.

Load's payment does not follow directly from the [[Base Residual Auction]] headline price:

$$
LAOPL_z=ZLA_z\frac{ZWNSP_z}{ZPLDY_z-ZLA_z},\quad AdjZWNSP_z=ZWNSP_z+LAOPL_z
$$

$$
FinalSF_z=FinalZonalUCAPObligation_z/(AdjZWNSP_z\,FPR),\quad
DailyUCAP_p=OPL_p\,FinalSF_z\,FPR,\quad LRC_{p,d}=DailyUCAP_p\,FZCP_z
$$

$ZLA$ is the zonal [[Load Adjustment|load adjustment]], $ZWNSP$ the [[Weather Normalization|weather-normalized peak]], $ZPLDY$ the delivery-year forecast, $OPL$ the customer's obligation peak load (its [[Peak Load Contribution]]); all in MW. $FinalSF$ is dimensionless; $FZCP$ is the final zonal price in \$/MW-day, set after the incremental auctions and make-whole. The zonal obligation comes from the zone's share of the RTO final peak applied to net cleared buy minus sell. The [[Capacity Transfer Right|CTR]] refund, $FinalEconomicValueOfCTRs/FinalZonalUCAPObligation$, is deducted separately.

DOM in the 2028/29 BRA file: ZWNSP 22,700, ZPLDY 28,023, ZLA 6,956 → adjusted **30,195.19**. With SF 0.8844 and FPR 0.9401, and assuming the \$325 BRA price, one PLC-MW pays **\$270.21/day** and a 2.5 kW ticket **\$246.57/year**. COMED's SF of 0.9224 gives \$281.82/day and **\$257.16/year** for the same ticket. These illustrate the BRA price, not the final price; the workbook's final price fields read TBD. In Turkey capacity cost enters the transmission tariff and is not paid through a customer 1CP ticket with this formula.

#### K6. LOLE, LOLH, EUE and ELCC

[M20A §1.2–2.7](https://www.pjm.com/-/media/DotCom/documents/manuals/m20a.pdf) **[P]**. Scenario $s$ has probability $p_s$; $M_{s,h}$ is the hourly supply-minus-load margin in MW; $d$ is a day; $\Delta t_h$ is the hour length:

$$
LOLE=\sum_sp_s\sum_d1[\exists h\in d:M_{s,h}<0]\quad(\text{days/year})
$$

$$
LOLH=\sum_sp_s\sum_h1[M_{s,h}<0]\,\Delta t_h\quad(\text{hours/year}),\quad
EUE=\sum_sp_s\sum_h(-M_{s,h})^+\Delta t_h\quad(\text{MWh/year})
$$

The 0.1 day/year criterion is not a blackout calendar. The earlier research's recalculation of the [PJM 2029/30 lost-hours file](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-info-for-loss-of-load-hours.xlsx) **[L]**: 41,600 equally weighted scenarios, 15,684 lost hours, 4,153 event days → [[Loss of Load Hours|LOLH]] **0.37702 hours/year**, [[Loss of Load Expectation|LOLE]] **0.099832 days/year**. Solved [[Expected Unserved Energy|EUE]] is 2,120 MWh; scaled by the forecast/solved peak ratio, $2{,}120\times171{,}530/166{,}521=$ **2,183.77 MWh/year** (2,183.7 in the source, from unrounded inputs). That is 3.78 lost hours per event day on average; EUE can grow while LOLE stays the same.

Marginal class accreditation ([[Effective Load Carrying Capability|ELCC]]):

$$
R_c=\frac{EUE^{base}-EUE^{+100MW,c}}{EUE^{base}-EUE^{+100MW,perfect}}
$$

"Perfect" is unlimited MW that never fails; the class is added with its hourly availability. Table 25: base 2,183.70, perfect 2,138.41, [[Onshore Wind Power|onshore wind]] 2,166.83 → $16.87/45.29=$ **37.249%** (posted 37%). 4-hour storage $25.62/45.29=$ **56.569%**, tracking solar $3.37/45.29=$ **7.441%**. Adding 100 MW does not give every resource 100 reliable MW.

**Small standalone example.** Two one-hour load slices of 80 and 100 MW. Two independent 60 MW thermal units, each 90% available, give 0, 60 or 120 MW available with probabilities 0.01, 0.18, 0.81. EUE is $0.01(80+100)+0.18(20+40)=12.6$ MWh. Adding 10 MW of perfect capacity brings it to 8.8; adding an independent class that delivers 10 MW with 50% probability brings it to 10.7. The EUE contribution ratio is **50%**. ELCC in the sense of carrying new load is solved separately, by adding load until LOLE/EUE returns to the same criterion; this class ratio is not automatically the same as that load increase. Turkey's capacity mechanism, as published, does not use this probabilistic measure.

#### K7. MISO: the seasonal reliability curve and ZRCs

[BPM-011 r35, 2026-10-01, Appendix G/M and §5.3, §5.8](https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip) **[P]**:

$$
SF=NetCONE^{annual}/MRI_{0.1},\quad P_s(q)=SF\,MRI_s(q)/days_s
$$

$MRI$ (marginal reliability impact) is the EUE avoided by one perfect MW, in MWh/MW-year; for a small addition it relates to LOLH and is not constant over all quantities. $SF$ is in \$/MWh and $P_s$ in \$/MW-day. With an illustrative Net CONE of \$90,000 and published seasonal LOLH of 0.235/0.014/0.030/0.011 (total 0.290), SF is **310,344.83**. With 92/91/90/92 days the seasonal prices are **\$792.73, \$47.75, \$103.45 and \$37.11**; multiplying by days and summing gives \$90,000/year. The literal [[Reliability-Based Demand Curve|RBDC]] table could not be read; this example shows how the price follows from the model.

The ex-ante and ex-post clearing in the [[Planning Resource Auction]]:

$$
ACP_k^{EA}=\min(SeasonalCONE_k,\ SP_{sys}+SP_{SRIC}+SP_{[[Solar Renewable Energy Certificate|SREC]]}+SP_{[[Locational Capacity Requirement|LCR]]}+SP_{CIL}+SP_{CEL})
$$

$$
ACP_k^{EP}=\min(ACP_k^{EA},\ SP_{sys}+SP_{SRIC}+SP_{SREC}+CONE_k/N_k^S),\quad SeasonalCONE_k=CONE_k/days_s
$$

The duals are system balance, subregional import and export, local clearing, and capacity import and export limits. $N_k^S$ is the number of shortage days. If North's marginal price is \$120 and South's import dual \$80, the zonal prices are **\$120 and \$200**. With $CONE=\$120{,}000$ per MW-year and a 92-day summer, the seasonal cap is **\$1,304.35** per day; one season can pay as much as a year's gross CONE, four seasons 4×. Dividing annual CONE by four first wrongly shrinks this cap.

For Schedule 53, $ISAC=0.2\,ISAC_{T1}+0.8\,ISAC_{T2}$ and $SAC=ISAC\times Ratio_{UCAP/ISAC}$. T1 is normal availability, T2 the tight RA hours. 68/72 MW and a 0.99 ratio → 71.2 ISAC and **70.488 SAC MW**; at \$424.30 for 92 days, **\$2,751,541** in [[Zonal Resource Credit|ZRC]] revenue. Do not assume every resource uses this Schedule 53 formula; wind and solar class rules are separate.

LSE deficiency and opt-out:

$$
CDC=MW_{def}\times2.748\times(CONE^{annual}/365)\times days_s
$$

$$
FinalPRMR=\sum_{[[Federal Coal Lease|LBA]]}(CPD-FRP+FRS)(1+TL)(1+PRM+Adder_{optout})
$$

$CPD$ is [[Coincident Peak|coincident peak]] demand, $FRP/FRS$ full-responsibility purchases and sales, $TL$ the loss rate. 50 MW, \$120,000 CONE, 92 days → **\$4,155,879**. Opt-out example: $(1{,}000-50)\times1.025\times1.1=$ **1,071.125 MW**. Public data are the PRA results, SAC/ratio and opt-out postings; unit availability is private. Turkish LSEs have no seasonal MW obligation like this.

#### K8. NYISO, ISO-NE, California and SPP do not sell the same capacity product

**NYISO.** [MST §5.11.5, §5.14.1.2, 2026-08-25](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) **[P]**:

$$
REQ=(1+IRM)L^{peak},\ s=ICAP/REQ,\quad
P^{ICAP}(s)=\min\{P_{max},\max[0,P_{100}(Z-s)/(Z-1)]\},\quad
P^{UCAP}=P^{ICAP}/(1-d_{peaker})
$$

$P_{100}$ is the price at requirement in \$/kW-month, $Z$ the zero-crossing ratio, $P_{max}=1.5\,C_{peaker,month}$, $d_{peaker}$ the reference derating. Winter 2026/27 NYCA: $P_{100}=4.13$, $Z=1.12$, cap 14.16. With supply at 105.8% of requirement the price is **\$2.13383/ICAP-kW-month**; with an illustrative 35% derating, **\$3.28282/UCAP-kW-month**, or **\$328,282/month** for 100 MW. A nested locality price never falls below its parent. Do not mix a resource's [[Capacity Accreditation Factor|CAF]] with the peaker derating used to convert the price. Public data are the ICAP monthly spot reports and curves; access to the Summer 2026 curve and the manuals remained open. A monthly budget in Turkey does not mean monthly capacity clearing.

**ISO-NE.** The [2026-03-30 order accepting CAR-PD](https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf) **[P]**: the first ACA is in May 2028 for delivery 2028/29; [[Forward Capacity Auction 18|FCA 18]] is the last forward auction ([[Forward Capacity Market]]). [[ISO-NE Capacity Auction Reforms|CAR-SA]]'s seasonal MRI details are, as of 2026-11-01, a **proposal**. From the [2026-05-08 seasonal rate memo](https://www.iso-ne.com/static-assets/documents/100035/a07g_2026_05_12-14_mc-rc_carsa_seasonal_payment_rate_calculation_memo.pdf) **[P, proposal]**:

$$
P(q)=NetCONE\frac{MRI(q)}{MRI(NICR)},\quad MRIC=rMRI\cdot MCap
$$

$$
12\,NetCONE\,QC=6\,SPR_s\,MRIC_s+6\,SPR_w\,MRIC_w,\quad SPR_s/MRI_s=SPR_w/MRI_w
$$

$$
SPR_j=\frac{2\,NetCONE\,QC\,MRI_j}{MRIC_s\,MRI_s+MRIC_w\,MRI_w}
$$

$QC$, $MCap$ and $MRIC$ are in the same capacity unit; $[[Strategic Petroleum Reserve|SPR]]$ is in \$/MRIC-kW-month. Net CONE \$9.078, QC 300 MW, seasonal MRIC 270/200, MRI 0.00024/0.00036 → **\$9.55579 and \$14.33368**; the two seasons total **\$32,680.8 thousand**, the same as the annual $9.078\times12\times300{,}000$. This is not a CAR-SA price forecast.

On the load side, [MR1 III.13.7.5](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf) **[P]**:

$$
Charge_{p,z}=CLO_{p,z}\,ZoneCosts_z/ZCO_z,\quad
ZoneCosts_z=TotalCosts\frac{ZCO_z\,CCP_z}{\sum_kZCO_k\,CCP_k}
$$

$ZCO=(\sum CSO+HQICC)\times$ the zone's coincident-peak share; $CLO$ is the LSE's obligation in kW. For FCA 18, 31,556,000 kW × \$3.58 = \$112,970,480/month; adding 1,041 MW of HQICC brings total ZCO to 32,597 MW. A single-zone example with a 1,000 MW CLO pays **\$3,465,671/month**, excluding reconfiguration and other adjustments. This is not the same allocation key as Turkey's cost recovery through the transmission tariff.

**California.** The [[California Public Utilities Commission|CPUC]] and CAISO documents could not be read from the network. The 18% PRM and [[Slice of Day|slice-of-day]] framing come from a search summary of the [Track 3 fact sheet](https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/resource-adequacy-homepage/oga-fact-sheet-on-track-3-decision-final.pdf) **[S]**. A teaching model:

$$
\forall h:\quad\sum_rCountedMW_{r,h}+Dis_h-Ch_h\ge L_h(1+PRM),\quad
SOC_{h+1}=SOC_h+\eta_c\,Ch_h\,\Delta t-Dis_h\,\Delta t/\eta_d
$$

Counted MW is not the exact application of official NQC, and these equations are stricter than the CPUC's test. Its template caps a battery at its NQC, energy / 4, in every hour and compares the day's total excess with the charging energy ([User's Guide rev. 39](https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/resource-adequacy-homepage/resource-adequacy-compliance-materials/guides-and-resources/sod-template-users-guide-version-39.pdf), pp. 31-33). The lesson `muzayedesiz-yeterlilik` works it through. An illustrative peak of 973 MW × 1.18 = **1,148.14 MW**; with 620 firm MW and solar at zero, the gap is 528.14. A 120 MW battery can cut the gap by at most 120 in a single hour, and the next hour's energy depends on [[State of Charge|SOC]]. The research's full 24-hour LP, under its own assumptions, found 434.32 MW of flat procurement; that is neither a compliance check nor a public RA price. RA contracts are bilateral, and the current penalty/RAAIM equation remains open work.

**SPP.** [Resource Adequacy Workbook v11, 2025-12-05](https://www.spp.org/documents/45078/resource_adequacy_workbook_instruction_manual.docx) **[P]**:

$$
NPD=Peak-FirmPurchases+FirmSales-DR,\quad RAR=NPD(1+PRM),\quad Deficiency=\max(RAR-TotalCapacity,0)
$$

$2{,}000-100+40-60=1{,}880$ MW; at an **assumed** 16% PRM → 2,180.8; with 2,110 of capacity, **70.8 MW** short. Corrected 2026-12-28 from Attachment AA §13 and §14 (effective 2026-04-26, ER26-1489): the payment is the shortfall in accredited MW × 1,000 × CONE (\$139.85/kW-year) × 125%, 150% or 200%, and the factor rises as the whole region gets tighter. 70.8 MW would cost \$12.4, \$14.9 or \$19.8 million. The 16% is a base margin (16% summer, 36% winter). The tariff test uses the accredited margin, 7.06% for summer 2026 and 15.28% for winter 2026/27, so this example shows the arithmetic, not a real bill. Accreditation, including PBA, ELCC and Fuel Assurance, and the seasonal requirement must be brought onto the same MW basis. Turkish retailers face no compliance test like this.

#### K9. PJM and ISO-NE performance: the same short interval, different rates and limits

**PJM.** [Attachment DD §10A–10B, 2026-06-27](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf), [M18 §8.4A, §9.1.10](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf) **[P]**. The calculation covers the area under the Emergency Action ([[Capacity Performance]]):

$$
BR_i=\min\left(\frac{Gen_i+Stor_i+\max(NetImports_i,0)+Bonus_i^{DR}+Bonus_i^{PRD}}{\sum UCAP^{gen+stor}},1\right)
$$

$$
Expected_{r,i}=UCAP_r\,BR_i,\quad Short_{r,i}=\max(Expected_{r,i}-Actual_{r,i},0),\quad
Rate=NetCONE^{ICAP}D/(30\times12)
$$

$$
Charge=Short\times Rate,\quad AnnualLimit=1.5\,RCP_{BRA}\,UCAP^{max}D
$$

$BR$ is the [[Balancing Ratio]]. For DR, expected is its own committed MW. Actual is eligible energy plus reserve and regulation assignments; excusal rules apply separately, and intervals are not netted against each other. $D$ is the number of days in the delivery year; the rate is in \$/MW per five-minute interval. With the 2028/29 RTO Net CONE of 257.297 the rate is **260.87057**; $BR=122{,}000/137{,}000=0.890511$. 500 UCAP MW with actual 120: short **325.25547**; charge **\$84,849.58 per interval**, **\$24.44 million** over 288 intervals. The limit is $1.5\times325\times500\times365=$ **\$88,968,750**.

**One rate for the whole region (corrected 2026-12-28):** on 2025-02-14 FERC accepted a single rate based on RTO Net CONE from 2026/27 (190 FERC ¶ 61,088, ER25-682), and M18 applies it. PJM's posted §10A page still says "for the LDA". In 2028/29 every LDA, [[Commonwealth Edison|ComEd]] and DOM included, therefore pays \$3,130.45/MWh. Audit B's \$5,544.74 (ComEd) and \$1,644.34 (DOM) show only what the old LDA rule would have given. Bonus also carries a scheduling cap:

$$
Bonus_{r,i}=\max[\min(Actual_{r,i},Scheduled_{r,i})-Expected_{r,i},0],\quad
Credit=Pool\cdot Bonus_r/\sum Bonus
$$

150 MW of physical over-performance, but only 50 MW of headroom in the schedule, against 2,000 MW of total bonus and a \$240 million pool → **\$6 million**, not \$18 million. Self-scheduled resources are also bounded by LMP Desired MW. From 2028/29, the non-[[Performance Assessment Interval|PAI]] DR/PRD Non-Curtailment charge is half the rate. 100 MW short, 40 MW over, rate \$260.87: the pool is \$13,043.50; over-performers get \$5,217.40 and LSEs \$7,826.10. `ToOver=Pool×min(ΣBonus/ΣShort,1)`. Those who fall short fund it; in this line the remainder goes back to load.

**ISO-NE.** [MR1 III.13.7.2–13.7.4, effective 2026-10-01](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf) **[P]**:

$$
BR_t=\min[(Load_t+ReserveReq_t)/\sum CSO,\ 1],\quad
Score_{r,t}=(Actual_r-BR_t\max(CSO_r,0))\,\Delta t,\quad CPP=Score\times PPR
$$

$Actual$ is energy plus Reserve Quantity for Settlement, in MW; $CSO$ is the [[Capacity Supply Obligation]] in MW; $\Delta t=5/60$ h. The tariff uses output as an interval quantity; with MW inputs, the hour conversion is kept visible here (the 5/60 follows from the \$/MWh rate but is not printed in the rule). Audit A adds that $Load_t$ is not system load: it is the sum of Actual Capacity Provided excluding reserve designations, $ReserveReq_t$ depends on which requirement was violated, and in a zone with two conditions the higher ratio applies. **The PPR is \$3,500/MWh after 2026-09-01**; the 9,337 on the FCM web page was stale. With 23,000 load, 2,300 reserve and 28,000 CSO, BR is 0.903571. In one interval, a tripped unit with 400 MW CSO scores **−\$105,416.67**; one with 300 MW CSO producing 300 earns **+\$8,437.50**; one with zero CSO producing 50 earns **+\$14,583.33**. Two hours out for the 400 MW unit cost −\$2.53 million; against a base of 400,000 kW × \$3.58 = \$1.432 million, the month nets **−\$1.098 million**, which does not reach the monthly stop-loss in this example.

The stop-loss calculation excludes the CPPs tied to any interval's Actual Capacity Provided above the resource's own CSO (III.13.7.3.1 and III.13.7.3.2(c)). The monthly charge limit is $FCA_{starting}\,CSO$. The floor on cumulative annual performance payments, with $MaxCSO$ in kW:

$$
StopLoss=MaxCSO\,[3(FCA_{clearing}-FCA_{starting})-12\,FCA_{clearing}]
$$

400,000 kW, \$3.58 and \$14.525 → **−\$30.318 million gross performance**, and **−\$13.134 million net** after 12 months of base payment. Using the second as the gross charge limit is wrong. Any deficiency is shared monthly among resources with positive scores; a gap caused by the stop-loss passes to resources not at their limit in proportion to CSO. The \$3,500 cannot be counted as certain cash for every bonus without the full redistribution step.

For a System-Backed Export, $NetSBE^{gen}=\min(Output+RQS-Export,0)$; for other sales $\min(Purchases-Sales,0)$; $Charge=NetSBE\times\Delta t\times PPR$. 150 export, 100 output, 20 reserve → **−\$8,750 per interval**. Unless stated otherwise, the System-Backed Export Charge does not count as a CPP and is not added automatically to the resource stop-loss pool (III.13.7.2.A.2). Public data are the scarcity summaries and event reports; unit charges are private. Turkey's KÜPST (the charge for deviating from the finalized generation plan) applies every hour to plan deviation, and the capacity mechanism's monthly 20% instruction test is also a separate product from this emergency performance transfer.

#### K10. Capacity deficiency and ERCOT's energy-only arithmetic

PJM [M18 §9.1.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf) **[P]**: for a daily shortage caused by a fall in AUCAP, the rate is WARCP; for any other shortage it is $WARCP+\max(0.2\,WARCP,20)$ \$/MW-day. WARCP \$325, a 50 MW shortage of which 30 MW comes from an accreditation drop: $30\times325+20\times390=$ **\$17,550/day**. This is not a PAI penalty; it is a separate obligation shortfall.

ERCOT has no [[Capacity Market|capacity auction]]; it relies on energy and AS scarcity revenue ([[Energy-Only Market]]). An assumed CT fixed-cost need of \$140/kW-year, a price at the \$5,000 VOLL limit and \$40 variable cost require $140{,}000/(5{,}000-40)=$ **28.23 hours/year** of revenue at that limit. That does not replace a full-year price simulation.

The circuit breaker under [16 TAC §25.509](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509) **[P, statute copy]**:

$$
POC_d=10\,GasIndex_d,\quad PNM_y=\sum_t\max(RTEP_t-POC_d,0)\,minutes_t/60
$$

The Gas Index is in \$/MMBtu and 10 MMBtu/MWh is the heat-rate proxy; [[Peaker Net Margin]] (PNM) is in **\$/MW**, and the threshold of \$315/kW-year is **\$315,000/MW**. Gas at \$3.20 and four 15-minute prices of 5,000/2,500/60/25 → **\$1,866/MW**. If the threshold is crossed, the day-ahead offer cap and VOLL drop from \$5,000 to \$2,000 from the second day after the crossing, for the rest of the year; the real-time offer cap is \$2,000 already ([Nodal Protocols §4.4.11.1(3), p. 4-79](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx)). Summing 15-minute data without the hour factor overstates by four times. Daily PNM must be published, but the file could not be read.

[16 TAC §25.508](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-508) sets the [[Mandatory Reliability Standard|reliability standard]] at **0.1 events/year**, with duration under 12 hours and a 1% exceedance tolerance; do not confuse it with PJM's 0.1 **days/year**. The [[Performance Credit Mechanism|PCM]] is a program conditioned by [HB1500 §39.1594](https://capitol.texas.gov/tlodocs/88R/billtext/html/HB01500F.htm) **[P]**; there is no implemented clearing formula. Its conditions are a central, single regional price; dispatchable availability; a cap on forward bids; a nonperformance penalty; RTC as a prerequisite; and a \$1 billion annual net limit. A simple scale example: 80,000 MW × 30 eligible hours gives $1\text{ billion}/(80{,}000\times30)=$ **\$416.67/MWh-credit**, and 500 MW × 28 hours = **\$5.833 million**. This is not a full settlement model of the statutory definition; and because of the gross/net cost difference, capping all payments directly at \$1 billion is not a settled rule either. The information that the program is shelved comes from a single trade-press source **[S]**; the date was not confirmed against a primary record. Turkey's capacity top-up grows when PTF is low; the PCM is triggered the opposite way, by availability in tight hours.

#### T10. The Turkish capacity mechanism: budget first, then two allocations

[Capacity Mechanism Regulation (Kapasite Mekanizması Yönetmeliği) Art. 5, 7–11, including the 2026-01-01 amendment](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf) **[P]** (see [[Turkish Capacity Mechanism Regulation]]). The source and plant allocation of the first 50%:

$$
KAO_{i,f}=\frac{SMB_{i,f}KG_{i,f}KKO_i}{\sum_jSMB_{j,f}KG_{j,f}KKO_j},\qquad
KÖ_{i,p,f}=KAO_{i,f}B_f^{(1)}KG_{i,p,f}/KG_{i,f}
$$

The hourly calculation of the second 50%:

$$
KÖ_p^{raw}=KKO_i\sum_hKG_{p,h}\min[SMB_i,\max(TMB_i-PTF_h,0)]\Delta t_h,\quad TMB=SMB+DMB
$$

$SMB$ (fixed cost component), $DMB$ (variable cost component) and $PTF$ are in TL/MWh; $KG$ (eligible capacity) is in MW; $KKO$ (capacity use rate) is dimensionless; $B^{(1)},B^{(2)}$ are the halves of the monthly budget in TL. When PTF ≤ DMB the full SMB is paid; when DMB < PTF < TMB, the gap $TMB-PTF$; when PTF ≥ TMB, nothing. $KG$ drops to EAK (available installed capacity) when EAK is lower and to zero during an outage; for part months the eligible days are averaged.

If the second route's total exceeds its budget, domestic fuel comes first. If domestic demand $Y\le B^{(2)}$, the other payments are $KÖ_d^{raw}(B^{(2)}-Y)/\sum_dKÖ_d^{raw}$; if $Y>B^{(2)}$, only domestic plants are paid, $KÖ_y^{raw}B^{(2)}/Y$, and the others get 0. Budget 505 million, domestic 300 and others 400 → the others' scale is **0.5125**; with domestic at 600 → scale **0.841667** and others 0.

**Examples.** June 2026 TEİAŞ parameters: SMB 420.396, DMB 3,283.50 → TMB **3,703.896**. An illustrative 500 MW plant with KKO 0.40: if 13 hours sit below DMB and the $(TMB-PTF)$ values of the 8 middle hours sum to 1,995.938 TL/MWh, then $0.4\times500\times(13\times420.396+1{,}995.938)=$ **1,492,217.20 TL**. The three hours above TMB pay zero. The full hourly PTF series behind the inputs is in the baseline. First route: gas 12,000 MW, SMB 420.396, KKO 0.40; coal 3,000 MW, SMB 500, KKO 0.55 → gas share **70.9803%**; with a 505 million half-budget, an 800 MW gas unit receives **23,896,716 TL**.

The [TEİAŞ June 2026 list](https://webim.teias.gov.tr/file/218f9d17-2d6b-40ba-b8b5-48b165c3b000?download) gave 17 gas plants and **1,009,999,999.97 TL** in total in the earlier research **[L]**. Ten plants received 70.7 million, exactly 7% of the budget; no **7% legal cap** can be inferred from this observation, and no related decision was found. The [parameter file](https://webim.teias.gov.tr/file/fef61557-c33a-4928-a6e1-ed9976e15df0?download) gives the input values; the index weights and all source KKO decisions were not read. No price-update formula was invented. Results are published not on EPTR but in monthly TEİAŞ lists, with the fields `Organizasyon`, `Santral`, `Yakıt Tip` and `Ödenecek Tutar(TL)`; there is no MW column. Revenue per installed MW for the 70.7 million cannot be computed without the plants' actual MW.

### FTRs, virtuals and hedges: knowing the price is not knowing the payout

This chapter draws on the rights and hedging research (`data/research_notes/EPTR benzeri ABD veri sistemleri/14-calc-ftr-virtuals-hedging.md`) as corrected by audit B (`18-verification-calc-b.md`). S21 to S24 covered how the congestion fund is accounted for. Here the questions are how a right is created, how it is bought and sold, and which risk it leaves open.

#### H1. FTR obligations and options

[PJM M06 Rev.35, 2026-09-24, §1.2, §6.1, §8.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf) **[P]**:

$$
TA_h^{obl}=q(C_{sink,h}^{DA}-C_{source,h}^{DA})\Delta t_h,\quad
TA_h^{opt}=q\max(C_{sink,h}^{DA}-C_{source,h}^{DA},0)\Delta t_h
$$

$$
Profit=\sum_hActualCredit_h-qP_{auction}
$$

$q$ is MW, $C$ is the day-ahead congestion component only, in \$/MWh, and $P_{auction}$ is \$/MW for the period. $TA$ is the target allocation in dollars; the actual credit depends on funding. An option pays nothing when the path spread is negative; an obligation pays it. A [[Financial Transmission Right]] needs no [[Physical Delivery|physical delivery]] and does not hedge losses. MISO sells obligations only. NYISO calls the product a TCC. ISO-NE's option service depends on a required software condition. ERCOT's CRR settles on the total DASPP difference: sink minus source, times quantity ([ERCOT CRR settlement deck, September 2026, p. 40](https://www.ercot.com/files/docs/2026/02/23/2026_09_Settlement_CRR.pdf), read 2026-12-28) **[P]**. The payment can be reduced when the sink is a resource node (pp. 38-46). CAISO CRR settlement was not verified.

Worked example: 50 MW for the 352 peak hours of December 2026, bought at \$4.20/MWh, with a realized average congestion spread of \$6.35. Cost **\$73,920**, target **\$111,760**, profit at full funding **\$37,840**. In a simple case where every positive target is paid at 95%, profit is **\$32,252**. If there are negative targets, one average funding factor cannot be applied to every hour. PJM's public annual auction workbook gives `Cleared MW`, `Obligation MCP`, `Option MCP` and source/sink PNODEID; these must be matched to an actual holding. Turkey has no nodal congestion spread inside its single PTF (Piyasa Takas Fiyatı, the day-ahead clearing price), and a cross-border physical capacity right is not the same product.

#### H2. SFT and contingencies: the supply of rights is the grid itself

[M06 §9.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf), [MISO BPM-004 r29, 2026-07-31, Appendix A](https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip) **[P]**:

$$
D_{l,k}=H_{l,source_k}-H_{l,sink_k},\quad
\sum_{obl}q_kD_{l,k}+\sum_{opt}q_k\max(D_{l,k},0)\le F_l-U_l
$$

The [[Simultaneous Feasibility Test]] runs separately for each direction and each contingency. $H$ and $D$ are dimensionless [[Power Transfer Distribution Factor|PTDFs]], $F$ is the normal rating in MW and $U$ is uncompensated parallel flow in MW. Counterflow from an option is not counted as creating capacity. For an outage of line $c$:

$$
D_{l,k}^{(c)}=D_{l,k}+LODF_{l,c}D_{c,k},\quad LODF_{l,c}=D_{l,c}/(1-D_{c,c})
$$

This is standard DC algebra. When $D_{c,c}=1$ the outage islands the network and the fraction is not used. The post-contingency rating $F_l^E$ enters separately.

Take a triangle A/B/C with equal reactances and C as slack. The factors on line AC are 2/3 for A and 1/3 for B. Rights of 600 MW A→C and 300 MW B→C use **500 MW** of AC. Adding 150 MW A→B makes it **550**. Adding a 75 MW C→A obligation brings it back to **500**. The same counterflow as an option would not count as relief. With BC out, both AC factors become 1, and the first portfolio loads AC to **900 MW**; with an emergency rating of 800 it fails. The public files `contingencies-modeled`, `transmission-outages`, `uncompensated-flow` and `Binding Constraints` are the model's inputs. Turkey's NTC and inter-zonal capacity checks belong to the same family of physics, but they are not a feasibility test on a portfolio of financial rights.

#### H3. The FTR auction dual and degeneracy

[BPM-004 §10.1.3, §4.10.7](https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip) **[P]**:

$$
\max_x\sum_bp_bx_b-\sum_op_ox_o\quad\text{subject to SFT and }0\le x\le Q
$$

$$
P_k^{obl}=\sum_l(\mu_l^+-\mu_l^-)D_{l,k},\quad
P_k^{opt}=\sum_l\{\mu_l^+[D_{l,k}]^++\mu_l^-[-D_{l,k}]^+\}
$$

Bids, offers and prices are \$/MW for the period; the dual $\mu$ is the value of line capacity. Existing rights stay in as fixed flows. In the earlier research's five-bid example the only binding constraint is the AC limit of 500, with dual **57**. Prices: AC 38, BC 19, AB 19, CB −19, AC option 38. Revenue **\$28,500**, objective \$29,300. The awards are not unique, though: AC obligation 650 with BC 0 gives the same result as AC 400 with BC 500. A match on prices and objective does not prove that one cleared-MW portfolio is the right one. Add a second constraint with $D=-1/3$ and dual 30, and the obligation price becomes 38−10 = **28** while the option stays at **38**.

In the earlier live check, PJM round 4's 134,067 obligation rows matched the nodal sink−source price difference, and its 5,296 option rows satisfied option ≥ obligation **[L]**. But round 4's sum of dual × limit could not be fully reconciled with auction revenue once existing positions and round shares were taken into account, and the small theoretical example does not close that gap. 2026/27 revenue of \$3,755.8 million against \$1,895.3 million for 2025/26 is an increase of **98.1639%** ([IMM Q2 2026 §13, Table 13-47](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf), read 2026-12-28). The \$1,875.3 million printed in that report's overview does not give the monitor's own 98.2%. The common ground with PTF clearing in Turkey is the optimization; here the product is a path right, not MWh.

#### H4. ARR allocation, self-scheduling and funding

[M06 §2.2, §4.2–4.5](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf), [M28 §17.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) **[P]**. For a network peak of $N$ MW, Stage 1A ≤ 0.6N; Stage 1B ≤ N − 1A; each of Stage 2's two rounds gets half of the remaining peak. There are exceptions that protect Stage 1A, so the proration below is not applied blindly at every stage:

$$
a_i=F\frac{R_i}{\sum_jR_j}\frac1{e_i},\quad
TA_i^{ARR}=\sum_{round=1}^R(q_i/R)(P_{sink,round}-P_{source,round})
$$

$R_i$ is the requested MW, $e_i$ the request's effect on the binding line and $F$ the line's limit. A 50 MW line with two 200 MW requests and effects of 0.50 and 0.25 gives PJM awards of **50 and 100 MW**. MISO's weighted least-squares reduction, $\min(r_1^2+r_2^2)/200$ subject to $0.5r_1+0.25r_2\ge100$, gives reductions of 160 and 80 and awards of **40 and 120**. The physical feasible set is the same; the fairness of the allocation differs.

A 100 MW PJM [[Auction Revenue Right]] from [[PJM Western Hub|Western Hub]] to DOM, with four annual-round spreads of 101,123.40 / 101,616.00 / 98,782.99 / 101,775.77 \$/MW and 25 MW in each, has a target of **\$10,082,454**. A [[Self-Scheduled FTR|self-scheduled FTR]] bought at 25% in each round costs the same. The equality of ARR target and FTR cost does not remove a funding shortfall. MISO's conversion price:

$$
P=\frac{\sum_jP_jX_j+(X-\sum_jX_j)(\sum_jP_j/3)}X
$$

$X$ is total ARR MW and $X_j$ the MW converted in round $j$. The exhibit total is \$300,000 / 150 MW = **\$2,000/MW**.

Positive ARR targets are funded at $\kappa=\min[1,(A-\sum_{TA<0}TA)/\sum_{TA>0}TA]$; negative targets are collected in full. Targets of +100, +80 and −30 with revenue of 120 give $\kappa=5/6$ and credits of **83.333 / 66.667 / −30**. FTRs use S21's pool $A_h=CR_h^{DA}+JOA_h^{DA}-\sum TA_h^-$. **Only the day-ahead JOA value** enters; the real-time JOA value goes to [[Balancing Congestion|balancing congestion]]. With revenue of 24,000, positive targets of 24,000 and 10,000 and a negative target of −4,000, the ratio is 28,000/34,000; credits are **19,764.71 / 8,235.29 / −4,000**, leaving a shortfall of 6,000. If 4,500 of extra funds arrive within the month, 1,500 carries to the next stage. MISO's guarantee and uplift, ISO-NE's monthly and year-end treatment and NYISO's transmission-owner residual are not the same as PJM's waterfall; S21 separates them. PJM's public ARR credits workbook gives targets and zonal totals. Turkey has no equivalent of an ARR.

#### H5. FTR and virtual collateral: price and collateral are separate

[PJM Attachment Q §VI, effective 2026-03-10](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf) **[P]**:

$$
CR^{FTR}=\max\{\max(IM-ARR-MTA,0.10MWh)-RG,0\}
$$

$IM$ is the 99% historical-simulation [[Initial Margin|initial margin]], $ARR$ the related ARR credits, $MTA$ mark-to-auction and $RG$ unpaid realized gains or losses, all in dollars. \$0.10/MWh is the volume floor. For a balance-of-year obligation portfolio, IM is 20% straight sum plus 80% weighted root-sum-square; for long-term it is a straight sum. A simple scalar IM does not reproduce a VaR model. For options, $IM^{opt}=\sum(cost-HV)$ with $HV=(0.5V_1+0.3V_2+0.2V_3)(1\pm0.10)$, adjusted up for counterflow paths and down for prevailing-flow paths.

IM \$1.3m, ARR \$0.2m, MTA −\$0.15m, volume 2m MWh and RG \$50,000 give **\$1,200,000 of collateral**. An option costing \$20,000 with yearly values of 18, 22 and 26 thousand has HV 20,800 × 0.9 = 18,720 and a contribution of **\$1,280**. Collateral is not an expense; the cost of financing it is.

For virtuals:

$$
VCE=\sum\max(Q^{bid},Q^{offer})NRP+\sum|Q^{bid,clr}-Q^{offer,clr}|NRP+E^{UTC}
$$

$$
E^{UTC}=\sum Q^{bid}(b-RP)+\sum\max[0,Q^{clr}(c-RP)]
$$

$NRP$ is the [[Nodal Reference Price]], the 97th percentile of the prior-year DA−RT difference over the same two-month window; $RP$ is the UTC historical spread reference; $b$ and $c$ are the bid and cleared UTC prices. Quantities are MWh. The text left open whether the UTC's negative-hourly-contribution proviso also reaches the first term, so the example uses only positive terms. 50 MW INC / 30 MW DEC × 24 hours at NRP 38 gives 45,600 for bids plus 18,240 for the prior clear. 100 MW UTC × 24 with bid 20 and RP −3 gives 55,200; cleared at 13.5 against RP 1.5 gives 28,800. Total **\$147,840**. NYISO load-group [[Collateral Requirement|credit support]] is $CS=(1/3)P97_{1yr}+(2/3)P97_{5yr}$; with 36 and 45 this is 42, and 200 MW × 16 × 42 = **\$134,400** ([MST §26.4.2.6](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf), 2026-10-21 **[P]**). Participant exposure is not public. Turkish GÖP/VEP collateral (day-ahead and forward market) carries a similar credit risk, but it is not the same calculation on spread percentiles.

#### H6. INC, DEC and UTC: uplift after the gross spread

[PJM OA Schedule 1 §1.10.1A](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf), [M28 §3.8, §5.3, §8.2, §9.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) **[P]**:

$$
\Pi^{INC}=q(P^{DA}-\bar P^{RT})-qu^{INC},\quad
\Pi^{DEC}=q(\bar P^{RT}-P^{DA})-qu^{DEC}
$$

$$
\Pi^{UTC}=q[(P_{sink}^{RT}-P_{source}^{RT})-(P_{sink}^{DA}-P_{source}^{DA})]-qu^{UTC}
$$

$q$ is hourly MWh and $u$ the uplift rate in \$/MWh. PJM closes in real time at the average of twelve 5-minute LMPs. An [[Up-to Congestion Transaction|UTC]] clears against the total LMP spread within a −\$50/+\$50 bid band and carries the **congestion plus loss** difference; the energy component cancels between two equal-quantity ends. MISO closes a virtual at its [[Pricing Node|CPNode]] against the hourly RT [[Ex-Post Price|ex-post price]]; its spread product is not the same. ERCOT's PTP is economically similar, but its protocol detail was not read.

An East [[Increment Offer|INC]] of 50 MWh at DA \$62.40 against an RT average of \$55.091667 earns a gross **\$365.4167**. Simple averages of H1 2026 daily rates: RTO deviation 1.288 + East 0.958 + LOC 0.875 + canceled resources 0 = 3.121, leaving **\$209.3667**. A [[Decrement Bid|DEC]] at the same place nets **−\$521.4667**. These are not the exact fees of any trading day, because the rates are set day by day. Virtuals do not pay the dispatch-differential LOC rate (0.002 on average): M28 §5.3.6 charges it to real-time load and exports **[P]**. Rate and administrative-fee uncertainty belongs in the risk model.

A 100 MWh UTC with DA source 31.20 / sink 44.70 and RT 30.10 / 50.90 moves the spread from 13.50 to 20.80, a gross 730. The UTC rate is 0 + 1.288 + 0.958 = 2.246, leaving **\$505.40**. It is not charged uplift as a separate INC plus DEC would be. Pool allocation is $Charge_p=C_{pool}Volume_p/\sum Volume$, with volume found after netting at the same location and the withdrawal/injection rules. Public LMP feeds give the open prices; without cleared trades and daily statements net profit cannot be rebuilt. In Turkey the GÖP–GİP spread (day-ahead to intraday) sits between two forward markets; there is no automatic close-out of a virtual at the dispatch price.

#### H7. FTR forfeiture: the credit you inflated with your own virtuals

[OA Schedule 1 §5.2.1(b)–(c)](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf), [M06 §8.6](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf) **[P]**. If the portfolio's virtual effect on a binding constraint exceeds $\max(0.1\,MW,\;0.10F_l)$ and the DA path spread is above RT, the attributable congestion credit is clawed back, capped at the profit above the hourly FTR cost:

$$
Forfeit=q\max\left[0,\min\left(\sum_{l\in trigger}|\mu_lD_{l,FTR}|,TA/q-P/H\right)\right]
$$

$P$ is \$/MW for the period, $H$ hours in it, and $TA/q$ is \$/MW for one hour. This is the text reduced to a small example; the portfolio trigger and all the exceptions matter. A 100 MW line gives a threshold of 10; the virtual effect is 14; DA 22, RT 6; dual 80 × dfax 0.25 = 20; cost 5, profit 17. 50 MW × min(20, 17) = **\$850**. Forfeiture is a separate billing line, and the monitor's public total does not give a unit result. Turkey has no automatic FTR credit, so there is no direct counterpart.

#### H8. Basis, spark, dark and heat rate

$$
Basis_{n,H}=P_n-P_H=(C_n-C_H)+(L_n-L_H),\quad P_H=\sum_iw_iP_i,\ \sum_iw_i=1
$$

$C$ and $L$ are the congestion and loss components (\$/MWh) and $w_i$ the hub's node weights. A load that buys forward at the hub, consumes DA at its node and holds a full-MW hub→node FTR pays $F+Basis-(C_n-C_H)+P_{FTR}/H=F+(L_n-L_H)+P_{FTR}/H$. RT deviation and underfunding stay open. [M06 §6.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf) and [BPM-004 §4.3](https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip) **[P]**. On 2026-10-30 HE18, ISO-NE hub 40.35 / node 38.45, congestion 0.01 at both, losses 0.37 / −1.53: [[Hub-to-Node Basis|basis]] **−1.90**, FTR **0**. MISO the same hour, hub 77.34 / node 109.48: basis **32.14** = 35.93 congestion − 3.79 loss. With a \$60 forward, unhedged cost is 92.14 and **56.21** after a full FTR, before the FTR's cost. These are price rows read in the earlier research **[L]**.

The [EIA spark definition](https://www.eia.gov/todayinenergy/detail.php?id=9911) **[P]**, extended:

$$
SS=P-HR(G+B_g)-V-HR\,e_gA,\quad
DS=P-HR_c(p_c/h_c)-V_c-HR_c e_cA
$$

$$
IHR=P/G,\quad IHR^{net}=(P-V)/(G+B_g),\quad\eta=3.412/HR
$$

$HR$ is MMBtu/MWh; gas $G$ and basis $B_g$ are \$/MMBtu; VOM $V$ is \$/MWh; coal price $p_c$ is \$/[[Short Ton|short ton]] and [[Heat Content|heat content]] $h_c$ MMBtu/short ton. Emissions $e$ and allowance price $A$ must be in **the same kind of ton**. P 64.89, G 3.10, B 0.45, HR 7, V 3: gross 43.19, delivered 40.04, net **37.04**. With an illustrative RGGI price of \$22/short ton and gas at 0.0583 short ton/MMBtu, carbon is 8.9782 and the net is **28.0618**. Multiplying 0.053 metric tons by RGGI's short-ton price was an error. Coal at 52/22, HR 10.5, V 4.5 gives **35.5718** before carbon. IHR 20.9323, net IHR 17.4338, efficiency **48.743%**. In Turkey the same fuel margin is computed from PTF and a suitable gas price, with no nodal basis. [[Public Power Utility|Public power]] prices come from the ICE/[[Energy Information Administration|EIA]] wholesale file, fuel from EIA series, plant heat rates from [[Power Plant Operations Report|EIA-923]]/860. A representative benchmark is not a real unit's margin. See [[Spark Spread]], [[Dark Spread]] and [[Implied Heat Rate]].

#### H9. Tolling intrinsic value and commitment

This is the economic model of a private [[Tolling Agreement]], **not a tariff formula**. $K$ MW, block hours $H_b$, forward $F_b$ \$/MWh, delivered gas $F_g$ \$/MMBtu, fee $f$ \$/kW-month:

$$
V^I=K\sum_bH_b\max(F_b-HR F_g-V,0),\quad Profit=V^I-1{,}000Kf
$$

500 MW, 352 peak / 392 off-peak hours, power 68 / 42, gas 3.55, HR 7, V 3: spreads 40.15 / 14.15 and [[Intrinsic Value|intrinsic value]] **\$9,839,800**. A fee of 9 is a \$4.5m payment, leaving **\$5,339,800**. Who holds availability, ancillary-service and capacity rights depends on the contract.

For actual dispatch, with F1's unit-commitment constraints:

$$
\max\sum_t[(P_t-HR G-V)p_t\Delta t-NL\,u_t\Delta t-SU\,v_t],\quad P^{min}u_t\le p_t\le P^{max}u_t
$$

$u_t$ is the on/off state, $v_t$ the start indicator, $NL$ \$/h no-load cost and $SU$ \$ per start. The start link and minimum up-time are needed as well. The research ran a MILP on MISO [[Indiana Hub|INDIANA.HUB]] prices for 2026-10-30: 500 MW, [[Minimum Stable Generation|Pmin]] 200, gas 5.10, HR 7, V 3, NL \$450/h, SU \$18,000, minimum up-time 4 hours. The unit is on HE7–21 and at 200 MW midday; margin 13,890 − 9,052 + 45,215 − 6,750 − 18,000 = **\$25,303**. The frictionless \$59,105 and the evening-only \$24,515 are not the same model. Ramp, fuel and outages were left out. The audit checked the original solver's result with dynamic programming, and the recovery check solves the same price series again. Prices are public; real plant parameters are private. Turkey's KGÜP (final daily generation plan) planning faces the same economic problem; imbalance and KÜPST (the charge for deviating from that plan) add a recourse cost.

#### H10. Spread options and power options

The [[Kirk Approximation]], with $F_1$ power, $F_2=HRF_g$ fuel cost and $K$ VOM, all in \$/MWh:

$$
a=F_2/(F_2+K),\quad\sigma^2=\sigma_1^2-2\rho\sigma_1\sigma_2a+(\sigma_2a)^2
$$

$$
d_1=\frac{\ln[F_1/(F_2+K)]+\sigma^2T/2}{\sigma\sqrt T},\quad d_2=d_1-\sigma\sqrt T,\quad
C=e^{-rT}[F_1N(d_1)-(F_2+K)N(d_2)]
$$

$T$ is years, $r$ an annual continuous rate, $\sigma$ annual volatility, $\rho$ correlation. Power 34, gas 3.90, HR 7, K 3, vols 0.60 / 0.50, rho 0.60, T 0.5, r 0.04 → **\$6.3696/MWh**. Discounted intrinsic is $e^{-0.02}×3.70=3.6267$; extrinsic is **2.7429 PV**, or **2.7983** undiscounted. Subtracting 3.70 from 6.37 and calling the result "undiscounted" is inconsistent. The original Kirk and Margrabe papers were not opened in the research **[S]**; the model was checked by simulation and is not a market quote.

For a European option on a future, [[Black-76 Model|Black 76]] uses the same $d_1,d_2$ with $\ln(F/K)$: $c=e^{-rT}[FN(d_1)-KN(d_2)]$, $p=c-e^{-rT}(F-K)$. F 68, K 75, vol 45%, T 0.5, r 4% → call **5.8414**, put **\$12.7028/MWh**. On a 352 MWh lot the call is **\$2,056.17**. The [ICE PMI option](https://www.ice.com/products/6590526) **[P]** is American and exercises into the future, so this European approach is not a full American valuation. The [ICE average-price option](https://www.ice.com/products/65898926) **[P]** pays a European cash payoff on the delivery-month average. They are not the same risk.

For the [[Average Price Option|average-price model]], $A=n^{-1}\sum S_{t_i}$, $E[A^2]=F^2n^{-2}\sum_{i,j}e^{\sigma_d^2\min(t_i,t_j)}$, $\sigma_A^2=\ln(E[A^2]/F^2)/t_n$. This is lognormal moment matching. With 22 fixings, flat F 68, K 75, 60% annualized volatility of daily fixings, and a 30-day averaging window starting at 0.5 years, the value is about **\$8.92/MWh**. That volatility is not a real [[Implied Volatility|implied vol]]. A lognormal assumption cannot model negative power prices directly. The current status of listed power options in Turkey was not verified; a 2018 [[VİOP Electricity Futures|VİOP]] document ([[Borsa İstanbul|Borsa Istanbul]] derivatives market) that lists no options does not on its own prove they are absent in 2026.

#### H11. Hour blocks and futures settlement

[ICE PMI](https://www.ice.com/products/6590369), [OPJ](https://www.ice.com/products/6590424) **[P, read 2026-11-01]**. PJM peak is HE08–23 EPT on weekdays that are not [[NERC Holiday|NERC holidays]]; [[ERCOT North Hub|ERCOT North]] is HE07–22 CPT; MISO FTRs are HE07–22 in **fixed EST**. The NERC holiday calendar and the time zone are part of the product:

$$
H^{peak}=16N^{eligibleWeekdays},\quad H^{total}=24D+\Delta DST,\quad H^{off}=H^{total}-H^{peak}
$$

Peak / off-peak / total hours: November 2026 **320 / 401 / 721**; December 2026 **352 / 392 / 744**; March 2027 **368 / 375 / 743**. With December forwards of 68 / 42, the hour-weighted [[Available Transfer Capability|ATC]] is $(352×68+392×42)/744=$ **\$54.3011/MWh**. An equal-day average of daily off-peak prices is not the same as an equal-hour average. Reading the OPJ specification as equal-day is the researcher's interpretation and was not checked against an actual ICE settlement. With 22 weekdays at \$30 and 9 holidays/weekend days at \$36, the day-average is **31.7419**, the hour-average **33.3061**, and on a 392 MWh lot the difference is **\$613.16**. This open reading should not be used as a settled rule.

$$
Profit=N_{lots}c_{MW}H_{block}(FSP-F_{trade})
$$

ICE PMI is a 1 MW lot, 352 MWh in December; 10 lots from 66.25 to 71.40 make **\$18,128**. A cash future creates no physical energy. The CME L1 detail of 5 MW / 80 MWh per peak day comes only from a search summary **[S]**; the contract rulebook returned 403. Use the exact contract specification rather than memorizing 1 MW as the size. The ISO publishes the fixing price; forward settlement strips, [[Open Interest|open interest]] and implied vols are mostly behind commercial access.

#### H12. PPAs: one strike, three different revenues

Private contract models from the [ENGIE/UH presentation](https://uh.edu/energy/_docs/andrepont-jordan-renewables-presentation-r1.pdf) and the [Norton Rose Fulbright VPPA analysis](https://www.projectfinance.law/publications/2020/june/corporate-vppas-risks-and-sensitivities) **[S]**; this is not a universal tariff. $q_t$ is delivered MWh, $K$ the strike in \$/MWh, $P^n,P^H$ node and hub prices:

$$
R^{busbar}_{dev}=\sum q_tK,\quad CFD_{dev\to buyer}=\sum q_t(P_t^H-K),\quad
R^{hub}_{dev}=\sum q_tP_t^n-CFD=\sum q_tK+\sum q_t(P_t^n-P_t^H)
$$

When the CFD is positive the developer pays. Even at the same strike, basis stays with the developer under a hub-settled [[Virtual Power Purchase Agreement]]; RECs, curtailment, floors and the settlement index are defined separately in the contract. With a floating floor, $\max(P^H,floor)$ replaces $P^H$.

Six hours, q 20/70/90/70/20/0; hub 32/22/14/20/48/70; node 30/14/−6/8/44/70; K 28. 270 MWh, hub revenue 5,800, node revenue 2,480. Busbar: developer **7,560**, node-valued buyer −5,080. Hub VPPA: CFD **−1,760**, developer **4,240**, or **\$15.7037/MWh**. If the hub falls to −10 in the third hour the CFD is −3,920; with a zero floor it is −3,020, and the developer receives \$900 less.

$$
Capture=\sum q_tP_t/\sum q_t,\quad CaptureRate=Capture/\bar P^{ATC},\quad
CFD^{fixedShape}=\sum\hat q_t(P_t^H-K)
$$

$\hat q_t$ is the contracted (expected) shape. Hub capture 21.4815 against ATC 34.3333 gives **62.5675%**, a shape cost of −12.8519. Hedging the same 270 MWh as a flat 45 MW over six hours gives a CFD of **+1,710** and leaves the developer **\$770**. With the expected-shape hedge fixed, a 40% output drop gives node revenue 1,488 and CFD −1,760, so **\$3,248 over 162 MWh**; if prices move too, this good result can reverse. Bilateral and [[Power Purchase Agreement|PPA]] prices are private. Public node and hub LMPs are enough for capture, but actual generation and the contract shape are also needed. Turkey has shape and [[Volume Risk|volume risk]] too; the single PTF removes the node–hub basis term.

#### T11. VİOP, VEP, bilateral contracts and embedded options

The [Borsa İstanbul May 2018 contract document](https://www.borsaistanbul.com/files/VIOP_Enerji_Emtia_Sozlesmeleri.pdf) **[P, old]** for the monthly cash future:

$$
FSP=H^{-1}\sum_hKPTF_h,\quad Size=0.1H\ MWh,\quad Profit=N\,0.1H(FSP-F_0)
$$

$KPTF_h$ is the final hourly PTF in TL/MWh. June, 720 hours: one contract from 157 to 160 = **216 TL**. December, 744 hours, 100 contracts from 3,000 to 3,200 = **1,488,000 TL**. The current size and product status should not be taken as operational on the strength of the 2018 document.

[EPİAŞ VEP contract summary](https://www.epias.com.tr/wp-content/uploads/2022/05/Aylik-Baz-Yuk-Elektrik-Kontrat-Ozet-Bilgiler.docx) **[P, 2022 upload]** (VEP is the EPİAŞ physical forward market): 1 lot = 0.1 MW, physical delivery; $Payment=qH P^{match}$, and $VEPM$ enters the energy imbalance quantity. 100 lots = 10 MW, December at 3,000 → **22,320,000 TL**. If in one hour the buyer consumes 8 MWh against a 10 MWh VEP purchase and nothing else, it is 2 MWh long; at the 2,910 price from T4's deficit example it receives 5,820 TL, **180 TL** less than at PTF. A US cash future creates no such physical imbalance.

Bilateral 100 MWh × 3,150 with actual output 88, short 12 × 3,604 → **271,752 TL**, excluding KÜPST. A position opened in GÖP and left to imbalance yields $q(PEDF-PTF)$ or $q(PTF-NEDF)$, where PEDF/NEDF are the positive/negative imbalance prices **with all of T4's branches**. Deficit, PTF 3,000 / SMF 3,400 (SMF is the system marginal price): long −90, short −604 TL/MWh. Surplus, 3,000 / 2,500: long −650, short −90. In the ceiling branch, $4{,}500×1.05×1.06=$ **5,008.50**; writing only $\max(PTF,SMF)(1+k)$ loses this branch. Buying 20 MWh at 3,000 in GÖP and selling at 3,120 in GİP earns **2,400 TL**; this is a forward trade that closes a physical obligation, not a virtual.

The capacity mechanism's second-route top-up from T10, before the budget cut:

$$
\text{KÖ}_h=KKO\,KG[(TMB-PTF_h)^+-(DMB-PTF_h)^+]\Delta t
$$

$\text{KÖ}_h$ is the hourly capacity payment in TL, $KKO$ the applicable ratio and $KG$ the capacity in MW. It is the difference of two puts. With SMB 900, DMB 2,800, TMB 3,700 (the mechanism's fixed-, variable- and total-cost references, TL/MWh), KKO = 1 and 1 MW: for PTF 1,000 / 2,800 / 3,200 / 3,700 / 4,200 the payment is **900 / 900 / 500 / 0 / 0 TL/hour**. The market margin on actual output can only be added to this under the same quantity and cost assumptions; the budget and KKO effects cannot be skipped.

Under YEKDEM (the Turkish renewable support mechanism), $YEKBED_i=\sum_tq_{i,t}y_{i,t}(YEKF_{i,t}-j_{i,t}PTF_t)$. $YEKF$ is the plant's support price, and $y,j$ are indicator factors. In the special case $y=j=1$, market revenue plus this equals $\sum qYEKF$: an as-generated [[Contract for Differences|CfD]] settled at the node, not a fixed-price guarantee for every participant. 400,000 MWh of wind at YEKF 2,600 and PTF 2,500 → **+40m TL**; 200,000 MWh of solar at YEKF 2,300 → **−40m TL**. The public `ren-*` items and the monthly unit cost are covered in T12. The US corporate VPPA CFD was defined in the developer-pays direction; YEKBED is defined in the plant-receives direction, so the signs cannot be copied across.


### Tariffs, tax credits and environmental costs: LMP is only one input to the bill

This chapter rests on the tariff and incentive research (`data/research_notes/EPTR benzeri ABD veri sistemleri/15-calc-utility-retail-policy.md`) and audit B (`18-verification-calc-b.md`). A utility's tariff is not a price for the whole US. Each example keeps its tariff vintage, customer class, legacy service area and billing determinant alongside the result.

#### U1. Rate base, WACC and revenue requirement

The annual [[Revenue Requirement|revenue]] a cost-of-service utility may collect:

$$
RR=OM+Dep+T_{other}+T_{income}+R\,RB-RevenueCredits
$$

$$
RB=GrossPlant-AccumDep-ADIT+[[Cellulosic Waiver Credit|CWC]]+Materials+Prepayments+AllowedCWIP
$$

$$
R=w_dk_d+w_pk_p+w_ek_e,\quad
T=1-\frac{(1-SIT)(1-FIT)}{1-SIT\,FIT\,p}(1-TEP)
$$

$$
CIT=\frac{T}{1-T}(1-w_dk_d/R),\quad T_{income}=CIT\,R\,RB
$$

$RB$ is the [[Rate Base|rate base]] in dollars; $RR,OM,Dep,T_{other},T_{income}$ are dollars per year; $T$ is the dimensionless effective tax rate; capital weights $w$ are dimensionless and rates $k$ annual. [[Accumulated Deferred Income Tax|ADIT]] is deducted because it is interest-free financing; CWC is cash working capital. $FIT,SIT$ are federal and state tax rates, $p$ the share of federal tax deductible for state purposes, $TEP$ tax-exempt ownership. With no preferred stock and no other special tax treatment, the last term reduces to $RBw_ek_eT/(1-T)$; this simplification does not carry over to every [[Regulatory Capital Structure|capital structure]].

[Transource West Virginia, PJM H-26 2027 formula template, lines 1–35](https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2027/twv/attachment-b-2027-ptrr-template-pdf.pdf) **[P]** is that company's own formula. Timing rules such as 13-month average balances are needed. The actual filing: gross requirement 9,131,632, true-up −828,011 → **\$8,303,621**. Recomputing the return with a rounded 2.95% debt rate misses the filing by \$159, so the result was not assumed to match the source to the precision it stores.

**Representative utility, \$ million.** Gross plant 13,000, accumulated depreciation 4,500, ADIT 1,250, CWC 77.5, materials 200, prepayments 30 → RB **7,557.5**. Debt 47% × 5%, equity 53% × 9.8% → R **7.544%** ([[Weighted Average Cost of Capital|WACC]]). FIT 21%, SIT 6.5%, p = TEP = 0 → T **26.135%**; return 570.1378, income-tax allowance 138.8877. Non-fuel O&M 620 and fuel 900, so OM in the formula is 1,520; Dep 416, other taxes 130, revenue credits 40 → RR **\$2,735.0255 million**. On 24,000 GWh of sales that is **11.3960¢/kWh**. [[FERC Form 1]] and populated tariff workbooks publish the inputs; an approved [[Authorized Return on Equity|ROE]] alone does not give the bill. Turkey's revenue cap has a similar cost-recovery aim; the same [[Income Tax Gross-Up|tax gross-up]] and company capital structure formula was not verified there.

#### U2. Formula rate, true-up and AFUDC

In H-26's own template ([[Formula Rate Plan|formula rate]]):

$$
ATRR_{net}=GrossRR-RevenueCredits+PriorPeriodAdj+TrueUp,\quad
ATRR_{zonal}=ATRR_{net}-RR_{Schedule12}+Incentives
$$

$$
r^{year}_{PTP}=ATRR_{zonal}/[[Network Service Peak Load|NSPL]],\quad
r^{month}=r^{year}/12,\quad r^{week}=r^{year}/52,\quad
r^{day,peak}=r^{year}/260,\quad r^{hour,peak}=r^{year}/4{,}160
$$

Off-peak day and hour divisors are 365 and 8,760. The NSPL in this template must not be mixed up with another utility's 12CP divisor. In the actual H-26, all \$8,303,621 was assigned to Schedule 12, so the zonal [[Annual Transmission Revenue Requirement|ATRR]] and this PTP line are **0**. That does not mean the company receives no revenue.

Rather than assuming "a flat 8% for two years" for true-up interest, use [18 CFR 35.19a(a)(2)(iii)](https://www.law.cornell.edu/cfr/text/18/35.19a) **[P]**:

$$
r_q=\tfrac13(Prime_{m-4}+Prime_{m-3}+Prime_{m-2}),\quad B_{q+1}=B_q(1+r_q/4)
$$

That is the average prime rate of the 4th, 3rd and 2nd months before the quarter's first month, compounded quarterly. With the audit's FRED inputs, Q4 2026 is **6.75%**. A \$4 million under-recovery held for two years at that same rate grows to $4(1+0.0675/4)^8=$ **\$4.57299 million**. In practice each quarter has its own rate, and H-26 Attachment 3's full timing was not read, so this is not an exact replica of the filed true-up.

[[Interest During Construction|AFUDC]] during construction, [18 CFR Part 101 Electric Plant Instruction 3(17)](https://www.law.cornell.edu/cfr/text/18/part-101) **[P]**:

$$
A_i=sS/W+d\frac D{D+P+C}(1-S/W),\quad
A_e=(1-S/W)\left[p\frac P{D+P+C}+c\frac C{D+P+C}\right]
$$

$S,D,P,C$ are short-[[Term Loan|term debt]], long-term debt, preferred and common equity balances in dollars; $s,d,p,c$ their rates; $W$ average [[Construction Work in Progress Recovery|CWIP]]. S 200, W 1,000, D 3,552, C 4,006, P 0 (\$ million); s = d = 5%, c = 9.8% → borrowed **2.87986%**, equity **4.15547%**, total **7.03533%**; capitalized **\$70.3533 million/year**. If CWIP already earns a current return in rate base, the same cost must not also be collected through AFUDC. Form 1 construction schedules and the tariff template are published. Turkey's GDDK estimate/correction logic is similar; the local equivalent of the current-return/AFUDC detail was not examined in the research.

#### U3. From revenue requirement to class and kWh prices

[RAP, Electricity Regulation in the US, chapter 8](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf) **[P, 2016 method source]**. Allocation is a rate-case decision, not a law of physics:

$$
RR_c=\sum_fRR_fa_{f,c},\quad CC_c=RR_{customer}a_{customer,c}/(12N_c),\quad
p_c=(RR_c-12N_cCC_c)/E_c
$$

$f$ is the energy, demand or customer function; $a$ the class share; $N$ customers; $E$ kWh/year; $CC$ \$/month; $p$ \$/kWh. Representative energy 960, demand 1,565 and customer 210 \$ million; residential shares 38% / 48% / 75% → **\$1,273.50m**. With 1,050,000 customers and 9,120 GWh, the [[Fixed Customer Charge|fixed charge]] is **\$12.50/month** and the [[Volumetric Rate|volumetric rate]] **12.23684¢/kWh**; a 1,000 kWh bill is **\$134.8684**. This allocates U1's rounded total; hypothetical shares do not turn into a real tariff. Public sources are cost-of-service filings and [[Annual Electric Power Industry Report|EIA-861]] revenue and sales. Turkey's national customer groups raise similar rate-design questions, but the same allocation basis was not verified.

#### U4. NITS, 1CP and transmission cost allocation

[PJM M27 Rev.103, 2025-07-23, §5.2–5.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m27.pdf), [M19 Rev.39, 2026-06-30](https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf) **[P]**:

$$
r_z=ATRR_z/NSPL_z,\quad DailyCharge_i=PLC_i^N r_z/days_y,\quad
Scaling_d=NSPL^{allocated}/\sum_iUpload_{i,d}
$$

NSPL and PLC are MW; the annual rate is \$/MW-year. The network PLC comes from the customer's contribution to the zonal **1CP** over the 12 months to October 31; it is not capacity's [[Five Coincident Peak|5CP]] ticket ([[One Coincident Peak]], [[Network Integration Transmission Service]]). With the [[American Electric Power|AEP]] zone's 2026 rate of [138,848.55](https://www.pjm.com/-/media/DotCom/markets-ops/settlements/network-integration-trans-service-january-2026.pdf) **[P]**, 500 MW costs **\$69,424,275/year**, \$190,203.49/day over 365 days. Corrected 2026-12-28: the 60,050.97 used here before covers only AEP's operating companies, not the other transmission owners in the zone. In the FE South filing, 150,009,602 / 8,937.6 = **16,784.10 for NITS**, and the same revenue / 7,677 = **19,540.13 for PTP**. The divisor changes; assuming every PTP rate equals 12CP or NITS automatically is wrong. ISO-NE [OATT II.21](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_2/oatt/sect_ii.pdf) uses the monthly coincident network peak **[P]**; there is no single denominator across ISOs.

For a new upgrade's regional cost share, [M14B Rev.59, 2026-04-22, Attachment A](https://www.pjm.com/-/media/DotCom/documents/manuals/m14b.pdf) **[P]**:

$$
U_z=DFAX_zPeak_z,\quad |DFAX_z|<0.01\Rightarrow DFAX_z=0,\quad
S_z^{DFAX}=w_{sign(U_z)}|U_z|/\sum_{same\ sign}|U|
$$

For a qualifying regional or necessary-lower-voltage project of at least \$5 million, $S_z=0.5LRS_z+0.5S_z^{DFAX}$, where $LRS_z$ is the zone's load-ratio share; other lower-voltage projects of at least \$5m use DFAX, and below that the host zone pays 100%. $w$ is the direction weight from an 8,760-hour production-cost run; this case classification cannot be skipped. \$130m/year cost; peaks of zones A/B/C/D 20/15/10/5 GW; DFAX 0.12/0.05/−0.08/0.004; direction weights 70%/30% → DFAX shares 53.333% / 16.667% / 30% / 0, load shares 40% / 30% / 20% / 10%. Final **46.667% / 23.333% / 25% / 5%** → **\$60.6667 / 30.3333 / 32.5 / 6.5m per year**. See [[Solution-Based Distribution Factor Allocation]] and [[Transmission Cost Allocation]]. It was not verified that Turkey's single transmission tariff line is allocated by a beneficiary-DFAX formula like this. The exact formulas for MISO Schedule 26, SPP [[Highway-Byway Allocation|Highway/Byway]], NYISO TSC/NTAC and CAISO TAC are source gaps.

#### U5. ERCOT 4CP, TCRF and 12CP

[16 TAC 25.192](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-192), [25.193](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-193) **[P]**:

$$
4CP=\tfrac14\sum_{m=Jun}^{Sep}D_m,\quad r_{TSP}=TCOS_{TSP}/4CP_{ERCOT},\quad C_{DSP,m}=\sum_{TSP}(r_{TSP}/12)4CP_{DSP,priorYear}
$$

$D_m$ is kW, the load at the system's summer peak interval in each month; wholesale storage load is excluded. Annual TCOS in \$/year becomes $r$ in \$/kW-year ([[Four Coincident Peak]]). Passing it through to retail classes via the TCRF:

$$
TCRF_c=\frac{0.5[\sum_iNWTR_iNL_i-\sum_iBWTR_iNL_i]ALLOC_c+ADJ}{BD_c}
$$

$$
ADJ=\sum_{p=1}^{6}[EXP_p-(REV_p-ADJP1_p-ADJP2_p)]
$$

$NWTR/BWTR$ are the new and base annual wholesale rates, $NL$ the 4CP kW, $ALLOC$ the class share, $BD$ the six-month kWh or kW determinant; 0.5 converts annual to six months. $ADJP1/2$ are period shares of earlier adjustments. Representative \$1,160m − \$300m, ALLOC 0.47309, ADJ \$2m, BD 12bn kWh → **\$0.0171191/kWh**. The inputs were chosen to land near the filed 0.017194; this is not a replica of the real rider.

The [AEP Texas 2026-09-29 tariff](https://www.aeptexas.com/lib/docs/ratesandtariffs/Texas/AEP_TEXAS_TARIFF_Eff_Sept_29_2026_RAR_ITR.pdf) has a transmission-service rate of \$5.956038/kW-month **[P]**. 45,000 kW → **\$3,216,260.52/year**; a customer who drops to 5,000 kW in the four summer intervals pays **\$357,362.28**, saving **\$2,858,898.24**. This schedule-specific determinant does not replace the actual billing rules.

The [2026-07-24 Texas Register, Project 58000](https://www.sos.texas.gov/sites/default/files/register/issue-603fee82-2026-07-24/html/July242026/Proposed%20Rules/16.ECONOMIC%20REGULATION.html) **[P, proposal]** proposes a 12-month, 30-minute CP and a new-large-load minimum of $\max(contractPeak,[[Non-Coincident Peak|NCP]],12CP)$. **Status, 2026-12-28:** [T&D World](https://www.tdworld.com/policy/news/55426106/puct-enacts-new-ercot-large-load-transmission-cost-rules-raising-btm-flexibility-concerns-ahead-2028-demand-surge) reports that the PUCT adopted 12CP on 2026-12-17 **[S]**; no official text was found on ercot.com on 2026-12-28 and the PUCT order was not read. This section gives the method as proposed: load definitions in §25.192(b)(2)-(4), p. 10; start in §25.192(l), p. 26, with no calendar date, since 12CP begins with the order in the next docket that sets the annual transmission charges ([proposal, 37 pages](https://www.ercot.com/files/docs/2026/07/23/PUCT-Project-58000-pfp_adopted-9-July-2026.pdf) **[P, proposal]**). For the same total cost the rate also changes:

$$
r^{12CP}=r^{4CP}\frac{4CP_{system}}{12CP_{system}}
$$

With an assumed 75 GW / 62 GW, the monthly rate is **7.204885**. A 51.3333 MW customer determinant → **\$4.438209m/year**; the 100 MW minimum → **\$8.645862m**. Carrying the old 4CP rate over to 12CP understates the cost. In a 1CP comparison the customer's own monthly maximum is not used: if the zonal peak is still in summer, the curtailed customer's contribution is 10 MW; 80 MW applies only if the zonal peak moves to May. It was not verified that Turkey rewards peak reduction through a billing formula like this; consumption-side KÜPST is a product of deviation from plan.

#### U6. Building residential and commercial bills from the tariff

**[[AEP Texas]] former Central, residential.** Same 2026-09-29 tariff **[P]**: customer 1.27 + meter 1.97 = \$3.24. Distribution 3.2966, TCRF 1.7194, EECRF 0.1101, DCRF 0.3660, SRC 0.1217, ADFIT −0.0070, Mobile TEEE 0.0830, all in **¢/kWh**; total 5.6898. At 1,000 kWh that is **\$60.138 for delivery**; adding an assumed 9.5¢ supply gives **\$155.138**, before tax. The TC-3 refund of −0.1801¢ no longer applies: the rider has stood at zero for every class since 2026-04-30 ([tariff, 2026-11-06 edition, §6.1.1.2.1.1](https://www.aeptexas.com/lib/docs/ratesandtariffs/Texas/AEP_TEXAS_TARIFF_Eff_Nov_6-2026-TC3.pdf)) **[P]**, read 2026-12-28. NDC of 0.0186¢ is billed only in June, so it was not added to a November bill. This is how the missing riders in the earlier draft's \$58.16 total were closed.

**AEP demand-metered commercial.** If $PF<0.95$, $kW^{PF}=0.95kW/PF$; $kW^R=\max(kW_{NCP}^{PF},0.8\max_{prior11mo}kW_{NCP})$. This ratchet applies only to the riders concerned, not to every line:

$$
Bill=22+7.148kW_{NCP}^{PF}+6.232736kW_{4CP}^{PF}+(0.735577+0.17253)kW_{NCP}^{PF}+0.000743E+(0.347697-0.016619)kW^R
$$

Secondary > 10 kW, former Central, a non-June month: NCP 1,000 kW, 4CP 700, E 365,000 kWh, PF 0.90, prior high 1,400 → NCP 1,055.556, 4CP 738.889, ratchet 1,120. Lines: customer 22; distribution 7,545.11; TCRF 4,605.30; DCRF 776.44; Mobile 182.11; EECRF 271.20; SRC 389.42; ADFIT −18.61 → **\$13,772.97** before supply and tax. The TC-3 refund is zero here too. Correcting PF to 0.95 saves **\$689.95/month**. The NCP ≥ 700 kW premise rule and 15-minute NCP metering define the scope of this example. See [[Retail Demand Charge]].

**[[Florida Power & Light|FPL]] bundled RS-1.** [Tariff Sheets 8.201/8.030, effective 2026-01-01](https://www.fpl.com/content/dam/fplgp/us/en/rates/pdf/electric-tariff-section8.pdf) **[P]**. Fixed \$10.52; first 1,000 kWh base 7.865 + fuel 2.893, above that 8.865 + 3.893; conservation 0.148, capacity 0.052, environmental 0.345, storm 0.995 ¢/kWh. 1,000 kWh → **\$133.50**, 1,200 kWh → **\$162.096** before taxes and fees. The former Gulf transition rider is separate and does not apply here. A public tariff book needs a real customer bill and meter determinants alongside it. Turkey's split into active energy + distribution + tax builds a similar total, but each US rider is not a national line item.

#### U7. Net metering, net billing and storage

On a simplified tariff:

$$
Bill_{NEM}=p\max(\sum imp-\sum exp,0)+F,\quad
Bill_{NBT}=\sum_tp_timp_t-\sum_te_texp_t+F
$$

$imp,exp$ are kWh, $p,e$ \$/kWh and $F$ fixed dollars. Real [[Net Energy Metering|NEM]] true-ups, non-bypassable charges, export banking and [[Time-of-Use Rate|TOU]] rules are needed on top. That California's practice nets value rather than quantity comes from a [2026-03-09 court opinion copy](https://biologicaldiversity.org/programs/energy-justice/pdfs/Court-of-Appeal-Decision-on-Remand-Net-Energy-Metering.pdf) **[P, court text hosted by a party]**; the utility's actual Schedule NBT was not read.

Representative p 0.3925, e 0.039; import 700, export 550, solar 1,000, load 1,150 kWh. Without solar **\$451.375**, NEM **\$58.875**, [[Net Billing|NBT]] **\$253.30**. These assumed prices are not all of California's tariff.

For a battery, minimize $\sum(p\,imp-e\,exp)$ subject to $imp-exp-ch+dis=L-PV$ and $SOC_t=SOC_{t-1}+\eta_cch_t\Delta t-dis_t\Delta t/\eta_d$, with SOC and power limits and a terminal SOC. Representative two hours, 1 kWh battery, 100% efficiency, 1 kWh of load each hour, 3 kWh of PV in the first, import 0.30 / export 0.05. Without the battery **\$0.20**; charging 1 kWh and using it later leaves 1 kWh of export, so **−\$0.05**, a saving of 0.25. This small LP was re-solved; degradation and capex are excluded. The PTF-linked support for Turkish unlicensed surplus does not stand in for the actual netting period or the whole consumer bill.

#### U8. 45Y, 48E and 45X: three different bases

Status as of 2026-11-01. [P.L. 119-21 §70512–70514](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm), [45Y](https://www.law.cornell.edu/uscode/text/26/45Y), [48E](https://www.law.cornell.edu/uscode/text/26/48E) and [IRS Notice 2026-15](https://www.irs.gov/pub/irs-drop/n-26-15.pdf) were opened again in the recovery round. The amounts below assume the eligibility, wage/apprenticeship, ownership and sourcing conditions are met. One calculation does not replace a full eligibility review.

**45Y production credit** ([[Clean Electricity Production Credit]]). $Credit=kWh×A_{cents}/100×(1+0.10EC+0.10DC)×\phi$. $EC,DC$ are eligibility indicators for the [[Energy Community Bonus]] and [[Domestic Content Bonus]]; $\phi$ is the phase-out ratio. The [2026 notice, 91 FR 56942](https://www.govinfo.gov/content/pkg/FR-2026-09-04/pdf/2026-18105.pdf) gave base/alternative amounts of 0.6/3.1¢/kWh in the earlier research **[P]**. 300 MW of wind at a 40% capacity factor over 8,760 hours → 1,051,200 MWh; at \$31/MWh, **\$32,587,200/year**, or **\$39,104,640** with both 10% bonuses. The bonuses add; they are not multiplied as 1.1 × 1.1. The ten-year window starts at placed-in-service, and the inflation-adjusted rate is updated each year. For wind and solar, the termination condition is construction starting after 2026-07-04 **and** service after 2027-12-31. The physical-work and continuity requirements of [Notice 2025-42](https://www.irs.gov/pub/irs-drop/n-25-42.pdf) also apply. For other eligible technologies, construction in 2033 gets 100%, 2034 75%, 2035 50%, and zero after that.

**48E investment credit** ([[Clean Electricity Investment Credit]]). $[[Investment Tax Credit|ITC]]=B(r+b)$, $DepBasis=B[1-(r+b)/2]$. $B$ is [[Qualified Investment|qualified investment]] in dollars, $r$ the base 6% or alternative 30%, $b$ eligible bonus points. A \$130 million basis at 30% → **\$39 million credit** and **\$110.5 million depreciation basis**. Sold at 92¢, the credit yields **\$35.88 million** cash, and the basis stays **\$110.5 million**. Applying the sale discount by turning the credit rate into 27.6% for the basis was an error. At 40%: \$52 million and a \$104 million basis; at 50%: \$65 million and \$97.5 million. Wind/solar termination does not carry over to storage. [26 USC 168](https://www.law.cornell.edu/uscode/text/26/168) separately defines property class, acquisition and service conditions. The five-year [[Modified Accelerated Cost Recovery System|MACRS]] assumption in the LCOE is not a single depreciation decision for every project.

**45X manufacturing credit** ([[Advanced Manufacturing Production Credit]]). [26 USC 45X(b)](https://www.law.cornell.edu/uscode/text/26/45X) **[P]**; $Credit=Quantity×UnitRate×Phaseout$. PV cell \$0.04/W, module \$0.07; polysilicon \$3/kg, wafer \$12/m²; battery cell \$35/kWh, module \$10, or \$45 where cell-free modules qualify. Inverters: central \$0.0025/Wac, utility \$0.015, commercial \$0.02, residential \$0.065, micro \$0.11; torque tube \$0.87/kg, fasteners \$2.28/kg, backsheet \$0.40/m². [[Critical Mineral|Critical minerals]] get 10% of eligible cost, [[Metallurgical Coal|metallurgical coal]] 2.5%. The general phase-out is 75% in 2030, 50% in 2031, 25% in 2032; wind components, critical minerals and coal have their own schedules. 1 GW of module output earns **\$70 million**, cells **\$40 million**. 10 GWh of cells plus modules at \$45/kWh earns **\$450 million**; \$337.5 million at the general 2030 rate and \$112.5 million in 2032. The payment goes to the manufacturer; it is not a generator's power revenue.

Tax credit amounts [[Per-Unit Voltage|per unit]] are not public; the [[Internal Revenue Service|IRS]] gives statute and notice parameters. Turkish YEKDEM pays the generator a price difference; 45Y gives a fixed production adder. Turkish local-content support also does not reach the same recipient as 45X, which is paid directly to the factory.

#### U9. Foreign-entity ratio and transfer

[Notice 2026-15 §3.01–4](https://www.irs.gov/pub/irs-drop/n-26-15.pdf) **[P, interim guidance]**:

$$
[[Material Assistance Cost Ratio|MACR]]=(TotalDirectCost-PFEDirectCost)/TotalDirectCost\ge\tau_y,\qquad Cash=Credit\,\pi
$$

$MACR$ is the material assistance cost ratio, $PFE$ a [[Prohibited Foreign Entity]], $\tau_y$ the year's threshold and $\pi$ the [[Tax Credit Transfer Price|transfer price]] per dollar of credit. It is computed separately for facilities and for storage, with defined direct-cost and component scope. Thresholds for qualified facilities whose construction begins in 2026/27/28/29 and later: 40/45/50/55/60%; for storage 55/60/65/70/75%. If \$55 million of \$100 million cost is PFE, MACR is **45%**: it passes the 2026 generation test of 40% and fails the storage test of 55%. This does not show that the other ownership and control conditions are met.

[26 USC 6418](https://www.law.cornell.edu/uscode/text/26/6418) sets the cash [[Tax Credit Transfer|transfer]] conditions **[P]**. \$39 million credit × 0.92 = **\$35.88 million cash**; the buyer takes the tax risk for a \$3.12 million discount. 0.92 is an assumption, not today's market price. There is no public transaction tape. This research found no transfer of a YEKDEM receivable in the same form as a tax instrument.

#### U10. LCOE: keep tax and cash flow on the same base

[ATB 2024 equations](https://atb.nlr.gov/electricity/2024/equations_&_variables) **[P]**. With CAPEX in \$/kW and FOM in \$/kW-year, the MWh conversion is explicit ([[Levelized Cost of Energy]]):

$$
LCOE=\frac{1{,}000([[Fixed Charge Rate|FCR]]\,CAPEX+FOM)}{CF\,8{,}760}+VOM+Fuel-PTC^{levelized}
$$

$$
CRF=\frac{r}{1-(1+r)^{-n}},\quad PVD=\sum_y\frac{FD_y}{[(1+r)(1+i)]^y},\quad
ProFin=\frac{1-TR\,PVD(1-ITC/2)-ITC}{1-TR},\quad FCR=CRF\,ProFin
$$

$$
PTC^{levelized}=\frac{PTC_{full}}{1-TR}\frac{CRF_n}{CRF_{10}}
$$

$r$ is the real WACC, $i$ inflation, $TR$ the tax rate, $FD_y$ the depreciation fraction in year $y$, $ITC$ the credit rate on qualified basis, $n$ the life in years. Nominal 7.7% and inflation 2.5% → real $1.077/1.025-1=$ **5.07317%**. CAPEX 1,300 × 1.03 construction finance = 1,339; CF 25%, FOM 20, TR 25.7%, 30 years, five-year MACRS. LCOE is **51.77** with no credit, **37.28** with a 30% ITC, **32.45** with 40%, and **\$30.71/MWh** with a \$31 PTC. If the 30% ITC is sold at 92¢, the cash rate is 27.6% but the basis reduction is still 15%: the result is **38.58**, not the earlier note's 38.44.

For the cash-flow model, [Lazard v19, p.25](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf) **[P]**, the equity NPV equation below is solved for the price $P$:

$$
\sum_y\frac{EBITDA_y(P)-DebtService_y-TR(EBITDA_y(P)-Dep_y-Interest_y)+Credits_y}{(1+k_e)^{y-0.5}}=InitialEquity
$$

Here $EBITDA_y(P)=Generation×P-FOM_y$ and $FOM_y=FOM_1(1+0.0225)^{y-1}$. Debt service is a level annual payment, $DS=D_0k_d/[1-(1+k_d)^{-30}]$; interest is the opening balance × $k_d$, principal is $DS-Interest$, and the next year's balance falls by that principal. MACRS fractions for the first six years are 0.20, 0.32, 0.192, 0.1152, 0.1152, 0.0576, then zero. ITC cash arrives in year one, PTC over its ten-year production window; the depreciation basis is reduced by the full ITC. Tax losses are assumed usable in the same year; [[Tax Capacity|tax appetite]] and tax-equity constraints were not modeled.

300 MW wind, CF 55%, CAPEX \$1,900/kW, FOM \$24.5/kW-year escalating 2.25%; 60% debt at 8%, 40% equity at 12%; 30 years, TR 40%, five-year MACRS. Equity \$228 million, generation 1,445,400 MWh/year. Root solve **\$36.69/MWh**, against 36.7 in the source. In the same model, a \$31 PTC for 10 years escalating 2% takes the price to **−2.28**, or to **9.50** at a 25.7% tax rate. A negative subsidized LCOE is not a negative physical cost. With the 30% ITC's cash-transfer haircut corrected, the TR 40% case is **20.20**, not 19.91. These are model results without a [[Tax Equity|tax-equity]] waterfall; they do not reproduce all of [[Lazard]]'s subsidized cases.

In Turkey, the YEKF target price and the SMB/DMB cost references are different payments. Comparing LCOE with PTF does not remove capture, shape, funding or balancing risk. LCOE can be a public benchmark; it is not a real project's merchant cash flow.

#### U11. Carbon and REC costs

**RGGI.** [Auction 74, 2026-12-02](https://www.rggi.org/auctions/auction-results/prices-volumes) cleared at \$38.52/short ton, and [EIA emission factors](https://www.eia.gov/environment/emissions/co2_vol_mass.php) give natural gas 116.65 lb/MMBtu **[P]** ([[Regional Greenhouse Gas Initiative]]):

$$
E^{shortton}=HR\,EF_{lb}/2{,}000,\quad CarbonAdder=E\,AllowancePrice
$$

A CC at 7 MMBtu/MWh emits 0.408275 short ton/MWh → **\$15.72675/MWh**. With gas at 3.50 and VOM 3, the offer is 24.50 + 3 + 15.72675 = **43.22675**. Coal at HR 10 and EF 205.57 → a **\$39.59278/MWh adder**. State program scope and [[Allowance Vintage|allowance vintage]] must be checked separately. It has not been shown that this cost passes fully into LMP.

**California.** [17 CCR 95111](https://www.law.cornell.edu/regulations/california/17-CCR-95111), [95852](https://www.law.cornell.edu/regulations/california/17-CCR-95852), [Auction 49, 2026-11-18](https://ww2.arb.ca.gov/sites/default/files/2026-11/nc-nov_2026_summary_results_report.pdf) **[P]**:

$$
Covered=Unspecified+(Specified-NotCovered)-RPSAdj-Linked,\quad
Unspecified=MWh×0.428×1.02
$$

0.428 metric ton/MWh and a 1.02 transmission-loss multiplier; at an allowance price of \$32.88/metric ton an unspecified import costs **\$14.35409/MWh**. Gas at HR 7 × 52.91 kg/MMBtu / 1,000 × 32.88 → **12.17777**. RGGI's short ton and California's metric ton are not the same unit. The CFR copy's amendment lag and the detail of CAISO GHG bid formation are open source work.

**REC/RPS.** $ComplianceCost=Sales\sum_ks_kP_k$; sales in MWh, obligation $s_k$ as a share, $P_k$ in \$/credit ([[Renewable Portfolio Standard]], [[Renewable Energy Certificate]]). When adding carve-outs, the same solar volume must not be counted twice. [PA 2025 AEPS report](https://pennaeps.com/wp-content/uploads/2026/04/aeps-2025-report_2-5-25_final_-1.pdf) **[P, 2024-06 to 2025-05]**: solar 682,693 × 33.20; Tier I 10,638,582 × 29.29; Tier II 13,654,235 × 26.92. The products of these rounded prices sum to 701,841,480.58; the filed total is 701,874,446. Sales derived from Tier II's 10% obligation are 136,542,350 MWh → **\$5.140343/MWh**. One state's annual cost is not a national monthly adder. Turkey's [[Renewable Energy Resource Guarantee Certificate|YEK-G]] is a voluntary certificate and YEKDEM is consumer-funded support; they are not the same product.

#### U12. LCFS and RINs: multiply by the obligation, not by energy

[CARB LCFS final-order redline](https://ww2.arb.ca.gov/sites/default/files/barcu/regact/2024/lcfs2024/fro_atta-1.pdf), [September 2026 credit report](https://ww2.arb.ca.gov/sites/default/files/2026-10/September%202026%20-%20Monthly%20LCFS%20Credit%20Transfer%20Activity.pdf) **[P]** ([[Low Carbon Fuel Standard]]):

$$
LCFS_{credits}=(CI_{standard}-CI_i/[[Energy Economy Ratio|EER]])(Energy_iEER)10^{-6},\quad
Cost_{gal}=(CI_i-CI_{standard})ED10^{-6}P_{LCFS}
$$

CI is g CO2e/MJ, energy MJ, energy density $ED$ MJ/gal, $EER$ the energy economy ratio and the credit price \$/metric ton. From the redline, 2026 CARBOB 100.60 / benchmark 75.16 / ED 119.53; diesel 105.76 / 80.17 / 134.47; price 81. Result **\$0.246308 / \$0.278728 per gallon**. An EV using 1,000 kWh = 3,600 MJ, EER 3.4, 2026 grid CI 65.07 ([CARB, 2026-03-17](https://ww2.arb.ca.gov/sites/default/files/classic/fuels/lcfs/fuelpathways/comments/2026_elec_update.pdf)) → **0.6857064 credits**, **\$55.54222** (corrected 2026-12-28; the first version used 81, the regulation's default); zero-CI power → 0.9199584 credits and **\$74.51663**. The CARBOB/[[Ultra-Low-Sulfur Diesel|ULSD]] values were confirmed against [CARB's clean text](https://ww2.arb.ca.gov/sites/default/files/2025-08/2025_lcfs_fro_oal-approved_unofficial_08112025.pdf) on 2026-12-28. The example depends on these inputs and is not a current compliance decision.

[40 CFR 80.1405–80.1407](https://www.law.cornell.edu/cfr/text/40/80.1407), [2026-04-01 RFS rule](https://www.govinfo.gov/content/pkg/FR-2026-04-01/pdf/2026-06275.pdf) **[P]** ([[Renewable Fuel Standard]]):

$$
RVO_{k,i}=Std_{k,i}(GasolineGallons_i+DieselGallons_i)+Deficit_{k,i-1}
$$

$$
Std_{RF}=\frac{RFV_{RF}+SREReallocation_{RF}}{(G-RG)-GE+(D-RD)-DE}
$$

$Std$ is written as a fraction; multiply by 100 for a percentage. $G,D$ are projected gasoline and diesel, $RG,RD$ renewable content, $GE,DE$ exempt volumes. 2026: cellulosic 0.79%, advanced 6.42%, total 15.50%. A simple model that uses D4 as the proxy price for other advanced fuels:

$$
Cost_{gal}=s_{cell}P_{D3}+(s_{advanced}-s_{cell})P_{D4}+(s_{total}-s_{advanced})P_{D6}
$$

With representative/secondary D4 = 2.36 and D6 = 2.25: 0.0563 × 2.36 + 0.0908 × 2.25 = **\$0.337168 per obligated gallon**, excluding D3. For 1 billion gallons, 155 million [[Renewable Identification Number|RINs]] in total and **\$337.168 million plus the D3 line**. Adding [[Biodiesel|biodiesel]]'s 5.24% sub-requirement on top again would double count, and this price proxy does not model all of RIN eligibility. Public outputs are [[Environmental Protection Agency|EPA]] EMTS dashboards and [[California Air Resources Board|CARB]] credit reports. This research has no one-to-one calculations for Turkish fuel standards.

#### T12. YEKDEM unit cost and the Turkish bill total

The simple accounting derived in the baseline:

$$
u_{YEKDEM}=(YEKTOB-YG)/\sum \text{UEÇM}
$$

$YEKTOB$ is total YEKDEM cost and $YG$ YEKDEM income, both in TL; $\text{UEÇM}$ is settlement consumption in MWh; the result is TL/MWh. 2,390 million − 2,255 million over 20 million MWh → **6.75 TL/MWh**. This representative month is not an actual observation. The July–December 2026 forecasts of 423.99 / 450.45 / 581.14 / 526.39 / 488.86 / 393.75 average **477.43 TL/MWh**. The baseline took these from a **public republication** of Decision 14718 **[S]**. The actual version should be matched with `ren-unit-cost`, `ren-total-cost`, `ren-income` and their as-of records. Pennsylvania's annual RPS cost comes from a different calendar and base.

A Turkish bill has the form $Bill=E(AE+DB)+ETV+KDV$; $E$ is kWh, $AE,DB$ are the active-energy and distribution charges in TL/kWh, ETV is the electricity consumption tax and KDV is VAT. The [EPDK SKTT FAQ](https://www.epdk.gov.tr/Detay/Icerik/16-38/son-kaynak-tedarik-tarifesi-sktt-sikca-sorulan-) separates these items **[P]**. The rates below are **assumptions**: 250 kWh, AE 2.60, DB 1.00, ETV 5% of active energy, KDV 20% of the total → 650 + 250 + 32.50 + 186.50 = **1,119 TL**. This is not a claim about today's tax or tariff for a real consumer class. In the US, fixed, demand, energy, rider and credit lines are also separate. Multiplying PTF or LMP by kWh gives the raw energy line in either market, not the full bill.


### Gas: the hour, the transport right and the direction of an instruction are worth money too

Based on the gas and fuel research (`data/research_notes/EPTR benzeri ABD veri sistemleri/16-calc-gas-fuel.md`) with audit B's C13–C15 and G5 corrections (`18-verification-calc-b.md`). TGP is Tennessee Gas Pipeline, SNG Southern Natural Gas, EPNG El Paso Natural Gas. Carrying one pipeline's tariff over to another is as wrong as applying Turkey's single ŞİD ([[BOTAŞ]] network code) rule to the whole US. [[Dekatherm|Dth]] is an energy unit: in these calculations 1 Dth = 1 MMBtu. Sm³ is volume and cannot be converted without a heating value.

#### G1. Gas day and nomination cycles

[FERC Order 809, 80 FR 23198, Tables 7–8](https://www.govinfo.gov/content/pkg/FR-2015-04-24/pdf/2015-09275.pdf), [TGP GT&C Article IV §2(d)](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[P]**. The interstate [[Gas Day|gas day]] starts at 09:00 Central Clock Time; that is the prevailing clock, not fixed CST. The same moment is 10:00 Eastern and 07:00 Pacific. Store the nomination time and the flow start time separately.

| Cycle | Shipper submits, CCT | Received / quick response / confirmation | Scheduled | Flow starts |
|---|---|---|---|---|
| Timely D−1 | 13:00 | 13:15 / 13:30 / 16:30 | 17:00 | D 09:00 |
| Evening D−1 | 18:00 | 18:15 / 18:30 / 20:30 | 21:00 | D 09:00 |
| Intraday 1 D | 10:00 | 10:15 / 10:30 / 12:30 | 13:00 | 14:00 |
| Intraday 2 D | 14:30 | 14:45 / 15:00 / 17:00 | 17:30 | 18:00 |
| Intraday 3 D | 19:00 | 19:15 / 19:30 / 21:30 | 22:00 | 22:00 |

The last cycle cannot bump [[Interruptible Transportation|interruptible service]], and earlier-cycle secondary firm has protections too. The audit filled the Evening row's blank intermediate times from the TGP text. A standard [[Nomination Cycle|cycle]] does not mean a pipeline has no extra hourly scheduling service. This table does not apply automatically to intrastate Texas pipelines.

A simple model for the remaining [[Ratable Flow|ratable flow]] is $q_{extra}=\Delta Q/(24-h_e)$, where $h_e$ is hours elapsed since the start of the gas day, $\Delta Q$ is Dth and the result is Dth/hour. At Intraday 2, 9 hours have elapsed and 15 remain; an extra 10,720 Dth → **714.667 Dth/hour**. At Intraday 3, 13 elapsed and 11 remain → **974.545**. The tariff's full non-ratable service terms are not this simple division.

When PJM's DA results come at 13:30 EPT, there are **30 minutes** to Timely's 13:00 CCT, and a late result removes even that. [Order 587-AB ¶20–22](https://www.govinfo.gov/content/pkg/FR-2026-05-28/pdf/2026-10600.pdf) **[P]** brings "Gas Electric Coordination" postings for 2027-01-01 compliance, with fields such as cycle, gas day, effective time, plant location and scheduled quantity. This new visibility does not change nomination times, and no claim was made that a single public feed yet exists across all pipelines. In Turkey the ŞİD gas day starts at 08:00, and writing TMB/TMDB notifications and STP (spot gas platform) trades into nominations does a similar job on a different calendar.

#### G2. One power day splits across two gas days

$$
Burn_h=MW_hHR_h\Delta t_h,\quad Q_g=\sum_{h\in gasday}Burn_h,\quad \bar q=Q_g/24,\quad
Gap_k=\sum_{h=1}^k(\bar q\Delta t_h-Burn_h)
$$

$HR$ is MMBtu/MWh, $Q$ and $Gap$ MMBtu, $\bar q$ MMBtu/hour. A negative gap is draw above the ratable share from the pipe. [Order 809 ¶5](https://www.govinfo.gov/content/pkg/FR-2015-04-24/pdf/2015-09275.pdf) explains that normal pipeline service assumes uniform hourly flow **[P]**.

A 700 MW [[Combined-Cycle Gas Turbine|CCGT]] runs at 700 MW and HR 7 in HE7–22 and at 300 MW and HR 7.4 in the other 8 hours: high burn 4,900 and low 2,220 MMBtu/hour. 16 × 4,900 + 8 × 2,220 = **96,160 MMBtu**, ratable **4,006.667**. After the gas day's first 12 full-load hours the gap is **−10,720 MMBtu**. The power day's first 10 Eastern hours belong to the previous gas day; here that is 32,920 / 96,160 = **34.2346%** of the fuel. If D+1's HE7–10 were expected low but dispatched high, 4 × (4,900 − 2,220) = **10,720 MMBtu** would be unnominated.

With Turkey's 08:00 gas day, the share of the same power profile falling into the previous day is **24.0433%**; this compares the same local dispatch profile, not the same moment. Actual burn and gas nominations are private; ISO fuel mix and [[Hourly and Daily Balancing Authority Operations Report|EIA-930]] aggregate MW do not give a unit's gas contract obligation. The new 2027 postings are not the same as actual burn either.

#### G3. Henry Hub futures and basis hedges

With the NG future's 10,000 MMBtu size, $n$ contracts and daily settlement $S_t$ in \$/MMBtu ([[NYMEX Henry Hub Natural Gas Futures]]):

$$
VM_t=n10{,}000(S_t-S_{t-1}),\quad Invoice=n10{,}000S_{final},\quad q_{day}=n10{,}000/D
$$

10 contracts from 2.90 to a 3.40 final → **\$50,000 [[Variation Margin|variation margin]]**. The physical delivery invoice is 340,000; ratable over 31 days, **3,225.806 MMBtu/day**; invoice − VM = 290,000, back to the 2.90 entry price. The [ICE Henry LD1 spec](https://www.ice.com/api/productguide/spec/6590258/pdf) **[P]** confirms the [[New York Mercantile Exchange|NYMEX]] final reference and expiry three business days before the month. **The NYMEX [[Final Settlement Price|final settlement]] is the volume-weighted average of trades from 14:00 to 14:30, the closing range, on the last trading day:** [CFTC release 5359-07, 2007-07-25](https://www.cftc.gov/PressRoom/PressReleases/5359-07) **[P]**, which describes 2006 contracts. Under the 2016 text of delivery rule 220104, delivery is F.O.B. at the buyer's [[Interconnection|interconnection]] at Henry Hub: [NYMEX Submission 16-080, 2016-07-11](https://www.cftc.gov/sites/default/files/filings/ptc/16/07/ptc071216nymexdcm001.pdf) **[P]**. CME's current settlement procedure was not read; [Rule 220](https://www.cmegroup.com/content/dam/cmegroup/rulebook/NYMEX/2/220.pdf) returned 403. The old 2,500 MMBtu MNG filing does not replace all the delivery terms of today's 10,000 MMBtu NG. The exact holiday expiry date for the example was not pinned down.

[ICE Waha Basis Future spec](https://www.ice.com/api/productguide/spec/6590171/pdf) **[P]**, 2,500 MMBtu lot, settling on the monthly Inside FERC − NYMEX difference ([[Waha Hub]], [[Basis Futures]]):

$$
B_{final}=I^{IF}_m-S^{NYMEX}_{final},\quad PnL_{long}=(B_{final}-B_{trade})Lots×2{,}500
$$

Waha 1.20 and NYMEX 3.10 → basis −1.90; 40 lots bought at −1.75 → **−\$15,000**. For a physical index buyer long NYMEX at $F$ and basis at $B$:

$$
NetPrice=I-(S-F)-[(I-S)-B]=F+B
$$

100,000 MMBtu, NYMEX 2.90, basis −0.50 → **2.40 fixed**. With final S 3.40 and index 3.10: physical 310,000 − futures 50,000 − basis 20,000 = **\$240,000**. Pipeline transport, shape and index mismatch remain open. Turkey's single UDN reference has no equivalent domestic hub-to-hub basis market; VGP (the gas forward market) physical delivery goes to BOTAŞ as a gas-day net position.

#### G4. Inside FERC, Gas Daily, index and swing

The [FERC 2022 Policy Statement, 87 FR 25237 ¶11, ¶92](https://www.govinfo.gov/link/fr/87/25237?link-type=pdf) **[P]** asks private index publishers to disclose volume, transaction count, range and weighted price; FERC does not produce the index itself. General arithmetic:

$$
I=\frac{\sum_i p_iv_i+\sum_j(S_{NYMEX}+b_j)v_j}{\sum_iv_i+\sum_jv_j}
$$

The second term converts physical basis trades. **The method comes from older texts by S&P, then called [[S&P Global Commodity Insights|Platts]]; S&P's current guide could not be read.** [2009 letter to CFTC](https://www.cftc.gov/sites/default/files/idc/groups/public/@lrfederalregister/documents/frcomment/09-013c003.pdf) and [July 2013 guide, PDF pp. 13–16](https://www.cftc.gov/sites/default/files/idc/groups/public/@otherif/documents/ifdocs/swapsubmissioncmegas11-6-13.pdf) **[P]**: the starting point is the volume-weighted average. A basis deal is priced at the final closing value of the expiring NYMEX contract plus the differential. It counts only if it was agreed on one of the first three days of [[Bidweek|bidweek]], east of the Rocky Mountains and not at a [[Permian Basin|Permian]] point, so Waha was an index of fixed-price trades. Below 25,000 MMBtu/day or five trades, editors may publish an assessment, or no price. The example assumes a point where basis deals count: fixed 3.05 × 40,000; 3.02 × 25,000; 2.98 × 15,000; basis −0.10 × 30,000 and −0.12 × 20,000 with NYMEX 3.10 → 130,000 MMBtu/day, index **\$3.013846/MMBtu** ([[Inside FERC]]). The [[Gas Daily]] "Midpoint" and NGI's "AVG" are not the same publication. The Midpoint is not the middle of the high and the low. It is the volume-weighted average of the reported trades, outliers left out, rounded to the nearest half cent (2013 guide, PDF pp. 14–15).

[ICE Waha Index](https://www.ice.com/api/productguide/spec/6590216/pdf), [Algonquin Swing](https://www.ice.com/api/productguide/spec/6590217/pdf) **[P]**:

$$
X^{index}=D^{-1}\sum_{calendarDays}I_d^{GasDaily}-I_m^{InsideFERC},\quad X_d^{swing}=I_d^{GasDaily}
$$

31 days: 10 × 1.10 + 5 × 0.40 + 10 × 1.05 + 6 × 2.60 = 39.10; average **1.261290**. With Inside FERC at 1.20 the index future's final is 0.061290; on a 2,500 MMBtu lot, **\$153.2258**, assuming a trade price of zero. Dividing by the number of weekdays changes a calendar-day contract. EIA's public spot snapshot republishes some licensed indices; it does not fully reproduce index production or futures finals for free. In the 2026-11-01 fetch, HH 2.68 and [[Tetco M3|TETCO-M3]] 1.34 → next-day basis **−1.34**; this is not a monthly basis future fixing. In Turkey, GRF (the daily gas [[Reference Price|reference price]]) comes from exchange trades, not from a private reported-trade survey.

#### G5. Reservation, commodity and in-kind fuel

[TGP FT-A sheets 14–16, effective 2026-11-01 (RP26-1329-000); sheet 32, effective 2026-04-01 (RP26-589-000)](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[P]**, read again on 2026-12-28. Zone 1→6 maximum monthly reservation \$16.0812/Dth of [[Maximum Daily Quantity|MDQ]], commodity \$0.2073 per delivered Dth, fuel 3.95% of receipts, EPCR 0.0422. A 50,000 Dth/day MDQ contract → reservation **\$804,060/month**, owed even with no flow.

$$
Receipts=Delivered/(1-f),\quad Fuel=Delivered\,f/(1-f)
$$

$$
V=P_r f/(1-f)+c+e+a,\quad AllIn=P_r+V+ReservationBill/Delivered
$$

$P_r$ is the receipt gas price in \$/Dth, $f$ the fuel rate, $c$ commodity, $e$ electric power cost, $a$ ACA. $V$ is the variable transport cost; with reservation sunk, the flow test is $P_d-P_r>V$. 30 days at 80% [[Load Factor|load factor]] → D = 1,200,000; receipts **1,249,349.30**, fuel **49,349.30 Dth**. P 2.68 and an **assumed** ACA of 0.0015: V **0.3612134**, flow break-even **3.0412134**, all-in **\$3.7112634/Dth**. With gas at 10, fuel alone is 0.411244; at 30.72, **1.263342**. Adding reservation back into the variable flow decision, once the reservation is already bought, gives a false dispatch signal.

Fuel tracker, [TGP Article XXXVII §5](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[P]**:

$$
f=(BaseFuelAndLoss+DeferredBalance)/(BaseFuelAndLoss+DeferredBalance+EstimatedThroughput)
$$

9.5 million fuel, a −0.3 million over-recovery and 620 million throughput → **1.46217%**. This is not a reproduction of the actual 3.95% path rate; zonal allocation and Dth-mile inputs are also needed ([[Fuel Retention]]). The filed rate, fuel tracker and [[Quarterly Index of Customers|Index of Customers]] are public; the actual bill is private. Turkish entry/exit capacity and service charges carry the same fixed/variable split, but in-kind fuel was not verified in this reading of ŞİD.

#### G6. Who wins a capacity release depends on the measure

[18 CFR 284.8](https://www.law.cornell.edu/cfr/text/18/284.8), [TGP Article VI §1.6](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[P]**. The replacement shipper pays; the original firm contract stays in place, and net resale proceeds are credited against reservation. For releases of one year or less, under the stated conditions, there is no rate cap; posting and bidding exemption rules apply separately ([[Capacity Release]]).

$$
NR=rQ T,\quad PV=rQ\frac{1-(1+i)^{-n}}i,\quad n=\min(T,1{,}825),\quad i=r_{FERC}/365
$$

$r$ is \$/Dth-day, $Q$ Dth/day, $T,n$ days. Three representative bids at the audit's current rate of 6.75%:

| Bid | r | Q | T | Net revenue | PV, \$ |
|---|---:|---:|---:|---:|---:|
| A | 0.30 | 50,000 | 151 | 2,265,000 | 2,233,464 |
| B | 0.55 | 50,000 | 75 | 2,062,500 | 2,048,075 |
| C | 0.42 | 30,000 | 151 | 1,902,600 | 1,876,110 |

Highest rate picks B; net revenue and PV pick A. B's 0.55 is above the filed daily maximum but may fall within the short-term release scope; the tariff and the offer terms set the rate method. Reservation prorated over 75 days is $16.0812×50{,}000×75×12/365=$ **1,982,613.70**, and the proceeds exceed it by **79,886.30**. TGP credits the releasing shipper with the demand charges it invoices to the replacement shipper, and the tariff states no cap at the releasing shipper's own bill (GT&C Article VI §1.11(i), sheet 339, effective 2016-04-01). Turkey's idle-capacity allocation (Atıl Kapasite) has a similar aim, but a direct shipper-to-shipper resale market was not verified.

#### G7. TGP monthly cash-out: each tier at its own multiplier

[LMS-PA §7(c)(iii), LMS-MA §7(c)](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[P]**. In each region, take the daily prices for the month and the first seven days of the next month: Index is their arithmetic mean, Buy the mean of the lowest seven, Sell the mean of the highest seven. With system deliverability weights $w_k$: $AP=\sum wIndex$, $LP=\sum wBuy$, $HP=\sum wSell$. A simple two-region example: A 2.6638 / 2.5771 / 2.7600; B 2.95 / 2.71 / 3.30; weights 60% / 40% → **AP 2.77828, LP 2.63026, HP 2.976**. The price inputs are representative; without paid NGI data the actual posting cannot be reproduced.

Absolute imbalance $J=|I|$ Dth, monthly scheduled $Sch$ Dth, $\tau=(0;0.05;0.10;0.15;0.20;\infty)$, tier multiplier $m_j$ and price $P$:

$$
CashOut=\sum_j[\min(J,\tau_jSch)-\tau_{j-1}Sch]^+m_jP
$$

A short shipper pays HP × (1; 1.15; 1.30; 1.40; 1.50); a long shipper receives LP × (1; 0.85; 0.70; 0.60; 0.50). For J ≤ 2,000 Dth the small-imbalance case uses AP; the lesser-of rule for monthly/operational data and the imbalance-trading options apply separately. **Multiplying all of J by the rate of the last tier reached is wrong.** See [[Imbalance Cash-Out]].

Sch 1.5m, J 180,000 = 12%: 75,000 in the first tier, 75,000 in the second, 30,000 in the third. At HP 2.976 the payable is **595,944**; at LP 2.63026 the receivable is **\$420,184.035**. Note 16's \$420,188.14 cannot be reproduced with the LP given here, so this guide uses the result computed from its own stated inputs. 1,900 × AP 2.77828 = **5,278.732**. The transport component added to the short quantity, $J(c+e+APf/(1-f))$ with c 0.2073 (sheet 15, effective 2026-11-01), e 0.0422, f 0.0395 → **\$65,475.92**. Invoices are private; monthly cash-out indices are in pipeline postings, and the underlying NGI series is paid. Turkey does not net daily imbalance within the month and carry it the same way.

#### G8. Daily imbalance and OFOs are not the same charge

[TGP LMS-MA §7(a)](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[P]**. If a region's ending net position is above 5% and the shipper is in the same direction, then for absolute daily imbalance $d$ and schedule $s$:

$$
q_1=[\min(d,0.2s)-\max(0.1s,1{,}000)]^+,\quad
q_2=[d-\max(0.2s,1{,}000)]^+,\quad Charge=2PAL\,q_1+4PAL\,q_2
$$

PAL \$0.3361/Dth, s 100,000, d 26,000 → q₁ = 10,000, q₂ = 6,000 → **\$14,788.40**. There are exceptions for bumping, an opposite-direction OFO and the pipeline's own failure to deliver; this is not the same eligibility test as the monthly cash-out.

[TGP Article X §3.4, §4.6, §5.4](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[P]**: there is also an Action Alert step at \$0.2198/Dth; starting the ladder at Critical Day 1 left it out. Critical Day 1 / 2 / Balancing Alert charge $(5+S)$ / $(10+S)$ / $(15+S)$ on the deviation $Dev$ Dth outside tolerance, where $S$ is the highest regional NGI daily spot. The Critical Day tolerance band is at least $\max(0.02Sch,500)$ Dth. Schedule 100,000, actual 110,000, tolerance 2,000, spot 9 → 8,000 × 14 = **\$112,000** ([[Operational Flow Order]]).

SNG's levels 1/2/3 charge 10; 15 + S; 25 + 2S **[P, [GT&C §41](https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=SNG&fname=SNG_EntireTariff.pdf)]**. At spot 9 → 10 / 24 / 43. CIG's critical unauthorized overrun charge is 5 × the monthly spot index with a separate volume exemption; putting a daily spot in place of the [[First-of-Month Index|monthly index]] only illustrates scale. EPNG applies the highest applicable penalty, with some small-invoice thresholds; penalties do not stack automatically. [18 CFR 284.12(b)(2)(v)](https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/pdf/CFR-2025-title18-vol1-sec284-12.pdf) requires net penalty revenue to be credited to shippers **[P]**. Public [[Critical Notice|critical notices]] give scope, time, direction and tolerance; invoices are private. Turkey's closest product is Zor Gün / Operasyonel Akış Tedbirleri (difficult-day and operational flow measures); under ŞİD a non-compliance penalty is computed separately at 50% of the relevant DGAF.

#### G9. SNG majority and EPNG carry

[SNG §14.1](https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=SNG&fname=SNG_EntireTariff.pdf) **[P]**. If a short shipper is on the side of the system's short majority, the high-price tiers are 100/115/125/140/150%; this is not the same as TGP, whose third tier is 130. In the minority, the index price applies. Schedule 1 million, short 60,000, HP 3, index 2.80: majority 50,000 × 3 + 10,000 × 3.45 = **\$184,500**, minority **\$168,000**. The 5,000 Dth small-balance rule and the price window apply separately. There is an economic resemblance to the direction factor in power imbalance; the time base is monthly.

[EPNG §10.3](https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=EPNG&fname=EPNG_EntireTariff.pdf) **[P]**:

$$
Q_{cash}=[|I|-\theta Sch]^+,\quad \theta=0.05/0.03/0\text{ by age of the carried imbalance}
$$

For an imbalance above 2%, the pipeline's receivable uses $\max(p_1,p_2)$ and the shipper's receivable $\min(p_1,p_2)$; otherwise, where eligible, the average is used. Schedule 1 million, owed 80,000, threshold 5% → 30,000 cashed out and 50,000 carried; p₁ = 2.50, p₂ = 2.90. The part above the threshold is also priced in tiers (§10.3(d), effective 2017-04-01, read 2026-12-28): 100/110/120/130/140% when owed to the pipeline and 100/90/80/70/60% when owed to the shipper, with bounds at 5, 10, 15 and 20%. 80,000 Dth is 8%, so the 30,000 Dth falls in the second tier: 30,000 × 2.90 × 1.10 = **\$95,700**. If the pipeline owes the shipper the same quantity, 30,000 × 2.50 × 0.90 = **\$67,500**. The rules for small amounts and January cash-out fall outside this example. No single US gas coefficient table can represent these three pipelines.

#### G10. Storage intrinsic value: the ratchet binds as much as the forward spread

An economic LP; $i,w,s$ are injection, withdrawal and inventory in Dth, forward $F$ \$/Dth, fees $c_i,c_w$, discount factor $DF$, fuel $\phi$:

$$
\max\sum_tDF_t[(F_t-c_w)w_t-(F_t+c_i)i_t]
$$

$$
s_t=s_{t-1}+(1-\phi)i_t-w_t,\quad0\le s_t\le S^{max},\quad s_0=s_T=0
$$

$$
i_t\le I_0-\alpha s_{t-1},\quad w_t\le W_0+\beta s_{t-1}
$$

Flow limits also include $i_t,w_t\ge0$. In this example $DF_t=e^{-0.05t/12}$ for $t=1,\ldots,12$, a continuous discount applied at the end of each month.

Rate inputs from [TGP FS Market Area sheet 61, effective 2026-04-01](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[P]**: injection/withdrawal \$0.0087/Dth, fuel 1.04%, space 0.0159 monthly, deliverability 1.1643 monthly. **The ratchet curve and the [[Forward Curve|forward curve]] are representative** and are not part of the tariff.

Forwards for April 2027–March 2028: 2.60 / 2.62 / 2.75 / 2.90 / 2.92 / 2.90 / 2.95 / 3.30 / 3.90 / 4.20 / 4.05 / 3.45. Capacity 1m Dth, I₀ 250,000, α 0.125, W₀ 100,000, β 0.35, rate 5%. HiGHS: injections in the first six months 250,000 / 219,075 / 191,975.422 / 168,228.063 / 38,585.599 / 142,645.213; then hold 1m through Oct–Nov; Dec–Mar withdraw 450,000 / 292,500 / 190,125 / 67,375. Total injection **1,010,509.30**, fuel 10,509.30. PV **\$1,076,868**; fixed space 190,800 + deliverability 209,574 = 400,374 → net **\$676,494**. The monthly rate, the injection limit and inventory are separate units; the fixed fee for 15,000 Dth/day of deliverability and the LP's monthly ratchet are not the same parameter.

The October and November capacity duals are degenerate; reporting 0.2805 / 0.5128 from one directional step as exact monthly shadow values is wrong. The total directional value of 1 Dth more capacity in every month, about **\$0.7933**, is more robust. The public stocks source is the EIA WNGSR; forward curves are mostly paid, and lease values are not published. In Turkey, `ng-tr-stock-amount` is pipeline **[[Line Pack|linepack]]**; do not combine it with underground storage in WNGSR terms. See [[Storage Intrinsic Value]].

#### G11. Rolling intrinsic and spread options

Each month the G10 LP is re-solved with the remaining curve and inventory, and the first month's decision is applied:

$$
V_{RI}=E\sum_tDF_t[(F_t^{(t)}-c_w)w_t-(F_t^{(t)}+c_i)i_t],\quad V_{ext}=V_{RI}-V_I
$$

A two-factor lognormal forward model under a representative pricing measure:

$$
F_T^{t+\Delta}=F_T^t\exp\{\sigma_se^{-\kappa\tau}\sqrt\Delta Z_1+\sigma_l\sqrt\Delta Z_2-\tfrac12(\sigma_s^2e^{-2\kappa\tau}+\sigma_l^2)\Delta\}
$$

$\Delta=1/12$ year, $\tau=T-t$ in years, $Z$ independent standard normals, $\sigma$ annual volatility, $\kappa$ the mean-reversion speed of the short factor. The model is a heuristic that excludes negative prices, with no guarantee of optimal stochastic control. In the earlier research, with σ_s 0.90, κ 1.5, σ_l 0.20, seed 20261101 and 3,000 antithetic pairs: RI **\$1,159,038 ± 8,106 standard error**, extrinsic about **\$82,170**. The audit's independent run with seed 777 and 1,500 pairs gave \$1,154,933 ± 11,345, statistically consistent. The Monte Carlo was not rerun in this round; the result is kept as evidence from the earlier research and audit, not as a new measurement. The bibliographic records of [Lai/Margot/Secomandi](https://doi.org/10.1287/opre.1090.0768) and [Boogert/de Jong](https://doi.org/10.3905/jod.2008.702507) were seen, but the paper text was not read, so the method basis is **[S]**.

In H10's Kirk formula, buy-side $F_1=2.90$, sell-side $F_2=4.20$, cost $K=c_i+c_w+\phi F_1=0.04756$; sigmas 0.45 / 0.60, rho 0.70, T 0.75, r 5% → **\$1.3198/Dth**; with K = 0, Margrabe gives **1.3561**. Discounted intrinsic **1.2063**, [[Extrinsic Value|time value]] **0.1134**. A [[Spread Option|spread option]] skips the ratchet and volume limits, so it is not the full value of a storage lease. A VGP forward strip could feed the same intrinsic problem; actual market depth was not shown.

#### G12. WNGSR and LNG netback

[EIA WNGSR, published 2026-10-29](https://ir.eia.gov/ngs/ngs.html): in the earlier live test, stocks for the week ending 2026-10-23 were 3,724 Bcf, against 3,644 the week before and a five-year average of 3,686 **[L]**. Net change **+80**, surplus to the five-year average **38 Bcf**. The [[Implied Flow|implied flow]] can include reclassification adjustments, so it need not equal $stock_t-stock_{t-1}$ every week. It is a survey estimate, not a tariff inventory statement.

The simple form of an [[Liquefied Natural Gas|LNG]] [[Free on Board|FOB]] contract is $P_{FOB}=\alpha HH+\beta$. The [Cheniere SPA announcement](https://lngir.cheniere.com/news-events/press-releases/detail/348/cheniere-signs-long-term-sale-and-purchase-agreements-to) confirms the index and the fixed fee **[P]**; it **does not confirm the 115% alpha**. EIA/[[US Department of Energy|DOE]]'s August 2026 average FOB of 7.63, HH 2.78 and an assumed alpha of 1.15 → implied beta **\$4.433/MMBtu**. That average does not set a signed SPA's fixed fee; it includes spot and commissioning sales.

The [[LNG Netback|netback]] model:

$$
d_L=km/(v_L×44.448),\quad T_{round}=d_L+d_B+d_{port},\quad y=1-bd_L-heel
$$

$$
Freight=(Charter×T_{round}+Canal)/V_{loaded},\quad
Netback=(P_{DES}-Regas)y-Freight
$$

$v$ is knots and 44.448 km/day per knot; $d_L,d_B,d_{port}$ are laden, ballast and port days; $b$ is the daily boil-off rate and $heel$ a fraction; charter is \$/day and $V$ MMBtu. The linear loss approximation is representative; actual voyage boil-off, fuel consumption and heel rules depend on the contract. [NETL 2019 Exhibits 5-9/5-10](https://www.energy.gov/sites/prod/files/2019/09/f66/2019%20NETL%20LCA-GHG%20Report.pdf) give route and speed anchors **[P, old]**; 174,000 m³ × 98% × 23 MMBtu/m³ = **3,921,960 MMBtu** loaded is an assumption. Laden 19.5 / ballast 20.9 knots, heel 2.5%, boil-off 0.1%/day, port 4 days, charter \$60,000/day, regas 0.40; Rotterdam 8,990 km with no canal fee, Asia 18,544 km with a \$1m canal fee. Destination prices 14.74 / 15.56 are **2026 H1 averages**, not same-day quotes.

| Route | Laden days | Round-trip days | Yield | Freight \$/MMBtu | Netback |
|---|---:|---:|---:|---:|---:|
| Gulf–Rotterdam | 10.3722 | 24.0497 | 0.964628 | 0.367924 | **13.46484** |
| Gulf–Shanghai, Panama | 21.3952 | 45.3573 | 0.953605 | 0.948871 | **13.50778** |

With HH 2.78 and the assumed alpha of 1.15, the Europe break-even is $P^*=(1.15HH+Freight)/y+Regas=$ **4.09565**. If the fixed beta is already sunk, the lift decision is Netback > alpha × HH; that the contract fee is still paid on cancellation is this example's assumption. Asia's 0.82 destination premium nets only **0.04294**. Cargo choice, the fixed fee and full-project profit are not the same calculation. DOE terminal FOB averages and EIA price articles supply public inputs; [[Japan Korea Marker|JKM]]/[[Title Transfer Facility|TTF]]/GCM fixings and forwards are licensed separately. No firm LNG netback to Turkey was computed by borrowing the Rotterdam route.

#### G13. How the gas price enters a power offer

One real observation for H8's spark and IHR: in the 2026-11-01 fetch, EIA [[Algonquin Citygate|Algonquin]] 1.50 and [[ISO-NE Internal Hub|Mass Hub]] 38.13 → gross spark at HR 7 **\$27.63/MWh**, IHR **25.42 MMBtu/MWh**. This ratio is not a real CT's efficiency. It reminds you that the prices do not represent one plant's fuel point and also reflect carbon, VOM and other marginal-fuel effects. The snapshot had no date row of its own; a likely 2026-10-30 delivery date was inferred from side tables, and no exact date is given.

[ISO-NE 2025 AMR Table 4-2](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf) **[P]**: 2025 DA on-peak LMP 80.69 (including FERP), gas 6.27, fuel + carbon from the spread fit 7.58. Carbon-adjusted IHR 80.69 / 7.58 = **10.64512**; spark at HR 7.8 **\$21.566/MWh**. [[Emission Allowance|Emissions allowance]] \$22.38/short ton × EIA 116.65 lb/MMBtu / 2,000 = **\$1.3053135/MMBtu**; the fit's 1.31 comes from rounded inputs. The rise from 2024's LMP of 46.62 is **34.07**, not note 16's 34.05. Against a gas rise of 3.21 the ratio is **\$10.6137/MWh per \$/MMBtu**; because of the FERP change and the use of averages it cannot be presented as a causal coefficient.

[PJM M15 Rev. 50, effective 2026-12-01, §1.7.4, §2.2.3, §2.3.2, §2.9](https://www.pjm.com/-/media/DotCom/documents/manuals/m15.pdf) **[P]**, read 2026-12-28:

$$
HR_{inc}=(HeatInput_i-HeatInput_{i-1})/(MW_i-MW_{i-1}),\quad
Offer=HR_{inc}PF\,FuelCost+MaintenanceAdder+OperatingAdder+OpportunityAdder
$$

$$
Adder_{10\%}=\begin{cases}\min(0.10Offer,100,2{,}000-Offer)&Offer<2{,}000\\0&Offer\ge2{,}000\end{cases}
$$

Heat input is MMBtu/hour; divided by MW it gives MMBtu/MWh. $PF$ is the ratio of actual to theoretical fuel burn. G2's points of 2,220 @ 300 MW and 4,900 @ 700 MW → incremental **6.70**, not the 7.0 full-load average. PF 1.02, fuel 1.34 + delivery 0.30, adders 2 + 0.5 → offer **13.70776**, and **\$15.078536/MWh** after the 10% adder. M15 Rev. 50 (effective 2026-12-01, PDF pp. 24, 27) still puts the adders inside the total fuel cost of §2.2.3 and adds them again in the §2.3.2 formula; §2.2.4 counts them once, and so does this example. A real Fuel Cost Policy, metered heat curve and offer eligibility are needed.

The single-bus dispatch LP is $\min\sum c_ip_i$ subject to $\sum p_i=L$, $0\le p_i\le\bar p_i$; the dual of the balance constraint is the LMP. Example with two units, 600 MW @ 20 and 400 MW @ 50, load 800 → dispatch 600 / 200, LMP **50**. On two separate buses with gas at 1.34 / 6.27, HR 7 and VOM 2, a constraint can make the local costs **11.38 / 45.89**. No "marginal [[Heat Rate|heat rate]]" can be read from the LMP/gas ratio without first removing network rent.

[[Coal-Gas Switching|Fuel switching]], excluding carbon and VOM: $P_g^*=(HR_{oil}/HR_{gas})P_{oil}$. From [EIA factors](https://www.eia.gov/environment/emissions/co2_vol_mass.php) the audit derived 22.45 / 163.45 = **0.137351 MMBtu/gal** **[P]** for [[Heating Oil|heating oil]], correcting a 0.1387 input taken from memory. At \$4.66/gal → **\$33.92771/MMBtu**. Oil steam HR 10.319 / gas 7 → switch price **50.01429**; oil CT 13.145 → **63.71139**. Using an October 2026 oil quote as January's [[Winter Storm Fern]] fuel would be wrong; this is only a representative fuel-switch calculation.

#### T13. GRF, GGF and the VGP opening price

[PUE, published 2023-12](https://www.epias.com.tr/wp-content/uploads/2023/12/Organize-Toptan-Dogal-Gaz-Satis-Piyasasi-Isletim-Usul-ve-Esaslari-PUE.docx), [VGPUE §10.3–10.4](https://www.epias.com.tr/wp-content/uploads/2023/12/Vadeli-Dogal-Gaz-Piyasasi-Isletim-Usul-ve-Esaslari-VGPUE.docx) **[P]**:

$$
GRF_G=\frac{\sum_{i\in[G-1\,08:00,G+1\,08:00)}p_iq_i}{\sum_iq_i},\quad
BF=RF(0.7BrentRatio+0.2TTFRatio+0.1HHRatio)FXRatio
$$

GRF is the gas reference price for gas day $G$; $BF$ is VGP's opening base price, built from a reference $RF$ and [[Brent Crude Oil|Brent]], TTF, [[Henry Hub]] and FX ratios. The GRF window, which leaves out late GEF session trades, matters; if there are no trades, the average of the previous seven GRFs is the fallback. Price is TL/1,000 Sm³ and volume in the same unit. 21,000 × 120; 21,100 × 80; 21,200 × 50; 20,900 × 40 → **GRF 21,048.27586**. Adding a GEF trade of 19,500 × 30 gives a full AOF (weighted average price) of **20,903.125**. RF 21,800, ratios 1.03 / 1.08 / 0.96, FX 1.02 → **22,969.788 TL/1,000 Sm³**. BF is an opening reference, not an actual trade price or a forward prediction.

GGF uses quantity-weighted trades when matched volume is sufficient. In a thin market there are 300/600-second eligibility rules for resting orders and a fallback to the previous GGF, followed by QP consistency adjustments across overlapping contracts. Because the full weight/matrix table was not run in the source note, no new "exact QP" formula is given. The output channels are `ng-drp`, `ng-spot-prices`, `ng-wrp` and `ng-vgp-ggf`. Their data production is not the same as a US private index.

#### T14. Turkish gas transmission, imbalance and BAST

[EPDK Decision 14197, effective 2026-01-01](https://www.botas.gov.tr/uploads/dosyaYoneticisi/142369-2026-iletim-tarifeleri.pdf), [ŞİD §2.8, §3.3, §14](https://www.botas.gov.tr/uploads/sayfaResim/191307-d_21122023_12275_kk.doc) **[P, 2023 consolidated ŞİD; later amendments not all scanned]**:

$$
Bill=(EntryRate+ExitRate)ReservedCapacity×Days+ServiceRate×Flow×Days
$$

Entry 0.009382 and exit 0.259986 TL/Sm³-day, service 0.332063 TL/Sm³. 1m Sm³/day reserved, 850,000 flowing, 30 days → capacity **8,081,040**, service **8,467,606.50**, total **16,548,646.50 TL**, excluding VAT. In winter, with actual 1.2 million against 1 million reserved, the overrun is $D×\min(T/R,4)×ExitRate×(T-R)$ with $D=1.5$ → **93,594.96 TL**. Applying the exit rate assumes a main exit; entry and export have their own rates.

Daily imbalance DI = entry − exit, in Sm³; a short shipper pays DGAF and a long shipper receives DGSF (the daily imbalance buy and sell prices). If BOTAŞ made no additional-balancer trade, or only locational trades, $DGAF=1.05GRF$ and $DGSF=0.95GRF$; if a relevant additional trade exists:

$$
DGAF=\max(1.05GRF,IDAF),\quad DGSF=\min(0.95GRF,IDSF)
$$

$IDAF$ and $IDSF$ are the prices of those additional balancing buys and sells. GRF for 2026-10-31 was 21,050 TL/1,000 Sm³ in the earlier live test **[L]**. Base DGAF **22,102.50**, DGSF **19,997.50**. 200,000 Sm³ short → **4,420,500 TL**; long → **3,999,500**. **Dividing by 1,000** is needed because of the field's unit. The net spread between the two sides on the same quantity is **421,000 TL**. With IDAF 23,000 / IDSF 19,000 the prices widen to 23,000 / 19,000. A 50,000 Sm³ non-compliance at 50% of DGAF → **552,562.50 TL**, on top of the normal imbalance. An instruction credit of $\min(|DI|,Instruction)×(DGAF-DGSF)$ gives **421,000 TL** for 200,000 Sm³ where eligible.

BAST is the allocation, to the participants defined in the tariff, of imbalance receipts − payments − net balancing cost, so that the operator neither gains nor loses from balancing; this description is an accounting summary, not the full charge-type equation. The 421,000 TL above is a residual before balancing costs, and there is no guarantee all of it is paid out at once. The [EPİAŞ gas settlement description](https://www.epias.com.tr/spot-dogal-gaz-piyasasi/piyasa-surecleri/surecler/uzlastirma/) **[P]** gives the traded-day and market-share basis. Public outputs are `ng-balancing-price`, `imbalance-amount` and `bast`; items that need TGT were not called live in the earlier round. It shares its neutrality purpose with Turkish electricity's SBDT; it does not follow the same calendar or allocation as TGP's annual Net Cashout Balance.

#### T15. Putting PTF and gas in the same energy unit

Using the reference $1{,}000\ Sm^3=10.64\ MWh_{thermal}$:

$$
G_{TL/MWhth}=Price_{TL/1000Sm^3}/10.64,\quad IHR_{thermal}=PTF/G,\quad
Spark=PTF-G/\eta
$$

This reference is a gross [[Coal Heat Content|calorific value]]; if the actual contract or calorific value differs, the same conversion does not apply. GRF of 21,050 on 2026-10-31 → **1,978.38346 TL/MWhth**; BOTAŞ's 2026-04-04 power-plant price of 18,000 → **1,691.72932**. With the 2026-11-01 PTF average of 2,856.96, gross IHR is **1.44409 / 1.68878 MWhth/MWhe**; at an assumed 50% efficiency, fuel cost is **3,956.7669 / 3,383.4586 TL/MWh**, excluding VOM, starts and transport. The two prices belong to different days and access conditions; this is not a plant's real profit. June 2026 capacity DMB of 3,283.50 / BOTAŞ 1,691.72932 → thermal input **1.940914**, implied efficiency **51.5221%**; if DMB is not entirely fuel, this inference is approximate. Public PTF, GRF, the BOTAŞ tariff and TEİAŞ parameter files supply the inputs; eptr2 does not yield a single "real plant spark" series.

### Calculation coverage and the limits of the checks

The report was written in two stages, systems and then calculations. The calculation writer stopped at the end of settlement. On 2026-11-02 the remaining five topics were completed from the preserved research and audit notes. The access results of the first systems research, dated 2026-11-01, stand unchanged in the next section; the recovery round did not re-test all 523 URLs.

| Research note | Calculations in this guide | Limit of the evidence |
|---|---|---|
| 00 and 10: clearing, LMP, Turkish baseline | F1–F21, T1–T3 | Older sections kept; corrections in audit note 17 govern |
| 11: settlement and uplift | S1–S27, T4–T7 | Public prices alone do not reproduce a private unit's settlement |
| 12: reserves, regulation, DR | R1–R12, T8–T9 | ERCOT's ASDC and reserve settlement text was read on 2026-12-28; the day-ahead AS payment still rests on the monitor's report. ERCOT, CAISO and ISO-NE regulation details remain open |
| 13: capacity and reliability | K1–K10, T10 | FRR posting and PJM penalty-rate source conflicts are kept visible; California and SPP gaps flagged |
| 14: rights, virtuals, hedges, PPA | H1–H12, T11 | Funding, schedule cap, degenerate awards and the off-peak interpretation limit are kept separate |
| 15: tariffs and incentives | U1–U12, T12 | Depends on tariff vintage and class; does not cover every state or every tax-eligibility case |
| 16: gas and fuel | G1–G13, T13–T15 | Pipeline-specific; the Henry Hub final settlement and the S&P index method come from texts dated 2007–2016, and the current CME and S&P texts could not be read |

For the new calculations, **205 checks** on the arithmetic of the stated inputs passed. They include dual and finite-difference checks in five reserve regimes, MISO's published scarcity example, two ASDC solutions, storage with ratchets and a small net-billing battery LP. **617 LaTeX expressions** in the five new sections rendered in KaTeX. In a separate round, the arithmetic and LP/DP scripts of the earlier independent audit were re-run. The known Area 2 rounding difference in note 13, which this guide's examples do not use, is recorded separately. The rolling-intrinsic Monte Carlo result, which was not re-run, is labelled in G11 as a historical research result. None of these checks proves that a formula is the market's current legal rule, or that it fully reproduces a private bill.

The replayable check script and the scope record are in the [recovery record](../../docs/handoff/eptr-recovery.md). Where a primary text could not be opened, the gap was not filled with a formula: ERCOT's charge types for RUC, set point deviation, RENA and CRRs (its energy and reserve settlement was read on 2026-12-28), CAISO's charge types, SPP's deficiency dollar formula, GGF's full QP weights, every rider across utilities, and private index rules all still need completing. These are the open verification limits of the finished report.

## Access Tests Covered 523 URLs, None From Inside the US

All live tests ran on 2026-11-01 from a Turkish network, for US systems roughly between 18:10 and 20:30 UTC. Nobody registered anywhere, logged in, or sent an email address or key, and no proxy or VPN was used to get around a block. [[Electric Reliability Council of Texas|ERCOT]]'s EMIL pages and some [[Energy Information Administration|EIA]] and [[Federal Energy Regulatory Commission|FERC]] pages were read from dated Internet Archive copies because the sites refused; that method stopped when the search budget ran out. The verification round probed 523 distinct URLs: 200 × 392, no response × 60, 403 × 53, 404 × 11, 401 × 4, 400 × 2, 405 × 1. A 200 proves only that the host served a file. Of the 40 claims checked from the notes, 26 were confirmed, 10 corrected and 4 left unconfirmed. The matrix shows what is visible from Turkey; how the same hosts behave from the US is unknown.

| System | Open from Turkey | Key or login needed | Refused or unreachable | Reason known? |
|---|---|---|---|---|
| [[PJM Interconnection\|PJM]] | `www.pjm.com` files, Data Viewer guest pages, [[PJM Generation Attribute Tracking System\|GATS]] report | API, key | `api.pjm.com` 403; `edart`, `oasis`, `dataminer` time out | No |
| [[Midcontinent Independent System Operator\|MISO]] | `public-api`, `docs.misoenergy.org`, `www`, `cdn` | Data Exchange, key | `apim`, `data-exchange` 403 | Yes, in writing: US or whitelisted IP |
| ERCOT | Only `developer.ercot.com` | API: key and token | All other `*.ercot.com` 403 | Yes, in writing: non-US restricted |
| [[Southwest Power Pool\|SPP]] | `www.spp.org`, `marketsplus.org` | None for public data | `portal`, `pubftp`, `transoutage`, `pricecontourmap` time out | No |
| [[California Independent System Operator\|CAISO]] | None | Unknown | All `caiso.com` DNS failure | No |
| NYISO | `oasis.prod.nysdi.com` shell, tariff PDF | Unknown | `*.nyiso.com` DNS failure; `oasis-postings` 403 at edge `IST50-P1`; `api`, `icap` connection refused | No |
| [[ISO New England\|ISO-NE]] | All CSV, cookie for `/transform/csv/` | Web Services, login | None | Not needed |
| EIA | `www`, `ir`, bulk files | API v2, free key | None today; earlier 403s were transient | Partly |
| [[Environmental Protection Agency\|EPA]] | `campd.epa.gov`, `www.epa.gov` | CAM API, free key | None | Not needed |
| FERC | None | Not applicable | `www`, `elibrary`, `data` 403; `eqrreportviewer` timeout | No |
| [[Commodity Futures Trading Commission\|CFTC]], [[Public Utility Data Liberation Project\|PUDL]], [[Bonneville Power Administration\|BPA]] | Everything tested | None | None | Not needed |
| [[Grid Status]] | `openapi.json`, `llms.txt`, terms PDF | API, key | `/v1/datasets` 401 by design | Not needed |

Data read live: MISO price and offer files, ISO-NE price, disclosure and [[Uplift|uplift]] files, [[Hourly and Daily Balancing Authority Operations Report|EIA-930]], `NUC_STATUS`, the ICE and bulk files, the CFTC API, WNGSR, BPA files and PUDL Parquet copies. No live data was read from ERCOT, SPP's data hosts, CAISO, NYISO, PJM's API, FERC's own hosts or any keyed API. For those systems this guide rests on documents, sample files or client code. SPP's published sample files are not live market data either.

Four claims stayed open and should count as unproven: that CAISO [[Open Access Same-Time Information System|OASIS]] needs no key; that NYISO's archive is moving from `mis.nyiso.com` to `oasis-postings`; the [[Extended Day-Ahead Market|EDAM]] and [[Portland General Electric|PGE]] dates; and that CAISO bids open after 90 days. Other unresolved questions: why PJM returns 403, and whether the Data Miner interface really works from Turkey; CAISO and NYISO data terms; the OASIS rate limit; [[Construction and Operations Plan|COP]] fields after [[Real-Time Co-Optimization|RTC+B]] and the SMNE unit; CAISO outage columns; NYISO bid file names; whether FERC 714 system lambda can stand in for a Southeast price; vendor prices; and the fate of the HIFLD layers. Verification covered 40 claims, not every line. Calculations in notes 01 to 04 were not re-derived beyond the arithmetic shown here, and the eptr2 baseline got spot checks only.

Some supports are old or one-sided. PJM's month-close feed timing dates from 2018, SPP Public Data Access from 2023-07, the ERCOT OpenAPI file from 2024-02, the [[Southeast Energy Exchange Market|SEEM]] Market Rules from 2024-05, and BPA's accounts of CAISO from 2018, 2022 and 2025. The Texas rules were read from the Cornell copy, not from the [[Public Utility Commission of Texas|PUCT]]. Most of the CAISO and NYISO channels rest on `gridstatus` code, written by the company that sells the hosted product, and vendor figures are vendor claims.

## Licensing Is a Harder Limit Than Geoblocking

Geographic access is a hosting decision; a licence needs text and permission. What follows is an engineering reading, not legal advice. EPTR's own terms of use and redistribution could not be read either, so the Turkish side of the comparison is open too.

| Source | Text | What it means for Tideseed |
|---|---|---|
| [[PJM Interconnection\|PJM]] | [Terms §1](https://www.pjm.com/-/media/DotCom/etools/edatafeed/data-license-agreement-edata-feed-data-miner-2.pdf): "non-members are specifically prohibited from republishing data"; the page says "internal use". Associate membership is \$2,500 a year, Full \$5,000 ([M33](https://www.pjm.com/-/media/DotCom/documents/manuals/m33.pdf)) | Hosting PJM data needs at least Associate membership **[P]** |
| [[Midcontinent Independent System Operator\|MISO]] | [Site terms](https://www.misoenergy.org/meet-miso/legal-and-privacy/) prohibit publication, derivatives and distribution; no market-data exception is visible | Legal review before distribution **[P]** |
| [[Southwest Power Pool\|SPP]] | [Terms](https://www.spp.org/terms-conditions/): "Any commercial use of these materials requires prior, express written authorization"; silent on whether this covers Portal data | Ask for written permission **[P]** |
| [[ISO New England\|ISO-NE]] | The [site text](https://www.iso-ne.com/legal-privacy) says non-personal use may be a violation; the [Information Policy](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/attach_d/attachment_d.pdf) says public information may be kept open | Needs a licence answer **[P]** |
| [[Electric Reliability Council of Texas\|ERCOT]] | General terms are reported to allow unmodified redistribution; API and Data Portal terms could not be read | Open question **[S]** |
| [[California Independent System Operator\|CAISO]], NYISO | Text could not be read | Open question |
| [[Energy Information Administration\|EIA]] | [Public domain, attribution requested](https://www.eia.gov/about/copyrights_reuse.php); series sourced from ICE and LSEG may be exceptions | Assess the ICE file separately **[P]** |
| [[Public Utility Data Liberation Project\|PUDL]] | [Code MIT, data CC-BY-4.0](https://raw.githubusercontent.com/catalyst-cooperative/pudl/main/README.rst) | Usable with attribution **[P]** |
| [[Grid Status]] | [Terms](https://www.gridstatus.io/legal/terms_of_use.pdf) bar competing products and resale | Internal analysis yes, a distributed data product no **[P]** |

The safest structure is a client that users run with their own keys, where Tideseed distributes code, not data. `gridstatus` is an example, not a source of permission. Whether the `MISOAPI` class rotating through several keys complies with MISO's terms is unknown; do not copy it.

## US Schemas Keep Breaking

[[Electric Reliability Council of Texas|ERCOT]] broke on 2025-12-05 with [[Real-Time Co-Optimization|RTC+B]], [[Midcontinent Independent System Operator|MISO]] on 2025-12-12 with the JSON switch, [[ISO New England|ISO-NE]] on 2026-03-31 with [prompt capacity](https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf), and [[Southwest Power Pool|SPP]] on 2026-04-01 with `SWPW` **[P, L]**. ERCOT's `Capped*` columns of 2026-08-28, MISO's certificate change of 2026-10-22 and the new [[Open Access Same-Time Information System|OASIS]] groups that came with [[Extended Day-Ahead Market|EDAM]] at [[California Independent System Operator|CAISO]] are dated from the client changelog **[S]**. This calls for a US counterpart of eptr2's `pre_2026`, `26_01` and `26_02` periods: a dated market-design calendar for every operator. A multi-year pipeline cannot work correctly without knowing these dates. The next changes fall within about a month of each other on the [[PJM Interconnection|PJM]] and EPTR sides:

| Date | System | Change | Evidence |
|---|---|---|---|
| 2026-12-01 | PJM | [RegUp and RegDn split](https://www.pjm.com/-/media/DotCom/markets-ops/ancillary/regulation-redesign-phase-2-faqs.pdf) ([[Regulation Up and Regulation Down]]), [Data Miner 26.12](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx), four new feeds | P |
| Early 2026-12 | [[Bonneville Power Administration\|BPA]] | [Draft day-ahead decision](https://www.rtoinsider.com/150279-bpa-to-issue-draft-day-ahead-market-decision-in-early-december/), final in 2027-02; decides whether Northwest prices stay on OASIS or move to [[Markets+]] | S |
| 2026-12-10 | PJM | [2029/30 BRA](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) | P |
| 2027-01-01 | EPTR | [Decision 14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf) in force; company-level volume wording absent from the list (text comparison); 15-minute DGP at the earliest from this date | P |
| 2027-01-28 | ERCOT | [NPRR1188](https://developer.ercot.com/applications/ews/Document%20Revisions/): `EnergyBidCurve` | P |
| 2027-10-01 | Markets+ | [Wave 1](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/bpa-proposed-decision-to-join-Markets-plus-letter-031626.pdf), separate portal | P |
| 2028-10-01 | Markets+ | Wave 2, depending on BPA's decision | P |
| Undated | [[Electric Quarterly Report\|FERC EQR]] | [XBRL-CSV](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm) and the four-month window | P |
| Undated | MISO | Market Reports removal plan paused, not cancelled | P |

## What It Adds Up To

The answer to "which US system is EPTR?" is a lag curve, not a product. For the same plant, Turkey publishes information before delivery as a plan. The US opens it in stages after delivery: aggregates at D+2, named outages at D+3, named detail at D+60, [[Masked Offer Data|masked offers]] at about 90 days, priced transactions a quarter plus a month later. [[Federal Energy Regulatory Commission|FERC]] defends this openly in [Order 2001](https://www.govinfo.gov/content/pkg/FR-2002-05-08/html/02-10806.htm) ([[FERC Order 2001]]): "This lag reduces any potential harm to competitors". So a "what will this plant do tomorrow" product has no inputs in the US, while a "why did the price come out this way" product has far richer inputs than EPTR offers.

The same lesson applies to Turkey's 2027 list. The US hides company positions in the spot market but names them later through the [[Electric Quarterly Report|EQR]]. If company-level rows really disappear in Turkey, no delayed named record is left behind either. This is a reading of the texts; no [[Energy Exchange Istanbul|EPİAŞ]] announcement to that effect was found.

For Tideseed, writing a new multi-[[Independent System Operator|ISO]] fetch client is the weakest option. `gridstatus` is BSD-licensed and patched the 2026-11-01 daylight-saving bug the same day. A standalone MCP server is no longer a gap either. The open space is the calculation layer: a dated settlement rule table by tariff and docket, plus an as-of ledger in the style of `publish_time`. The only calculators found were commercial, but that question was not searched separately, so treat it as unsettled. Vintages cannot be backfilled, so the ledger has to start on day one, and the calculation layer should not depend on `gridstatus`; it should take plain DataFrames or Parquet.

The first step is cheap. From a US runner, one day of [[California Independent System Operator|CAISO]] `TH_SP15_GEN-APND`, one keyed [[PJM Interconnection|PJM]] call, one NYISO `oasis-postings` file and one [[Electric Reliability Council of Texas|ERCOT]] report would close the report's biggest gaps in an afternoon. Using a US runner is the owner's decision, and each operator's terms should be read first.

## Go Deeper

1. [[Energy Data and Analytics Field Guide]] for the wider US data landscape, worked examples on [[Hourly and Daily Balancing Authority Operations Report|EIA-930]] and [[Electric Quarterly Report|EQR]], and the live debates.
2. [Grid Status publish-time concept](https://docs.gridstatus.io/developers/concepts/publish-time.md), the as-of grammar worth copying.
3. [16 TAC §25.506](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506), [[Electric Reliability Council of Texas|ERCOT]]'s disclosure calendar and the closest US text to Decision 14968.
4. [18 CFR 35.28](https://www.law.cornell.edu/cfr/text/18/35.28), the federal floor for offer, [[Uplift|uplift]] and commitment disclosure.
5. [PJM Data Miner API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf) and [Historic Data Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-historic-data-guide.pdf).
6. [SPP Markets Public Data Guide v36](https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip), the most complete file-level catalogue any operator publishes.
7. The Turkish source report and its research notes in `data/reports/` and `data/research_notes/EPTR benzeri ABD veri sistemleri/`. Notes 07, 17 and 18 override the earlier notes.

## Sources

Every claim above links to its primary document where the report gives one. The underlying research is:

- `data/reports/EPTR benzeri ABD veri sistemleri.md`, the Turkish report this guide is derived from (systems research 2026-11-01; calculations recovered 2026-11-02).
- [EPTR report recovery record](../../docs/handoff/eptr-recovery.md), with provenance and the replayable 205-check script.
- `data/research_notes/EPTR benzeri ABD veri sistemleri/`: 00 (eptr2 baseline), 01 to 06 (operators, federal, aggregators), 07 (verification of 00 to 06), 10 to 16 (calculations), 17 and 18 (verification of the calculations).

Access results are dated 2026-11-01 and were taken from a Turkish network. Treat every access finding as specific to that vantage point, and anything here older than six months as possibly stale.
