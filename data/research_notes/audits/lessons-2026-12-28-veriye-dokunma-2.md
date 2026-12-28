# Audit: three more lessons of the `veriye-dokunma` track (issue #3)

Audited 2026-12-28, English and Turkish: `veri-haritasi`, `surum-saat-tuzaklari`, `pjm-miso-veri`. The other lessons of the track are in [lessons-2026-12-28-veriye-dokunma.md](lessons-2026-12-28-veriye-dokunma.md). The verdict words are those of [lessons-2026-12-28.md](lessons-2026-12-28.md).

## Method

The primary source is the live system or its official specification. Files, feeds and commands that this network can reach were run on 2026-12-28, without an account or a key, and all arithmetic was run again in Python.
Where a host refuses this network (ERCOT, CAISO, NYISO, FERC, the PJM API), the claim was checked against the official specification, the tariff or manual on an official site, or the open-source client's code at a named version. Nothing was done to get around a refusal.

## Result

| Lesson | Confirmed | Corrected | Could not check | Claims | Status |
|---|---:|---:|---:|---:|---|
| `veri-haritasi` | 24 | 17 | 3 | 44 | draft to verified |
| `surum-saat-tuzaklari` | 22 | 24 | 1 | 47 | draft to verified |
| `pjm-miso-veri` | 19 | 17 | 2 | 38 | draft to verified |

The 6 claims that could not be checked are labelled in the lessons. No formula, worked example or quiz answer rests on them.

On request, `nyiso-isone-veri` (audited in the other file) was changed in six places after its audit: MIS still updates the three series that the client calls stopped, about ten days are plain CSV, the load forecast is posted between 07:10 and 08:25 EST, and the LBMP sign rule cites [NYISO's LBMP course][lbmp]. The evidence is the course and the [MIS list pages][p7], which the cloud session read on 2026-12-28; they do not open from here.

The same day these findings were carried into research notes `01-pjm-miso.md`, `04-nyiso-isone-southeast.md` and `05-federal.md`, the EPTR report and the US Market Data Systems Field Guide. Each changed line there gives its source and date. The CAISO and ERCOT price finality rules were also carried into `caiso-bati-veri` and `ercot-spp-veri`.

## Sources and revisions

| Source | Revision or date |
|---|---|
| [PJM Manual 11][m11] | Rev. 138, effective 2026-12-01 |
| [PJM Manual 28][m28], [Manual 29][m29], [Manual 33][m33] | M28 Rev. 105, effective 2026-12-01; M29 Rev. 32, effective 2025-05-21; M33 Rev. 21, effective 2026-04-22 |
| [PJM Operating Agreement][pjoa], Schedule 1 | §1.10.8(e) from ER26-3759-000, effective 2026-12-01 |
| [Data Miner 2 API guide][pjapi], [release notes][pjrn] | v15, 2026-02-10; notes up to 26.12.1 and 2.0.28 (2026-12-24) |
| [PJM Bus Model][pjbus] | 2026-09-16 |
| [MISO BPM-002][b2], [BPM-005][b5], [BPM-010][b10] | r27, r29, r22 |
| [MISO report files][mrp], [Public API][mpub] | Opened 2026-12-28 |
| [SPP Marketplace Protocols][sppp], [Data Guide][sppdg] | 121; v36 |
| [NYISO Market Services Tariff][mst], [MIS index pages][p2a] | Edition of 2026-12-07; index pages read by the cloud session on 2026-12-28 |
| [ERCOT API specification][erspec] | Main branch, read 2026-12-28 |
| [BPA EIM Business Practice][bpa5] | Version 5 |
| CAISO tariff [§11][s11], [§29][s29], [§33][s33], [§34][s34], [§35][s35] | As of 2026-07-22, 2026-09-11, 2026-09-11, 2026-05-01, 2026-05-01; read by the cloud session on 2026-12-28 |
| ERCOT Nodal Protocols [§4][np4], [§6][np6], [§9][np9] | 2026-12-01; read by the cloud session on 2026-12-28 |
| [ISO-NE Market Rule 1][mr1], [Billing Policy][isob] | Files on the ISO-NE site, read 2026-12-28 |
| [gridstatus][gse] | 0.37.0; commit `e464ba1`; [main][gsm3] at `fc02dee` (2026-12-26) |
| [EIA-930 half-year file][bal], [reference tables][ref] | Read 2026-12-28 |
| [Order 917][o917], [18 CFR 35.28][c35] | 91 FR, 2026-03-24; read 2026-12-28 |

## `veri-haritasi`

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| FPA 220 paragraphs, NGA 23, Fifth Circuit on Order 720 | [16 USC 824t][fpa220]; [15 USC 717t-2][nga23]; 5th Cir., 2011-10-24 | confirmed | |
| Offers within three months, uplift EOM + 20 and + 90 days | [18 CFR 35.28][c35] (g)(5), (g)(10) | confirmed | |
| Order 719 "masked identities" | [Order 719][o719] PP 420-423 | corrected | It cut the lag from six months to three and kept the masking |
| Orders 889, 760, 768, 844 rows | order texts in the Federal Register | confirmed | |
| Order 2001 on the 30-120 day lag | [Order 2001][o2001] PP 121-123 | confirmed | |
| EQR deadlines, four-month window without a date | [18 CFR 35.10b][eqr]; [Order 917][o917] PP 35-39, 64 | confirmed | Technical conference on 2027-02-09 and 02-10 added ([91 FR 79707][frtc]) |
| Fields "removed" on 2026-05-26 | [Order 917][o917] P 118 | corrected | Sellers stop reporting them; dictionary v3.5 stays in force |
| EIA-930 released within 60 minutes and at 07:00 | [Form instructions][f930]; [About the data][a930] | corrected | Those are filing deadlines. EIA shows demand after about an hour, the rest by about 11:00 the next day |
| Sign of interchange "from the live values" | [Form instructions][f930], FLOW and Energy balance | corrected | The form states both |
| "No document defines Imputed and Adjusted" | [About the data][a930], Imputation | corrected | It does; the steps are now in the lesson |
| July 2026 balance table | [EIA six-month file][bal], 744 local hours | corrected | Recomputed. MISO 100.00% (was 99.87%), TVA 22.91% (was 23.12%), means moved by up to 180 MWh |
| "Persistent offset", cause a guess | same, October 2026; [About the data][a930] | corrected | PJM averages −0.06% in October. EIA names pseudo-ties and dynamic schedules, not per BA |
| 60 US BAs, 53 with demand, 7 generation-only, code changes | [Reference tables][ref], 2026-12-27 | confirmed | |
| Wholesale portal files frozen; 200 with `text/html` | live test | confirmed | Page is now 55,956 bytes; "about 56 kB" |
| EIA-923 lag | [923 page][p923]; ZIP stamp | corrected | October 2026 data came out on 2026-12-22, ZIP stamped 12-19 |
| EIA ICE file, seven hubs, every two weeks | [EIA wholesale page][whl] | confirmed | |
| Form 714, OASIS retention, CEMS 30 days | [18 CFR 141.51][c141]; [18 CFR 37.7][c377]; [40 CFR 75.64][c7564] | confirmed | |
| SEEM, DOE-417, GADS | [SEEM rules][seem]; doe417.pnnl.gov; [NERC letter][nerc] | confirmed | Hourly SEEM price posting added |
| Access test, 15 hosts | live test 2026-12-28 12:02 UTC; [US test 2026-11-02][usg] | corrected | Rerun. "Not repeated from a US address" was out of date |
| ISO-NE cookie route, 7 of 7 reports | none | could not check | Not repeated; the text keeps its 2026-11-01 date |
| Missing GlobalSign root | live TLS test | corrected | Only older stores fail; `certifi` 2026.10.23 passes |
| `gridstatus` 0.37.0: 13 classes, 527 methods, US 11 and 462, MISO fix only on `main` | package parsed; [CHANGELOG][gsch] at `fc02dee` | confirmed | |
| Grid Status Free: 250 requests, 500,000 rows, no dollar price | pricing page | could not check | 403 now. Labelled with its reading date |
| Grid Status "tier unclear" | [Rate Limits][gsrate] | corrected | Basic and Standard limits are public; the tier of Free is not named |
| Lag table: ERCOT, SPP, NYISO, ISO-NE, PJM | [16 TAC 25.506][tac]; [Data Guide v36][sppdg]; [NYISO MST][mst] 6.3; [Attachment D][attd]; [Data Availability][pjda] | confirmed | |
| MISO D+90 | live files | confirmed | `20260929_da_co.zip` is the newest, `20260930` is 404 |
| ISO-NE 90 to 123 days, EQR 30 to 122 and 120 to 214 | Python | confirmed | |
| PJM Bus Model 14,099 rows | [Bus Model][pjbus], 2026-09-16 | corrected | 14,098; the title row had been counted. One day 4,060,224 rows, one year 29,640 calls |
| 50,000 rows, 600 and 6 connections, 366 days | [API guide v15][pjapi]; [Data Miner page][pjdm] | confirmed | "Shorter than" is now "cannot exceed" |
| ERCOT, MISO and api.data.gov limits | [Known Limitations][erlim]; [KA-01489][miso]; api.data.gov | confirmed | |
| Row identity holds for 100.0% | [EQR 2026q2][eqrq] | corrected | Sample was not random. 99.97% in 20 random blocks |
| CEMS energy = sum of gross load | [40 CFR 75.57][c57] (b)(2), (3) | corrected | Gross load × operating time. The table was right, the formula was missing; the plain sum is 3.5% too high |
| Step 1 dates | Python; MISO, EQR and CEMS file stamps | confirmed | |
| Step 2, ERCO 2026-07-15 21:00 UTC | [EIA six-month file][bal] | confirmed | |
| Step 4, Newark June 2026, ratios, June 2025 | [EQR 2026q2][eqrq]; [CEMS][cems]; [EIA-923][e923] | confirmed | |
| "Latest EQR file is 2026q2" | PUDL bucket | corrected | 2026q3 is there since 2026-12-04 |
| Parish 0.9300, Forney 0.9728 for 2025 | same | confirmed | 15,578,680 / 16,750,702 and 9,979,672 / 10,258,686 |
| CEMS stamp test, 0.915 and 0.9857 | same; [PUDL dictionary][pdict] | corrected | 0.931 and 0.9996 with load × time. PUDL defines the stamp as the start |
| EQR time zone test, 0.9997 and 0.617 | same | confirmed | |
| ERCOT report names not verified | [ERCOT spec][erspec] | corrected | All names are in the spec |
| PJM, SPP and Grid Status terms, membership fees | [PJM terms][pjt]; [M33][m33] rev. 21; [SPP terms][sppt]; [Grid Status terms][gstos] | confirmed | |
| CAISO and NYISO data terms | none | could not check | Sites do not open here; the text says so |
| 13,018 against 11,681 nodes | [CHANGELOG][gsch] | confirmed | |
| Quiz, five questions | Python | confirmed | |


## `surum-saat-tuzaklari`

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Ex-ante "before dispatch", ex-post "afterwards" | [BPM-002][b2] §5.1; [Protocols 121][sppp] §3.1.1 | corrected | Dispatch run and separate pricing run on the same inputs |
| MISO day-ahead ex-ante and ex-post, 2026-11-01 | [MISO files][miso] | confirmed | 39,963 of 63,072 (63.4%), mean \$0.071, max \$2.53 |
| PJM RT SCED, LPC, IT SCED two hours | [M11][m11] §2.5 | confirmed | |
| NYISO RTC horizon 2.5 hours | [MST][mst] §2.18, PDF p. 57 | corrected | Ten points over 2 h 15 min. §4.4.1.1 of the same tariff says two and a half hours |
| NYISO RTC "advisory after the binding interval" | [MST][mst] §4.4.1.1, §17.1 | corrected | RTC prices are advisory; they settle only at proxy generator buses in some intervals |
| SPP price and MW from two solutions | [Protocols 121][sppp] §3.1.1 | confirmed | |
| CAISO run codes, `version` 12, 3 and 1 | gridstatus `caiso_constants.py` at [e464ba1][gse] | confirmed | client code, not CAISO |
| CAISO advisory intervals 4-7 and 9-13 | [BPA, EIM 101][bpa18] | confirmed | secondary, 2018 |
| CAISO: does HASP settle | [Tariff §34][s34] 34.2.1, 34.2.2, 34.4, pp. 8-12; [§11][s11] 11.5, p. 32 | corrected | No settlement price. An hourly intertie block keeps its quantity and gets the FMM price. Read in a cloud session |
| CAISO: is a corrected price overwritten in the price reports | none | could not check | Labelled in the text |
| SPP "corrected prices are flagged" | [Protocols 121][sppp] §7.2, §7.2.1.2-7.2.1.3 | corrected | Errors are flagged by SPP; recalculated prices are delivered like ordinary ones |
| `REPORT_GENERATED` without a time zone | gridstatus [main][gsm], v.Next | corrected | UTC; the client had read Pacific time |
| PJM recalculation rule, four LPC intervals, Price-Bounding Violation | [M11][m11] §2.10, §2.11 | confirmed | text unchanged from Rev. 137 |
| MISO preliminary until verified, random review | [BPM-002][b2] §9.1.2-9.1.3 | confirmed | now r27 |
| ISO-NE prelim against final, ten days | [ISO-NE files][isof] | confirmed | 286,059 location-hours, 2 changed, max \$0.11 |
| Time basis per market, `02X`, `d` suffix, EST header | live files; [SPP Data Guide][sppdg]; client code | confirmed | |
| MISO "deadlines in EPT" | [BPM-002][b2] §9.1.7 | corrected | Price posting deadlines are EST |
| `DSTFlag` renamed everywhere | [ERCOT spec][erspec]; [EWS revisions][ews]; [changelog][gsc] | corrected | Only in the bus price correction report and `SOGLMPsPC`. The name is now given per report: `np6-788-cd` has `repeatHourFlag` |
| SPP column `GMTInterval` | [SPP Data Guide][sppdg], change list; client code | corrected | `GMTIntervalEnd` in the price files; `GMTInterval` only in the short-term forecast files |
| Other 2026 client bugs (MISO, NYISO, PJM, SPP, CAISO, RUC) | [changelog][gsc] at e464ba1 | confirmed | Which fixes are unreleased is now stated |
| PJM model dates | [LMP model page][pjlm] | corrected | 2026-12-16 added |
| MISO model dates, CPNode on the first of a month | [BPM-010][b10] §4.2, §5.1 | confirmed | |
| 13,018 against 11,681 nodes | [changelog][gsc] | confirmed | |
| ERCOT Display Durations | [NP6-788-CD][p788], [NP6-905-CD][p905], [NP4-190-CD][p190], read in a cloud session | confirmed | 5, 7 and 31 days. The 1,462 days of the disclosure date from 2026-10-22 and are dated in the text |
| PJM archive 186 and 731 days | [API guide][pjapi] §V | confirmed | |
| NYISO "only the last 7 days are plain CSV" | [MIS index P-2A][p2a], read in a cloud session | corrected | Ten daily files, 12-19 to 12-28. Seven is the client's own switch |
| NYISO's MIS stopped the load forecast and behind-the-meter files | [P-7][p7], [P-70A][p70a], [P-70C][p70c], read in a cloud session | corrected | Removed. All three were updated on 12-27 or 12-28; the claim came from the client's changelog |
| ISO-NE 200 or 404 for a missing file | live test | corrected | Depends on the address, not on the file type |
| ERCOT API empty for three products | [api-specs issue 146][er146] | confirmed | |
| Formulas 1 to 5, row counts, DST dates 2027 | arithmetic in Python | confirmed | |
| Interval weights 5 and 7.5 | [BPM-002][b2] §9.1.5.1 | corrected | 10 minutes added for an edge interval or two in a row |
| MISO statements, limits | [BPM-005][b5] §2, §2.20.5, §5.1.1 | confirmed | |
| SPP, PJM, NYISO, ISO-NE statement rows | [Protocols 121][sppp] §4.5.11; [M29][m29] §1.1; [M28][m28] §3.9, §12.1; [MST][mst] §7.2, §7.4.1; [MR1][mr1] III.3.6; [Billing Policy][isob] §2 | confirmed | |
| CAISO statements, "sources disagree" | [Tariff §11][s11] 11.29.7, pp. 169-173, read in a cloud session; [BPA v5][bpa5] H.4 for dispute days | corrected | T+9B, T+70B, T+11M, T+21M, T+24M. The 36-month list covers trading days of 2018 to 2020. BPA's dispute days are each 22 business days later |
| ERCOT settlement calendar was a gap | [Protocols §9][np9] 9.2.4, 9.5.4, 9.5.5, 9.5.8, read in a cloud session | corrected | Row filled: 2nd business day; days 5, 55 and 180 |
| ERCOT price finality was a gap | [Protocols §4][np4] 4.5.2(5)-(6), pp. 4-92 and 4-93; [§6][np6] 6.3(5), (7), read in a cloud session | corrected | 10:00 and 16:00 on the 2nd business day, then only the Board, with notice within 30 days |
| Freeze rules MISO, NYISO, ISO-NE | [BPM-002][b2] §9.1.7; [MST][mst] Att. E §20.3; [MR1][mr1] III.2.9A, III.2.9B | confirmed | |
| SPP freeze rule, Protocols 119 | [Protocols 121][sppp] §7.2.1.1 | confirmed | reference updated |
| PJM "no time rule" | [OA Schedule 1][pjoa] §1.10.8(e) | corrected | 2nd business day, 5th business day, 10th calendar day |
| CAISO correction windows, 10 days for EDAM | [Tariff §35][s35] 35.2, 35.3; [§33][s33] 33.35; [§29][s29] 29.35, read in a cloud session | corrected | The press report was wrong: 180 days holds only for day-ahead prices. Real time has 90 days, after EIM entry |
| MISO publishes early, final "twice on D+4" | file stamps, 2026-12-28 | corrected | D+4 twice, D+3 twice, D+2 once |
| Step 1: two short days, cause unknown | [ISO-NE files][isof] | corrected | The preliminary files lack HE17 and HE18 (10-20) and HE14 (10-15) |
| Steps 2 to 6, all amounts | live prices, arithmetic | confirmed | |
| MISO weekend rule "not read" | [BPM-005][b5] §3.1.1 | corrected | Calendar days; invoice on the following Tuesday |
| Step 7 and the 14-day advice | rules above; dates in Python with federal holidays | corrected | PJM and ERCOT dates added. CAISO's exception is for day-ahead and ends on 11-16, not 11-13. Ten business days take up to 18 calendar days, so 14 do not cover it |
| Spring label "not reconciled" | [ISO-NE 2026-03-08][isos]; [SPP Data Guide][sppdg] | corrected | `03` is missing in ISO-NE, HE02 in SPP file names |
| Five quiz answers | arithmetic in Python | confirmed | HE19, 276, −106.00, 3,940, 37.50 |

Status: draft to verified. The CAISO tariff and ERCOT Protocols rows rest on a cloud session's reading of 2026-12-28, because these sites do not open here. The dates that follow from them were recomputed.

## `pjm-miso-veri`

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| 112 documented feeds | [API guide v15][pjapi]; [release notes][pjrn] 26.12, 26.12.1 | corrected | The guide documents 112; six more came in December 2026 |
| Key header, 50,000 rows, `startRow`, `row_is_current`, `version_nbr`, strict HTTP since 2025-11-01 | [API guide v15][pjapi] | confirmed | |
| 600 and 6 calls a minute, internal use, non-member key by mail | [Data Miner page][pjdm]; [PJM terms][pjt] §§1-3 | confirmed | |
| "Nobody else can compute congestion and uplift" | none found | corrected | Replaced by what the monitor's reports hold |
| MISO: 38 Public API endpoints, JSON only since 2025-12-12, once a minute | [Public API index][mpub]; [RT data APIs page][mrt] | confirmed | Old broker answers `no data` |
| 235 report names | catalog query of 2026-11-01 | could not check | Dated in the lesson; the catalog was not queried again |
| Data Exchange quotas, refresh times, 403 and 429 rules, finalization in 3 to 5 days | [KA-01489][miso] | confirmed | |
| Access table | live test 2026-12-28; [US test 2026-11-02][usg] | corrected | PJM API 403 here and 401 from a US network; Data Viewer timed out |
| Data Viewer: 4 to 72 hours, IT SCED, no billing use | reading of 2026-11-01 | could not check | The host did not answer |
| Day-ahead gates and results, ex-post window 13:30-16:30 EPT | [M11][m11] §2.3.1; [BPM-002][b2] | confirmed | Rev. 138 and r27; "by" 13:30 |
| MISO final file "D+4 in two samples" | `Last-Modified` of five files, 12/18 to 12/22 | corrected | D+2 to D+4 |
| PJM transmission constraint rule: four LPC intervals | [M11][m11] §2.10 | corrected | It is the delay of the log entry, not the number of intervals affected |
| PJM price correction has no deadline in the lesson | [OA Schedule 1][pjoa] §1.10.8(e), PDF pp. 303-304 | corrected | 10th calendar day, 17:00, added |
| PJM monthly files on the 4th business day | [release notes][pjrn] 18.05 | confirmed | Kept as "last confirmed 2018" |
| 14,099 buses | [Bus Model of 2026-09-16][pjbus] | corrected | 14,098 rows with a pnode number |
| 2,628 CPNodes and their types | [ex-post file 2026-11-01][mdf]; file of 2026-12-28 | corrected | True for November; 2,660 after the December 1 model |
| PJM model dates | [LMP model page][pjlm] | corrected | 2026-12-16 added |
| Masked PJM offers after four months, no coordinates | [Data Availability][pjda] | confirmed | |
| PJM aggregation rule and fuel mix rule | [M33][m33] §6.1 | confirmed | Rev. 21 |
| MISO offers and bids at D+90 | HEAD on `_da_co.zip`, `_rt_co.zip`, `_bids_cb.zip` | confirmed | 09/29 open, 09/30 404 on 2026-12-28 |
| MISO unit code is stable (`A3153`) | [Readers Guide 3.4][mrg] §4.5; files of 09/28 and 09/29 | corrected | New evidence: 1,515 of 1,515 codes in both files |
| FTR results by participant name | PJM annual 2026/27 round 1; MISO November 2026 | confirmed | 117,990 rows, 244 names; 121,159 rows, 147 names, November period only |
| Uplift by named resource in both markets | [release notes][pjrn] (Order 844 feeds); `20261201_Total_Uplift_by_Resource.xlsx` | confirmed | The December file covers September |
| ZRC offers one month after the auction | BPM-011 r35, p. 126 | confirmed | |
| Interval label is the end in the MISO API | `Previous` against `20261227_rt_lmp_prelim.csv` | confirmed | HE1, HE13, HE18 within 0.005 at 2,660 nodes; the other reading misses by up to \$15.87 |
| Missing-interval weights in MISO | [BPM-002][b2] §9.1.5.1 | confirmed | Same text in r27 |
| "No missing-interval rule for PJM" | [M11][m11] §2.10 | corrected | PJM recalculates from other data or a neighboring interval |
| MISO does not publish the energy component | file; client code `miso_api.py` | corrected | Not in files or open JSON; the keyed API has a `mec` field |
| Feeds without an energy column | [API guide v15][pjapi] field lists | corrected | `five_min_itsced_lmps` added |
| Archive: 731 and 186 days, filters | [Historic Data Guide][pjhist] §§III-IV | corrected | Five-minute feed takes no type filter; range up to 366 days |
| Steps 1, 2, 3, 5 | arithmetic in Python; [ex-post file][mdf] | confirmed | MEC equal at all 2,628 nodes in all 24 hours |
| Step 4 | arithmetic in Python | corrected | 4,060,224 rows a day, 82 calls; 2,470 calls a year; type filter sentence replaced |
| Step 6 | arithmetic in Python; live HEAD | confirmed | Repeated with 09/29 and 09/30 |
| Quiz 1 | arithmetic in Python | corrected | 2,368,464 rows; the answer stays 48 calls, 8.00 minutes |
| Quiz 2 to 5 | arithmetic in Python; rules above | confirmed | |
| GlobalSign certificate and `startRow` notes | [CHANGELOG][gsch]; [client on main][gsm3] | confirmed | Fix is on main, not in 0.37.0 |
| MISO terms: no republishing | [MISO legal page][mleg] | confirmed | |
| Upcoming changes | [release notes][pjrn] | corrected | Dated 2026-12-28; 26.12.1 added |

Status: draft to verified. Calls that need a key were checked against the API guide and the client's code, never run.

[a930]: https://www.eia.gov/electricity/930-content/about.html
[attd]: https://www.iso-ne.com/static-assets/documents/regulatory/tariff/attach_d/attachment_d.pdf
[b10]: https://cdn.misoenergy.org/BPM-010%20Network%20and%20Commerical%20Models49557.zip
[b2]: https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip
[b5]: https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip
[bal]: https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv
[bpa18]: https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf
[bpa5]: https://www.bpa.gov/-/media/Aep/transmission/business-practices/tbp/eim-bp.pdf
[c141]: https://www.law.cornell.edu/cfr/text/18/141.51
[c35]: https://www.law.cornell.edu/cfr/text/18/35.28
[c377]: https://www.law.cornell.edu/cfr/text/18/37.7
[c57]: https://www.law.cornell.edu/cfr/text/40/75.57
[c7564]: https://www.law.cornell.edu/cfr/text/40/75.64
[cems]: https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_epacems__hourly_emissions.parquet
[e923]: https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_eia923__monthly_generation_fuel.parquet
[eqr]: https://www.law.cornell.edu/cfr/text/18/35.10b
[eqrq]: https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/ferceqr/core_ferceqr__transactions/2026q2.parquet
[er146]: https://github.com/ercot/api-specs/issues/146
[erlim]: https://developer.ercot.com/applications/pubapi/known-limits/
[erspec]: https://github.com/ercot/api-specs/blob/main/pubapi/pubapi-apim-api.json
[ews]: https://developer.ercot.com/applications/ews/Document%20Revisions/
[f930]: https://www.eia.gov/survey/form/eia_930/instructions.pdf
[fpa220]: https://www.law.cornell.edu/uscode/text/16/824t
[frtc]: https://www.govinfo.gov/content/pkg/FR-2026-12-04/pdf/2026-24648.pdf
[gsc]: https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md
[gsch]: https://github.com/gridstatus/gridstatus/blob/fc02dee6f6d1ea5b3caa5ad3530610c225077513/CHANGELOG.md
[gse]: https://github.com/gridstatus/gridstatus/tree/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus
[gsm]: https://github.com/gridstatus/gridstatus/blob/fc02dee6f6d1ea5b3caa5ad3530610c225077513/CHANGELOG.md
[gsm3]: https://github.com/gridstatus/gridstatus/tree/fc02dee6f6d1ea5b3caa5ad3530610c225077513/gridstatus
[gsrate]: https://docs.gridstatus.io/grid-status-api/rate-limits.md
[gstos]: https://www.gridstatus.io/legal/terms_of_use.pdf
[isob]: https://www.iso-ne.com/static-assets/documents/2017/09/sect_i_ex_id.pdf
[isof]: https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261101.csv
[isos]: https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20260308.csv
[lbmp]: https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6
[m11]: https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf
[m28]: https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf
[m29]: https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf
[m33]: https://www.pjm.com/-/media/DotCom/documents/manuals/m33.pdf
[mdf]: https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv
[miso]: https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us
[mleg]: https://www.misoenergy.org/meet-miso/legal-and-privacy/
[mpub]: https://public-api.misoenergy.org/
[mr1]: https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf
[mrg]: https://docs.misoenergy.org/marketreports/Day-Ahead%20Cleared%20Offers_Day-Ahead%20Cleared%20Offers%20Readers%20Guide.pdf
[mrp]: https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/
[mrt]: https://www.misoenergy.org/markets-and-operations/rtdataapis/
[mst]: https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf
[nerc]: https://www.nerc.com/globalassets/programs/rapa/gads/feb.-5-2026-response-to-spp-mmu-appeal-under-section-1503-rop.pdf
[nga23]: https://www.law.cornell.edu/uscode/text/15/717t-2
[np4]: https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx
[np6]: https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx
[np9]: https://www.ercot.com/files/docs/2023/06/01/09-120126_Nodal.docx
[o2001]: https://www.govinfo.gov/content/pkg/FR-2002-05-08/html/02-10806.htm
[o719]: https://www.govinfo.gov/content/pkg/FR-2008-10-28/html/E8-25246.htm
[o917]: https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm
[p190]: https://www.ercot.com/mp/data-products/data-product-details?id=NP4-190-CD
[p2a]: https://mis.nyiso.com/public/P-2Alist.htm
[p7]: https://mis.nyiso.com/public/P-7list.htm
[p70a]: https://mis.nyiso.com/public/P-70Alist.htm
[p70c]: https://mis.nyiso.com/public/P-70Clist.htm
[p788]: https://www.ercot.com/mp/data-products/data-product-details?id=NP6-788-CD
[p905]: https://www.ercot.com/mp/data-products/data-product-details?id=NP6-905-CD
[p923]: https://www.eia.gov/electricity/data/eia923/
[pdict]: https://docs.catalyst.coop/pudl/en/nightly/data_dictionaries/pudl_db.html
[pjapi]: https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf
[pjbus]: https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-bus-model-updates/lmp-bus-model.xlsx
[pjda]: https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-availability
[pjdm]: https://www.pjm.com/markets-and-operations/etools/data-miner-2
[pjhist]: https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-historic-data-guide.pdf
[pjlm]: https://www.pjm.com/markets-and-operations/energy/lmp-model-info.aspx
[pjoa]: https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf
[pjrn]: https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx
[pjt]: https://www.pjm.com/-/media/DotCom/etools/edatafeed/data-license-agreement-edata-feed-data-miner-2.pdf
[ref]: https://www.eia.gov/electricity/930-content/EIA930_Reference_Tables.xlsx
[s11]: https://www.caiso.com/documents/section-11-california-iso-settlements-and-billing-as-of-jul-22-2026.pdf
[s29]: https://www.caiso.com/documents/section-29-energy-imbalance-market-as-of-sep-11-2026.pdf
[s33]: https://www.caiso.com/documents/section-33-extended-day-ahead-market-as-of-sep-11-2026.pdf
[s34]: https://www.caiso.com/documents/section-34-real-time-market-as-of-may-1-2026.pdf
[s35]: https://www.caiso.com/documents/section-35-market-validation-and-price-correction-as-of-may-1-2026.pdf
[seem]: https://southeastenergymarket.com/wp-content/uploads/SEEM-Market-Rules-1.pdf
[sppdg]: https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip
[sppp]: https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip
[sppt]: https://www.spp.org/terms-conditions/
[tac]: https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506
[usg]: https://github.com/Egecan33/USA_Energy_Market/blob/main/docs/usgrid.md
[whl]: https://www.eia.gov/electricity/wholesale/
