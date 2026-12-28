# Audit: eight natural gas lessons checked against primary documents

Audited 2026-12-28, updated the same day with the ERCOT and CAISO texts. Lessons: `boru-hatti`, `cash-out`, `ofo-cezalari`, `gaz-gunu`, `gaz-bazi`, `henry-hub`, `gaz-depolama`, `gazdan-lmp-ye`, English and Turkish. `lng-netback`, `spark-isi-orani` and `tolling` moved to a second agent and are not covered here.

## Method

Each document was opened on 2026-12-28 and read from its own text; a source read earlier is marked with its date. Every worked example, table and quiz answer was run again in Python. "Corrected" means that the source did not support the lesson, or that a gap was filled, and both languages were changed.

## Limits

- `ferc.gov`, `cmegroup.com`, `spglobal.com`, `ercot.com`, `caiso.com` and `nyiso.com` were closed. Nothing was done to get around this. Tariffs, orders and filings were read where the pipeline, an ISO, the CFTC, the Department of Energy or the Federal Register posts them.
- Pipeline rules come from four Kinder Morgan tariffs (TGP, SNG, EPNG, CIG). The lessons teach them as those tariffs' rules, not as national rules.
- CME's current settlement procedure and S&P's current method guide were not read. The lessons rest on a CFTC description of 2007, a NYMEX filing of 2016 and Platts texts of 2009 and 2013 posted by the CFTC, and say so.
- NAESB standards are sold, so they were not used. Times come from 18 CFR 284.12, Order 809 and the tariffs.
- The ERCOT and CAISO texts were read on 2026-12-28 by a cloud session that can open those hosts. Rows marked "second session" rest on its audit for issue #3. I did not open the documents.
- EIA's daily price page keeps no archive. Its table was read on 2026-11-01; only the Henry Hub value could be checked again.
- The TGP Cashout Report of 2026-11-30 (RP27-212-000) was not opened.

## Result

| Lesson | Confirmed | Corrected | Could not check | Claims | Status |
|---|---:|---:|---:|---:|---|
| `boru-hatti` | 11 | 9 | 0 | 20 | draft to verified |
| `cash-out` | 12 | 4 | 0 | 16 | draft to verified |
| `ofo-cezalari` | 13 | 5 | 0 | 18 | draft to verified |
| `gaz-gunu` | 12 | 11 | 0 | 23 | draft to verified |
| `gaz-bazi` | 17 | 9 | 0 | 26 | draft to verified |
| `henry-hub` | 13 | 11 | 0 | 24 | draft to verified |
| `gaz-depolama` | 14 | 7 | 0 | 21 | draft to verified |
| `gazdan-lmp-ye` | 16 | 8 | 0 | 24 | draft to verified |
| Total | 108 | 64 | 0 | 172 | |

## Sources and revisions

| Source | Revision or page stamp |
|---|---|
| [TGP tariff][tgp] | Sheets 14-16 effective 2026-11-01 (RP26-1329-000); Sheet 32 effective 2026-04-01 (RP26-589-000); other sheets dated per row |
| [SNG tariff][sng] | Section 14 effective 2019-09-01; Sections 17 and 41 effective 2018-12-01 |
| [EPNG tariff][epng] | §10.3 effective 2017-04-01; §11.1 effective 2023-08-01 |
| [CIG tariff][cig] | §1.1 effective 2022-04-01 |
| [18 CFR 284.12][cfr28412] | 2025 edition, with [Order 587-AB][o587ab] (2026-05-28) |
| [PJM Manual 11][m11] | Rev. 138, effective 2026-12-01 |
| [PJM Manual 15][m15] | Rev. 50, effective 2026-12-01 |
| [PJM Operating Agreement, Schedule 1][oa] | §6.4.1 effective 2026-05-26 (ER26-527-001) |
| [MISO BPM-002][bpm002] | r27, effective 2026-09-30 |
| [MISO BPM-009][bpm009] | r25, effective 2026-07-09 |
| [SPP Protocols][spp121] | 121, 2026-11-03 |
| [NYISO Market Services Tariff][mst] | File posted 2026-10-29 |
| [ISO-NE Market Rule 1][mr1] | Stamped 2026-11-01; [Appendix A][mr1a] 2026-10-22 (ER26-3176-000) |
| [Platts guide][plattsguide] | July 2013, attached to CME submission 13-503 |
| [EIA daily price series][hhd] | Release of 2026-12-23 |
| ERCOT Nodal Protocols, [Section 2][np2] and [Section 4][np4] | December 1, 2026; second session |
| ERCOT [Verifiable Cost Manual][vcm]; [NPRR1172][i1172] | December 1, 2026; effective 2024-03-01; second session |
| CAISO tariff, [Section 39][s39] and [Appendix A][appa] | 2026-05-01 and 2026-05-29; second session |
| [CAISO BPM for Market Instruments][bpmmi] | v96, 2026-12-07; second session |

## `boru-hatti`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Zone 1 to Zone 6 FT-A base rates 16.0460 and 0.2059, commodity minimum 0.0300 | [TGP tariff][tgp] Sheets 14-16 | Confirmed | PDF pp. 15-17 |
| Maximum rates 16.0837 and 0.2075, overrun 0.7361, surcharges 0.0377, 0.0012, 0.0016 | [TGP tariff][tgp] Sheets 14-16, RP26-1329-000 | Corrected | Since 2026-11-01: 16.0812, 0.2073, 0.7359, 0.0352, 0.00116, 0.0014 |
| Fuel 3.95%, 0.27%, 4.73%, losses 0.05%, EPCR 0.0422; displacement pays losses only | [TGP tariff][tgp] Sheet 32, RP26-589-000 | Confirmed | Effective 2026-04-01 |
| Rates exclude the ACA; the ACA is a unit charge FERC sets each fiscal year | [TGP tariff][tgp] Sheets 14-16, Art. XXIV | Confirmed | The value 0.0015 stays illustrative; `ferc.gov` was not opened |
| Fuel tracker: base period, 1 April, formula, Dth-miles for fuel, Dth for losses | [TGP tariff][tgp] Art. XXXVII §2, §3, §5 | Confirmed | |
| "Some pipelines fold fuel into the base rate" | none found | Corrected | Removed; replaced by the CIG (§13.1) and SNG (§35.2) update calendars, both read |
| Reservation fee must recover all fixed costs | [18 CFR 284.7(e)][cfr2847] | Confirmed | |
| Release: rate cap, best offer, posting, contract stays in force, bidding exemptions, 28-day gap | [18 CFR 284.8][cfr2848] (b)(2), (d), (e), (f), (h) | Confirmed | |
| Asset manager period "at least five months or 155 days" | [18 CFR 284.8][cfr2848](h)(3)(i) | Corrected | For releases up to one year it is the shorter of that and the release term |
| PV and net revenue tests, 1,825-day limit, 365/12, matching right | [TGP tariff][tgp] Art. VI §1.6 | Confirmed | Effective 2014-06-01, not 2014-05-22 |
| FERC interest rate 6.75% for Q4 2026 | [18 CFR 154.501(d)][cfr154501], [Federal Reserve prime rate][mprime] | Confirmed | Computed; Q1 2027 added: 6.96% |
| How a surplus over the releasing shipper's bill is paid | [TGP tariff][tgp] Art. VI §1.11(i) | Corrected | The remark "not verified" is gone: the credit equals the demand charge invoiced, with no cap stated |
| CIG TF-1 maximum 7.4268 and 0.0095 | [CIG tariff][cig] §1.1 | Confirmed | Effective 2022-04-01 |
| SNG's 12.77 for Shell shows a rate that differs from the maximum | [SNG tariff][sng] §2.1, §2.7 | Corrected | 12.77 equals SNG's contesting-party maximum. Replaced by Dalton Utilities, 20.38 |
| CIG and EPNG treatment of electricity ("not read") | [CIG tariff][cig] GT&C §13.2, [EPNG tariff][epng] §3 | Corrected | Read and filled in |
| Henry Hub 30.72 on 2026-01-23 | [EIA daily series][hhd] | Confirmed | Release of 2026-12-23 |
| RM25-12 blanket certificate limits: proposal, final or not "not verified" | [NOPR][rm2512], [notice of 2026-12-23][rm2512ea] | Corrected | Still a proposal |
| Posting duties, index of customers | [18 CFR 284.13][cfr28413] (c), (d)(1) | Confirmed | |
| "EIA does not publish pipeline fuel rates"; Enbridge InfoPost as an example | none; site returned 403 | Corrected | Both removed; TC eConnects opened and kept |
| All example steps, tables and 5 quiz answers | Python re-run | Corrected | Recomputed with the rates in force; quiz letters unchanged |

## `cash-out`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| TGP daily charge: eight regions, ±4.5% e-mail, ±5% trigger, 10% / 20% / 1,000 Dth bands at 2 and 4 times PAL, three exceptions | [TGP tariff][tgp] LMS-MA §7(a), Sheets 248-249 | Confirmed | Effective 2025-10-01 |
| PAL maximum 0.3361 | [TGP tariff][tgp] Sheet 59 | Confirmed | Effective 2022-11-01 |
| Trading to the 17th business day, one day's notice, in-kind option, 40% rollover rule | [TGP tariff][tgp] LMS-MA §7(b), (c)(i), (ii) | Confirmed | |
| TGP tiers 100/115/130/140/150% of HP and 100/85/70/60/50% of LP, 2,000 Dth at AP | [TGP tariff][tgp] LMS-MA §7(c)(vii), LMS-PA §7(d) | Confirmed | Sheets 251-252, 267-268 |
| Reference prices: seven lowest, seven highest, month plus seven days, 12 regions | [TGP tariff][tgp] LMS-PA §7(c) | Confirmed | Added: four regions borrow another NGI price |
| Transportation Component runs both ways | [TGP tariff][tgp] LMS-MA §7(c)(iii) | Confirmed | Valuing the fuel at AP stays labelled as an assumption |
| Commodity rate 0.2075 | [TGP tariff][tgp] Sheets 14-16, RP26-1329-000 | Corrected | 0.2073 since 2026-11-01; component 65,511.85 becomes 65,475.85 |
| Net Cashout Balance: year to 31 August, 4 million dollar limit, Non-Offending parties, report by end of November | [TGP tariff][tgp] LMS-MA §7(g), Sheets 253-256 | Confirmed | Sheets 254-256 date from 2018-10-01; source entry fixed |
| Pipelines may not keep net penalty revenue | [18 CFR 284.12(b)(2)(v)][cfr28412] | Confirmed | |
| Invoice by the 9th business day | [TGP tariff][tgp] Art. VII §1 | Confirmed | |
| SNG tiers, 5,000 Dth, majority and minority, system band, index, percentage base, posting | [SNG tariff][sng] GT&C §14.1 | Confirmed | Effective 2019-09-01 |
| SNG daily imbalance penalty 1, 5 and 15 dollars | [SNG tariff][sng] GT&C §41.4 | Confirmed | Effective 2018-12-01 |
| "EPNG does not use tiers" | [EPNG tariff][epng] GT&C §10.3(d) | Corrected | Wrong. Five tiers apply to the part above the threshold: 110 to 140% and 90 to 60% |
| EPNG thresholds 5, 3, 0%, two-index price rule, small imbalances, basin indices, posting by the 15th | [EPNG tariff][epng] GT&C §10.3(a) to (c) | Confirmed | Effective 2017-04-01 |
| EPNG stress-day charges cited to §14.1 | [EPNG tariff][epng] GT&C §11.1 | Corrected | §11.1 (2023-08-01) is the right section |
| All examples and 5 quiz answers | Python re-run | Corrected | EPNG example 230,000 becomes 238,700, comparison row 30,000 becomes 33,000, quiz 5 now 67,500 |

## `ofo-cezalari`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| OFO rules, penalty limit, no retained penalty revenue | [18 CFR 284.12(b)(2)(iv), (v)][cfr28412] | Confirmed | |
| Order 637: the credit limits the incentive to use OFOs for revenue | [65 FR 10156][o637], footnote 189 | Confirmed | |
| TGP steps, notice times, tolerance floor, 0.2198, 5, 10, 15 plus spot, exemptions | [TGP tariff][tgp] Art. X §2-§5, Sheets 357-361 | Confirmed | 0.2198 is written in §3.4, so the November 2026 rate change does not touch it. Two exemptions added |
| Split of the penalty: spot part to cash-out, rest to a credit pool; volume rule | [TGP tariff][tgp] Art. XXXV | Confirmed | Effective 2025-05-01 |
| 25 dollars/Dth for FS withdrawals below the minimum | [TGP tariff][tgp] Rate Schedule FS §3.4(b) | Confirmed | |
| Critical Day duty of a balancing party, cited to LMS-MA §7(b) | [TGP tariff][tgp] LMS-MA §8, Sheet 257 | Corrected | The sentence is in §8, for the Storage Swing Option |
| 0.6722 and 1.3444 daily charge; Net Cashout Balance rules | [TGP tariff][tgp] LMS-MA §7(a), §7(g) | Confirmed | |
| SNG Levels 1 to 3, thresholds, notice, 5 dollars without electronic metering; 4% scheduling penalty | [SNG tariff][sng] GT&C §41.2, §41.3 | Confirmed | Effective 2018-12-01 |
| SNG credit "not read" | [SNG tariff][sng] GT&C §14.2(b), (c), §17.1 | Corrected | Read and filled in |
| CIG five times the monthly Spot Index Price above 2,500 Dth or 5% | [CIG tariff][cig] Statement of Rates §1.1 | Confirmed | |
| CIG credit "not read" | [CIG tariff][cig] GT&C §15.1 | Corrected | Read and filled in |
| EPNG Critical Condition Rate, 1.5, 2, 2.5 tiers, SOC and COC thresholds, one penalty, 200 dollars, crediting | [EPNG tariff][epng] Statement of Rates, GT&C §1.10A, §11.1, §14.1, §14.2 | Confirmed | |
| Gas constraints as a parameter exception | [PJM Manual 11][m11] §2.3.4, p. 40 | Confirmed | Rev. 138 replaces Rev. 137 |
| Fern: 362 dollars/MWh over 10 days, above 100 dollars/MMBtu on 01-27 | [PJM IMM, 2026-04-08][imm-fern] pp. 4-5 | Confirmed | |
| Order 587-AB: WGQ 5.3.74, compliance 2027-01-01 | [91 FR 31651][o587ab] ¶17, ¶22 | Confirmed | |
| TGP Cashout Report "expected by end of November 2026" | [Federal Register 2026-24645][frcash] | Corrected | Filed 2026-11-30, RP27-212-000. The report itself was not read, and the lesson says so |
| Portals that returned 403; "most visible OFO systems" | none | Corrected | Replaced by one line on scope |
| All examples and 5 quiz answers | Python re-run | Confirmed | Step 8 uses the rounded prices shown |

## `gaz-gunu`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Gas day starts at 09:00 CCT, nationwide for interstate pipelines | [18 CFR 284.12(b)(1)(i)(B)][cfr28412]; [Order 809][o809] | Corrected | The rule itself is now cited, not only the order |
| Five cycles, all times, flow starts, bumping | [TGP tariff][tgp] Art. IV §2(d), Sheets 312-313; [Order 809][o809] Tables 7 and 8 | Confirmed | NAESB text is paid and was not used |
| Bumping "Yes" in Intraday 1 and 2 | [Order 809][o809] Table 8; [TGP tariff][tgp] Art. IV §2(f), (g) | Corrected | Only interruptible service can be bumped in the standard. TGP adds one case for firm storage customers |
| TGP "promises hourly scheduling after 19:00" | [TGP tariff][tgp] Art. IV §2(d), (e) | Corrected | Hourly nominations for 23:00 to 08:00, by mutual agreement |
| "Subsection (h) not read" | [TGP tariff][tgp] Art. IV §2(h), Sheet 314 | Corrected | Read; its limits are in the lesson |
| Uniform hourly flow assumption | [Order 809][o809] ¶5 | Confirmed | |
| Quotes on the morning ramp and two electric days given as FERC's words | [Order 809][o809] ¶28, footnote 41 | Corrected | They are commenters' views. One quote kept with the right speaker |
| TGP uniform hourly quantities; EPNG 13% or 200 Dth/h | [TGP tariff][tgp] Art. X §4.4; [EPNG tariff][epng] §14.1(b)(ii) | Confirmed | |
| Gas day on clock-change days "not covered"; CCT assumed to follow daylight time | [EPNG tariff][epng] §1.12; [TGP tariff][tgp] Art. I (30) | Corrected | Resolved: 23 or 25 hours, and CCT follows daylight time |
| PJM 11:00, 13:30, 14:15; intraday runs at 09:00, 14:15, 18:00 | [PJM Manual 11][m11] p. 12, §2.3.1, §2.5.4 | Confirmed | Rev. 138 |
| MISO 10:30 and 13:30 EPT | [MISO BPM-002 r27][bpm002] Exhibit 2-1 | Confirmed | |
| MISO "posts Post-DA RAC decisions by 18:00" | [MISO BPM-002 r27][bpm002] Exhibit 2-1 | Corrected | The run is due by 18:00; notices go out from 18:00 to midnight |
| ISO-NE 10:30 and 13:30 | [Market Rule 1][mr1] III.1.10.1A, III.1.10.8(b) | Confirmed | |
| NYISO 05:00, 04:45, 11:00 | [NYISO MST][mst] §4.2.1.1, §4.2.5 | Corrected | Times right; the 11:00 rule is in §4.2.5, not §4.4.2 |
| SPP 09:30 and 13:00 | [SPP Protocols 121][spp121] §4.3.1 | Confirmed | Added: LMPs follow the schedules |
| SPP Day-Ahead RUC "by 13:45 at the latest" | [SPP Protocols 121][spp121] §4.3.2 | Corrected | 13:45 or 45 minutes after the results, whichever is later |
| Gas day starts at 10:00 Eastern, HE11 | [Potomac, NYISO 2025][nysom] p. 219; [ISO-NE IMM 2025][amr] p. 33 | Confirmed | |
| Order 587-AA compliance 2025-08-01 | [89 FR 97518][o587aa] Dates | Confirmed | Also used in `ofo-cezalari` |
| Order 587-AB dates, three standards, posting fields | [91 FR 31651][o587ab] ¶17, ¶20-22 | Confirmed | |
| CIG compliance filing | [CIG RP26-1158][cig587] | Confirmed | Filed 2026-08-31 |
| ERCOT and CAISO day-ahead times | [Section 4][np4] 4.5.1(1), p. 4-85, and 4.5.2(1), (2), p. 4-90; [Appendix A][appa] PDF p. 128; [BPM][bpmmi] PDF pp. 37-38, 133 | Corrected | Second session. Two rows added: 10:00 and 13:30 Central, 10:00 and 13:00 Pacific. Slack is −30 and −120 minutes, computed in Python for a winter and a summer day |
| ISO-NE file stamps "12:42 to 13:24 EST" | [ISO-NE day-ahead files][isone-da], ten files | Corrected | The earliest stamp is in EDT. Re-read with four December and October files |
| All examples and 5 quiz answers | Python re-run | Confirmed | |

## `gaz-bazi`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Basis future: Inside FERC minus NYMEX, 2,500 MMBtu, last trade, payment | [ICE Waha Basis][ice-wah]; [ICE TETCO M3 Basis][ice-tmt] | Confirmed | Pages dated 2026-12-28 |
| Index future: last trade "not in the notes" | [ICE Waha Index][ice-wai] | Corrected | Last business day before the month. Calendar-day average confirmed |
| Swing future: lot "not in the notes" | [ICE Algonquin Swing][ice-als] | Corrected | 2,500 MMBtu. Last trade and 65 daily periods confirmed |
| Physical Basis LD1 and Physical Gas Daily Monthly pricing | [ICE XT8][ice-xt8]; [ICE XU0][ice-xu0] | Confirmed | |
| Henry LD1: cash, 2,500 MMBtu, same last day as NYMEX | [ICE Henry LD1][ice-h] | Confirmed | Source added |
| NYMEX expiry three business days before the month | [EIA futures definitions][eia-fut] | Confirmed | CME page closed |
| NYMEX final settlement method "not verified" | [CFTC 5359-07][cftc5359] | Corrected | 14:00 to 14:30 volume-weighted average, as CFTC described it in 2007. Current CME rule not read, and the lesson says so |
| Inside FERC and Gas Daily methods "not verified" | [Platts letter, 2009][platts]; [Platts guide, 2013][plattsguide]; [CFTC, 75 FR 23718][hen2010] | Corrected | Descriptions of 2009, 2010 and 2013 added. S&P's current method not read, and the lesson says so |
| Bidweek is always five business days | [87 FR 25237][fr87] ¶39 | Corrected | Several index developers have used three days since autumn 2021, usually ending at NYMEX expiry |
| December 2026 dates | rules above, counted | Confirmed | Assumes the 11-26 holiday only; labelled |
| Bidweek; index tests; voluntary reporting; zero volume | [87 FR 25237][fr87] ¶4, ¶11, ¶92, footnotes 4, 5, 42, 98 | Confirmed | |
| 180-day window "in the monthly test" | [87 FR 25237][fr87] ¶92 | Corrected | It applies to the daily test too |
| Safe harbor proposal withdrawn 2025-11-25 | [90 FR 53250][fr90] | Confirmed | |
| Open interest at four hubs on 2026-10-27 | [CFTC COT data][cot] | Confirmed | |
| COT "twice a week through the end of 2026" | [CFTC 9316-26][cftc9316] | Corrected | "By the end of 2026". The data shows it from 2026-12-14 |
| Waha: 46%, 26 July, −6.41 | [EIA, 2024-09-10][eia63044] | Confirmed | |
| Waha 2025 average 0.64 | [SPP MMU 2025][sppsom] p. 128 | Confirmed | |
| EPNG outage 616.8, 180, 552 MMcf/d | [NGI, 2026-10-30][ngi-epng] | Confirmed | Trade press |
| Northeast hubs above 100 dollars; Henry Hub 17.19 on 01-27 | [PJM IMM, 2026-04-08][imm-fern]; [EIA daily series][hhd] | Confirmed | |
| Spark spread at 7,000 Btu/kWh, M3 for Western Hub | [PJM IMM 2026 Q2][imm7] | Confirmed | |
| EIA ten-point table, "most likely" 10-30 delivery | [EIA daily prices][eiaprices]; [EIA daily series][hhd] | Corrected | Date fixed by the 2.68 Henry Hub print. Nine other prices read on 2026-11-01; the page has no archive |
| TGP average, SNG AVG column and monthly mix | [TGP tariff][tgp] Sheet 251; [SNG tariff][sng] §14.1(d), §41.2 | Confirmed | |
| TGP variable cost 0.3614 | [TGP tariff][tgp] Sheets 14-16, 32 | Corrected | 0.3612 with rates from 2026-11-01 |
| Form 552: yearly volumes by filer | [73 FR 1014][fr73] | Confirmed | |
| EIA NYMEX series ended 2024-04-05 | [EIA futures page][eia-futp] | Confirmed | |
| All examples and 5 quiz answers | Python re-run | Confirmed | |

## `henry-hub`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| NG expires three business days before the month | [EIA futures definitions][eia-fut]; [ICE Henry LD1][ice-h] | Confirmed | NG now has its own source |
| Final settlement "from memory, not verified" | [CFTC 5359-07][cftc5359] | Corrected | Volume-weighted average, 14:00 to 14:30, last trading day (2007). Current CME procedure not read; labelled |
| Delivery rules, "Chapter 220 could not be read" | [NYMEX 16-080][nymex16] Appendix A, Rule 220104 | Corrected | 2016 filing posted by CFTC. F.O.B., flow, displacement, intra-hub transfer |
| MNG rules: final price, uniform flow, Sabine, payment on the 20th | [NYMEX 12-044][mng] Ch. 1156 | Confirmed | 2012 text of a sister contract; labelled |
| Fewer than 2% go to delivery | [EIA, 2024-07-29][eia62605] | Confirmed | |
| ICE LD1 and Penultimate terms, tick | [ICE Henry LD1][ice-h]; [ICE Penultimate][ice-phh] | Confirmed | |
| Open interest 1,681,043 and 7,877,583 on 2026-10-27 | [CFTC COT, futures only][cotfut] | Confirmed | |
| Quoted FERC definition of bidweek | [87 FR 25237][fr87] footnote 42 | Corrected | The words in quotation marks were not FERC's. Now paraphrased |
| Bidweek is always five days | [87 FR 25237][fr87] ¶39 | Corrected | Three-day window at several developers since autumn 2021 |
| Basis trades converted at NYMEX final, "from memory" | [Platts letter, 2009][platts] p. 2; [Platts guide, 2013][plattsguide] PDF p. 13 | Corrected | Confirmed as of 2013, with two limits added: first three days, and not at Permian points |
| Weighted average as the index; outliers | [Platts letter, 2009][platts] pp. 2-3; [87 FR 25237][fr87] ¶11 | Corrected | Median and assessment cases added. S&P's current method not read; labelled |
| Daily index formula; definition of Gas Daily "Midpoint" | [Platts guide, 2013][plattsguide] Part III, PDF pp. 14-15; [Gas Daily, 2024-11-06][doegd] | Corrected | Volume-weighted average, rounded to half a cent. The lesson had called the definition unverified. S&P's current guide not read |
| Index developers and ICE trades; zero-volume index | [87 FR 25237][fr87] footnotes 3, 21, 98, 110 | Confirmed | |
| Index tests, 180 days | [87 FR 25237][fr87] ¶92 | Confirmed | |
| Safe harbor withdrawal | [90 FR 53250][fr90] | Confirmed | |
| TGP and SNG index references | [TGP tariff][tgp] LMS-PA §7(c)(iii); [SNG tariff][sng] §14.1(d), §41.2 | Confirmed | |
| Daily spot, 20 to 30 January; monthly 7.72; 2.76 on 10-27 | [EIA daily series][hhd]; [EIA monthly series][hhm] | Confirmed | Release of 2026-12-23 |
| 4.98, 4.875, 3.97, 12.92, 3.13 | [EIA weekly update, 2026-01-22][ngwu] | Confirmed | Last issue of that report |
| 8.42 against 8.15, "gap not explained" | [EIA, January 2026][eia67046]; [EIA futures definitions][eia-fut] | Corrected | Different vendors: Refinitiv and NGI |
| 2025 Henry Hub 3.53 and 3.66 "in Table 5b" | [EIA STEO, October 2026][steo] Table 2 | Corrected | Both numbers right; both are in Table 2 |
| December NYMEX near 2.90 on 2026-10-30 | [NGI, 2026-10-30][ngi-win] | Confirmed | Settled at 2.898 |
| Form 552 fields "not read" | [73 FR 1014][fr73] ¶14 | Corrected | Filled in |
| Undated 2.68 | [EIA daily series][hhd] | Corrected | Traded 10-29, delivered 10-30 |
| All examples and 5 quiz answers | Python re-run | Confirmed | |

## `gaz-depolama`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| FS rates, both areas, F&LR 1.04%, in force 2026-04-01 | [TGP tariff][tgp] Sheet 61 | Confirmed | EPCR is zero; added |
| What each FS charge is multiplied by | [TGP tariff][tgp] FS §5.1 | Confirmed | |
| Ratchets, "contract-specific" only | [TGP tariff][tgp] FS §3.4, §4.3 | Corrected | TGP's own form added: injection 1/150 of capacity a day, withdrawal steps at 30% and 20% |
| Salt cycles faster, "industry knowledge" | [EIA storage basics][eiabasics] | Corrected | Now sourced |
| Market-based storage rates, "industry knowledge" | [18 CFR 284.503][cfr284503] | Corrected | Restated as the rule: allowed after a finding of no market power |
| Design capacity 4,683 Bcf; demonstrated peak below design | [EIA, 2026-06-03][eia67745] | Confirmed | |
| Record 360 Bcf withdrawal | [EIA, 2026-02-05][eia67124] | Confirmed | |
| Henry Hub down 9% | [EIA, 2026-04-28][eia67604] | Corrected | Start date added (February 28) |
| Region table, week of 2026-10-23, and five-year averages | [EIA history file][ngshist]; [EIA statistics][ngsstats] | Confirmed | All 8 rows |
| Standard error 1.1 Bcf for that week | [EIA standard errors][cvhist] | Confirmed | |
| Five-year average by daily interpolation; 80-85 respondents; 60-day lag | [EIA methodology][ngsmeth] | Confirmed | |
| Implied flow and the 4 Bcf reclassification rule | [EIA notes][ngsnotes] | Confirmed | |
| Revision "when the net change is 4 Bcf" | [EIA revision policy][ngsrev] | Corrected | The test is on reported corrections, not on the weekly change |
| Forecast points 2.60 and 3.90 | [EIA STEO, October 2026][steo] | Confirmed | Link moved to the October issue |
| "No FERC rule in 2025 or 2026" | none | Corrected | Unsupported; removed |
| Intrinsic and rolling intrinsic; rolling at or above intrinsic | [Löhndorf and Wozabal][lw] | Confirmed | Table sources moved to this paper. The four original papers stay listed as not read |
| Kirk formula "from memory" | [arXiv:2109.05431][kirk] eq. 67-68 | Corrected | Formula confirmed; label removed |
| Hand trace, LP plan, totals, no-ratchet case, marginal value, duals | Python re-run | Confirmed | Independent LP |
| Rolling step for both shocks; Kirk, Margrabe and the 2,000,000-draw check | Python re-run | Confirmed | |
| Rolling value 1,159,038 | Python, 800 new pairs | Confirmed | 1,168,250, standard error 16,726 |
| 5 quiz answers | Python re-run | Confirmed | |

## `gazdan-lmp-ye`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Incremental heat rate and offer formula, performance factor | [M15 Rev. 50][m15] §1.7.4, §2.2.4, §2.3.2, Attachment B.2 | Confirmed | Rev. 48 to Rev. 50 |
| Adders counted once, "our interpretation" | [M15 Rev. 50][m15] §2.2.3, §2.2.4 | Corrected | §2.2.4 states it in words; label removed |
| "An intraday update is mandatory when costs change" | [M15 Rev. 50][m15] §2.2 | Corrected | Only for sellers that opted in: may raise, must lower |
| 10% adder, limits of 100 and 2,000 | [M15 Rev. 50][m15] §2.9; [PJM OA Schedule 1][oa] §6.4.2(a)(ii) | Confirmed | OA text effective 2026-05-26 |
| A failed three pivotal supplier test means the cost-based offer | [PJM OA Schedule 1][oa] §6.4.1 | Corrected | The offer that costs the system less is used |
| Offers above 1,000 screened, 2,000 limit in LMP, make-whole above it | [M11 Rev. 138][m11] §2.3.6.2, §2.7.4; [Order 831][o831], 18 CFR 35.28(g)(9) | Confirmed | Rev. 137 to Rev. 138 |
| Price as the dual of the balance | [BPM-002 r27][bpm002] Attachment B §4.1 | Confirmed | r26 to r27 |
| MISO caps, 9,999.99 range, five reference-level methods | [BPM-002 r27][bpm002] §4.5, p. 187; [BPM-009 r25][bpm009] §6.9.1 | Confirmed | Fuel adjustment added |
| NYISO fuel update by 04:45, caps, reference levels | [NYISO MST][mst] §4.2.1.1, §21.4.1, §23.3.1.4.6 | Confirmed | |
| SPP mitigated curves and caps | [SPP Protocols 121][spp121] §8.2.2.3, §8.2.5 | Confirmed | 120a to 121 |
| ISO-NE row "not read" | [Market Rule 1][mr1] III.1.9.1; [Appendix A][mr1a] III.A.3.4, III.A.7.5.1 | Corrected | Filled in |
| ERCOT caps, peaker net margin, 10 times gas index | [Section 4][np4] 4.4.11, 4.4.11.1(1)(b), (3), pp. 4-78 to 4-79; [16 TAC 25.509][tac25509] | Corrected | Second session. The lesson gave one cap of 5,000. It is 5,000 for day-ahead offers and 2,000 for real-time offers. The threshold rule and 10 × index stand |
| ERCOT fuel index rule and CAISO offer rule | [Section 2][np2] p. 2-38; [Section 4][np4] 4.4.9.4.1(1), pp. 4-50 to 4-53; [Verifiable Cost Manual][vcm] 3.4(1), p. 26; [NPRR1172][i1172]; [Section 39][s39] 39.7.1.1.1.3, PDF pp. 11-13; [Appendix A][appa] PDF pp. 102, 206 | Corrected | Second session. Both table rows filled in, with the CAISO bid caps. IHR, FPRC, OM and the WAFP condition follow that audit's term table and replace my own reading |
| Heat rates 2025 | [EIA Table 8.2][epa82] | Confirmed | |
| New England 2024-2025 prices, gas, 7.58 with carbon, RGGI 22.38 | [ISO-NE AMR 2025][amr] Table 4-2, p. 106 | Confirmed | Carbon 1.31 derived again from the spread columns |
| Heat content 0.13735, 116.65 lb/MMBtu | [EIA CO2 coefficients][eiaco2] | Confirmed | |
| Spot table 1.34, 2.68, 46.99 | [EIA daily prices][eiaprices], read on 2026-11-01 | Confirmed | No archive. Date of 2.68 confirmed in the [daily series][hhd] |
| "No real January oil price"; step 9 used an October price | [EIA heating oil series][nyho] | Corrected | 2.221 USD/gallon on 2026-01-27. Step 9, its table and three notes recomputed |
| Fern: 362, 290, 805 million, gas above oil, above 100 on 01-27 | [IMM Fern slides][imm-fern] pp. 3, 5, 9 | Confirmed | |
| Western Hub 1,014.40, delivery 2026-01-27; Henry Hub 17.19 | [EIA ICE file 2026][eiaice]; [daily series][hhd] | Confirmed | |
| Oil first in New England "in some hours of January 24-26" | [EIA, 2026-01-29][eia67104] | Corrected | Midday January 24 to early January 26 |
| PJM field names | [gridstatus client code][gs] | Confirmed | Secondary source, labelled |
| Marginal fuel files | [Monitoring Analytics][mfuel]; [MISO reports][misorep]; [NYISO SOM 2025][nysom] Figures A-3, A-5 | Confirmed | SPP and ISO-NE names: live test recorded 2026-11-01, dated in the text |
| All steps, both LPs and 5 quiz answers | Python re-run | Confirmed | |

[amr]: https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf
[appa]: https://www.caiso.com/documents/appendix-a-master-definition-supplement-as-of-may-29-2026.pdf
[bpm002]: https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip
[bpm009]: https://cdn.misoenergy.org/BPM-009%20Market%20Monitoring%20and%20Mitigation49600.zip
[bpmmi]: https://bpmcm.caiso.com/BPM%20Document%20Library/Market%20Instruments/BPM_for_Market%20Instruments_V96_Clean.doc
[cfr154501]: https://www.law.cornell.edu/cfr/text/18/154.501
[cfr28412]: https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/pdf/CFR-2025-title18-vol1-sec284-12.pdf
[cfr28413]: https://www.law.cornell.edu/cfr/text/18/284.13
[cfr284503]: https://www.law.cornell.edu/cfr/text/18/284.503
[cfr2847]: https://www.law.cornell.edu/cfr/text/18/284.7
[cfr2848]: https://www.law.cornell.edu/cfr/text/18/284.8
[cftc5359]: https://www.cftc.gov/PressRoom/PressReleases/5359-07
[cftc9316]: https://www.cftc.gov/PressRoom/PressReleases/9316-26
[cig]: https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=CIG&fname=CIG_EntireTariff.pdf
[cig587]: https://pipeline2.kindermorgan.com/Documents/CIG/RP26-1158-000_Order_No._587-AB_Compliance_Filing-20260831161755.pdf
[cot]: https://publicreporting.cftc.gov/resource/kh3c-gbw2.json
[cotfut]: https://publicreporting.cftc.gov/resource/72hh-3qpy.json
[cvhist]: https://ir.eia.gov/ngs/cvhistory.xls
[doegd]: https://www.energy.gov/sites/default/files/2024-12/18-Exh.%20O%20-%20Platts%20Gas%20Daily.pdf
[eia-fut]: https://www.eia.gov/dnav/ng/TblDefs/ng_pri_fut_tbldef2.asp
[eia-futp]: https://www.eia.gov/dnav/ng/ng_pri_fut_s1_d.htm
[eia62605]: https://www.eia.gov/todayinenergy/detail.php?id=62605
[eia63044]: https://www.eia.gov/todayinenergy/detail.php?id=63044
[eia67046]: https://www.eia.gov/todayinenergy/detail.php?id=67046
[eia67104]: https://www.eia.gov/todayinenergy/detail.php?id=67104
[eia67124]: https://www.eia.gov/todayinenergy/detail.php?id=67124
[eia67604]: https://www.eia.gov/todayinenergy/detail.php?id=67604
[eia67745]: https://www.eia.gov/todayinenergy/detail.php?id=67745
[eiabasics]: https://www.eia.gov/naturalgas/storage/basics/
[eiaco2]: https://www.eia.gov/environment/emissions/co2_vol_mass.php
[eiaice]: https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx
[eiaprices]: https://www.eia.gov/todayinenergy/prices.php
[epa82]: https://www.eia.gov/electricity/annual/html/epa_08_02.html
[epng]: https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=EPNG&fname=EPNG_EntireTariff.pdf
[fr73]: https://www.govinfo.gov/link/fr/73/1014?link-type=pdf
[fr87]: https://www.govinfo.gov/link/fr/87/25237?link-type=pdf
[fr90]: https://www.govinfo.gov/content/pkg/FR-2025-11-25/pdf/2025-20897.pdf
[frcash]: https://www.federalregister.gov/documents/2026/12/04/2026-24645/combined-notice-of-filings
[gs]: https://github.com/gridstatus/gridstatus/blob/main/gridstatus/pjm.py
[hen2010]: https://www.cftc.gov/sites/default/files/idc/groups/public/@lrfederalregister/documents/file/2010-10313a.pdf
[hhd]: https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm
[hhm]: https://www.eia.gov/dnav/ng/hist_xls/RNGWHHDm.xls
[ice-als]: https://www.ice.com/api/productguide/spec/6590217/pdf
[ice-h]: https://www.ice.com/api/productguide/spec/6590258/pdf
[ice-phh]: https://www.ice.com/api/productguide/spec/6590264/pdf
[ice-tmt]: https://www.ice.com/api/productguide/spec/6590161/pdf
[ice-wah]: https://www.ice.com/api/productguide/spec/6590171/pdf
[ice-wai]: https://www.ice.com/api/productguide/spec/6590216/pdf
[ice-xt8]: https://www.ice.com/api/productguide/spec/34598278/pdf
[ice-xu0]: https://www.ice.com/api/productguide/spec/34598275/pdf
[imm-fern]: https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf
[imm7]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf
[isone-da]: https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20260915.csv
[kirk]: https://arxiv.org/pdf/2109.05431
[lw]: https://optimization-online.org/wp-content/uploads/2017/02/5863.pdf
[m11]: https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf
[m15]: https://www.pjm.com/-/media/DotCom/documents/manuals/m15.pdf
[mfuel]: https://www.monitoringanalytics.com/data/marginal_fuel.shtml
[misorep]: https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/
[mng]: https://cftc.gov/stellent/groups/public/@rulesandproducts/documents/ifdocs/rul020912nymex003.pdf
[mprime]: https://fred.stlouisfed.org/graph/fredgraph.csv?id=MPRIME&cosd=2025-01-01
[mr1]: https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf
[mr1a]: https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_a.pdf
[mst]: https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf
[i1172]: https://www.ercot.com/mktrules/issues/NPRR1172
[ngi-epng]: https://naturalgasintel.com/news/epng-outages-jolt-san-juan-gas-prices-keep-waha-basis-risk-elevated/
[ngi-win]: https://naturalgasintel.com/news/winter-on-the-ropes-natural-gas-bulls-feel-the-punch/
[ngshist]: https://ir.eia.gov/ngs/ngshistory.xls
[ngsmeth]: https://ir.eia.gov/ngs/methodology.html
[ngsnotes]: https://ir.eia.gov/ngs/notes.html
[ngsrev]: https://ir.eia.gov/ngs/revisions.html
[ngsstats]: https://ir.eia.gov/ngs/ngsstats.xls
[ngwu]: https://www.eia.gov/naturalgas/weekly/
[np2]: https://www.ercot.com/files/docs/2024/06/28/02-120126_Nodal.docx
[np4]: https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx
[nyho]: https://www.eia.gov/dnav/pet/hist/EER_EPD2F_PF4_Y35NY_DPGD.htm
[nymex16]: https://www.cftc.gov/sites/default/files/filings/ptc/16/07/ptc071216nymexdcm001.pdf
[nysom]: https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf
[o587aa]: https://www.govinfo.gov/content/pkg/FR-2024-12-09/pdf/2024-28090.pdf
[o587ab]: https://www.govinfo.gov/content/pkg/FR-2026-05-28/pdf/2026-10600.pdf
[o637]: https://www.govinfo.gov/link/fr/65/10156?link-type=pdf
[o809]: https://www.govinfo.gov/content/pkg/FR-2015-04-24/pdf/2015-09275.pdf
[o831]: https://www.govinfo.gov/content/pkg/FR-2016-12-05/pdf/2016-28320.pdf
[oa]: https://www.pjm.com/directory/merged-tariffs/oa.pdf
[platts]: https://www.cftc.gov/sites/default/files/idc/groups/public/@lrfederalregister/documents/frcomment/09-013c003.pdf
[plattsguide]: https://www.cftc.gov/sites/default/files/idc/groups/public/@otherif/documents/ifdocs/swapsubmissioncmegas11-6-13.pdf
[rm2512]: https://www.federalregister.gov/documents/2026/05/27/2026-10498/revisions-to-the-blanket-certificate-program
[rm2512ea]: https://www.federalregister.gov/d/2026-26209
[s39]: https://www.caiso.com/documents/section-39-market-power-mitigation-procedures-as-of-may-1-2026.pdf
[sng]: https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=SNG&fname=SNG_EntireTariff.pdf
[spp121]: https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip
[sppsom]: https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf
[steo]: https://www.eia.gov/outlooks/steo/archives/oct26.pdf
[tac25509]: https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509
[tgp]: https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf
[vcm]: https://www.ercot.com/files/docs/2026/11/18/ERCOT-Verifiable-Cost-Manual-120126.docx
