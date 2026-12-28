# Audit: six capacity lessons checked against primary documents

Audited 2026-12-28. Lessons: `performans-cezalari`, `rpm-talep-egrisi`, `rpm-muzayede`, `lole-elcc`, `nyiso-isone-kapasite`, `muzayedesiz-yeterlilik`, English and Turkish.

`performans-cezalari` was also audited earlier the same day in `lessons-2026-12-28.md`, where it stayed a draft because PJM's tariff and Manual 18 name a different Net CONE for the charge rate. That open row is settled here by the FERC order that approved the current rate. The earlier file was not changed.

## Method

Each document was downloaded from the body that issued it, or from an official body that posts it, and read from its own text. Equations and tables printed as images were read from the rendered page. Every worked example, table and quiz number was run again in Python. In `lole-elcc`, PJM's hourly files were run again as well. "Confirmed" means that the text or the rerun supports the lesson as it stood. "Corrected" means that it did not, or that the text had changed, and both languages were edited. "Could not check" means that no primary text was opened; those points are labelled in the lesson or were removed from it. Page numbers are PDF pages unless a printed page is named.

† marks a document that this audit did not open. A separate session with access to the operators' sites read it on 2026-12-28 and recorded section, page and date in its own audit, "lesson claims with an ERCOT, NYISO or CAISO source". The lessons were corrected from that record. Protocol page numbers such as 4-78 are printed pages.

## Limits

- `ercot.com`, `nyiso.com` and `caiso.com` refused our requests. Rows marked † cite documents on those sites that a separate session read, see Method. `ferc.gov` refused our requests too. `cpuc.ca.gov` did not resolve; `energy.ca.gov` and `efiling.energy.ca.gov` timed out. No text from a mirror, archive or proxy was used. FERC orders were read only where PJM or ISO-NE posts a copy.
- NYISO's ISO Procedures and Installed Capacity Manual were not read. The NYISO tariff was read on NYISO's public tariff viewer.
- No CPUC decision or filing guide was read. California's rules come from a California Energy Commission staff report, NERC's 2025 assessment, two legislative committee analyses and CAISO's comments of 2025-06-11.
- ISO-NE's `/transform/csv/` addresses returned 403.
- `nber.org`, `puc.texas.gov` and `interchange.puc.texas.gov` returned 403. No PUCT order was read.

## Result

| Lesson | Confirmed | Corrected | Could not check | Claims | Status |
|---|---:|---:|---:|---:|---|
| `performans-cezalari` | 3 | 7 | 2 | 12 | draft to verified |
| `rpm-talep-egrisi` | 10 | 5 | 1 | 16 | draft to verified |
| `rpm-muzayede` | 13 | 9 | 2 | 24 | draft to verified |
| `lole-elcc` | 17 | 6 | 0 | 23 | draft to verified |
| `nyiso-isone-kapasite` | 11 | 11 | 3 | 25 | draft to verified |
| `muzayedesiz-yeterlilik` | 19 | 18 | 3 | 40 | stays a draft |

## Sources and revisions

| Source | Revision or page stamp |
|---|---|
| [PJM tariff, Attachment DD][oatt] | §5.10 2026-10-31 (ER26-3661-000); §6.4 2026-11-30 (ER26-3898-000); §6.5(b) and §10A 2026-11-08 (ER26-3734); §6.8 2025-03-24 (ER25-1022) |
| [PJM Manual 18][m18] | Rev. 63, effective 2026-09-24 |
| [PJM Manual 20A][m20a] | Rev. 3, effective 2026-06-24 |
| [PJM ELCC and Reserve Requirement Study][elcc] | 2026-10-30 |
| [PJM 2029/2030 auction report][b29] | 2026-12-22 |
| [190 FERC ¶ 61,088][o682] | 2025-02-14, ER25-682-000 |
| [NYISO Market Services Tariff][mst] | §5.14 2026-11-30 (ER26-3893-000); §5.10 2026-06-28 (ER26-1431-000); §5.11.5 2026-08-25 (ER26-3619-000) |
| [NYISO market monitor, 2026 Q3 report][nyq3] | 2026-11-24 |
| [ISO-NE Market Rule 1, Section 13][mr13] | III.13.7 2026-10-01 (ER26-3379-000); III.13.2 2024-08-12 (ER24-2009-000) |
| [ISO-NE CAR-SA updated proposal][carnov] | 2026-11-04; still a proposal |
| [MISO BPM-011][bpm] | r35, effective 2026-10-01 |
| [SPP tariff, Attachment AA][aa14] | §4, §5, §14 2026-04-01 (ER26-1144-000); §13 2026-04-26 (ER26-1489-000) |
| [SPP 2026 Winter Resource Adequacy Report][sppw] | 2026-12-15 |
| [16 TAC §25.508][tac508] and [§25.509][tac509] | Cornell LII text read 2026-12-28 |
| [ERCOT Nodal Protocols, Section 4][ep4] and [Section 6][ep6] † | 2026-12-01 |
| [PUCT Report, NPRR 1309][n1309] and [NPRR 1315][n1315] † | 2026-07-09 |
| [NPRR 1310 status page][i1310] † | Pending on 2026-12-28 |
| [ERCOT 2026 biennial report on ORDC and ASDC][bien] † | 2026-11-04 |
| [CAISO comments, R.23-10-011][caisora] † | 2025-06-11 |
| [NYISO Demand Curve Model, 2026-2027][nydc] † | 2026-06-22 |

## `performans-cezalari`: draft to verified

This table adds to the 2026-12-28 table in [`lessons-2026-12-28.md`](lessons-2026-12-28.md), which stays as written. Its open row, the PJM charge rate, is now settled, and so is the unread EL25-106 order. The other rows there were not repeated.

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| "Which Net CONE sets the rate is an open question" | [190 FERC ¶ 61,088][o682] (2025-02-14) pp. 34-37, 47; [ER25-682 filing][f682] PDF pp. 74-78, 186, 282 | corrected | FERC accepted one RTO-wide rate. The accepted §10A(e) text says LDA through 2025/26 and RTO from 2026/27 |
| How the rule is applied | [M18][m18] Rev. 63 §8.4A, §9.1.10; [IMM answer, ER25-2002][immans] (2025-06-09) p. 6 | confirmed | Both use RTO Net CONE. The IMM gets $2,013/MWh for 2026/27 |
| The posted §10A(e) page still says LDA | [ER26-284][f284] (2025-10-28) pp. 9-11, 273; [ER26-2319][f2319] (2026-04-27) PDF p. 62; [ER26-3734][f3734] (2026-09-08), [-001][f3734b] (2026-10-09), [acceptance][o3734] (2026-12-01) | corrected | Old wording came back in the ER26-284 "interim" record and was carried along. No cover letter proposes a rate change |
| The LDA page is a filing mistake | none | could not check | No PJM statement found. The lesson labels it as our reading and keeps the two LDA rows for comparison |
| One charge rate during Elliott | [Elliott report][ell] pp. 109-110, Table 19 | corrected | Rates were set by LDA, 215.22 to 258.34. The mean final shortfall is now labelled an estimate, 25,148 to 30,187 MW |
| "Later complaint resolutions are not in the notes" | [IMM 2025 Section 5][s5] PDF p. 65 | corrected | $1.796 billion reduced to $1.226 billion in ER23-2975 |
| FERC ordered the BR cap (known only from a presentation) | [194 FERC ¶ 61,052][o106] (2026-01-22) pp. 8, 24-25 | corrected | Order read. Stop-loss part of the complaint denied |
| BR cap in force on 2026-10-01 | [196 FERC ¶ 61,240][o3213] (2026-09-28) | corrected | The lesson inferred it from page stamps; the order is now cited |
| MISO, NYISO and ERCOT comparison | [Module E-1][e1] §69A.3.1.h, §69A.5; [NYISO MST][mst] §5.12.6.2; [ERCOT IMM 2025][ercimm] PDF p. 21 | confirmed | Section references added |
| RAAIM "could not be confirmed in the notes" | none | corrected | Remark removed; the lesson says that it does not cover California |
| ISO Express `cscr` and `performancescore` behavior | `iso-ne.com/transform/csv/` | could not check | 403 again. The lesson dates the test and says so |
| Every figure in the examples, tables and quiz | Python | confirmed | |

## `rpm-talep-egrisi`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Curve points and collar for 2025/26, 2026/27 and 2027/28, 2028/29 and 2029/30, 2030/31 onward | [OATT Attachment DD §5.10(a)(i)][oatt]; [Manual 18 §3.4][m18] | confirmed | Every multiplier, percentage and the two collar numbers |
| The tariff page this rests on | [OATT §5.10][oatt] | corrected | Pages are now stamped 2026-10-31, ER26-3661-000. The lesson named the 2026-04-29 stamp |
| Point 2 is divided by the rating twice in the text and once in the posted curve | [OATT §5.10(a)(i)][oatt]; [Manual 18 §3.4][m18]; [workbook][p29] | confirmed | Literal reading gives 391.10; posted 297.24 |
| Which LDAs get their own curve | [OATT §5.10(a)(ii)][oatt]; [parameters report p. 3][r29] | corrected | The third test (an adder is likely) and PJM's reliability discretion were missing |
| IRM, pool factor, FPR and requirement formulas | [Manual 20A §2.9 to §2.11][m20a]; [ELCC/RRS Equations 1 to 3, Table 24][elcc]; [Manual 18 §2.4.1, §2.4.2][m18] | confirmed | 203,004 / 166,521 MW, CBOT 1.5%, 20.4%, 0.7668, 0.9232 |
| CONE by area, index weights, ComEd life factors | [OATT §5.10(a)(iv)(D)][oatt]; [Manual 18 §3.3.1][m18] | confirmed | 15/10/46/29%; 1.025, 1.054, 1.088 |
| E&AS is the 67th percentile of the zones | [OATT §5.10(a)(v-1)][oatt]; [Manual 18 §3.3.2][m18]; [workbook][p29] | corrected | The rule stands. "Then averaged" was not in the 2028/29 text, so it now says one posted value per zone |
| FERC approved the CONE values, the 1.15/0.75 shape and the 67th percentile | [194 FERC ¶ 61,049][o455] | confirmed | Order now read and cited; effective 2026-01-23 |
| Steps 1 to 11, both tables, five quiz answers | [2029/30 workbook][p29]; [2028/29 workbook][p28] | confirmed | Re-run in Python |
| All 35 posted curves reproduce | Same workbooks | confirmed | 17 + 18 curves; largest error 0.0072 $/MW-day and 0.09 MW; the same six LDAs have no kink |
| 2028/29 and 2029/30 results: price, MW, value, shortfall, final year of the collar | [2028/29 report][b28]; [2029/30 report][b29] | confirmed | 554.72 without the collar is in the 2028/29 report |
| 2030/31 window opens 2027-05-12 | [Auction schedule][sch] | confirmed | |
| FERC rejected IRAS and the New Large Load carve-out | [197 FERC ¶ 61,019][o3515] | confirmed | The workbook footnote is still there |
| ComEd internal capacity 21,967 MW | [Manual 18 §2.4.2][m18]; [workbook][p29] | corrected | It is backed out of the formula, not posted. Now said |
| An older 2029/30 file had the RTO row without the FRR subtraction | [workbook change log][p29] | could not check | The old copy is not posted. Labelled as coming from our notes |
| MISO, NYISO, ISO-NE, SPP and ERCOT rows | [BPM-011 r35 Appendix G][bpm]; [MST §5.14.1.2][mst]; [NYISO monitor][nysom]; [CAR page][carp]; [SPP workbook manual][sppwb]; [ERCOT monitor][ercimm] | corrected | NYISO stamp is now 2026-11-30, ER26-3893-000. ISO-NE's filing is still "expected Q4 2026" on the project page |

## `rpm-muzayede`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| MSOC is the greater of ACR less PPMR and CPQR; default ACR is the alternative; no approval means \$0 | [OATT Attachment DD §6.4(a)][oatt] (2026-11-30, ER26-3898-000) | confirmed | |
| ACR formula and its terms | [OATT §6.8(a)][oatt] (2025-03-24, ER25-1022) | confirmed | |
| Offer cap deadlines | [OATT §6.4(b)][oatt]; [Manual 18 §5.4.4][m18] | corrected | By day 90 seller and IMM try to agree; PJM decides by day 65. The lesson had the IMM setting the cap |
| Default gross ACR table | [OATT §6.4(a)][oatt]; [2029/30 ACR workbook][acr] | corrected | Both old columns are right. The tariff has carried new values for 2030/31 since 2026-11-30: coal 160, solar 42, battery 222. Column added |
| Market Structure Test failed RTO-wide in both auctions; no cap on DR and EE | [OATT §6.3, §6.5(b)][oatt]; [2028/29 report][b28]; [2029/30 report][b29] | confirmed | |
| Must-offer widened on 2025-02-20 | [IMM 2025 Section 5][s5] | confirmed | |
| Lead time "about 30 months" for both auctions | [Auction schedule][sch] | corrected | 23 months for 2028/29, 30 for 2029/30 |
| LDA tests for a separate curve | [OATT §5.10(a)(ii)][oatt] | corrected | Third test added, as in the curve lesson |
| Clearing goal, vertical extension, price adders, make-whole | [OATT §5.12(a)][oatt]; [Manual 18 §5.7.2, §5.7.3, §5.9.1][m18] | confirmed | The LP is this lesson's reduction and is labelled so |
| Load bill: LAOPL, scaling factors, UCAP obligation, LRC, CTR credit | [Manual 18 §5.9.2, §7.2.2 to §7.5, §9.2.1][m18] | confirmed | |
| Deficiency charge, 20% or \$20 adder, AUCAP split from 2026/27 | [Manual 18 §9.1.3][m18] and its revision history | confirmed | |
| Collar and results table, four delivery years | [OATT §5.10(a)(i)][oatt]; [2028/29 report][b28]; [2029/30 report][b29] | confirmed | The order cite, 195 FERC ¶ 61,076, is confirmed by [IMM Part A][partA] |
| Tariff backstop: trigger, FERC approval, 15 years, PJMSettlement | [OATT §16.2 to §16.4][oatt] | corrected | Added: offers open within four months of the third short auction |
| RBP order: accepted, suspended to 2027-02-28, \$555 cap, \$0 offers, in service by 2032-06-01 | [196 FERC ¶ 61,245][o3380] (2026-09-29) | confirmed | |
| RBP target "about 6,800 MW" | [PJM answer, ER27-454][a454] (2026-12-22) p. 4 | corrected | In the amended filing the target is the lesser of the 2028/29 shortfall and reported Large Load growth |
| RBP window closes 03-28, results 05-10 | PJM Inside Lines, 2026-10-29 | could not check | The page failed again. The lesson dates the reading, 2026-11-01. The 03-01 start is in the answer |
| 2028/29 without the collar, IMM revenue effect, \$19.61/MWh | [2028/29 report][b28]; [IMM Part A][partA]; [IMM Q2 2026][q2] | confirmed | |
| 6,517 or 6,623 MW short in 2027/28 | [Shortfall report][sf27]; [196 FERC ¶ 61,245][o3380] | confirmed | The gap is 106.5 MW of PRD |
| An older 2029/30 workbook had no FRR subtraction | [Workbook change log][p29] | could not check | Old copy not posted. Labelled as from our notes. The source entry now gives the 2026-10-27 date |
| MISO offer, clearing and charge cells | [Module E-1][e1]; [BPM-011 r35 Appendix M][bpm] | confirmed | |
| NYISO offer limit and shortfall charge ("rule not read") | [MST §5.14.2.1, Attachment H §23.2, §23.4.5.2][mst] | corrected | Both cells filled from the tariff |
| ISO-NE \$3.84 is the Capacity Offer Price Threshold in FCA 18 | [FCM page][fcm]; [194 FERC ¶ 61,249][o925] | corrected | It was the Dynamic De-List Bid Threshold; the new name comes with CAR-PD |
| California and SPP shortfall cell ("source not read") | [SPP Attachment AA §14][aa14], [§13][aa13]; [Senate analysis, SB 1138][sb1138] p. 2 | corrected | SPP rule and CONE read. CPUC penalty amounts still not read, and the cell says so |
| Quiz 1 to 5, Examples 1 to 7 | Python; clearing solved with HiGHS | confirmed | |

## `lole-elcc`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Criterion of 0.1 days/year; LOLE, LOLH and EUE definitions; LDA criterion of 40% normalized EUE | [Manual 20A §1.2, §1.3][m20a] | confirmed | Rev. 3, 2026-06-24 |
| Portfolio EUE scaling, class rating ratio, resource-specific ratio | [Manual 20A §2.5 to §2.7][m20a] | confirmed | |
| Dispatch order of limited duration classes; intermittent hydro modeled by year-matching | [Manual 20A §2.4][m20a] | confirmed | The study lists 4-hour storage twice; the manual lists it last |
| 41,600 scenarios; solved and forecast peaks; Tables 24, 25 and 26 | [ELCC/RRS][elcc] | confirmed | |
| All metrics from the loss-of-load file: 15,684 hours, 4,153 days, 8.63% of years, median 3,818 MW, 24.4% in 1993/94 | [2029/30 loss-of-load file][lolh], own rerun | confirmed | Every number reproduced |
| Class ratings for three auctions, 21 classes | [ELCC/RRS Tables 3 and 25][elcc] | confirmed | No mismatch after rounding |
| First-principles ratings: gap 1.8 points, correlation 0.996 | PJM hourly class series, own rerun | confirmed | |
| Reason Gas CT fell from 67% to 59% | [ELCC/RRS Table 33][elcc] | corrected | PJM names a change in class membership as well as winter risk. The lesson and quiz 5 gave winter alone |
| Direct effect of 100 MW, 38.50 MWh, and an inference for the rest | [ELCC/RRS Tables 34 and 36][elcc] | corrected | 37.37 MWh at the solved peak, 82.5%. PJM does explain the rest: 17.49% falls in other hours |
| AUCAP formula, performance adjustment, DR exception | [ELCC/RRS Table 23, footnote 6][elcc] | confirmed | |
| Six-unit system, quiz answers, revenue examples | own rerun | confirmed | |
| Mini study and the full-scale run | PJM hourly files, own rerun | confirmed | Labelled as a teaching model |
| Clearing price, cap, ICAP cap, Reference Resource factor, Net CONE 344.46 | [2029/30 report][b29]; [2029/30 parameters][p29] | confirmed | |
| No collar from 2030/31 | [OATT Attachment DD §5.10(a)(i)][oatt] | corrected | Rule is right; the page stamp is now 2026-10-31, ER26-3661 |
| Pool factor 78.34% to 68.43% in 2036/37 | [ELCC/RRS][elcc] | confirmed | |
| Market monitor's criticism of ELCC | [IMM 2025 Section 5][s5] | confirmed | |
| MISO seasonal criterion, 20/80 weights, 65 hours | [BPM-011 r35][bpm] Appendix Y; [LOLE study][lole] | confirmed | |
| "Real summer ratio of 0.99" in the SAC example | [BPM-011 r35][bpm] | corrected | No published ratio found. Now labelled as made up |
| MISO marginal accreditation (DLOL) planned for 2028/29 | [2025 MISO market monitor report][misosom] | confirmed | Market monitor's words; the FERC order was not opened |
| ISO-NE seasonal split, rMRI, transition weights | [CAR-SA update, 2026-09-08][cs3]; [updated proposal, 2026-11-04][carnov], slide 8 | corrected | The transition now takes three years, not two. Still a proposal on 2026-12-28 |
| NYISO IRM 24.4% and non-firm factors 55%, 59%, 95% | [NYISO 2025 market monitor report][nysom] | confirmed | |
| ERCOT standard: 0.1 events, 12 hours, 1.00% tolerance; \$5,000 cap | [16 TAC §25.508][tac508]; [ERCOT 2025 report][ercimm] | confirmed | |
| SPP row | [Attachment AA §4][aa4], §5, §15; [winter report][sppw]; [summer report][spps] | corrected | The row cited a workbook manual. Now 0.1 days/year, base PRM and ACAP PRM for both seasons |

## `nyiso-isone-kapasite`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Requirement, spot auction, all LSEs take part, nested zones | [MST §5.10.1, §5.11.5, §5.14.1.1][mst]; [NYISO 2025 report App. VI][nysom] | confirmed | |
| Curve points for 2025/26 and Winter 2026/27, cap at 1.5 times peaker cost, UCAP translation | [MST §5.14.1.2, §5.14.1.2.1][mst] | confirmed | Page stamp now 2026-11-30, ER26-3893 |
| Reference point formula | [NYISO 2025 report App. VI][nysom]; [MST §5.14.1.2.2, §5.14.1.2.2.3][mst] | corrected | Algebra is right, but the tariff points also carry a seasonal split between 35% and 65%. Said so, and added the tariff's real cost and revenue inputs |
| Summer 2026 curve points missing | [Demand Curve Model, 2026-06-22][nydc] †; [auction deck, 2026-04-08][nysum], pp. 2-3 †; [2026 Q3 report][nyq3], p. 20 | corrected | Table added with two cautions: the model carries CHPE adjustments and is a June version for a filing; parameters without CHPE applied from May, and that file was not found. The monitor dates the change to July. Winter values match the tariff |
| ISO Procedures arithmetic; peaker derating factor; level of excess | nyiso.com | could not check | Not read. Labelled in the lesson; examples use made-up values |
| Winter requirement from 2027/28 | [MST §5.10.2][mst] (2026-06-28, ER26-1431) | corrected | The lesson called it a target. It is in the tariff |
| IRM 24.5% and LCRs for 2026/27 | [NYSRC table][nysrc] | confirmed | |
| When each NYC LCR applies | [2026 Q2 report][nyq2], p. 79; [2026 Q3 report][nyq3], p. 89 | corrected | 82.6% in May and June, 86.4% since July |
| Storage factors 65% and 79%; battery against CT, 1%, 43%, 30% | [NYISO 2025 report][nysom] | confirmed | |
| Non-firm factors 55%, 59%, 95% for 2026/27 | [NYISO 2025 report][nysom]; [2026 Q3 report][nyq3], p. 20 | corrected | Only since July 2026. About 85% to 99% in May and June |
| 2025/26 spot averages and margins | [NYISO 2025 report Table 9][nysom] | confirmed | |
| 2026 spot prices | [Q1][nyq1], [Q2][nyq2], [Q3][nyq3] reports | corrected | Trade press figures replaced by the market monitor's averages |
| Summer 2026 peak forecast 31,578 MW | T&D World, secondary | could not check | Fits the monitor's year-on-year change (+109 MW, requirement +168 MW). Labelled as secondary |
| CAR-PD design and dates | [194 FERC ¶ 61,249][o925] | confirmed | |
| Lead time "three years and four months", FCA 18 "February 2024" | [194 FERC ¶ 61,249][o925]; [fact sheet][carfs] | corrected | Now "more than three years" and "2024" |
| FCM curve as MRI times a scaling factor | [MR1 III.13.2.2.1, III.13.2.2.4][mr13] | corrected | The lesson said this section was unread. Read; the cap, the 110% cut-off and the Starting Price rule were added |
| Base payment, zonal costs, ZCO and load charge | [MR1 III.13.7.1.1, III.13.7.5.1.1.1, III.13.7.5.2][mr13] | confirmed | |
| FCA 18 parameters and price history | [FCM page][fcm]; [Key Stats][ks] | confirmed | |
| Performance rate and monthly stop-loss | [MR1 III.13.7.2.5, III.13.7.3.1][mr13]; [196 FERC ¶ 61,172][o3047] | confirmed | |
| Seasonal Payment Rate equations | [ISO-NE memo, 2026-05-08][spr], eq. 1 to 4 | confirmed | Still a proposal |
| Transition 2/3, 1/3, full in 2030/31 | [ISO-NE presentation, 2026-11-04][carnov], slides 4 and 8 | corrected | Now 3/4, 1/2, 1/4 and full MRIC in 2031/32. Table recomputed. Paywalled article removed |
| Status of CAR-SA | [Project page][carp]; [fact sheet, 2026-12-15][carfs] | corrected | Pending FERC approval. No vote result or docket found on 2026-12-28 |
| ISO-NE reference technology "not in the notes" | [ISO-NE presentation, 2026-11-04][carnov], slide 7 | corrected | Dual-fuel combustion turbine |
| ISO Express CSV addresses | www.iso-ne.com/transform | could not check | 403 on 2026-12-28. Labelled with the 2026-11-01 test date |
| All examples and quiz answers | own rerun | confirmed | |

## `muzayedesiz-yeterlilik`: stays a draft

It stays a draft for one reason: how storage counts in California's Slice of Day test. The rule sits in the CPUC's filing guide, which was not read, and no state agency or CAISO text states it. All corrections below are in the lesson. ERCOT and CAISO rows marked † were read by a separate session, see Method.

**California, item by item.** No CPUC decision was read. This table shows what else carries each item.

| Item in the lesson | Text that covers it | Enough |
|---|---|---|
| System, Local, Flexible; October and monthly showings; deliverability | [AB 2369 analysis][ab2369], pp. 3-4 | yes |
| First line of section 4 without storage: hourly load plus PRM, every hour of the month's most stressed day, from 2025 | [AB 2369 analysis][ab2369], p. 3; [SB 1138 analysis][sb1138a], p. 3; [CEC staff report][cec], pp. 33-34 | yes |
| PRM 17% for 2025, 18% for 2026 and 2027 | [CEC staff report][cec], p. 34; [NERC][ltra], pp. 148-149; [CAISO comments][caisora], p. 6 † | yes |
| "Effective PRM", 1,260 to 2,300 MW | [CEC staff report][cec], p. 34; [CAISO comments][caisora], p. 6 † | yes |
| Hourly trading rejected; proposed decision of 2026-06-01 | [SB 1138 analysis][sb1138a], pp. 3-4 | yes, labelled as a proposed decision |
| Contract prices | [CEC staff report][cec], Table 2 | yes |
| Worst day defined by the highest coincident peak hour | [Analysis Group][agsod], slide 3 only | no; the lesson uses the Assembly's "most stressed day" and names the deck for the definition |
| 90% share of peak load | [Analysis Group][agsod], slide 2 only | no; attributed to the deck |
| **Storage terms in line 1 and all of line 2 of section 4** | [Analysis Group][agsod], slide 5 only. The [AB 2369 analysis][ab2369], pp. 6-7, says charging requirements exist but not what they are | **no; this keeps the draft** |
| **Example 4, steps 3 to 6 (the battery)** | same | **no; this keeps the draft** |
| Example 4, steps 1 and 2; quiz 4 | the hourly rule above; quiz 4 is arithmetic that sets the charging rule aside | yes |
| Penalty amounts | none | not stated in the lesson |

A draft primer of UC Berkeley's Goldman School (June 2025, PDF p. 10) says the same about charging and losses. It is a university paper that cites the CPUC guide, not a state agency text, so it does not settle the point and the lesson does not cite it.

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Peaking Operating Cost, PNM formula, threshold, caps | [16 TAC §25.509(b)][tac509] | confirmed | |
| "The cap drops only when PNM passes the threshold" | [16 TAC §25.509(c)][tac509]; [Protocols 4.4.11(1)(a)(i)][ep4], pp. 4-76 to 4-77 †; [notice][eppn] † | corrected | Emergency Pricing Program added with its trigger, effect and end. In force since 2025-12-05 |
| "Today's cap is \$5,000" for all offers | [Protocols 4.4.11][ep4], p. 4-78 † | corrected | \$5,000 day-ahead, \$2,000 real-time. The \$5,000 stays the VOLL that caps the system price ([6.5.7.3(14)(d)][ep6] †), so the PNM numbers stand |
| After the threshold, LCAP "for the rest of the year" | [Protocols 4.4.11.1(3)][ep4], p. 4-79 † | corrected | From the second day after the crossing to year-end. Formula, example 1 step 5 and term table changed |
| Price series and gas index behind PNM "not named" | [Protocols 4.4.11.1(1)(b)][ep4], p. 4-78 † | corrected | Hub Average 345 kV and the Katy fuel index price |
| Threshold CONE \$105 and \$315,000/MW, planning CONE \$140, one crossing on 2021-02-16, PNM of about \$79/kW in 2025 | [Monitor's 2025 report][ercimm], pp. 119, 124-125; [Protocols 4.4.11][ep4], p. 4-78 † | confirmed | Section number corrected from V.E to VII.E |
| CT net revenue \$59 to \$177/kW-yr | [Monitor's 2025 report][ercimm], p. 119 | confirmed | Now named by zone |
| Reliability standard, three parts | [16 TAC §25.508(b)][tac508] | confirmed | Same tolerance for magnitude added |
| Monitor's quotes, VOLL of \$35,000 to \$40,000 | [Monitor's 2025 report][ercimm], pp. 20-21, 120, 128 | confirmed | |
| AORDC "defined up to 10,000 MW" | [Protocols 4.4.12(6)][ep4], pp. 4-80 to 4-81 † | corrected | Runs until \$0.01/MWh: 10,702 MW at a VOLL of \$5,000, 10,749 MW at \$2,000 |
| ORDC example uses X = 2,000 MW | [2026 biennial report][bien], p. 54 † | corrected | Kept as an illustration; the lesson now says ERCOT used 3,000 MW from 2022 |
| FFSS, ERS, RDPA, batteries, 57 ORDC hours | [Monitor's 2025 report][ercimm], pp. 20, 30, 44-45, 113 | confirmed | ORDC share is "less than" \$0.02 |
| NPRR 1309 approved 2026-07-09, not implemented | [PUCT Report][n1309] † | confirmed | Trade press source removed. Applies on system implementation, 20 to 30 months; two-hour start, four-hour hold added |
| NPRR 1310 "later status not confirmed" | [Status page][i1310] † | corrected | Pending on 2026-12-28: tabled 2025-12-10, last document 2026-03-06, no vote, no final text |
| NPRR 1315 "proposal" | [PUCT Report][n1315] †; [Protocols 6.5.1.1(4) and (5)][ep6] †; [Monitor's 2025 report][ercimm], p. 110 | corrected | Approved 2026-07-09, in force since 2026-07-10. Also covers system-wide shortages for the current or next season |
| 2026 reliability assessment dates | [Monitor's 2025 report][ercimm], p. 127 | confirmed | As a schedule; no result found |
| ERCOT High Risk from 2029 | [NERC 2025 assessment][ltra] | confirmed | |
| Battery revenue per Modo Energy | [Publisher's transcript][lat] | confirmed | Secondary source, named as such. Time marks removed |
| Joskow and Tirole, Proposition 3 | [CSEM WP 129 §3.1][csem], pp. 20-26 | confirmed | Berkeley copy cited, because nber.org answers 403 |
| "The PUCT chose the PCM in January 2023" | none opened | corrected | Row removed; the 2023 statute is cited instead |
| 14 conditions, subsections (b) and (d) | [HB 1500, PURA §39.1594][hb1500] | confirmed | |
| PCM shelved, 780 MW against 10,000 MW, \$5.7 billion | Texas Tribune on KSAT; Electricity Today | confirmed | Press sources, labelled |
| ORDC form | [ERCOT and Hogan, 2013][hogan], pp. 10-11, 17-19 | confirmed | |
| ORDC numbers in example 2 | own rerun | corrected | The formula says 0.707, the numbers used the square root of 0.5. Now \$393.38 and \$453.38 |
| System, Local, Flexible; October showing | [AB 2369 analysis][ab2369], pp. 3-4 | corrected | Local and flexible shares are for every month, not only May to September |
| AB 2369 veto | [Veto message, 2026-09-27][veto] | corrected | The bill sent to the governor concerned planning and procurement |
| Slice of Day from 2025, every hour of one day a month, PRM 17% then 18% | [CEC staff report][cec], pp. 33-34, 45; [SB 1138 analysis][sb1138a], pp. 2-4; [NERC][ltra], pp. 148-149 | confirmed | Was "search summary only" |
| Storage must be charged from other capacity, losses included | [Analysis Group][agsod], slide 5 | could not check | Only a consultant's summary of the CPUC guide. Labelled, and the reason for the draft status |
| CAISO's view that 18% falls short | [CAISO comments, 2025-06-11][caisora], p. 6 † | confirmed | Back in the lesson as CAISO's position in the proceeding: at least 21% in summer, 20% off-peak |
| D.26-07-008 | cpuc.ca.gov | could not check | Removed. The 2026-06-01 proposed decision is cited from the Assembly analysis |
| CPUC penalty amounts | cpuc.ca.gov | could not check | Not stated in the lesson |
| Net Peak Demand and requirement | [SPP Attachment AA §5][aa5]; [workbook manual v11][sppwb] | corrected | The requirement uses the accredited PRM, 7.06% and 15.28%, not the base 16% and 36%. Example 5 and quiz 5 rebuilt |
| Deficiency payment | [SPP Attachment AA §14.2][aa14] | corrected | Was "not read". Now CONE times 125%, 150% or 200%, larger of two seasons, plus the curve for 2026 to 2028/29 |
| SPP CONE \$85.61 | [SPP Attachment AA §13][aa13] | corrected | \$139.85/kW-yr |
| Accredited PRM arithmetic for winter | [SPP sheet, 2026-03-31][sppacap] | confirmed | Added: (68,747 − 10,475 − 50,549) / 50,549 = 15.28% |
| Regional margins 17.1% and 28.41%, every LRE compliant | [Summer][spps] and [winter][sppw] reports | confirmed | Added |
| SPP calendar | SPP winter and summer timelines | corrected | Summer payment date, June 30, filled in |
| The up-reserve curves add up to the AORDC, with no lower limit | Protocols 4.4.12(4), (6) and (7), pp. 4-80 to 4-84, as cited in the ERCOT reserve lesson and note 12 † | corrected | Holds only above 3,000 MW |
| ERCOT report names and fields | [ERCOT API definition][ercapi]; [NP4-791-CD page][p791] † | corrected | PNM is NP4-790-CD. Four paths and their parameters added |
| All other examples and quiz answers, including the LP | own rerun with HiGHS | confirmed | 434.3158 MW and 94.1155 MW again |

[oatt]: https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf
[m18]: https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf
[m20a]: https://www.pjm.com/-/media/DotCom/documents/manuals/m20a.pdf
[o682]: https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/8045/20250214-er25-682-000.pdf
[f682]: https://www.pjm.com/pjmfiles/directory/etariff/FercDockets/8538/20241209-er25-682-000.pdf
[immans]: https://www.monitoringanalytics.com/filings/2025/IMM_Answer_to_Answer_Docket_No_ER25-2002_20250609.pdf
[f284]: https://www.pjm.com/pjmfiles/directory/etariff/FercDockets/9235/20251028-er26-284-000.pdf
[f2319]: https://www.pjm.com/pjmfiles/directory/etariff/FercDockets/9642/20260427-er26-2319-000.pdf
[f3734]: https://www.pjm.com/pjmfiles/directory/etariff/FercDockets/9858/20260908-er26-3734-000.pdf
[f3734b]: https://www.pjm.com/pjmfiles/directory/etariff/FercDockets/9920/20261009-er26-3734-001.pdf
[o3734]: https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9355/20261201-er26-3734-000.pdf
[ell]: https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2023/20230717-winter-storm-elliott-event-analysis-and-recommendation-report.pdf
[s5]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec5.pdf
[o106]: https://www.iso-ne.com/static-assets/documents/100031/el25-106-000_order_nepga_complaint_grant_in_part.pdf
[o3213]: https://www.iso-ne.com/static-assets/documents/100039/er26-3213-000.pdf
[e1]: https://docs.misoenergy.org/miso12-legalcontent/Module_E-1_-_Resource_Adequacy.pdf
[mst]: https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf
[ercimm]: https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
[p29]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx
[p28]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-planning-period-parameters-for-base-residual-auction.xlsx
[r29]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf
[elcc]: https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf
[lolh]: https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-info-for-loss-of-load-hours.xlsx
[o455]: https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/8578/20260121-er26-455-000.pdf
[b28]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf
[b29]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-bra-results-report.pdf
[sch]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx
[o3515]: https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf
[bpm]: https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip
[lole]: https://cdn.misoenergy.org/PY%202026-2027%20LOLE%20Study%20Report728909.pdf
[misosom]: https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf
[nysom]: https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf
[nyq1]: https://www.potomaceconomics.com/wp-content/uploads/2026/07/NYISO-Quarterly-Report_2026Q1_revised_7-20-2026.pdf
[nyq2]: https://www.potomaceconomics.com/wp-content/uploads/2026/09/NYISO-Quarterly-Report_2026Q2_final_9-1-2026.pdf
[nyq3]: https://www.potomaceconomics.com/wp-content/uploads/2026/12/NYISO-Quarterly-Report_2026Q3__11-24-2026-final.pdf
[nysrc]: https://www.nysrc.org/wp-content/uploads/2026/01/Historic-IRMS-and-LCRs-01-15-2026.pdf
[carp]: https://www.iso-ne.com/committees/key-projects/capacity-auction-reforms-key-project
[carnov]: https://www.iso-ne.com/static-assets/documents/100040/a03a_2026_11_4-5_car-sa_iso_updated_proposal_presentation.pdf
[carfs]: https://www.iso-ne.com/static-assets/documents/100042/car-fact-sheet-2026.pdf
[cs3]: https://www.iso-ne.com/static-assets/documents/100039/a04a_mc-rc-tc_2026_09_08-10_overview_summary_design_updates.pdf
[spr]: https://www.iso-ne.com/static-assets/documents/100035/a07g_2026_05_12-14_mc-rc_carsa_seasonal_payment_rate_calculation_memo.pdf
[mr13]: https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf
[fcm]: https://www.iso-ne.com/markets-operations/markets/forward-capacity-market
[ks]: https://www.iso-ne.com/about/key-stats/markets
[o925]: https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf
[o3047]: https://www.iso-ne.com/static-assets/documents/100038/er26-3047-000.pdf
[sppwb]: https://www.spp.org/documents/45078/resource_adequacy_workbook_instruction_manual.docx
[acr]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-default-gross-acr-values-for-mopr-and-msoc-purposes.xlsx
[partA]: https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf
[o3380]: https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf
[a454]: https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf
[q2]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf
[sf27]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2027-2028/2027-2028-bra-reserve-target-shortfall-report.pdf
[aa4]: https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/17047.pdf
[aa5]: https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/17048.pdf
[aa13]: https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/17056.pdf
[aa14]: https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/17057.pdf
[sppw]: https://www.spp.org/Documents/78603/2026%20SPP%20Winter%20Resource%20Adequacy%20Report.pdf
[spps]: https://www.spp.org/Documents/76932/2026%20SPP%20Summer%20Resource%20Adequacy%20Report.pdf
[sppacap]: https://www.spp.org/Documents/76352/ACAP%20PRM%20-%20Winter%202026_27.pdf
[sb1138]: https://seuc.senate.ca.gov/system/files/2026-04/sb-1138-analysis_0.pdf
[sb1138a]: https://autl.assembly.ca.gov/system/files/2026-06/sb-1138-padilla.pdf
[cec]: https://autl.assembly.ca.gov/system/files/2026-07/tn271113_20260630t142353_cerro-2026-draft-staff-report-1.pdf
[ltra]: https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf
[tac508]: https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-508
[tac509]: https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509
[lat]: https://www.latitudemedia.com/news/catalyst-ercot-batteries-boom-bust-or-rebound/
[csem]: https://haas.berkeley.edu/wp-content/uploads/archive/csemwp129.pdf
[hb1500]: https://capitol.texas.gov/tlodocs/88R/billtext/html/HB01500F.htm
[hogan]: https://lmpmarketdesign.com/papers/Back_Cast_of_Interim_Solution_B_Improve_Real_Time_Scarcity_Pricing_Whitepaper.pdf
[ab2369]: https://autl.assembly.ca.gov/system/files/2026-04/ab-2369-rogers.pdf
[veto]: https://www.gov.ca.gov/wp-content/uploads/2026/09/VETO-msg-AB-2369.pdf
[agsod]: https://www.pjm.com/-/media/DotCom/committees-groups/task-forces/sacmstf/2025/20251029/20251029-item-02---analysis-group-education-on-caiso-resource-adequacy-construct---presentation.pdf
[ercapi]: https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json
[ep4]: https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx
[ep6]: https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx
[eppn]: https://www.ercot.com/services/comm/mkt_notices/M-C110525-01
[n1309]: https://www.ercot.com/files/docs/2026/07/11/1309NPRR-35-PUCT-Report-070926.docx
[n1315]: https://www.ercot.com/files/docs/2026/07/13/1315NPRR-24-PUCT-Report-070926.docx
[i1310]: https://www.ercot.com/mktrules/issues/NPRR1310
[bien]: https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf
[caisora]: https://www.caiso.com/documents/jun-11-2025-opening-comments-on-the-proposed-decision-adopting-local-capacity-obligations-for-2026-2028-flexible-capacity-obligations-for-2026-and-program-refinement-resource-adequacy-program-r-23-10-011.pdf
[nydc]: https://www.nyiso.com/documents/d/guest/demand-curve-model-cy-2026-2027-final-for-filing-affidavit
[nysum]: https://www.nyiso.com/documents/20142/57614757/summer%202026%20icap%20market%20auctions%20040826%20icap.pdf/a6f59999-3f78-5dd1-2560-ad707616655e
[p791]: https://www.ercot.com/mp/data-products/data-product-details?id=NP4-791-CD
