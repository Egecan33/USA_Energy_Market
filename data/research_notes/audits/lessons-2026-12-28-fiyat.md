# Audit: the seven lessons of the `fiyat` track (issue #3)

Audited 2026-12-28, English and Turkish.

## Method

Each document, except the ones named below, was opened for this audit on 2026-12-28 and read from its own text; equations printed as images were read from the rendered page. Every worked example, table and quiz number was run again in Python, and the optimisation examples were solved again.

The verdict words are those of [lessons-2026-12-28.md](lessons-2026-12-28.md): "corrected" means that the source did not support the lesson and both languages were changed, and "could not check" means that no primary text was opened. Page numbers are PDF pages.

`ercot.com`, `caiso.com`, `nyiso.com`, `ferc.gov` and `cmegroup.com` do not answer here. Nothing was done to get around that.

Sections 4 and 6 of the ERCOT Nodal Protocols, ERCOT's Verifiable Cost Manual, and Section 39 and Appendix A of the CAISO tariff, were read the same day by another session, from the operators' own sites, on a network that these sites accept. Rows that rest on them cite section and page as that session recorded them. The same holds for NYISO's LBMP training deck. The texts were not opened a second time for this audit. Page numbers of Section 6 come from its table of contents.

## Result

| Lesson | Confirmed | Corrected | Could not check | Claims | Status |
|---|---:|---:|---:|---:|---|
| `hub-bolge-fiyati` | 19 | 7 | 2 | 28 | draft to verified |
| `lmp-bilesenleri` | 12 | 5 | 1 | 18 | draft to verified |
| `marjinal-kayip` | 14 | 5 | 2 | 21 | draft to verified |
| `piyasa-gucu` | 15 | 14 | 1 | 30 | draft to verified |
| `pricing-run` | 15 | 11 | 1 | 27 | draft to verified |
| `scuc-sced` | 20 | 11 | 1 | 32 | draft to verified |
| `teklif-siniri-negatif` | 21 | 16 | 2 | 39 | draft to verified |
| All | 116 | 69 | 10 | 195 | |

## Sources and revisions

| Source | Revision read |
|---|---|
| PJM Manuals | M03 Rev. 72 (2026-11-18), M06 Rev. 35, M11 Rev. 138 (2026-12-01), M15 Rev. 50 (2026-12-01), M28 Rev. 105 (2026-12-01), M29 Rev. 32 |
| PJM Operating Agreement | Merged tariff; Schedule 1 §6.4 effective 2026-05-26 |
| PJM market monitor | Technical Reference (2011-03-10), 2025 annual report, 2026 report for January to September (Sections 1, 3, 4) |
| MISO | BPM-002 r27 with Attachments B, C and D, BPM-005 r29, BPM-009 r25, MS-OP-029 r61; market monitor reports for 2025, winter and spring 2026 |
| SPP | Protocols 121 (2026-11-03, active), 120a (redline), Settlements Calculation Guide 3.1, Public Data Guide v36, Markets+ Protocols (2025-01-31), market monitor report for 2025 |
| ISO-NE | Market Rule 1 §III.1 to III.12, Appendix A (2026-10-22), Tariff Section I, Information Policy; external monitor report for 2025 |
| NYISO | Services Tariff and OATT as published in the tariff viewer; market monitor report for 2025; LBMP training deck, file date 2026-10-06, read by another session |
| EIA | NYISO zone prices: day-ahead hourly 2024 and 2025 (to 2025-06-24), real-time five-minute, first two quarters of 2025 |
| ERCOT Nodal Protocols | Sections 4 and 6, edition of 2026-12-01, and the Verifiable Cost Manual of 2026-12-01, read by another session |
| CAISO tariff | Section 39 (2026-05-01) and Appendix A (2026-05-29), read by another session |
| ERCOT, other | Public API specification, developer pages, 16 TAC §§25.501, 25.506, 25.509, Potomac Economics 2025 report |
| FERC | Orders 825, 831 and 917 and the fast-start proposal (81 FR 96391), all from govinfo.gov |

## The ERCOT cap outside this track

The same correction was made in these files on 2026-12-28. They are not in the counts above.

| File | Before | Now |
|---|---|---|
| `piyasa-haritasi` | Offer cap \$5,000; Load Zone formula not verified | Both caps, VOLL and the bus exception, floors, CAISO limits; the two Load Zone prices from [Section 6][np6] §6.6.1.2 and §6.6.3.2 |
| `ppa` | "Today's HCAP is \$5,000" | Both caps and the VOLL limit |
| `coverage.md`, Calculation 14 | Floors could not be read | Read |
| Concept notes `System-Wide Offer Cap`, `Scarcity Pricing`, and the definition in the registry | One cap | Both caps; VOLL as the limit on prices |
| Field guides: capacity, market data, regional markets, market design | One cap; CAISO limits unread | Both caps, VOLL, floors where the table has them, CAISO limits |

`lole-elcc` calls \$5,000 ERCOT's energy price cap, which is right for System Lambda. It was not changed.

## `hub-bolge-fiyati`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Hub price formula; MISO weights fixed at most hubs, ARR hubs use load zone weights | [BPM-002][b2] §5.1.2, eq. 5-12, p. 203; p. 40 | confirmed | r26 to r27 |
| SPP hub, MCC and MLC pass-through with weights that sum to 1.0; one MEC per BAA | [SPP Protocols 121][s121] §4.5.3.1, §4.5.4.1 | confirmed | 119 to 121 (2026-11-03) |
| ISO-NE hub is an arithmetic average; node criteria | [MR1][mr1] III.2.8 | confirmed | |
| PJM hub file: 12 hubs, `AEP GEN HUB` 25 buses | [Hub definitions][hub] (2026-12-16) | corrected | File reissued. Factors change between issues and larger hubs do not sum to exactly 1 |
| NYISO: 11 zones, no hub, zonal LBMP by component; misprint in the congestion sum | [NYISO MST][mst] §17.1.5 (2026-09-16), pp. 588-589 | confirmed | |
| Markets+ hub formula; October 2027 start | [Markets+ Protocols][mp] §4.5.5.1; [Markets+ page][mpw] | confirmed | |
| MISO zone weights: one set per day, seven days earlier | [BPM-002][b2] §5.1.3, eq. 5-13, p. 204; p. 40 | confirmed | Added the exception after a model update |
| ISO-NE zone weights and publication around the 20th | [MR1][mr1] III.2.7(a), (j) | confirmed | |
| PJM zone weights "not read" | [M28][m28] §3.6, §3.7, pp. 26-27 | corrected | Residual Metered Load weights are hourly; day-ahead uses the same hour one week earlier |
| SPP load weights | [SPP Protocols 121][s121] §4.1.2.1.6, §4.5.4.2 | corrected | Reference-day and latest State Estimator rule added |
| ERCOT hub and zone prices "not read" | [16 TAC §25.501][t501](e) to (h); [Protocols, Section 6][np6] §6.6.1.1, p. 6-139; §6.6.1.2, p. 6-142; §6.6.3.2, p. 6-182 | corrected | Resolved 2026-12-28. The outline comes from the Texas rule. The 15-minute equation (LMP plus energy RDPA, weighted by seconds, floor -\$251) and the load price `RTSPPEW` come from Section 6 |
| Hourly price is the time-weighted average of 5-minute prices | [BPM-002][b2] §9.1.5.1, p. 321; [MR1][mr1] III.2.5(b) | confirmed | |
| A missing MISO interval moves to the last or next interval | [BPM-002][b2] §9.1.5.1, p. 321 | corrected | The two neighbors split it, 7.5 minutes each. Example C2 and quiz 4 changed |
| PJM: generators 5-minute, 20% and 10 MWh test, load flat over the hour; Rev. 79 | [M28][m28] §1A.1, pp. 15-18; revision history | confirmed | |
| MISO: load on hourly volume and price, resources on 5-minute | [MS-OP-029][op29] r61, pp. 190-193, 350-351 | confirmed | r59 to r61 |
| SPP: 5-minute for load and resources, meter hierarchy | [Settlements Guide 3.1][sg] §2.7.1, pp. 295-298 | confirmed | |
| NYISO: RTD interval with $S_i/3600$ | [NYISO MST][mst] §4.5.2.1.1, §4.5.3.1 | confirmed | |
| ISO-NE load asset rule | [MR1][mr1] III.3.2.1.1(b), (g) | confirmed | Added the generator test in (c) |
| Order 825 and ERCOT | [81 FR 42882][o825], 18 CFR 35.28(g)(1)(vi) | confirmed | |
| ERCOT: 15-minute settlement, ORDC 57 hours, below $0.02/MWh, ASDCs, RDPA for each product | [ERCOT SOM 2025][esom], PDF pp. 27, 30, 165, 168 | confirmed | |
| ERCOT 15-minute shape, \$88.34 and \$1,250 examples, AS RDPA sign, `RTSPPEW` | [Protocols, Section 6][np6] §6.6.1.1, p. 6-139; §6.6.3.1(4); §6.6.3.2, p. 6-182; §6.5.7.3.1(2)(o), (p) | corrected | Resolved 2026-12-28. First removed, now back from the rule text, with the full formulas in `uzlasma-araligi`. The 10 MWh example has two results: \$1,250.00 for a trade, \$2,289.98 for metered generation, whose base points count as at least 0.001 MW. RDPA is the positive difference, pricing run minus dispatch. The \$88.34 example stays out |
| ERCOT bus weights inside hubs and Load Zones; the weights behind `RTSPPEW` | Not in the other session's record | could not check | Both lessons say that they do not give them |
| ERCOT RTC+B date, adder fields, report names, US-only access | [Release notes][ern]; [adder message][ead]; [API spec][eapi]; [limits][elim] | confirmed | |
| CAISO hub rule, FMM and RTD settlement, `MGHG` total | CAISO tariff | could not check | Closed. Labelled in the lesson as secondary |
| NYISO published congestion sign | [NYISO LBMP deck][lbmp] pp. 8, 32; [EIA zone prices][eiada], recomputed | confirmed | LBMP = Energy + Loss - Congestion. Only that sign gives all 11 zones one energy price: 9,312 of 9,312 congested day-ahead hours, 37,327 of 37,327 real-time intervals. Was labelled untested |
| ISO-NE, MISO and SPP data rows (hub, 32 nodes, Vermont, 2,628 MECs, zone range, `02X`) | The files named in the lesson | confirmed | Every figure reproduces |
| "A small component-level step may be hidden" in ISO-NE HE17 | 5-minute and hourly files for 2026-10-29 | corrected | Components are averaged and rounded one by one, then added: 1,157 of 1,207 locations |
| Examples A, B, C and quiz | Python | confirmed | Apart from the changed C2 and quiz 4 |

## `lmp-bilesenleri`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| $LMP=\lambda+MLC+MCC$; MCC and MLC signs; $S$ and $\mu$ definitions | [BPM-002][b2] §5.1.1, eq. 5-1 to 5-9, pp. 198-202; [SPP Protocols 121][s121] §4.5.3.1; [NYISO MST][mst] §17.1.1 | confirmed | MISO r26 to r27, SPP 120 to 121 |
| MISO builds the identity in a different order in each market | [BPM-002][b2] eq. 5-10, 5-11, p. 203 | confirmed | |
| MISO, SPP and NYISO reference buses | [BPM-002][b2] p. 199; [SPP Protocols 121][s121] §4.5.3.1; [NYISO MST][mst] §2.18 | confirmed | |
| PJM reference is load-weighted, "secondary source" | [PJM OA][oa] Sch. 1 §5.2.1(c); [IMM 2025 Sec. 11][imm11] | corrected | Now cited to the OA |
| ISO-NE reference "could not be read"; reserve effects in III.2.6.1 | [ISO-NE Section I][ne1] I.2.2; [MR1][mr1] III.2.5(a), III.2.6.1(a) | corrected | Definition read. Real-time rule is III.2.5(a) |
| PJM defines the components in words | [M11][m11] §2.2; [PJM OA][oa] Sch. 1 §2.5(c) | confirmed | Rev. 137 to 138 |
| $3,700 cap on the energy component | [M11][m11] §2.9 | confirmed | Added that the Congestion Price can also carry reserve penalty factors (§2.2) |
| Penalty factors $30,000 and $2,000 | [M11][m11] §2.17; [PJM OA][oa] Sch. 1 §5.6 | corrected | Values confirmed. Added: shared constraints default to $1,000, and the factor sets the shadow price in real time only |
| N+1 marginal resources | [M11][m11] §2.5.3.2 | confirmed | |
| NYISO Transmission Shortage Cost steps | [NYISO MST][mst] §17.1.4, pp. 585-587 | corrected | Six steps apply to most facilities, not all |
| ERCOT co-optimization since 2025-12-05 | [ERCOT SOM 2025][esom], PDF p. 160 | confirmed | |
| ERCOT and CAISO reference and component formula | Nodal Protocols, CAISO tariff | could not check | Closed. The table says so |
| NYISO posted congestion sign | [NYISO LBMP deck][lbmp] pp. 8, 32; [EIA zone prices][eiada], recomputed | confirmed | Same check as in `hub-bolge-fiyati`. The quiz and the table row now cite it |
| PJM feed and field names | [Data Miner 2 guide][dm2] | corrected | Now cited to PJM, not to client code |
| MISO, SPP, ISO-NE and ERCOT report and field names | Published files; [ERCOT API spec][eapi] | confirmed | |
| Triangle example, steps 1 to 9; rent sweep; negative-price case; five quiz answers | Python, two routes | confirmed | |
| ISO-NE and MISO rows; 28,968-row and 2,628-node tests; ex-ante 68.27; SPP row | The files named in the lesson | confirmed | Every figure reproduces |
| CAISO GHG $2.28 and $0.14 in May 2026 | [Utility Dive][ud] | confirmed | Press source, labelled |

## `marjinal-kayip`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Marginal loss on one line is twice the average | [IMM Technical Reference][imtr] eq. 0-4, 0-5, p. 23; derivation in code | confirmed | Replaces an IEEE paper that was cited but never read |
| MISO, SPP and NYISO loss formulas and signs | [BPM-002][b2] eq. 5-5, 5-6, p. 200; [SPP Protocols 121][s121] §4.5.3.1.1; [NYISO MST][mst] §17.1.1 | confirmed | r26 to r27, 120a to 121 |
| PJM loss sensitivity equation "not found" | [IMM Technical Reference][imtr] eq. 0-1, 0-9, 0-10, p. 22-24 | corrected | Penalty factor equation added. PJM's own manuals give words only ([M11][m11] §2.5.3.5, [OA][oa] Sch. 1 §2.5(c)) |
| PJM and ISO-NE references | [PJM OA][oa] Sch. 1 §5.2.1(c); [IMM 2025 Sec. 11][imm11]; [ISO-NE Section I][ne1] I.2.2 | corrected | ISO-NE definition read. It does not say where the reference is |
| $MEC_r$ is demand-weighted | [BPM-002][b2] eq. 5-9, p. 202 | confirmed | |
| PJM credit formula; non-firm export ratio | [M28][m28] §9.4, p. 110; [OA][oa] Sch. 1 §5.5 | confirmed | Rev. 104 to 105 |
| How PJM treats the negative energy line, "not shown" | [M28][m28] §9.4; [IMM 2025 Sec. 11][imm11] Table 11-44, p. 43 | corrected | It is netted before allocation. 2025: $1,503.3M, -$937.2M, surplus $565.2M |
| MISO loss distribution formulas | [MS-OP-029][op29] r61, D.2, pp. 194-202 | confirmed | r59 to r61 |
| MISO rebate terms "not explained" | [MS-OP-029][op29] r61, D.2, p. 194 | corrected | Loss rebates on grandfathered agreements |
| MISO uplift when no pool has a share | [MS-OP-029][op29] r61, D.13, p. 261 | confirmed | |
| SPP loss pools | [Settlements Guide 3.1][sg] §2.7.20, pp. 524-526 | confirmed | |
| NYISO residual loss payments | [NYISO MST][mst] §17.2.1.2; [NYISO OATT][noatt] §16.2.1.2 | corrected | Credited against the Residual Adjustment |
| ISO-NE Loss Revenue and its allocation | [MR1][mr1] III.3.2.1(j) to (m) | confirmed | |
| FTRs do not cover losses | [M06][m06] §6.1, p. 45; [MR1][mr1] III.5.2.4 | confirmed | |
| PJM bill lines | [M29][m29] Rev. 32 | confirmed | Source added |
| CAISO loss rule; ERCOT loss rule | CAISO tariff, Nodal Protocols | could not check | Closed. Labelled |
| NYISO and CAISO field names | `gridstatus` code | could not check | Labelled secondary |
| NYISO signs: congestion reversed, losses not | [NYISO LBMP deck][lbmp] pp. 8, 32; [EIA zone prices][eiada], recomputed | confirmed | Same check as in `hub-bolge-fiyati`. With the loss sign turned, no hour gives one energy price |
| Examples A, B, C and both references | Python: linearized loop and exact solution | confirmed | |
| Example D and ISO-NE on-peak averages | The files named in the lesson | confirmed | |
| Five quiz answers | Python and the rules above | confirmed | |

## `piyasa-gucu`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Stepped offer formula, heat rate, performance factor | [M15][m15] Rev. 50 §2.1, §2.2.4, §2.3.2, pp. 16-27 (page rendered) | confirmed | Rev. 48 to 50 |
| Double counting of the two adders "a decision made in the notes" | [M15][m15] §2.2.3, §2.3.2, §2.6, p. 31 | corrected | An adder can be stated per MMBtu or per MWh; the unit decides where it goes |
| 10% adder, $100 and $2,000 limits | [OA][oa] Sch. 1 §6.4.2(a)(ii), p. 455; [M15][m15] §2.9, p. 47 | confirmed | |
| Frequently mitigated units, LMP-based cap | [OA][oa] Sch. 1 §6.4.2(a)(i), (iii), pp. 455-456 | corrected | Figures added: 60, 70, 80% and $20, $30, $40 |
| Offers above $2,000 dispatched in merit order, LMP capped | [M11][m11] §2.7.4, p. 71; [Order 831][o831] | confirmed | |
| Fuel Cost Policy, daily validation | [M15][m15] §2.2, pp. 19, 23 | corrected | Exception for the temporary method; "or once a business day" |
| Manual's steam unit: 142.10 and 144.59 | [M15][m15] Att. B.2, pp. 129-131; Python | confirmed | |
| A failing owner "moves to its cost-based offer" | [OA][oa] Sch. 1 §6.4.1(a), (g), (h), pp. 452-455 | corrected | PJM uses the cheaper schedule. FERC's fix (189 FERC 61,060) not in effect: [IMM 2026 Q3][imm3q], p. 15 |
| RSI3 for energy "the notes' reading" | [IMM Technical Reference][imtr] eq. 0-1 to 0-6, pp. 45-47; [M11][m11] §3.4, p. 97 | corrected | The energy equation exists there. [IMM 2025 Sec. 3][imm3], p. 114 cites it |
| Effective cost formula from M11 §2.17 | [IMM Technical Reference][imtr] eq. 0-2, 0-3; [M11][m11] §2.17, p. 81 | corrected | §2.17 is about penalty factors. Replaced by (offer - SMP) / dfax |
| 3% dfax default, 150% screen, supplier basis | [OA][oa] Sch. 1 §6.4.1(f), p. 453 | confirmed | |
| Energy TPS in "the second stage" of day-ahead clearing | [IMM 2025 Sec. 3][imm3], pp. 116-117; [M11][m11] §2.5.2, §5 | corrected | It runs after the initial unit commitment run |
| Regulation TPS in ASO, `TPS Result` column | [M11][m11] §2.5.1, §3.4 | confirmed | Every half hour since Rev. 138 |
| 16.0%, 95.3%, 49.5%, -$0.16, 17.1%, parameter limits | [IMM 2025 Sec. 3][imm3], pp. 4-6, 34, 142 | confirmed | 2026 nine-month values added: 25.4%, 95.6%, $0.65 ([IMM 2026 Q3][imm3q], pp. 4-6) |
| MISO broad and narrow thresholds, examples 96/128 and 100/135 | [BPM-009][b9] r25 §6.4, §6.5, §7.1, §7.2, pp. 46-51, 65-67 | confirmed | Dynamic NCA added (§5.2.3) |
| MISO NCA definition, Default Offer, reference methods | [BPM-009][b9] §5.2.1, §6.9.1, §8.1 | confirmed | |
| NYISO thresholds | [NYISO MST][mst] §23.3.1.2.1, §23.3.2.1 | confirmed | |
| NYISO Constrained Area thresholds "not read" | [NYISO MST][mst] §23.3.1.2.2, §23.3.2.1.3, pp. 675-678 | corrected | Formula, term rows, table row and example added |
| ISO-NE structural, conduct and impact thresholds | [ISO-NE App. A][nea] III.A.5.2, III.A.5.5, pp. 26-32 | confirmed | |
| ISO-NE impact calculation "not read" | [ISO-NE App. A][nea] III.A.5.3, III.A.5.4, pp. 27-28 | corrected | Two LMPs in real time; node minus Hub in day-ahead |
| SPP conduct, gate and impact | [SPP Protocols 121][s121] §8.2.2.3, §8.2.2.7, §8.2.2.9, pp. 348, 357-360 | corrected | v120 to v121. Local Reliability Issue: 10% cap, no impact test |
| SPP redline, $16 reference | [SPP Protocols 120a][s120a] §8.2.2.3, RR695, p. 366 (page rendered) | corrected | The redline also deletes the $25 exemption, so the old "$20 today" was wrong |
| ERCOT two-step mitigation, Luminant's plan, system-level provision | [ERCOT SOM 2025][esom], pp. 135-136, 142-144 | confirmed | |
| ERCOT mitigated offer cap formula "not taught" | [Protocols, Section 4][np4] §4.4.9.4.1(1), pp. 4-50 to 4-53; [Section 6][np6] §6.5.7.3(14)(b)(i); [Verifiable Cost Manual][vcm] §3.4(1), p. 26 | corrected | Formula, nine terms and an illustrative case (\$43.50) added. The cap binds only a unit that fails the competitiveness test |
| CAISO local mitigation | Section 39 was read for the bid caps only | could not check | Not taught; the lesson says so in one line |
| MISO markup -1%, marginal costs above $2,000 | [MISO SOM 2025][msom], p. 10; [MISO IMM Winter 2026][mwin], p. 2 | confirmed | |
| Gas and power price in the example | [EIA Daily Prices][eia], table of 2026-12-23 | corrected | The 2026-11-01 table can no longer be opened. New inputs $1.22 and $28.17 |
| Gas example, 10% table, TPS table, load pocket LP, conduct table, five quizzes | Python (`linprog`, finite differences) | confirmed | All reproduce |
| Offer data: PJM, MISO, ISO-NE, NYISO, SPP, ERCOT delays | [OA][oa] §18.17.1(e); live MISO file `20260928_da_co.zip` (200) and `20260930` (404); [ISO-NE file][nefile]; [NYISO MST][mst] §6.3; [SPP Data Guide][spg]; [ERCOT API][eapi] | confirmed | |
| "Mitigation decisions are not published", "cost-based offers are confidential" | no text found | corrected | Now: no public feed found; Fuel Cost Policy goes to PJM and the monitor ([OA][oa] §1) |

## `pricing-run`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Two runs, integer relaxation, no new commitment in the pricing run | [M11][m11] Rev. 138 §2.1, §2.7, §5.2.7.1; [OA][oa] Sch. 1 §2.2 | confirmed | Rev. 137 to 138 |
| "Both runs consider the same constraints" | [M11][m11] §2.17, p. 81 | corrected | True, but day-ahead penalty factors differ: $30,000 in the dispatch run, $2,000 in the pricing run |
| PJM eligibility "minimum run time or minimum down time" | [OA][oa] Sch. 1 §2.2A(d); [M11][m11] §2.1.3 | corrected | A generator needs a run time of 1 hour or less; down time is for load response |
| PJM composite offer, 1/12 hour rounding, 5-minute floor, 1 hour day-ahead, $1,000 screen, $2,000 cap | [M11][m11] §2.3.6.3, §2.7.1, §2.7.5, §5.2.7.2; [OA][oa] Sch. 1 §2.4(b)-(d) | confirmed | |
| DDLOC formulas, who is eligible, who pays | [M28][m28] Rev. 105 §5.2.9, §5.3.6 | confirmed | Rev. 104 to 105 |
| General LOC formula | [M28][m28] §5.2.6.1 | corrected | The offer is the higher of the Committed and the Final Offer |
| General LOC is paid by deviations | [IMM 2026 Q3 Sec. 4][imm4q], Table 4-2, p. 9 | confirmed | Source added |
| MISO ex-ante and ex-post, settlement on ex-post, verification | [BPM-002][b2] r27 §4.3, §5.1, §9.1.3; [MS-OP-029][op29] r61 | confirmed | r26 to r27, r59 to r61 |
| ELMP objective and limits, offline conditions, 6% shift factor | [BPM-002][b2] Att. B §7.1.2, §7.2.1.1, §7.2.1.2, §7.2.1.4 | confirmed | |
| ELMP in real time | [BPM-002][b2] Att. D §6.1.2.1, §6.1.2.2, pp. 168-169 | corrected | Added: 5-minute rounding, division by 12, 1/3 hour spread for offline units |
| NYISO Adjusted Dispatch Costs, 30 minutes, second pass | [NYISO MST][mst] §2.6, §17.1.1.2, §17.1.2.1.2.2 | confirmed | Start-up rule added (start hour; about the first 15 minutes) |
| ISO-NE rule, 15-minute floor, $2,000 cap, State Estimator | [ISO-NE MR1][mr1] III.2.3, III.2.4; [Section I][ne1] I.2.2 | confirmed | 30-minute start criterion added |
| SPP formula and its own $30 and $45 example | [SPP Protocols 121][s121] §3.1.1, pp. 42-45 | confirmed | 120a to 121 |
| SPP eligibility | [SPP MMU 2025][smmu], p. 92 | confirmed | The protocols point to the tariff definition; the 10-minute test is from the monitor |
| CAISO has no fast-start pricing "as of 2025-05" | [ISO-NE EMM 2025][emm], p. 18; [BPA][bpa] | corrected | Now as of 2026-06, two secondary sources |
| ERCOT fast-start rule | ercot.com closed; [ERCOT SOM 2025][esom], p. 168 | could not check | Not taught; labelled. RDPA counterfactual run confirmed |
| PJM $72.54, $67.22, $5.32, $2.2 billion | [IMM 2026 Q3 Sec. 3][imm3q], pp. 2, 57-58, Table 3-32 | corrected | Nine months: $74.98, $66.07, $8.90, $5.6 billion. Day-ahead gap is -$1.66 |
| "Fern drove most of the gap" | [IMM 2026 Q3 Sec. 3][imm3q], pp. 13-14 | corrected | In part. Hot days in July and September too; July gap 40.1% |
| Virtual profits, "the source does not say so" | [IMM 2026 Q3 Sec. 3][imm3q], pp. 77-78 | corrected | It does. New values -$586.8, +$742.9, +$21.5 million |
| Uplift 2025: $764.8, $43.0, $2.1 million | [IMM 2025 Sec. 4][imm4], pp. 2-3 | confirmed | 2026 nine-month values added: $1,405.8, $208.9, $6.9 million ([IMM 2026 Q3 Sec. 4][imm4q], p. 8) |
| DDLOC rate $0.002, maximum $0.064 | [IMM 2026 Q3 Sec. 4][imm4q], Table 4-15, p. 18 | corrected | Now $0.010 and $0.851 |
| "Uplift by unit is private" | [Data Miner 2 guide][dm2], `gen_specific_uplift_credit`; [IMM 2026 Q3 Sec. 4][imm4q], Table 4-25 | corrected | It is public in PJM |
| MISO, NYISO and ISO-NE monitor views, $1.58, $3.7 | [MISO SOM 2025][msom], pp. 13, 64-65; [NYISO SOM 2025][nsom], pp. 23-24, 87, 192; [ISO-NE EMM 2025][emm], p. 14 | confirmed | $1.58 includes emergency pricing |
| "ELMP approximates the convex hull price" (IEEE paper, citation only) | [FERC NOPR, 81 FR 96391][fnopr], p. 96394 | corrected | Paper removed. The link between the two prices is now given as the lesson's own derivation |
| MISO 2026-11-01: 63,072 rows, 39,963, $0.071, $0.045, $2.53, INDIANA.HUB HE18 | [MISO file][mda] and its ex-ante twin; Python | confirmed | Column names are `HE 1`, not `HE1`; the [live table][mapi] has 316 nodes |
| PJM, NYISO, ERCOT field names | [Data Miner 2 guide][dm2]; [ERCOT EWS page][ead]; gridstatus code | confirmed | NYISO from a secondary source, labelled |
| Examples A to F, rule table, NYISO curve, five quizzes | Python (`linprog`, dual scan) | confirmed | All reproduce |

## `scuc-sced`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| MISO process order, SCUC objective, stepped offer curve | [BPM-002][b2] r27 Att. B §2 (p. 8), §4.1 (pp. 42-51) | confirmed | r26 to r27 |
| Power balance, loss rate on fixed demand only | [BPM-002][b2] Att. B §4.2.5.1, p. 125 | confirmed | |
| Start-up flag logic | [BPM-002][b2] Att. B §4.2.1.12, §4.2.1.13, p. 64 | confirmed | |
| Minimum run time constraint | [BPM-002][b2] Att. B §4.2.1.23, p. 70 | corrected | The rule covers the lesser of the run time and the hours left in the window |
| SCED objective, one hour, no start-up or no-load | [BPM-002][b2] Att. B §6.1, p. 157 | confirmed | |
| Reserve in the upper limit, downward regulation in the lower limit | [BPM-002][b2] Att. B §6.2.1.7, §6.2.1.9, pp. 177-179 | corrected | The quoted line was the pricing-run rule for online fast-start units (§7.2.1.4); now the dispatch rule |
| LMP components and shadow prices | [BPM-002][b2] §5.1.1.1 to §5.1.1.5, eq. 5-1 to 5-11, pp. 199-203 | confirmed | Each symbol now has its own equation |
| PJM ASO, IT SCED, RT SCED, no pricing run in RT SCED | [M11][m11] Rev. 138 §2.5.1 to §2.5.3, pp. 59-61 | confirmed | Rev. 137 to 138 |
| Achievable Target MW formula, target time of 8 to 10 minutes | [M11][m11] §2.5.3.3, pp. 61-62 | confirmed | The manual prints the formula |
| PJM intraday runs at 09:00, 14:15 and 18:00 | [M11][m11] §2.5.4, p. 66 | confirmed | |
| RSC 48-hour MILP, SPD LP, SFT AC contingency analysis | [M11][m11] §5.2.6, pp. 154-155; [OA][oa] Sch. 1 §2.6(a) | confirmed | |
| PJM single-contingency rule | [M03][m03] Rev. 72 §2.1, p. 31 | confirmed | Section and revision date added |
| MISO timeline, 5-minute targets, setpoints about every 4 seconds | [BPM-002][b2] Exhibit 2-1, p. 37 | confirmed | Page rendered |
| SPP two solutions, 09:30, 13:45 and 4-hour rules | [Protocols 121][s121] §3.1.1, §4.3.1, §4.3.2, §4.4.1 | corrected | v120 to 121; Day-Ahead RUC starts at 13:45 or 45 minutes after the results, whichever is later |
| Same run structure in five ISOs | [NYISO MST][mst] §17.1.3; [ISO-NE MR1][mr1] III.1.10.8(a), III.1.10.9 | corrected | In NYISO the forecast-load step is Pass 2 of the day-ahead run; ISO-NE puts forecast energy into the day-ahead run |
| NYISO RTC every 15 minutes, RTD five time points, third pass reserved | [NYISO MST][mst] §2, §4.4.2.1, §17.1.2.1 | confirmed | Day-ahead price comes from Pass 5 |
| ISO-NE Unit Dispatch System, State Estimator prices | [ISO-NE MR1][mr1] III.2.3, III.2.5, III.2.7A(e) | confirmed | |
| ERCOT day-ahead, DRUC and HRUC, co-optimization since 2025-12-05 | [ERCOT 2025 report][esom] pp. 25, 29-30, 100, 160; [16 TAC §25.501][t501] (c), (f) | confirmed | Market monitor and state rule; the lesson says so. "State of charge enters SCED" removed |
| ERCOT and CAISO engine details | ercot.com, caiso.com; run names from [gridstatus code][gsc] | could not check | Sites did not open; the lesson says it does not teach them |
| MISO VOLL | [BPM-002][b2] r27 §5.2.1, revision history | corrected | Added the separate $35,000 System VOLL |
| SPP expansion on 2026-04-01 | [SPP RTO Expansion][rtoe] | confirmed | |
| EDAM start and Portland General Electric entry | [PacifiCorp slides at BPA][bpaw] p. 86; [RTO Insider][rtoi] | confirmed | Portland date is press, open part only |
| PJM wind and solar dispatch, ER26-852-000 | [PJM MRC paper][mrcw] 2026-12-16 | corrected | Not part of Rev. 138; planned for 2027-02-01. Search summary replaced |
| 512 candidates, ranking, duals, money balance, steps 1 to 6 and 8 to 10 | Code: enumeration, LP duals and MILP | confirmed | All reproduced |
| Step 7, relaxing one rule at a time | Same code | corrected | With no reserve rule the optimum is a tie, so the run time rule alone does not keep G1 from running alone in hour 3 |
| Five quiz answers | Same code | confirmed | Quiz 4 now cites the dispatch limits |
| PJM price feeds and fields | [Data Miner 2 guide][dm2] | confirmed | Field names now from PJM; the unverified feed has no energy column |
| ERCOT reports and fields | [ERCOT API specification][eapi]; [16 TAC §25.506][t506] (c) | corrected | NP6-322-CD carries a capped and an uncapped lambda |
| MISO cleared offers: 12 real-time columns, masked code, delay | [Files of 2026-09-28][mdaco] | corrected | "90 days" is now about three months, with the newest file date |
| Delays at PJM, NYISO and ISO-NE | [OA][oa] §18.17.1(e); [NYISO MST][mst] §6.3; [ISO-NE Information Policy][nei] | corrected | PJM uplift by unit: up to 90 days, not one month |
| "No US market publishes unit schedules before delivery" | Same three and [16 TAC §25.506][t506] | corrected | Limited to the five markets read; SPP and CAISO not checked |
| MISO commitment and uplift reports | [RealTimeRSGCommitments][mrsg]; [Total Uplift by Resource][mup] | confirmed | Opened 2026-12-28 |

## `teklif-siniri-negatif`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Soft cap \$1,000, hard cap \$2,000 for LMP, uplift above it | [Order 831][o831] ¶1, ¶¶77-78 | confirmed | The formula and the six rows of Step 1 follow from it |
| "Since 2016" | [Order 831][o831], first page | corrected | Published 2016-12-05, in effect from 2017-02-21; now "published in December 2016" |
| Offers bound the offer, not the LMP | [Order 831][o831] ¶13, ¶78 | confirmed | |
| Potomac Economics argued against recovery above \$2,000 | [Order 831][o831] ¶73, ¶78 | confirmed | |
| PJM ranks units above \$2,000 in merit order | [M11][m11] §2.7.4 (p. 71); [Order 831][o831] ¶90 | corrected | §2.3.3.2 (p. 34) says \$2,000 also "for the purpose of dispatch"; the lesson now names the conflict |
| PJM ceiling \$3,700 is for the energy component | [M11][m11] §2.9, §2.9.1 (p. 75) | corrected | "M11 does not spell out" was wrong: §2.9.1 adds congestion and losses |
| Ceiling applied only in the pricing run | [IMM 2026 Q3, Section 3][imm3q], pp. 57, 59, 117 | corrected | Added; not in the Operating Agreement |
| PJM penalty factors \$30,000 and \$2,000 | [M11][m11] §2.17 (pp. 81-82) | confirmed | |
| PJM has no numeric offer floor in the texts read | [M11][m11]; [OA][oa] | confirmed | Whole-text search; only the Rev. 42 history line mentions negative offers |
| MISO caps, floor, \$9,999.99 | [BPM-002 r27][b2] §4.5 (pp. 119, 193-195) | confirmed | Revision updated |
| MISO Pricing VOLL \$10,000 | [BPM-002 r27][b2] §5.2.1, §5.2.1.1 (pp. 208-209) | corrected | Steps down to \$5,000 and \$2,000 added |
| SPP cap, floor and make-whole | [Protocols 121][s121] §8.2.2.3(12) (p. 350), §8.2.5 (p. 363) | confirmed | Version 120 replaced by 121 |
| SPP change waiting for FERC | [Protocols 120a][s120a], pp. 44, 46 | confirmed | RR659; version 121 does not carry it |
| Quiz 4: SPP penalty of \$2,000 | [Protocols 121][s121] §4.1.4, Exhibit 4-1 (p. 71) | corrected | SPP's value is \$1,500; the factor is now 0.40, the answer stays -560 |
| NYISO caps and floor | [NYISO MST][mst] §21.4.1 (pp. 641-642) | corrected | The \$2,000 limit also holds in commitment and dispatch |
| NYISO Transmission Shortage Cost up to \$4,000 | [NYISO MST][mst] §17.1.4 (pp. 585-587) | confirmed | |
| ISO-NE caps, -\$150 and -\$1,000 floors | [Market Rule 1][mr1] III.1.9.1; [Section I][ne1], pp. 39, 42 | confirmed | |
| ISO-NE floor becomes the price in a Minimum Generation Emergency | [Market Rule 1][mr1] III.2.5(c) | confirmed | |
| ERCOT \$5,000 as one system-wide cap, \$2,000 after the net margin trigger | [Protocols, Section 4][np4] §4.4.11, p. 4-78, §4.4.11.1(3), p. 4-79; [16 TAC §25.509][t509] (b)(6) | corrected | \$5,000 holds for day-ahead offers, real-time offers stop at \$2,000. The trigger lowers the day-ahead cap and VOLL, from the second day after the crossing. The rule text has one cap and is older |
| "ERCOT shortage pricing tops out at \$5,000" | [Protocols, Section 6][np6] §6.5.7.3(14)(d) | corrected | Right for System Lambda and reserve prices, which stop at VOLL. Congestion can lift one bus above it |
| "The floor limits offers, not prices", with ERCOT's floor not opened | [Protocols, Section 4][np4] §4.4.9.3.1(2), p. 4-48; [Section 6][np6] §6.6.1.1, p. 6-139 | corrected | ERCOT limits both: offers at -\$250, the real-time settlement point price at -\$251 |
| CAISO caps and floor, "tariff could not be opened" | [Tariff Appendix A][appa], PDF pp. 206 and 102; [Section 39][s39], PDF p. 5 | corrected | \$1,000 soft, \$2,000 hard, lowest bid -\$150 |
| ERCOT's floor on the generator meter price "not checked" | [Protocols, Section 6][np6] §6.6.3.1(4) | corrected | Resolved 2026-12-28: the same -\$251 floor |
| A price floor in CAISO | Not looked for | could not check | The lesson says that it is unchecked |
| Markets+ limits and start date | [Markets+ protocols][mp] §11.2.5 (p. 632); [SPP page][mpw] | confirmed | |
| 35% of ERCOT capacity offered at or below \$0 | [ERCOT 2025 report][esom], p. 31 | confirmed | |
| SPP negative intervals 7.6% and 12.7% | [SPP MMU 2025][smmu], pp. 14, 140-141 | confirmed | |
| PJM penalty factor effect | [IMM 2026 Q3, Section 1][imm1q], pp. 34, 36 | corrected | \$14.11 and \$9.0 of \$47.6 billion for nine months replace the half-year figures |
| MISO costs above \$2,000 in Winter Storm Fern | [MISO IMM, winter 2026][mwin], p. 2 | confirmed | |
| 187 negative intervals in MISO | [MISO IMM, spring 2026][mspr], p. 7 | confirmed | |
| §45Y rate 3.1 cents and the end dates | [Federal Register][fptc]; [P.L. 119-21][plaw] §70512(a), (l)(4) | confirmed | |
| "Valid market transactions" | [Order 917][o917] ¶96 | confirmed | |
| Steps 2 to 9 and five quiz answers | Solved again as linear programs; the lab's `compute` run in Node | confirmed | SPP case 0.353 and the ERCOT cases in Steps 3 and 9 added |
| MISO and ISO-NE price files | [MISO file][mda]; [ISO-NE file][neda] | confirmed | 193 of 63,072 node-hours, low -\$22.09; no negative among 28,968 rows |
| ISO-NE offers at the floor | [Offer file of 2026-08-31][nefile] | corrected | Newer file: low -\$150.00, 43 masked assets |
| PacifiCorp East and CAISO shares | [Utility Dive][ud]; [Modo Energy][modo] | confirmed | Labelled as press and vendor figures |
| Field names and delays | [Data Miner 2 guide][dm2]; [SPP data guide][spg]; [ERCOT specification][eapi]; [OA][oa] §18.17.1(e) | corrected | PJM, SPP and ERCOT names are now from the operators; MISO delay about three months |
| MISO constraint file sign | [File of 2026-12-26][mrtbc] | corrected | Added: shadow prices are written with a sign |
| NYISO and CAISO file names, CAISO 90 days | [gridstatus code][gsc] | could not check | Labelled as client code |

## Edition check over all lessons, 2026-12-28

All 71 lessons, in both languages, were searched for older editions of the PJM manuals, the MISO manuals and the SPP Protocols. A rule stated as current now names the edition in force on 2026-12-28. Dated history rows keep the older number, and so do two kinds of SPP source that quote pending text (120a in `piyasa-gucu` and `teklif-siniri-negatif`, 121a in `rezerv-egrileri`).

For MISO and SPP the two editions were compared word by word. For PJM the older editions were not opened: the check rests on each manual's own revision history and on the cited passage in the new edition.

| Document | Change | Effect on the lessons |
|---|---|---|
| [SPP Protocols][s121] 120 to 121 | State of charge of storage registered as a Market Storage Resource (RR772), pp. 111-112 and 140-141 | None. Pages move by one at most |
| [MISO BPM-002][b2] r26 to r27 | Demand Response Resources can no longer self-schedule energy; Type I and II offers have the Net Benefits Price Threshold as floor; new §7.4 and §8.5 | None. `talep-tarafi` already states the floor. `ceza-faktorleri` moved to r27 §5.2.1, pp. 208-209, same VOLL values |
| [MISO BPM-004][b4] r28 to r29 | ARR stages, restoration and termination reworded; termination requests without documents since 2026-06-01; self-scheduled ARRs in §4.10.8.2 | None. `arr-fonlama` names the stages and lists the edition in its history |
| [MISO BPM-005][b5] r28 to r29 | One dead reference replaced | None |
| [MISO MS-OP-029][b5] r60 to r61 | In a generator's capacity deviation (`DDC_NDL_CAP_VOL`), short-term reserve no longer adds to regulation and contingency reserve. The larger of the two sums counts (ER26-3755-000), pp. 298-299 | None. `uplift-isolar` takes deviation volumes as given |
| [PJM Manual 11][m11] 137 to 138, [Manual 12][m12] 57 to 58 | Regulation phase 2 (RegUp and RegDn), opportunity cost of flexible resources, offer verification dates | Already in the regulation lessons |
| [PJM Manual 15][m15] 48 to 50 | Affiliated fuel suppliers (§2.2.2.1); regulation cost adder \$12 to \$6 (§2.8) | None uses the old values |
| [PJM Manual 28][m28] 104 to 105, [Manual 03][m03] 71 to 72 | Regulation and make-whole sections; stability limits (§3.9.1) | Citations point at the new pages. `talimat-sapmasi` now gives pp. 67-71 for §5.3.2 |

[appa]: https://www.caiso.com/documents/appendix-a-master-definition-supplement-as-of-may-29-2026.pdf
[b2]: https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip
[b4]: https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip
[b5]: https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip
[b9]: https://cdn.misoenergy.org/BPM-009%20Market%20Monitoring%20and%20Mitigation49600.zip
[bpa]: https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf
[bpaw]: https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/11192026-day-ahead-market-workshop-panelist-presentations.pdf
[dm2]: https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf
[ead]: https://developer.ercot.com/applications/ews/Market%20Information%20Messages/RT%2015-Minute%20Price%20Adders/
[eapi]: https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json
[eia]: https://www.eia.gov/todayinenergy/prices.php
[eiada]: https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv
[elim]: https://developer.ercot.com/applications/pubapi/known-limits/
[emm]: https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf
[ern]: https://developer.ercot.com/applications/pubapi/relnotes/
[esom]: https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
[fnopr]: https://www.govinfo.gov/content/pkg/FR-2016-12-30/pdf/2016-30971.pdf
[fptc]: https://www.govinfo.gov/content/pkg/FR-2026-09-04/pdf/2026-18105.pdf
[gsc]: https://github.com/gridstatus/gridstatus/blob/main/gridstatus/caiso/caiso.py
[hub]: https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-hub-definitions.xlsx
[imm11]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec11.pdf
[imm1q]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec1.pdf
[imm3]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf
[imm3q]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec3.pdf
[imm4]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec4.pdf
[imm4q]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec4.pdf
[imtr]: https://www.monitoringanalytics.com/reports/Technical_References/docs/2010-som-pjm-technical-reference.pdf
[lbmp]: https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6
[m03]: https://www.pjm.com/-/media/DotCom/documents/manuals/m03.pdf
[m06]: https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf
[m11]: https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf
[m12]: https://www.pjm.com/-/media/DotCom/documents/manuals/m12.pdf
[m15]: https://www.pjm.com/-/media/DotCom/documents/manuals/m15.pdf
[m28]: https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf
[m29]: https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf
[mapi]: https://public-api.misoenergy.org/api/MarketPricing/GetLmpConsolidatedTable
[mda]: https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv
[mdaco]: https://docs.misoenergy.org/marketreports/20260928_da_co.zip
[modo]: https://modoenergy.com/research/en/caiso-battery-storage-2026-things-to-watch
[mp]: https://www.spp.org/Documents/73199/MarketsPlus%20Protocols%20-%20Combined%20-%20MPEC%20Approved%20as%20of%2020250131.pdf
[mpw]: https://www.spp.org/western-services/marketsplus/
[mr1]: https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf
[mrcw]: https://www.pjm.com/-/media/DotCom/committees-groups/committees/mrc/2026/20261216/20261216-consent-agenda-b---1-wind-and-solar-dispatch-manual-11-revisions---presentation.pdf
[mrsg]: https://public-api.misoenergy.org/api/RealTimeRSGCommitments
[mrtbc]: https://docs.misoenergy.org/marketreports/20261226_rt_bc.xls
[msom]: https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf
[mspr]: https://www.potomaceconomics.com/wp-content/uploads/2026/07/2026-IMM-Quarterly-Report-Spring.pdf
[mst]: https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf
[mup]: https://docs.misoenergy.org/marketreports/20260901_Total_Uplift_by_Resource.xlsx
[mwin]: https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf
[ne1]: https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_1/sect_i.pdf
[nea]: https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_a.pdf
[neda]: https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261102.csv
[nefile]: https://www.iso-ne.com/static-transform/csv/histRpts/da-energy-offer/hbdayaheadenergyoffer_20260831.csv
[nei]: https://www.iso-ne.com/static-assets/documents/regulatory/tariff/attach_d/attachment_d.pdf
[noatt]: https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf
[np4]: https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx
[np6]: https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx
[nsom]: https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf
[o825]: https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf
[o831]: https://www.govinfo.gov/content/pkg/FR-2016-12-05/pdf/2016-28320.pdf
[o917]: https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm
[oa]: https://www.pjm.com/directory/merged-tariffs/oa.pdf
[op29]: https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip
[plaw]: https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm
[rtoe]: https://www.spp.org/western-services/rto-expansion/
[rtoi]: https://www.rtoinsider.com/147173-pge-edam-entry-smooth-huge-opportunities
[s120a]: https://www.spp.org/Documents/78066/Integrated%20Marketplace%20Protocols%20120a.zip
[s121]: https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip
[s39]: https://www.caiso.com/documents/section-39-market-power-mitigation-procedures-as-of-may-1-2026.pdf
[sg]: https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip
[smmu]: https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf
[spg]: https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip
[t501]: https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-501
[t506]: https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506
[t509]: https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509
[ud]: https://www.utilitydive.com/news/caiso-edam-day-ahead-pacificorp-analysis/823240/
[vcm]: https://www.ercot.com/files/docs/2026/11/18/ERCOT-Verifiable-Cost-Manual-120126.docx
