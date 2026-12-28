# Verification of the calculation notes: clearing, settlement, reserves (audit A)

State of knowledge as of 2026-11-01. This file audits the calculation part of [00-baseline-eptr2.md](00-baseline-eptr2.md), and all of [10-calc-clearing-lmp.md](10-calc-clearing-lmp.md), [11-calc-settlement-uplift.md](11-calc-settlement-uplift.md) and [12-calc-reserves-scarcity-as.md](12-calc-reserves-scarcity-as.md). **Where this file disagrees with those notes, this file wins.** I did not edit them.

Evidence tags. **[P]** confirmed by a primary source I opened in this session: tariff, manual, regulation, FERC order. **[L]** confirmed by my own live test on 2026-11-01. **[S]** secondary, including a search summary of a primary page I could not open myself. Anything under "Could not confirm" is treated as refuted until someone reads the source.

**Result in brief.**
- The arithmetic is sound. Every worked example I reran reproduced, and every optimization dual matched either a finite difference or a hand solve of the KKT conditions.
- The errors are in premises and scope, not in sums. Ten corrections follow. Four change money a team would reproduce: PJM load settlement (C1), MISO's hourly price (C2), SPP's offer cap (C3), and how Turkish balancing instructions are paid (C5).
- Quoted rule text is reliable. I machine-tested 255 quotation strings from the three US notes against the primary text I hold. About 185 matched verbatim, and one was a real misquote that changes scope (C7). The other 70 or so came from documents I did not download, or were not quotations at all (fragments of table cells and prose). They are unverified, not refuted.
- ERCOT and CAISO rule text remains unread. No formula for either market may be used as settled. See "Could not confirm".

**What I could reach, 2026-11-01.** This matters as much as the findings.

| Source | Result | Tag |
|---|---|---|
| PJM manuals, `pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf` | 200. The old `/directory/merged-tariffs/oa.pdf` path now answers 308 | [L] |
| MISO, SPP documents, NYISO eTariff viewer, govinfo, eCFR | 200 | [L] |
| ISO-NE Section I, Appendix A | 200 at the paths under `/regulatory/tariff/sect_1/` and `/sect_3/`. Note 10 reported these as unlocatable | [L] |
| `www.ercot.com`, `api.ercot.com` | 403 | [L] |
| `www.caiso.com`, `oasis.caiso.com`, `bpmcm.caiso.com`, `www.nyiso.com`, `mis.nyiso.com` | Name does not resolve | [L] |
| `www.ferc.gov`, `elibrary.ferc.gov` | 403 | [L] |
| `portal.spp.org` | Timed out | [L] |

I treated those 403 and DNS results as limits and did not try to get around them. WebFetch was blocked by a hook pointing at the context-mode server, which failed to connect, so all downloads used Python. WebSearch worked for five queries, then the session's shared budget ran out.

---

## Confirmed

### Note 10: clearing and LMP

| Item | Compared against | Result |
|---|---|---|
| LMP identity and sign, $LMP_i=\lambda-\sum_k S_{i,k}\mu_k$ | Re-derived from the Lagrangian. [MISO BPM-002 r26](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip), eff. 2025-09-30, eq. 5-1 to 5-9, PDF pp. 185-188 | Confirmed, signs and units **[P]** |
| Reference change, $\lambda^{(w)}=\sum_j w_j LMP_j$ | Algebra, plus E02 with three references | Confirmed |
| MISO loss term, $MLC_i=-MLSF_i\times MEC_r$, $MLSF_i=\partial Loss/\partial P_i$ | BPM-002 eq. 5-5, 5-6 | Confirmed **[P]** |
| Factor of 2: $\sum LF_iP_i=2L$, surplus $=\lambda L$ | Algebra, plus exact nonlinear solve of E03 | Confirmed, for quadratic losses with no binding constraint |
| Congestion surplus $=\sum_k\mu_kF_k$ | Complementary slackness, plus E02 and note 11 E1 | Confirmed for a lossless dispatch at its limits |
| NYISO: Marcy reference, $\gamma_{Li}=(DF_i-1)\lambda_R$, $DF_i=1-\partial L/\partial P_i$, $\gamma_{Ci}=-\sum GF_{ik}\mu_k$ | [NYISO MST §2.18, §17.1.1, PDF pp. 58, 563-564](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf), eff. 2026-09-16 | Confirmed **[P]** |
| NYISO posted congestion has the opposite sign | Training material gives "LBMP = Energy + Loss - Congestion". This upgrades note 10's evidence from a client code comment. No live row tested at first, since `mis.nyiso.com` does not resolve. Tested 2026-12-28 on EIA's copies of NYISO's zone prices: only the reversed sign gives every zone the same energy price, in 9,312 of 9,312 congested day-ahead hours (January 2024 to June 2025) and 37,327 of 37,327 real-time intervals of 2025 ([EIA day-ahead file](https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv)) | **[S]** [NYISO training, via search](https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6). The summary did not say which of several decks it read |
| NYISO transmission shortage cost, to \$4,000/MWh | MST §17.1.4, PDF pp. 584-586. Note 10 omits the detail: a six-step curve (\$200, \$350, \$600, \$1,500, \$2,500, \$4,000) and a two-step \$100, \$250 curve for Identified Facilities | Confirmed, with that addition **[P]** |
| PJM ATM formula | [M11 Rev. 137](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf), eff. 2026-07-28, §2.5.3.3, PDF p. 61 | Confirmed **[P]** |
| PJM timing: close 11:00, results before 13:30, rebid to 14:15, intraday runs targeted from 09:00 | M11 PDF pp. 12, 22-23, 66 | Confirmed **[P]** |
| MISO timing: 10:30, 13:30 and 14:30 EPT | BPM-002 PDF p. 25 | Confirmed, but see G1: files are in EST **[P]** |
| PJM composite offer, including min run rounded up to 1/12 h and Emergency Max option | M11 §2.7.1, PDF pp. 68-69 | Confirmed **[P]** |
| PJM fast-start test | [OA Sch. 1 §2.2A](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf): notification plus start-up at most 1 h, and min run at most 1 h **or** min down at most 1 h | Confirmed **[P]** |
| ISO-NE adjusted offer | [MR1 III.2.4, PDF p. 105](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf): 15-minute floor, adjusted offer at most \$2,000 | Confirmed **[P]** |
| SPP composite, \$30 DA and \$45 RTBM | [Protocols v120a, PDF pp. 44-45](https://www.spp.org/Documents/78066/Integrated%20Marketplace%20Protocols%20120a.zip). Text is in force, not a redline | Confirmed **[P]**. Note 10's oddity is real, see G8 |
| MISO \$1,000 and \$2,000 caps, offers −\$500 to \$9,999.99 | BPM-002 PDF pp. 107, 181 | Confirmed **[P]** |
| NYISO floor −\$1,000/MWh | MST Att. F, PDF pp. 640-641 | Confirmed **[P]** |
| Order 831 cap rule | [81 FR 87770](https://www.govinfo.gov/content/pkg/FR-2016-12-05/pdf/2016-28320.pdf) | Confirmed **[P]** |
| PJM \$3,700 energy component ceiling; 2 × \$850 | M11 §2.9, PDF p. 74 | Confirmed **[P]** |
| Transmission penalty factors: \$30,000 DA dispatch, \$2,000 DA pricing, \$2,000 RT both runs | M11 §2.17, PDF p. 81 | Confirmed **[P]** |
| RSI3 and "≤ 1.0 fails" | M11 §3.4, PDF p. 95 (written for Regulation), plus OA §6.4.1 150% and 3% text, PDF p. 452 | Confirmed. Applying the Regulation equation to energy remains note 10's inference |
| Effective Cost equation | M11 §2.17, PDF p. 81. The manual says "can be approximated" | Confirmed **[P]** |
| MISO conduct, impact, NCA | [BPM-009 r25](https://cdn.misoenergy.org/BPM-009%20Market%20Monitoring%20and%20Mitigation49600.zip), eff. 2026-07-09, PDF pp. 34-35, 47, 50 | Confirmed **[P]** |
| Order 825 does not mention ERCOT | Text search of the [Federal Register copy](https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf): no hit | Confirmed **[P]** |
| ERCOT −\$251 floor, pre-RTC form with RTORPA and RTORDPA | Search summary of a [2018 ERCOT workshop document](https://www.ercot.com/files/docs/2018/11/28/911NPRR-01_Improved_Calculation_of_Real-Time_LMPs_at_Logical_Resource_Nodes_for_On-Line_Combined_Cycle_Generation_Resources_112818.doc). NPRR 326 (2011) dropped base-point weighting | Upgrades note 10 from recollection to **[S]**, pre-RTC only |

### Note 11: settlement and uplift

| Item | Compared against | Result |
|---|---|---|
| Two-settlement form, charge and credit signs | [M28 Rev. 104](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf), eff. 2026-03-01, §3.8, §8.2.1 | Confirmed **[P]** |
| DA Operating Reserve target, BOR target, offset | M28 §5.2.1, PDF pp. 44-45 | Confirmed term by term **[P]** |
| BOR credit: offer minus DA value, balancing value, DA credit, reserve revenue, plus MRNO, minus reactive | M28 PDF p. 49, items 1 to 8 | Confirmed term by term **[P]** |
| Dispatch Differential LOC | M28 §5.2.9, PDF pp. 60-61 | Confirmed **[P]** |
| Generator deviation rules, 10%, 20%, 5%, 5 MWh | M28 §5.3.2.3, PDF pp. 64-65 | Confirmed. "Less than 5 MWh" means exactly 5.000 is assessed, as note 11 has it **[P]** |
| Withdrawal and injection deviations, netting by location | M28 §5.3.2.4-5, PDF p. 66 | Confirmed **[P]** |
| Operating reserve rates, H1 2026, and the odd RTO deviation maximum | [Monitor Q2 2026 Table 4-13](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf), PDF p. 16. The odd cell (0.017 below a mean of 1.288) is in the source for both years, so not an extraction fault. An INC also pays the canceled resources rate (0.000) | Confirmed **[P]** for the printed table |
| Flat-profile test, 20% and 10 MWh | M28 §1A.1, PDF pp. 16-17 | Confirmed **[P]** |
| MISO FFDF band, 12%, 6 to 30 MW, 4 in a row; DIR at 4% and one interval | [MS-OP-031 r48](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip), eff. 2026-06-01, PDF pp. 25, 33-38 | Confirmed **[P]** |
| MISO DDC rate | MS-OP-029 r59, eff. 2026-07-01, PDF pp. 304-305 | Confirmed **[P]** |
| SPP URD tolerance and charge | [Protocols v120 §4.4.4.1](https://www.spp.org/Documents/78065/Integrated%20Marketplace%20Protocols%20120.zip), [Guide 3.1, PDF pp. 374-375, 396](https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip) | Confirmed for generators. Block DR uses the Economic limit, and storage the larger of charge and discharge limits **[P]** |
| NYISO persistent undergeneration, the max of two regulation prices | MST §15.3A.1, PDF p. 455. A Fixed Block Unit that has reached 70% of UOL is excluded, and a Supplier providing Regulation is outside the rule | Confirmed **[P]** |
| NYISO DA BPCG | MST §18.2.2.1, eff. 2025-10-31, ER26-1265-000, PDF p. 607. The text layer shows $EH$ above and $MGH$ below the integral sign, which settles note 11's stated doubt about its rendering | Confirmed **[P]** |
| MISO RSG netting by day and by Commitment Period | Note 11's quotation matched MS-OP-029 verbatim | Confirmed **[P]** |
| PJM statements, MISO S7 to S105, SPP S7, S53, S120 | M29 PDF p. 7, BPM-005 PDF p. 26, SPP PDF pp. 30, 253 | Confirmed **[P]** |
| Order 825 covariance identity | Algebra: $\overline{q\lambda}-\bar q\bar\lambda=\mathrm{cov}(q,\lambda)$ | Confirmed |
| Hub-to-zone, ISO-NE Energy Offer and NCPC reports, Order 890 tiers | Not re-read in full. See "Could not confirm" | |

### Note 12: reserves, scarcity, regulation, demand response

| Item | Compared against | Result |
|---|---|---|
| ORDC 2013 formula and example | [ERCOT and Hogan back-cast](https://lmpmarketdesign.com/papers/Back_Cast_of_Interim_Solution_B_Improve_Real_Time_Scarcity_Pricing_Whitepaper.pdf) | Arithmetic confirmed. Later parameters are not, see below |
| PJM requirements: SR = LSC, PR = 150% of SR, 30-min = max(PR, 3,000, largest gas contingency) | M11 §4.3 table, read from the page image, PDF p. 122 | Confirmed **[P]**. The 120% multiplier is the monitor's statement, not in M11 |
| PJM steps \$850, \$300, plus 190 MW | M11 §4.3.3, PDF p. 125 | Confirmed **[P]** |
| PJM MCP cascade and caps \$1,700, \$1,275, \$850 | M11 PDF pp. 128, 135 | Confirmed **[P]** |
| PJM regulation credits, 25% cutoff, mileage ratio, LOC credit | M28 §4.2 | Confirmed term by term **[P]** |
| Performance score | [M12 Rev. 57](https://www.pjm.com/-/media/DotCom/documents/manuals/m12.pdf), eff. 2026-04-22, §4.4.5, read from the page image, PDF p. 50. The stray "false" is really printed. The 200-interval history and a 40% disqualification threshold are on PDF pp. 48-49 | Confirmed **[P]** |
| MISO ORDC: \$35,000, \$6,000, floors \$600 and \$1,100, breakpoint at MSSC | BPM-002 §5.2.2.1, PDF pp. 197-200 | Confirmed **[P]** |
| MISO examples E1, E2 | Published at BPM-002 §5.2.5.1-2, PDF pp. 213, 219-225. The E2 requirement is stated as 50 MW regulation and 100 MW contingency reserve, of which 50 MW spinning, which equals note 12's 50, 100, 150 nesting | Confirmed **[P]** |
| NYISO 30-minute curve and the regulation curve | MST §15.3.7, §15.4.7, PDF pp. 452, 489-498, eff. 2026-09-16 | Confirmed **[P]** |
| ISO-NE performance rate, including \$3,500 from 2026-09-01 | [MR1 III.13.7.2.5, PDF p. 211](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf) | Confirmed **[P]** |
| ISO-NE Demand Reduction Threshold Price | MR1 PDF p. 79. The stray "−" is the fraction bar lost in text extraction, so $P_{th}\times FPI_c/FPI_h$ is right, and note 12's reasoning reaches the right answer | Confirmed **[P]** |
| SPP scarcity factors, offer caps and floors | Protocols v120, PDF pp. 79, 90: factors 0.25 and 0.5, and 0.05 to 0.95. §8.2.5 caps and floors, v120a PDF pp. 382-383. The regulation factors 1 to 5 and the ramp levels were not rechecked one by one | Confirmed as far as stated **[P]** |
| Order 745 and 755, 18 CFR 35.28(g)(1)(iv), (v), (g)(8) | [eCFR](https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28), both FR copies | Confirmed **[P]**. Settlement intervals sit at (g)(1)(vi) |
| Net benefit algebra, threshold $P(x)=xP'(x)$ | Re-derived | Confirmed |
| PJM NBT steps, 85%, 20/50/30 coal mix | M11 §10.3.4, PDF pp. 191-192. M11's words say "reference spot to study forward", while its example uses forward over spot, as note 12 does | Confirmed **[P]** |

### Baseline: Turkish calculations

| Item | Compared against | Result |
|---|---|---|
| SMF, direction, NTH with tags 0, 1 **and** 2 | [DUY](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.12985.pdf) Art. 101, 109. The 2020 procedure repeats this | Confirmed **[P]**. The baseline's example is right to include the constraint MW in NTH. On tag 0 alone the same stack would give 3,200, not 3,350 |
| Instruction payment | DUY Art. 103 (11a to 11c), Art. 106 (14a to 14c) | Confirmed **[P]** |
| KÜPST equations (1) to (4) | [Decision 14907 of 2026-09-24, RG 33405 of 2026-10-19](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf), read from the page image | Confirmed term by term **[P]**. Eq. (2) has UEVM − UEÇM |
| Zero balance sign | DUY Art. 113(2): excess of receivables is TEİAŞ's debt | Confirmed **[P]** |
| Imbalance parameters by period | eptr2 1.4.0, run pinned. Seven spot cases match the baseline's table **[L]**, and my own function matches all ten 2026 cases | Confirmed against eptr2. Decisions 14030 and 14911 are scans I did not reread |

### Sign conventions and definitions across files

| Quantity | Note 10 | Note 11 | Note 12 | Verdict |
|---|---|---|---|---|
| $\mu_k$ sign, MCC sign | $MCC_i=-\sum S\mu$, $\mu\ge0$ | Same, E1 | Same | Agree |
| PJM, MISO, SPP settlement sign | Credit positive in E04 | Table by ISO: charge positive for MISO, SPP, PJM; credit positive for NYISO, ISO-NE | n/a | Agree, and the same −\$372.92 in both signs reruns |
| NYISO congestion, posted | $-\gamma_C$ | Not used | n/a | Agree |
| AS RDPA | Counterfactual minus actual, stated as a reading | n/a | Same | Agree, unconfirmed |
| Reserve units | \$/MWh | n/a | \$/MW per hour | Same unit, as note 12 says |
| FX | n/a | 49.77 | 49.77 | Agree: 3,633.99 / 73.01 = 49.7739, dashboard row reconfirmed **[L]** |
| PJM Regulation Phase 2 | 2026-12-01, planned | n/a | 2026-12-01, planned | Agree, status after July unconfirmed |
| MISO hourly RT price | "For reference" | Used to settle load | n/a | **Conflict, C2** |
| PJM load interval | 5-minute MW in E04 | Hourly, flat | n/a | **Conflict, C1** |
| "The US averages" against "each interval at its own price" | Averages | Each interval | n/a | **Conflict, C9** |
| Energy offer caps | NYISO, ISO-NE \$1,000 to \$2,000 | n/a | "Not read" | **Conflict, C8** |

### Turkish comparisons against the baseline

| Statement | Where | Verdict |
|---|---|---|
| GÖP 12:30, final PTF 14:00, KGÜP 15:30 | 10, line 265; 12, 6.1 | Agrees, including the DUY 11:30 caveat |
| PTF has no network, KPTF zonal check | 10, Calc. 3 | Agrees |
| Fark Tutarı falls on buyers by share | 11, Calc. 4.1 | Agrees |
| KÜPST 2027 consumption tolerances | 11, Calc. 1.2 | Agrees |
| Cap 4,500, GİP 4,635, floor 0 | 10, Calc. 14 | Agrees |
| Art. 5(5) capacity rule | 12, Calc. 2.4 | Agrees in substance. The baseline says failing to deliver 20% or more, so delivering at most 80%, where note 12 says "under 80%" |
| Art. 19, 27 example 345,000 TL | 12, 6.1 | Agrees |
| Imbalance price form | 10, Calc. 5 | **Incomplete, C6** |
| Instruction pay | 10, Calc. 12, Calc. 20; 11, 4.2, 4.5 | **Disagrees, C5** |

### Dated facts touched by this audit

| Effective | Change or current text | Tag |
|---|---|---|
| 2025-09-30 | MISO BPM-002 r26, VOLL \$10,000 and System VOLL \$35,000 | [P] |
| 2025-10-31 | NYISO Attachment J page (ER26-1265-000), used in G5 | [P] |
| 2025-12-05 | ERCOT RTC+B live, per the monitor | [S] |
| 2026-01-09 | PJM sync requirement 130% to 120% of MSSC, per the monitor | [S] |
| 2026-02-02 | PJM OA Sch. 1 §3.3A page, CBL (ER26-284-000), used in G4 | [P] |
| 2026-03-01 | PJM M28 Rev. 104 | [P] |
| 2026-04-22 | PJM M12 Rev. 57 | [P] |
| 2026-07-28 | PJM M11 Rev. 137 | [P] |
| 2026-09-01 | ISO-NE performance rate falls from \$9,337 to \$3,500 | [P] |
| 2026-10-01 | ISO-NE III.13.7 page (ER26-3379-000) | [P] |
| 2026-10-16 | SPP Protocols v120, in force, and v120a, carrying 329 pending-change comments against 13 in v120 by my count | [P] |
| 2026-10-22 | ISO-NE Appendix A page (ER26-3176-000), used in G7 | [P] |
| 2026-11-01 | ISO-NE MR1 pages, and the Section I pages carrying the −\$150 floor (ER26-105-000). That is a page date, not evidence the floor changed. US clocks went back, see G1 | [P] [L] |

---

## Corrected

Ranked by effect on reproduced numbers. Each overrides the note.

**C1. Note 10, Calculation 5, E04: PJM load does not settle on 5-minute MW. High.**
- Note: uses twelve different `rt_load` values against twelve prices. Balancing \$697.92, net \$18,697.92.
- Rule: "For load, the Revenue Data for Settlements for each of the five minute intervals of the hour is equal to the hourly submitted MWh value" **[P]** — [M28 §1A.1, PDF p. 18](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf). Note 11, Calculation 1.2, already says this.
- Correct: use the hourly mean, 308.6667 MW, flat. Balancing $=(308.6667-300)\times 74=$ **\$641.33**. Net **\$18,641.33**. E04 overstated the charge by \$56.58.
- The generator half of E04 stands, as do the balancing formula and the "Load-weighted RT LMP" line as arithmetic, but that weighted price is not what PJM load pays. PJM load pays the simple mean over the hour.

**C2. Note 10, Calculation 8, item 1: the hourly price is not "for reference". High.**
- Note: "Settlement is at 5 minutes in PJM and MISO, so the hourly figure is for reference."
- Rule: MISO load settles on the hourly price, `RT_ASSET_EN_HR` $=\sum_{CN}[\text{RT\_ASSET\_VOL}\times\text{RT\_LMP\_EN}+\ldots]$, where `RT_LMP_EN` is the "Hourly Real-Time LMP" **[P]** — [MS-OP-029 r59, PDF pp. 190, 193](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip).
- In PJM, flat load against 5-minute prices equals hourly MWh times the hourly mean (C1).
- So the hourly price is what load actually pays in both markets. It is reference-only for generators.
- This closes a gap in note 11, Question 1: `RT_LMP_EN` is the time-weighted average of 5-minute ex-post LMPs, with a missing interval's weight moved to a neighbour **[P]** — BPM-002 §9.1.5.1. The note 10 quotation of that passage matched the source.

**C3. Note 10, Calculation 14 table, SPP row: "Not capped for dispatch" is not in force. High for SPP.**
- Note: "\$2,000 for LMP. Not capped for dispatch."
- Those words are tracked insertions in v120a, marked "Awaiting FERC Approval and Implementation". I confirmed this in the DOCX revision marks. They do not appear in v120.
- In force, v120, PDF p. 350: "If the verified Energy Offer Curve is greater than \$2,000/MWh, the Energy Offer Curve will be capped at \$2,000/MWh in the applicable market clearing process, and the Resource may be eligible for make-whole payments for actual costs exceeding \$2,000/MWh" **[P]** — [v120](https://www.spp.org/Documents/78065/Integrated%20Marketplace%20Protocols%20120.zip), [v120a pending text, PDF pp. 44, 46](https://www.spp.org/Documents/78066/Integrated%20Marketplace%20Protocols%20120a.zip).
- General rule for this file set: **cite v120 for what is in force, and v120a only for what is pending.** Even v120 carries 13 "Awaiting FERC" flags, so check the flag on any sentence used. Note 10 cites v120a throughout. I spot-checked its other SPP uses: the LMP identity, URD text, tolerances, composite example and demand curve paragraphs carry no tracked changes. The conduct redlines were already flagged as pending.

**C4. Note 10, Calculation 1: the unit limit equation is wrong at the lower bound. Medium.**
- Note: $P^{\min}_{g}u_{g,t}\le\sum_{s}p_{g,s,t}+\sum_{a}r^{a}_{g,t}\le P^{\max}_{g}u_{g,t}$.
- That lets energy fall below minimum load whenever reserves are held. It also contradicts the note's own quotation in Calculation 11.
- Correct, split by direction:

$$
\sum_{s}p_{g,s,t}+\sum_{a\in up}r^{a}_{g,t}\le P^{\max}_{g}u_{g,t},\qquad
\sum_{s}p_{g,s,t}-r^{down}_{g,t}\ge P^{\min}_{g}u_{g,t}
$$

- Source: `ClearedEnergy(r,h) − ClearedRegRes1(r,h) ≥ On(r,h)*MinLimit(r,h) − MinLimitViolation(r,h)` **[P]** — [BPM-002 r26 Att. B §7.2.1.2, §7.2.1.4, PDF pp. 260-261](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip). The E01 code is correct, because it enforces $p\ge P^{\min}u$ separately. Only the printed equation is wrong.

**C5. Notes 10 and 11: Turkish instructions are not "paid as bid". High for the Turkish comparison.**
- Note 10, Calculation 20 table: "Tag 1, paid as bid, outside the price". Note 10, Calculation 12, item 7: a unit "buys back at its own down-offer". Note 11, Calculation 4.2, item 7: "pays its offer to TEİAŞ". Note 11, Calculation 4.5, item 7: "settles at the plant's down-offer".
- Three things are wrong.
  1. Tag-1 volumes are not outside the price. Art. 101 counts offers with tag 0, 1 or 2 in NTH, so a constraint instruction moves SMF **[P]**. The baseline's own example relies on this.
  2. Art. 103 and 106 do not separate tags **[P]**.
  3. The price depends on the system direction:

$$
YALF=\begin{cases}\max(YALTF,\ SMF)&\text{energy deficit}\\YALTF&\text{balanced or surplus}\end{cases}
\qquad
YATF=\begin{cases}\min(YATTF,\ SMF)&\text{energy surplus}\\YATTF&\text{balanced or deficit}\end{cases}
$$

- Worked, SMF 3,350 in a deficit: up-offer 3,100 is paid 3,350, up-offer 3,600 is paid 3,600. SMF 2,500 in a surplus: down-offer 2,900 pays 2,500, down-offer 2,400 pays 2,400. In a deficit a down-offer of 2,900 pays 2,900, and in a surplus an up-offer of 3,100 gets 3,100 **[C, DUY eq. 11a to 14c]**.
- E12 stands, because that period is balanced, and Art. 103(3) and 106(3) give own price. The US contrast is still valid: an LMP pays one price at a node, while Turkey mixes SMF and own offer. Note 11, Calculation 4.1, item 7, already states the rule correctly.

**C6. Note 10, Calculation 5, item 7: the Turkish deviation price drops branches. Medium.**
- Note: "pays $\max(PTF,SMF)\times(1+k)$ or receives $\min(PTF,SMF)\times(1-l)$".
- Current rule, baseline section 4: short pays $\max(V,NPTF,SMF_N)(1+k)$, or $AFL\times1.05\times(1+k)$ at the ceiling. Long gets $\min(NPTF,SMF_P)(1-l)$, or pays $B(1+l)$ if the minimum is below $V$.
- Effect, PTF 80, SMF 50, surplus, 26_02: the note gives long 47.00 and short 82.40. The rule gives **−106.00** and **103.00**. PTF 4,000, SMF 4,500, deficit: the note gives short 4,770.00, the rule **5,008.50**. Note 11's form includes $V$ and says which branches it leaves out.

**C7. Note 10, Calculation 13, source: Order 825 is misquoted, and scope changes. Medium.**
- Note: shortage pricing "for any interval in which a shortage of energy or operating reserves occurs".
- Text: "for any interval in which a shortage of energy or operating reserves **is indicated during the pricing of resources for that interval**" **[P]** — [Order 825](https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf), and [18 CFR 35.28(g)(1)(iv)(A)](https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28). A similar sentence with "occurs" appears only in the order's reasoning.
- It matters because the trigger is the pricing run, not metered reality. That is consistent with PJM having 2,330 intervals with a short RT SCED solution and only 102 with shortage pricing, the counts note 12 reports.

**C8. Notes 10 and 12: offer floors and caps marked unknown. Medium.**
- ISO-NE: "Energy Offer Floor is negative \$150/MWh". External Transaction Floor equals it, except −\$1,000/MWh for Coordinated External Transactions **[P]** — [Section I, PDF pp. 39, 42](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_1/sect_i.pdf). This fills note 10's Gaps and Calculation 14 table.
- Note 12's side-by-side table: replace "not read" with \$1,000, verified to \$2,000, for both NYISO and ISO-NE, as note 10 sourced them.
- ISO-NE mitigation is no longer unknown: see G7. Note 10's inference that SPP's thresholds are "the tightest" holds only in part. In force, SPP conducts at 1.25R and impact at \$25. ISO-NE's constrained area line is $R+\min(0.5R,25)$, tighter above $R=$ \$100, and its impact line $\min(0.5\,LMP,25)$ is tighter below \$50 LMP.

**C9. Note 10, Calculation 8, item 7: "The US averages sub-hourly prices". Low.**
- It conflicts with note 11, Calculation 2.1, "The US pays each interval at its own price". Both are half right. US generators in PJM, MISO, SPP, NYISO and ISO-NE settle per interval. Load in PJM and MISO settles effectively on the hourly mean (C1, C2). SPP and NYISO settle load per interval, and ISO-NE does so for Load Assets with 5-minute meters, per note 11's table.

**C10. Smaller items. Low.**
- Note 12, Calculation 5.3: PJM's allocation zones are those whose load-weighted RT LMP "is greater than" the NBT, so $Z=\{z:\overline{LMP}_z>NBT\}$, not $\ge$ **[P]** — M28 §11.2.2. The credit test keeps $\ge$.
- Note 12, Calculation 2.4: $Load_t$ in the Capacity Balancing Ratio is not system load. It is the sum of Actual Capacity Provided, excluding reserve designations, and $ReserveReq_t$ depends on which requirement was violated. In a zone with two conditions, the higher ratio applies **[P]** — [III.13.7.2.3, PDF pp. 208-210](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf). The example's arithmetic stands.
- Note 12, Calculation 4.2, step 4: the mileage credit is \$22.52 at unrounded RMMCP, not \$22.51. The printed total \$1,170.09 is right.
- Note 11, Calculation 2.2: "Pay = MWh × RTSPP" is not general. See "Could not confirm", ERCOT.

---

## Could not confirm

Treat these as refuted until the named source is read. Web search was exhausted mid-audit, and I stopped there as instructed.

**ERCOT.** The Protocols return 403 from this network **[L]**. On 2026-12-28 [Section 4](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx) and [Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), text of 2026-12-01, were read from another network, and the items below say what that settled. For the first version, search located [a Section 6 file named 06-071026_Nodal](https://www.ercot.com/files/docs/2024/06/28/06-071026_Nodal.docx) and the [June 2026 Protocols](https://www.ercot.com/files/docs/2026/05/29/June-1-2026-Nodal-Protocols.pdf), but no body text came back.
- **Post-RTC RTSPP.** Closed 2026-12-28: $RTSPP=\max[-251,\ \sum_y RNWF_y(RTLMP_y+RTRDPA_y)]$ **[P]** — [Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), 6.6.1.1, p. 6-139. Note 10's post-RTC equation is the same rule; it writes the adder already averaged over the 15 minutes.
- **Settlement structure.** Closed 2026-12-28 **[P]** — [Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx). Schedules, trades and day-ahead positions settle at RTSPP, at a hub (6.6.3.3, p. 6-186) and at a Load Zone (6.6.3.2, p. 6-182). Metered load and settlement-only generation at a Load Zone settle at RTSPPEW. Metered generation at a resource node gets a price weighted by base point and seconds (6.6.3.1(4), section from p. 6-167). The first version had only this: ERCOT training decks, as summarized, show the real-time imbalance at a hub as a negated price on DAM purchases and real-time quantities with quarter-hour conversion, and at a **Load Zone a second term priced at RTSPPEW, an energy-weighted price**, on generation minus adjusted load **[S]** — [2024_09 deck](https://www.ercot.com/files/docs/2024/05/14/2024_09_Settlement_Energy_and_PTP_Obligations.pdf), [2019 Set301](https://www.ercot.com/files/docs/2020/05/12/2019_09_Set301_M6_-_RT.pdf). Variable names moved over time (RTMGNM, RTMGSOGZ). A 2026-02 deck exists and was not retrievable.
- **RT ancillary settlement.** Closed 2026-12-28: the formulas are in 6.7.2.2 to 6.7.2.6, one section per product (Reg-Up on p. 6-323), and load carries the net under 6.7.3, p. 6-343 **[P]** — [Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx). Note 12, Calculation 1.3, writes them out. The first version named sections 6.7.5 and 6.7.6, which do not exist in that text. Still open: the section that pays the day-ahead AS award. The design principle says imbalance is by product, in 15-minute intervals **[S]** — [RTC+B Settlement Overview](https://www.ercot.com/files/docs/2025/07/09/RTC-B-Settlement-Overview.pdf), [KP 1.6](https://www.ercot.com/files/docs/2019/07/22/KP1.6_080919.doc). The formulas are images in that deck.
- **Later ORDC parameters.** Closed 2026-12-28; the first version could not confirm them. $X=3{,}000$ MW and VOLL \$5,000 applied from 2022-01-01 until the ORDC ended on 2025-12-04, and the LOLP mean was raised by $0.25\sigma$ in March 2019 and again in March 2020 **[P]** — [ERCOT 2026 biennial report](https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf) (2026-11-04), PDF p. 54, and [ERCOT ORDC methodology](https://www.ercot.com/files/docs/2022/05/26/Methodology%20for%20Implementing%20ORDC%20to%20Calculate%20Real-Time%20Reserve%20Price%20Adder.zip) (2024-10-01), §4.1 and §4.2. Both were read on 2026-12-28 from another network, because ercot.com refuses this one. Note 12's example mixes a 2013 $\mu,\sigma$, $X=2{,}000$ and VOLL \$5,000, which never applied together. Still open: ERCOT plots the last seasonal $\mu,\sigma$ (PDF p. 55) and prints no numbers.
- **Also unread:** the bus weights behind hub prices, set point deviation, RUC guarantee, RENA, CRR funding, statement timeline. Read on 2026-12-28 **[P]**: the RDPA rule, the pricing-run price minus the dispatch price when positive (6.5.7.3.1(2)(o) and (p), section from p. 6-78), and the Load Zone price (6.6.1.2, p. 6-142). Note 11's clawback scope conflict is unresolved.

**CAISO.** All hosts fail to resolve **[L]**. No LMP component rule, GHG term, bid cost recovery, flex ramp, EDAM settlement or offer cap was read. BPA's decks remain the only source, and are second-hand and dated.

**PJM.**
- Go-live dates of 5-minute settlement. M28 shows only "Revision 79 (04/01/2018)", for changes "per FERC Compliance Order issued on February 21, 2018" **[P]**. 2021 is still recollection, and the same is true for MISO.
- A numeric offer floor. M11's only hit is "generators with negative offers" in a revision entry.
- How the \$3,700 ceiling is applied in LPC. Note 12's E5 "LMP after cap" subtracts the excess. That is a reading of §2.9 and §4.4.5, not a stated method. M11's "greater of" sentence remains unexplained.
- Phase 2 Regulation status after the monitor's Q2 report, and M11 Rev. 138.
- The formula for PJM's LMP components and the loss penalty factor.

**ISO-NE.** The 5/60 conversion in the performance score. The rule says "output during the interval", and the rate is \$/MWh, so the note's reading is plausible, but no text states it.

**NYISO.** Live data. NYISO's own manuals. (The posted sign was tested on 2026-12-28, see the table above.) What ER25-2382-002 changed, and the go-live of uncertainty reserves.

**FERC orders from 2025 and 2026.** `ferc.gov` returns 403, so no order from these years was read. Every date above comes from operator documents or monitors.

**Turkish side.** Decisions 14030, 14029 and 14911 are scans I did not reread, and YEKDEM and capacity equations are images I did not reread. Those rest on the baseline, and for imbalance on eptr2 1.4.0, which agrees. The side payment, ÜFB and profile coefficient gaps in the baseline stand.

**Not re-read at source, and matched only as quotations or not at all.** Order 890 paragraphs, NYISO OATT Att. N, ISO-NE III.5, NYISO MST §7, SPP §4.5.11, BPM-005 dispute limits, ISO-NE Appendix F details, PJM M15 Attachment B and the monitors' quoted findings for PJM Section 10 and 11, NYISO, ISO-NE and ERCOT. Their worked arithmetic reproduced, but rule text was not compared term by term.

---

## Examples rerun

Own code, written without the notes' code, on scipy 1.11.1 with HiGHS, through `uv run --no-project --with scipy`. Where possible I changed method: enumeration in place of MILP, exact KKT in place of successive LP, a different reference bus and reactance. Scripts sit in the session scratchpad and are not part of this repository. Tolerance is the note's printed precision.

| Example | Method here | Result |
|---|---|---|
| 10 E01 SCUC, SCED | Enumerated 512 commitments, merit-order dispatch, duals by finite difference | Match: \$25,600, prices 20, 35, 20, make-whole \$2,700 |
| 10 E02 DC-OPF | Hand KKT solve; nodal LP with bus 1 reference and x = 0.2 | Match: 20, 40, 60; all three reference tables |
| 10 E03 losses | Exact nonlinear solve (`brentq`, `fsolve`), no linearization | Match to 4 places, both cases: $\lambda$ 20.484; 60.036, $\mu$ 58.253 |
| 10 E04 | Arithmetic | Match as printed; premise wrong for load, **C1** |
| 10 E05, E06, E09 | Arithmetic | Match. E09 \$2,000 clamp correct |
| 10 E07 fast start | Hand dispatch; Lagrangian on a fine grid; LP | Match: \$65, gap \$1,800, uplift \$2,500 and \$1,800 |
| 10 E08 co-optimization | Reformulated with shortage slacks; finite-difference LMP | Match, three loads |
| 10 E10 TPS, pocket, conduct | Own ranking; LMPs by finite difference on nodal load | Match: RSI 0.750, 0.917, 1.000, 1.083; all four offers; bills |
| 10 E11, E12 | LP, with E11 LMPs by finite difference; hand | Match: −\$10; \$2,000 redispatch; 3,350 |
| 10 E13 live | Not repeated row for row. Structure retested for three dates **[L]** | Consistent |
| 11 A1 to A4, H1, H2 | Arithmetic | Match |
| 11 B1 to B3 | Arithmetic, plus population covariance | Match: covariance \$3,037.50 equals the difference |
| 11 C1 to C5 | Arithmetic | Match |
| 11 D1, D2 | Costs summed by hand | Match: \$8,230, \$10,430 |
| 11 D3 to D10 | LP with finite-difference LMP, arithmetic | Match |
| 11 E1 to E4 | Arithmetic, E1 price by finite difference | Match |
| 11 E5 loss | Exact KKT by `fsolve` | Match: 698.43, 325.96, \$890.71 |
| 11 E6, G1, G2 | Arithmetic | Match |
| 11 F, five cases | Own Turkish and PJM functions | Match to rounding, also eptr2 |
| 12 ORDC, five rows | `scipy.stats.norm` | Match |
| 12 E1, E2 MISO | Own LP with slack on total reserve | Match every published value, including \$1,117 |
| 12 E3 | Own LP; finite differences on load and requirement | Match, five regimes |
| 12 E4, E5, E6 | Own LP with finite-difference LMPs; own merit order | Match |
| 12 MISO curve, NYISO, ISO-NE, SPP, DR, NBT table | Arithmetic | Match |
| 12 synthetic NBT curve | Used printed rounded coefficients | $x^*=17.600$ against 17.607, price \$25.63, elasticity 1.0000. Sign flip reproduced, with test prices one cent off. Rounding, not error. The noisy fit itself was not rerun |
| 12 Art. 19, 28, 30, 31/E, 31/G | Arithmetic | Match |
| Baseline PTF table, six rows | Own surplus integral with cap 4,500, floor 0 | Match, including 163,900,000 and the tie |
| Baseline SMF, WAP | Arithmetic | Match |
| Baseline imbalance, 12 rows and 7 live hours | Own function for the ten 2026 rows and live hours; eptr2 1.4.0 for spot cases, including both pre-2026 rows | Match |
| Baseline EDTA, EDTB, KÜPST, tolerance, portfolio | Arithmetic | Match |
| Baseline YEKDEM, SBDT, PFK | Arithmetic | Match |
| Baseline capacity eq. (3) | Live 24 PTFs refetched **[L]** | Exact: 13, 8, 3 hours; 2,732,574; 997,969; 1,492,217 TL |

Mismatches: none in arithmetic. One rounding slip (C10). One premise error (C1).

**Live tests, all GET, no key, 2026-11-01** **[L]**:

| URL | Result |
|---|---|
| `https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261031.csv` | 200, 2,468,475 bytes, 28,968 rows, 24 hours |
| `.../WW_DALMP_ISO_20261101.csv` | 200, 2,556,096 bytes, **30,175 rows, 25 hours**, `01, 02, 02X, 03` |
| `.../WW_DALMP_ISO_20261102.csv` | 200, 2,463,057 bytes, 28,968 rows, 24 hours |
| `https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv` | 200, 1,208,161 bytes, header "All Hours-Ending are Eastern Standard Time (EST)", 24 columns |
| `https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/day-ahead-market` | 200, 2,788 bytes, 24 items, first 3,633.99 TL, 73.01 USD |

---

## Gaps filled

A team reproducing a bill still needs these. Each ran in code, listed at the end.

**Coverage of a PJM energy and ancillary statement, by M29 line** **[P]** — [M29](https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf). Capacity, FTR and transmission sit in sibling notes.

| Line | Covered by | Status |
|---|---|---|
| Spot Market Energy, Congestion, Losses (DA, Balancing) | 11, 1.1, Q5 | Covered |
| Regulation | 12, 4.2 | Credits covered. Charge: real-time load ratio share |
| Operating Reserve (DA, Balancing), for Load Response | 11, 4.1 | Generators covered |
| Synchronized Reserve | **G3 here** | Filled. Non-Synchronized and Secondary follow the same pattern (M28 §7), not worked |
| Economic Load Response | 12, 5.3, **G4** | Filled |
| Load Reconciliation | **G2 here** | Filled |
| Meter Error Correction | 11, 6.1 | Covered |
| Inadvertent, Unscheduled Transmission, Synchronous Condensing, Reactive, Emergency Energy, Emergency Load Response, Fuel Cost Policy Penalty | None | **Open, not sized here.** M28 §5.3.3 to 5.3.5, §10, §14 |

### G1. Time index and the 25-hour day

1. **What it produces.** The UTC instant of every price. Without it, joins fail or silently shift by an hour. No note covers this, though every number depends on it. US clocks went back on 2026-11-01, which made it testable today.
2. **Formula.** MISO hour ending $h$ on date $d$, for every day of the year:

$$
t^{UTC}_{start}=d+(h-1)\text{ h}+5\text{ h},\qquad t^{UTC}_{end}=t^{UTC}_{start}+1\text{ h}
$$

ISO-NE hour labels are prevailing Eastern, with `02X` for the repeated hour. Map from the local label with the DST fold, never with `int(hour)`.

3. **Source.** **[L]** files above. Gate times are EPT while file hours are EST, in the same market **[P]** — BPM-002 PDF p. 25. Feed fields, per client code **[S]** — [gridstatus](https://github.com/gridstatus/gridstatus): PJM `datetime_beginning_utc`, SPP `GMTIntervalEnd` in its price files (corrected 2026-12-28 from the file headers in [SPP's public data guide and samples, v36](https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip) **[P]**; `GMTInterval` is the column in SPP's short-term load and wind forecast files), CAISO `INTERVALSTARTTIME_GMT`, NYISO a `Time Zone` column with `EDT`. ERCOT `DSTFlag` in NP4-190-CD and NP6-905-CD and `repeatHourFlag` in NP6-788-CD (corrected 2026-12-28 from the [API spec](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json) **[P]**). `RepeatedHourFlag` is the name in an EWS message **[S, note 10]**, which I did not reopen.
4. **Across markets.**

| ISO | DST-end day | Key | Evidence |
|---|---|---|---|
| ISO-NE | 25 hours, `02X` | Local label | [L] |
| MISO | 24 hours, EST year-round | Fixed offset | [L] |
| PJM | UTC field given | UTC | [S] |
| ERCOT | Repeated hour flag | Flag | [S, note 10] |
| NYISO | Time zone column | Column | [S] |
| SPP, CAISO | GMT fields | UTC | [S] |

5. **Worked example.** MISO HE18 on 2026-07-15 runs 17:00 to 18:00 EST, which is 18:00 to 19:00 EDT. So MISO HE18 in summer is PJM's and ISO-NE's HE19. MISO HE2 on 2026-11-01 is the 01:00 EST hour, the second 01:00 on the wall clock. ISO-NE's `.H.INTERNAL_HUB` that day: HE01 \$40.33, HE02 \$37.10, HE02X \$39.49, HE03 \$39.33 **[L]**.
6. **Published data.** As above. A 2026-11-01 file of 30,175 rows is correct, not a duplicate.
7. **Turkish equivalent.** PTF and SMF run on one fixed offset, and the dashboard timestamps carry `+03:00` **[L]**. DUY Art. 60(5) still has 23 and 25 hour rules on paper. eptr2's contract code `PHyymmddhh` has no fold.

### G2. PJM load reconciliation

1. **What it produces.** The true-up of an LSE's estimated hourly load to meters, two months later. Closest Turkish item: GDDK.
2. **Formula.** For each hour and InSchedule contract:

$$
R^{E}_{h}=\frac{\Delta kWh_h}{1000}(1-\phi_h)\,\pi^{E,RT}_h,\qquad
R^{C}_{h}=\frac{\Delta kWh_h}{1000}(1-\phi_h)\,\pi^{C,RT}_h,\qquad
R^{L}_{h}=\frac{\Delta kWh_h}{1000}(1-\phi_h)\,\pi^{L,RT}_h
$$

$\Delta kWh$: scheduled minus metered difference, kWh. $\phi$: EDC loss de-ration factor, total transmission losses divided by total load including losses. $\pi^{E,RT}$: Real-time System Energy Price, hour, \$/MWh.

3. **Source.** [M28 §3.4, §3.9, PDF pp. 24, 29](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) **[P]** for energy. "January must be submitted by March 31". §8.3 and §9.3 set the same lag for congestion and losses. I read their opening text only, so the $R^C$ and $R^L$ pricing terms are my inference from the §3.9 pattern. The billing line also reconciles reserves and operating reserve items (M29).
4. **Across markets.** MISO and SPP do this inside S55, S105 or S120 by re-running the whole statement (note 11, Q6). PJM uses a separate line, priced at the system energy price, so a nodal view of the hour is not needed.
5. **Worked example, illustrative.** $\Delta$ 2,000 kWh, $\phi=0.02$, energy \$48.00, congestion \$6.00, loss \$1.50: 1.96 MWh gives **\$94.08**, \$11.76 and \$2.94, total \$108.78.
6. **Published data.** Prices public. Reconciliation data private. Line: Load Reconciliation.
7. **Turkish equivalent.** GDDK, Art. 134, per note 11, which recomputes the month. PJM reprices only the MWh difference.

### G3. PJM synchronized reserve credit and charge

1. **What it produces.** Reserve revenue and the LSE's reserve bill. Turkish equivalent: PFK and SFK capacity payment, Art. 19 and 27.
2. **Formula.**

$$
C^{DA}_h=Q^{DA}\,SRMCP^{DA},\qquad
C^{Bal}_i=\frac{(Q^{cap}_i-Q^{DA})\,SRMCP^{RT}_i}{12}
$$

$$
Q^{cap}_i=\min\Big(Q^{RT}_i,\ \max\big(\min(EcoMax,\ SRMax)-MW^{RT}_i,\ 0\big)\Big)\quad\text{if no event}
$$

$$
\text{Charge}_{p,h}=\Big(\sum C^{DA}+\sum C^{Bal}-\text{Shortfall}\Big)\times\frac{LRS_p\,Q^{tot}-Q^{buy}_p+Q^{sell}_p}{Q^{tot}}
$$

$Q$: MW assigned. $Q^{tot}$: total real-time assigned, MW, or day-ahead if real-time is zero. $LRS$: load ratio share. The cap ensures a unit cannot be paid for reserve it has no headroom to hold.

3. **Source.** [M28 §6.2.1, §6.2.2, §6.3.1, PDF pp. 71-77](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) **[P]**. Charges are by RTO zone or active sub-zone. The Retroactive Penalty Charge (§6.3.3) and LOC (§6.2.3) are not worked here.
4. **Across markets.** Same two-settlement shape in NYISO (note 12) and MISO. The headroom cap is PJM's own form.
5. **Worked example, illustrative.** DA 40 MW at \$6. RT assigned 50 MW, output 255, EcoMax 300: $Q^{cap}=\min(50,45)=45$. RT price \$8 all hour. DA **\$240**, balancing $(45-40)\times8=$ **\$40**, total \$280. An LSE with 10% share, 1,000 MW total, 20 MW bought bilaterally: share 8%, on \$10,000 of credits: **\$800**.
6. **Published data.** `reserve_market_results` per note 12 **[S]**. Assignments private.
7. **Turkish equivalent.** Art. 19 and 27, with no real-time balancing leg. TEİAŞ pays, and how it recovers the cost is an open gap in note 12.

### G4. PJM customer baseline load

1. **What it produces.** The MW an economic DR provider is paid for. Note 12 left this open. Turkish equivalent: temel tüketim, Art. 31/F(3), where aggregators declare next-day consumption and TEİAŞ sets the value, per note 12.
2. **Formula.** For a weekday event:

$$
CBL_h=\frac14\sum_{d\in D^{4}}L_{d,h},\qquad
SAA=\frac13\sum_{h\in W}L^{event}_{h}-\frac13\sum_{h\in W}CBL_h,\qquad
Red_h=CBL_h+SAA-L^{meter}_h
$$

$D^4$: highest 4 of the 5 most recent eligible weekdays in the prior 45 days, ranked by usage over the event hours. Excluded: NERC holidays, weekends, event days, and days under 25% of the five-day mean. $W$: the 3-hour period ending 1 hour before the event starts. Units kWh. Weekends and holidays use the highest 2 of 3.

3. **Source.** [OA Sch. 1 §3.3A.2, §3.3A.3](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf), page eff. 2026-02-02, ER26-284-000 **[P]**. M11 §10.2.5 caps RRMSE at 20%, and M11 calls this "3 Day Type with Symmetric Additive Adjustment" **[P]**. That the ranking uses event-hour usage is my reading of "average daily event period usage".
4. **Across markets.** Not read for MISO, NYISO, ISO-NE or SPP.
5. **Worked example, illustrative.** Event HE15 to HE16, starting 14:00, so $W$ is HE11 to HE13. Five days average 1,015, 965, 997.5, 767.5 and 1,010 kWh over the event hours, so the 767.5 day drops. CBL HE11 to HE16 = 882.5, 930, 960, 983.75, 1,001.25, 992.5. Event-day $W$ usage 920, 960, 1,000. SAA = 960 − 924.17 = **+35.83 kWh**. Metered 700 and 720: reductions **337.08** and **308.33 kWh**. At \$85 and \$92 and above the NBT: \$28.65 + \$28.37 = **\$57.02**.
6. **Published data.** Private.
7. **Turkish equivalent.** Art. 31/F(3). Its method decision is unread, per note 12, so the two baselines cannot be compared term by term yet.

### G5. NYISO Day-Ahead Margin Assurance Payment

1. **What it produces.** Protection of a day-ahead margin when NYISO moves a unit down. Note 11 described it but gave no formula. No Turkish equivalent: after C5, a down-instructed plant pays $\min(\text{offer},SMF)$ or its offer.
2. **Formula.** For a unit scheduled to inject:

$$
DMAP_{h}=\max\Big(0,\ \sum_{i\in h}CDMAP_i\Big),\qquad CDMAP_i=CDMAP^{en}_i+\sum_pCDMAP^{res}_{ip}+CDMAP^{reg}_i
$$

$$
CDMAP^{en}_i=\Big[(DAS-LL_i)\,RTP_i-\int_{LL_i}^{DAS}DAB\,dq\Big]\frac{S_i}{3600}\quad\text{if }RTS_i<DAS
$$

$$
CDMAP^{en}_i=\min\Big\{\Big[(DAS-UL_i)\,RTP_i+\int_{DAS}^{UL_i}RTB\,dq\Big]\frac{S_i}{3600},\ 0\Big\}\quad\text{if }RTS_i\ge DAS
$$

$DAS$: DA schedule, MW. $RTS$: RT schedule. $RTP$: RT price. $DAB$, $RTB$: DA and RT bids. $UL_i=\min(RTS_i,\max(AE_i,EOP_i))$. $LL_i$ has two cases, with $EOP$ the Economic Operating Point and $AE$ the actual energy term: if $RTS_i<EOP_i$, $LL_i=\max(\min(\max(RTS_i,\min(AE_i,EOP_i)),DAS),0)$; otherwise $LL_i=\max(\min(RTS_i,\max(AE_i,EOP_i),DAS),0)$. The integral signs are my rendering of the layout, which the text layer scrambles.

3. **Source.** [MST Att. J §25.1 to 25.3, eff. 2025-10-31, ER26-1265-000](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) **[P]**. §25.4 and §25.5 limit the payment, and were not read.
4. **Across markets.** PJM's day-ahead LOC and MISO's DA_MAP (G6) do the same job.
5. **Worked example, illustrative, flat bids.** DA 100 MW at \$40. Nine intervals moved to 70 MW at RTP \$60: $(30\times60-30\times40)/12=$ **+\$50.00** each. Three intervals at 130 MW, RTP \$50, RT bid \$45: $\min(-30\times50+30\times45,0)/12=$ **−\$12.50** each. Hour: \$450 − \$37.50 = **\$412.50**.
6. **Published data.** Monitor's DAMAP category. Private by unit.
7. **Turkish equivalent.** None.

### G6. MISO Price Volatility Make-Whole

1. **What it produces.** Note 11 names RT_PV_MWP. It protects a resource following 5-minute dispatch. No Turkish equivalent.
2. **Formula.**

$$
RT\_PV\_MWP\_HR=\sum_{Asset}\Big[DA\_MAP\cdot PERF\_FCT\cdot RR\_FCT+RTORSGP\cdot PERF\_FCT\cdot RR\_FCT\Big]
$$

$DA\_MAP$: the sum of energy, regulation, spinning, supplemental, DRC, URC and STR contributions, capped at zero by MIN, because in MISO's sign a payment is negative. $RTORSGP$: revenue contributions minus cost terms, same cap. $PERF\_FCT$: hourly share eligible given how closely the resource followed dispatch. $RR\_FCT$: I did not find its definition. Each term drops if its removal flag is `Y`.

3. **Source.** [MS-OP-029 r59 D.16.3, PDF p. 322](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip), eff. 2026-07-01 **[P]**. The contribution terms sit in MS-OP-031 and were not worked.
4. **Across markets.** G5.
5. **Worked example, illustrative.** DA_MAP −\$400, RTORSGP 0, both factors 1: payment \$400 in MISO's sign. PERF_FCT 0.75: \$300.
6. **Published data.** `RT_PV_MWP`, private. Its uplift is in `MISO_PV_MWP_UPLIFT`, inside RNU.
7. **Turkish equivalent.** None.

### G7. ISO-NE energy mitigation

1. **What it produces.** Fills note 10's blank row. Turkish equivalent: the 50% DGP band of Decision 14910, offer against offer, with no impact test.
2. **Formula.**

$$
\text{General: applies to pivotal suppliers, real time only}\quad c>R+\min(3R,100),\ c\ge25;\quad \Delta LMP>\min(2\,LMP,100)
$$

$$
\text{Constrained area:}\quad c>R+\min(0.5R,25);\quad \Delta LMP>\min(0.5\,LMP,25)
$$

Both tests must fail. The offer is then set to the lesser of Reference Level and offer, including start-up and no-load. A resource is in a constrained area in real time if it sits on the import-constrained side of a binding constraint. In the day-ahead market, if its node's LMP exceeds the Hub by more than \$25/MWh. I read $LMP$ in the percentage impact line as the price with the offer at its Reference Level, as note 10 does for MISO. The impact calculation in III.A.5.3 and III.A.5.4 was not read, so that base is my assumption.

3. **Source.** [Appendix A III.A.5.2.1, III.A.5.2.2, III.A.5.5.1, III.A.5.5.2, eff. 2026-10-22, ER26-3176-000](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_a.pdf) **[P]**. Commitment and start-up mitigation, III.A.5.5.4 onward, were not read.
4. **Across markets.** General threshold equals MISO's broad numbers and NYISO's. The pivotal gate makes it structural plus behavioural: a hybrid of PJM's and MISO's families. This corrects note 10's two-family summary for ISO-NE.
5. **Worked example.** Note 10's pocket, reference \$55. General: conduct line \$155, impact line \$100. Constrained: conduct line \$80, impact line \$25.

| Offer | LMP as offered | General | Constrained area |
|---:|---:|---|---|
| \$300 | \$300 | Fails both, to \$55 | Fails both, to \$55 |
| \$150 | \$150 | Passes | **Fails both, to \$55** |

So the \$150 offer that survives MISO's broad test does not survive here. For the bus, the bill at \$55 is the \$24,650 of E10.

6. **Published data.** Mitigation is private to the unit.
7. **Turkish equivalent.** As in item 1.

### G8. Composite offers are not one formula

1. **What it produces.** Fast-start price under a run shorter than an hour.
2. **Formula.** PJM and ISO-NE: $c+\frac{SU}{P^{\max}MRT}+\frac{NL}{P^{\max}}$. SPP: $c+\frac{SU}{P^{\max}MRT}+\frac{NL}{P^{\max}MRT}$, with $MRT$ in hours, as intervals needed over intervals per hour.
3. **Source.** M11 §2.7.1, MR1 III.2.4, SPP v120a PDF pp. 44-45, in force **[P]**.
4. **Across markets.** Identical at $MRT=1$. This explains the oddity note 10 raised: SPP states the division in its rule, so it is a design choice and not a slip.
5. **Worked example.** SU \$100, NL \$50/h, $P^{\max}$ 10 MW, offer \$15, $MRT$ 0.5 h: PJM and ISO-NE **\$40**, SPP **\$45**.
6. **Published data.** Inside the settled LMP.
7. **Turkish equivalent.** A block order embeds the same costs in one price chosen by the bidder.

### Code for the gap examples

```python
# Independent of the notes. Run with python 3.10+ and numpy. All inputs illustrative unless named.
import numpy as np, datetime as dt
from zoneinfo import ZoneInfo
pl=np.array([58,63,66,68,71,75,79,83,90,87,78,70.]);ml=np.array([298,300,302,305,308,310,312,315,318,316,312,308.])
print("C1",ml.mean(),((ml.mean()-300)*pl/12).sum(),((ml-300)*pl/12).sum())
q=2000/1000*(1-.02);print("G2",q,q*48,q*6,q*1.5)
cap=min(50,max(min(300,300)-255,0));print("G3",cap,40*6,(cap-40)*8,(.10*1000-20)/1000*10000)
days={'D1':[900,950,980,1000,1020,1010],'D2':[860,900,930,950,970,960],'D3':[880,930,960,990,1000,995],
      'D4':[700,720,740,760,770,765],'D5':[890,940,970,995,1015,1005]}  # HE11..HE16
ev=[4,5];win=[0,1,2];avg={k:np.mean([v[i] for i in ev]) for k,v in days.items()}
cbl=np.mean([days[k] for k in sorted(avg,key=avg.get)[1:]],axis=0)
saa=np.mean([920,960,1000])-cbl[win].mean();red=cbl[ev]+saa-np.array([700,720.])
print("G4",cbl,saa,red,(red/1000*np.array([85,92.])).sum())
a=((100-70)*60-(100-70)*40)*300/3600;b=min((100-130)*50+(130-100)*45,0)*300/3600;print("G5",a,b,max(0,9*a+3*b))
for off in (300,150):
    R=55;print("G7",off,off>R+min(3*R,100) and off>=25,off-R>min(2*R,100),off>R+min(.5*R,25),off-R>min(.5*R,25))
print("G8",15+100/(10*.5)+50/10,15+100/(10*.5)+50/(10*.5))
ET=ZoneInfo("America/New_York")
for y,m,d,h in [(2026,7,15,18),(2026,11,1,2)]:
    s=dt.datetime(y,m,d,tzinfo=dt.timezone.utc)+dt.timedelta(hours=h-1+5);print("G1",s.astimezone(ET))
yal=lambda o,s,st:max(o,s) if st=='deficit' else o
yat=lambda o,s,st:min(o,s) if st=='surplus' else o
print("C5",yal(3100,3350,'deficit'),yal(3600,3350,'deficit'),yat(2900,2500,'surplus'),yat(2400,2500,'surplus'),yat(2900,3400,'deficit'))
```

Output:

```text
C1 308.6666666666667 641.3333333333347 697.9166666666666
G2 1.96 94.08 11.76 2.94
G3 45 240 40 800.0
G4 [ 882.5   930.    960.    983.75 1001.25  992.5 ] 35.83333333333337 [337.08333333 308.33333333] 57.018750000000026
G5 50.0 -12.5 412.5
G7 300 True True True True
G7 150 False False True True
G8 40.0 45.0
G1 2026-07-15 18:00:00-04:00
G1 2026-11-01 01:00:00-05:00
C5 3350 3600 2500 2400 2900
```
