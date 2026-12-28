# Audit: track `tarife`, three lessons checked against primary documents

Audited 2026-12-28. Lessons: `vergi-kredileri`, `zirve-bedelleri`, `rec-rps-yakit`, English and Turkish. The other lessons of the track are in a separate file.

## Method

Each document was downloaded on 2026-12-28 and read from its own text; page numbers are PDF pages unless a row says otherwise. Every worked example, table and quiz answer was run again in Python. "Corrected" means that the source did not support the lesson, or that the fact had changed, and both languages were edited. "Could not check" means that no primary text was opened.

## Limits

- `ferc.gov`, `ercot.com`, `caiso.com`, `nyiso.com`, `opis.com`, `interchange.puc.texas.gov`, `nrg.com`, `tnmp.com` and `doi.org` refused access or did not resolve. Nothing was done to get around this. NYISO's tariffs were read on the eTariff viewer that hosts them.
- The Texas order that adopts 12CP was not read. The adoption date and the 85% and 180-payment terms come from two trade publications, and the lesson says so.
- The transmission charge determinants of SPP and CAISO, and the clean fuel formulas of states other than California, were not read. The lessons give none.
- PJM's merged tariff file was too large to fetch. PJM's own auction and parameter reports are cited instead.
- RIN prices, tax credit sale prices and the Quantum value come from secondary sources. EPA shows RIN prices only as a chart.
- EPA may adopt its October 2026 proposal at any time. No final rule was found on 2026-12-28, on EPA's page or by search.

## Result

| Lesson | Confirmed | Corrected | Could not check | Claims | Status |
|---|---:|---:|---:|---:|---|
| `vergi-kredileri` | 23 | 15 | 0 | 38 | draft to verified |
| `zirve-bedelleri` | 15 | 19 | 2 | 36 | draft to verified |
| `rec-rps-yakit` | 18 | 21 | 1 | 40 | draft to verified |

## Sources and revisions

| Source | Revision or date |
|---|---|
| [26 USC 45X][45x], [45Y][45y], [48][48], [48E][48e], [50][50], [168][168], [6418][6418], [7701][7701] | Cornell text read 2026-12-28 |
| [P.L. 119-21][pl] | 2025-07-04 |
| [91 FR 56942][fr] | 2026-09-04, amounts for 2026 |
| [Notice 2025-42][n42], [2026-11][n11], [2026-15][n15], [2026-39][n39], [2026-53][n53] | As posted by the IRS |
| [Internal Revenue Bulletin][irb] | Through 2026-52 |
| [ATB equations][atb] | 2025 edition |
| [Lazard LCOE+][laz] | July 2026 |
| [16 TAC 25.192][t192], [25.193][t193] | Cornell text read 2026-12-28 |
| [Texas Register, proposed rules][tx] | 2026-07-24 |
| [AEP Texas tariff][aep] | 2026-11-06 edition; Rider TCRF effective 2026-09-29 |
| [Oncor tariff][oncor] | TCRF effective 2026-10-04 |
| [PJM Manual 18][m18], [19][m19], [27][m27] | Rev. 63, 2026-09-24; Rev. 39, 2026-06-30; Rev. 103, 2025-07-23 |
| [PJM 2028/29 report][b28], [2029/30 report][b29] | 2026-07-14; 2026-12-22 |
| [PJM NITS rates][nits] | October 2026 |
| [ISO-NE OATT, Section II][ne] | Stamped 2026-09-01 on the first pages |
| [ISO-NE Market Rule 1, Section 13][mr13] | Page stamps up to 2026-11-01 |
| [NYISO Services Tariff][mst], [OATT][nyo] | Published 2026-12-07 |
| [MISO Module B][modb] | Section 34.2 effective 2022-06-06 |
| [SPP Attachment AA, Section 5][spp] | Effective 2026-04-01 (ER26-1144-000) |
| [Pennsylvania AEPS report][aeps] | Reporting year 2025, ending 2025-05-31 |
| [Berkeley Lab, RPS data update][lbl] | June 2026, map data of April 2026 |
| [LCFS regulation][lcfs] | Effective 2025-07-01, unofficial complete text |
| [CARB pathway table][path] | 2026-12-09 |
| [CARB quarterly workbook][q2w] | Second quarter of 2026, posted 2026-10-30 |
| [CARB monthly reports][nov] | Through November 2026, posted 2026-12-08 |
| [40 CFR 80.1405][c1405], [80.1407][c1407], [80.1415][c1415], [80.1427][c1427] | Cornell text read 2026-12-28 |
| [91 FR 16388][set2] | 2026-04-01, effective 2026-06-15 |
| [91 FR 65699][prop] | Proposed rule, 2026-10-16 |

## `vergi-kredileri`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| 45Y: kWh times amount, 10 years, sold or independently metered | [26 USC 45Y][45y] (a), (b)(1)(B) | confirmed | |
| 2026 factor 2.0570, 0.6¢, 3.1¢; rounding rules; "calendar year 2025" slip in the notice | [91 FR 56942][fr] | confirmed | |
| Three cases for the higher amount | [26 USC 45Y][45y] (a)(2)(B); [91 FR 56942][fr] fn. 1 | corrected | The "60-day date" is now given: construction before 2023-01-29 |
| Both 45Y bonuses are 10% and add, not multiply | [26 USC 45Y][45y] (g)(7), (g)(11)(A) | confirmed | |
| Phase-out 100, 75, 50, 0% for starts through 2033, 2034, 2035, later | [26 USC 45Y][45y] (d); [26 USC 48E][48e] (e) | confirmed | |
| Wind and solar: start after 2026-07-04 means in service by 2027-12-31; storage excluded | [26 USC 45Y][45y] (d)(4); [26 USC 48E][48e] (e)(4); [P.L. 119-21][pl] §70512(l)(4), §70513(g)(5) | confirmed | |
| Physical work is the sole method; four-year continuity safe harbor; no excusable disruption; 2025-09-02 | [Notice 2025-42][n42] 3.01 to 3.03, 4.04, 7 | confirmed | |
| 5% route for solar "under 1.5 MW" | [Notice 2025-42][n42] 6.02 | corrected | "Not greater than 1.5 MW" AC |
| 48E rates 6 and 30%, increases 2 and 10 points | [26 USC 48E][48e] (a)(2), (a)(3); [26 USC 48][48] (a)(12)(C) | confirmed | |
| Rate can reach 70% | [26 USC 48E][48e] (h)(1) | corrected | Was secondary (Crux). 30 + 10 + 10 + 20, only under 5 MW AC with an allocation |
| Domestic content steps | [26 USC 48E][48e] (a)(3)(B) | corrected | Only the first step was given. The steps for 2025, 2026 and later were added |
| Basis falls by half the credit; a sale does not change that | [26 USC 50][50] (c)(3); [26 USC 6418][6418] (g)(3)(A) | confirmed | Was cited to the ATB formula |
| 100% recapture within 10 years | [26 USC 50][50] (a)(4) | corrected | Trigger and scope made exact: an effective control payment; owners allowed a credit in a tax year beginning after 2027-07-04 |
| 5-year property | [26 USC 168][168] (e)(3)(B)(viii); [P.L. 119-21][pl] §70509 | confirmed | No longer called a reading; the clause names all three asset types |
| MACRS 20, 32, 19.2, 11.52, 11.52, 5.76% | [Publication 946][p946] Table A-1 | confirmed | |
| Bonus depreciation is 100%; 40 or 60% election | [26 USC 168][168] (k)(1)(A), (k)(10); [Notice 2026-11][n11] | confirmed | Now cited to the rule itself |
| PTC or ITC, no switching | [26 USC 45Y][45y] (b)(1)(E); [26 USC 48E][48e] (b)(3)(C) | corrected | Was secondary (Crux) |
| No basis reduction for the PTC | [26 USC 50][50] (c)(1) | corrected | The ATB page does not say what the lesson credited to it |
| ProFinFactor, PVD, 25.7% tax rate | [ATB 2025][atb] | confirmed | Same equations as in ATB 2024 |
| 45X amounts, phase-out, minerals, wind and coal ends | [26 USC 45X][45x] (b)(1) to (3) | confirmed | |
| "Integrated components require 65% US cost" | [26 USC 45X][45x] (d)(4); [P.L. 119-21][pl] §70514(f)(2) | corrected | Applies to the credit of a component built into another one at the same factory |
| FIE limits 25, 40, 15%; last day of the tax year | [26 USC 7701][7701] (a)(51)(A), (D) | corrected | The appointment test covers board members too |
| "Listed companies are outside the ownership tests" | [26 USC 7701][7701] (a)(51)(E) | corrected | They get a narrower test, not none |
| Effective control list | [26 USC 7701][7701] (a)(51)(D)(ii) | corrected | Exclusive maintenance and repair also count; separate licensing list |
| MACR formula, thresholds, start-date clock | [26 USC 7701][7701] (a)(52)(B) to (D), (F); [Notice 2026-15][n15] 2.02, fn. 14 | corrected | Added battery components, minerals and the direct material cost base for 45X |
| Three interim safe harbors, 60 days after new tables | [Notice 2026-15][n15] 4.01 to 4.03, 8.01 | confirmed | |
| 6-year assessment, 1% threshold | [Notice 2026-15][n15] 2.03 | confirmed | Wording now says what the 1% is measured on |
| IRS example, 64% | [Notice 2026-15][n15] 4.04(4), pp. 78-80 | confirmed | |
| No partial credit; a US company can be a PFE | [26 USC 45Y][45y] (b)(1)(E); [Notice 2026-15][n15] 3; [26 USC 7701][7701] (a)(51)(C)(v) | confirmed | Was secondary (JD Supra); that source was removed |
| Effective control guidance and MACR tables not issued | [Internal Revenue Bulletins 2026-07 to 2026-52][irb]; IRS notices posted through 2026-72; Federal Register search | corrected | Date moved from 2026-10-21 to 2026-12-28. The legal deadline is 2026-12-31 |
| No later law changed the credits | [H.R. 2347, enrolled][hr] (P.L. 119-155) | confirmed | Added. It amends only Section 104 of the tax code |
| Sale: cash, not taxable, not deductible, once, not to an SFE | [26 USC 6418][6418] (b), (e)(2), (g)(5) | confirmed | |
| The IRS can take an inflated credit back from the buyer | [26 USC 6418][6418] (g)(2) | corrected | Was secondary. The excess plus 20% |
| Sale prices, premiums, volumes, 94% indemnities | [Crux][crux1], [Crux][crux2], [Crux][crux3] | confirmed | Secondary source, labelled so in the lesson; there is no public record of trades |
| Energy community lists | [Notice 2026-39][n39] Section 3 | confirmed | Added the 2026-06-10 start date of the county list |
| "No direct evidence of PTC-driven offers" | [PJM market monitor][s3] p. 80; [Potomac Economics][pot] p. 31 | corrected | Evidence added for both markets; the formula is still called a derivation |
| Lazard low case | [Lazard][laz] pp. 8, 25 | confirmed | |
| All of examples A to H and the quiz | Python | confirmed | Every figure reproduces, including the cash-flow model in H |

## `zirve-bedelleri`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| ERCOT 4CP: June to September, 15-minute peak, postage stamp, billed the next year | [16 TAC 25.192][t192] (b)(1), (d); [Potomac 2025][pot] p. 31 | confirmed | |
| Wholesale storage load is outside 4CP; ERCOT files DSP 4CP by December 1 | [16 TAC 25.192][t192] (d) | confirmed | |
| "ERCOT cost is $5.4 billion in 2025" | NRG comments (403) | corrected | Removed. The number stays only as a labelled illustrative input |
| TCRF and ADJ formulas, ½ factor, six-month BD, class allocators 47.309% and 9.307% | [AEP Texas tariff][aep] 6.1.1.4.1, pp. 164-165; [16 TAC 25.193][t193] (b), (c) | confirmed | The reason for the ½ is still labelled as our reading |
| AEP Texas TCRF rates | [AEP Texas tariff][aep] Rider TCRF, p. 166, 2026-09-29 | confirmed | Now cited to the 2026-11-06 edition. Compared with the September file, only the TC-3 Refund changed: zero since 2026-04-30. The lesson does not use it. The two primary rates are now named: distribution line and substation |
| 700 kW rule | [AEP Texas tariff][aep] 6.1.1.1.3 to 6.1.1.1.5, pp. 121, 129 | corrected | Holds for secondary and primary only. Transmission customers are on 4CP from the start |
| Power factor adjustment | [AEP Texas tariff][aep] 5.5.5, p. 97 | corrected | "May be increased", not automatic. The section number was wrong |
| Rates across utilities, $3.395215 to $7.109469 | [Oncor tariff][oncor] Rider TCRF, p. 98 | corrected | The Oncor value was from 2025-09-01; it is $6.260839 since 2026-10-04. The TNMP value was removed (NRG and tnmp.com answer 403) |
| 12CP: twelve months from October 1, 30 minutes | [Texas Register 2026-07-24][tx] proposed 25.192 definitions and (f)(1) | confirmed | Text of the proposal |
| "A final decision could not be confirmed" | [T&D World][tdw] 2026-12-18; [Build][build] 2026-12-21 | corrected | Adopted 2026-12-17. Secondary: the order itself (PUCT, 403) was not opened, and the lesson says so |
| Large-load minimum | [Texas Register 2026-07-24][tx] proposed 25.193(d); [T&D World][tdw]; [Build][build] | corrected | Proposal 100% and 240 payments; adopted 85% and 180 payments (secondary) |
| Adopted text of 25.192 and 25.193, start date of 12CP in wholesale charges | PUCT Project 58000, item 89 (403); not in the Texas Register through 2026-12-25 | could not check | Labelled in the lesson. No formula or 4CP figure rests on it |
| Proposed TCRF formula | [Texas Register figure][txf] | corrected | NTSR is the "network", not the "new", rate; DSPL defined as in the figure |
| SB 6 deadline of 2026-12-31 | [SB 6, enrolled][sb6] Section 6(a), (c) | confirmed | Was secondary (K&L Gates) |
| 1,500 MW, 8 to 9 $/MWh, "can operate strategically to game" | [Potomac 2025][pot] pp. 31, 69 | corrected | The quote is on p. 69, not p. 31 |
| Opposing view on 4CP | [T&D World][tdw] | corrected | Added; the lesson said none had been found |
| PJM 1CP: 12 months to October 31, November 15, January 1, daily charge | [Manual 27][m27] 5.2.1, 5.2.2; [Manual 19][m19] 1.1 | confirmed | |
| Six zones peaked in January 2025 | [NSPL 2026][nspl] | corrected | Added. AEP, APS, DOM, EKPC, PENELEC, PPL |
| AEP zone rate $60,050.97, $164.52 a day | [NITS rates, October 2026][nits] | corrected | That is one owner's part. The zone pays $138,848.55, or $380.41 a day |
| PJM 5CP, EDC methods, mid-October, December 31 | [Manual 19][m19] 4.3; [Manual 18][m18] 7.4 | confirmed | |
| LAOPL, adjusted ZWNSP, scaling factor, daily UCAP, charge, CTR credit | [Manual 18][m18] 5.9.1, 5.9.2, 7.2.3, 7.3 to 7.5, 9.2.1 | confirmed | |
| Clearing prices 2024/25 to 2029/30, caps, FPRs | [2028/29 report][b28] Table 2; [2026/27 report][b26]; [2029/30 report][b29] pp. 7, 8, 9, 11 | confirmed | |
| Cap = 256.75 / 0.79 and / 0.76 | [2029/30 parameters][pp29] | confirmed | Cited to PJM's report; the merged tariff file was too large to fetch |
| Scaling factors and inputs for COMED, DOM, ATSI | [2028/29 workbook][x28]; [2029/30 workbook][x29] | confirmed | Four digits reproduced |
| "2026/27 factors not read" | [2026/27 third auction workbook][x26] sheet FZSF-FZCP | corrected | Added: FPR 0.9291, COMED 0.97854, $329.08; $109,202 per MW of tag |
| "A factor above 1 inflates the bill" | [2026/27 third auction workbook][x26] | corrected | Final 2026/27 factors reach 1.0119 (AE) |
| ISO-NE charge = RNL times RNS, units and rate missing | [ISO-NE OATT][ne] II.21.1, II.21.2, Schedule 9; [NEPOOL report][nep] pp. 24-25 | corrected | $/kW-year, divided by 12. $177.63 for 2026, $183.60 for 2027 |
| ISO-NE storage charging at zero | [ISO-NE OATT][ne] II.21.3 | confirmed | |
| ISO-NE Capacity Load Obligation, peak share one year back | [Market Rule 1][mr13] III.13.7.5.1.1, III.13.7.5.2 | confirmed | |
| MISO and NYISO capacity charge | [MISO Module E-1][e1] 69A.9; [NYISO Services Tariff][mst] 5.11.2, 5.14.1.1 | corrected | NYISO wording made exact |
| No central capacity auction in SPP and California | [SPP Attachment AA][spp] 5.1; [Analysis Group][ag] | confirmed | California is secondary; caiso.com does not open |
| Transmission determinants of MISO and NYISO "not confirmed" | [MISO Module B][modb] 34.1, 34.2; [NYISO OATT][nyo] 6.7.3.2 | corrected | Added in words: monthly zonal peak; every MWh |
| Transmission determinants of SPP and CAISO | none opened | could not check | The lesson says so and gives nothing |
| Examples 1 to 4, trap figures, quiz answers | own calculation | corrected | All reproduce. NCP was 95 MW, below the 96 MW monthly load; now 96. "Rises 6.21 times" is now "becomes 6.21 times as large" |
| Lab description | `dashboard/labs/zirve-yuku.js` | corrected | The lab now gives each determinant its own rate |
| Data table | [Data Miner 2 API guide][dm]; [2028/29 workbook][x28] | corrected | Grid Status row removed; third auction workbook added |

## `rec-rps-yakit`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Pennsylvania credits, prices, filed cost, shares, $45 ACP | [AEPS 2025 report][aeps] pp. 5, 13; Table 2, p. 52 | confirmed | |
| Retail sales "inferred from Tier II" | [AEPS 2025 report][aeps] Table 2, p. 52 | corrected | The report prints 136,554,641 MWh. Unit cost stays $5.14 |
| "The notes do not explain the gap" of about 398,000 Tier I credits | [AEPS 2025 report][aeps] pp. 5, 10 | corrected | Quarterly adjustment under Act 129: 0.2914%, 397,856 credits |
| ACP caps the REC price | [AEPS 2025 report][aeps] p. 52; [AEPS pricing][aepsp] | corrected | Holds for averages. Single Tier I trades reached $60 in 2025. Solar ACP added: $66.40 |
| Tier II "from about $0.10 to over $26 after Act 114" | [AEPS 2025 report][aeps] pp. 6, 15, 47; [AEPS pricing][aepsp] | corrected | The low of $0.10 was in 2016. The average was $1.92 in 2020 and $26.92 in 2025 |
| 29 states and DC have an RPS | [Berkeley Lab 2026][lbl] pp. 4, 7; [EIA][eiarps] | corrected | 27 and DC (April 2026); EIA counts 28 and DC. The C2ES page has no date and was removed |
| "The only RPS calculation in the notes" | [Berkeley Lab 2026][lbl] p. 34 | corrected | National figure added: about 5% of retail bills |
| REC definition, difference from an offset | [EPA][eparec] | confirmed | |
| Voluntary market 2024: 9.2 million customers, 315 million MWh | [NLR][nlr] | confirmed | |
| Vermont 2030 and 2035; Minnesota 55% by 2035 | [CESA][cesa]; [Minn. Stat. 216B.1691][mn] | confirmed | Vermont is secondary |
| PTC of $31/MWh; end of the credit for wind and solar | [91 FR 56942][fr]; [P.L. 119-21][pl] §70512 | confirmed | |
| Offer floor formula | own derivation | confirmed | Labelled as a derivation in the lesson; arithmetic checked |
| LCFS credit formulas, densities, EER 3.4, CI of CARBOB and ULSD, benchmarks 2026, 2027, 2045 | [LCFS regulation][lcfs] 95484, 95486.1(a), Tables 4, 5, 7-1 | confirmed | Read from the clean text, not the redline |
| California grid CI 81.00 | [CARB grid CI 2026][grid]; [certified pathways][path] | corrected | 65.07 for 2026; 81.00 is a default that is updated every year. Quiz 3 and example C6 to C10 changed |
| Acceleration mechanism: "bank above 3 times, with other tests" | [LCFS regulation][lcfs] 95484(b), (c) | corrected | Two conditions, four quarters. Example C11 now runs the test: 3.51 and 0.79, no trigger |
| Bank and quarterly figures for Q1 2026 | [CARB workbook, Q2 2026][q2w] | corrected | Replaced by Q2 2026 |
| Maximum credit price $268.90 (Sylvera) | [CARB credit clearance market][ccm] | corrected | $275.39 since 2026-06-01, and it applies to every transfer |
| September 2026: $81, $55 to $88, 4,586,000 credits; August peak $159 | [September][sep], [August][aug] | confirmed | November added: [$88, $57 to $98][nov] |
| Quantum check on the LCFS cost | [Quantum][qc]; [October][oct] | corrected | The old value is no longer on the page. Now 24.36¢ on 2026-10-27 (secondary), plus a check on CARB's own volumes |
| Cornell's copy of 95484 shows 84.52 | [Cornell][c95484] | confirmed | |
| Hawaii passed SB 2999 | [Governor of Hawaii][hi]; [Xpansiv][xhi] | corrected | Signed 2026-07-15 as Act 258. The dates of the obligations are secondary |
| New Mexico has a clean fuel program | [Xpansiv][xhi] | confirmed | Secondary; the state's pages did not open |
| Formulas of the programs in Oregon, Washington, New Mexico, Hawaii | none opened | could not check | The lesson says so and gives none |
| RVO formula, 20% carryover, deficit carryover | [40 CFR 80.1407][c1407] (a); [40 CFR 80.1427][c1427] (a)(5), (b) | confirmed | |
| Percentage standard formula | [40 CFR 80.1405][c1405] (c); [91 FR 16388][set2] p. 16488 | confirmed | Equations read from the rendered page. The rule starts on p. 16388, not 16390 |
| Standards for 2026 and 2027, volume table with 0.99 reallocation | [40 CFR 80.1405][c1405] (a); [EPA][rfs] | confirmed | |
| Set 2 dates, end of eRINs, half RIN from 2028 | [91 FR 16388][set2]; [fact sheet][fact] | confirmed | |
| 1.6 RINs per gallon of renewable diesel | [40 CFR 80.1415][c1415] (b); [91 FR 16388][set2] pp. 16448-16449 | corrected | 1.7 in 2026; default 1.5 from 2027. Example E: $4.01, was $3.78 |
| "Waiver credit price is not in the notes" | [EPA 420-B-26-011][cwc] | corrected | $1.91 for 2025 |
| SRE decisions of 2026-08-31, October proposal | [91 FR 65699][prop]; [EPA status page][propp] | corrected | Comments closed 2026-12-04; still a proposal on EPA's page. Compliance deadline effect added |
| Effect of the proposal, "illustrative" | [91 FR 65699][prop] Table V-1, p. 65706 | corrected | EPA's own percentages for both versions |
| Petitions in the D.C. Circuit | [DTN][dtn] | corrected | Secondary, now labelled; OPIS (403) removed |
| D4 and D6 prices, end of August and mid-October 2026 | [Fastmarkets][fm1]; [Argus][argus]; [Fastmarkets][fm2] | confirmed | Secondary. EPA shows prices only as a chart. October added |
| D6 record above ethanol | [EIA][eiarin] | corrected | OPIS figures replaced by EIA's |
| Renewable diesel: 455 million gallons, 1.9 million credits (OPIS) | [CARB workbook, Q2 2026][q2w] | corrected | 582.3 million gallons, 2.58 million net credits. The gap to the formula is gone: 4.43 both ways |
| Pass-through coefficient 1.00 (0.11) | [NBER 21343][nber] abstract | corrected | 1.01 (0.12) in the version that opens. EPA's retail estimate added ([91 FR 65699][prop] Table VI-1) |
| Section 45Z rule still pending | [Notice 2026-53][n53]; [Internal Revenue Bulletins to 2026-52][irb] | confirmed | |
| GATS report fields | [GATS][gats] | confirmed | |
| "Broker quotes are not public" | none | corrected | No source; removed |
| All other steps of examples A to E, quiz 1, 2, 4, 5 | Python | confirmed | Every figure reproduces |

## Follow-up in other files, 2026-12-28

| File | Change |
|---|---|
| `iletim-bedeli`, EN and TR | 85% and 180 payments for large loads added in the words of `zirve-bedelleri`, labelled secondary ([T&D World][tdw], [Build][build]) |
| `dashboard/content/coverage.md` | Notes on calculations 7, 13, 19 and 20 updated. No status changed, so the summary counts stay |
| `dashboard/content/labs.yaml`, `zirve-yuku` | 1CP is the load in the zone's one peak hour ([Manual 27][m27] 5.2.1). Curtailed 1CP is 10.00 with an August peak, 80.00 only with a May peak; the 12CP bill now uses its own rate, $4.44 million |
| Research notes 15 and 18, `environmental-markets`, `federal-policy-tax`, and the EPTR report | Grid CI 65.07, maximum LCFS price $275.39, 27 states and DC, 1.7 RINs, narrower test for listed companies |
| Vault: three field guides, three concept pages, C2ES page | The same corrections |

[45y]: https://www.law.cornell.edu/uscode/text/26/45Y
[48e]: https://www.law.cornell.edu/uscode/text/26/48E
[48]: https://www.law.cornell.edu/uscode/text/26/48
[50]: https://www.law.cornell.edu/uscode/text/26/50
[168]: https://www.law.cornell.edu/uscode/text/26/168
[45x]: https://www.law.cornell.edu/uscode/text/26/45X
[7701]: https://www.law.cornell.edu/uscode/text/26/7701
[6418]: https://www.law.cornell.edu/uscode/text/26/6418
[pl]: https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm
[fr]: https://www.govinfo.gov/content/pkg/FR-2026-09-04/pdf/2026-18105.pdf
[n42]: https://www.irs.gov/pub/irs-drop/n-25-42.pdf
[n15]: https://www.irs.gov/pub/irs-drop/n-26-15.pdf
[n11]: https://www.irs.gov/pub/irs-drop/n-26-11.pdf
[n39]: https://www.irs.gov/pub/irs-drop/n-26-39.pdf
[p946]: https://www.irs.gov/pub/irs-pdf/p946.pdf
[irb]: https://www.irs.gov/irb
[hr]: https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm
[atb]: https://atb.nlr.gov/electricity/2025/equations_&_variables
[laz]: https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf
[crux1]: https://www.cruxclimate.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers
[crux2]: https://www.cruxclimate.com/blog/tax-credit-investors-need-to-know-in-h2-2026
[crux3]: https://www.cruxclimate.com/blog/45x-tax-credit
[s3]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf
[pot]: https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
[t192]: https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-192
[t193]: https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-193
[aep]: https://www.aeptexas.com/lib/docs/ratesandtariffs/Texas/AEP_TEXAS_TARIFF_Eff_Nov_6-2026-TC3.pdf
[oncor]: https://www.oncor.com/content/dam/oncorwww/documents/about-us/regulatory/tariff-and-rate-schedules/Tariff%20for%20Retail%20Delivery%20Service.pdf.coredownload.pdf
[tx]: https://www.sos.texas.gov/sites/default/files/register/issue-603fee82-2026-07-24/html/July242026/Proposed%20Rules/16.ECONOMIC%20REGULATION.html
[txf]: https://www.sos.texas.gov/sites/default/files/register/issue-603fee82-2026-07-24/html/July242026/tables-and-graphics/202602812-1.pdf
[sb6]: https://capitol.texas.gov/tlodocs/89R/billtext/html/SB00006F.htm
[tdw]: https://www.tdworld.com/policy/news/55426106/puct-enacts-new-ercot-large-load-transmission-cost-rules-raising-btm-flexibility-concerns-ahead-2028-demand-surge
[build]: https://build.inc/insights/texas-puct-58000-large-load-grid-rules
[m18]: https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf
[m19]: https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf
[m27]: https://www.pjm.com/-/media/DotCom/documents/manuals/m27.pdf
[nspl]: https://www.pjm.com/-/media/DotCom/markets-ops/settlements/network-service-peak-loads-2026.pdf
[nits]: https://www.pjm.com/-/media/DotCom/markets-ops/settlements/network-integration-trans-service-october-2026.pdf
[b26]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2026-2027/2026-2027-bra-report.pdf
[x26]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2026-2027/2026-2027-3ia-results.xlsx
[b28]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf
[x28]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results.xlsx
[b29]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-bra-results-report.pdf
[x29]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-bra-results.xlsx
[pp29]: https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf
[ne]: https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_2/oatt/sect_ii.pdf
[nep]: https://nepool.com/wp-content/uploads/2026/10/Lit_Report_20261001.pdf
[mr13]: https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf
[e1]: https://docs.misoenergy.org/miso12-legalcontent/Module_E-1_-_Resource_Adequacy.pdf
[modb]: https://docs.misoenergy.org/miso12-legalcontent/Module_B_-_Transmission_Service.pdf
[mst]: https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf
[nyo]: https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf
[spp]: https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/17048.pdf
[ag]: https://www.pjm.com/-/media/DotCom/committees-groups/task-forces/sacmstf/2025/20251029/20251029-item-02---analysis-group-education-on-caiso-resource-adequacy-construct---presentation.pdf
[dm]: https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf
[aeps]: https://pennaeps.com/wp-content/uploads/2026/04/aeps-2025-report_2-5-25_final_-1.pdf
[aepsp]: https://pennaeps.com/aeps-historical-pricing/
[lbl]: https://emp.lbl.gov/sites/default/files/2026-06/State%20Electricity%20Resource%20Standards-2026%20Data%20Update.pdf
[eiarps]: https://www.eia.gov/energyexplained/renewable-sources/portfolio-standards.php
[eparec]: https://www.epa.gov/green-power-markets/renewable-energy-certificates-recs
[nlr]: https://www.nlr.gov/analysis/voluntary-power-procurement
[cesa]: https://www.cesa.org/projects/100-clean-energy-collaborative/guide/table-of-100-clean-energy-states/
[mn]: https://www.revisor.mn.gov/statutes/cite/216B.1691
[lcfs]: https://ww2.arb.ca.gov/sites/default/files/2025-08/2025_lcfs_fro_oal-approved_unofficial_08112025.pdf
[grid]: https://ww2.arb.ca.gov/sites/default/files/classic/fuels/lcfs/fuelpathways/comments/2026_elec_update.pdf
[path]: https://ww2.arb.ca.gov/sites/default/files/classic/fuels/lcfs/fuelpathways/current-pathways_all.xlsx
[q2w]: https://ww2.arb.ca.gov/sites/default/files/classic/fuels/lcfs/dashboard/quarterlysummary/quarterlysummary_Q22026.xlsx
[ccm]: https://ww2.arb.ca.gov/resources/documents/lcfs-credit-clearance-market
[aug]: https://ww2.arb.ca.gov/sites/default/files/2026-09/August%202026%20-%20Monthly%20LCFS%20Credit%20Transfer%20Activity.pdf
[sep]: https://ww2.arb.ca.gov/sites/default/files/2026-10/September%202026%20-%20Monthly%20LCFS%20Credit%20Transfer%20Activity.pdf
[oct]: https://ww2.arb.ca.gov/sites/default/files/2026-11/October%202026%20-%20Monthly%20LCFS%20Credit%20Transfer%20Activity.pdf
[nov]: https://ww2.arb.ca.gov/sites/default/files/2026-12/November%202026%20-%20Monthly%20LCFS%20Credit%20Transfer%20Activity.pdf
[qc]: https://www.qcintel.com/biofuels/
[c95484]: https://www.law.cornell.edu/regulations/california/17-CCR-95484
[hi]: https://governor.hawaii.gov/?p=12938
[xhi]: https://www.xpansiv.com/blogs/hawaii-joins-the-growing-clean-fuel-market-movement-with-the-adoption-of-senate-bill-2999
[c1405]: https://www.law.cornell.edu/cfr/text/40/80.1405
[c1407]: https://www.law.cornell.edu/cfr/text/40/80.1407
[c1415]: https://www.law.cornell.edu/cfr/text/40/80.1415
[c1427]: https://www.law.cornell.edu/cfr/text/40/80.1427
[set2]: https://www.govinfo.gov/content/pkg/FR-2026-04-01/pdf/2026-06275.pdf
[rfs]: https://www.epa.gov/renewable-fuel-standard/final-renewable-fuel-standards-2026-and-2027
[fact]: https://www.epa.gov/system/files/documents/2026-03/set-2-detailed-fact-sheet.pdf
[cwc]: https://www.epa.gov/system/files/documents/2026-03/420b26011.pdf
[prop]: https://www.govinfo.gov/content/pkg/FR-2026-10-16/pdf/2026-21155.pdf
[propp]: https://www.epa.gov/renewable-fuel-standard/proposed-reallocation-additional-2025-small-refinery-exemptions
[dtn]: https://www.dtnpf.com/agriculture/web/ag/news/article/2026/09/21/rfa-challenges-epas-latest-round
[fm1]: https://www.fastmarkets.com/insights/us-fats-oils-markets-gain-rfs-clarity-after-weeks-of-refinery-waiver-uncertainty/
[fm2]: https://www.fastmarkets.com/insights/renewable-fuel-standards-2026-where-us-d4-supply-stands-against-the-biomass-based-diesel-requirement/
[argus]: https://www.argusmedia.com/en/news-and-insights/latest-market-news/2871795-epa-grants-18-full-refinery-biofuel-exemptions
[eiarin]: https://www.eia.gov/todayinenergy/detail.php?id=67765
[nber]: https://www.nber.org/papers/w21343
[n53]: https://www.irs.gov/pub/irs-drop/n-26-53.pdf
[gats]: https://gats.pjm-eis.com/gats2/PublicReports/RenewableGeneratorsRegisteredInGATS
