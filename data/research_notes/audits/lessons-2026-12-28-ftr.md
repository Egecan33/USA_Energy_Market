# Audit: eight FTR and hedging lessons checked against primary documents

Audited 2026-12-28. Lessons, English and Turkish: `ftr-temelleri`, `arr-fonlama`, `sft-muzayede`, `sanal-islemler`, `baz-riski`, `teminat-kurallari`, `vadeli-urunler`, `ppa`.

## Method

Each document was opened on 2026-12-28 and read from its own text; formulas, tables and dates were compared with the section named in each row. Every worked example, table and quiz number was run again in Python. "Corrected" means that the source did not support the lesson and both languages were changed. "Could not check" means that no primary text was opened. Page numbers are PDF pages unless a printed page is named; for PJM manuals they are the printed ones.

## Limits

- `ercot.com`, `caiso.com`, `nyiso.com`, `ferc.gov`, `cmegroup.com`, `sec.gov` and `api.pjm.com` refused or did not answer. Nothing was done to get around this. ERCOT's CRR rule is taught as its market monitor describes it; the CAISO rows are labelled not verified.
- CME contract terms come from 2013 and 2014 NYMEX filings that the CFTC posts. They may have changed, and the lesson says so.
- No signed VPPA was read. The swap formulas rest on EPA's guide, an RFF paper and ENGIE's worked slides; the busbar line rests on a posted contract.
- NYISO's file names come from client code and are labelled secondary. Its posted congestion sign now rests on NYISO's own deck and a test on EIA's copy of the prices.
- The market monitor's Table 4-13 has impossible values in its minimum and maximum columns, so only averages are used.

## Result

| Lesson | Confirmed | Corrected | Could not check | Claims | Status |
|---|---:|---:|---:|---:|---|
| `ftr-temelleri` | 19 | 7 | 1 | 27 | draft to verified |
| `arr-fonlama` | 22 | 11 | 1 | 34 | draft to verified |
| `sft-muzayede` | 15 | 9 | 1 | 25 | draft to verified |
| `sanal-islemler` | 17 | 11 | 1 | 29 | draft to verified |
| `baz-riski` | 14 | 7 | 3 | 24 | draft to verified |
| `teminat-kurallari` | 15 | 6 | 1 | 22 | draft to verified |
| `vadeli-urunler` | 15 | 5 | 1 | 21 | draft to verified |
| `ppa` | 18 | 6 | 3 | 27 | draft to verified |

## Sources and revisions

| Source | Revision or page stamp |
|---|---|
| [PJM Manual 6][m06] | Rev. 35, effective 2026-09-24 |
| [PJM Manual 11][m11] | Rev. 138, effective 2026-12-01 |
| [PJM Manual 28][m28] | Rev. 105, effective 2026-12-01 |
| [PJM tariff, Attachment Q][oatt] | §VI stamped 2026-03-10 (ER27-34-000) |
| [PJM Operating Agreement, Schedule 1][oa] | §1.10 2026-12-01 (ER26-3759-000); §5.2.1 2024-06-30 (ER24-374-002) |
| [PJM market monitor, Section 13][q2] | Q2 2026, with [Q3 2026][q3] |
| [MISO BPM-004][b4] | r29, effective 2026-07-31 |
| [MISO MS-OP-029][op29] | r61, effective 2026-11-11 |
| [MISO BPM-002][b2] | r27, effective 2026-09-30 |
| [MISO Tariff Attachment L][atl] | 58.0.0, effective 2026-05-28 |
| [ISO-NE Market Rule 1][mr1] | Stamped 2026-11-01 (ER26-105-000) |
| [NYISO OATT][nyo] | Attachment N 2018-09-19; Attachment M 2026-03-16 |
| [NYISO Market Services Tariff][nym] | §17.1 2026-09-16 |
| [SPP Protocols][spp] | 121, active, 2026-11-03 |
| [SPP Settlements Guide][sppg] | 3.1, active, 2026-09-18 |
| ICE contract pages | Read 2026-12-28; the pages carry no revision number |
| [Nodal Exchange Appendix A][nxa] | Read 2026-12-28; no revision number on the file |

SPP: all five lessons that cite the Protocols (`ftr-temelleri`, `arr-fonlama`, `sft-muzayede`, `sanal-islemler`, `baz-riski`) cited 120a. The cited passages (§4.2.2.6, §4.5.3.1, §4.5.4.1, §5 introduction, §5.1, §5.4, §5.7) were compared with 121 by code. Apart from repaired cross-references they are the same, so the lessons now cite 121.

## `ftr-temelleri`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| No delivery; obligation and option value | [M06][m06] §1.1, §1.2.1, §1.2.2 | confirmed | |
| Target = MW × (sink − source day-ahead congestion price); aggregate sink weighted by share of load at annual peak | [M06][m06] §8.3, p. 55; [M28][m28] §8.4.1, p. 97 | confirmed | |
| Hourly pool, ρ, negative targets paid in full, deficiencies go to month end | [M28][m28] §8.4.2, §8.4.3, pp. 98-99 | confirmed | ρ was cited to §8.4.2 |
| Balancing congestion stays out of the FTR pool | [M28][m28] §8.4.6, p. 101; [M06][m06] §8.3, §8.4 | corrected | Added the exception: a day-ahead market suspension |
| PJM time blocks, end of the old off-peak product, no loss hedge, options on some paths only and none in long-term auctions | [M06][m06] §6.1 | confirmed | |
| 2025/26 annual auction revenue $1,875.3M | [IMM Q2][q2] Table 13-47; [IMM Q3][q3] Table 13-47, p. 53 | corrected | $1,895.3M. $1,875.3M stands only in the report's overview; the tables and the 98.2% growth rate give $1,895.3M |
| 2026/27 revenue $3,755.8M; 134,067, 5,296 and 15,538 row checks; Western Hub to DOM prices | [Round 1 to 4 workbooks][rd4] | confirmed | Recomputed: $3,755,757,643 |
| 2025/26 profit $2.2B, 89.2% financial, $0.44/MWh, 73.2%, 86.2%, January 2026 | [IMM Q2][q2] pp. 960-961, 1015, Tables 13-47, 13-48 | confirmed | "Accounts with no physical assets" was wrong; it is the monitor's account classification |
| September 2026 88%; period +$279.1M | [PJM operations report][mc] slide 48 | confirmed | IMM Q3 gives 88.3% |
| MISO: obligations only, price from shadow prices, seasons and peak hours, no real-time cover, funding rule | [BPM-004][b4] §4.3(e), §4.10.7, §4.10.8.1; [MS-OP-029][op29] C.1, C.7, C.8 | confirmed | r59 replaced by r61 |
| ISO-NE target, pool, year-end interest, on-peak hours, option condition | [MR1][mr1] III.5.2.4 to .6, III.7.3.4, III.7.3.12 | confirmed | |
| ISO-NE latest result "not read" | [ISO-NE IMM 2025][amr] §9.2.2, pp. 193-194 | corrected | Fully funded, $8M surplus |
| NYISO Formula N-4; holders paid in full | [NYISO OATT][nyo] 20.2.3, 20.2.4.1 | confirmed | |
| NYISO terms "not read" | [NYISO OATT][nyo] 19.8.4, 19.8.5, pp. 1427-1429 | corrected | Filled in |
| NYISO sign "not tested against Formula N-4" | [NYISO MST][nym] 17.1.1, p. 564 | corrected | The tariff adds congestion like other ISOs. Only the posted files flip it |
| Posted NYISO files carry the opposite sign | [NYISO LBMP deck](https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6) pp. 8, 32; [EIA zone prices](https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv) | confirmed | LBMP = Energy + Loss - Congestion. The deck was read by another session. In EIA's copy only that sign gives all 11 zones one energy price: 9,312 of 9,312 congested day-ahead hours, 37,327 of 37,327 real-time intervals |
| NYISO $62M surplus, $31M shortfall | [Potomac NYISO 2025][nysom] printed p. 162 | confirmed | Net $31M surplus added |
| ERCOT formula from a search summary | [Potomac ERCOT 2025][erc] printed pp. 59-60 | corrected | Now the market monitor's description. The Protocols did not open |
| ERCOT one-month CRRs, 36 months, NPRR 1288, shortfall order, $10M fund, $293M, November 2020, 99% | [Potomac ERCOT 2025][erc] printed pp. 65-69 | confirmed | |
| SPP terms, basis and shortfall rule "not read" | [Protocols 121][spp] §5, pp. 257-260; [Settlements Guide 3.1][sppg] §2.6.14 to .18 | corrected | Filled in |
| SPP 85%, 90-100%, $358M | [SPP MMU 2025][sppm] printed pp. 153, 181-183 | confirmed | |
| CAISO CRR | caiso.com | could not check | The lesson says so |
| Hub decomposition; price as an energy term plus shadow price × network sensitivity | [Hogan 2002][hog] printed pp. 28, 30 | confirmed | |
| Reference choice: NYISO fixed, PJM load-weighted | [NYISO MST][nym] 2.18, p. 58; [IMM 2025 Section 11][q11] p. 1 | confirmed | |
| MISO and ISO-NE prices of 2026-10-30, 16-hour averages 0.000 and -1.028 | [MISO file][mcsv]; [ISO-NE file][icsv] | confirmed | |
| Field and report names | [Data Miner API Guide][dmg] p. 17; [ERCOT api-specs][eapi] | confirmed | Replace two third-party sources |
| Parts 1 to 7 and the quiz | Python | confirmed | Every figure reproduces. Quiz 4 now says "before any month-end top-up" |

## `arr-fonlama`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Stage 1A 60% of NSPL (50% for point-to-point), Stage 1B, Stage 2 in two rounds, 10-year analysis | [M06][m06] §4.2 to §4.5 | confirmed | |
| Proration formula and Exhibit 1 (50 and 100 MW), 0.1 MW rounding | [M06][m06] §4.5, p. 30 | confirmed | |
| ARR target = MW / rounds × price difference; daily revenue test; negative targets paid in full | [M28][m28] §16.4, pp. 137-138; §17.1, pp. 139-140 | confirmed | M06 §8.2 says daily, M28 monthly |
| Self-schedule: 25% of the MW in each round | [M06][m06] §6.1, p. 45; [M28][m28] §17.1 | confirmed | |
| Five-stage excess waterfall, year-end uplift, negative month to operating reserve | [M28][m28] §8.4.2 to §8.4.4, pp. 98-100; [M06][m06] §8.4, §8.5 | confirmed | |
| Year-end surplus moved from FTR to ARR holders on 2018-06-01 | [M28][m28] revision history, Rev. 80 | confirmed | |
| Balancing congestion out of the pool; court ruling of 2018 | [M28][m28] §8.4.6; [D.C. Cir. 17-1101][dcc] | confirmed | |
| 1,626 participants, 131 parents, 26.5%, 3.4%, 55.7%, 65.7%, $2.2B, $1,578.4M, $595.3M, $227M, 90.0%, 21.4% | [IMM Q2][q2] | confirmed | |
| 2025/26 ARR targets $1,885.5M | [IMM Q2][q2] Table 13-10, p. 975, against Table 13-47 | corrected | $1,918.1M with all residual ARRs. $1,885.5M does not rebuild the published surplus |
| Example 7: gaps of 32.7 and 20.6 "not explained" | [IMM Q2][q2] Tables 13-10, 13-46, 13-47 | corrected | With Table 13-10 both years close: 239.9 + 522.1 = 762.0 and -236.1 + 196.2 = -39.9 |
| July 2025: first ARR deficiency | [IMM Q2][q2] p. 975 | confirmed | Added the size: $229,526 |
| 2025/26 annual auction revenue $1,875.3M | [IMM Q2][q2], [IMM Q3][q3] Table 13-47 | corrected | $1,895.3M |
| First four months of 2026/27 | [IMM Q3][q3] Table 13-47 | corrected | Added |
| Swapped rows in Table 13-47 | [IMM Q2][q2] Tables 13-47, 13-48 | confirmed | The Q3 edition prints the rows in the right order |
| Example 3: four round prices, $10,082,454 | [Round 1 to 4 workbooks][rd4] | confirmed | |
| $3,818.8M; DOM $1,482.7M on 24,678.1 MW; meaning of "Residual" | [Zonal ARR credit file][zon] and its footnotes | confirmed | |
| September 2026 88%, period +$279.1M | [PJM operations report][mc] slide 48 | confirmed | |
| MISO price formula and Exhibit 6-1; infeasible Stage 1A ARRs funded by uplift | [BPM-004][b4] §6.1, §6.2 | confirmed | |
| MISO penalty "read from exhibit values" | [BPM-004][b4] Exhibit 8-3, p. 172 | corrected | The manual prints the equation; the remark is gone |
| MISO `FTR_HR_ALC`, `FTR_FFG`, `FTR_GUL`; hourly, monthly, yearly steps | [MS-OP-029][op29] C.1 to C.8 | confirmed | r59 replaced by r61 |
| MISO fully funded in 2025; one-third proposal | [Potomac MISO 2025][misom] printed p. 53 | confirmed | |
| SPP ARRs "updated from OASIS" (consultant report); where the surplus goes | [Protocols 121][spp] §5.1; [Settlements Guide 3.1][sppg] §2.6.15 to .18 | corrected | Now the SPP rule |
| SPP 85%, $358M, 128% | [SPP MMU 2025][sppm] printed pp. 152-153, 181-183 | confirmed | |
| NYISO: no ARRs, N-1, N-15, owners carry the gap | [NYISO OATT][nyo] 20.2.1, 20.2.5, 20.3 | confirmed | |
| NYISO Formula N-5 cut short, flows read as day-ahead flow and auction limit | [NYISO OATT][nyo] 20.2.4.1, 20.2.4.2.2 | corrected | Full formula. Both flows are the TCC set's flows; ratings enter through a separate term |
| Example 6, NYISO cell: -60 × (400 - 500) = $6,000 | [NYISO OATT][nyo] 20.2.1, 20.2.4.1 | corrected | -$6,000, a charge to the responsible owner. Net Congestion Rents is then zero, not -$6,000. Quiz 5 reworded |
| "NYISO's sign is opposite" | [NYISO MST][nym] 17.1.1 | corrected | Not in the tariff |
| Posted NYISO files carry the opposite sign | [NYISO LBMP deck](https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6) pp. 8, 32; [EIA zone prices](https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv) | confirmed | Same check as in `ftr-temelleri` |
| ISO-NE ARRs "not in the notes", result "not read" | [MR1 Appendix C][mr1c] III.C.1 to III.C.8; [ISO-NE IMM 2025][amr] pp. 193-194 | corrected | ARRs exist; 2025 fully funded, $8M surplus |
| ERCOT CARD, PCRR, shortfall order, $293M, $33M, 99%, November 2020 | [Potomac ERCOT 2025][erc] printed pp. 65-69 | confirmed | The Protocols did not open |
| ERCOT payment formula from a search summary | [Potomac ERCOT 2025][erc] printed pp. 59-60 | corrected | |
| CAISO row from a search summary | caiso.com | could not check | Claims removed; the row says "not read" |
| Shortfall identity μ × (auction flow - limit) | [Hogan 2002][hog] printed p. 28 | confirmed | |
| Examples 1 to 7 and the quiz | Python and HiGHS | confirmed | All other figures reproduce |

## `sft-muzayede`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| DC model, outage rules, uncompensated flow, normal and emergency limits, option counterflow ignored | [M06][m06] §9.1, pp. 60-61; §10.1, p. 63 | confirmed | |
| Feasibility definition, theorem, "some control setting" | [Hogan 2002][hog] printed pp. 28-29, eq. (13), (14) | confirmed | Long quotation replaced by a paraphrase |
| LODF formula | Python, network rebuilt without the line | confirmed | No tariff text; the lesson says so |
| Obligation and option prices from shadow prices; OTDF | [BPM-004][b4] §4.10.7, p. 145 | confirmed | |
| PJM pricing rules: A-B = -(B-A), option price at least the obligation price, $0 bids, options under $1 | [M06][m06] §6.1, §6.2, p. 45 | confirmed | |
| PJM auctions: 5 rounds of 20%, 4 of 25%, one monthly round, 20,000 quotes | [M06][m06] §6.1, pp. 42-43, 48 | confirmed | |
| MISO: 3 rounds, eight auctions, ±$150,000/MW since 2023-04-06, obligations only | [BPM-004][b4] p. 3, §4.3, §4.10.8, pp. 141-147 | confirmed | |
| MISO 90%, one-third proposal | [Potomac MISO 2025][misom] printed p. 53 and recommendation list | confirmed | |
| ERCOT auctions, NPRR 1288, 90%, obligations and options | [Potomac ERCOT 2025][erc] printed pp. 60, 65, 68 | corrected | Option and obligation were cited to a search summary |
| NYISO capacity share "not read" | [NYISO OATT][nyo] 19.8.4, 19.8.5 | corrected | The ISO sets and announces each round's share; rounds and terms added |
| ISO-NE capacity share "not read" | [MR1][mr1] III.7.1.1, p. 159 | corrected | 25%, then 50%; monthly 50%, then all |
| SPP auction rules "could not be read" | [Protocols 121][spp] p. 48, §5.4, §5.7, Exhibit 5-2 | corrected | Row added: 100%, 90%, 60% |
| CAISO auction rules | caiso.com | could not check | Not in the table; the lesson says why |
| Who bears a shortfall: PJM, MISO, ISO-NE, NYISO, ERCOT | [M28][m28] §8.4; [MS-OP-029][op29]; [MR1][mr1] III.5.2; [NYISO OATT][nyo] 20.2; [Potomac ERCOT 2025][erc] pp. 67-69 | confirmed | |
| SPP shortfall rule "not read" | [Settlements Guide 3.1][sppg] §2.6.14 to .17 | corrected | Daily uplift by absolute hourly TCR amounts, then paybacks |
| NYISO Formula N-5 cut short; "relaxing the limit lowers cost" | [NYISO OATT][nyo] 20.2.4.1 | corrected | Full formula and sign factor |
| Step 9, N-5: -60 × (400 - 500) = 6,000 | [NYISO OATT][nyo] 20.2.4.1 | corrected | -60 × [0 + 100] = -6,000, a charge |
| No general proof in the nonlinear model (search summary) | [Lesieutre and Hiskens 2005][lh] §V, §VI | corrected | Paper read; it gives counterexamples |
| Merchant investment: conditions and lumpy expansion | Joskow and Tirole, NBER WP 9534, pp. 16-17, 23, from the text copy in `data/text/papers/` | confirmed | The NBER PDF returned 403 today; the [landing page][nber] opened |
| PJM and MISO monitors on "revenue inadequacy" | [IMM Q2][q2] pp. 961, 1015; [Potomac MISO 2025][misom] p. 53 | confirmed | Quotations shortened |
| Buys, sells and net per round; $3,755.8M; row checks; Western Hub to DOM | [Round 1 to 4 workbooks][rd4] | confirmed | Recomputed |
| 987 constraints in Round 4 | [Round 4 workbook][rd4] | confirmed | Now "constraint rows that bind in at least one time block" |
| Sign of `Marginal Value` "may not match" | [Round 1 to 4 workbooks][rd4] | corrected | All 7,702 values are negative |
| Report names: PJM input files, MISO `da_bc.xls`, ERCOT NP4-191-CD, ISO-NE pages | [PJM FTR page][ftrp]; docs.misoenergy.org; [ERCOT api-specs][eapi]; iso-ne.com | confirmed | |
| Steps 1 to 10 and the quiz | Python and HiGHS | confirmed | Every other figure reproduces, including the award ranges and the 620 and 600 MW cases |

## `sanal-islemler`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| INC, DEC and UTC settlement; 12-interval mean; three LMP components | [M28][m28] §3.8, pp. 26-28; §8.2.1, §8.2.2, §9.2.2 | confirmed | |
| UTC: maximum spread, ±$50/MWh, clearing inequality | [OA][oa] Sch. 1 §1.10.1A(c-1); [M11][m11] §2.3.2.3 | corrected | Rested on "the notes' reading"; the OA states the rule. Stamp is now 2026-12-01 |
| INC and DEC locations, $2,000/MWh, 3,000 segments | [OA][oa] §1.10.1A(c-2), (c-3); [M11][m11] §2.3.2.2 | confirmed | |
| Clearing prices against settlement prices | [IMM Q2 §3][q23] PDF p. 75 | corrected | Added: dispatch run clears, pricing run settles |
| Day-ahead and balancing operating reserve allocation, deviations, netting, 5% and 5 MWh | [M28][m28] §5.3.1, §5.3.2.1 to .5, pp. 65-70 | confirmed | |
| Who pays Dispatch Differential LOC | [M28][m28] §5.3.6, p. 70 | corrected | Real-time load plus exports; the lesson said it was not listed |
| Rate averages, first half 2025 and 2026; who pays which rate | [IMM Q2 §4][q24] Tables 4-13, 4-14, PDF pp. 16-17 | confirmed | Page rendered |
| LOC maximum of $31.756, $1,587.80, 4.35 times | [IMM Q2 §4][q24] Table 4-13 | corrected | Removed. The maximum column has a value below its own average |
| January to September 2026 averages | [IMM Q3 §4][q34] Table 4-15, printed p. 340 | confirmed | Added: 3.092 and 2.152 for an INC |
| UTC volume, bids, counts, shares, financial share, false arbitrage, fast-start effect | [IMM Q2 §3][q23] PDF pp. 44-51, 69-76 | confirmed | |
| Profit "may or may not" be after uplift | [IMM Q2 §3][q23] PDF pp. 50, 70, note 68 | corrected | It is after uplift; the UTC legs reproduce 77.2 |
| $24.5M on 2026-05-26; recommendations | [IMM Q2 §1][q21] PDF pp. 36-38 | confirmed | |
| 2018 order, 46 aggregates, uplift on UTCs since 2020-11-01, EL14-37 | [IMM Q2 §3][q23] PDF pp. 44, 73; [M28][m28] Rev. 84 note | confirmed | |
| MISO: virtual volume, sign, RSG channels, balance constraint | [MS-OP-029][op29] B.13, D.14, D.17; BPM-005 §2.8.3; [BPM-002][b2] Att. B §4.2.5.1, pp. 124-125 | confirmed | r61, r29 and r27 now |
| SPP: formula and locations | [Settlements Guide 3.1][sppg] §2.6.3, §2.7.3; [Protocols 121][spp] §4.2.2.6 | corrected | "Locations not given" became any biddable Settlement Location, with the exceptions |
| NYISO: zone settlement, bid data after three months | [NYISO MST][nym] §4.5.1, §4.5.4, §6.3 | confirmed | Long quotation paraphrased |
| ISO-NE settlement "not read"; price "must" be stated | [MR1][mr1] item (k), III.3.2.1(a), (d), (g) | corrected | RT LMP on the five-minute deviation; price is optional |
| MISO monitor: 57%, matched 1,694 MW, Table 2, recommendation 2012-5 | [Potomac MISO 2025][misom] printed pp. 36-37, PDF p. 132 | confirmed | |
| $22.5M "is our sum" | [Potomac MISO 2025][misom] printed p. 37 | corrected | The monitor prints it; $103.1M is the sum of two rows |
| ERCOT PTP 10.9%, recommendation 2020-4, RTC+B, virtual AS from 2025-12-06 | [Potomac ERCOT 2025][erc] PDF pp. 74-79, 153, 160 | confirmed | |
| ISO-NE over-allocation; 0.63, 0.16, under 0.10 | [EMM 2025][emm] PDF p. 24, Table 2 | confirmed | |
| SPP virtual profit 261 and 123.3; 52.8% | [SPP MMU 2025][sppm] PDF p. 79 | confirmed | The share is recomputed |
| Jha and Wolak | [AEA article page][jw], abstract | confirmed | Paper not read; the claim is in the abstract |
| PJM feeds and fields | [Data Miner 2 API guide][dmg] | corrected | Were from client code. Daily rate feed found: `prelim_or_rates` |
| ERCOT report names | [ERCOT api-specs][eapi] | corrected | Were from a secondary source |
| MISO files | [2026-09-01 bids][mbid]; [2026-11-01 `da_ex_rg`][mrg] | confirmed | Opened. Type letters tested against prices |
| SPP virtual clearing file | [SPP data guide v36][sppd], guide text and DA-VC sample | corrected | Totals are by MOA, not by zone; the live portal did not answer |
| CAISO convergence bids | caiso.com | could not check | Labelled in the table |
| Examples 1 to 8 and the quiz | Python | confirmed | |

## `baz-riski`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Basis, hub average and hedge algebra | [BPM-002][b2] §5.1.2, eq. 5-12, p. 203; Python | confirmed | r27. The ZIP holds the main text only as a redline |
| An FTR leaves losses open; no protection against real-time congestion | [M06][m06] §6.1, p. 45; [BPM-004][b4] §4.3(e), p. 132 | confirmed | Two long quotations paraphrased |
| Splitting an FTR through a hub | [Hogan 2002][hog] PDF p. 30 | confirmed | |
| What the right pays: PJM, MISO, ISO-NE, NYISO | [M06][m06] §8.3; [MS-OP-029][op29] C.1, p. 140; [MR1][mr1] III.5.2.4; [NYISO OATT][nyo] 20.2.3 | confirmed | ISO-NE citation to III.7.3.4 removed: that is the on-peak definition |
| ERCOT CRR payment, table and quiz 4 | [Potomac ERCOT 2025][erc] printed pp. 59-60 | corrected | Rested on a search summary |
| SPP TCR payment "not read" | [Settlements Guide 3.1][sppg] §2.6.14 | corrected | Day-ahead MCC difference |
| CAISO CRR and hub data | caiso.com | could not check | Field and hub names removed; row labelled |
| MISO and ISO-NE hub weights | [BPM-002][b2] p. 203; [MR1][mr1] III.2.8, p. 117 | confirmed | |
| SPP hub weights | [Protocols 121][spp] §4.5.4.1 | corrected | Fixed in advance, not just "set by SPP". 120a to 121: the text is word for word the same |
| PJM: 12 hubs, 25 buses at `AEP GEN HUB` | [Hub definitions][hubd], file updated 2026-12-16 | confirmed | File date moved from 2026-09-16 |
| NYISO "no hubs in the tariff text" | [NYISO MST][nym] definitions, §4.5.5, §17.1.5 | corrected | A Trading Hub is defined and priced at its zone's LBMP |
| ERCOT hub weights | ercot.com | could not check | Labelled |
| SPP MEC 26.93 and 23.45 | [SPP data guide v36][sppd], DA-LMP-SL sample | confirmed | A second hour added: 201.86 and 18.61 |
| ICE: no product named "Basis", 12 energy plus congestion contracts, ADR terms | [ICE codes][ice]; [product 81935217][adr] | confirmed | 972 electricity rows, read 2026-12-28 |
| Nodal Exchange listing | [Nodal power page][nodal] | confirmed | Settlement choices added |
| Mid C and Palo Verde | [EIA wholesale page][eiaw] | confirmed | |
| Bank hedge | [Bartlett, RFF WP 19-06][rff] PDF pp. 11-12 | confirmed | |
| August 2019: hub $9,000, node $1,000 | [Norton Rose Fulbright article][nrf] | could not check | Read, but it is a law firm's text; labelled secondary |
| Example B: ISO-NE HE18, component sums, on-peak average | [ISO-NE file][icsv] | corrected | 16-hour total is -$1,645.00, not -$1,644.80 (rounded average) |
| Example C: MISO HE18 | [MISO file][mcsv] | confirmed | `EAI.WSTMMP.ARR` is typed as a hub in the file; now said |
| Example E and quiz 3: Round 4 nodal prices | [Round 4 workbook][rd4] | confirmed | |
| Examples A and D, quiz 1 and 2 | Python | confirmed | |
| NYISO sign, quiz 5 | [NYISO MST][nym] §17.1.1 | corrected | The tariff adds congestion. The quiz states the rule as given. The posted sign is confirmed, see `ftr-temelleri` |
| Field names | [Data Miner 2 API guide][dmg]; [ERCOT api-specs][eapi] | corrected | Were from client code. NYISO names stay secondary |

## `teminat-kurallari`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| FTR credit requirement: outer zero, 10-cent floor, realized gains outside the inner max | [OATT Att. Q][oatt] §VI.C; [Credit Overview][pco] steps 9-13, pp. 32-33 | confirmed | Stamp 2026-03-10, ER27-34-000. The lesson had ER26-980-000 |
| Initial margin: 99%, straight sum long term, 20% and 80% for the balance of the planning period | [OATT Att. Q][oatt] §VI.C(a) | confirmed | Scenario length and weights are not printed; said in the lesson |
| Option margin: cost less Historical Value, 50/30/20, 10% adjustment | [OATT][oatt] §VI.C(a)(ii) and definitions E-F | confirmed | |
| Whether a negative option term offsets others | [OATT][oatt] definition of the monthly contribution; [Credit Overview][pco] p. 32 | corrected | Was "the note does not say". Zero before clearing, may offset within a month after |
| ARR credits and MTA | [OATT Att. Q][oatt] §VI.C(b), (c); [Credit Overview][pco] pp. 32-33 | confirmed | Month-by-month rule added |
| NRP: 97th percentile, same two months of the prior year | [OATT][oatt] definition N; [Credit Overview][pco] p. 22 | confirmed | Absolute value added. 1,488 hours in July-August, 44th highest |
| UTC exposure: where the zero floor applies | [OATT Att. Q][oatt] §VI.A.2; [Credit Overview][pco] p. 39 | corrected | The lesson called it ambiguous and left the bid term unfloored. PJM's example (total 377.30, re-added) floors both |
| UTC reference price percentiles and counterflow test | [OATT][oatt] definition U; [Credit Overview][pco] p. 23 | confirmed | Tariff says average real-time value, overview and feed say day-ahead; stated |
| Forfeiture test, attributable amount, profit cap | [OA Sch. 1][oa] §5.2.1(b), (c); [M06][m06] §8.6, p. 58 | corrected | Condition (ii) was missing: the virtuals must have raised the FTR's value |
| 10% of the line limit | [Q2 2026][q2] PDF p. 79 | confirmed | The monitor's reading; the tariff's literal wording now stated |
| Rule history | [Q2 2026][q2] PDF pp. 77-79 | confirmed | Exact dates and citations added; the FERC orders themselves were not opened |
| 97% proposed, 99% directed 2023-09-21 | [Q2 2026][q2] PDF p. 77 | confirmed | |
| Order 741: end of unsecured FTR credit, effective 2010-11-26 | [75 FR 65942][o741] P 70 | confirmed | |
| Order 741 makes the RTO a party to each transaction | [75 FR 65942][o741] P 116-117 | corrected | That was the proposal. The final rule gives four options |
| GreenHat: date, amounts, rule changes | [2018 report][s18] PDF pp. 4, 40; [2020 report][s20] PDF p. 37 | confirmed | |
| Defaults in 2026; forfeitures $6,687,074, 67.2%, 86.4% | [Q2 2026][q2] PDF pp. 7, 77, 80; [Q3 2026][q3] PDF pp. 7, 73 | confirmed | Q3 row added: $2,548,468 in four months |
| NYISO virtual credit: percentiles, weights, 33 and 28 groups | [NYISO MST][nym] §26.4.2.6 | confirmed | Stamp 2026-10-21, ER26-3586-000 |
| MISO collateral, "search summary only" and "not read" | [Attachment L][atl] PDF pp. 56-61, 74-75 | corrected | Five business days confirmed; virtual formula filled in |
| ERCOT TPE, TPEA, TPES, $6.86 billion | [Potomac ERCOT 2025][erc] PDF p. 76 | confirmed | "Most of the collateral" reworded to "larger part of TPE" |
| CAISO row | caiso.com | could not check | The claim from a search summary was removed; row labelled |
| "No published reference price file" | [Data Miner 2 API guide][dmg] | corrected | `nodal_refe_prices_incdec` and `utc_bid_screening` exist |
| Examples 1 to 4, change table and quiz 1 to 5 | Python | confirmed | Example 3 now says why its two reference prices differ |

## `vadeli-urunler`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| PMI, PJC, OPJ, PMJ, ERN, PDQ terms | ICE pages: [PMI][pmi], [PJC][pjc], [OPJ][opj], [ERN][ern], [PDQ][pdq], and [product list][ice] | confirmed | Read 2026-12-28; read dates updated |
| OPJ averages days equally ("our reading") | [OPJ][opj] Description and Specified Price | corrected | The contract text says so. Inference label removed |
| Peak windows: PJM, ERCOT North, MISO, ISO-NE | [M06][m06] §6.1; [ERN][ern]; [BPM-004][b4] §4.10.8.1(c), p. 146; [MR1][mr1] III.7.3.4 | confirmed | |
| Six holidays; Sunday moves to Monday | [BPM-004][b4] §4.10.8.1(c), p. 146 | confirmed | NERC's own list did not open (404) |
| Western Hub, 89 buses | [Hub definitions][hubd] | confirmed | |
| Nodal Exchange "specifications not read" | [Rulebook Appendix A][nxa] PDF p. 694 (FKF) | corrected | Off-peak settles on the average of all off-peak hours, unlike ICE OPJ. Now taught |
| Nodal options: 8 locations, 3 calendar-year hubs | [Nodal contract list][nxl] | corrected | 15 and 14 in the list; the web page still says 8 |
| Hourly contracts at 7 locations | [Nodal contract list][nxl]; [power page][nodal] | confirmed | |
| CME L1: 5 MW, 80 MWh per peak day, multiples of peak days | [NYMEX 13-548][ny13] PDF p. 11 | confirmed | CFTC copy, 2013. Lesson says the current rulebook did not open |
| CME L1 option: one future per peak day | [NYMEX 14-457R][ny14] 1177101.B, PDF p. 9 | confirmed | CFTC copy |
| CME: position turns into daily futures; APOs in Chapter 1392 | cmegroup.com | could not check | Both claims removed |
| ADR index; what is left after shorting Western Hub | [ADR][adr]; [PJP][pjp] | corrected | Energy cancels exactly. Short PJP leaves congestion only; short the plain DA future leaves the loss component |
| Monthly option and APO terms, strikes | [Option on PMI][opmi]; [PJG][pjg] | confirmed | APO exercises into PMI after month end; added |
| Daily look-back and weekly options "not read" | [Option on PDQ][opdq]; [PJH][pjh] | corrected | European, automatic, sizes added |
| Hour counts, planning year, ATC, lots, P&L, margin path, lock-in (A to E) | Python calendar | confirmed | |
| Off-peak average (F) and quiz 3 | Python; [OPJ][opj] | confirmed | Quiz text no longer says "assume" |
| Black-76 (H), quiz 4 | [Texas lecture note][utx] p. 2; Python; 2,000-step tree | confirmed | Formula had no source |
| APO by moment matching (I, J), quiz 5 | [arXiv 2302.08041][arx] §1; Python | confirmed | Two old simulation figures could not be repeated; replaced by $8.93, standard error $0.06 |
| EIA row for 2026-10-28; no ERCOT North rows | [EIA wholesale page][eiaw], 2026 file | confirmed | |
| Open interest 402,808 and 260,099; unit texts; Tuesday and Friday | [CFTC data][cot]; [CFTC notes][cotx] | confirmed | 2026-12-21 figures added |
| Data Miner field names | [Data Miner 2 API guide][dmg] | confirmed | Source was client code; `total_lmp_rt` named |

## `ppa`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| VPPA: no delivery, monthly difference against the strike, who pays in each direction, RECs | [EPA guide][epa] pp. 4-6 to 4-8 | confirmed | Rested on law-firm text; now on EPA |
| Contract term 15 to 20 years (panelist) | [EPA guide][epa] p. 4-6; [High 5 Solar PPA][h5] cover | corrected | EPA: often 10 to 20 years. High 5 Solar is 15 |
| Busbar PPA: fixed price per MWh, buyer carries the node price | [High 5 Solar PPA][h5] Exhibit C(a), D(iii), PDF pp. 82, 85 | confirmed | Contract text. Pays nothing above 115% of expected yearly energy; added |
| Physical PPA needs retail choice and the same market | [EPA guide][epa] p. 4-6; [LevelTen][lt19] | confirmed | |
| Hub-settled swap on actual output; bank hedge, P99 volume, synthetic PPA, proxy revenue swap | [RFF WP 19-06][rff] PDF pp. 11-15 | confirmed | |
| Fixed shape, basis impact, index mismatch, sign trap | [ENGIE slides][engie] PDF pp. 18-22 | confirmed | The slide's minus sign is wrong as the lesson says; p. 20 uses plus |
| Text of a signed VPPA | none | could not check | sec.gov answered 403 and no public copy was found. The lesson says so |
| Three-term, flat-block and index identities | algebra, Python | confirmed | Tested on random inputs |
| Steps 1 to 10, monthly scale, quiz 1 to 4 | Python | confirmed | Same formulas as the lab's `compute` |
| Floor levels; why buyers and developers choose an index | [Norton Rose 2020][nrf] | confirmed | Secondary, labelled |
| August 2019: hub $9,000, node $1,000 | [Norton Rose 2020][nrf] | could not check | Secondary only; ercot.com refused. Labelled |
| 50 MWh at $20, bought back at $9,000: $449,000 | [Norton Rose 2019][nrf19] | confirmed | Secondary |
| Banks price basis risk higher; siting near load; merchant tail; VPPA quote | [Cost of capital 2026][coc]; [M&A panel][mna] | confirmed | Panelist opinions, labelled |
| LevelTen P25 $64.23 and $68.27, offers not signed prices | [LevelTen Q3 2026][lt] | confirmed | |
| Solar PPAs $25-35 and $45-80; 2025 value $41 | [LBNL slides][lbnl] p. 4 | corrected | The $41 is energy plus capacity; now stated |
| LBNL plant data, "only the title was read" | [OEDI 8783][oedi] | corrected | Hourly generation estimates and yearly values, 2012-2025. The LBNL page (403) was dropped |
| 3.1 cents per kWh for 2026; end of the credit for wind and solar | [91 FR, 2026-09-04][fr45]; [P.L. 119-21][obb] §70512(a), (l)(4) | confirmed | |
| HCAP $5,000 | [16 TAC §25.509][tac] | confirmed | |
| PJM bilateral records left out of deviations since 2018-11-01 | [M28][m28] §5.3.2.4, §5.3.2.5 | confirmed | Rev. 105; withdrawals and injections |
| FTR does not cover losses; quiz 5 | [M06][m06] §6.1; [MR1][mr1] III.5.2.4 | confirmed | |
| MISO wind under-scheduling, contracts and RSG | [MISO IMM 2025][misom] PDF pp. 14, 74 | confirmed | |
| ERCOT CRR pays the price difference | [Potomac ERCOT 2025][erc] pp. 59-60 | corrected | Source was a search summary |
| "The NYISO tariff has no hubs" | [NYISO MST][nym] §17.1.5 and definitions | corrected | It defines Trading Hubs, priced at the zone LBMP |
| CAISO fourth price component; OASIS names | caiso.com | could not check | Now labelled not verified |
| Basis split on 2026-10-30, HE18 | [MISO file][mcsv]; [ISO-NE file][icsv] | confirmed | MISO types the first location as a hub; wording fixed |
| File and field names: PJM, MISO, SPP, ERCOT | [API guide][dmg]; [MISO real-time file][mrt]; [SPP guide v36][sppd]; [ERCOT api-specs][eapi] | confirmed | NYISO names stay labelled as client code |
| EQR: a row names the node; ERCOT outside | [PUDL dictionary][eqr]; [16 USC 824t(f)][usc]; [Order 917][o917] | corrected | It names the delivery location only if the contract does |

## Found on the way

Corrected after the lessons, on 2026-12-28:

- `kayip-firsat`, `uplift-mantigi` and `iki-asamali-uzlasma`, both languages: the maximum column of the monitor's Table 4-13 is out, with every number that rested on it. That column has impossible values. The January 2026 share of LOC credits ([IMM Q2 §4][q24] Table 4-6) now carries the point that an ordinary day is below the average.
- Labs `sanal-teklif` and `iki-uzlastirma`, both languages: the same maximum is out. `sanal-teklif` now says who pays Dispatch Differential LOC: real-time load and exports, [M28][m28] §5.3.6.
- 2025/26 annual FTR auction revenue is $1,895.3M ([IMM Q2][q2] Table 13-47), and ARR targets with all residual ARRs are $1,918.1M and $1,468.7M (Table 13-10). Corrected in `trading-risk.md`, research note 14, the EPTR report, its recovery file and two field guides.
- Order 741 leaves four options for netting (P 116-117). Making the RTO a party to each transaction was the proposal. Corrected in `trading-risk.md` and the Trading and Risk Management field guide.
- `uplift-isolar`, research notes 11 and 18, the EPTR report and the US Market Data Systems field guide quoted the same maximum column ($5.804, $31.756, $55.837, $7.967). The settlement track took these numbers out later the same day; see [its audit](lessons-2026-12-28-uzlasma.md).
- Research note 14 took the ERCOT CRR payment from a search summary. It now rests on the ERCOT monitor's 2025 report, pp. 59-60.

Not changed, because these files belong to other tracks or to the lead:

- `pjm-miso-veri` cited M11 Rev. 137 and BPM-002 r26, and `ceza-faktorleri` cited BPM-002 r26. Both moved to the editions in force later the same day.

[m06]: https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf
[m28]: https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf
[m11]: https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf
[q2]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf
[q3]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec13.pdf
[q11]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec11.pdf
[rd4]: https://www.pjm.com/-/media/DotCom/markets-ops/ftr/annual-ftr-auction/2026-2027/2026-2027-annual-auction-round-4-results.xlsx
[zon]: https://www.pjm.com/-/media/DotCom/markets-ops/ftr/annual-ftr-auction/2026-2027/2026-2027-nspl-arr-credits-zonal.xlsx
[mc]: https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf
[dcc]: https://media.cadc.uscourts.gov/judgments/docs/2018/06/17-1101-1735492.pdf
[b4]: https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip
[op29]: https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip
[misom]: https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf
[mr1]: https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf
[mr1c]: https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_c.pdf
[amr]: https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf
[nyo]: https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf
[nym]: https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf
[nysom]: https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf
[erc]: https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
[spp]: https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip
[sppg]: https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip
[sppm]: https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf
[hog]: https://belfercenter.org/sites/default/files/pantheon_files/files/publication/Financial%20Transmission%20Right%20Forumulations.pdf
[mcsv]: https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv
[icsv]: https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261030.csv
[dmg]: https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf
[eapi]: https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json
[lh]: https://web.eecs.umich.edu/~hiskens/publications/ps_nov05_1.pdf
[nber]: https://www.nber.org/papers/w9534
[ftrp]: https://www.pjm.com/markets-and-operations/ftr
[oa]: https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf
[q23]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf
[q24]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf
[q34]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec4.pdf
[q21]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf
[b2]: https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip
[emm]: https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf
[jw]: https://www.aeaweb.org/articles?id=10.1257/pol.20200234
[mbid]: https://docs.misoenergy.org/marketreports/20260901_bids_cb.zip
[mrg]: https://docs.misoenergy.org/marketreports/20261101_da_ex_rg.xlsx
[sppd]: https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip
[hubd]: https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-hub-definitions.xlsx
[ice]: https://www.ice.com/api/productguide/info/codes/all/csv
[adr]: https://www.ice.com/products/81935217
[nodal]: https://www.nodalexchange.com/products/power/
[eiaw]: https://www.eia.gov/electricity/wholesale/
[rff]: https://www.rff.org/documents/2008/WP_19-06_Bartlett.pdf
[nrf]: https://www.projectfinance.law/publications/2020/june/corporate-vppas-risks-and-sensitivities
[oatt]: https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf
[pco]: https://www.pjm.com/-/media/DotCom/documents/agreements/pjm-credit-overview.pdf
[atl]: https://docs.misoenergy.org/miso12-legalcontent/Attachment_L_-_Credit_Policy.pdf
[o741]: https://www.govinfo.gov/content/pkg/FR-2010-10-27/html/2010-27129.htm
[s18]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2018/2018-som-pjm-sec13.pdf
[s20]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2020/2020-som-pjm-sec13.pdf
[pmi]: https://www.ice.com/products/6590369
[opj]: https://www.ice.com/products/6590424
[pjc]: https://www.ice.com/products/6590366
[pdq]: https://www.ice.com/api/productguide/spec/6590473/pdf
[ern]: https://www.ice.com/products/6590337
[pjp]: https://www.ice.com/products/81935221
[opmi]: https://www.ice.com/products/6590526
[pjg]: https://www.ice.com/products/65898926
[opdq]: https://www.ice.com/products/6590536
[pjh]: https://www.ice.com/products/65898927
[nxa]: https://www.nodalexchange.com/wp-content/uploads/nodal-exchange-contract-specifications-rulebook-appendix-a.pdf
[nxl]: https://www.nodalexchange.com/files/autogenerated/Nodal_Exchange_Contracts.CSV
[ny13]: https://www.cftc.gov/sites/default/files/stellent/groups/public/@rulesandproducts/documents/ifdocs/rul122613nymex004.pdf
[ny14]: https://www.cftc.gov/sites/default/files/filings/ptc/15/01/ptc011615nymexdcm002.pdf
[utx]: https://web.ma.utexas.edu/users/mcudina/Lecture24_3.pdf
[arx]: https://arxiv.org/pdf/2302.08041
[cot]: https://publicreporting.cftc.gov/resource/72hh-3qpy.json
[cotx]: https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm
[epa]: https://www.epa.gov/sites/default/files/2018-08/documents/guide-purchasing-green-power-4.pdf
[h5]: https://files.cleanpoweralliance.org/uploads/2021/02/High-5-Solar-PUBLIC.pdf
[engie]: https://uh.edu/energy/_docs/andrepont-jordan-renewables-presentation-r1.pdf
[nrf19]: https://www.projectfinance.law/publications/2019/june/covariance-risk-what-it-is-and-how-to-manage-it
[coc]: https://www.projectfinance.law/publications/cost-of-capital-2026-outlook
[mna]: https://www.projectfinance.law/publications/ma-current-market-conditions
[lt]: https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026
[lt19]: https://www.leveltenenergy.com/post/physical-power-purchase-agreement-or-virtual-ppa
[lbnl]: https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf
[oedi]: https://data.openei.org/submissions/8783
[fr45]: https://www.govinfo.gov/content/pkg/FR-2026-09-04/pdf/2026-18105.pdf
[obb]: https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm
[tac]: https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509
[o917]: https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm
[eqr]: https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferceqr.html
[usc]: https://www.law.cornell.edu/uscode/text/16/824t
[mrt]: https://docs.misoenergy.org/marketreports/20261030_rt_lmp_final.csv
