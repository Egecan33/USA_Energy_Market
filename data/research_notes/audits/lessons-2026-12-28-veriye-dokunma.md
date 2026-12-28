# Audit: the nine lessons of the `veriye-dokunma` track (issue #3)

Audited 2026-12-28, English and Turkish. The method and the verdict words are those of [lessons-2026-12-28.md](lessons-2026-12-28.md).

## Method

The subject of this track is data access, so the primary source is the live system or its official specification. Each command, code example and file in the lessons that this network can reach was run on 2026-12-28, and all arithmetic was run again in Python. Where a host is closed to this network, the claim was checked against an official specification or against the open-source client's code at a named version, and the lesson says so.

## Limits

- `ercot.com`, `api.pjm.com`, `oasis-postings.prod.nysdi.com`, `ferc.gov` and `cmegroup.com` answered 403. `caiso.com` and `nyiso.com` did not resolve. Nothing was done to get around this.
- No CAISO or NYISO file was read from its own server. NYISO's list pages and its LBMP course were read by a cloud session on 2026-12-28. CAISO's requests and column names come from `gridstatus` at a named commit, and one OASIS report from a live test made from a US network on 2026-11-02. CAISO's OASIS specification was not read. Of its tariff, a cloud session read the price correction rules on 2026-12-28.
- PJM, NYISO and CAISO price rows were tested on EIA's flat files, which stop on 2025-06-23. A format change after that date would not show.
- Of ERCOT's Nodal Protocols, only the price finality rules were read, by a cloud session on 2026-12-28. Other ERCOT rows rest on its developer site, its API specification and the Texas rule.
- No key, login or account was used, so routes that need one were checked only up to their refusal.

## Result

| Lesson | Confirmed | Corrected | Could not check | Claims | Status |
|---|---:|---:|---:|---:|---|
| `caiso-bati-veri` | 11 | 14 | 0 | 25 | draft to verified |
| `ercot-spp-veri` | 15 | 10 | 2 | 27 | draft to verified |
| `federal-veri` | 20 | 14 | 0 | 34 | draft to verified |
| `gridstatus` | 18 | 8 | 1 | 27 | draft to verified |
| `lmp-dogrulama` | 18 | 4 | 1 | 23 | draft to verified |
| `nyiso-isone-veri` | 24 | 13 | 2 | 39 | draft to verified |

The six claims that could not be checked are labelled in the lessons. No formula or quiz answer rests on them. One example does: the retention step in `ercot-spp-veri` uses ERCOT's display durations, which were read from the product cards on 2026-11-01 and could not be opened again. The other three lessons of the track, `pjm-miso-veri`, `surum-saat-tuzaklari` and `veri-haritasi`, are in [lessons-2026-12-28-veriye-dokunma-2.md](lessons-2026-12-28-veriye-dokunma-2.md).

## Sources and revisions

| Source | Revision or date |
|---|---|
| [`gridstatus`][gsc] | 0.37.0 (2026-10-22), commit `e464ba1` (2026-11-01), main at `fc02dee` (2026-12-26) |
| [EIA-930 half-year file][bal], [reference tables][ref] | Files dated 2026-12-27 |
| [Form EIA-930 instructions][f930] | Read 2026-12-28 |
| [EIA flat price files][eny1] | 2024 Q3 to 2025 Q2, last row 2025-06-23 |
| [SPP Marketplace Protocols][s121] | 121, 2026-11-03. The clauses used read the same in 120 |
| [SPP Public Data Guide][sppg] | v36 |
| [ERCOT API specification][erspec] | Main branch, read 2026-12-28 |
| [16 TAC §25.506][tac], [18 CFR 35.10b][eqr] | Read 2026-12-28 |
| [Order 917][o917] | 91 FR, 2026-03-24 |
| [NYISO Market Services Tariff][mst] | Edition of 2026-12-07 |
| [ISO-NE Market Rule 1, Sections 1 to 12][mr1] | Pages stamped up to 2026-11-01 |
| [196 FERC ¶ 61,198][e3176] | ER26-3176-000, 2026-09-14 |
| [MISO BPM-002][b2] | r27 |
| [PJM Manual 28][m28] | Rev. 105, effective 2026-12-01 |
| [SEEM Market Rules][seem] | The version posted on 2026-12-28 |

## `caiso-bati-veri`

`caiso.com` does not resolve here. The CAISO endpoint rows were checked in client code, not in CAISO's text. One OASIS report has a live test, made by this repository from a US network on 2026-11-02.

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| OASIS query names, versions, run codes, windows (31 days, 1 day, 1 hour), 5 s wait, three retries of 5, 5 and 10 s | [caiso.py][gsc], [caiso_constants.py][gscc] at `e464ba1` and `fc02dee` | confirmed | Client code. 37 datasets at the first commit, 39 at the second |
| HASP price column "not read" | [caiso.py][gsc], `_handle_lmp_hasp_15_min` | corrected | `MW` |
| No data, limit and late report look the same | [caiso.py][gsh], `OASIS_ERROR` | corrected | The XML body has a code: 1000 no data, 1015 file still being built |
| `PRC_CORR_GRP` times | [CHANGELOG][gsch] at `fc02dee` | corrected | `REPORT_GENERATED` is UTC; hour ending 25 is the repeated hour |
| LMP = MCE + MCC + MCL + MGHG | [Live test 2026-11-02][usg]; [BPA EIM 101][eim], pp. 87-88 | corrected | Was cited to BPA's 2025 policy, which defines the Markets+ price with three parts. The sum held on 241,400 node-hours. CAISO tariff Appendix C not read |
| Day-ahead GHG row: OASIS change or client gap | [gridstatus PR 867][pr867] | corrected | Always 0.0 before EDAM; the client dropped the column until 2026-05-04 |
| 25 hours on 2026-11-01 | [Live test][usg]; Python | confirmed | 9,656 nodes |
| Price correction window 3, 5 and 10 business days, 180 days | CAISO tariff [§35][s35] 35.2, 35.3; [§33][s33] 33.35; [§29][s29] 29.35, read by a cloud session | corrected | The press report was wrong for real time: its exception is 90 days after EIM entry. Day-ahead: 180 days after EDAM entry, open until 2027-03-30 at the latest |
| Named outage report, file name dates | [caiso.py][gsc] | corrected | The 08:30 snapshot and its coverage came from a search summary and were removed |
| WEIM 21 BAAs, BPA joined 2022-05-03 | [BPA policy][bpap]; [BPA EIM page][bpae] | confirmed | |
| Markets+ Wave 1 and 2 dates, WEIM exit | [BPA letter][bpal] (2026-03-16) | confirmed | |
| BPA draft decision in early December 2026 | [BPA day-ahead page][bpad] | corrected | Now early 2027, four options |
| WEIS ended 2026-04-01 | [SPP WEIS][weis] | confirmed | |
| EDAM entry dates, 13:00 target | press | confirmed | In the articles named. CAISO's own text not read; labelled as press |
| EIA-930 CISO table for October, regression, 1,539 and 884 hours | [EIA-930 file][bal], 2026-12-28 copy | confirmed | Recomputed: slope −0.969, R² 0.912 |
| p99 of the CISO gap 11,484; PACE 8.57%, NEVP 9.47% | same file | corrected | 11,479; 8.55%; 9.37%. The file was revised |
| CISO battery column empty, `SWPW`, `BHBA`, `WACM`, `WAUW` | [Reference tables][ref] (2026-12-27) | confirmed | |
| BPA row 2026-11-01 10:15, 7-day range | [Annual file][bpay] | confirmed | The 7-day file no longer holds it. The annual file gives +226 MW and an official +268 MW |
| Formula 7 equals BPA's net interchange | [baltwg3.txt][bpa3], [annual file][bpay] | corrected | The published value is 41 MW higher on average |
| `Basepoint` is WEIM's dispatch total | [twndbspt.txt][bpat] | corrected | Wind plants only |
| ICE table, spreads, 167 of 188, packages | [ICE file][ice], 2026-12-28 copy | confirmed | Every figure reproduces |
| Index formula inferred | [EIA wholesale page][whl] | corrected | EIA states it |
| Block days in formula 8 | [ICE file][ice] | corrected | Peak days, not calendar days: the Saturday to Monday package holds two |
| EQR deadlines | [18 CFR 35.10b][eqr]; [Order 917][o917] ¶64 | corrected | The rule now says four months; the old dates apply until the new filing system runs |
| Steps 1 to 9 and the quiz | Python | confirmed | |

## `ercot-spp-veri`

On 2026-12-28 `www`, `api` and `data.ercot.com` answered 403 here and SPP's Portal and FTP did not connect. `developer.ercot.com`, ERCOT's GitHub and `spp.org` opened. The ERCOT rows were checked in ERCOT's API guide and published spec, the SPP rows in Protocols 120, Data Guide 36 and its sample files.

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| D+2, D+3, D+7 and D+60 releases, 50 × gas trigger | [16 TAC 25.506][tac] (a) to (d) | confirmed | Formulas 1 and 5 |
| "Day type for D+2, D+3 and D+7 not confirmed" | [16 TAC 25.506][tac] (b), (c)(1), (c)(2) | corrected | Calendar days in all of them |
| Outage data on the third business day after the end | [16 TAC 25.506][tac] (d)(3) | confirmed | Amended with effect from 2025-05-28 |
| ERCOT outside FERC, from a law firm note | [16 USC 824][fpa] (b)(1); [CRS R47862][crs], PDF p. 5 | corrected | Now from the statute and the Congressional Research Service |
| Two headers, one-hour token, no refresh | [API guide][erauth] | confirmed | |
| 30 requests a minute, 1,000 files, US only | [Known Limitations][erlim] | confirmed | |
| Bulk download body known only from client code | [ERCOT spec][erspec], `/archive/{emilId}/download` | corrected | In the official spec, also `/bundle` |
| Spec last committed 2024-02-21, no RTC+B products | [ERCOT spec][erspec], commit `b19bdb8` | corrected | Replaced 2026-12-04: 250 paths, 144 of them new |
| COP fields, "2026 not verified" | [ERCOT spec][erspec], `np3-991-ex` | corrected | SOC fields added, still no MW schedule |
| Prices became `Capped*` everywhere, `DSTFlag` replaced | [ERCOT spec][erspec] | corrected | Only system lambda, bus LMP, MCPC by SCED and their correction reports. Settlement point prices keep their names. The flag has three names |
| 28 products added with RTC+B, 5 as files only | [Release Notes][errel], 2025-R11 | confirmed | Counted |
| EWS 2026-R7 on 2026-07-30, NPRR1188 on 2027-01-28 | [EWS revisions][erews] | confirmed | |
| Three row stores returned 200 with no rows | [api-specs issue 146][er146] | confirmed | |
| Battery charging outside demand | [api-specs issue 121][er121] | confirmed | |
| MIS display duration 5, 7, 31 and 1,462 days | product cards, read 2026-11-01 | could not check | The page answers 403 today. Labelled in the text |
| `NP1-346-ER` at D+3 | [ercot.py][gse] | could not check | Client code only, labelled |
| 63 reports, 21 charts, FTP paths, file names, masks | [SPP Data Guide 36][sppg] | confirmed | Counted |
| FTP password "inconsistent" between documents | [SPP Data Guide 36][sppg]; [Settlements guide][spps], p. 5 | corrected | Blank in a browser, an email address for programs |
| LMP, MLC, MCC and hub price formulas | [Protocols 121][s121] 4.5.3.1, 4.5.4.1 | confirmed | |
| Statement days, 330 and 365 days, fifth business day at 17:00 | [Protocols 121][s121] 4.5.11, 7.2.1.1 | corrected | Same in 119, 120 and 121. The day 4 weekend rule was missing |
| 09:30, 13:00, 13:45 | [Protocols 121][s121] 4.3.1, 4.3.2 | confirmed | |
| Parts A and B: 215,928 rows, six hubs, 296,791 mapping rows, 1,177 and 1,098 codes | [Sample files][sppg] | confirmed | Recomputed, every figure reproduces |
| Summer 2026 East and West averages | [SPP MMU Summer 2026][sppq] | confirmed | |
| SPP rows meet the sum of components | [Live test 2026-11-02][usg] | confirmed | 40,500 rows |
| ERCOT redistribution terms | none | corrected | Rested on a search summary, removed |
| Late price correction, ERCOT side without a deadline | ERCOT Protocols [§4][np4] 4.5.2(6), [§6][np6] 6.3(7), read by a cloud session | corrected | Final on the 2nd business day, 10:00 and 16:00; then only the Board |
| Parts C to G and the quiz | Python | confirmed | |


## `federal-veri`

All sources opened on 2026-12-28 except FERC's EQR Data Dictionary v3.5 (403). Its field numbers and the definition of Field 70 were checked in Order 917 instead. PUDL figures were recomputed from release v2026.12.0 and the EQR files dated 2026-12-04.

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Filing times, neighbor flows two days earlier, 3 and 30 day corrections, 10 MWh, energy codes, MWh values | [EIA-930 instructions][f930] | confirmed | |
| Interchange sign "inferred from live data" | [EIA-930 instructions][f930], pp. 5 and 9 | corrected | The form states the sign and expects demand plus net flow to equal net generation |
| 60 BAs, 53 with demand, 7 generation-only; 63 and 64 elsewhere | [Reference tables][ref]; [91 FR, 2026-03-23][fr930]; [EIA portal][port] | confirmed | |
| July 2026 table by BA | [PUDL][pudl] v2026.12.0 | corrected | MISO 100.00% of 743 hours, TVA 22.85%, 9 codes and 42.5% (was 99.87%, 23.12%, 8 and 41.9%). Means and ranges hold |
| Mean residual "+3.02% × 115,070 = 3,475" | same | corrected | The mean residual is 3,372 MWh, CISO −3,604. A mean ratio times a mean is not a mean residual |
| June 2025 did not change between two PUDL releases | v2025.9.1 and v2026.12.0 | confirmed | Four BAs, 720 hours, no difference |
| ERCO 2026-07-15 21:00 UTC | [EIA-930 file][bal] | confirmed | |
| EIA-923 sample, due date, confidentiality, release lag | [923 page][p923]; [923 instructions][f923] | confirmed | Newest month is now October 2026 |
| March 2025 preliminary against final, 3,151 plants | [PUDL][pudl] v2025.9.1 and v2026.12.0 | confirmed | 227,376,256 MWh (was ...257) |
| Barry June 2025 gap, "EIA or PUDL not determined" | [f923_2025.zip][z923], page 1 | corrected | The gap is in EIA's file |
| EQR filers, ERCOT exclusion, RTO reports | [18 CFR 35.10b][eqr]; [16 USC 824t][fpa220] (f) | confirmed | |
| Order 917 table | [Order 917][o917] PP 64-67, 86-92, 109-136 | corrected | Field 30 stays; only its capacity reassignment option goes. Resettlement and 12-quarter wording confirmed |
| FERC gave no timetable | [FR 2026-12-04][frtc] | corrected | No start date, but a technical conference on 2027-02-09 and 02-10 |
| Charge = quantity × price + transmission | [Order 917][o917] P 345 | confirmed | The definition itself |
| The identity holds for 100.0% of rows | [EQR 2026q2][eqrq] | corrected | 99.99% of the first 1.8 million ENERGY rows, 98.80% of a random 1.7 million |
| 52 files, 125.42 GB, 151,747,687 rows | [PUDL bucket][pudl] | corrected | 53 files, 113.72 GB, 164,349,222 rows in 2026q3 |
| Newark hour and month | [EQR 2026q2][eqrq]; CEMS; EIA-923 | corrected | Real-time amount −2,342.62 dollars, revenue 35,064.41 (was −2,342.94 and 35,064.09, from rounded averages). Month and ratios hold |
| Eq. F-11, F-15, F-20 | [Part 75 Appendix F][appf] 4.1, 5.2.1, 5.5.2 | corrected | Formulas hold. Units were "by dimensional analysis": gas flow is in 100 scf/hour, heat content in Btu/100 scf |
| MWge, 30 days, SO2 substitution at 95.0% | [40 CFR 75.57][c57], [75.64][c64], [75.33][c33] | confirmed | |
| Parish, Forney, Barry factors | [PUDL][pudl] CEMS and EIA-923 | confirmed | Forney gross 10,258,686 (was ...688) |
| CEMS stamp test, "behaves like hour-beginning" | [PUDL dictionary][pdict]; recomputed | corrected | PUDL defines the stamp as the start of measurement. All five rows reproduce; nine plants ran |
| WNGSR estimate for non-reporters | [WNGSR methodology][wmeth], equation graphic | corrected | It is a power, R^p(j). The lesson had a reconstructed linear form. The example is 10.95 Bcf, not 11.0 |
| WNGSR interpolation, strata, sample, timing, thresholds | [Methodology][wmeth]; [Revisions][wrev]; [Notes][wnote] | confirmed | |
| Week ending 2026-10-23, all regions and comparisons | [ngshistory.xls][whist], [ngsstats.xls][wstat] | confirmed | |
| COT table, open interest of two power contracts | [CFTC 72hh-3qpy][cot] | confirmed | |
| COT delta example, spreading, 20 traders, backlog dates | [Explanatory notes][cotn]; [91 FR 24207][frcot]; [CFTC 9147-25][cft] | confirmed | |
| Pipeline posting rules | [18 CFR 284.13][c284] (d)(1) | confirmed | Site test repeated: Enbridge now 403, Kinder Morgan opens |
| OASIS "updated hourly", 20 and 90 days, five years | [18 CFR 37.6][c376], [37.7][c377] | corrected | Reposted when the value changes. Retention holds |
| API limit, warning, paging | [EIA API docs][eapi] | corrected | Default sort since v2.1.9, September 2025 |
| Frozen portal files and the 200 with `text/html` | live test | confirmed | |
| Agency events and budget | [DOE FY2027][doe]; Federal Register 2026-02-02, 03-06, 03-23, 07-21 | confirmed | |
| Form 714 against EIA-930 | [PUDL][pudl] | confirmed | |
| GADS unit data confidential | [NERC letter 2026-02-05][nerc] | confirmed | Handled under Section 1500 of the NERC Rules of Procedure |
| Quiz and examples | Python | confirmed | |

## `gridstatus`

Package claims were read or run in the installed release 0.37.0, which is still the latest on PyPI. The hosted API was not called with a key.

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| 0.37.0 and `gridstatusio` 0.16.1 are the latest releases | [PyPI][pypi], [PyPI][pypio] | confirmed | |
| 462 `get_*` methods in 11 US classes, 527 in all; 15 market names | 0.37.0 parsed with `ast` | confirmed | |
| EIA class has no time zone; ISO-NE API "at most 10 retries"; hosted client "5 attempts" | 0.37.0; [gs_client.py][gsio] | corrected | US/Central; 3 retries, capped at 10; 5 retries |
| `get_lmp`, `save_to`, `"latest"` changes; PJM 11,681 to 13,018 nodes | [CHANGELOG][gschg] v0.37.0 | confirmed | |
| MISO 5-minute label fix "in 2026" | [CHANGELOG][gschg] v0.37.0; [main][gsch] | corrected | Fixed in 0.37.0. NYISO limiting constraints still carry the same shift in 0.37.0 |
| MISO keyed gateway fails on 0.37.0, fix only on `main` | [main CHANGELOG][gsch] | confirmed | No release since |
| Default `error="ignore"` drops a day, 576 of 876 rows | [decorators.py][gsdec]; run with 0.37.0 | confirmed | A forced error on 2026-11-01 gives 576 rows |
| `ISONE_APIS_PASSWORD`, `SECLEVEL=1`, embedded PJM key | [.env.template][gsenv]; 0.37.0 code | confirmed | The key was not used |
| NYISO posted congestion has the opposite sign | [EIA 2025 Q1][eny1], [2025 Q2][eny2]; [NYISO MST][mst] §17.1.1 | confirmed | Was "secondary sources only". Reversed sign gives equal zone energy within 0.02 in 37,327 of 37,327 intervals, tariff sign in none |
| Marcy 345 kV reference bus | [NYISO MST][mst] §2.18 | confirmed | |
| MISO energy is the same at every node | [MISO live file][misort], 2026-12-28 07:00 EST | confirmed | 17.99 at all 2,660 nodes. Example replaced with live rows |
| ERCOT files carry `CappedLMP` | [ERCOT spec][erspec]; [CHANGELOG][gschg] | corrected | Only three SCED reports and their corrections |
| Grid Status has no MCP server | [MCP page][gsmcp]; live 401 at the address | corrected | A hosted server with account sign-in and 14 tools |
| API parameters, audit fields, quota fields, estimated shift factors | [OpenAPI 1.3.0][gsapi] | confirmed | |
| UTC default, exclusive end, rate limits, export limits | [Handling Time][gstime]; [Rate Limits][gsrate]; [Data Exporter][gsexp] | confirmed | |
| Free 500,000 rows a month | [gridstatusio CHANGELOG][gsioc] | confirmed | |
| Free 250 requests, Professional 50 million rows | pricing page | could not check | Script gone (404), page 403. Labelled with its reading date |
| Terms of use | [Terms][gstos] 1.1.1, 1.2, 4.2, 4.4 | confirmed | Dated 2026-04-02 |
| PJM 50,000 rows, 600 and 6 connections, no redistribution | [API guide][pjapi]; [Data Miner page][pjdm] | confirmed | |
| Archive after 186 and 731 days, filters, one UTC year | [Historic data guide][pjhist] III, IV | confirmed | |
| Bus Model 14,099 rows | [PJM Bus Model][pjbus], 2026-09-16 | corrected | 14,098 buses; the title row had been counted. One day is 4,060,224 rows; 82 calls and 40.4 hours hold |
| "Upper bound" for the archive pull | same | corrected | Zones, hubs and aggregates come on top. Times by bus type added |
| PUDL and `gridstatus` do not overlap | [CHANGELOG][gschg]; [PUDL][pudl] | corrected | Both carry EIA-930 and EIA-923 |
| Vendor products | product pages of Yes Energy, GridTracker, Amperon, Argus, LevelTen, Modo | confirmed | Velocity Suite (404), Wood Mackenzie and ICE removed |
| Open Grid Emissions 2005-2025; `pyiso` 0.4.0 of 2017 | [OGE][oge]; [PyPI][pypyiso] | confirmed | |
| Host table | live test 2026-12-28 | corrected | Rerun. NYISO `oasis-postings` 403, SPP no connection |
| All arithmetic, time windows and quiz answers | Python | confirmed | |

## `lmp-dogrulama`

The day's files were recomputed from ISO-NE's and MISO's own servers. PJM, NYISO and CAISO rows come from EIA's flat files, which stop on 2025-06-23.

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| ISO-NE row counts, 25-hour day, `02X`, hub rows, residual, one energy value | [2026-11-02][ida2], [2026-11-01][ida1] and [2026-10-30][ida0] files | confirmed | 28,968 and 30,175 rows |
| MISO 2,628 nodes, one energy value per hour, HE18 rows, ex-ante against ex-post, 193 negative values | [Ex-post][mxp], [ex-ante][mxa], [10-30][mxo] files | confirmed | Every figure reproduces |
| Live MISO interval | [MISO live file][misort] | corrected | The 2026-11-01 interval cannot be read again. Replaced: 17.99 at all 2,660 nodes, 2026-12-28 07:00 EST |
| MISO five-minute label marks the end | [Rolling file][miroll] against the [live table][micons] | confirmed | HE 7 within 0.005 at 316 nodes; start labels miss by up to 1.19. Old test figures replaced |
| ISO-NE hourly price is the mean of 12 five-minute prices | [Five-minute prelim][i5p], [hourly final][irf]; [Market Rule 1][mr1] III.2.5(b) | confirmed | 86.1692 against 86.17 |
| "These few gaps may be corrections, not traced" | [Five-minute final][i5f] | corrected | One location, the Roseton interface. Three intervals were corrected by −2.96, which gives 0.74. All 1,207 agree with the final file |
| Missing MISO interval: weight goes "to the last or the next interval, which one is not stated" | [BPM-002 r27][b2] §9.1.5.1, PDF p. 321 | corrected | The weight is split, 7.5 minutes each. Step 9 is 86.0146 (was 85.6258 or 86.4033). Quiz 3 is 57.50 (was 55.00) |
| LMP identity and energy definition | [BPM-002 r27][b2] eq. 5-1 to 5-11; [SPP Protocols 121][s121] §4.5.3.1; [NYISO MST][mst] §17.1.1 | confirmed | Revisions updated from r26 and 120 |
| NYISO posted sign, "secondary sources, no row tried" | [EIA 2025 Q1][eny1], [Q2][eny2] | confirmed | Step 6 now uses real rows. 37,327 of 37,327 intervals |
| PJM identity, "not tried" | [EIA PJM hubs][epjm] | confirmed | 12 hubs, 25,908 intervals, residual 0.000001 |
| CAISO identity, "not tried" | [EIA CAISO hubs][ecai] | confirmed | Energy, congestion and loss only; the file has no greenhouse gas column |
| SPP sample row, 215,928 rows, two energy clusters | [Sample files][sppg] | confirmed | Field name is `GMTIntervalEnd` (was `GMTInterval`) |
| FTR pays the day-ahead congestion difference, no loss hedge | [PJM M06][m06] §6.1, §8.3 | confirmed | |
| ERCOT CRR pays the full price difference | [ERCOT market report 2025][esom], printed pp. 59-60 | confirmed | Was "secondary source" |
| Load pays the hourly or the interval price by market | [PJM M28][m28] §1A.1; [MS-OP-029 r61][op29] D.1; [SPP Guide 3.1][sg] §2.7.1; [NYISO MST][mst] §4.5; [Market Rule 1][mr1] III.3.2.1.1 | confirmed | |
| MISO S7, S14, S55, S105 | [BPM-005 r29][op29] §2 | confirmed | |
| PJM meter correction uses the monthly weighted price | [PJM M28][m28] §12.1 | confirmed | Rev. 105 |
| Load-weighted PJM reference | [PJM market report 2025][mma11] section 11 | confirmed | Source is the market monitor |
| ERCOT repeated-hour field | [ERCOT spec][erspec] | corrected | Three names, by report |
| Missing files: ISO-NE 200 with a message, MISO 404 | live test | confirmed | Rerun with files of December 2026 |
| ERCOT real-time price formula; CAISO load settlement | ercot.com, caiso.com | could not check | Sites closed. The lesson teaches no test for them |
| Dual model, reference table, FTR funding case, covariance, statement table, quiz | Python | confirmed | |
| Step 12 script | run | confirmed | Same three output lines |

## `nyiso-isone-veri`

NYISO's hosts are closed to this network, so NYISO rows come from EIA's copy and rules from the tariff. Every ISO-NE route in the lesson was run.

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| NYISO access | live test | confirmed | `nyiso.com` has no DNS here; the new server answers 403 "Request blocked" |
| MIS stopped three series; new server and folder names | NYISO's list pages [P-7][p7], [P-70A][p70a], [P-70C][p70c]; [PR 960][pr960]; [nyiso.py][nyc] at `fc02dee` | corrected | NYISO's lists show all three series updated on 12-27 or 12-28; only the client says they stopped. The cloud session read the lists on 2026-12-28. The server and folder names hold |
| "Fuel mix is still on MIS", "no announcement found" | [CHANGELOG][gsch] at `fc02dee`; [PR 960][pr960] | corrected | The new server has it, with solar since 2026-11-23. NYISO's load page links to the new server |
| Python's store "often lacks" GlobalSign R46 | live TLS test | corrected | Only older stores |
| MIS: about sixty report families, open without a key on 2026-07-27 | [apis.io][apis] | confirmed | Third-party test |
| 05:00, 11:00, confidential schedules, RTD five points | [NYISO MST][mst] 4.2.1.1, 4.2.5, 17.1.2 | confirmed | Edition of 2026-12-07 |
| RTC horizon 2.5 hours | [NYISO MST][mst] 2.18, 4.4.1.1 | corrected | Ten points. 2.18 says two hours and fifteen minutes, 4.4.1.1 and the monitor say two and a half hours. The lesson gives both |
| Price correction 17:00, 2 and 4 business days; 5 months, day 120 | [NYISO MST][mst] 20.3, 7.4.1 | confirmed | |
| "Four localities" in ICAP | [NYISO MST][mst] 2.12 | corrected | Three Localities (J, K, G-J) and the statewide area |
| Spot $6.25 and $3.37 | [NYISO report 2026 Q1][nyq1] slides 24, 95 | confirmed | |
| Uplift reports 20 and 90 days, bid data three months | [NYISO MST][mst] 4.1.3, 6.3 | confirmed | |
| LBMP formula, Marcy, zone weights, PTIDs | [NYISO MST][mst] 2.18, 17.1.1, 17.1.5, 17.1.6 | confirmed | |
| Posted congestion sign "not proven" | [EIA 2025 Q1][eny1], [Q2][eny2]; day-ahead [2025][nyda25], [2024][nyda24] | confirmed | 37,327 of 37,327 real-time intervals and 9,312 of 9,312 day-ahead hours. [NYISO's LBMP course][lbmp], read by the cloud session, writes the same rule (pp. 8 and 32) |
| ISO-NE static and cookie routes, row tags, 1,207 locations by type | live test | confirmed | |
| DASI and system load reports by date | live test | corrected | They need `start` and `end`; with `start` alone the server returns 500 |
| Missing file: 200 for offers, 404 for final prices | live test | corrected | It depends on the path, not the report: `/static-transform/` gives 200, `/histRpts/` gives 404 |
| Web services: about 90 groups, Basic login, 401 | [API documentation][nedoc]; live test | confirmed | 91 groups |
| Terms of use | [Legal page][neleg] | confirmed | |
| 10:30, 13:30, five and three business days, 101 days, Monday after the 9th | [Market Rule 1][mr1] III.1.10, III.2.9A, III.2.9B, III.3.6.1; [Billing Policy][nebill] 2.2 | confirmed | |
| Prelim against final, 2 of 286,059, $0.11 | 20 ISO-NE files, October 2026 | confirmed | Both at Roseton. Missing hours named: HE14 on 10-15, HE17 and HE18 on 10-20 |
| Hourly price is "approximately" the mean, "cause not resolved" | [10-29][i529] and 10-15 five-minute files | corrected | Components are averaged and rounded one by one, then added. 9,656 of 9,656 match |
| Hub is the plain mean of 32 nodes | [Market Rule 1][mr1] III.2.8(b); [10-01 file][ida01] | confirmed | |
| Vermont zone rebuilt within $0.04 to $0.11 | [weights file][nwt], [prices][nrt] | corrected | All 24 hours: $0.025 to $0.105 below |
| Offer release rule, 90 to 123 days | [Attachment D][attd] 3.0(a); live test | confirmed | August open, 1 September closed on 2026-12-28 |
| 369 assets, 365 and 355 repeat | offer files 2026-07-31, 2026-06-01, 2025-07-31 | corrected | 356 on 2025-07-31; the 355 belonged to 2025-07-01 |
| FCA 18, prompt auction | [Key stats][nekey]; [ER26-925][e925] P 1 | confirmed | "February" removed; the sources give the year |
| $9,337 on the web page against $3,500 in the rule | [FCM page][nefcm]; [Market Rule 1, Sec. 13][mr13] III.13.7.2.5 | confirmed | |
| Strike floor: "date conflict, FERC order could not be read" | [196 FERC ¶ 61,198][e3176] P 20, 62 | corrected | Accepted 2026-09-14, effective 2026-10-22 |
| Floor binding from 10-23, $270.17; example 11 | strike and reserve files, 10 delivery days | confirmed | Floor $161.13 on 12-28 |
| Expected Hub between $50 and $75 | same | corrected | Up to $73.26; night hours are far lower |
| GMM strike minus expected Hub is not $10 | same; [EMM comments][emm] | confirmed | 6.79 to 13.79. The reason given (two runs) is labelled an inference |
| SEEM price, benefit, cap, reports, retention | [Market Rules][seem] IV.C, V, VI.A; [BPM][seembpm] 3.6.1 | confirmed | Still the posted versions |
| SEEM volumes and prices | [2025 audit][seem25] | confirmed | |
| SEEM hourly price is live | [Settlement release][seemset]; [WRI][wri] | could not check | Needs an account. Labelled |
| OATI OASIS content | none | could not check | No connection. Labelled |
| Balance row: SOCO 21,761 − 2,080; "TVA off by 1 MW" | [EIA-930 file][bal], 2026-12-27 | corrected | That row is no longer in the file. SOCO exact in 4,297 of 4,297 hours, TVA in 279 of 4,297 |
| EQR scope, dates, size | [18 CFR 35.10b][eqr]; [Order 917][o917] P 64; [PUDL][pudleqr] | confirmed | |
| ICE files: seven products, no ERCOT North, no Southeast | five yearly files, 2022 to 2026 | confirmed | |
| Row counts, release table, SEEM and sign examples, quiz | Python | confirmed | |

[apis]: https://apis.io/apis/nyiso/nyiso-mis-public-data/
## Follow-up on the same day, in files of other tracks

These changes replace older rows in the audits of the other tracks, which were not edited.

| File | Change | Evidence |
|---|---|---|
| `arr-fonlama`, `artik-paralar`, `baz-riski`, `ftr-temelleri` | NYISO's reversed sign is no longer "secondary, not tested" | [NYISO's LBMP course][lbmp], pp. 8 and 32, read by the cloud session. EIA's day-ahead files [2025][nyda25] and [2024][nyda24]: congestion differs between zones by 5 cents or more in 9,312 hours, and only the reversed sign gives one energy price (within 2 cents) in all of them |
| `talimat-sapmasi`, `uplift-isolar`, `uzlasma-takvimi` | SPP Protocols 120 replaced by [121][s121] | §4.4.4, §4.4.4.1, §4.5.11, §4.5.12 and §7.2 have the same text on the same PDF pages in both; the version 119 history row too |
| Note 04 | ICAP Localities, RTC horizon, EIA-930 balance by area, sign, hourly rounding, strike floor docket | Rows above |
| Note 06 | Grid Status has a hosted MCP server; RTC horizon | [MCP page][gsmcp]; [NYISO MST][mst] 2.18 |
| Note 10 | MISO missing interval; Roseton gap traced; sign | [BPM-002 r27][b2] §9.1.5.1, PDF p. 321; ISO-NE files |
| Note 13 | ISO-NE performance rate $9,337 to $3,500 since 2026-09-01; script rerun | [Market Rule 1, Sec. 13][mr13] III.13.7.2.5. The old script reproduced the old output first |
| `docs/usgrid.md` | Newark Energy Center, June 2026, reproduces | PUDL: EQR 192,760.3, EIA-923 191,588, CEMS 198,598 MWh |

`usgrid --check` cannot test NYISO's sign: `gridstatus` computes the energy column as the remainder, so the sum always holds.

[appf]: https://www.law.cornell.edu/cfr/text/40/appendix-F_to_part_75
[attd]: https://www.iso-ne.com/static-assets/documents/regulatory/tariff/attach_d/attachment_d.pdf
[b2]: https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip
[bal]: https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv
[bpa3]: https://transmission.bpa.gov/Business/Operations/Wind/baltwg3.txt
[bpad]: https://www.bpa.gov/learn-and-participate/projects/day-ahead-market
[bpae]: https://www.bpa.gov/learn-and-participate/projects/energy-imbalance-market
[bpal]: https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/bpa-proposed-decision-to-join-Markets-plus-letter-031626.pdf
[bpap]: https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf
[bpat]: https://transmission.bpa.gov/Business/Operations/Wind/twndbspt.txt
[bpay]: https://transmission.bpa.gov/Business/Operations/Wind/OPITabularReports/WindGenTotalLoadYTD_2026.xlsx
[c284]: https://www.law.cornell.edu/cfr/text/18/284.13
[c33]: https://www.law.cornell.edu/cfr/text/40/75.33
[c376]: https://www.law.cornell.edu/cfr/text/18/37.6
[c377]: https://www.law.cornell.edu/cfr/text/18/37.7
[c57]: https://www.law.cornell.edu/cfr/text/40/75.57
[c64]: https://www.law.cornell.edu/cfr/text/40/75.64
[cft]: https://www.cftc.gov/PressRoom/PressReleases/9147-25
[cot]: https://publicreporting.cftc.gov/resource/72hh-3qpy.json
[cotn]: https://www.cftc.gov/MarketReports/CommitmentsofTraders/ExplanatoryNotes/index.htm
[crs]: https://www.congress.gov/crs_external_products/R/PDF/R47862/R47862.4.pdf
[doe]: https://www.energy.gov/documents/doe-fy-2027-volume-2-eia
[e3176]: https://www.iso-ne.com/static-assets/documents/100039/er26-3176-000.pdf
[e925]: https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf
[eapi]: https://www.eia.gov/opendata/documentation.php
[ecai]: https://www.eia.gov/electricity/wholesalemarkets/csv/caiso_lmp_rt_5min_zones_2025Q1.csv
[eim]: https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf
[emm]: https://www.potomaceconomics.com/wp-content/uploads/2026/08/EMM-Comments-on-DAAS-Reforms_8-06-2026.pdf
[eny1]: https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_rt_5min_zones_2025Q1.csv
[eny2]: https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_rt_5min_zones_2025Q2.csv
[epjm]: https://www.eia.gov/electricity/wholesalemarkets/csv/pjm_lmp_rt_5min_hubs_2025Q1.csv
[eqr]: https://www.law.cornell.edu/cfr/text/18/35.10b
[eqrq]: https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/ferceqr/core_ferceqr__transactions/2026q2.parquet
[er121]: https://github.com/ercot/api-specs/issues/121
[er146]: https://github.com/ercot/api-specs/issues/146
[erauth]: https://developer.ercot.com/applications/pubapi/user-guide/registration-and-authentication
[erews]: https://developer.ercot.com/applications/ews/Document%20Revisions/
[erlim]: https://developer.ercot.com/applications/pubapi/known-limits/
[errel]: https://developer.ercot.com/applications/pubapi/relnotes/
[erspec]: https://github.com/ercot/api-specs/blob/main/pubapi/pubapi-apim-api.json
[esom]: https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
[f923]: https://www.eia.gov/survey/form/eia_923/instructions.pdf
[f930]: https://www.eia.gov/survey/form/eia_930/instructions.pdf
[fpa]: https://www.law.cornell.edu/uscode/text/16/824
[fpa220]: https://www.law.cornell.edu/uscode/text/16/824t
[fr930]: https://www.govinfo.gov/content/pkg/FR-2026-03-23/html/2026-05643.htm
[frcot]: https://www.govinfo.gov/content/pkg/FR-2026-05-05/html/2026-08743.htm
[frtc]: https://www.govinfo.gov/content/pkg/FR-2026-12-04/pdf/2026-24648.pdf
[gsapi]: https://api.gridstatus.io/openapi.json
[gsc]: https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py
[gscc]: https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso_constants.py
[gsch]: https://github.com/gridstatus/gridstatus/blob/fc02dee6f6d1ea5b3caa5ad3530610c225077513/CHANGELOG.md
[gschg]: https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md
[gsdec]: https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/decorators.py
[gse]: https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/ercot.py
[gsenv]: https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/.env.template
[gsexp]: https://docs.gridstatus.io/data/data-exporter.md
[gsh]: https://github.com/gridstatus/gridstatus/blob/fc02dee6f6d1ea5b3caa5ad3530610c225077513/gridstatus/caiso/caiso.py
[gsio]: https://github.com/gridstatus/gridstatusio/blob/409698c85c5726239532c350b66a8f868b4c5dde/gridstatusio/gs_client.py
[gsioc]: https://github.com/gridstatus/gridstatusio/blob/409698c85c5726239532c350b66a8f868b4c5dde/CHANGELOG.md
[gsmcp]: https://docs.gridstatus.io/developers/ai-agents/mcp-server.md
[gsrate]: https://docs.gridstatus.io/grid-status-api/rate-limits.md
[gstime]: https://docs.gridstatus.io/developers/concepts/handling-time.md
[gstos]: https://www.gridstatus.io/legal/terms_of_use.pdf
[i529]: https://www.iso-ne.com/static-transform/csv/histRpts/5min-rt-final/lmp_5min_20261029_16-20.csv
[i5f]: https://www.iso-ne.com/static-transform/csv/histRpts/5min-rt-final/lmp_5min_20261015_17-18.csv
[i5p]: https://www.iso-ne.com/static-transform/csv/histRpts/5min-rt-prelim/lmp_5min_20261015_17-18.csv
[ice]: https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx
[ida0]: https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261030.csv
[ida01]: https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261001.csv
[ida1]: https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261101.csv
[ida2]: https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261102.csv
[irf]: https://www.iso-ne.com/static-transform/csv/histRpts/rt-lmp/lmp_rt_final_20261015.csv
[m06]: https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf
[m28]: https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf
[micons]: https://public-api.misoenergy.org/api/MarketPricing/GetLmpConsolidatedTable
[miroll]: https://public-api.misoenergy.org/api/MarketPricing/GetRealTimeFiveMinExPost/Rolling
[misort]: https://public-api.misoenergy.org/api/MarketPricing/GetRealTimeFiveMinExPost/Current
[mma11]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec11.pdf
[lbmp]: https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6
[mr1]: https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf
[mr13]: https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf
[mst]: https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf
[mxa]: https://docs.misoenergy.org/marketreports/20261101_da_exante_lmp.csv
[mxo]: https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv
[mxp]: https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv
[nebill]: https://www.iso-ne.com/static-assets/documents/2017/09/sect_i_ex_id.pdf
[nedoc]: https://webservices.iso-ne.com/docs/v1.1/
[nefcm]: https://www.iso-ne.com/markets-operations/markets/forward-capacity-market
[nekey]: https://www.iso-ne.com/about/key-stats/markets
[neleg]: https://www.iso-ne.com/legal-privacy
[nerc]: https://www.nerc.com/globalassets/programs/rapa/gads/feb.-5-2026-response-to-spp-mmu-appeal-under-section-1503-rop.pdf
[nrt]: https://www.iso-ne.com/static-transform/csv/histRpts/rt-lmp/lmp_rt_final_20260901.csv
[nwt]: https://www.iso-ne.com/static-transform/csv/histRpts/nodalload/nodalloadweights_4003_202609.csv
[np4]: https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx
[np6]: https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx
[nyc]: https://raw.githubusercontent.com/gridstatus/gridstatus/fc02dee6f6d1ea5b3caa5ad3530610c225077513/gridstatus/nyiso.py
[nyq1]: https://www.potomaceconomics.com/wp-content/uploads/2026/07/NYISO-Quarterly-Report_2026Q1_revised_7-20-2026.pdf
[nyda24]: https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2024.csv
[nyda25]: https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv
[o917]: https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm
[oge]: https://github.com/singularity-energy/open-grid-emissions
[op29]: https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip
[p923]: https://www.eia.gov/electricity/data/eia923/
[p70a]: https://mis.nyiso.com/public/P-70Alist.htm
[p70c]: https://mis.nyiso.com/public/P-70Clist.htm
[p7]: https://mis.nyiso.com/public/P-7list.htm
[pdict]: https://docs.catalyst.coop/pudl/en/nightly/data_dictionaries/pudl_db.html
[pjapi]: https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf
[pjbus]: https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-bus-model-updates/lmp-bus-model.xlsx
[pjdm]: https://www.pjm.com/markets-and-operations/etools/data-miner-2
[pjhist]: https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-historic-data-guide.pdf
[port]: https://www.eia.gov/electricity/wholesalemarkets/
[pr867]: https://github.com/gridstatus/gridstatus/pull/867
[pr960]: https://github.com/gridstatus/gridstatus/pull/960
[pudl]: https://docs.catalyst.coop/pudl/en/nightly/data_access.html
[pudleqr]: https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferceqr.html
[pypi]: https://pypi.org/project/gridstatus/
[pypio]: https://pypi.org/project/gridstatusio/
[pypyiso]: https://pypi.org/project/pyiso/
[ref]: https://www.eia.gov/electricity/930-content/EIA930_Reference_Tables.xlsx
[s121]: https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip
[s29]: https://www.caiso.com/documents/section-29-energy-imbalance-market-as-of-sep-11-2026.pdf
[s33]: https://www.caiso.com/documents/section-33-extended-day-ahead-market-as-of-sep-11-2026.pdf
[s35]: https://www.caiso.com/documents/section-35-market-validation-and-price-correction-as-of-may-1-2026.pdf
[seem]: https://southeastenergymarket.com/wp-content/uploads/SEEM-Market-Rules-1.pdf
[seem25]: https://southeastenergymarket.com/wp-content/uploads/2025-Annual-Report.pdf
[seembpm]: https://southeastenergymarket.com/wp-content/uploads/SEEM-Business-Practices-Manual.pdf
[seemset]: https://southeastenergymarket.com/wp-content/uploads/FERC-Accepts-Southeast-Energy-Exchange-Market-Settlement.pdf
[sg]: https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip
[sppg]: https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip
[sppq]: https://www.spp.org/Documents/78052/SPP%20MMU%20QSOM%20Summer%202026.pdf
[spps]: https://www.spp.org/Documents/73981/Settlements_Public_Data_Guide_v2.11_20250602.pdf
[tac]: https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506
[usg]: https://github.com/Egecan33/USA_Energy_Market/blob/main/docs/usgrid.md
[weis]: https://www.spp.org/western-services/weis/
[whist]: https://ir.eia.gov/ngs/ngshistory.xls
[whl]: https://www.eia.gov/electricity/wholesale/
[wmeth]: https://ir.eia.gov/ngs/methodology.html
[wnote]: https://ir.eia.gov/ngs/notes.html
[wrev]: https://ir.eia.gov/ngs/revisions.html
[wri]: https://www.wri.org/technical-perspectives/southeast-energy-market-missed-cost-savings
[wstat]: https://ir.eia.gov/ngs/ngsstats.xls
[z923]: https://www.eia.gov/electricity/data/eia923/xls/f923_2025.zip
