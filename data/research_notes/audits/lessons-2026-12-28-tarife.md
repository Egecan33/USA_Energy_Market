# Audit: track `tarife`, six lessons checked against primary documents

Audited 2026-12-28. Lessons: `gelir-gereksinimi`, `iletim-bedeli`, `karbon-fiyati`, `lcoe`, `net-metering`, `perakende-fatura`, English and Turkish. The other three lessons of the track are in `lessons-2026-12-28-tarife-2.md`.

## Method

Each document was downloaded on 2026-12-28 and read from its own text; tables printed as images were read from the rendered page. Every worked example, table and quiz answer was run again in Python, and the net billing battery example was solved again with HiGHS. "Corrected" means that the source did not support the lesson or that the fact had changed; both languages were edited. "Could not check" means that no primary text was opened. "Added" marks a new fact with its source. Page numbers are PDF pages unless a row says otherwise.

## Limits

- `ercot.com`, `caiso.com`, `nyiso.com`, `ferc.gov`, `puc.texas.gov`, `fpl.com`, `pge.com`, `sdge.com` and `nrgcleanpower.com` returned 403 on 2026-12-28. The CPUC and SCE sites did not resolve. Nothing was done to get around this.
- FPL's 2026 sheets were read from the primary text on 2026-11-01 and are cited that way.
- 12CP (Project 58000): T&D World reports that the PUCT adopted it on 2026-12-17. No official text was found on ercot.com on 2026-12-28 (checked in a separate session that could open the site) or in the Texas Register issues of 2026-12-18 and 2026-12-25, and the PUCT order was not read. The lessons give the method as proposed. The page numbers of the [37-page proposal][pfp] come from that session; its text was read here in the [Texas Register copy][txreg], which numbers the start rule §25.192(l)(1) where the PUCT file has (j).
- CPUC Decision 22-12-056 was read only as the Court of Appeal describes it.

## Result

| Lesson | Confirmed | Corrected | Added | Could not check | Status |
|---|---:|---:|---:|---:|---|
| `gelir-gereksinimi` | 14 | 9 | 0 | 1 | draft to verified |
| `iletim-bedeli` | 11 | 8 | 0 | 1 | draft to verified |
| `karbon-fiyati` | 8 | 10 | 0 | 1 | draft to verified |
| `lcoe` | 13 | 7 | 0 | 0 | draft to verified |
| `net-metering` | 15 | 5 | 2 | 1 | draft to verified |
| `perakende-fatura` | 15 | 12 | 0 | 1 | draft to verified |

## Main sources and revisions

| Source | Revision or date |
|---|---|
| [PJM Manual 11][m11] | Rev. 138, effective 2026-12-01 |
| [PJM Manual 15][m15] | Rev. 50, effective 2026-12-01 |
| [PJM Manual 18][m186] | Rev. 63, effective 2026-09-24 |
| [PJM Manual 19][m196] | Rev. 39, effective 2026-06-30 |
| [PJM Manual 27][m27] | Rev. 103, effective 2025-07-23 |
| [PJM NITS rate table][nits26] | 2026-01-01 |
| [PJM third incremental auction results][ia3] | 2026/2027 delivery year |
| [MISO BPM-002][bpm2] | r27, effective 2026-09-30 |
| [SPP Marketplace Protocols][spp121] | Version 121, 2026-11-03 |
| [AEP Texas tariff][aeptx] | Book of 2026-11-06 |
| [TEP Rider-14][r14] | Effective 2026-12-01, ACC Decision 82251 |
| [52 Pa. Code § 75.13][pa] | Current through 2026-10-03 |
| [EIA-861][e861z] | Final 2025 data, 2026-10-07 |
| [EIA Electric Power Monthly][epm53] | 2026-12-22, data for October 2026 |
| [EIA STEO][steo] | December 2026 |

## `gelir-gereksinimi`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| RR, rate base, R, T and CIT formulas; 13-month averages except ADIT; one-eighth CWC | [H-26 template][h26] p.1-5, lines 12-35, 34-35, note R | confirmed | |
| Example A inputs and all filed results | [H-26 template][h26] p.1-4 | confirmed | Recomputed; the \$159 gap is rounding of the 2.95% debt cost |
| Basic identity, test year, rate base, capital structure, nine-month illustration | [RAP guide][rap] Fig. 8-1, pp.49-56 | confirmed | |
| "Vary widely" and "little guidance" on class allocation | [RAP guide][rap] p.49 note 45 | corrected | That note is about splitting gas and electric costs. Class allocation is chapter 9, pp.61-64; text and pages changed, and the "NARUC not read" remark is gone |
| AFUDC formulas and terms | [18 CFR 101][usoa] EPI 3(17)(a) | confirmed | $W$ also adds nuclear fuel in process and leaves out asset retirement costs; added |
| AFUDC data location | [18 CFR 101][usoa] accounts 107, 419.1, 432 | corrected | Replaced a "not read" remark |
| *Bluefield*, *Hope*, *Duquesne* holdings | [262 U.S. 679][blue], [320 U.S. 591][hope], [488 U.S. 299][duq] | confirmed | |
| National ROE averages of 9.84%, 9.74%, 9.75% | S&P page, 403 | corrected | They rested on a search summary. Replaced by 2021-2025 regional averages from [LBNL][lbnl] slide 64 (read from the page image) |
| MISO base ROE 9.98% for 12.38%; D.C. Circuit 2026-06-05 | [No. 25-1045][cadc] pp.1, 3, 35 | confirmed | |
| New England base ROE | [NEPOOL counsel memo][n594] pp.1-3; [NEPOOL report][nlit] p.20 | corrected | Order date is 2026-03-19. Added the rehearing order of 2026-09-24 and the 2026-06-29 order that suspended the 11.39% base until 2026-11-30. The FERC orders themselves were not opened |
| California December 2025 decision | Utility Dive 2025-12-19 | could not check | `cpuc.ca.gov` does not resolve. Stays labelled secondary |
| SMECO stated rate \$17,086,212 since 2018-05-01 | [Attachment H-9C][h9c] | confirmed | |
| ERCOT cost of service, no formula rate | [16 TAC 25.192][t192] (c), (h) | corrected | Was cited to a proposal. Now the rule in force; two interim updates a year added |
| FPL \$10.52 on Sheet 8.201 | Research note 15, read 2026-11-01 | confirmed | `fpl.com` answers 403 today; the lesson gives the read date |
| PG&E Base Services Charge \$24.15 | none | corrected | Search summary only; removed from this lesson |
| \$23.1 billion requested, "28 states", 58% approved | Utility Dive Q3 2026; T&D World H1 2026 | corrected | The article has no count of states; removed |
| Vogtle and "de facto lenders" | Utility Dive 2025-12-05 | corrected | Two different critics: the Manhattan Institute brief and Mark Christie, the latter on transmission |
| AEP on rider and CWIP recovery | [AEP Q3 2026][aep] p.26 | confirmed | |
| I&M authorized 9.85%, earned 12.6% | Utility Dive 2026-07-16 | confirmed | Labelled secondary |
| Form 1 filing duty, April 18, exemptions | [18 CFR 141.1][f1] | confirmed | |
| PUDL covers 1994 to 2025, DBF to 2020, XBRL from 2021 | [PUDL docs][pudl] | confirmed | |
| EIA-861 final 2025 data, 2026-10-07 | [EIA-861][e861] | confirmed | |
| EIA average prices | [EPM 5.3][e53] (2026-12-22); [EIA][epr] | corrected | Year to date moved from August to October: 18.22, 14.07, 9.14. 2025 figures confirmed |
| Examples B to E, regulatory lag, quiz | Python | confirmed | Every figure reproduces |

## `iletim-bedeli`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Formula-rate chain, divisors 12, 52, 260, 365, 4,160, 8,760 | [H-26 template][h26] p.1 lines 1-26 | confirmed | $RC$ and $PPA$ are zero, so the \$828,011 is all true-up; the "breakdown we have" remark is gone |
| True-up formula, two years at quarterly compounding | [H-26 template][h26] Attachments 3, 6, 6a | corrected | The lesson called it an approximation. The attachment was read: 6.5 months simple, 12 months simple, then 12 level payments at the 17-month average rate. New formula, new Example 2 (the real 2025 true-up, 828,010 against 828,011 filed) and new quiz 2 |
| FERC interest rate rule, quarterly compounding for refunds | [18 CFR 35.19a][i3519] (a)(2)(iii)(A), (B) | confirmed | Rates recomputed from [FRED][mprime]: Q4 2026 6.75%, Q1 2027 6.96%. They match the 2026 rates in Attachment 6a |
| AEP zone rate \$60,050.97 and requirement \$1,438,572,318 | [PJM NITS table, 2026-01-01][nits26] | corrected | That is one owner's part. The zone total is \$3,292,129,177 and the rate \$138,848.55/MW-year. The \$1,438,572,318 in the AEP summary does not divide to the rate; PJM and AEP's 2027 filing give \$1,423,820,533. Intro, quiz 1, Examples 4 and 5 changed |
| "Implied NSPL 23,955.9 MW" and the unexplained gap to 23,710 | [NSPL 2026][nspl26] | corrected | The published NSPL is 23,710.2 MW; the gap came from the wrong requirement |
| 2027 NSPL and 2027 AEP filings | [NSPL 2027][nspl27]; [OpCos][op27], [TransCos][tr27], [AMPT][am27] | corrected | Added, labelled as our own sum |
| NITS charge, scaling factor, offset, NSPL calendar | [Manual 27][m27] rev. 103 §5.2-5.3 | confirmed | Credits are monthly, not daily; fixed |
| Regional charges by NSPL share | [Manual 27][m27] §10.3 | confirmed | |
| FE South rates | [ATRR summary][fes] lines 1-12, [cover letter][fel] | corrected | Off-peak day is 1/7 of the week, \$53.68, not \$53.53. The "not compared" rows now match. The figures are the actual 2025 requirement, not the billed one |
| 7,677.0 MW divisor | [ATRR summary][fes] line 6, note B | corrected | Average of 12 monthly peaks; the "did not trace" remark is gone |
| SMECO stated rate | [Filing][smeco]; [H-9C][h9c] | confirmed | |
| DFAX rules, 50/50, \$5 million, 0.01 threshold, absolute shares | [Manual 14B][m14b] rev. 59 Att. A, printed pp.64-67 | confirmed | Checked against the manual's own five-zone table |
| ISO-NE monthly network load, storage exception | [OATT II][isoo] II.21.1-II.21.3 | confirmed | |
| ERCOT 4CP, 15-minute | [16 TAC 25.192][t192]; [AEP Texas tariff][aeptx] | confirmed | |
| ERCOT 12CP "adoption could not be confirmed" | [T&D World][tdw] | corrected | T&D World reports the adoption on 2026-12-17. No official text found and order not read; the lesson gives the method as proposed, §25.192(b)(2)-(4) and (j) of the [proposal][pfp] |
| Order 1920, 1920-A periods | [89 FR 49280][o1920]; [89 FR 97174][o1920a] | confirmed | |
| PJM cost allocation filing | [FERC notice of 2026-12-09][fernot]; [joint motion][rm21] | corrected | Filed 2026-11-19 as ER27-575-000 with two proposals; comments to 2027-02-17 |
| Fourth Circuit case still open | [Joint motion][rm21] note 5 | could not check | Argued 2026-09-15; no decision found. The lesson says so |
| OASIS retention, Form 1 date | [18 CFR 37.7][c377] (b); [18 CFR 141.1][c141] | confirmed | |
| Examples 1-7 and quiz arithmetic | Python | confirmed | Every remaining figure reproduces |

## `karbon-fiyati`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Adder, offer, switching price, $\Delta LMP$ lines | [Manual 15][m15] rev. 50 (2026-12-01) §2.2.3, §2.2.5, §2.3.2; [EIA factors][eiaco2] | confirmed | The manual moved from rev. 48; §2.2.5 (adder needs an approved Fuel Cost Policy) added. $\Delta LMP$ stays labelled as an approximation |
| Latest RGGI price \$37.65 | [Auction 74 release][a74] | corrected | \$38.52 on 2026-12-02, 26,132,163 sold, no CCR. Every example, table and quiz 2 recomputed |
| "By June the CCR was exhausted" | [RGGI price table][rgt]; [Q3 2026 monitor report][rq3] note 1 | corrected | Virginia's return added 1,148,000 CCR allowances, sold in September |
| 2026 cap 90,012,784, CCR \$18.22, ECR \$8.41, 50% interim rule, 25 MW | [RGGI elements][rge]; [Q3 2026 monitor report][rq3] | confirmed | Added: the cap counts Virginia for half a year (11,480,000), which is why 2027 looks flat |
| 2027 cap, two CCR tiers, \$9.00 reserve, 2033 cap | [Program Review][rpr] | corrected | Numbers confirmed; "offsets go away" is now "no new offset allowances" |
| Q2 2026 range and futures above \$29.25 | [Q2 2026 monitor report][rq2] | confirmed | Q3 path (near \$40) added |
| PJM changed Dominion's CONE and VRR for Virginia | [2029/30 parameters][pjmp], revision notes | corrected | The note is dated 2026-10-27, not 10-26 |
| Pennsylvania left | WHYY | confirmed | Secondary source, labelled in the list |
| California price \$32.48, consignment \$701.99 million | [Auction 49 results][c49]; [proceeds report][c49p] | corrected | \$32.88 on 2026-11-18; \$718,197,149.52 over 21,842,979 allowances, 44.3% of current sales |
| Reserve sale at 60% of the lowest tier, \$39.19 | [Final Regulation Order][cfro] §95913; [cost containment page][ccc] | corrected | 80% since 2026-09-01, so \$52.25 |
| 2026 tier prices and ceiling | [Cost containment page][ccc] | confirmed | 2027 values added, with the [2027 reserve price notice][c27] |
| First deliverer formula, 0.428, 1.02 | [Final Regulation Order][cfro] §95852(b)(1); [reporting rule][mrr] §95111(b)(1), (2) | corrected | The Cornell copies are replaced by CARB's 2026 texts. The storage loss factor $ELF$ is new and was missing |
| \$10 billion bill credit, 80%, 400 facilities, 2045 | [CARB fact sheet][cfs]; CARB pages in the lesson | confirmed | The \$10 billion sits in the fact sheet, not in the page cited before |
| Washington \$39.50, ceiling \$80 | [Auction 16 summary][w16]; [2027 notice][w27] | corrected | \$34.87 on 2026-12-02; the ceiling is \$80 in 2026 and 2027 |
| ISO-NE spark spread check | [IMM 2025 report][imm] Table 4-2, Table 1-1 | confirmed | All six heat rates give \$1.310/MMBtu. The monitor's own simulated price effect (about \$9/MWh) added |
| NYISO monitor sentence | [2025 State of the Market][nysom] p.5, note 12 | corrected | Uses 118 lb/MMBtu and \$1.34/MMBtu, so the implied heat rate is 7.46, not 7.45 |
| LMP = MCE + MCC + MCL + MGHG "not tested" | Live test 2026-11-02, recorded in `caiso-bati-veri`; [BPA EIM 101][bpaeim] pp.87-88 | corrected | Held on 241,400 node-hours |
| What MGHG measures | CAISO tariff | could not check | caiso.com is closed. Labelled, with BPA's description and an op-ed |
| All arithmetic and quiz answers | Python | confirmed | |

## `lcoe`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| LCOE, FCR, CRF, ProFinFactor, PVD and PTC formulas | [ATB 2025][atb] | confirmed | The lesson cited the 2024 edition; the formulas are the same in 2025, which also calls the result real and before-tax |
| Basis cut of half the ITC, also after a sale | [26 USC 50][c50] (c)(3); [26 USC 6418][c6418] (b), (g)(3) | confirmed | Section 50 was not cited before |
| 45Y amount 3.1¢ and 0.6¢, factor 128.986 / 62.707 | [91 FR 56942][fr45y] | confirmed | |
| 30% rate, wind and solar cutoff, 100/75/50 phase-out, storage exception | [26 USC 45Y][c45y] (d); [26 USC 48E][c48e] (a), (e); [P.L. 119-21][pl] Sec. 70512, 70513 | confirmed | |
| "14-month window" | Same | corrected | 12 months from the end of December 2026 |
| Four-calendar-year continuity safe harbor | [Notice 2025-42][n42] Sec. 4.04 | confirmed | |
| 5-year class "rests on a reading" | [26 USC 168][c168] (e)(3)(B)(viii), (k)(1)-(2); [P.L. 119-21][pl] Sec. 70301, 70509 | corrected | Clause (viii) is still there. Added the 100% first-year deduction and its result, \$50.23 |
| Lazard ranges, WACC table, method, wind low case | [Lazard v19][laz] pp.7, 8, 11, 16, 17, 25-28 | confirmed | Pages 8 and 17 were checked as images. The immediate use of tax losses is Lazard's own note 3, not our inference |
| Lazard's low ends with credits: \$11, \$27, \$16 | [Lazard v19][laz] p.8 note 1 | corrected | They include a bonus adder. The lesson put the whole gap on tax equity; quiz 4 fixed too |
| PJM monitor's \$215 wind and \$124 solar are "unsubsidized" | [2025 State of the Market][som25] Table 7-6, 7-7, notes 20-22 | corrected | They include a 30% ITC. Also nominal, 50/50 debt and equity, 7% debt, 100% bonus depreciation |
| "No PJM zone" recovered new wind cost | [2025 State of the Market][som25] p.421 | corrected | No zone the monitor analyzed |
| New CC heat rate 6,369 and \$3.52/MWh | [Q3 2026 State of the Market][som26] Table 7-3 | confirmed | Moved from the Q2 report, same values |
| Solar LCOE, PPA, value, capacity factors | [LBNL solar 2026][lbs] | confirmed | The \$41 value includes capacity |
| Wind value and LCOE by region | [LBNL wind 2026][lbw] pp.63, 68 | corrected | The two page numbers were swapped |
| 35% of ERCOT capacity offered at \$0 or less | [ERCOT 2025 SOM][ercsom] PDF p.31 | confirmed | |
| Offer floors | [ISO-NE Section I][isoi] I.2.2; [BPM-002][bpm2] rev. 27 p.96; [SPP Protocols 121][spp121] §8.2.5; [NYISO MST][mst] §21; [Manual 11][m11] rev. 138 | confirmed | Revisions updated. The PJM row now claims only what Manual 11 shows |
| Break-even "about 29%" from another calculation | None | corrected | Removed; replaced by our own 22.3% at the Crux average sale prices |
| Credit sale prices \$0.913 and \$0.930 | [Crux mid-year 2026][crux] | confirmed | Secondary, labelled |
| Negative offer formula | None | confirmed | Labelled as our own cost logic |
| Examples 1-4, both sensitivity tables, quizzes | Python, both solution routes | confirmed | Every figure reproduces |

## `net-metering`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Net metering bill formula | [52 Pa. Code § 75.13][pa] (d); [TEP Rider-4][r4] | confirmed | The lesson had no tariff text before; both are now cited |
| Net billing formula | [TEP Rider-14][r14]; [Court of Appeal opinion][ca] pp. 6-7 | confirmed | CPUC Decision 22-12-056 and Schedule NBT were not read; the lesson says so |
| What happens to excess credit | [52 Pa. Code § 75.13][pa] (d)-(e); [TEP Rider-14][r14] | corrected | "Was not read" replaced by the two rules |
| "Substantial subsidy" is the court's phrase | [Opinion][ca] pp. 1, 4 | corrected | It is the Senate analysis, quoted by the court |
| Seven avoided cost components, glide path and who gets the higher adder | [Opinion][ca] pp. 7-8 | confirmed | "Tribal customers" now names California Indian country |
| Old tariff paid 3.8 to 5.4 times the benefit | [Opinion][ca] p. 6 | added | |
| Tariff upheld 2026-03-09 | [Opinion][ca] pp. 1-2 | confirmed | |
| Supreme Court declined review 2026-06-10 | [pv magazine][pvm] | confirmed | News report; replaces the installer page |
| Export credits 3.9, 4.6, 3.7¢ and nine-year lock | [Installer page][nrg] | could not check | Site answered 403 on 2026-12-28; read 2026-11-01. Labelled; no result depends on them |
| Average retail prices 39.25 and 35.3¢ | [EIA-861 2025][e861z], `Sales_Ult_Cust_2025.xlsx` | corrected | Replaced by 2025 averages: PG&E 37.5, SCE 31.5, SDG&E 45.8¢ |
| PG&E Base Services Charge \$24.15 | None opened | corrected | Claim and source removed. 24.15 stays as an illustrative fixed charge |
| TEP prices: 13.9122¢, 4.62¢, \$14.50, 10-year lock, 9.64¢ in 2018 | [TRREST][trr]; [Rider-14][r14]; [Statement of Charges][soc] | added | New worked month: \$70.20 against \$42.32 |
| Price effect <0.5¢ in about 40 states, >2¢ in California | [LBNL and Brattle][lbnl2] slide 37 | corrected | California "as high as" more than 2¢ |
| Energy at Haas on per-kWh distribution prices | [Post][haas] | confirmed | Wording moved closer to the post |
| SB 913 and double payment | [Utility Dive][ud913] | confirmed | Signed 2026-09-30 |
| PJM monitor's recommendation; states at full retail | [Q3 2026 State of the Market][sec6] Section 6, note 135 | confirmed | Moved from the Q2 report |
| 221 actions, 42 states, 47 and 45; Rhode Island; S.B. 538 | [NCCETC][ncc]; [data set][nccx] | confirmed | |
| 25D end | [P.L. 119-21][pl5] Sec. 70506 | confirmed | |
| 995 MW, down 12%, five-year low | [Mercom][merc] | confirmed | |
| 5.51 and 5.08 million, 37.8 and 34.2 GW, CA, AZ, TX | [EIA-861 2025][e861z] and [2024][e861y] | confirmed | Recounted from the files; sheet and column names added |
| 16 TAC §25.205 | [POWER][pow] | confirmed | Secondary, labelled. The project number was removed |
| Cost shift formulas, battery program, both property proofs | None | confirmed | Labelled as our own algebra; `Kayma` renamed `Shift` |
| Monthly example, battery tables, quizzes | Python, `linprog` with HiGHS | confirmed | Every figure reproduces. The hourly inputs are now printed |

## `perakende-fatura`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| AEP Texas residential and Secondary >10 kW lines | [AEP Texas tariff, 2026-11-06 book][aeptx6] §6.1.1.1.1, 6.1.1.1.3, 6.1.1.4 | confirmed | Same numbers as the 2026-09-29 book. Effective date added for each rider |
| TC-3 Refund may still apply | [Same][aeptx6] §6.1.1.2.1.1 | corrected | Zero since 2026-04-30. Removed from the table, quiz 1 and Examples 1 and 6 |
| Meaning of the rider codes | [Same][aeptx6] | corrected | Now spelled out; ITR, RAR and RCE are at zero |
| Power factor formula, 80% ratchet, 4CP rule | [Same][aeptx6] §5.5.5, 6.1.1.1.3 | confirmed | The tariff says the demand "may" be raised; the lesson now says so |
| 12CP is only a proposal | [T&D World][tdw6] | corrected | T&D World reports the adoption on 2026-12-17. No official text found and order not read; method as proposed |
| ERCOT has no default service | [16 TAC §25.43][polr] (a) | corrected | POLR added |
| Broker table | [ElectricityPlans][ep] | corrected | CenterPoint 6.5611¢ and \$70.51, was 6.5333¢ and \$70.23. Rates as of 2026-12-01, secondary |
| FPL RS-1 prices, clauses, minimum bill, Transition Rider | [FPL tariff][fpl] Sheets 8.201, 8.030 | confirmed | Read 2026-11-01 from the primary text; the site answered 403 on 2026-12-28. Labelled |
| National Grid fixed and variable prices | [Rate table][ngma] | corrected | August to October prices are in the table. Six months: the variable option is \$10.38 cheaper; the lesson had said no comparison was possible |
| NJ auctions, dates, volume, bill effects | [NJ BPU 2026][nj26] | confirmed | 2026 closing prices added |
| "Previous auction rose 33% to 36%" | [NJ BPU 2025][nj25] | corrected | Not in the release, so the lesson uses the bill effect it states, 17.23% to 20.20%. The 33% to 36% is the rise in auction prices, confirmed later in the [NJ Rate Counsel comments][njrc] p. 5 |
| Equal weights in the BGS formula | [NJ BPU 2026][nj26] | confirmed | One third of load per auction |
| 874 kWh, 17.23¢, \$150.68; California and Alabama; Texas customer counts | [EIA-861 2025][e8616] | confirmed | Recounted; file and column names added |
| Monthly price 18.16¢ | [EPM Table 5.3][epm53] | corrected | 18.64¢, October 2026, released 2026-12-22 |
| 7.58, 1.89 and 4.05¢ | [AEO2026 Table 8][aeo8] | confirmed | |
| Wholesale and retail outlook | [STEO December 2026][steo] pp. 11-12 | corrected | Was the October issue |
| Capacity formula, tag, final price | [Manual 18][m186] §5.9.1, 7.3 to 7.5, 9.2.1; [Manual 19][m196] §4.3 | confirmed | |
| Scaling factor "not available", FPR 0.917 | [PJM third auction results][ia3], sheet `FZSF-FZCP` | corrected | Final 2026/27 values are posted: AEP 0.9620, FPR 0.9291, \$329.08. Capacity \$22.37 a month, was \$21.12; quiz 3 is \$4.47, was \$4.22 |
| "A factor above 1 inflates the bill" | [Third auction results][ia3]; [daily factors][dsf] | corrected | Replaced by the real range, 0.9291 to 1.0119, and PJM's separate daily factor (AEP Ohio 1.123 to 1.127) |
| AEP zone NITS \$60,050.97 | [PJM NITS table][nits6] | corrected | Zone rate \$138,848.55. Transmission \$23.14 a month, was \$10.01; stack \$93.06, was \$78.68 |
| Schedule 1A \$0.0233/MWh | [AEP summary][aep1a] | confirmed | |
| Pennsylvania RPS cost \$5.14/MWh | [AEPS 2025 report][aeps] p. 13 | confirmed | |
| Distribution about 35% of the bill | [Energy at Haas][haas6] | confirmed | |
| Seasonal pricing; fuel at cost; S&P data coverage | [EIA][tie]; [Canary Media][canary]; [LBNL and Brattle][lbnl6] slide 61 | confirmed | |
| Dominion securitization | [Utility Dive][uddom] | confirmed | |
| Ohio market rate offer | [NCCETC data set][nccx6] | confirmed | Secondary |
| How Massachusetts utilities buy the supply | None | could not check | The remark was removed; the lesson makes no claim |
| All examples and quizzes | Python | confirmed | Every figure reproduces after the corrections |

## Later corrections, 2026-12-28

The same facts stood in other files. These were corrected after the six lessons. For `para-akisi` the rows below replace three rows of `lessons-2026-12-28-gecis.md`.

| File | Claim | Source and section | Verdict | Note |
|---|---|---|---|---|
| `para-akisi` EN, TR | 2026/27 billing values "FPR 0.929", scaling factor 1.02 | [PJM third auction results][ia3], sheet `FZSF-FZCP` | corrected | AEP 0.961985, FPR 0.9291, \$329.08. Replaces "2026/27 FPR 0.917 and \$329.17" in the gecis audit. Example 3 capacity is \$32,353.77 a day |
| `para-akisi` EN, TR | AEP network rate \$60,050.97 | [PJM NITS table][nits26] | corrected | Zone rate \$138,848.55. Replaces "AEP network rate and Schedule 1A: confirmed" in the gecis audit; Schedule 1A stands. Example 3 total is \$195,438.08 a day, was \$172,125.12 |
| `para-akisi` EN, TR | AEP Texas delivery \$58.34 with the TC-3 Refund | [AEP Texas tariff][aeptx] §6.1.1.2.1.1 | corrected | The refund has been zero since 2026-04-30. Replaces "\$60.14 and \$58.34" in the gecis audit; \$60.14 stands |
| Research note 15 | NITS rate, 12CP status, TC-3, 2026/27 final values | Same sources; [T&D World][tdw] | corrected | Marked in place with the date |
| `retail-affordability.md` | "Prior auction's price rises were 33% to 36%" | [NJ Rate Counsel][njrc] pp. 5-6 | confirmed | These are auction prices; bills rose 17.23% to 20.20% |
| Labs `gelir-hesabi`, `zirve-yuku`, and `labs.yaml` | ROE 9.84%; 12CP "proposed" | [LBNL][lbnl] slide 64; [T&D World][tdw] | corrected | Text only, no formula changed |
| Registry shards and vault pages | Allowance prices, 12CP, ROE 9.84%, NITS, TC-3 | [RGGI 74][a74]; [CARB 49][c49]; [Ecology 16][w16]; the sources above | corrected | Prices carry their auction date. The PUCT order on 12CP was not read |
| `zirve-bedelleri`, `iletim-bedeli`, `perakende-fatura`, `para-akisi` EN, TR; lab `zirve-yuku`; note 15; note 18; the EPTR report; the vault pages | "Adopted", "new rule", "kabul edildi" for 12CP | [T&D World][tdw]; [proposal][pfp] pp. 10, 18, 26; [ERCOT report of 2026-12-10][dcr] p. 17; [ERCOT 4CP page][e4cp] | corrected | One wording: T&D World reports the adoption on 2026-12-17, no official text found on ercot.com on 2026-12-28, PUCT order not read. Method and start "as proposed". 4CP examples and all figures unchanged. Adds to the 12CP rows of `lessons-2026-12-28-tarife-2.md` |
| EPTR report U4, U5, U11 | AEP \$60,050.97; TC-3 Refund; carbon prices of the September and August auctions | [PJM NITS table][nits26]; [AEP Texas tariff][aeptx]; [RGGI 74][a74]; [CARB 49][c49] | corrected | \$138,848.55, 500 MW costs \$69,424,275 a year; refund zero; 38.52 and 32.88. Four U11 replay checks changed with reason and date. The replay passes 205 of 205 |
| Replay script in `docs/handoff/eptr-recovery.md` | U12 EV check still tested grid CI 81 after the report moved to 65.07; TGP rate change had no reason | [CARB grid CI 2026][carbci]; TGP tariff sheets 14-16 | corrected | Check now 55.54222; reason and date added to both |
| Note 18 | TC-3, AEP rate, RGGI and California prices, 12CP | Same sources | corrected | Marked in place with the date |
| `environmental-markets.md` | Auction prices, reserves and calendar up to October 2026 | [RGGI 74][a74]; [CARB 49][c49]; [Ecology 16][w16]; [CARB 2027 reserve price][c27] | corrected | December results added, old results kept with their dates |
| S&P RRA registry note and vault page | H1 2026 ROE median 9.75% as a fact | S&P page not opened | could not check | Labelled as an unconfirmed search excerpt |

[carbci]: https://ww2.arb.ca.gov/sites/default/files/classic/fuels/lcfs/fuelpathways/comments/2026_elec_update.pdf
[dcr]: https://www.ercot.com/files/docs/2026/12/10/ERCOT-Data-Center-State-and-Community-Impact-Report-2026-.pdf
[e4cp]: https://www.ercot.com/mktinfo/data_agg/4cp
[pfp]: https://www.ercot.com/files/docs/2026/07/23/PUCT-Project-58000-pfp_adopted-9-July-2026.pdf
[txreg]: https://www.sos.texas.gov/sites/default/files/register/issue-603fee82-2026-07-24/html/July242026/Proposed%20Rules/16.ECONOMIC%20REGULATION.html
[a74]: https://www.rggi.org/sites/default/files/Uploads/Auction-Materials/74/PR120426_Auction74.pdf
[aeo8]: https://www.eia.gov/outlooks/aeo/excel/aeotab8.xlsx
[aep]: https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf
[aep1a]: https://docs.aep.com/docs/requiredpostings/TariffFilings/2025/2026EastOpCoAnnualProjection/04%202026%20Projected%20AEP%20Summary%20v2.doc
[aeps]: https://pennaeps.com/wp-content/uploads/2026/04/aeps-2025-report_2-5-25_final_-1.pdf
[aeptx]: https://www.aeptexas.com/lib/docs/ratesandtariffs/Texas/AEP_TEXAS_TARIFF_Eff_Nov_6-2026-TC3.pdf
[aeptx6]: https://www.aeptexas.com/lib/docs/ratesandtariffs/Texas/AEP_TEXAS_TARIFF_Eff_Nov_6-2026-TC3.pdf
[am27]: https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2027/ampt/2027-ptrr-narrative.pdf
[atb]: https://atb.nlr.gov/electricity/2025/equations_&_variables
[blue]: https://www.law.cornell.edu/supremecourt/text/262/679
[bpaeim]: https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf
[bpm2]: https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip
[c141]: https://www.law.cornell.edu/cfr/text/18/141.1
[c168]: https://www.law.cornell.edu/uscode/text/26/168
[c27]: https://ww2.arb.ca.gov/sites/default/files/2026-12/nc-2027_annual_reserve_price_notice_joint_auction.pdf
[c377]: https://www.law.cornell.edu/cfr/text/18/37.7
[c45y]: https://www.law.cornell.edu/uscode/text/26/45Y
[c48e]: https://www.law.cornell.edu/uscode/text/26/48E
[c49]: https://ww2.arb.ca.gov/sites/default/files/2026-11/nc-nov_2026_summary_results_report.pdf
[c49p]: https://ww2.arb.ca.gov/sites/default/files/2026-12/nc-nov_2026_ca_proceeds_report.pdf
[c50]: https://www.law.cornell.edu/uscode/text/26/50
[c6418]: https://www.law.cornell.edu/uscode/text/26/6418
[ca]: https://biologicaldiversity.org/programs/energy-justice/pdfs/Court-of-Appeal-Decision-on-Remand-Net-Energy-Metering.pdf
[cadc]: https://media.cadc.uscourts.gov/opinions/docs/2026/06/25-1045-2176977.pdf
[canary]: https://www.canarymedia.com/articles/affordability/why-energy-bills-are-going-up
[ccc]: https://ww2.arb.ca.gov/our-work/programs/cap-and-trade-program/cost-containment-information
[cfro]: https://ww2.arb.ca.gov/sites/default/files/barcu/regact/2026/cap_invest/att_a-1%20finalregorder.pdf
[cfs]: https://ww2.arb.ca.gov/sites/default/files/2026-04/nc-CAI_FS_2026.pdf
[crux]: https://www.cruxclimate.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers
[dsf]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2026-2027/2026-2027-rpm-daily-zonal-scaling-factors.xlsx
[duq]: https://www.law.cornell.edu/supremecourt/text/488/299
[e53]: https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_3
[e861]: https://www.eia.gov/electricity/data/eia861/
[e8616]: https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip
[e861y]: https://www.eia.gov/electricity/data/eia861/archive/zip/f8612024.zip
[e861z]: https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip
[eiaco2]: https://www.eia.gov/environment/emissions/co2_vol_mass.php
[ep]: https://www.electricityplans.com/texas/tdu-delivery-charges/
[epm53]: https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_3
[epr]: https://www.eia.gov/energyexplained/electricity/prices-and-factors-affecting-prices.php
[ercsom]: https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
[f1]: https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/xml/CFR-2025-title18-vol1-sec141-1.xml
[fel]: https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2025/south-fe-op-co/sfc-2025-atrr-letter.pdf
[fernot]: https://public-inspection.federalregister.gov/2026-25357.pdf
[fes]: https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2025/south-fe-op-co/sfc-2025-atrr-summary-h-11a-pdf.pdf
[fpl]: https://www.fpl.com/content/dam/fplgp/us/en/rates/pdf/electric-tariff-section8.pdf
[fr45y]: https://www.govinfo.gov/content/pkg/FR-2026-09-04/pdf/2026-18105.pdf
[h26]: https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2027/twv/attachment-b-2027-ptrr-template-pdf.pdf
[h9c]: https://agreements.pjm.com/eTariff/transformedTariffs/oatt/Sections/30388.html
[haas]: https://energyathaas.wordpress.com/2026/09/14/why-dont-we-pay-for-distribution-lines-like-roads/
[haas6]: https://energyathaas.wordpress.com/2026/09/14/why-dont-we-pay-for-distribution-lines-like-roads/
[hope]: https://www.law.cornell.edu/supremecourt/text/320/591
[i3519]: https://www.law.cornell.edu/cfr/text/18/35.19a
[ia3]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2026-2027/2026-2027-3ia-results.xlsx
[imm]: https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf
[isoi]: https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_1/sect_i.pdf
[isoo]: https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_2/oatt/sect_ii.pdf
[laz]: https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf
[lbnl]: https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf
[lbnl2]: https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf
[lbnl6]: https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf
[lbs]: https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf
[lbw]: https://emp.lbl.gov/sites/default/files/2026-08/FIGURE%20FILE_Land-Based%20Wind%20Energy%20Technology%20Update_2026%20Edition.pdf
[m11]: https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf
[m14b]: https://www.pjm.com/-/media/DotCom/documents/manuals/m14b.pdf
[m15]: https://www.pjm.com/-/media/DotCom/documents/manuals/m15.pdf
[m186]: https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf
[m196]: https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf
[m27]: https://www.pjm.com/-/media/DotCom/documents/manuals/m27.pdf
[merc]: https://mercomindia.com/us-solar-installations-jump-45-yoy-to-11-4-gw-in-q2-2026
[mprime]: https://fred.stlouisfed.org/series/MPRIME
[mrr]: https://ww2.arb.ca.gov/sites/default/files/classic/cc/reporting/ghg-rep/regulation/mrr_2026_unofficial_2026-10-14.pdf
[mst]: https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf
[n42]: https://www.irs.gov/pub/irs-drop/n-25-42.pdf
[n594]: https://www.iso-ne.com/static-assets/documents/100039/nepool_counsel_memo_ferc_opinion_594-a.pdf
[ncc]: https://nccleantech.ncsu.edu/2026/10/15/the-50-states-of-solar-states-expand-distributed-generation-opportunities-by-enabling-meter-socket-adapters-and-storage-integration-in-q3-2026/
[nccx]: https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx
[nccx6]: https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx
[ngma]: https://www.nationalgridus.com/media/pdfs/billing-payments/electric-rates/ma/resitable.pdf
[nits26]: https://www.pjm.com/-/media/DotCom/markets-ops/settlements/network-integration-trans-service-january-2026.pdf
[nits6]: https://www.pjm.com/-/media/DotCom/markets-ops/settlements/network-integration-trans-service-january-2026.pdf
[nj25]: https://nj.gov/bpu/newsroom/2025/approved/20250212.html
[nj26]: https://nj.gov/bpu/newsroom/2026/approved/20260212.html
[nlit]: https://nepool.com/wp-content/uploads/2026/10/Lit_Report_20261001.pdf
[nrg]: https://nrgcleanpower.com/learning-center/nem-3-0-is-final/
[nspl26]: https://www.pjm.com/-/media/DotCom/markets-ops/settlements/network-service-peak-loads-2026.pdf
[nspl27]: https://www.pjm.com/-/media/DotCom/markets-ops/settlements/network-service-peak-loads-2027.pdf
[nysom]: https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf
[o1920]: https://www.govinfo.gov/content/pkg/FR-2024-06-11/html/2024-10872.htm
[o1920a]: https://www.govinfo.gov/content/pkg/FR-2024-12-06/html/2024-27982.htm
[op27]: https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2027/aep/group-a-aep-east-opcos-2027-ptrr.zip
[pa]: https://www.pacodeandbulletin.gov/Display/pacode?file=/secure/pacode/data/052/chapter75/s75.13.html
[pjmp]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx
[pl]: https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm
[pl5]: https://www.govinfo.gov/content/pkg/PLAW-119publ21/pdf/PLAW-119publ21.pdf
[polr]: https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-43
[njrc]: https://nj.gov/rpa/docs/ER25040190_BGS%202026_Rate_Counsel_Initial%20Comments.pdf
[pow]: https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/
[pudl]: https://docs.catalyst.coop/pudl/en/nightly/data_sources/ferc1.html
[pvm]: https://pv-magazine-usa.com/2026/06/10/california-supreme-court-declines-to-hear-rooftop-solar-billing-case/
[r14]: https://docs.tep.com/wp-content/uploads/714-Rider-14-RCP.pdf
[r4]: https://docs.tep.com/wp-content/uploads/704-Rider-4-NM-PRS.pdf
[rap]: https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf
[rge]: https://www.rggi.org/program-overview-and-design/elements
[rgt]: https://www.rggi.org/auctions/auction-results/prices-volumes
[rm21]: https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20260925-rm21-17-000.pdf
[rpr]: https://www.rggi.org/program-overview-and-design/program-review
[rq2]: https://www.rggi.org/sites/default/files/Uploads/Market-Monitor/Quarterly-Reports/MM_Secondary_Market_Report_2026_Q2.pdf
[rq3]: https://www.rggi.org/sites/default/files/Uploads/Market-Monitor/Quarterly-Reports/MM_RGGI_Market_Report_2026_Q3.pdf
[sec6]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec6.pdf
[smeco]: https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2026/smeco/smeco-annual-nits-filing.pdf
[soc]: https://docs.tep.com/wp-content/uploads/TEP-Statement-of-Charges.pdf
[som25]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf
[som26]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec7.pdf
[spp121]: https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip
[steo]: https://www.eia.gov/outlooks/steo/archives/dec26.pdf
[t192]: https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-192
[tdw]: https://www.tdworld.com/policy/news/55426106/puct-enacts-new-ercot-large-load-transmission-cost-rules-raising-btm-flexibility-concerns-ahead-2028-demand-surge
[tdw6]: https://www.tdworld.com/policy/news/55426106/puct-enacts-new-ercot-large-load-transmission-cost-rules-raising-btm-flexibility-concerns-ahead-2028-demand-surge
[tie]: https://www.eia.gov/todayinenergy/detail.php?id=67106
[tr27]: https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2027/aep/group-b-aep-east-transcos-2027-ptrr.zip
[trr]: https://docs.tep.com/wp-content/uploads/102-TRREST.pdf
[ud913]: https://www.utilitydive.com/news/california-utilities-aggregators-and-customers-to-benefit-from-new-der-law/873048/
[uddom]: https://www.utilitydive.com/news/virginia-regulators-approve-dominions-fuel-cost-recovery-securitization/832387/
[usoa]: https://www.law.cornell.edu/cfr/text/18/part-101
[w16]: https://apps.ecology.wa.gov/publications/documents/2614094.pdf
[w27]: https://apps.ecology.wa.gov/publications/documents/2614107.pdf
