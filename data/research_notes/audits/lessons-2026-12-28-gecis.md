# Audit: track `gecis`, five lessons checked against primary documents

Audited 2026-12-28. Lessons: `kurumlar`, `nodal-tek-fiyat`, `para-akisi`, `piyasa-haritasi`, `piyasa-takvimi`, English and Turkish.

## Method

Each document was downloaded on 2026-12-28 and read from its own text; page numbers are PDF pages unless a row says otherwise. Every worked example, table and quiz answer was run again in Python, and the two-bus example was solved again with HiGHS. "Corrected" means that the source did not support the lesson, or that the fact had changed, and both languages were edited. "Could not check" means that no primary text was opened.

The ERCOT and CAISO documents behind the day-ahead times were read on 2026-12-28 by a cloud session of the project, not from this computer. Sections and pages are as that session recorded them, and each such row says so.

## Limits

- These sites were closed on 2026-12-28 and nothing was done to get around it: `ercot.com`, `ferc.gov`, `api.pjm.com`, `puc.texas.gov`, `interchange.puc.texas.gov`, `leginfo.legislature.ca.gov`, `law.justia.com` and `fpl.com` answered 403; `caiso.com`, `oasis.caiso.com`, `mis.nyiso.com`, `cpuc.ca.gov` and `westerneim.com` did not resolve; `portal.spp.org` timed out; `floridapsc.com` failed on TLS. FERC orders were read from the Federal Register, govinfo.gov or a copy posted by an ISO.
- From here, ERCOT's Protocols and CAISO's tariff and manuals were therefore not read. The cloud session read them for the day-ahead times and for ERCOT's settlement interval. Other statements about those two markets rest on the market monitor, FERC, the Texas rules on Cornell LII, the California Energy Commission, BPA or client code, and each lesson says which.
- The PUCT order of 2026-12-17 on transmission cost allocation (Project 58000) was not read. The change from 4CP to 12CP comes from the trade press and is labelled.
- EDAM and Markets+ start dates after 2026 are plans, and most EDAM dates come from the press.
- MISO BPM-002 r27 was read from the redline file of the main document, because the clean copy in the package is still r26.
- SEEM's own reports need an account; only its public annual report was read.
- The FPL bill figure of $133.50 rests on a note of 2026-11-01, because the site answered 403 on 2026-12-28.

## Result

| Lesson | Confirmed | Corrected | Could not check | Claims | Status |
|---|---:|---:|---:|---:|---|
| `kurumlar` | 23 | 17 | 3 | 43 | draft to verified |
| `nodal-tek-fiyat` | 15 | 6 | 1 | 22 | draft to verified |
| `para-akisi` | 18 | 17 | 2 | 37 | draft to verified |
| `piyasa-haritasi` | 25 | 11 | 2 | 38 | draft to verified |
| `piyasa-takvimi` | 22 | 16 | 0 | 38 | draft to verified |
| Total | 103 | 67 | 8 | 178 | |

Every "could not check" row is labelled in its lesson as unverified, secondary or dated, and no formula, example or quiz answer rests on one.

## Sources and revisions

| Source | Revision or page stamp |
|---|---|
| [PJM Manual 11][m11]; [Manual 28][m28] | Rev. 138 and Rev. 105, both effective 2026-12-01 |
| [PJM Manual 18][m18]; [Manual 06][m06] | Rev. 63 and Rev. 35, both effective 2026-09-24 |
| [PJM Manual 19][m19]; [Manual 27][m27] | Rev. 39, 2026-06-30; Rev. 103, 2025-07-23 |
| [PJM 2029/2030 auction report][b29] | 2026-12-22 |
| [IMM Q3 2026][q31]; [IMM Q2 2026][q21] | Section 1 of each report |
| [MISO BPM-002][b27m] | r27, effective 2026-09-30 |
| [MISO MS-OP-029][ms29] | r61, effective 2026-11-11 |
| [SPP Protocols][spp121] | 121, 2026-11-03, active version |
| [SPP Settlement Guide][sg]; [SPP public data guide][sppdg] | 3.1, 2026-09-17; v36, 2026-09-17 |
| [SPP Attachment AA §1][aa1] | Effective 2026-04-08; ACAP PRM postings of 2026-10-01 (East) and 2026-12-03 (West) |
| [NYISO MST][mst] | Published 2026-12-07 |
| [ISO-NE Market Rule 1][mr1a] | Pages stamped 2026-11-01 (ER26-105-000) |
| [18 CFR 35.28][cfr]; [16 USC 824][fpa201] | Cornell LII text read 2026-12-28 |
| [Public Law 119-155][baaja] | Signed 2026-12-03; enrolled text |
| [BPA Day-Ahead Market workshop][bpaw] | 2026-10-30 |
| [ERCOT SOM 2025][esom]; [MISO SOM 2025][msom]; [NYISO SOM 2025][nsom] | Potomac Economics, 2026 editions |
| ERCOT Nodal Protocols, [Section 4][np4] and [Section 6][np6] | December 1, 2026; read by the cloud session |
| CAISO tariff, [Appendix A][appa]; [BPM for Market Instruments][bpmmi] | 2026-05-29; v96, 2026-12-07; read by the cloud session |

## `kurumlar`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| FERC regulates interstate transmission and wholesale sales; generation, local distribution and intrastate transmission stay out | [16 USC 824][fpa201] (b)(1), (c) | confirmed | |
| Exempt: government bodies, RUS borrowers, co-ops under 4,000,000 MWh | [16 USC 824][fpa201] (f) | confirmed | |
| Mergers: $10 million, 180 days, tolling | [16 USC 824b][fpa203] (a) | confirmed | |
| Line siting needs one year of state delay and a DOE corridor | [Public Law 119-155][baaja] §2101; [16 USC 824p][siting] | corrected | New law signed 2026-12-03. No corridor needed; denial and unworkable conditions also count; 230 kV; not in ERCOT |
| RTO governance and FERC | [Public Law 119-155][baaja] §2116; [EL27-27 complaint][el2727] | corrected | FERC now has jurisdiction over RTO corporate governance. The PJM states filed on 2026-12-16 |
| Section 205: 60 days, five-month suspension, burden on the filer for an increase | [16 USC 824d][fpa205] (d), (e) | confirmed | Wording of the burden narrowed to increases |
| Section 206: refund date from filing or publication to five months later, 15 months, dilatory exception, burden | [16 USC 824e][fpa206] (b) | confirmed | |
| Mobile-Sierra presumption | [Morgan Stanley][ms] | confirmed | |
| *Hughes*, *EPSA* | [14-614][hughes]; [14-840][epsa] | confirmed | EPSA test added to the text |
| D.C. Circuit on resource adequacy, 2026-09-11 | [No. 25-1159][mich] pp. 9, 16-19, 39-40 | confirmed | |
| Campbell order: vacated, later orders keep the plant open | [Order 202-26-51][doe] para. H | corrected | Now dated: 2026-11-15 to 2027-02-12 |
| Section 403: FERC must act in a reasonable time | [42 USC 7173][doe403] (b) | corrected | The Secretary may set the time limit |
| October 9 order: what survived, what fell, why | [197 FERC ¶ 61,019][o1009] PP 2, 78-83 | confirmed | Effective date 2026-10-12 added |
| June 18 show-cause orders: no tariff change, refund date is the publication date | [195 FERC ¶ 61,211][sc] para. A-G | confirmed | |
| Operators cover nearly two-thirds of jurisdictional load, 200 million people, 30 states | [195 FERC ¶ 61,211][sc], Chairman's concurrence; [Foley][foley] quoting FERC | confirmed | Population figure is FERC's, read through Foley |
| Proceedings held until 2026-11-16 | [196 FERC ¶ 61,129][ab] PP 5, 9-10; [PJM notice][pjmn]; [ISO-NE page][isolarge]; [Holland & Knight][hk] | corrected | Date has passed. ER27-522 and ER27-531 filed 2026-11-16, ISO-NE on 2026-11-13; the other operators from a secondary source |
| Rehearing requests denied 2026-09-21 | [196 FERC ¶ 61,214][reh] pp. 10-11 | corrected | Dismissed, because the order was not final |
| Backstop order: accepted, suspended to 2027-02-28, paper hearing, EL26-108 | [196 FERC ¶ 61,245][bs] pp. 1, 9-10, 83-85 | confirmed | The filing was supplemented 2026-08-14 |
| Backstop amendment filed 2026-10-29 | [ER27-454 answer][bsam] pp. 1-3 | corrected | Filed 2026-11-09; action asked for by 2027-01-29 |
| PJM vote shares 75% and 30%, two-thirds rule | [196 FERC ¶ 61,245][bs], background; [Utility Dive][ud] | confirmed | |
| Members can in effect remove the PJM board | [Utility Dive][ud] | could not check | Secondary source, named in the source list |
| Rule paths at MISO, SPP, CAISO, NYISO | [MISO][misoeng]; [SPP][sppgov]; [WRI][wri]; [EDF][edf]; [NYISO OATT][nyoatt] §2.10 | corrected | NYISO row named a climate law, not a rule path. "ROWE around 2028" removed; its first board was elected 2026-09-25 |
| NEPOOL votes before filing | [194 FERC ¶ 61,249][er925] | confirmed | |
| Ten states elect commissioners | [Ballotpedia][bp] | could not check | Secondary. The list of ten states was removed |
| Consumer advocates; municipal and co-op rates | [RAP][rap] §4.2-4.4 | confirmed | |
| NERC: scope, no authority over adequacy | [16 USC 824o][fpa215] (a)(3), (b)(1), (i) | confirmed | |
| Six Regional Entities | [NERC LTRA 2025][ltra], preface | confirmed | |
| Level 3 alert is not a standard | [NERC alert][alert] | confirmed | |
| Computational-load standards adopted 2026-10-26, going to FERC | [Davis Wright Tremaine][dwt] | corrected | Petition filed 2026-11-16 for CLO-001-1 to CLO-003-1. Secondary source |
| Order 719 duties of the market monitor | [73 FR 64100][o719], 18 CFR 35.28(g)(3) | corrected | Reporting line, quarterly reports and the mitigation limit are now stated. The rule that FERC gets reports at the same time is a 2001 order, cited in the [ISO-NE report][isoamr] p. iii |
| FERC structure: five members, five years, quorum three | [42 USC 7171][ferc7171] (b), (e) | confirmed | |
| Members as of the lesson date | [197 FERC ¶ 61,019][o1009], caption | corrected | Now tied to the last caption read (2026-10-09). Party split removed |
| *Slaughter* and its reading for FERC | [25-332][sl]; [Vinson & Elkins][ve] | confirmed | |
| ERCOT is outside FERC's rate authority | [16 USC 824][fpa201] (c); [CRS R47862][crs] note 5 | corrected | Basis is now the statute and CRS, not a law-firm note |
| 16 TAC §25.506 and §25.509 | [§25.506][t506] (a); [§25.509][t509] | corrected | Last amended effective 2025-05-28; the claim about what that change added was removed |
| ERCOT transmission ownership "not examined" | [§25.192][t192] | corrected | Several transmission service providers, rates approved by PUCT |
| SB 6 service; Batch Zero | [SB 6][sb6] §39.170; [Utility Dive][udtx]; [Foley][foleytx] | corrected | Audit result of 2026-12-10 and the January 2027 start added |
| Penalty: $1,000,000 in statute, $1,584,648 adjusted | [16 USC 825o-1][pen] (b); [18 CFR 385.1602][cfrpen] (d); [90 FR 2932][o906] | confirmed | |
| "Inflation adjustments after 2025 not checked" | [FR 2026-06-02][omb] citing OMB M-26-11 | corrected | 2026 adjustments were canceled; the 2025 amount stands |
| Interest: three-month average prime, quarterly compounding | [18 CFR 35.19a][int] (a)(2)(iii) | confirmed | |
| Prime 6.75 for June to August 2026; next quarter may differ | [FRED MPRIME][mprime] | corrected | Q1 2027 inputs are 6.87, 7.00, 7.00; rate 6.96 |
| Voltus: $10.9 million and $7.1 million | [Utility Dive][udv] | could not check | Secondary source |
| Examples A to E and five quiz answers | Python, 2026-12-28 | confirmed | $163.136 million, $13.136 million, $12,775,000, $5,475,000 and $47,539,440 reproduced |

## `nodal-tek-fiyat`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| LMP is the cost of the next increment of load; three components | [PJM M11][m11] §2.2, p. 22; [PJM OA][oa] Sch. 1 §2.5(c), pp. 334-335 | confirmed | |
| PJM day-ahead minimizes production cost | [PJM M11][m11] p. 23 | confirmed | Energy and reserves together; now stated |
| Component equations and signs | [MISO BPM-002][bpm2] §5.1.1, eq. 5-1 to 5-11, pp. 197-203; [NYISO MST][mst] §17.1.1; [SPP Protocols 121][spp121] §4.5.3.1, pp. 225-226 | confirmed | SPP source moved from the pending 120a text to the active 121 |
| Reserve terms inside MISO's MCC | [MISO BPM-002][bpm2] eq. 5-7 | confirmed | |
| N binding constraints and N+1 marginal resources | [PJM M11][m11] §2.5.3.2, p. 60 | confirmed | |
| PJM penalty factors $30,000 and $2,000 | [PJM M11][m11] §2.17, p. 81 | confirmed | |
| NYISO six-step curve | [NYISO MST][mst] §17.1.4 | corrected | Steps right, but export-constrained facilities have two steps, $100 and $250 |
| MISO demand curve with Marginal Value Limit | [MISO BPM-002][bpm2] §8.2.6.1 | confirmed | |
| ERCOT shadow price caps (new row) | [ERCOT SOM 2025][esom] p. 84 | confirmed | |
| Congestion $3.17 billion in 2025, $3.54 billion in H1 2026 | [IMM 2025 vol. 1][imm25] p. 85; [IMM Q3 2026 §1][q31] p. 82 | corrected | Now $4.91 billion for nine months |
| Penalty factors added $6.0 billion in H1 2026 | [IMM Q3 2026 §1][q31] p. 36 | corrected | Now $9.0 billion for nine months |
| ARR and FTR offset 55.7%; 89.1% financial ownership | [IMM Q2 2026 §1][q21] p. 84; [IMM Q3 2026 §1][q31] p. 83; [IMM 2025 §13][imm13] p. 5 | corrected | 72.8% for the first four months of 2026/27 added |
| Purpose of FTRs; congestion definition; "artificial deconstruction" | [IMM 2025 §13][imm13] p. 2; [IMM 2025 §11][imm11] pp. 1-2 | confirmed | |
| ISO-NE reference "not read" | [ISO-NE Markets Primer][primer] p. 22, note 15 | corrected | Load-weighted average of nodal prices |
| ERCOT and CAISO reference; CAISO sign | none opened | could not check | Labelled in the table; nothing rests on it |
| Normal and emergency ratings; reactive interfaces; IROL 30 minutes | [PJM M03][m03] pp. 28, 31; [PJM M11][m11] §4.3.2; [NERC SOR 2026][sor] p. 60 | confirmed | |
| 14,099 rows in PJM's Bus Model | [Bus Model][busm] (2026-09-16) | corrected | 14,098 nodes; the old count included the header. A source was added |
| 2,628 MISO CPNodes, 1,207 ISO-NE locations, one energy component | [MISO file][misoda]; [ISO-NE file][isoda] | confirmed | Counted again |
| MISO HE1 table, MEC 27.18 at every node | [MISO file][misoda] | confirmed | |
| NYISO published congestion sign is reversed | [NYISO LBMP deck](https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6) pp. 8, 32; [EIA zone prices](https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv) | confirmed | LBMP = Energy + Loss - Congestion. The deck was read by another session. In EIA's copy only that sign gives all 11 zones one energy price: 9,312 of 9,312 congested day-ahead hours, 37,327 of 37,327 real-time intervals |
| Field names | [gridstatus][gspjm]; [ERCOT API spec][eapi] | confirmed | Secondary for PJM, SPP, NYISO, CAISO, as the lesson says |
| Two-bus example, eight steps, penalty extension, reference table, five quiz answers | Python with HiGHS, 2026-12-28 | confirmed | All values reproduced |


## `para-akisi`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| H1 2026 cost table, shares and increases; $11.11/MWh data center effect | [IMM Q2 2026 §1][q21] Table 1-9, pp. 19-20 | confirmed | All rows |
| "A breakdown of the residual is not available" | [IMM Q2 2026 §1][q21] Table 1-9 | corrected | Ancillary $1.63, administration $0.69, other $0.01; smaller energy lines are listed too |
| Load 404.8 TWh, cost $46.35 billion, ratio 1.288 | [IMM Q2 2026 §1][q21] pp. 7, 19-20 | corrected | Published: 404,710 GWh, $46.34 billion; ratio 1.289. Quiz 4 changed |
| Real-time load cost, RPM $14.9 billion, uplift, congestion and billing for 2025 and H1 2026 | [IMM 2025 vol. 1][imm25] pp. 12, 23, 37, 45, 85; [IMM Q2 2026 §1][q21] pp. 7, 38 | confirmed | |
| 2025 total cost, taken from Utility Dive | [IMM 2025 vol. 1][imm25] p. 23 | corrected | $67,039 million, now primary; nine-month 2026 values added from [IMM Q3 2026 §1][q31] pp. 5, 17-18 |
| FTR ownership 89.2%, profit $2.2 billion, offset 55.7% | [IMM Q2 2026 §13][q213] pp. 4-6, 8 | confirmed | |
| LSE ledger: energy, loss de-rating, uplift, FTR, ARR and loss credits | [PJM M28][m28] Rev. 105, §3.4, §3.8, §5.2.1, §5.3, §8.2, §8.4, §9.2, §9.4, §17.1; [PJM M06][m06] §2.2 | corrected | Revision was 104; congestion and loss sections added; non-firm exports are weighted |
| Capacity charge = OPL × scaling factor × FPR × Final Zonal Capacity Price | [PJM M18][m18] §7.3-7.5, §9.2.1 | confirmed | |
| 5CP definition | [PJM M19][m19] §4.3, p. 20 | corrected | Non-holiday weekdays only |
| Network charge: annual zonal peak, rate/365 | [PJM OATT][poatt] Part III §34.1, p. 340; [PJM M27][m27] §5.2, pp. 31-33 | corrected | Step 3 said "a few peak hours in the previous summer" for both charges |
| 2026/27 FPR 0.917 and $329.17 | [BRA 2026/27][b26]; [IMM 2025 §5][imm5] p. 22 | corrected | Right for the auction; the lesson now says that billing uses final values (FPR 0.929 later) |
| 2028/29: $16.4 billion, $325.00, FPR 0.9401, PJM's caveat | [BRA 2028/29][b28] pp. 6-8 | confirmed | 2029/30 added: $16.2 billion, $337.83, [BRA 2029/30][b29] pp. 7-9 |
| AEP network rate and Schedule 1A | [AEP 2026 summary][aep] | confirmed | |
| Uplift rates 1.471, 1.288, 0.875 | [IMM Q2 2026 §4][q24] Table 4-13, p. 16 | confirmed | |
| Fern: $805 million in ten days, 51 ComEd units $247 million | [IMM Fern deck][fern] pp. 4-5 | confirmed | The Q2 report counts January 22-30: $767.8 million, 67.8% ([IMM Q2 2026 §4][q24] p. 25), added |
| FTR funding 88% in September, 100% for the year to date | [PJM MC report 2026-10-28][mcr] pp. 3, 48 | confirmed | |
| Backstop accepted 2026-09-29, suspended to 2027-02-28 | [FERC ER26-3380][bs] | confirmed | |
| Amended backstop filed 2026-10-29 | [PJM ER27-454 answer][bsam] | corrected | 2026-11-09 |
| ISO-NE 2025 cost lines; retail shares 30% and 44%; premium 16% and 26% | [ISO-NE AMR 2025][amr] p. 13; [ISO-NE EMM 2025][emm] pp. 9-10, 33 | confirmed | |
| ISO-NE moves to a "prompt seasonal market" from 2028-06-01 | [ER26-925][er925i]; [ISO-NE CAR page][car] | corrected | Only the prompt part is accepted; the seasonal filing was still expected |
| ERCOT $0.39/MWh, RUC $21 million, who pays, withholding | [ERCOT SOM 2025][esom] pp. 25, 99-101, 139 | confirmed | |
| ERCOT 4CP | [16 TAC 25.192][t192]; [T&D World 2026-12-18][tdw] | corrected | PUCT voted for 12CP on 2026-12-17 (Project 58000). The order answered 403, so the change rests on trade press and is labelled |
| MISO RSG $47.8 million; allocation; neutrality uplift | [MISO SOM 2025][msom] pp. 13, 66; [MS-OP-029 r61][ms29] B.11, D.13, D.14 | corrected | "Three groups" now named; revision was r59 |
| NYISO $81 million "BPCG and margin assurance" | [NYISO SOM 2025][nsom] pp. 94-95 | corrected | The figure is BPCG only |
| NYISO supply cost 10.2¢, up 1.4¢; congestion rent to transmission owners | [NYISO SOM 2025][nsom] p. 11; [NYISO OATT][nyoatt] §6.1.8, §20.2.5 | confirmed | |
| SPP virtual profit, make-whole and neutrality uplift; allocation | [SPP ASOM 2025][ssom] pp. 18-19, 79, 127, 156; [SPP Settlement Guide 3.1][sg] §2.6.13, §2.7.10, §2.10 | corrected | Amounts right; day-ahead cost also falls on exports and virtual bids |
| MISO, NYISO and SPP transmission billing "could not be read" | [MISO Module B][modb] §34.1-34.2; [NYISO OATT][nyoatt] Att. H §14.1; [SPP §34.1][spp341], [SPP §34.4][spp344] | corrected | All three read and added |
| SPP: no requirement in the West until 2027-06-01 | [SPP Attachment AA §1][aa1] | corrected | Applies from 2027-01-01; first season is summer 2027 |
| CAISO resource adequacy, transmission charge, bid cost recovery amount; RENA formula | caiso.com, ercot.com closed | could not check | Labelled in the tables |
| CAISO uplift passed on by the EIM entity | [BPA EIM 101][bpaeim] p. 77 | corrected | Official but from 2018; dated in the row |
| AEP Texas wires charge $60.14 and $58.34 | [AEP Texas tariff][aept] §6.1.1 | confirmed | Seven factors sum to 5.6898¢ |
| FPL $133.50 for 1,000 kWh | [FPL tariff][fpl], read 2026-11-01 (note 15, Calculation 10) | confirmed | Site answered 403 on 2026-12-28; the sum was run again |
| Pennsylvania $5.14/MWh, no source given | [AEPS 2025 report][aeps] pp. 13, 52 | confirmed | $701,874,446 / 136.54 TWh; source added |
| US residential average 18.21¢ | [STEO December 2026][steo] | corrected | 18.15¢ |
| Mon Power complaint, $145 million | [RTO Insider][rti] | could not check | Secondary, labelled; the complaint itself was not opened |
| Field, sheet and file names | [BRA workbook][brax]; Data Miner API guide; [MS-OP-029 r61][ms29]; [SPP Settlement Guide 3.1][sg] | confirmed | |
| Examples 1-6, five quiz answers | Python with HiGHS, 2026-12-28 | confirmed | All reproduced, apart from the changed ratio above |


## `piyasa-haritasi`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| PJM 2029/30 $337.83, 16,313 MW short; 2028/29 $325.00, 6,831 MW short; 30, 23 and 18 months ahead | [BRA 2029/30][b29] pp. 6-8; [BRA 2028/29][b28] pp. 6-8; [BRA 2027/28][b27] p. 8 | confirmed | Kept as added on 2026-12-28 |
| Next window May 12-18, 2027, results May 25 | [RPM schedule][rpms] | confirmed | |
| FPR 0.9232, pool factor 0.7668, collar $256.75 ICAP, reference factor 0.76 | [BRA workbook][brax]; [BRA 2029/30][b29] p. 8 | confirmed | |
| PJM results "around 13:30" | [PJM M11][m11] pp. 22-23 | corrected | Due by 13:30 |
| MISO seasonal and annual prices, three zone groups | [MISO PRA 2026][pra] | confirmed | Zone label added |
| MISO footprint, 78 GW, demand curve, accreditation plan, all-in about $53 | [MISO SOM 2025][msom] pp. 7, 10, 20, 30 | confirmed | |
| NYISO $10.98 and $4.28; three auction types | [NYISO SOM 2025][nsom] pp. 120, 345 | confirmed | |
| NYCA Winter 2026/27 curve: $4.13, 112%, $14.16; ceiling 1.5 times peaker cost | [NYISO MST][mst] §5.14.1.2, pp. 298-301 | confirmed | Effective stamp now 2026-11-30 |
| ISO-NE balancing ratio, score, payment; $9,337 to $3,500 on 2026-09-01; PPR / 12 | [ISO-NE MR1 III.13][mr1] pp. 208-211; [Settlements Forum][isf] pp. 15-16 | confirmed | The FCM page still lists 9,337 for 2026/27 |
| Last forward auction 2024, $3.58; first prompt auction May 2028 | [ER26-925][er925i] pp. 2, 12; [ISO-NE EMM 2025][emm] p. 7 | confirmed | |
| CAR-SA filing by the end of 2026 | [ISO-NE CAR page][car] | corrected | Dated: page read 2026-12-28 still says Q4 2026 |
| ERCOT share, $36.94, $38, $59 and $177, PNM near $79, $105 and $140 CONE | [ERCOT SOM 2025][esom] pp. 11, 23, 25, 119, 124 | confirmed | |
| POC, PNM, $5,000 and $2,000 caps, three times CONE | [16 TAC 25.509][t509] (b) | confirmed | |
| ERCOT Load Zone formula after RTC+B | ercot.com closed | could not check | The lesson says so; nothing rests on it |
| CAISO record 51.1 GW; SPP peak 58.0 GW | [EIA 68305][e683]; [SPP Fast Facts][sff] | confirmed | SPP's own 58,181 MW added |
| CAISO hourly test "from a summary", PRM 18% | [CEC CERRO 2026][cerro] pp. 33-34; [CAISO deck at MISO][crasc] pp. 6-7 | corrected | Now official texts; $11.87/kW-month contracted average added; storage limit from [Analysis Group][ag] p. 6 (secondary) |
| SPP West has no requirement until 2027-06-01 | [SPP Attachment AA §1, §2][aa1] | corrected | Applies from 2027-01-01; first season starts June 1 |
| SPP requirement with a 16% PRM; "§14 could not be read" | [SPP Attachment AA §5][aa5]; [§13][aa13]; [§14][aa14]; [ACAP PRM East][acape]; [ACAP PRM West][acapw] | corrected | Enforceable margin is the accredited one, 7.59% (East) and 14.22% (West). Example D5 rebuilt; CONE $139.85 and the payment factor added |
| SPP NPD | [SPP workbook manual v11][wbm] | confirmed | |
| WEIM since 2014, 21 BAs in May 2025, BPA on 2022-05-03 | [BPA policy 2025][bpapol] pp. 6-7; [BPA EIM page][bpaeimp] | confirmed | Later entries added from [Utility Dive][ud819], secondary |
| EDAM start, PGE entry, later entrants | [Utility Dive][ud819]; [RTO Insider][rtipge]; [REglobal][regl]; [EDF][edf] | could not check | caiso.com closed. All secondary, two sources or more for each, labelled in the table |
| Markets+ October 2027, five Wave 1 BAs, Wave 2 on 2028-10-01 | [SPP Markets+][mplus]; [BPA letter 2026-03-16][bpalet] | confirmed | |
| SPP RTO West, seven states; WEIS closed 2026-04-01 | [SPP RTO expansion][srto]; [SPP WEIS][weis] | confirmed | |
| WRAP binding season | [BPA readiness deck][bpar] p. 5; [BPA workshop 2026-10-30][bpaw], file 07 p. 3 | corrected | First binding showing April 2027 and transition provisions added |
| BPA draft decision in early December 2026 | [BPA project page][bpadam]; [BPA workshop 2026-10-30][bpaw], file 01 p. 28 | corrected | Now "early in the new year"; ROWE governance in 2028 added (file 01 p. 13) |
| EDAM has no common RA metric; Markets+ and WRAP; assistance transfers carry a penalty | [BPA policy 2025][bpapol] pp. 14, 45-46 | confirmed | |
| SEEM size, start, 4 MW, 15 minutes, 7 days, $0/MWh, price rule, reports | [SEEM site][seem]; [SEEM rules][seemr] pp. 9, 12-13; [SEEM BPM][seemb] pp. 7, 13, 16 | confirmed | Account need confirmed at the site's sign-in page |
| SEEM 2025 volume 1,303,000 MWh, $3 spreads | [SEEM 2025 report][seem25] pp. 3, 7 | confirmed | |
| SEEM settlement, 2026-01-05 | [SEEM release][seems] | confirmed | Start of the hourly price is from WRI, secondary, labelled |
| PJM backstop amendment 2026-10-29 | [PJM ER27-454 answer][bsam] | corrected | 2026-11-09 |
| All-in price definition; SPP $32.78 and $33.85; PJM $19.61 and $114.50 | [ISO-NE EMM 2025][emm] pp. 17-18; [SPP ASOM 2025][ssom] pp. 14, 157; [IMM Q2 2026 §1][q21] p. 5 | confirmed | |
| EIA-930: balance holds for most BAs, CISO gap, blank battery column, codes, 60 BAs | [EIA-930 file][e930]; [EIA-930 tables][e930t] | corrected | Recomputed to 2026-12-27; PJM and MISO miss by about 2%; the sign of the noon gap is now in words |
| SOCO snapshot 21,761 - 2,080 | [EIA-930 file][e930] | corrected | That row is not in today's file; replaced by a row that is |
| Hub spread +$0.30 over 187 days; volumes; trade counts | [ICE file][ice] | corrected | The old figure is right for the 187 days on which SP15 traded too. For Mid C and Palo Verde alone it was 189 days and +$0.22; with trades through 2026-12-22 it is 223 dates and +$3.72 |
| Seven products, no ERCOT North from 2022 to 2026, multiples of 400 MWh | [ICE file][ice]; year files 2022-2025 | confirmed | |
| EQR deadlines, Order 917 P 64, ERCOT and Alaska/Hawaii exclusions | [18 CFR 35.10b][eqr]; [Order 917][o917]; [16 USC 824t][fpat] | confirmed | |
| Data feed names for CAISO, WEIM, EDAM, SPP, NYISO | [gridstatus][gscaiso] | confirmed | Secondary, as the lesson says |
| Examples A-G, five quiz answers | Python, 2026-12-28 | confirmed | All reproduced apart from the changed rows above |

## `piyasa-takvimi`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| PJM day: 11:00 gate, results before 13:30, rebid to 14:15, RAC objective, 18:30 to 65 minutes before the hour | [PJM M11][m11] §2.3.1, pp. 22-23 | confirmed | Revision was 137, now 138 |
| "or as soon as practicable" | [PJM M11][m11] Section 1, p. 12 | confirmed | It belongs to the overview, not §2.3.1; the lesson now says so |
| ASO, IT SCED two-hour look-ahead, RT SCED, target time, ATM formula, intra-day RAC table | [PJM M11][m11] §2.5.1-2.5.4, pp. 59-66 | confirmed | |
| RSC 48 hours, SPD, SFT | [PJM M11][m11] §5.2.6, pp. 154-155 | confirmed | |
| Gate history: "may have moved" in Rev. 131 | [PJM M11][m11] revision log, p. 233; [FERC NOPR 2014][nopr] Table 2, p. 11 | corrected | 12:00 EPT in 2014; 10:30 to 11:00 in Rev. 99, 2018-12-06 |
| Price tiers: unverified, verified, settlements verified | [Data Miner API guide][dm] | confirmed | |
| Pricing run against dispatch run, $72.54, $67.22, $5.32 | [IMM Q3 2026 §1][q31] pp. 27, 36; [IMM Q2 2026 §1][q21] pp. 29, 38 | corrected | Right for the half year; nine-month figures now lead: $74.98, $66.07, $8.90 |
| Order 825 and ERCOT, "scope not checked" | [18 CFR 35.28][cfr] (g)(1)(vi) | corrected | The rule covers Commission-approved ISOs and RTOs |
| MISO timeline | [MISO BPM-002 r27][b27m] Exhibit 2-1, p. 37 | confirmed | Revision was r26; EPT and EST now marked |
| MISO UDS from RT-10 to RT-5, then the Ex-Post Calculator | [MISO BPM-002 r27][b27m] Exhibit 9-2, p. 318 | confirmed | |
| MISO: a missing interval's weight goes to one neighbour | [MISO BPM-002 r27][b27m] §9.1.5.1, p. 321 | corrected | The neighbours split it. Step 4 is now $86.0146, $0.1546 lower (was $85.6258, $0.5433) |
| MISO load at the hourly price | [MS-OP-029 r61][ms29] D.1, pp. 185, 193 | confirmed | Revision was r59 |
| MISO preliminary by 12:00 EST, final by 17:00 EST on the fifth business day | [MISO BPM-002 r27][b27m] §9.1.7, p. 327; [MISO files][mfile] | confirmed | 52 finals checked, none later than five business days |
| SPP timeline | [SPP Protocols 121][spp121] §4.3.1, §4.3.2, §4.4.1, §4.4.2, pp. 160-183 | confirmed | Revision was 120; the 2.5-hour RUC limit and the 30-minute offer cut-off were added |
| SPP dispatch and pricing solutions are independent | [SPP Protocols 121][spp121] §3.1.1, pp. 42-43 | confirmed | |
| "ISO-NE writes the formula with the opposite sign" | [ISO-NE MR1][mr1a] III.3.2.1, pp. 120-126; [SPP Settlement Guide 3.1][sg] §2.7.1, p. 295; [SPP Protocols 121][spp121] D.6.2, p. 382 | corrected | It is SPP that meters injection as negative. ISO-NE counts generation as positive |
| NYISO 05:00, 04:45, 11:00; RTD five points | [NYISO MST][mst] §4.2.1.1, §4.2.5, §17.1.2.1.1, pp. 107, 123, 571 | confirmed | 04:50 for some external transactions added |
| NYISO RTC horizon 2.5 hours, secondary | [NYISO MST][mst] §2.18, p. 57 | corrected | Two hours fifteen minutes, ten points, now from the tariff |
| ISO-NE 10:30 and 13:30; hourly price as an integral | [ISO-NE MR1][mr1a] III.1.10.1A, III.1.10.8(b), III.2.5(b), pp. 74, 93, 107 | confirmed | |
| ISO-NE re-offer and reserve adequacy, "times not traced" | [ISO-NE MR1][mr1a] III.1.10.9(a), (c), pp. 94-95 | corrected | Re-offers to 14:00; then changes up to 30 minutes before the hour |
| ERCOT day-ahead 10:00 and 13:30, from memory | [Protocols Section 4][np4], 4.5.1(1), p. 4-85, and 4.5.2(1), (2), p. 4-90; [ERCOT reliability plan][erp] p. 6 | confirmed | 13:30 is a latest time. Read by the cloud session. The 06:00-18:00 window is from the reliability plan. Step 8 gained an ERCOT row, −30 minutes |
| ERCOT DRUC, HRUC, five-minute SCED, 15-minute settlement | [ERCOT SOM 2025][esom] pp. 27, 74, 100, 160; [Protocols Section 6][np6], 6.6.3.1(4), 6.6.3.2, p. 6-182 | confirmed | The Protocols text was read by the cloud session |
| CAISO gate "not read", results about 13:00 | [Tariff Appendix A][appa], "Market Close", p. 128; [BPM][bpmmi] v96, pp. 37-38 and 133; [FERC NOPR 2014][nopr] Table 2, p. 11; [REglobal][regl] | corrected | The gate is 10:00 PT and results come at 13:00 PT. Read by the cloud session. The May 2026 delays are from the press and labelled |
| CAISO within-hour layout | [BPA EIM 101][bpaeim] slides 49-53 | corrected | T-7.5 is the RTD snapshot, T-37.5 the FMM start, T-22.5 its results; T-20 e-Tag deadline added |
| EDAM and PGE start dates "according to search summaries" | [Utility Dive][ud819]; [RTO Insider][rtipge] | corrected | Both articles opened; labelled as press |
| PJM generator and load meter data | [PJM M28][m28] §1A.1, pp. 15-18 | confirmed | Rev. 105 |
| Gas cycles; Timely 13:00 CCT | [Order 809][o809] Tables 7 and 8, pp. 16-18; [TGP tariff][tgp] pp. 181-183 | confirmed | |
| ISO-NE five-minute prices, HE18, 2026-10-15; $86.17 | [ISO-NE files][ifile] | confirmed | Downloaded again; all twelve prices match |
| ISO-NE hub prices and 30,175 rows on 2026-11-01 | [ISO-NE files][ifile] | confirmed | 1,207 nodes, 25 hour labels |
| ISO-NE posting times 12:42 to 13:24, and 14:42 | [ISO-NE files][ifile] | corrected | Now 106 files: median 13:00, range 12:22 to 15:01, six after 13:30 |
| MISO posting times | [MISO files][mfile] | corrected | Now 58 days: ex-ante at 13:49 local on 55 of them |
| ISO-NE margin of 36 to 78 minutes | [ISO-NE files][ifile]; [MISO files][mfile] | corrected | For the example day itself: 28 minutes (ISO-NE), 10 minutes (MISO) |
| SPP file names, `GMTInterval`, `d` suffix, traces of commitments | [SPP data guide v36][sppdg] | corrected | The column is `GMTIntervalEnd` |
| ERCOT `DSTFlag`, `RepeatedHourFlag` | [ERCOT API spec][eapi] | corrected | `repeatHourFlag` in NP6-788-CD; `DSTFlag` in the other two |
| PJM feed names; no feed for RAC results | [Data Miner API guide][dm] | confirmed | |
| CAISO and NYISO field names | [gridstatus][gscaiso] | confirmed | Secondary, as the lesson says |
| MISO RSG report as a trace | [MISO files][mfile] | corrected | File now named; eight days behind |
| Steps 1-8 and five quiz answers | Python, 2026-12-28 | confirmed | All reproduced, apart from Step 4 above |

## Follow-up edits outside the track

Made later on 2026-12-28. The status and `as_of` of these lessons were not touched, and these rows are not in the counts above.

| File | Change | Source |
|---|---|---|
| `caiso-bati-veri` | SPP's column is `GMTIntervalEnd`, the end of the interval; ERCOT's flag is `repeatHourFlag` in NP6-788-CD | [SPP data guide v36][sppdg]; [ERCOT API spec][eapi] |
| `caiso-bati-veri` | +0.30 and −7.32 were right. The lesson now says that they cover the 187 days on which all three hubs traded, and adds 220 days, +3.77 and −5.53 with trades through 2026-12-22 | [ICE file][ice] |
| `hub-bolge-fiyati` | SPP's column is `GMTIntervalEnd` | [SPP data guide v36][sppdg] |
| `rpm-muzayede`, `capacity-adequacy.md`, `demand-load-growth.md`, `grid-fundamentals.md`, `regional-markets.md`, `regulation-institutions.md` | The backstop amendment was announced on 2026-10-29 and filed on 2026-11-09 | [PJM ER27-454 answer][bsam] pp. 1-2 |
| `regional-markets.md`, `wholesale-design.md` | BPA's draft decision moved from early December 2026 to "early in the new year"; no new date for the final decision was found | [BPA project page][bpadam]; [BPA workshop 2026-11-19][bpaw19] p. 19 |
| Notes `01-pjm-miso.md` and `07-verification.md` | 14,098 buses, not 14,099; 4,060,224 rows a day | [Bus Model][busm] |
| `iletim-bedeli`, `regulation-institutions.md`, `transmission-interconnection.md` | Terms of Public Law 119-155 on transmission and interconnection, by section and date | [Enrolled text][baaja] §§2101 to 2118 |
| Note `13-calc-capacity-adequacy.md`; field guides on regional markets, wholesale design, load growth and regulation | Backstop amendment announced 2026-10-29, filed 2026-11-09. That is after the 30 days FERC had tied to holding the briefs, so "inside the window" was wrong | [PJM ER27-454 answer][bsam] pp. 1-2 |
| Field guides on regional markets and wholesale design | BPA's draft decision "early in the new year"; February 2027 for the final decision is the plan of 2026-11-19 | [BPA project page][bpadam]; [BPA workshop 2026-11-19][bpaw19] p. 19 |
| `atlas.yaml`, note `17-verification-calc-a.md`, field guide on market data systems | SPP price files use `GMTIntervalEnd`; `GMTInterval` belongs to the short-term load and wind forecast files | [SPP data guide v36][sppdg] |
| `grid-fundamentals.md`, `regional-markets.md`, `demand-load-growth.md`, `transmission-interconnection.md`; field guides on regulation, transmission and load growth; the vault note on the act and six registry shards | The act is law, not a bill. No MW threshold in § 2107; the 20 MW figure came from reports on the bill | [Enrolled text][baaja] §§1401, 2101 to 2109, 2118(b); [National Archives][nara], date approved |
| `federal-policy-tax.md`, `regulation-institutions.md`; field guides on federal policy, grid fundamentals, project finance and regional markets; eight shard notes and eight vault notes that name the act | Law, not bill. The enacted certainty title differs from the bill as reported: fully permitted projects only, permits in effect on or after 2026-11-06 (not 09-16), "normal capacity" (not "full capacity"), ten years of comparison (not five), and an exception for action under any applicable law | [Enrolled text][baaja] §§1401 to 1403, 2107(a), 2213, 2301(b) |
| Field guides on grid fundamentals, retail markets and generation technologies | Backstop amendment announced 2026-10-29, filed 2026-11-09 | [PJM ER27-454 answer][bsam] pp. 1-2 |
| Report `EPTR benzeri ABD veri sistemleri.md`, note `17-verification-calc-a.md`, field guide on market data systems | SPP `GMTIntervalEnd` in the report; ERCOT's flag is `DSTFlag` in NP4-190-CD and NP6-905-CD, `repeatHourFlag` in NP6-788-CD | [SPP data guide v36][sppdg]; [ERCOT API spec][eapi] |

[aa13]: https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/17056.pdf
[aa14]: https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/17057.pdf
[aa1]: https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/17044.pdf
[aa5]: https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/17048.pdf
[ab]: https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260814-el26-67-000.pdf
[acape]: https://www.spp.org/Documents/77938/ACAP%20PRM%20-%20Summer%202027%20-%20East.pdf
[acapw]: https://www.spp.org/Documents/77939/ACAP%20PRM%20-%20Summer%202027%20-%20West.pdf
[aep]: https://docs.aep.com/docs/requiredpostings/TariffFilings/2025/2026EastOpCoAnnualProjection/04%202026%20Projected%20AEP%20Summary%20v2.doc
[aeps]: https://pennaeps.com/wp-content/uploads/2026/04/aeps-2025-report_2-5-25_final_-1.pdf
[aept]: https://www.aeptexas.com/lib/docs/ratesandtariffs/Texas/AEP_TEXAS_TARIFF_Eff_Nov_6-2026-TC3.pdf
[ag]: https://www.pjm.com/-/media/DotCom/committees-groups/task-forces/sacmstf/2025/20251029/20251029-item-02---analysis-group-education-on-caiso-resource-adequacy-construct---presentation.pdf
[alert]: https://www.nerc.com/globalassets/programs/bpsa/alerts/level-3-computational-load-alert.pdf
[amr]: https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf
[appa]: https://www.caiso.com/documents/appendix-a-master-definition-supplement-as-of-may-29-2026.pdf
[b26]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2026-2027/2026-2027-bra-report.pdf
[b27]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2027-2028/2027-2028-bra-report.pdf
[b27m]: https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip
[b28]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf
[b29]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-bra-results-report.pdf
[baaja]: https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm
[nara]: https://www.archives.gov/federal-register/laws/current.html
[bp]: https://news.ballotpedia.org/2026/05/11/nine-states-are-holding-public-utility-commission-elections-this-year-2/
[bpadam]: https://www.bpa.gov/learn-and-participate/projects/day-ahead-market
[bpaeim]: https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf
[bpaeimp]: https://www.bpa.gov/learn-and-participate/projects/energy-imbalance-market
[bpalet]: https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/bpa-proposed-decision-to-join-Markets-plus-letter-031626.pdf
[bpapol]: https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf
[bpar]: https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/20260312-dam-readiness-workshop-presentation.pdf
[bpaw]: https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/20261030-bpa-dam-workshop-presentation.zip
[bpaw19]: https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/11192026-day-ahead-markets-workshop-bpa-presentation.pdf
[bpmmi]: https://bpmcm.caiso.com/BPM%20Document%20Library/Market%20Instruments/BPM_for_Market%20Instruments_V96_Clean.doc
[bpm2]: https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip
[brax]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-bra-results.xlsx
[bs]: https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf
[bsam]: https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf
[busm]: https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-bus-model-updates/lmp-bus-model.xlsx
[car]: https://www.iso-ne.com/committees/key-projects/capacity-auction-reforms-key-project
[cerro]: https://autl.assembly.ca.gov/system/files/2026-07/tn271113_20260630t142353_cerro-2026-draft-staff-report-1.pdf
[cfr]: https://www.law.cornell.edu/cfr/text/18/35.28
[cfrpen]: https://www.law.cornell.edu/cfr/text/18/385.1602
[crasc]: https://cdn.misoenergy.org/20230711-12%20RASC%20Item%2008aii%20CAISO%20Presentation629480.pdf
[crs]: https://www.congress.gov/crs_external_products/R/PDF/R47862/R47862.4.pdf
[dm]: https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf
[doe403]: https://www.law.cornell.edu/uscode/text/42/7173
[doe]: https://www.energy.gov/documents/doe-order-no-202-26-51
[dwt]: https://www.dwt.com/blogs/energy--environmental-law-blog/2026/12/nerc-data-center-reliability-standards-ferc
[e683]: https://www.eia.gov/todayinenergy/detail.php?id=68305
[e930]: https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv
[e930t]: https://www.eia.gov/electricity/930-content/EIA930_Reference_Tables.xlsx
[eapi]: https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json
[edf]: https://www.edf.org/media/western-electricity-market-appoints-independent-board-momentum-grows
[el2727]: https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261216-el27-27-000.pdf
[emm]: https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf
[epsa]: https://www.law.cornell.edu/supremecourt/text/14-840
[eqr]: https://www.law.cornell.edu/cfr/text/18/35.10b
[er925]: https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf
[er925i]: https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf
[erp]: https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/rtos/ercot_reliability_plan_feb_2026.pdf
[esom]: https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
[ferc7171]: https://www.law.cornell.edu/uscode/text/42/7171
[fern]: https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf
[foley]: https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/
[foleytx]: https://www.foley.com/insights/publications/2026/12/texas-large-loads-batch-zero-now-governs-transmission-planning-for-new-large-loads/
[fpa201]: https://www.law.cornell.edu/uscode/text/16/824
[fpa203]: https://www.law.cornell.edu/uscode/text/16/824b
[fpa205]: https://www.law.cornell.edu/uscode/text/16/824d
[fpa206]: https://www.law.cornell.edu/uscode/text/16/824e
[fpa215]: https://www.law.cornell.edu/uscode/text/16/824o
[fpat]: https://www.law.cornell.edu/uscode/text/16/824t
[fpl]: https://www.fpl.com/content/dam/fplgp/us/en/rates/pdf/electric-tariff-section8.pdf
[gscaiso]: https://github.com/gridstatus/gridstatus/blob/main/gridstatus/caiso/caiso.py
[gspjm]: https://github.com/gridstatus/gridstatus/blob/main/gridstatus/pjm.py
[hk]: https://www.hklaw.com/en/insights/publications/2026/11/rtos-isos-answer-fercs-large-load-orders
[hughes]: https://www.law.cornell.edu/supremecourt/text/14-614
[ice]: https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx
[ifile]: https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261104.csv
[imm11]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec11.pdf
[imm13]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec13.pdf
[imm25]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf
[imm5]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec5.pdf
[int]: https://www.law.cornell.edu/cfr/text/18/35.19a
[isf]: https://www.iso-ne.com/static-assets/documents/100024/2025q2-sf-presentation.pdf
[isoamr]: https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf
[isoda]: https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261101.csv
[isolarge]: https://www.iso-ne.com/committees/key-projects/large-loads-integration-key-project
[ltra]: https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf
[m03]: https://www.pjm.com/-/media/DotCom/documents/manuals/m03.pdf
[m06]: https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf
[m11]: https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf
[m18]: https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf
[m19]: https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf
[m27]: https://www.pjm.com/-/media/DotCom/documents/manuals/m27.pdf
[m28]: https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf
[mcr]: https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf
[mfile]: https://docs.misoenergy.org/marketreports/20261228_da_exante_lmp.csv
[mich]: https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf
[misoda]: https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv
[misoeng]: https://www.misoenergy.org/stakeholder-engagement/committees/
[modb]: https://docs.misoenergy.org/miso12-legalcontent/Module_B_-_Transmission_Service.pdf
[mplus]: https://www.spp.org/western-services/marketsplus/
[mprime]: https://fred.stlouisfed.org/graph/fredgraph.csv?id=MPRIME&cosd=2025-01-01
[mr1]: https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf
[mr1a]: https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf
[ms29]: https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip
[ms]: https://www.law.cornell.edu/supct/html/06-1457.ZO.html
[msom]: https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf
[mst]: https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf
[nopr]: https://www.govinfo.gov/content/pkg/FR-2014-04-01/pdf/2014-06757.pdf
[np4]: https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx
[np6]: https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx
[nsom]: https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf
[nyoatt]: https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf
[o1009]: https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf
[o719]: https://www.govinfo.gov/content/pkg/FR-2008-10-28/html/E8-25246.htm
[o809]: https://www.govinfo.gov/content/pkg/FR-2015-04-24/pdf/2015-09275.pdf
[o906]: https://www.federalregister.gov/d/2025-00516
[o917]: https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm
[oa]: https://www.pjm.com/directory/merged-tariffs/oa.pdf
[omb]: https://www.govinfo.gov/content/pkg/FR-2026-06-02/html/2026-10996.htm
[pen]: https://www.law.cornell.edu/uscode/text/16/825o-1
[pjmn]: https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261118-el26-67-000-el25-49-000-et-al-ad24-11-000-el25-20-000-er26-1479-000-er26-3537-000.pdf
[poatt]: https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf
[pra]: https://cdn.misoenergy.org/2026%20Planning%20Resource%20Auction%20Results754649.pdf
[primer]: https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf
[q213]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf
[q21]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf
[q24]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf
[q31]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec1.pdf
[rap]: https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf
[regl]: https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/
[reh]: https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf
[rpms]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx
[rti]: https://www.rtoinsider.com/147656-mon-power-complains-pjm-conservative-operations-cost-145m/
[rtipge]: https://www.rtoinsider.com/147173-pge-edam-entry-smooth-huge-opportunities
[sb6]: https://capitol.texas.gov/tlodocs/89R/billtext/html/SB00006F.htm
[sc]: https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260618-el26-67-000.pdf
[seem25]: https://southeastenergymarket.com/wp-content/uploads/2025-Annual-Report.pdf
[seem]: https://southeastenergymarket.com/faq/
[seemb]: https://southeastenergymarket.com/wp-content/uploads/SEEM-Business-Practices-Manual.pdf
[seemr]: https://southeastenergymarket.com/wp-content/uploads/SEEM-Market-Rules-1.pdf
[seems]: https://southeastenergymarket.com/wp-content/uploads/FERC-Accepts-Southeast-Energy-Exchange-Market-Settlement.pdf
[sff]: https://www.spp.org/about-us/fast-facts/
[sg]: https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip
[siting]: https://www.law.cornell.edu/uscode/text/16/824p
[sl]: https://www.law.cornell.edu/supremecourt/text/25-332
[sor]: https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf
[spp121]: https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip
[spp341]: https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/323.pdf
[spp344]: https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/326.pdf
[sppdg]: https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip
[sppgov]: https://www.spp.org/governance/
[srto]: https://www.spp.org/western-services/rto-expansion/
[ssom]: https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf
[steo]: https://www.eia.gov/outlooks/steo/archives/dec26.pdf
[t192]: https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-192
[t506]: https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506
[t509]: https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509
[tdw]: https://www.tdworld.com/policy/news/55426106/puct-enacts-new-ercot-large-load-transmission-cost-rules-raising-btm-flexibility-concerns-ahead-2028-demand-surge
[tgp]: https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf
[ud819]: https://www.utilitydive.com/news/edam-is-solid-and-stable-so-far-says-caiso/819579/
[ud]: https://www.utilitydive.com/news/ferc-pjm-governance-reforms-data-centers-capacity-market/826140/
[udtx]: https://www.utilitydive.com/news/texas-hits-pause-data-center-interconnections/827046/
[udv]: https://www.utilitydive.com/news/ferc-miso-penalties-demand-side-resource-lmr/873006/
[ve]: https://www.velaw.com/insights/supreme-court-curbs-agency-head-removal-protections-in-trump-v-slaughter-and-trump-v-cook-implications-for-the-federal-energy-regulatory-commission/
[wbm]: https://www.spp.org/documents/45078/resource_adequacy_workbook_instruction_manual.docx
[weis]: https://www.spp.org/western-services/weis/
[wri]: https://www.wri.org/technical-perspectives/regional-organization-for-western-energy-explained
