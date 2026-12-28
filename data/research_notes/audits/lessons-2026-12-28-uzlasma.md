# Audit: eight settlement lessons checked against primary documents

Audited 2026-12-28. Track: `uzlasma`, English and Turkish.

## Method

Each document was opened on 2026-12-28 and read from its own text; equations and tables printed as images were read from the rendered page. Every worked example, table and quiz number was run again in Python, and the PJM energy and make-whole examples also with the dated rule set in `docs/settlement-rules.md`. "Corrected" means that the source did not support the lesson, or the lesson had left the point open, and both languages were changed. "Could not check" means that no primary text was opened.

## Limits

- `ercot.com`, `caiso.com`, `nyiso.com`, `ferc.gov`, `api.pjm.com`, `interchange.puc.texas.gov`, `portal.spp.org` and `iso-ne.com/transform/csv/` were closed. Nothing was done to get around this. NYISO's tariffs were read in its tariff viewer, FERC rules in the Federal Register or where an ISO posts the order.
- ERCOT Nodal Protocols, Sections 4, 6 and 9, one ERCOT training deck, CAISO tariff Sections 11, 29, 33 and 35, and two FERC orders posted by CAISO were read the same day by a separate session whose network opens both sites. It read the passages cited here, not every page. Its record is `closed-sources-2026-12-28.md` on the branch `work/closed-market-rules-2026-12-28`. Rows based on it say "separate session": this audit took the rule, section and page from that record and recomputed the numbers, but did not open the files.
- Other ERCOT protocol sections and the rest of the CAISO tariff were not read. Lessons that mention them teach the rule from another market and label the ERCOT or CAISO part.
- For Section 6 the page is the one in the file's own contents list. Use the section and paragraph number to find a passage.
- Page numbers are PDF pages unless the row says otherwise.

## Result

| Lesson | Confirmed | Corrected | Could not check | Claims | Status |
|---|---:|---:|---:|---:|---|
| `artik-paralar` | 18 | 10 | 3 | 31 | draft to verified |
| `iki-asamali-uzlasma` | 21 | 6 | 2 | 29 | draft to verified |
| `kayip-firsat` | 18 | 9 | 2 | 29 | draft to verified |
| `talimat-sapmasi` | 11 | 7 | 3 | 21 | draft to verified |
| `uplift-isolar` | 18 | 13 | 3 | 34 | draft to verified |
| `uplift-mantigi` | 18 | 11 | 2 | 31 | draft to verified |
| `uzlasma-araligi` | 19 | 12 | 3 | 34 | draft to verified |
| `uzlasma-takvimi` | 22 | 13 | 0 | 35 | draft to verified |
| Total | 145 | 81 | 18 | 244 | |

## Sources and revisions

| Source | Revision or page stamp |
|---|---|
| [PJM Manual 28][m28] | Rev. 105, effective 2026-12-01 |
| [PJM Manual 11][m11] | Rev. 138, effective 2026-12-01 |
| [PJM Manual 6][m06] | Rev. 35 |
| [PJM Manual 29][m29] | Rev. 32, effective 2025-05-21 |
| [PJM Operating Agreement][oa] | Merged tariff file, read 2026-12-28 |
| [PJM Data Miner 2 API Guide][dm] | Version 15, 2026-02-10 |
| [IMM Q2 2026 §4][q24], [Q3 2026 §4][q34], [2025 §4][s425] | Monitoring Analytics, State of the Market reports for PJM |
| [MISO BPM-005 package][bpm5] | MS-OP-029 r61, effective 2026-11-11; MS-OP-031 r51, effective 2026-12-01 |
| [MISO BPM-002 package][bpm2] | r27, effective 2026-09-30 |
| [SPP Settlements Calculation Guide][sg] | 3.1, 2026-09-17, in force |
| [SPP Integrated Marketplace Protocols][sp120] | 120, 2026-10-16. The lessons now cite [121](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) of 2026-11-03; the cited passages and pages are the same |
| [NYISO OATT][noatt] and [MST][nmst] | Tariff viewer, read 2026-12-28; page stamps in the rows |
| [ISO-NE Market Rule 1, Sections 1 to 12][mr1] | Read 2026-12-28 |
| [ISO-NE Market Rule 1, Appendix F][appf] | Effective 2026-11-01 |
| [ERCOT Nodal Protocols, Section 4][np4], [Section 6][np6] and [Section 9][np9] | December 1, 2026; read by the separate session |
| CAISO tariff, [Section 11][s11], [Section 35][s35], [Section 33][s33] and [Section 29][s29] | 2026-07-22, 2026-05-01, 2026-09-11, 2026-09-11; read by the separate session |
| [ERCOT Real-Time Market Energy Settlement deck][ertm] | 2026_11; read by the separate session |
| [BPA transmission rate schedules, BP-26][bpar] | In force since 2025-10-01; Section IV.D changes on 2027-02-01 ([BP-26E][bpab]) |
| [BPA Open Access Transmission Tariff][bpat] | Effective 2025-10-01 |
| [BPA EIM Business Practice][bpabp] | Version 5, 2023-05-30 |
| [ISO-NE Manual M-28][im28] | Revision 67, effective 2026-09-01. First read in Revision 65; the section 6 deadlines and the five-month bill are the same in both |
| [ISO-NE Billing Policy][bill] | Page stamp 2026-10-01 |

## `artik-paralar`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Rent = Σ LMP(d − g) = Σ μF; FTR feasibility gives revenue adequacy | [Hogan 2002][hogan], pp. 26-31 | corrected | The proof is not limited to the DC model. It needs joint feasibility and a market equilibrium |
| Target allocation uses DA congestion components | [M28][m28] §8.4.1, p. 96; [M06][m06] §8.3 | confirmed | |
| Hourly fund, pro rata ratio, negative targets, deficiency, excess | [M28][m28] §8.4.2, §8.4.3, pp. 97-98 | confirmed | |
| Five monthly and annual stages, year-end FTR uplift, negative month to DA Operating Reserve | [M28][m28] §8.4.4, pp. 98-99 | confirmed | |
| Rev. 80 moved the surplus to ARR holders; rule on balancing congestion since 2017/18 | [M28][m28] revision history, pp. 178-179; [IMM Q2 2026 §13][q213], PDF p. 11 | confirmed | |
| Balancing congestion formula, /12, items added, load plus exports | [M28][m28] §8.2.1, §8.4.5, §8.4.6, pp. 94-100 | confirmed | |
| PJM loss credit base, reduced weight for non-firm exports | [M28][m28] §9.4, p. 109 | confirmed | |
| "The text does not show how PJM handles the negative energy line" | [M28][m28] §9.4, p. 109 | corrected | It does: the spot market value of losses is added to the loss charges |
| MISO real-time congestion fund feeds FTR funding | [MS-OP-029 r61][bpm5] C.1, C.3, D.13.1.5; [MISO IMM][mimm], p. 55 | corrected | Wrong. It goes to Revenue Inadequacy Uplift and is paid by load and exports |
| MISO `FTR_HR_ALC`, `FTR_FFG`, `FTR_GUL` | [MS-OP-029 r61][bpm5] C.1, C.7, C.8 | confirmed | |
| MISO excess congestion fund, who gets the rest | [BPM-005 r29][bpm5] §2.9.3, pp. 76-78 | corrected | Month, calendar year, then transmission service customers |
| MISO loss pool and revenue inadequacy formulas | [MS-OP-029 r61][bpm5] D.2, D.13 | confirmed | Load ratio share includes exports; ramp capability added to the list |
| MISO `OCL` sign | [MS-OP-029 r61][bpm5] D.2, D.13 | could not check | No worked example with signs. The lesson warns the reader |
| SPP TCR funding, daily uplift, carry-forward, loss pools | [SPP Guide 3.1][sg] §2.6.14 to §2.6.18, §2.7.20 | confirmed | |
| SPP RNU rate, base and sign | [SPP Guide 3.1][sg] §2.1, §2.10, p. 784 | confirmed | |
| SPP RT congestion inside RNU "not traced" | [SPP MMU 2025][smmu], PDF p. 156 | corrected | Folded into revenue inadequacy by RR596 on 2024-10-16 |
| SPP $360 million "may combine other components" | [SPP MMU 2025][smmu], PDF pp. 156-157 | corrected | It is the revenue inadequacy part of the $290 million; $86 million of JOA revenue offsets it |
| NYISO residual formula, base | [NYISO OATT][noatt] §6.1.8.1 (2026-07-01) | confirmed | DA congestion is outside, RT congestion inside. Added, with two exclusions from the base |
| NYISO Formula N-5, Net Congestion Rents to Transmission Owners | [NYISO OATT][noatt] Att. N §20.2.1, §20.2.4 | confirmed | |
| NYISO publishes the congestion component with the opposite sign | [NYISO LBMP deck](https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6) pp. 8, 32; [EIA zone prices](https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv) | confirmed | LBMP = Energy + Loss - Congestion. The deck was read by another session. In EIA's copy only that sign gives all 11 zones one energy price: 9,312 of 9,312 congested day-ahead hours, 37,327 of 37,327 real-time intervals |
| NYISO residual loss payment | [NYISO OATT][noatt] §16.2.1.2 | corrected | It is credited to the Rate Schedule 1 residual |
| ISO-NE monthly pot, carry-over with interest, loss revenue base | [MR1][mr1] III.5.2.4 to III.5.2.6; III.3.2.1 | confirmed | |
| PJM 2024/25 and 2025/26 revenue, payout and surplus; 73.2% and 86.2% | [IMM Q2 2026 §13][q213], PDF pp. 61-65 | confirmed | |
| D.C. Circuit decision of 2018-06-12 | [Case 17-1101][cadc], p. 4 | confirmed | |
| MISO, NYISO and SPP TCR results for 2025 | [MISO IMM][mimm] p. 53; [NYISO IMM][nimm] p. xvii; [SPP MMU][smmu] PDF p. 165 | confirmed | |
| ERCOT 2025: $293 million, about 99% | [ERCOT IMM][eimm] pp. 67-69 | corrected | Rent covered CRRs every month. The 1% gap is mandatory derating, $33 million |
| ERCOT shortfall order and $10 million cap | [ERCOT IMM][eimm] pp. 67-68 | could not check | Not checked against the Protocols; labelled |
| CAISO CRR rules | none | could not check | They rested on a search summary. Removed, with the source |
| PJM field names came from client code | [Data Miner API Guide][dm], Version 15, pp. 17-18 | corrected | Now from PJM's guide. `da_transconstraints` has no shadow price; `da_marginal_value` does |
| Examples A to F and the quiz | Python, HiGHS, `fsolve` | confirmed | Every figure reproduces |
| WEIM offsets, "one item in a 2018 deck" | [BPA rate schedule BP-26][bpar] IV.D, PDF p. 75; [BP-26E workshop][bpaw], PDF pp. 8, 11 | corrected | CAISO tariff 29.11(e) has separate offsets; two were split out with EDAM on 2026-05-01 |

## `iki-asamali-uzlasma`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Generator, load and official charge formulas, division by 12, flat day-ahead profile | [M28][m28] §3.8, §8.2.1, PDF pp. 27-29, 95 | confirmed | Rev. 105; sections unchanged from Rev. 104 |
| Load enters as hourly MWh in every interval | [M28][m28] §1A.1, PDF p. 18 | confirmed | |
| Hourly meter shaped by telemetry; 20% and 10 MWh test | [M28][m28] §1A.1, PDF pp. 16-17 | confirmed | ISO-NE has the same test, [MR1][mr1] III.3.2.1.1. Added |
| Loss de-ration factor and its reason | [M28][m28] §3.4, PDF p. 24 | confirmed | |
| PJM adopted five-minute settlement in Rev. 79 | [M28][m28] revision history, PDF p. 180 | corrected | Revisions 78 and 79, both 2018-04-01 |
| Order 825 settlement interval rule; no mention of ERCOT | [81 FR 42882][o825], PDF p. 4 | confirmed | |
| Deviation tests: 10%, 20%, 5%, 5 MWh | [M28][m28] §5.3.2.3, PDF pp. 68-69 | confirmed | |
| Reference MW | [M28][m28] §5.3.2.3 | corrected | The Fixed Gen case was missing |
| Withdrawal deviations: netting by zone, hub, interface; no threshold | [M28][m28] §5.3.2.4, PDF p. 70 | confirmed | |
| Load and generators pay the same rates "is an assumption" | [IMM Q2 2026 §4][q24], Table 4-14, PDF p. 17 | corrected | Read from the page image. Both rows carry all four rates |
| Dispatch Differential LOC is outside the basket | [M28][m28] §5.3.6, PDF p. 71 | confirmed | Reason added: it goes to load plus exports |
| Average rates for the first half of 2025 and 2026 | [IMM Q2 2026 §4][q24], Table 4-13, PDF p. 16 | confirmed | The printed RTO deviation maximum is below its average, here and in Q3. The lesson warns about it |
| January-September 2026 averages | [IMM Q3 2026 §4][q34], PDF p. 18 | confirmed | Added |
| FERC accepted the following-dispatch rules on 2025-12-05; start in the first half of 2027 | [IMM Q2 2026 §4][q24], PDF pp. 3, 6 | confirmed | |
| Deviations settle on the pricing run | [M11][m11] §2.1.5, PDF p. 21 | confirmed | Rev. 138 |
| Pricing and dispatch LMP, $74.98 and $66.07, January to September 2026 | [IMM Q3 2026 §1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec1.pdf), PDF pp. 27, 36 | confirmed | Replaces the half-year figures $72.54 and $67.22 ([IMM Q2 2026 §1][q21], PDF p. 29), which were right for their period |
| MISO generator and load lines, residual load owner, ex-post hourly LMP | [MS-OP-029 r61][bpm5] D.1, D.25, D.26; [BPM-002 r27][bpm2] §9.1.5.1 | confirmed | |
| SPP real-time formula and meter profile | [SPP Guide 3.1][sg] §2.7.1, PDF pp. 292, 295 | confirmed | |
| NYISO supplier and customer formulas | [NYISO MST][nmst] §4.5.2.1.1, §4.5.2.1.2, §4.5.3.1 | confirmed | Maximum generation pickup added |
| ISO-NE deviation charge, five-minute interval | [MR1][mr1] III.3.2.1(d), (g) | confirmed | |
| ISO-NE 100 and 125 MWh example | [IMM primer][prim], PDF pp. 35-36 | confirmed | |
| Bill lines | [M29][m29] §2.2, PDF pp. 13-14 | confirmed | |
| PJM field names, `row_is_current` | [Data Miner API Guide][dm], pp. 17, 41-42 | confirmed | Was client code |
| "The name of a daily rate feed was not confirmed" | [Data Miner API Guide][dm], p. 39 | corrected | `prelim_or_rates`. It has no LOC rate |
| MISO final real-time file is posted at about D+4 | live file list, 2026-12-28 | corrected | Newest was 2026-12-22 |
| SPP portal field names | client code only | could not check | `portal.spp.org` did not answer. Labelled |
| ERCOT settlement lines "not covered" | [Section 4][np4] 4.6.2.1-2, pp. 4-96 to 4-98; [Section 6][np6] 6.6.3.1-2, from p. 6-167 | corrected | Row added with the meter price and its 0.001 MW minimum. The $1,250 mistake was not in this lesson. Separate session |
| CAISO settlement lines | none | could not check | Labelled as not covered |
| Examples, tables and quiz | Python; Step 2 also with `pjm_two_settlement` | confirmed | 5,000.00 and -372.92 |

## `kayip-firsat`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| General LOC formula, floor per interval | [M28][m28] §5.2.6.1, PDF pp. 56-57 | confirmed | Offer curve is the higher of committed and final offer. Added |
| LOC arises in two cases | [M28][m28] §5.2.6.3, PDF p. 58; [IMM 2025 §4][s425], PDF p. 2 | corrected | A third case was missing: day-ahead CTs and diesels not called, 62.8% of 2025 LOC. Rev. 105 changed it (ER26-3759-000) |
| DDLOC formulas, max and min, final offer | [M28][m28] §5.2.9, PDF pp. 64-65 | confirmed | |
| Who receives DDLOC | [M28][m28] §5.2.9 | confirmed | Exclusions added |
| Who pays DDLOC "comes from reading Manual 28" | [M28][m28] §5.3.6, PDF p. 71 | confirmed | Exact section added |
| Who pays LOC; UTCs do not | [IMM Q2 2026 §4][q24], Table 4-14, PDF p. 17 | confirmed | Read from the page image |
| Fast-start pricing since 2021-09-01, ER19-2722-005 | [Operating Agreement][oa], Schedule 1 §2.2A, PDF p. 321 | confirmed | |
| Composite offer terms | [M11][m11] §2.7.1, PDF pp. 69-70 | confirmed | |
| Deviation rate and the 10% and 5 MWh gates | [M28][m28] §5.3.2.2, §5.3.2.3 | confirmed | |
| Example F charges a generator with 4 MWh | [M28][m28] §5.3.2.3, PDF p. 69 | corrected | Below the 5 MWh gate, so it would pay nothing. Shares changed to 14, 5, 6, 5 |
| Synchronized reserve LOC | [M28][m28] §6.2.3, PDF pp. 76-77 | confirmed | |
| Regulation LOC, RegUp and RegDn, 25% score | [M28][m28] §4.2.2, PDF pp. 34-38; [M11][m11] §3.6, PDF p. 99 | confirmed | Shoulder and performance terms now explained |
| MISO does not calculate opportunity cost separately; "about the marginal unit" | [BPM-002 r27][bpm2] §5.2, PDF p. 208 | corrected | The text covers every cleared resource |
| MISO `DA_MAP`, sign, factors | [MS-OP-029 r61][bpm5] D.16.3, p. 322; D.13.7, p. 273 | confirmed | Ramp rate factor added |
| NYISO DAMAP energy formulas | [NYISO MST][nmst] Att. J §25.3.1.1, PDF pp. 918-919 | confirmed | Read from the page image |
| NYISO $UL$ limit | [NYISO MST][nmst] Att. J §25.3.3, PDF p. 923 | corrected | One of its two cases was missing. Example G is unchanged |
| NYISO §25.4, §25.5 and the payer "not read" | [NYISO MST][nmst] PDF pp. 924-925; [NYISO OATT][noatt] §6.1.10 | corrected | Read and added |
| ISO-NE "formula not read" | [Appendix F][appf] §III.F.2.2.5, §III.F.2.3.10, §III.F.3.1.2 | corrected | Both formulas and the payer added |
| ISO-NE reserve opportunity cost | [MR1][mr1] III.2.7A(b), PDF p. 115 | confirmed | |
| SPP source "Protocols §8.2.2.9" | [SPP Protocols 120a][sp], PDF p. 378; [SPP Guide 3.1][sg] §2.7.9, PDF pp. 429-436 | corrected | §8.2.2.9 is the market impact test for mitigation. Replaced by Out-of-Merit |
| 2025 uplift totals and shares | [IMM 2025 §4][s425], Table 4-1, PDF p. 7 | confirmed | The text on PDF p. 2 also prints $43.4 million once |
| Rates for the first half of 2025 and 2026 | [IMM Q2 2026 §4][q24], Table 4-13 | confirmed | |
| Feed `uplift_credits_by_zone` | [Data Miner API Guide][dm], p. 48 | confirmed | The guide lists it and `uplift_by_zone`. The lesson now names the second, which has a separate LOC column |
| `prelim_or_rates` "not confirmed to carry the LOC rate" | [Data Miner API Guide][dm], p. 39 | corrected | It does not |
| Preliminary rates change until the fifth business day | [PJM data dictionary][dd] | confirmed | |
| Values of `credit_category` | none | could not check | API needs a key. Labelled |
| ISO-NE report by asset, delay | [Appendix F][appf] §III.F.4.2, PDF p. 55 | corrected | Monthly total, within 90 days |
| ERCOT and CAISO | none | could not check | Labelled as not covered |
| Examples A to H and the quiz | Python, HiGHS | confirmed | Only Example F changed |

## `talimat-sapmasi`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| SPP URD charge, tolerance and distribution formulas | [SPP Guide 3.1][sg] §2.7.40-41, PDF pp. 684-690; pp. 373-376, 396-397 | confirmed | |
| SPP tolerance text, three limits by resource type | [SPP Protocols 120][sp120] §4.4.4.1, PDF pp. 207-210 | confirmed | |
| URD start "between v108 and v110, v109 not checked" | [SPP notice 2024-09-16][urdn], PDF p. 2 | corrected | In force since 2024-10-16. Accepted 2024-06-12, [187 FERC 61,168][urdo] |
| SPP exemptions "not read"; wind and solar open | [SPP filing 2024-04-15][urdf], Attachment AE §6.4.1.1, PDF pp. 23-24 | corrected | List added. No blanket exemption for wind and solar. Later amendments not checked, labelled |
| Cost disallowance cited to Guide 3.3a | [SPP Guide 3.1][sg] §2.7.8(g), PDF pp. 372-373 | corrected | Already in the version in force |
| MISO band, thresholds, flag, 12%, 30 MW, 6 MW, DIR 4% | [MS-OP-031 r51][bpm5] D.3, PDF pp. 25, 33-38; E.1, p. 124 | confirmed | DIR forecast rule and two exemptions added |
| MISO `EXP`, `NXE`, `EXE`, `FFDF_CH` formulas | [MS-OP-031 r51][bpm5] pp. 39-44; [MS-OP-029 r61][bpm5] D.26, p. 354 | confirmed | |
| MISO clawback "no formula" | [MS-OP-029 r61][bpm5] D.24.2, PDF pp. 347-348 | corrected | Formula added. The unit also pays a share of the footprint cost |
| NYISO charge, 3%, 15 minutes, 70%, exemptions | [NYISO MST][nmst] §15.3A, PDF pp. 456-459 | confirmed | Steam-system exemption added |
| NYISO pay cap and Compensable Overgeneration | [NYISO MST][nmst] §4.5.2.1.1-2, PDF pp. 154-155; §2.3, p. 18 | confirmed | |
| NYISO dynamic tolerance procedure | none | could not check | nyiso.com closed. Labelled; examples use 3% only |
| NYISO Schedule 4 has no multiplier | [NYISO OATT][noatt] §6.4.1, PDF pp. 273-274 | corrected | True only with a Services Tariff agreement. Otherwise the higher of 150% of LBMP or $100 |
| PJM deviation rules, 10%, 20%, 5%, 5 MWh, netting | [M28][m28] §5.3.2.3, PDF pp. 68-69 | confirmed | Fixed Gen case and left-out intervals added |
| PJM mean rates, first half of 2026 | [IMM Q2 2026 §4][q24], Table 4-13 | confirmed | |
| ISO-NE deviation rule | [Appendix F][appf] §III.F.3.2(d), PDF p. 48 | confirmed | |
| Order 890 bands and ¶670 | [72 FR 12266][o890], PDF pp. 80, 84-85 | confirmed | Long quote paraphrased |
| ERCOT NPRR 285 and section names from search summaries | none | could not check | ercot.com closed. Removed. Only the [IMM report][eimm] p. 24 item stays |
| CAISO penalty | [187 FERC 61,168][urdo], PDF p. 3; [SPP filing][urdf], p. 6 | corrected | §11.23(m) added from FERC's order. Present use not checked, labelled |
| EIM charge codes 64750, 6045, 6046 | [BPA 2018][bpa18] pp. 75, 96; [BPA 2022-05][bpa22] pp. 30-31, 40; [BPA rate schedule BP-26][bpar] IV.A.2, IV.C, PDF pp. 69-70, 74 | corrected | Base of the 5% added: the customer's daily average schedule |
| NYISO file names | gridstatus client code | could not check | mis.nyiso.com does not resolve here. Labelled |
| Examples A to E and the quiz | Python | confirmed | No number changed |

## `uplift-isolar`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| MISO netting windows: Operating Day in DA, Commitment Period in RT | [MS-OP-031 r51][bpm5] D.7, PDF p. 49; [MS-OP-029 r61][bpm5] PDF pp. 119-120, 315-316 | confirmed | |
| `RT_ASOF_MWP` multiplied by "full payment criteria" | [MS-OP-029 r61][bpm5] PDF pp. 309, 316 | corrected | It is no factor. The payment is divided over the eligible hours, and a failed test can reduce it |
| First pass = CMC + DDC + VLR; second pass; RNU | [MS-OP-029 r61][bpm5] PDF pp. 271-272, 279, 307 | confirmed | The second pass is itself a part of RNU, by load ratio share. Wording changed |
| DDC rate with the max in the denominator | [MS-OP-029 r61][bpm5] PDF p. 303 | confirmed | |
| `DDC_CREDIT` as a fixed amount | [MS-OP-029 r61][bpm5] PDF pp. 303-304 | corrected | The credit shrinks when net deviations and headroom need fall short of committed capacity. Formula and three terms added; Example 5, second case: $90.00 is now $63.00 |
| `HEADROOM`, `ECON_COM_CAP_VOL` definitions | [MS-OP-029 r61][bpm5] PDF pp. 298, 304 | corrected | Minus dispatch target, not output; CMC and VLR units are left out |
| Price Volatility Make-Whole formula and sign | [MS-OP-029 r61][bpm5] D.16.3, PDF p. 322 | confirmed | |
| `RR_FCT` "could not be read" | [MS-OP-031 r51][bpm5] D.8.3-D.8.4, PDF pp. 104-108 | corrected | Definition added, and the 80% and 20% limits of `PERF_FCT` |
| Non-VLR day-ahead RSG goes to day-ahead withdrawals | [MS-OP-029 r61][bpm5] B.11, PDF p. 105 | confirmed | |
| ISO-NE DA NCPC formula with FER price and ancillary revenue | [App. F][appf] §III.F.2.1.4-6, PDF pp. 11-12 | confirmed | |
| ISO-NE DA window "the formula sums hours" | [App. F][appf] §III.F.2.1.2, 2.1.7, PDF pp. 10-13 | corrected | One settlement period is a run of contiguous cleared hours; fast-start exception added |
| ISO-NE RT commitment credit in two parts | [App. F][appf] §III.F.2.2.2.5, PDF p. 20 | confirmed | |
| ISO-NE allocation by credit category | [App. F][appf] §III.F.3.1.1-3.3, PDF pp. 44-51 | confirmed | Long quotes replaced by a paraphrase |
| NYISO DA BPCG formula and terms | [NYISO MST][nmst] §18.2.2, PDF p. 608 | confirmed | Page was 607 |
| NYISO real-time eligibility by bid mode | [NYISO MST][nmst] §18.4.1.1, PDF p. 612 | confirmed | Reliability exception added |
| Who pays NYISO BPCG and DAMAP: "not in the notes" | [NYISO OATT][noatt] §6.1.10, §6.1.12, PDF pp. 254-259 | corrected | Local Subzone for local reliability, all withdrawals for the rest |
| NYISO DAMAP formula, `UL`; §25.4 and §25.5 "not read" | [NYISO MST][nmst] §25.1-25.5, PDF pp. 913-926 | corrected | Second case of `UL` added; both limits added |
| SPP RUC distribution formula and deviation terms | [SPP Guide 3.1][sg] §2.7.10, PDF pp. 452-459 | corrected | Formula right, section was wrong (§2.6.12-13) |
| SPP day-ahead window and payer: "not in the notes" | [SPP Guide 3.1][sg] §2.6.12-13, PDF pp. 95, 145 | corrected | Each DA commitment within the Operating Day; Demand Bids, exports, Virtual Energy Bids |
| SPP RUC window, cost disallowance, URD share | [SPP Guide 3.1][sg] §2.7.8, PDF pp. 345, 372-373; [Protocols 120][sp120] §4.4.4, PDF p. 207 | confirmed | Long quote replaced |
| RTO West since 2026-04-01 | [SPP MMU Summer 2026][smmuq], PDF p. 7 | confirmed | |
| ERCOT clawback scope "could not be resolved"; 50% "not a real factor" | [ERCOT SOM 2023][eimm23], PDF p. 99; [2024][eimm24], PDF p. 104 | corrected | 50% was the rule for units with a day-ahead offer until 2024-03-01; 100% since |
| ERCOT cost allocation, 2025 totals | [ERCOT SOM 2025][eimm], PDF pp. 99-102 | confirmed | |
| ERCOT `RUCCBAMT`, `RUCCBFR`, `RUCCBFC` from a search result | none | corrected | Removed |
| ERCOT guarantee and revenue components | ERCOT Nodal Protocols §5.7 | could not check | 403. Labelled in the text; only the structure is taught |
| CAISO bid cost recovery rule | CAISO tariff | could not check | Site closed. The lesson gives no formula |
| BPA pages on WEIM uplift allocation and codes | [BPA 2018][bpa18] p. 77; [BPA 2022][bpa22] p. 39; [BPA 2025][bpadam], PDF p. 46; [BPA rate schedule BP-26][bpar] IV.F, PDF pp. 76, 119 | confirmed | Rate schedule in force added |
| Scale table: MISO, NYISO, SPP, ERCOT, ISO-NE amounts | [MISO SOM][mimm] pp. 13-14, 60; [Winter 2026][mq1] pp. 3, 8; [NYISO SOM][nimm] p. 95; [SPP MMU][smmu] pp. 15, 19; [AMR][amr] p. 16 | confirmed | ISO-NE now $42 million instead of "about 0.04 billion" |
| Virtual uplift rates and 11% against 14-31% of load; PJM East average rate | [ISO-NE EMM][emm] PDF p. 24; [Q2 2026 §4][q24] Table 4-13, PDF p. 16 | confirmed | |
| PJM East deviation maximum, $5.804 | [Q2 2026 §4][q24] Table 4-13, PDF p. 16; [Q3 2026 §4][q34] Table 4-15, PDF p. 18 | corrected | First passed, now removed. The Q2 table prints an RTO deviation maximum of 0.017, below that rate's own average of 1.288, and repeats the canceled resources row. The Q3 table does the same. Checked on the page images |
| MISO uplift files, commitment API | Files of 2026-08-01 and 2026-09-01, API and CSV opened 2026-12-28 | corrected | Data are three months old at publication |
| MISO `_Daily_Uplift_by_Local_Resource_Zone`, `_ms_rsg_srw`; ISO-NE NCPC CSV feeds | `docs.misoenergy.org`, `iso-ne.com/transform/csv/` | could not check | 404 for the dates tried; 403. Labelled with the last read date |
| NYISO, ISO-NE, SPP public uplift reports and deadlines | [NYISO MST][nmst] §4.1.3.2-4, PDF pp. 89-90; [App. F][appf] §III.F.4, PDF p. 55; [SPP data guide][spdg] pp. 6-9 | confirmed | |
| Examples 1-4, 6-8 and five quiz answers | recomputed | confirmed | |

## `uplift-mantigi`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| DA OR credit, day window, who is eligible | [M28][m28] §5.1, §5.2.1, PDF pp. 45-48 | confirmed | |
| BOR credit terms, signs, segment rule, lesser of two offers, 110% of desired MW, value / 12 | [M28][m28] §5.2.1, PDF pp. 51-53 | confirmed | Three conditions added: soak intervals, MW floor after a raised offer, Resource Costs only over DA intervals |
| DA OR Target, BOR Target, offset | [M28][m28] §5.2.1, PDF pp. 48-49 | confirmed | Repository rule set gives the same credits |
| DA charge base, less Load Response | [M28][m28] §5.3.1, PDF p. 66 | confirmed | |
| Regions, 345 kV or below; deviation and reliability rates | [M28][m28] §5.3.2-5.3.2.2, PDF pp. 66-68 | confirmed | |
| Withdrawal, injection and generator deviations; shortage exception; netting by zone and hub; IBT out since 2018-11-01 | [M28][m28] §5.3.2.3-5.3.2.5, PDF pp. 68-71 | confirmed | |
| Load's five-minute value equals the hourly MWh | [M28][m28] §1A.1, PDF p. 18 | confirmed | |
| BORCA "is in Manual 11 and not covered" | [M11][m11] §2.14, PDF pp. 78-79 | corrected | The test is now stated, and applied to Example A |
| Manual 28 "Rev. 104, in force" | [M28][m28] cover, PDF p. 9 | corrected | Rev. 105 since 2026-12-01; page numbers renewed |
| Manual 29 section "not read" | [M29][m29] §2.2, PDF p. 13 | corrected | Section and revision added |
| 2025 and first-half 2026 credits by category | [IMM 2025 §4][s425] Table 4-1, PDF p. 7; [Q2 2026 §4][q24] Table 4-1, PDF p. 7 | confirmed | $397.7 million in the text is the change column, as the lesson says |
| Nine-month 2026 total | [IMM Q3 2026 §4][q34], PDF p. 3 | corrected | Row added: $1,405.8 million, up 112.5% |
| January share, Fern, concentration, unit types, 71.1% and 28.7% split | [Q2 2026 §4][q24], PDF pp. 1-3, 11-12, 15 | confirmed | |
| Average rates, first half of 2025 and 2026 | [Q2 2026 §4][q24] Table 4-13, PDF p. 16 | confirmed | |
| Daily maxima, $31.756 and $55.837 | [Q2 2026 §4][q24] Table 4-13, PDF p. 16; [Q3 2026 §4][q34] Table 4-15, PDF p. 18 | corrected | First passed, now removed. The Q2 table prints an RTO deviation maximum of 0.017, below that rate's own average of 1.288, and repeats the canceled resources row. The Q3 table does the same. Checked on the page images |
| Who pays which rate; UTC pays no LOC or canceled rate | [Q2 2026 §4][q24] Tables 4-14 and 4-15, PDF pp. 17-18 | confirmed | Table 4-14 read from the rendered page |
| UTC pays uplift since 2020-11-01 | [Q2 2026 §3][q23], PDF p. 70 | confirmed | |
| Dispatch-tracking rule: filed 2025-10-07, approved 2025-12-05, expected first half of 2027 | [Q2 2026 §4][q24], PDF p. 6; [Q3 2026 §4][q34], PDF p. 7 | confirmed | |
| Order 844: monthly reports, allocation proposal withdrawn | [83 FR 18134][o844], summary and P 5-9 | confirmed | |
| Why MISO's monitor follows uplift; MISO RSG amounts | [MISO SOM][mimm], PDF pp. 13-14, 60 | confirmed | |
| NYISO, SPP, ERCOT amounts | [NYISO SOM][nimm], PDF p. 95; [SPP MMU][smmu], PDF pp. 15, 19; [ERCOT SOM][eimm], PDF pp. 99-102 | confirmed | |
| ISO-NE NCPC "about 0.04 billion, secondary source" | [AMR 2025][amr], PDF pp. 16, 34, 131 | corrected | $42 million, up from $35 million |
| NYISO payer: "residual funding" | [NYISO OATT][noatt] §6.1.10, §6.1.12, PDF pp. 254-259 | corrected | Local Subzone or all withdrawals |
| ISO-NE and SPP windows and payers | [App. F][appf], PDF pp. 10, 20, 44-46, 55; [SPP Guide 3.1][sg] §2.6.12-13, §2.7.8, §2.7.10 | corrected | DA windows added; SPP DA payers named |
| MISO windows and pools | [MS-OP-029 r61][bpm5]; [MS-OP-031 r51][bpm5] D.7 | confirmed | Revisions renewed |
| ERCOT RUC formula, CAISO bid cost recovery formula | ercot.com, caiso.com | could not check | 403. Labelled in the table; the lesson teaches PJM |
| Data Miner field names "not read"; feed name | [Data Miner API Guide][dm] pp. 23, 35, 39, 48; [Data Dictionary][dd] | corrected | Fields added; `uplift_by_zone` now used |
| MISO uplift files | Files of 2026-08-01 and 2026-09-01 opened 2026-12-28 | corrected | Two names that returned 404 removed; lag stated |
| ISO-NE NCPC feeds | `iso-ne.com/transform/csv/` | could not check | 403. Labelled with the last read date |
| Examples A-E and five quiz answers | recomputed; A and B also with `usgrid.settlement` | confirmed | |
| WEIM: "allocates to load by metered demand" | [BPA rate schedule BP-26][bpar] IV.F, PDF pp. 76, 119 | corrected | Metered load plus exports |

## `uzlasma-araligi`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Order 825: three alignments, reasoning, shortage trigger; now 18 CFR 35.28(g)(1)(iv)(A) and (vi) | [81 FR 42882][o825], PDF pp. 1-2, 4, 26, 28; [18 CFR 35.28][cfr] | confirmed | |
| ERCOT is not named in Order 825; CAISO intertie note | [81 FR 42882][o825], full-text search; PDF pp. 5, 11 | confirmed | |
| Covariance identity | recomputed | confirmed | |
| PJM: 5-minute real time, hourly day-ahead, meter shaping, load at the hourly value; entered 2018-04-01 | [M28][m28] §1A.1, PDF pp. 15-18, 180 | confirmed | Rev. 104 is now Rev. 105 |
| PJM flat-profile test: base of the 20% left open | [M28][m28] §1A.1, PDF p. 17 | corrected | It is the hourly revenue meter. The second percentage was removed from Example B |
| MISO: interval volume for resources, hourly volume and price for load; sign | [MS-OP-029 r61][bpm5] D.1, PDF p. 193; D.25, PDF pp. 350-352 | confirmed | Was r59 |
| MISO hourly LMP is the time-weighted mean of 5-minute ex-post LMPs | [BPM-002 r27][bpm2] §9.1.5.1, PDF p. 321 | confirmed | Was r26 |
| SPP formula and order of meter sources, same for load | [SPP Guide 3.1][sg] §2.7.1, PDF pp. 295-297 | confirmed | |
| NYISO supply and load formulas, seconds, reserve pickup case | [NYISO MST][nmst] §4.5.2.1.1-2, §4.5.3.1, PDF pp. 154-155, 159 | confirmed | |
| ISO-NE intervals, 20% and 10 MW test, Load Assets | [MR1][mr1] III.3.2.1, III.3.2.1.1, PDF pp. 120, 131-132 | confirmed | |
| ERCOT 15-minute interval, 5-minute dispatch, ORDC end on 2025-12-05 | [ERCOT SOM 2025][eimm], PDF pp. 11, 27, 30 | confirmed | |
| ERCOT day-ahead interval "not confirmed" | [ERCOT SOM 2025][eimm], PDF p. 160; [Section 4][np4] 4.6.2.1-2, pp. 4-96 to 4-98 | corrected | Hourly |
| ERCOT `RTSPPEW` term from a search summary; load interval not read | [Section 6][np6] 6.6.3.2, p. 6-182 | corrected | First removed, now restored from the rule text: metered load settles every 15 minutes at this energy-weighted price. Separate session |
| ERCOT ancillary service prices by 15 minutes, "secondary" | [ERCOT API spec][eapi], `NP6-796-ER` | corrected | Now from ERCOT's own product list |
| ERCOT energy settlement equation and the -$251 floor "not read" | [Section 6][np6] 6.6.1.1, p. 6-139; 6.6.3.1 to 6.6.3.3, pp. 6-167 to 6-187 | corrected | Added for the Resource Node price and the three amounts. Separate session |
| 10 MWh produced into a price spike "stays at $1,250" | [Section 6][np6] 6.6.3.1(4) | corrected | True for schedules and trades only. Metered generation is priced by base point × seconds and earns $2,289.98 with base points of 0, 36 and 84 MW. Both cases shown, quiz 5 rewritten. Separate session |
| Weight of each interval in the meter price | [Section 6][np6] 6.6.3.1(4) | corrected | Added: the summed base point, negatives as zero, is at least 0.001 MW, so the price is $228.9983 and not $229.00. The formula in force is the same in the December 2025 and December 2026 editions. NPRR1188 and NPRR1214, not in force, keep the weights and drop the deployment adder. Separate session |
| ERCOT load example, $1,900 | [Settlement deck][ertm], PDF p. 33 | confirmed | Recomputed. Separate session |
| ERCOT hub and Load Zone price construction, weights behind `RTSPPEW` | none | could not check | Not in the separate session's record. Labelled |
| ERCOT display duration, cited to a web archive | none | corrected | Claim and archive link removed |
| WEIM three layers and their prices | [BPA rate schedule BP-26][bpar] Section IV.A-B, PDF pp. 69-73 | corrected | Same rule as before, but now from a rate schedule in force that cites CAISO tariff 29.11(b), not from a training deck |
| "Non-participating generation does not go through these layers" | [BPA rate schedule BP-26][bpar] IV.A.2, PDF pp. 69-70; [BPA workbook][bpag] | corrected | Only UIE if the schedule does not change after T-57; all three layers if it does |
| Load at the hourly LAP price | [BPA rate schedule BP-26][bpar] IV.A.1, PDF p. 69 | confirmed | |
| CC 6046 limit: base of the 5% unknown | [BPA rate schedule BP-26][bpar] IV.C.3, PDF p. 74 | corrected | The customer's daily average schedule |
| CC 6045 condition | [BPA 2022-05][bpa22] p. 30; [BPA rate schedule BP-26][bpar] IV.C, PDF p. 74 | confirmed | |
| Base schedule times | [BPA 2018][bpa18] pp. 49, 52; [BPA OATT][bpat] Attachment Q §4.2.4.5.2, PDF p. 512 | confirmed | Binding at T-55 added |
| Example C inputs, codes 64600, 64700, 64750, 70-80% share | [BPA 2018][bpa18] pp. 75, 95-96; [BPA 2022-05][bpa22] p. 39 | confirmed | The share is now dated 2018 |
| Code numbers still current after EDAM | [BP-26E record of decision][bpae], PDF p. 13 | could not check | CAISO renumbered some codes on 2026-05-01; the list was not read. The lesson says to check |
| BPA workbook formulas and signs, generator and load | [Generator workbook][bpag], [load workbook][bpal] | confirmed | |
| T+7B fill with expected energy, T+70B | [Tariff Section 11][s11] 11.29.7.1, 11.29.7.1.1, pp. 169-170 | corrected | The fill happens at T+9B, the first statement. Separate session |
| CAISO settlement formulas in the tariff | caiso.com | could not check | Only the statement calendar was read. Labelled |
| 21 BAs in May 2025, WEIM since 2014; EDAM dates | [BPA 2025][bpadam], PDF p. 6; [BP-26E record of decision][bpae]; [Utility Dive][ud1]; [RTO Insider][rti1] | confirmed | |
| Feed names and archive periods | [Data Miner API Guide][dm] pp. 41-42, 51; ERCOT API spec; gridstatus code; MISO and ISO-NE files opened 2026-12-28 | confirmed | |
| Examples A-D, the ERCOT example and five quiz answers | recomputed | confirmed | |

## `uzlasma-takvimi`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| MISO S7, S14, S55, S105; full recalculation, increment billed; invoice on S7 since 2011-10-01 | [BPM-005 r29][bpm5] §2.1.3, PDF pp. 26-27, 50 | confirmed | Cut-off at noon EST the day before each run added |
| MISO 120-day, one-year and 0.5% limits; r27 and r28 dates and dockets | [BPM-005 r29][bpm5] §2.20.5, PDF pp. 125-126; history, p. 3 | confirmed | |
| SPP S7, S53, S120, R-statements, meter deadlines, 330 and 365 days, reasons for resettlement | [SPP Protocols 120][sp120] §4.5.11, PDF pp. 242-245 | confirmed | |
| SPP weekly invoice by 08:00 CPT | [SPP Protocols 120][sp120] §4.5.12, PDF pp. 248-249 | confirmed | Thursday and payment days added |
| PJM weekly and monthly bill, due dates, two-year adjustment window, "A" in "ADJ" | [M29][m29] §1.1, §1.5, PDF pp. 7-8, 11 | confirmed | Source date was wrong: Rev. 32 is effective 2025-05-21 |
| PJM ratable payment to net sellers | [M29][m29] §1.2, PDF p. 9 | confirmed | Same 97% example |
| PJM meter error correction: monthly weighted prices, deadline, two years | [M28][m28] §12.1, PDF p. 126; [PJM OA][oa] Schedule 1 §3.6.1, PDF p. 417 | confirmed | The OA says "all intervals of that month". Scope of the formula stated |
| PJM load reconciliation: energy line, two-month lag, loss de-ration factor | [M28][m28] §3.4, §3.9, PDF pp. 24, 29 | confirmed | |
| PJM load reconciliation: congestion and loss prices "inferred" | [M28][m28] §8.3, §9.3, PDF pp. 96, 109 | corrected | Now read: RT price at the aggregate sink bus, plus an adjusted rate for residual metered load |
| "No nodal view of the hour is needed" | [M28][m28] §8.3 | corrected | Removed; the price is that of the contract's sink |
| NYISO review days 55, 70, 75, 90, 120, 130, 135; five months | [NYISO MST][nmst] §7.4.1.1, PDF pp. 371-373 | confirmed | |
| NYISO hard stop | [NYISO MST][nmst] §7.4.1.2, PDF pp. 373-375 | corrected | A challenged invoice closes later; two to six months of evaluation added |
| NYISO invoices | [NYISO MST][nmst] §7.2.2, PDF pp. 364-365 | confirmed | |
| ISO-NE 101 days, rerun charges, operator decisions not reopened | [MR1][mr1] III.3.6, III.3.7, PDF pp. 138-140 | confirmed | |
| ISO-NE statement days; monthly statement after the 9th | [Billing Policy][bill] §1.3, §2.1-2.2, PDF pp. 3-5; [ISO-NE M-28][im28], PDF p. 8 | confirmed | Five-month lag of the reconciliation bill added |
| ISO-NE "III.3.7(f) criteria" without content | [MR1][mr1] III.3.7(f), PDF p. 140 | corrected | The two conditions are now stated |
| CAISO calendar, taken from BPA | [Tariff Section 11][s11] 11.29.7.1, p. 169; 11.29.7.4, pp. 172-173; 11.29.10, pp. 189-190 | corrected | T+9B and T+70B always; T+11M, T+21M, T+24M (234, 446, 512 business days) if necessary; invoice every Wednesday. The 36-month list covers trading days of 2018 to 2020 only. Separate session |
| CAISO first statement: missing meter data filled at T+7B, from BPA | [Tariff Section 11][s11] 11.29.7.1.1, pp. 169-170 | corrected | Filled at T+9B: expected energy for generation, scheduled demand for load. Separate session |
| CAISO meter submission by T+7B; dispute deadlines | [BPA 2022-03][bpa31] pp. 26-27; [BPA EIM practice v5][bpabp] H.4, PDF pp. 19-20 | confirmed | Not in the tariff passages read, so labelled as BPA. All four deadlines are 22 business days after the statement |
| CAISO waiver for T+70B disputes, May to July 2026 | [ER26-3104][o3104]; [ER27-230][o230] | corrected | Row added: disputes were open until 2026-12-24. Separate session |
| ERCOT settlement calendar "not read" | [Nodal Protocols, Section 9][np9] 9.2.4, p. 9-5; 9.5.4 to 9.5.8, pp. 9-15 to 9-18; 9.6, 9.7, pp. 9-19 to 9-20 | corrected | Row, example dates and quiz question 4 added. Dispute deadlines were not read. Separate session |
| PJM price verification, four-interval rule | [M11][m11] §2.10-2.11, PDF pp. 75-77 | confirmed | Rev. 137 is now Rev. 138 |
| MISO preliminary and final prices | [BPM-002 r27][bpm2] Exhibit 9-1 and §9.1, PDF pp. 316, 319; [Market Reports page][mmr] | confirmed | Deadline of five business days added |
| SPP price correction rules | [SPP Protocols 120][sp120] §7.2, PDF pp. 329-331 | confirmed | Was cited to version 119 |
| NYISO price correction deadlines | [NYISO MST][nmst] Attachment E, 20.1-20.3, PDF pp. 632-634 | confirmed | |
| ISO-NE price finality, day-ahead and real-time | [MR1][mr1] III.2.9A-B, PDF pp. 117-119 | confirmed | |
| CAISO price correction windows, from the press | [Tariff Section 35][s35] 35.2-35.3, pp. 2-4; [Section 33][s33] 33.35, p. 96; [Section 29][s29] 29.35, p. 96 | corrected | The press report gave both markets 180 days. Only day-ahead has them; real time has 90 days after an EIM entry. PGE keeps the longer window possible until 2027-03-30. Separate session |
| ERCOT price finality "not read" | [Section 4][np4] 4.5.2(5)-(6), pp. 4-92 to 4-93; [Section 6][np6] 6.3(5)-(7), section from p. 6-3 | corrected | Second business day, 10:00 and 16:00; thresholds and the Board step added. Separate session |
| ISO-NE preliminary against final, ten days | ten file pairs, 2026-10-01 to 10-28, every third day | corrected | The old sample days were not recorded. New run: no price changed |
| Protocols v119 "moved the formulas" | [SPP Protocols 120][sp120], history, PDF p. 527 | corrected | It renamed the document |
| Other rows of the change table | [ISO-NE AMR][amr], PDF p. 32; [ERCOT SOM][eimm], PDF p. 30; [M28][m28], PDF pp. 9, 171; [SPP MMU][smmuq], PDF p. 7; [BP-26E record of decision][bpae], PDF p. 13; [RTO Insider][rti1]; [IMM Q3][q34], PDF p. 7 | confirmed | M28 Rev. 105 row added |
| Markets+ calendar and October 2027 | [Markets+ Protocols][mplus] §4.5.13, PDF pp. 504-506; [Markets+ page][mpage] | confirmed | |
| Public fields: `is_verified`, `prelim_or_final`, ERCOT LMP names, version fields | [Data Miner API Guide][dm] pp. 24-27, 41, 44; gridstatus `miso_api.py`, `ercot.py`, `caiso.py`; [SPP data guide v36][spd36] | corrected | `is_verified` is only in the metered feed; the MISO parameter is `preliminaryFinal`; ERCOT's raw names are `LMPOriginal`, `LMPCorrected`; PJM's public reconciliation rates added |
| Examples 1-7, all dates, five quiz answers | recomputed | confirmed | |
| Live file test | MISO and ISO-NE files, 2026-12-28 | confirmed | Redone with new dates |

[hogan]: https://lmpmarketdesign.com/papers/Hogan_Pope_ERCOT_050917.pdf
[m28]: https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf
[m11]: https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf
[m06]: https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf
[m29]: https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf
[oa]: https://www.pjm.com/directory/merged-tariffs/oa.pdf
[dm]: https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf
[dd]: https://www.pjm.com/markets-and-operations/data-dictionary
[q21]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf
[q23]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf
[q24]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf
[q213]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf
[q34]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec4.pdf
[s425]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec4.pdf
[bpm5]: https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip
[bpm2]: https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip
[mimm]: https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf
[mq1]: https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf
[sg]: https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip
[sp]: https://www.spp.org/Documents/78066/Integrated%20Marketplace%20Protocols%20120a.zip
[sp120]: https://www.spp.org/Documents/78065/Integrated%20Marketplace%20Protocols%20120.zip
[smmu]: https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf
[smmuq]: https://www.spp.org/Documents/78052/SPP%20MMU%20QSOM%20Summer%202026.pdf
[spdg]: https://www.spp.org/Documents/73981/Settlements_Public_Data_Guide_v2.11_20250602.pdf
[urdf]: https://www.spp.org/Documents/71468/20240415_Revisions%20to%20Modify%20the%20Uninstructed%20Resource%20Deviation%20Charge_ER24-1754-000.pdf
[urdo]: https://www.spp.org/Documents/71798/20240612_Order%20-%20Revisions%20to%20Modify%20the%20Uninstructed%20Resource%20Deviation%20Charge_ER24-1754-000.pdf
[urdn]: https://www.spp.org/Documents/72379/20240916_Notice%20of%20Effective%20Date%20-%20Revisions%20to%20Modify%20the%20Uninstructed%20Resource%20Deviation%20Charge_ER24-1754-000.pdf
[noatt]: https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf
[nmst]: https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf
[nimm]: https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf
[mr1]: https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf
[appf]: https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_f.pdf
[prim]: https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf
[emm]: https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf
[amr]: https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf
[cadc]: https://media.cadc.uscourts.gov/judgments/docs/2018/06/17-1101-1735492.pdf
[eimm]: https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
[eimm24]: https://www.potomaceconomics.com/wp-content/uploads/2025/06/2024-State-of-the-Market-Report.pdf
[eimm23]: https://www.potomaceconomics.com/wp-content/uploads/2024/05/2023-State-of-the-Market-Report_Final.pdf
[o825]: https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf
[o844]: https://www.govinfo.gov/content/pkg/FR-2018-04-25/html/2018-08609.htm
[o890]: https://www.govinfo.gov/content/pkg/FR-2007-03-15/pdf/E7-3636.pdf
[bpa18]: https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf
[bpa22]: https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220526-eim-workshop.pdf
[bpadam]: https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf
[cfr]: https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28
[eapi]: https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json
[bpar]: https://www.bpa.gov/-/media/Aep/rates-tariff/bp-26/Final-Proposal/Appendix-EFinal-Proposal-Transmission-Rate-Schedules-and-GRSPsBP26A01AP02.pdf
[bpat]: https://www.bpa.gov/-/media/Aep/transmission/open-access-transmission-tariff/bpa-oatt.pdf
[bpae]: https://www.bpa.gov/-/media/Aep/rates-tariff/bp-26e/bp-26e-a-01-bp-26e-rod.pdf
[bpab]: https://www.bpa.gov/-/media/Aep/rates-tariff/bp-26e/bp-26e-a-01-ap02-appendix-b-revised-acs-26-rate-schedule.pdf
[bpag]: https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/xxxxx-cust-name-gr-gen-resource-imbalance-cc64750-64600-64700-20220513-0611-td20220106-recalc70.xlsx
[bpal]: https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/xxxxx-cust-name-load-uiecc-64750-20220429-0755-td20211228-recalc70.xlsx
[bpa31]: https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220331-eim-workshop.pdf
[ud1]: https://www.utilitydive.com/news/edam-is-solid-and-stable-so-far-says-caiso/819579/
[rti1]: https://www.rtoinsider.com/147173-pge-edam-entry-smooth-huge-opportunities
[bpaw]: https://www.bpa.gov/-/media/Aep/rates-tariff/bp-26e/BP-26E-Workshop---Nov-6.pdf
[bill]: https://www.iso-ne.com/static-assets/documents/2017/09/sect_i_ex_id.pdf
[im28]: https://www.iso-ne.com/static-assets/documents/100039/manual_28_revision_rev67_effective_09012026.pdf
[bpabp]: https://www.bpa.gov/-/media/Aep/transmission/business-practices/tbp/eim-bp.pdf
[mmr]: https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/
[mplus]: https://www.spp.org/Documents/73199/MarketsPlus%20Protocols%20-%20Combined%20-%20MPEC%20Approved%20as%20of%2020250131.pdf
[mpage]: https://www.spp.org/western-services/marketsplus/
[spd36]: https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip
[np4]: https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx
[np6]: https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx
[ertm]: https://www.ercot.com/files/docs/2026/11/17/2026_11-Real-Time-Market-Energy-Settlement.pdf
[np9]: https://www.ercot.com/files/docs/2023/06/01/09-120126_Nodal.docx
[s11]: https://www.caiso.com/documents/section-11-california-iso-settlements-and-billing-as-of-jul-22-2026.pdf
[s29]: https://www.caiso.com/documents/section-29-energy-imbalance-market-as-of-sep-11-2026.pdf
[s33]: https://www.caiso.com/documents/section-33-extended-day-ahead-market-as-of-sep-11-2026.pdf
[s35]: https://www.caiso.com/documents/section-35-market-validation-and-price-correction-as-of-may-1-2026.pdf
[o3104]: https://www.caiso.com/documents/aug-25-2026-order-granting-waiver-request-edam-settlement-dispute-deadlines-er26-3104.pdf
[o230]: https://www.caiso.com/documents/nov-20-2026-order-granting-waiver-request-edam-settlement-dispute-deadlines-er27-230.pdf
