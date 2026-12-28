# Audit: six reserve and demand response lessons checked against primary documents

Audited 2026-12-28. Lessons: `ceza-faktorleri`, `ercot-kitlik`, `ortak-optimizasyon`, `regulasyon-diger`, `rezerv-egrileri`, `talep-tarafi`, English and Turkish.

## Method

Each document was downloaded from the body that issued it, or from an official body that posts it, and read from its own text; equations and curves printed as images were read from the rendered page. Every worked example, table and quiz number was run again in Python, and the co-optimization examples were solved again with HiGHS.
"Confirmed" means that the text or the rerun supports the lesson. "Corrected" means that it did not, or that the text had changed, and both languages were edited. Page numbers are PDF pages unless a printed page is named.

## Limits

- `ercot.com`, `caiso.com`, `nyiso.com`, `ferc.gov`, `puc.texas.gov` and SPP's data portal refused this network or did not resolve. No mirror, archive or proxy was used. FERC orders were read only where an ISO posts a copy.
- ERCOT's own documents were read by a cloud session, not from this network. Rows that rest on them carry a dagger (†).
- CAISO material is limited to a dated 2020 presentation and is labelled in the lesson.
- ISO-NE's `/transform/csv/` feeds returned 403; copies saved earlier the same day were used where noted.

## Result

| Lesson | Confirmed | Corrected | Could not check | Claims | Status |
|---|---:|---:|---:|---:|---|
| `ceza-faktorleri` | 17 | 10 | 2 | 29 | draft to verified |
| `ercot-kitlik` | 14 | 17 | 1 | 32 | draft to verified |
| `ortak-optimizasyon` | 15 | 10 | 0 | 25 | draft to verified |
| `regulasyon-diger` | 21 | 9 | 1 | 31 | draft to verified |
| `rezerv-egrileri` | 26 | 13 | 2 | 41 | draft to verified |
| `talep-tarafi` | 19 | 15 | 1 | 35 | draft to verified |

`ercot-kitlik` was a draft in the first pass, because no ERCOT rule text opens from this network. It was finished the same day from the ERCOT documents that a cloud session read. The one open row is the last seasonal mean and standard deviation, which ERCOT prints only as a chart.

## Sources and revisions

| Source | Revision or page stamp |
|---|---|
| [PJM Manual 11][m11] | Rev. 138, effective 2026-12-01 |
| [PJM Manual 28][m28] | Rev. 105, effective 2026-12-01 |
| [PJM Operating Agreement, Schedule 1][oa] | 3.2.3A stamped 2026-12-01 (ER26-3759-000); 3.3A stamped 2026-02-02 (ER26-284-000) |
| [ISO-NE Market Rule 1, Sections 1 to 12][mr1] | Stamped 2026-11-01 (ER26-105-000) |
| [ISO-NE Market Rule 1, Sections 13 and 14][mr13] | Stamped 2026-10-01 (ER26-3379-000) |
| [NYISO Services Tariff][mst] | Rate Schedule 4 stamped 2026-09-16 (ER25-2382-002); 4.5.7 stamped 2025-10-31 (ER26-1265-000) |
| [MISO Tariff Schedule 28][s28] | 46.0.0, effective 2026-08-04 |
| [MISO Tariff Module C][modc] | Read 2026-12-28; 38.7.1 is 30.0.0 (2013-11-19), 39.3.2C is 37.0.0 (2025-07-19) |
| [MISO BPM-002][b2] | r27, effective 2026-09-30; behind Schedule 28 on two curves |
| [MISO BPM-005][b5] | MS-OP-029 r61, effective 2026-11-11 |
| [MISO BPM-026][b26] | r14, effective 2026-07-01 |
| [SPP Protocols][spp] | Version 121, 2026-11-03. First read in version 120 (2026-10-16); a full comparison shows one rule change, how reserves count against storage state of charge (RR772), which no lesson here uses |
| [SPP Tariff, Attachment AE][ae39] | 3.9 stamped 2018-06-05 (ER12-1179-026); [1.1 R][ae11] stamped 2026-12-15 (ER26-1405-001); 8.5.25 stamped 2026-04-01 (ER26-988-000) |
| [ERCOT Nodal Protocols][enp4], Sections [2][enp2], [4][enp4] and [6][enp6] † | December 1, 2026 |
| ERCOT [AORDC parameters][eaor], [ASDC tool][etool] † | 2025-09-22, 2025-10-08 |
| [ERCOT 2026 biennial report][ebien] † | 2026-11-04 |
| NPRR [1269][en1269] and [1309][en1309] PUCT reports † | 2025-05-15, 2026-07-09 |
| [18 CFR 35.28][cfr] | eCFR text read 2026-12-28 |

## `ceza-faktorleri`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Requirements: SR = multiplier × LSC, PR = 150% of SR, 30-minute = max(PR, 3,000, gas contingency); 1,210 MW example | [M11][m11] §4.3, PDF p. 124 | confirmed | |
| Two-step ORDC, 850 and 300, second step 190 MW plus additional reserves | [M11][m11] §4.3.3, PDF pp. 127-128; [OA][oa] Sch. 1 §3.2.3A.02 | confirmed | |
| Reserve prices are sums of shadow prices | [M11][m11] §4.4.1, PDF p. 130 | confirmed | |
| Caps 1,700, 1,275, 850 | [M11][m11] §4.4.5; [OA][oa] Sch. 1 §3.2.3A(d), .001(c), .01(d) | corrected | The "greater of" sentence in §4.4.5.1 was left open. The tariff text settles it: the caps hold |
| LMP under shortage: the excess over the sync cap was subtracted, so LMP stopped at 1,735 | [PJM paper][lmpp] (2023-03-07) pp. 4-6; [OA][oa] Sch. 1 §2.5.1(a); [IMM Q3 2026 Sec. 3][q3s3] pp. 252-253 | corrected | LMP carries the full sum. Rows 3 and 4 are now 2,035 and 2,585, quiz 1 is 2,610, and the energy component is cut only at 3,700 |
| 3,700 ceiling = 2,000 + 2 × 850, congestion and losses outside it | [M11][m11] §2.9, §2.9.1, PDF p. 75 | confirmed | |
| Multiplier 1.30 from 2023-05-19 to 2026-01-08, then 1.20 | [IMM Q3 2026 Sec. 10][q3s10] | confirmed | |
| Short SCED solutions against priced intervals | [IMM Q3 2026 Sec. 3][q3s3] | corrected | The half-year counts (2,330 and 102) were right; replaced by January to September: 3,342 and 345 on 36 days |
| PJM's ORDC proposal is not a rule | [IMM Q3 2026 Sec. 3][q3s3]; [OA][oa] §3.2.3A | confirmed | Values in force still 850 and 300 |
| Sync credit, headroom cap, charge to load | [M28][m28] §6.2.1, §6.2.2, §6.3.1 | confirmed | |
| Shortfall "not defined" | [M28][m28] §6.2.2, PDF p. 76 | corrected | Definition added |
| 18 CFR 35.28(g)(1)(iv)(A) trigger | [eCFR][cfr] | confirmed | |
| Order 831: 1,000 and 2,000 | [81 FR 87770][o831] | confirmed | |
| ISO-NE RCPFs 1,500, 1,000, 250, 250, 50, cascade, opportunity cost | [MR1][mr1] III.2.7A(b) to (e) | confirmed | |
| Minimum Total and Total are alternatives; maximum 2,550 | [IMM overview][primer] §6.4, pp. 54-55 | confirmed | Was labelled a reading |
| 2,800 with a zonal shortage | [MR1][mr1] III.2.7A | could not check | No source states the total. Labelled as our reading |
| Capacity Scarcity Condition trigger, score, payment | [MR1 Sec. 13][mr13] III.13.7.2.1 to .6 | confirmed | 5/60 is still labelled as the unit reading |
| Load term of the balancing ratio | [MR1 Sec. 13][mr13] III.13.7.2.3 | corrected | Net System-Backed Exports are subtracted since 2026-10-01 |
| Rate table; "the filing was not read" | [MR1 Sec. 13][mr13] III.13.7.2.5; [196 FERC ¶ 61,172][o3047] | corrected | Order read; 3,500 effective 2026-09-01 |
| DASI strike, credit, close-out, FER | [MR1][mr1] III.1.8.2, III.1.8.4, III.3.2.1(q) | confirmed | |
| Date of the strike floor was open | [196 FERC ¶ 61,198][o3176] | corrected | Effective 2026-10-22; ER26-105-000 concerns DER aggregations ([letter order][o105]) |
| Mitigation thresholds; "\$3 floor proposed" | [Appendix A][mr1a] III.A.8.1.1, .2 | corrected | In force since 2026-10-22 |
| DASI cost: \$974M, 9%, 75% and 25%; EMM view | [IMM assessment][imma]; [EMM comments][emmc]; [EMM 2025][emm] PDF p. 12 | confirmed | |
| DASI inputs for 2026-11-02 and the strike rows | ISO Express files | could not check | 403 on 2026-12-28. Cited as read on 2026-11-01 |
| NYISO values 750, 775 | [NYISO MST][mst] §15.4.7, PDF pp. 490-496 | corrected | Section was 15.4.6 |
| \$4,000 to \$12,000 comparison | [NYISO 2025 SOM][nysom] PDF p. 23 | corrected | Page was 193 |
| "What changed" table | sources above; [MISO BPM-002][b2] r26; [ERCOT 2025 SOM][ersom] Table A3; [SPP Protocols 121][spp] | confirmed | Two rows rewritten for the floor and ER26-105-000; a row for SPP Protocols 121 added |
| Data Miner fields | [Data Miner release notes][dmrn]; gridstatus client | confirmed | New feeds of 2026-12-01 added |
| Every number in the examples and quiz | Python and HiGHS | confirmed | After the LMP correction; finite differences agree |

## `ercot-kitlik`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| ORDC formulas: LOLP with X, two half-hours, v = VOLL minus lambda, imbalance settlement | [ERCOT staff back cast][ebc] (2013) PDF pp. 10-11, 29 | confirmed | A study by ERCOT staff, not the final protocol. Labelled |
| 2013 parameters, X of 1,375 and 1,750 MW | [ERCOT staff back cast][ebc] Table 11, PDF p. 12 | confirmed | |
| X 2,000 MW and VOLL \$9,000 as of 2017 | [Hogan and Pope 2017][hp17] PDF pp. 20, 43 | confirmed | |
| "Whether X changed in later years could not be confirmed" | [ERCOT 2021 SOM][er21] PDF pp. 54, 124; [ERCOT 2023 SOM][er23] PDF pp. 51, 116; [2026 biennial report][ebien] PDF p. 54 † | corrected | X is 3,000 MW and VOLL \$5,000 from 2022-01-01. Also added: two 0.25 sigma shifts and the \$10 and \$20 adder floors |
| "One blended curve instead of 24" since 2019 | [2026 biennial report][ebien] PDF p. 55 † | corrected | ERCOT: one distribution per season; the six time blocks ended. The monitor calls it one blended curve |
| mu' = 0.5 mu, sigma' = 0.707 sigma | [2026 biennial report][ebien] PDF p. 54 † | confirmed | |
| Last mu and sigma | [2026 biennial report][ebien] PDF p. 55, Figure 32 † | could not check | ERCOT plots them and prints no numbers. The lesson says so and gives none; values measured from the picture are not quoted |
| AORDC formula and values | [Protocols Section 4][enp4] 4.4.12(6), pp. 4-80 to 4-81; [parameter file][eaor] † | corrected | Added. All 16 table values and both last MW (10,702 and 10,749) recomputed here from the formula; every one equals the ERCOT source audit |
| "The four up-reserve curves must sum to the AORDC" | [Protocols Section 4][enp4] 4.4.12(4), (7), pp. 4-80 to 4-82 † | corrected | Only above 3,000 MW. Inside it the curves start at or above VOLL |
| "Defined out to 10,000 MW"; the gap to 10,000 MW goes to NSRS | [Protocols Section 4][enp4] 4.4.12(6), (7)(b)(iv); [ASDC tool][etool] † | corrected | Every step above \$0.01 goes to NSRS. A plan of 8,600 MW leaves 2,102 MW, not 1,400. Quiz 5 and Example 2 changed |
| How the \$5,000 cap binds | [Protocols Section 6][enp6] 6.5.7.3(14)(d) † | corrected | System Lambda and MCPCs stop at VOLL. The \$5,300 row now shows \$5,000 |
| VOLL behind the curves can fall to \$2,000 | [Protocols Section 4][enp4] 4.4.11(1)(a)(i), pp. 4-76 to 4-77; 4.4.11.1(3), p. 4-79 † | corrected | Emergency Pricing Program and Peaker Net Margin rule added |
| RTC+B live 2025-12-05, ASDCs, nearly 1,400 MW of NSRS above plan | [ERCOT 2025 SOM][ersom] PDF pp. 160-166; [ERCOT API release notes][erel] | confirmed | |
| \$15 floor, NPRR 1269 | [Protocols Section 4][enp4] 4.4.12(9), p. 4-84; [NPRR 1269][en1269] †; [ERCOT 2025 SOM][ersom] PDF p. 71 | corrected | It covers only the part of the curve that serves the AS Plan |
| Tables A1 to A3 | [ERCOT 2025 SOM][ersom] PDF pp. 161-165 | confirmed | Read from the page images |
| ORDC in 2025: 57 hours, "under" \$0.02 | [ERCOT 2025 SOM][ersom] PDF pp. 13, 30 | corrected | The report says \$0.02 |
| 45% of NSRS shortage volume in Fern | [ERCOT 2025 SOM][ersom] PDF p. 165 | corrected | It covers December 2025 to February 2026 only |
| ECRS cost \$12 billion, \$720 million, \$90 million | [ERCOT 2025 SOM][ersom] PDF p. 156 | confirmed | |
| Battery argument, factor of four | [podcast][pod] 43:25; [ERCOT 2025 SOM][ersom] PDF pp. 149, 167 | confirmed | |
| NPRR 1309: approved 2026-07-09, two-hour rule | [PUCT report][en1309]; [Protocols Section 2][enp2] p. 2-65 † | confirmed | No start date; project of 20 to 30 months. The press report is no longer cited |
| "ASDC Review, outcome not found" | [2026 biennial report][ebien] PDF p. 11 † | corrected | PUCT decision of 2026-08-20; changes expected in 2027 |
| Day-ahead AS awards are financial, imbalance settled in real time | [ERCOT 2025 SOM][ersom] PDF pp. 12, 162 | confirmed | |
| Settlement formula by product and interval | [Protocols Section 6][enp6] 6.7.2.2 to 6.7.2.6, pp. 6-323 on; 6.6.1.6(1), p. 6-151 † | corrected | The protocol formula replaces the simplified one. Section numbers were wrong: 6.7.5 and 6.7.6 do not exist. The results of Example 3 and quiz 4 stay the same |
| Who pays the balance; the 15-minute price | [Protocols Section 6][enp6] 6.7.1, p. 6-317; 6.7.3, p. 6-343; 6.6.1.1, p. 6-139 † | corrected | Added |
| Day-ahead leg, award times day-ahead MCPC | [ERCOT 2025 SOM][ersom] PDF pp. 162-163 | confirmed | From the monitor; the protocol section that pays it was not read. The lesson says so |
| RDPA is the pricing run minus the dispatch | [Protocols Section 6][enp6] 6.5.7.3.1(2)(o), (p) †; [ERCOT 2025 SOM][ersom] PDF p. 168 | confirmed | The sign is no longer our reading |
| HCAP, LCAP, three times CONE | [Protocols Section 4][enp4] 4.4.11, pp. 4-78 to 4-79 †; [16 TAC 25.509][tac] (b)(6); [ERCOT 2025 SOM][ersom] PDF pp. 124-125 | corrected | \$5,000 is for day-ahead offers, \$2,000 for real-time offers. The low cap starts on the second day after the crossing. The threshold still uses \$105, so \$315/kW-year |
| CONE 140, CT net revenue \$52.59 | [ERCOT 2025 SOM][ersom] PDF pp. 124-125 | confirmed | |
| Capped and uncapped prices since 2026-08-27 | [NPRR 1290][ei1290] and [NPRR 1323][ei1323] status pages † | corrected | 2026-08-28 |
| Report types 13221, 24893, 24885 | Product pages [NP6-323-CD][ep323], [NP4-212-CD][ep212], [NP4-412-CD][ep412] † | confirmed | The other type numbers still come from client code, labelled |
| "The API spec has no ASDC path" | [ERCOT API spec][espec]; [release notes][erel] | corrected | It has one: `/np4-212-cd/dam_sced_as_demand_curves`. Real-time MCPC product IDs added |
| Every number in the examples and quiz | Python and HiGHS | corrected | Example 2 now runs on the AORDC in 1 MW steps, seven loads; the invented curve is gone |

† Read on 2026-12-28 by a cloud session of ours from ERCOT's own site, where it opens; this network is refused. Section, page and date are taken from that audit (issue #3). Only the arithmetic was repeated here.

## `ortak-optimizasyon`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Identity mu = offer + (LMP - cost) + kappa, both forms of the curve | LP duality; [BPM-002 r27][b2] §5.2, §5.2.5; [OA][oa] Sch. 1 §2.5(a) | confirmed | The lesson says no tariff writes it in this form |
| Example 1, price regions, money flows, separate clearing, double counting | HiGHS, finite differences | confirmed | |
| Example 2, five regimes | HiGHS, finite differences | confirmed | |
| MISO price sums | [BPM-002 r27][b2] §5.2.3 | confirmed | |
| MISO: separate calculation unnecessary "for marginal units" | [BPM-002 r27][b2] §5.2 | corrected | The text has no such limit |
| MISO: all prices at VOLL when energy is short | [BPM-002 r27][b2] §5.2 | confirmed | |
| MISO examples: 25, 9, 9, 8 and 1,117, 1,101, 1,100 | [BPM-002 r27][b2] §5.2.5.1, §5.2.5.2 | confirmed | Revision updated. Added: the 50/25 split of Spin and Supplemental is a tie |
| PJM price sums and caps | [M11][m11] §4.4.1, §4.4.5 | confirmed | |
| PJM: the ceiling was presented as a cap on the capped sum | [M11][m11] §2.9, §2.9.1; [PJM paper][lmpp] pp. 4-6; [IMM Q3 2026 Sec. 3][q3s3] PDF p. 130 | corrected | Reserve caps do not limit LMP. The 3,700 cap sits outside the optimization |
| System Energy Price may include penalty factors | [M11][m11] §2.2, PDF p. 22 | confirmed | |
| LMP includes the opportunity cost of converting reserve | [OA][oa] Sch. 1 §2.5(a) | confirmed | |
| PJM regulation "began to be optimized together" on 2025-10-01 | [IMM 2024 Sec. 10][s24]; [IMM Q3 2026 Sec. 10][q3s10] | corrected | It was already so in 2024. The date is phase 1 of the redesign |
| RegUp and RegDn since 2026-12-01 | [M11][m11] Rev. 138 §3 | corrected | Row added |
| Regulation price covers forgone profit, LOC credits | [M11][m11] §3.6; [M28][m28] §4.2, §6, §7, §19 | confirmed | |
| NYISO West spin = SP1 + SP2 + SP3 | [MST][mst] §15.4.5.1, §15.4.6.1 | corrected | The section was given as 15.4.4.3, which holds the cascading rule |
| ISO-NE cascade and opportunity cost price | [MR1][mr1] III.2.7A(b), (c) | confirmed | |
| SPP 50 MW shortage example at \$1,100 | [SPP Protocols 121][spp] §4.1.5(2)(a) | confirmed | |
| ERCOT: every ISO has it, "incontrovertible" | [ERCOT 2025 SOM][ersom] PDF pp. 147, 160 | confirmed | The formula stays labelled as the standard form |
| ERCOT curves and cap; "the protocol text could not be read" | [Protocols Section 4][enp4] 4.4.12; [Section 6][enp6] 6.5.7.3(14)(d) † | corrected | Rule text cited, cap added |
| "ASDC review heads the priority list" | [2026 biennial report][ebien] PDF p. 11 † | corrected | Replaced by the PUCT decision of 2026-08-20 |
| ISO-NE DASI from 2025-03-01, four products, call option | [EMM 2025][emm] PDF p. 52 | confirmed | |
| Shortage intervals | [IMM Q3 2026 Sec. 3][q3s3] | corrected | January to September: 3,342 short, 345 priced, 36 days, 10.3% |
| 18 CFR 35.28(g)(1)(iv)(A) wording | [eCFR][cfr] | confirmed | |
| MISO prices of 2026-10-30 | [day-ahead file][mda]; [real-time final file][mrt] | corrected | Values hold. The prelim file is gone, so the column is now "final" |
| Data field names, ERCOT product IDs, SPP columns | [gridstatus][gsp]; [ERCOT API notes][erel]; [SPP Data Guide][sppdg] | corrected | ERCOT IDs and SPP columns added. Secondary names are labelled |

† Read on 2026-12-28 by a cloud session of ours; see `ercot-kitlik`.

## `regulasyon-diger`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Two-part payment rule | [18 CFR 35.28][cfr] (g)(8); [Order 755][o755] 76 FR 67270, 67285 | confirmed | |
| NYISO capacity and movement prices | [MST][mst] §15.3.4.1, §15.3.5.1 | confirmed | |
| NYISO settlement, K_PI, PSF, 1.1 charge, S/3600 | [MST][mst] §15.3.5.2, §15.3.5.4.1, §15.3.5.4.2 | confirmed | The balancing formula has no duration factor; the lesson says ours is a reading |
| NYISO energy payment, LESR | [MST][mst] §15.3.6.1 | confirmed | |
| NYISO regulation demand curve 25 / 525 / 775 | [MST][mst] §15.3.7 | confirmed | |
| NYISO example, table, 35 MW case, quiz 1 | recomputed | confirmed | |
| MISO offer, factor f, x12, 0 to 500 range | [BPM-002 r27][b2] §4.2.3.2.2 | confirmed | Revision updated |
| MISO MCP sum, mileage MCP real-time only, highest cleared offer | [BPM-002 r27][b2] §5.2.3 | confirmed | |
| MISO regulating curves in the scarcity table | [Schedule 28][s28] IV, V (46.0.0) | corrected | One \$98 step for any Regulating plus Spinning shortage since 2026-08-04; the \$65 step is gone. [BPM-002 r27][b2] still prints it |
| MISO capacity, mileage amounts, sign, no /12 on mileage | [MS-OP-029 r61][b5] §D.18 | confirmed | Revision updated from r59 |
| MISO mileage volumes, test, tolerance, ratio window | [MS-OP-031 r51][b5] §D.9.4 to §D.9.17 | confirmed | Revision updated from r48 |
| FOLLOW_PER and the interval penalty | [MS-OP-031 r51][b5] §D.9.8, §D.9.16 | corrected | The ratio applies only to a failed interval; a pass gives 1 |
| Hourly flag takes back only mileage | [MS-OP-029 r61][b5] §D.24.2 | corrected | It also takes back the net capacity credit and adds a charge on injection. Case A: 794.30 more, 0.00 left |
| "We did not read who the pool is allocated to" | [MS-OP-029 r61][b5] §D.13, §D.13.9, §D.13.12, §D.21 | corrected | Load ratio share, exports included; undeployed charge and make-whole by Reserve Zone load |
| MISO example, cases A and B, test, quiz 2 and 3 | recomputed | confirmed | |
| MISO prices 18.98, 15.47, 0.99 | [day-ahead file][mda]; [real-time final file][mrt], HE 1 | confirmed | Prelim file gone; source and labels changed to final |
| Final file "returned 404"; prelim alone "not settlement quality" | [MISO files][mrt] | corrected | Final opens and has the same header note |
| Offer files 90 days late | HEAD of `asm_da_co`, `asm_rt_co` | confirmed | Newest on 2026-12-28: 2026-09-29 |
| SPP two products, price sums, mileage MCP queue | [SPP Protocols 121][spp] §4.5.3.2(2), (3), (4) | confirmed | |
| SPP offers, 500 cap, mileage floor zero | [SPP Protocols 121][spp] §4.2.2.1.2, §8.2.5 | confirmed | |
| SPP mileage factor | [SPP Protocols 121][spp] §4.2.2.1.4 | corrected | It is computed from the ramped setpoint, not telemetry |
| SPP measurement, two Protocols examples | [SPP Protocols 121][spp] §4.5.5 | confirmed | |
| SPP settlement, tolerance test, sign, /12 on both | [SPP Guide 3.1][sppg] §2.6.4, §2.7.4 | confirmed | |
| SPP mileage make-whole | [SPP Guide 3.1][sppg] §2.7.27, §2.7.28 | confirmed | |
| SPP scarcity price, factors 1 to 5, 600 | [SPP Protocols 121][spp] §4.1.5, §4.1.5.2, §4.1.5.3 | confirmed | |
| SPP settlement table, quiz 4 and 5 | recomputed | confirmed | |
| SPP Regulation Mileage Operating Tolerance, assumed 10% | [Attachment AE][ae11] §1.1 R, page 4 | corrected | It is 5%. Example table, threshold (13.3) and quiz 4 recomputed; the quiz answer stays 0.32 |
| SPP column names "not read" | [SPP Data Guide v36][sppdg], sample files | corrected | Names added |
| PJM column | [M11][m11] Rev. 138 §3; [M28][m28] Rev. 105 §4 | confirmed | Same as lesson `regulasyon-pjm` |
| ISO-NE and CAISO rules "could not be read" | | corrected | Now a plain scope statement |
| NYISO dataset columns | mis.nyiso.com | could not check | Names from [gridstatus][gsn], labelled secondary |

## `rezerv-egrileri`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| FERC shortage pricing trigger | [18 CFR 35.28][cfr] (g)(1)(iv)(A) | confirmed | |
| 70 MISO shortage intervals in 2025; two at \$10,000 in winter 2026 | [IMM 2025 report][msom] PDF p. 30; [IMM Winter 2026][imw] PDF p. 5 | confirmed | |
| MISO ORDC between the MSSC and the requirement | [Schedule 28][s28] III (46.0.0) | corrected | Flat \$600; LOLP does not enter there. The lesson took max(\$600, 35,000 × LOLP) |
| MISO ORDC below the MSSC, \$1,100 floor, \$6,000 cap | [Schedule 28][s28] III; [BPM-002 r27][b2] §5.2.1 | confirmed | |
| "The LOLP table is in Schedule 28" | [Schedule 28][s28] III; [MISO filing][f2705] PDF p. 18 | corrected | No table in the tariff; the filing charts it. Values read off the chart are given as approximate |
| MISO Regulating + Spinning curve | [Schedule 28][s28] V; [196 FERC ¶ 61,099][o61099] P 1 | corrected | One \$98 step since 2026-08-04; was \$65 and \$98 |
| MISO Up Ramp curve | [Schedule 28][s28] VI; [196 FERC ¶ 61,099][o61099] P 1 | corrected | \$5 to \$96 since 2026-08-04; was \$5 |
| MISO Short-Term Reserve curve | [Schedule 28][s28] VIII | corrected | Six steps, \$500 to \$100; was one \$100 step |
| MISO Regulating Reserve and Down Ramp curves | [Schedule 28][s28] IV, VII | confirmed | Down Ramp at \$0 added |
| MISO price sums, products G and D | [BPM-002 r27][b2] §5.2.3 | confirmed | |
| Pricing VOLL \$10,000, System VOLL \$35,000, \$36,888, circuit breakers | [BPM-002 r27][b2] §5.2.1 | confirmed | |
| MISO energy offer cap | [BPM-002 r27][b2] §4.2.4, PDF p. 119 | corrected | \$1,000, or up to \$2,000 if verified; the table said only "hard cap" |
| MISO payment and cost distribution, ELMP | [MS-OP-029 r61][b5] §D.18 to §D.23; [BPM-002 r27][b2] §5.2 | confirmed | Revision updated from r59 |
| Errors in BPM-002 | [BPM-002 r27][b2] §5.2, §5.2.2.1, Att. D §7.3.7 | corrected | Both old ones remain in r27; the stale \$65 and Up Ramp prices added |
| MISO published example, 1,117 | [BPM-002 r27][b2] §5.2.5.2; HiGHS | confirmed | |
| MISO curve shape example and crossovers | recomputed | corrected | MSSC set to 2,112 MW (88 percent, as in Exhibit 5-2). The \$1,100 floor now binds from 2,112 to 1,674.2 MW |
| MISO cascade example | recomputed | corrected | RS 65 to 98: 1,871 and 1,771 |
| Quizzes 1, 4, 5 | recomputed | corrected | Quiz 1 inputs changed to 2,112 and 2,000 MW; answers unchanged |
| "Only market" statements on VOLL and uncertainty | not a claim any source supports | corrected | Now limited to the three markets of the lesson |
| NYISO price sums and substitution | [MST][mst] §15.4.4.3, §15.4.5.1 | confirmed | |
| NYISO reserve curves, all rows | [MST][mst] §15.4.7 | confirmed | |
| NYISO regulation curve | [MST][mst] §15.3.7 | confirmed | |
| Uncertainty reserves: 95 percent rule | [MST][mst] §15.4 (PDF pp. 487-488) | confirmed | |
| Uncertainty reserves: status | [MST][mst] §2.21; [NYISO filing letter][nyunc] IV | corrected | Was "could not be confirmed". The definition is effective 2026-09-16 |
| Scarcity Reserve Requirements, balancing | [MST][mst] §15.4.6.1.1, §15.4.6.2, §15.4.6.3 | confirmed | Payment sentence made exact |
| 1,310 and 2,620 MW; raise the curves; Dynamic Reserves 2028 | [NYISO 2025 report][nysom] PDF pp. 21, 23, 85, 324 | confirmed | Page numbers corrected in the source list |
| \$4,000 to \$12,000 against \$750 to \$3,000 | [NYISO 2025 report][nysom] PDF p. 23 | confirmed | Long quote replaced by our words |
| ISO-NE rate cut | [ER26-3047-000][o3047] P 1 | confirmed | \$9,337 to \$3,500/MWh on 2026-09-01; figures added |
| NYISO example, threshold effect, quiz 2 | recomputed | confirmed | |
| SPP contingency factors, regulation factors, base price | [Protocols 121][spp] §4.1.5, §4.1.5.2, §4.1.5.3 | confirmed | |
| SPP ramp and uncertainty levels | [Protocols 121][spp] §4.1.5(1)(d) to (f) | corrected | Prices are rounded to the nearest dollar; example values changed |
| SPP price sums | [Protocols 121][spp] §4.5.3.2 | confirmed | Was cited to v119 |
| SPP caps; dispatch wording pending | [Protocols 121][spp] §8.2.5; [Protocols 121a][spp121a] PDF p. 44 | confirmed | |
| SPP two areas since 2026-04-01 | [SPP RTO Expansion][sppx]; [Data Guide samples][sppdg] | confirmed | "Six curves in each area" is labelled as our reading |
| SPP shortage counts and prices 2025 | [SPP MMU 2025][sppmmu] PDF p. 107 | confirmed | Added; the source had no sentence in the lesson |
| SPP example and quiz 3 | recomputed | confirmed | |
| SPP sample curves | [Data Guide samples][sppdg] SCARCITY-DEMAND files | confirmed | "Test environment" replaced by what the dates show |
| CAISO general rule, 625 | [Harvey 2020][harvey] slides 4 to 7 | confirmed | Dated 2020 and labelled |
| CAISO tariff values and status | none open | could not check | Labelled in the lesson |
| MISO report values for 2026-10-30, access log | [ASM day-ahead][mda], [ASM real-time final][mrt] | confirmed | Prelim address replaced by the final file; same values |
| NYISO and CAISO dataset names | [gridstatus nyiso.py][gsn], caiso_constants.py | could not check | Secondary source; labelled |

## `talep-tarafi`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Two conditions for payment, cost allocation | [18 CFR 35.28][cfr] (g)(1)(v) | confirmed | |
| Monthly threshold, billing unit effect, elasticity of 1, dynamic study | [Order 745][o745] P 79 to 81, notes 161 to 163 (76 FR 16671) | confirmed | |
| FERC v. EPSA, date and holding | [No. 14-840][epsa] | confirmed | |
| Net benefit formula and its form in SPP | [SPP 2012][sppnbt]; [Attachment AE][ae39] §3.9 | confirmed | |
| Curve form, FAF, FAO 10 and 90 percent | [SPP 2012][sppnbt] slides 9, 11 | confirmed | Labelled: the split is only in the 2012 document |
| Unit of x "GW, SPP" | [SPP 2012][sppnbt] slide 11 | corrected | SPP uses MWh; GW is this lesson's choice |
| ISO-NE threshold formula, index rule, dates | [MR1][mr1] III.1.10.1A(e), (f) | confirmed | Offers below the threshold are not allowed; added |
| PJM six steps, 85 percent, coal mix, example direction | [M11 Rev. 138][m11] §10.3.4 | confirmed | |
| "SPP Attachment AE not read", posting date from 2012 only | [Attachment AE][ae39] §3.9 | corrected | Read on the public tariff viewer. The 15th is in the tariff text |
| SPP below the threshold | [Attachment AE][ae824] §8.5.24, §8.6.21; [Protocols 121][spp] §4.2.2.5.1(7), §4.2.2.5.2(6); [SPP filing 2025][spp25] PDF p. 5 | corrected | Was "not read". No threshold in the payment formula; offers may not be below it |
| SPP cost allocation | [Attachment AE][ae825] §8.5.25, §8.6.22 | confirmed | Added: spread over net withdrawals in the balancing authority area |
| MISO method, two "not read" cells | [Module C][modc] §38.7.1 | corrected | Regression on historical offers; fuel prices are variables |
| MISO offer floor for DRR Type I and II | [Module C][modc] §39.2.5, §39.2.5A | confirmed | Source moved from BPM-002 to the tariff |
| "MISO pays below the threshold and the LSE bears it" | [Module C][modc] §39.3.2C, §40.3.3.4; [BPM-026 r14][b26] §4.10; [MS-OP-029 r61][b5] §B.1, §D.25 | corrected | No energy credit below the threshold |
| MISO recovery from buyers in the Reserve Zones that benefit | [Module C][modc] §40.3.3.1 | confirmed | |
| NYISO threshold and payment rule | [MST][mst] §4.5.7.1, §4.5.7.2 | corrected | "Not cost-effective" replaced by the payment rule |
| "CAISO posting rule was not read" | [Order 745][o745] P 79 | corrected | Remark removed; caiso.com is closed, and P 79 sets the date for every ISO |
| PJM weekday CBL, exclusions, SAA | [OA][oa] Sch. 1 §3.3A.2, §3.3A.3 | confirmed | |
| Weekend and holiday CBL | [OA][oa] Sch. 1 §3.3A.2(b) | corrected | Saturdays and Sundays/holidays are separate day types |
| Name of the method; ranking over event hours; RRMSE 20 percent | [M11 Rev. 138][m11] §10.4.2, §10.2.5 | corrected | Name is in §10.4.2; the manual settles the ranking; 20 percent can be waived by PJM |
| PJM day-ahead credit and ratio share | [M28 Rev. 105][m28] §11.2.2 | confirmed | |
| Allocation set Z "above the threshold" | [OA][oa] Sch. 1 §3.3A.5; [M28 Rev. 105][m28] §11.2.2 | corrected | At or above; load-weighted hourly average |
| Settlement of deviations | [M28 Rev. 105][m28] §11.2.2 | corrected | Extra reduction is paid only in five-minute intervals at or above the threshold; loss adjustment named |
| "Rev. 136 and 137 were not compared" | [M11 Rev. 138][m11] revision history | corrected | Compared; the lesson's sections are current |
| PJM DR revenue | [2025 report][ma25] PDF p. 1; [Q3 2026][ma26] PDF pp. 1, 9, 14 | corrected | \$523.6 million, and \$577.7 million for nine months with 86.2 percent emergency |
| Nine DR days in 2026 | [Inside Lines][il]; event reports on the [PJM DR page][pjmdr] | confirmed | Reports list 25 Jan, 18-19 May, 2-3 Jul, 1 and 17 Sep, 13-14 Oct |
| MISO, almost 95 percent LMR | [IMM 2025 report][msom] PDF p. 22 | confirmed | |
| MISO LMR penalties from 2027-06-01 | [MISO workshop][mlmr] slides 3, 4 | confirmed | ER26-1882 added |
| FERC accepted them on 2026-10-23 | Utility Dive, 2026-10-28 | could not check | Secondary only; labelled in the lesson |
| ERCOT 505 loads, 10,550 MW, 1,480 MW | [ERCOT 2025 report][ersom] PDF pp. 59, 65 | confirmed | |
| SPP threshold series | [SPP Jan 2027 file][spp27] | corrected | Moved to Jan 2026 to Jan 2027; \$55.56 for January |
| PJM threshold series | [PJM results file][pjmnb] | confirmed | Added |
| ISO-NE file: 1,207 locations, 20 DR zones | `WW_DALMP_ISO_20261001.csv` | confirmed | Counted in code from the copy read earlier |
| Data Miner feed columns | [gridstatus pjm.py][gsp] | confirmed | Field names from the query code |
| Examples 1, 2, 3, 5, 6 and all quizzes | recomputed | corrected | Numbers unchanged; the MISO \$250 sentence in example 6 and one quiz 3 sentence were wrong |

[m11]: https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf
[m28]: https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf
[oa]: https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf
[mr1]: https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf
[mr13]: https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf
[mst]: https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf
[s28]: https://docs.misoenergy.org/miso12-legalcontent/Schedule_28_-_Demand_Curves_for_Operating_Reserve_and_Regulating_Reserve.pdf
[modc]: https://docs.misoenergy.org/miso12-legalcontent/Module_C_-_Energy_and_Operating_Reserve_Markets.pdf
[b2]: https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip
[b5]: https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip
[b26]: https://cdn.misoenergy.org/BPM-026%20Demand%20Response49596.zip
[spp]: https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip
[ae39]: https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/12255.pdf
[ae11]: https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/11933.pdf
[enp4]: https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx
[enp2]: https://www.ercot.com/files/docs/2024/06/28/02-120126_Nodal.docx
[enp6]: https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx
[eaor]: https://www.ercot.com/files/docs/2025/09/22/Aggregate-Operating-Reserve-Demand-Curve-AORDC-Regression-Fit-Parameters-for-RTC-B-Go-Live.xlsx
[etool]: https://www.ercot.com/files/docs/2025/10/08/Ancillary-Service-Demand-Curve-ASDC-Generator-and-Visualization-Tool.xlsm
[ebien]: https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf
[en1269]: https://www.ercot.com/files/docs/2025/05/19/1269NPRR-18-PUCT-Report-051525.docx
[en1309]: https://www.ercot.com/files/docs/2026/07/11/1309NPRR-35-PUCT-Report-070926.docx
[cfr]: https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28
[lmpp]: https://www.pjm.com/-/media/DotCom/markets-ops/energy/real-time/reserve-shortage-pricing-paper.pdf
[q3s3]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec3.pdf
[q3s10]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec10.pdf
[o831]: https://www.govinfo.gov/content/pkg/FR-2016-12-05/pdf/2016-28320.pdf
[primer]: https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf
[o3047]: https://www.iso-ne.com/static-assets/documents/100038/er26-3047-000.pdf
[o3176]: https://www.iso-ne.com/static-assets/documents/100039/er26-3176-000.pdf
[o105]: https://www.iso-ne.com/static-assets/documents/100030/er26-105-000.pdf
[mr1a]: https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_a.pdf
[imma]: https://www.iso-ne.com/static-assets/documents/100036/imm_assessment_of_da_ancillary_services_market.pdf
[emmc]: https://www.potomaceconomics.com/wp-content/uploads/2026/08/EMM-Comments-on-DAAS-Reforms_8-06-2026.pdf
[emm]: https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf
[nysom]: https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf
[ersom]: https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
[dmrn]: https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx
[ebc]: https://lmpmarketdesign.com/papers/Back_Cast_of_Interim_Solution_B_Improve_Real_Time_Scarcity_Pricing_Whitepaper.pdf
[hp17]: https://lmpmarketdesign.com/papers/Hogan_Pope_ERCOT_050917.pdf
[er21]: https://www.potomaceconomics.com/wp-content/uploads/2022/05/2021-State-of-the-Market-Report.pdf
[er23]: https://www.potomaceconomics.com/wp-content/uploads/2024/05/2023-State-of-the-Market-Report_Final.pdf
[erel]: https://developer.ercot.com/applications/pubapi/relnotes/
[pod]: https://www.texasenergyandpower.com/p/the-secret-rules-behind-ercot-prices
[tac]: https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509
[ei1290]: https://www.ercot.com/mktrules/issues/NPRR1290
[ei1323]: https://www.ercot.com/mktrules/issues/NPRR1323
[ep323]: https://www.ercot.com/mp/data-products/data-product-details?id=NP6-323-CD
[ep212]: https://www.ercot.com/mp/data-products/data-product-details?id=NP4-212-CD
[ep412]: https://www.ercot.com/mp/data-products/data-product-details?id=NP4-412-CD
[espec]: https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json
[s24]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2024/2024-som-pjm-sec10.pdf
[mda]: https://docs.misoenergy.org/marketreports/20261030_asm_expost_damcp.csv
[mrt]: https://docs.misoenergy.org/marketreports/20261030_asm_rtmcp_final.csv
[gsp]: https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/pjm.py
[sppdg]: https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip
[o755]: https://www.govinfo.gov/content/pkg/FR-2011-10-31/pdf/2011-27622.pdf
[sppg]: https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip
[gsn]: https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py
[msom]: https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf
[imw]: https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf
[f2705]: https://cdn.misoenergy.org/2026-06-01%20Docket%20No.%20ER26-2705-000761282.pdf
[o61099]: https://cdn.misoenergy.org/2026-08-03_196%20FERC%20%C2%B6%2061,099_Docket%20No.%20ER26-2705-000772634.pdf
[nyunc]: https://nyisoviewer.etariff.biz/viewerdoclibrary/Filing/Filing5304/Attachments/20250418_NYISOFlgLtr_UncrtntyRsrvs.pdf
[spp121a]: https://www.spp.org/Documents/78245/Integrated%20Marketplace%20Protocols%20121a.zip
[sppx]: https://www.spp.org/western-services/rto-expansion/
[sppmmu]: https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf
[harvey]: https://lmpmarketdesign.com/papers/ScarcityPricingBackgroundDiscussionHarvey-Presentation-Dec11_2020.pdf
[o745]: https://www.govinfo.gov/content/pkg/FR-2011-03-24/pdf/2011-6490.pdf
[epsa]: https://www.law.cornell.edu/supremecourt/text/14-840
[sppnbt]: https://www.spp.org/documents/31617/Net%20Benefits%20Test%20Documentation%20and%20History.pdf
[ae824]: https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/12256.pdf
[spp25]: https://spp.org/documents/75298/20251114_third%20compliance%20filing%20-%20order%20no.%202222%20compliance%20filing_er22-1697-004.pdf
[ae825]: https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/12257.pdf
[ma25]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec6.pdf
[ma26]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec6.pdf
[il]: https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/
[pjmdr]: https://www.pjm.com/markets-and-operations/demand-response
[mlmr]: https://cdn.misoenergy.org/20260824%20DR%20and%20LMR%20Reforms%20Workshop%20Presentation_UPDATED777023.pdf
[spp27]: https://www.spp.org/documents/78557/Net%20Benefit%20Test%20Results%20Summary_All_hours_Jan2027.docx
[pjmnb]: https://www.pjm.com/-/media/DotCom/markets-ops/demand-response/net-benefits/net-benefits-historical-results.csv
