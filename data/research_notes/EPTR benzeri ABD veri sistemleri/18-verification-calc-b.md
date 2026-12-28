# Verification of calculation notes 13, 14, 15 and 16

State of knowledge as of 2026-11-01. This note audits [13-calc-capacity-adequacy.md](13-calc-capacity-adequacy.md), [14-calc-ftr-virtuals-hedging.md](14-calc-ftr-virtuals-hedging.md), [15-calc-utility-retail-policy.md](15-calc-utility-retail-policy.md) and [16-calc-gas-fuel.md](16-calc-gas-fuel.md) against primary sources and against code written from scratch. **Where this note and those four disagree, this note wins.** Turkish comparisons were checked against [00-baseline-eptr2.md](00-baseline-eptr2.md).

**Evidence tags.** **[P]** confirmed by a primary source I read this session. **[L]** confirmed by a live request or by my own code this session. **[S]** secondary. An item I could not confirm goes to "Could not confirm", not to "Confirmed".

**Bottom line.**
- The arithmetic in the four notes is very good: 526 checks, one trivial rounding miss, and every optimization re-solved to the same answer.
- The risk is in stale or incomplete inputs. The worst case is a headline number that has been out of date for two months.
- **ISO-NE's Performance Payment Rate is \$3,500/MWh, not \$9,337/MWh, for any interval after 2026-08-31.** Everything note 13 built on \$9,337 was overstated by a factor of 2.67. Note 13 has used \$3,500 since 2026-12-28.
- Six corrections change a bill or settlement figure (C1 to C6). Start there.

**How the sources were handled.** PDFs were converted with my own `pdftotext -layout` run. Where a same-day copy already existed in the shared scratchpad, I confirmed by HEAD request that the live file had the identical byte size before using it (log below). No code from the notes was reused. Inputs came from the notes, and every formula was rewritten.

## Confirmed

Status is as of 2026-11-01. "Confirmed" means the formula matched term by term: signs, units, scope and date.

### Note 13: capacity

| Item | Source | Tag |
|---|---|---|
| VRR shapes for 2025/26 (98.9, 101.6, 106.8%), 2026/27 and 2027/28 (99, 101.5, 104.5%), 2028/29 and 2029/30 (99, 101.5, 106%), and no collar from 2030/31 | OATT Att. DD §5.10(a)(i), stamped 4/29/2026, ER26-1556-000 | [P] |
| Point 2 of the 2028/29 rule really does read "divided by" a second time. PJM's posted curves divide once | Same text; rebuilt 2028/29 RTO points to within 0.1 MW | [P], [L] |
| Requirement formula, including the FRR subtraction | Manual 18 Rev. 63 §2.4.1: `(RTOPeakLoadForecast*FPR) − Σ PrelimUCapObligFRR Entity + AdjEE − AdjPRD` | [P] |
| Net CONE and the 67th percentile | M18 §3.3.3. My percentile of the 21 zonal offsets is 137,559.01, equal to the posted RTO value | [P], [L] |
| Balancing Ratio: numerator, net imports floored at zero, cap at 1.0 | OATT Att. DD §10A(c), stamped 6/27/2026, ER26-2319-000 | [P] |
| Non-Performance Charge Rate form, and the limit of 1.5 × BRA price | §10A(e), §10A(f-1) | [P] |
| Non-Curtailment Charge at 50% of the rate | §10B(b) | [P] |
| RCP = marginal value of system capacity + Locational Price Adder | M18 §5.7.2 | [P] |
| When supply misses the curve, the price is read off the VRR curve | M18: "extending the supply curve vertically" | [P] |
| Deficiency rate: WARCP + max(0.2 × WARCP, \$20/MW-day) | M18 §9.1 | [P] |
| Load charge: Daily UCAP × Final Zonal Capacity Price | M18 §9.2.1 | [P] |
| 2029/30 BRA window 2026-12-09 to 2026-12-15. Results are due 2026-12-22, which the note omits | PJM auction schedule, sheet `29-30 BRA Post` | [P] |
| Results table in the note matches PJM's Table 2 as printed (but see C11) | 2028/29 BRA report, 2026-07-14 | [P] |
| LOLH 0.377, LOLE 0.0998, EUE 2,183.7 MWh, 4,153 event days, 8.63% of years | Recomputed from 15,684 PJM records with my own aggregation. Table 25 rows spot-checked | [L], [P] |
| MISO RBDC scaling and the cap wording | BPM-011 r35 Appendix G | [P] |
| MISO CDC: 2.748 × Annual CONE / 365 × season days | BPM-011 r35 §5.8 | [P] |
| NYISO Winter 2026/27 points, the 1.5 × peaker ceiling and the UCAP translation | MST §5.14.1.2.1, stamped 8/25/2026, ER26-2959-000 | [P] |
| ERCOT caps and the 3 × CONE trigger | 16 TAC §25.509, LII copy | [P] |
| FCA 18: Net CONE \$9.078, CONE \$14.220, Starting Price \$14.525 | ISO-NE FCM page, fetched 2026-11-01 | [L] |
| Turkish eq. (1) to (6), the 13/8/3 hour split and 1,492,217 TL | Baseline section 8; live PTF of 2026-11-01 | [L] |

### Note 14: rights, virtuals and hedges

| Item | Source | Tag |
|---|---|---|
| FTR funding waterfall, all five stages, and uplift on net positive holders | M28 §8.4.2 to §8.4.4 | [P] |
| Balancing congestion goes to real-time load plus exports | M28 §8.4.6 | [P] |
| FTR credit: Max{Max(IM − ARR − MTA, 10¢/MWh) − gains, 0} | OATT Att. Q | [P] |
| IM: 99%, historical VaR, 20% straight sum and 80% root sum of squares for balance of planning period | OATT Att. Q | [P] |
| Option IM, ±10% adjustment, weights 50/30/20 | OATT Att. Q; definition "FTR Historical Value" | [P] |
| Nodal Reference Price (97th percentile, two-month window) and UTC reference percentiles 30, 20, 5 | OATT definitions | [P] |
| Who pays which uplift rate. UTCs pay day-ahead, RTO deviation and regional deviation, and do **not** pay LOC or canceled resources | IMM Q2 2026 Table 4-14 | [P] |
| Stage 1A 60% of NSPL, firm point-to-point 50%, two-round Stage 2 | M06 §4.2 to §4.5 | [P] |
| INDIANA.HUB hourly LMPs used in the commitment example | Live file: all 24 values match | [L] |
| Calendar counts, including 4,096 / 1,744 / 2,920 and NERC holiday rules | Own calendar code | [L] |
| Turkish imbalance prices 2,910, 3,604, 2,350, 3,090 and direction of k and l | Baseline section 4 | [L] |
| Capacity mechanism as long put at TMB, short put at DMB | Algebra rechecked in all three price regions | [L] |
| YEKDEM wind +40m, solar −40m | Baseline section 7 | [L] |

### Note 15: bills and policy

| Item | Source | Tag |
|---|---|---|
| Tax gross-up lines 34 and 35, rounded results 26.14% and 29.84% | H-26 2027 template | [P] |
| AFUDC arithmetic. Text not re-read | Example rerun only | [L] |
| Current TCRF formula, including the ½ and ALLOC | AEP Texas tariff, Rider TCRF. LII's copy of §25.193 shows only "Attached Graphic", so the tariff is the readable primary | [P] |
| 4CP uses 15-minute intervals. Upgrades the note's [S] | AEP Texas: "integrated 15-minute demands at the time of the monthly ERCOT system 15-minute peak demand" | [P] |
| 12CP proposal uses 30-minute intervals, Project 58000 | Texas Register, 2026-07-24 | [P] |
| FPL rates 7.865, 2.893, 0.148, 0.052, 0.345, 0.995¢ | FPL Section 8 | [P] |
| 5-year property for 45Y and 48E | 26 USC 168(e)(3)(B)(viii), text read | [P] |
| 45Y: 128.986 / 62.707, 0.6¢ and 3.1¢ | 91 FR 56942 | [P] |
| RGGI 2027 cap 90,215,808, average decline 11,089,900, CCR \$19.50 and \$29.25, floor \$9.00 | RGGI Program Review | [P] |
| Gas 116.65 lb/MMBtu, bituminous 205.57 lb/MMBtu | EIA | [P] |
| LCFS 2026 and 2027 benchmarks; RFS percentages | CARB order (redline); 40 CFR 80.1405 | [P] |
| PJM RTEP allocation: 50/50 split, 0.01 threshold, \$5M test | M14B Attachment A | [P] |
| 5CP definition; SKTT 4,000 kWh limit for 2026 | M19 §4.3; EPDK | [P] |
| Lazard wind case: 36.69, flows, sensitivities | Own cash-flow model solved by bisection | [L] |

### Note 16: gas

| Item | Source | Tag |
|---|---|---|
| Rate figures used, including \$16.0837 | TGP tariff, fetched as a 2,048-byte range to confirm the live file (23,311,275 bytes) | [P], [L] |
| ACA is **not** in the filed rates, so the note's separate ACA term is not a double count | TGP sheets: "Rates stated above exclude the ACA Surcharge" | [P] |
| Monthly tiers 115, 130, 140, 150%; 2,000 Dth threshold | TGP LMS-PA and LMS-MA | [P] |
| Daily imbalance bands: greater of 10% or 1,000 Dth, greater of 20% or 1,000 Dth | TGP LMS-MA §7(a) | [P] |
| Critical Day \$5 and \$10 + spot; Balancing Alert \$15 + spot | TGP GT&C Art. X | [P] |
| SNG 125% tier; \$15 + price and \$25 + 2× price | SNG GT&C | [P] |
| ICE Waha Basis last trade and final payment | ICE spec | [P] |
| Manual 15 ten percent adder rule | M15 §2.9 | [P] |
| PJM gate 11:00, results by 13:30 | M11 | [P] |
| Henry Hub January dates. **Closes the note's gap:** blank is 01-19, then 4.00, 4.96, 8.42, 30.72, then 25.01, 17.19, 9.34, 10.25, 7.18 | EIA table parsed by cell, so blanks kept their column | [L] |
| Latest Henry Hub daily prints 2.52 (10-26) and 2.76 (10-27) | Same | [L] |
| PTF of 2026-11-01, mean 2,856.96 TL; GRF 21,050 TL/1000 Sm³ for 2026-10-31 | EPİAŞ dashboards | [L] |
| USDTRY 49.774 on 2026-11-01 | 3,633.99 / 73.01 | [L] |

### Live requests, 2026-11-01

No login, no key, no personal data. All GET unless marked.

| Request | Result |
|---|---|
| HEAD `https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf` | 200, 145,770,911 bytes, Last-Modified 2026-11-01. Same size as the copy I extracted |
| HEAD PJM `.../manuals/m18.pdf`, `m06.pdf`, `m28.pdf`, `m11.pdf`, `m15.pdf`, `m27.pdf` | 200; 1,817,471; 590,979; 1,159,682; 6,855,912; 1,457,989; 473,926 bytes. All match local copies |
| HEAD `.../2028-2029/2028-2029-bra-results-report.pdf` | 200, 910,644 bytes, match |
| HEAD `monitoringanalytics.com/.../2026q2-som-pjm-sec4.pdf`, `sec13.pdf` | 200; 244,306; 1,160,510 bytes, match |
| HEAD `cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip` | 200, 13,902,050 bytes |
| HEAD `nyisoviewer.etariff.biz/.../9FullTariffNYISOMST.pdf` | 200, 3,307,467 bytes, match |
| HEAD `pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf` | **404**. A ranged GET of the same URL returned 206 of 23,311,275 bytes. HEAD alone misleads on this host |
| `https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf` | 200, 1,681,260 bytes, 234 pages. This is the live home of the rule note 13 called unreachable. Note 13 tried the old `2014/12/` path |
| `https://www.iso-ne.com/markets-operations/markets/forward-capacity-market` | 200. Still shows 9,337 for CCP 2026-27 (see C1) |
| `https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/day-ahead-market` | 200, 2,788 bytes, 24 rows |
| `https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/spot-gas-market` | 200, 950 bytes. `grfUsdMmBtu` is still null |
| `https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv` | 200, 1,197,175 bytes |
| `https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm` | 200, 339,407 bytes |
| `https://fred.stlouisfed.org/graph/fredgraph.csv?id=MPRIME&cosd=2025-01-01` | 200. Jun, Jul, Aug 2026 are 6.75; Sep 6.87 |
| `https://www.law.cornell.edu/cfr/text/18/35.19a`; LII §25.192, §25.193, §25.505, §25.509 | 200 each |
| `https://www.sos.texas.gov/texreg/archive/{October302026,October162026}/Adopted%20Rules/16.ECONOMIC%20REGULATION.html` | 200. No 12CP adoption in either |
| The same path for `October232026`, `October092026`, `October022026` | 403 |
| `https://www.ercot.com/mktrules/nprotocols/current`, `https://www.cmegroup.com/`, `https://www.ferc.gov/`, FERC interest-rate page, `https://insidelines.pjm.com/?s=IRAS` | 403 |
| `https://www.caiso.com/`, `https://oasis.caiso.com/`, `https://www.nyiso.com/`, `https://mis.nyiso.com/`, `https://www.cpuc.ca.gov/` | DNS failure from this machine |
| WebFetch | Blocked by a local hook, so all requests went through Python and the context-mode fetcher |

## Corrected

Ordered by effect on a real number. Each entry overrides the note it names.

### What changed in 2025 and 2026 that the notes miss or misstate

| Date | Change | Affects | Tag |
|---|---|---|---|
| 2025-06-01 | ISO-NE PPR rises to \$9,337/MWh | C1 | [P] |
| 2026-01-30 | AEP Texas Rider TC-3 Refund takes effect | C4 | [P] |
| 2026-08-31 | Last day of ISO-NE's \$9,337 rate | C1 | [P] |
| 2026-09-01 | ISO-NE PPR \$3,500/MWh; AEP Texas Rider Mobile TEEE factors take effect | C1, C4 | [P] |
| 2026-10-01 | ISO-NE Market Rule III.13.7 sections stamped effective, ER26-3379-000, with the ratio cap in the text | C3 | [P] |
| 2026-10-26 | PJM 2029/30 workbook adds final FRR obligations and revises DOM CONE and VRR "to reflect the state of Virginia rejoining RGGI" | C2 | [P] |
| About 2026-11-09 | PJM says updated VRR curves come 30 days before the BRA, pending IRAS (ER26-3515) | C2 | [P] |

### C1. ISO-NE Performance Payment Rate is \$3,500/MWh, not \$9,337/MWh (high)

- **Note 13 said:** \$9,337/MWh in its Takeaway, Calculation 5.2, the PJM and ISO-NE table, and the first Inference. Update 2026-12-28: it now uses \$3,500 in the first three places, has withdrawn that Inference, and names \$9,337 only as the earlier rate.
- **Source:** Market Rule 1 III.13.7.2.5, pages stamped "Effective Date: 10/1/26 – Docket No. ER26-3379-000": "For the period beginning on June 1, 2025 and ending on August 31, 2026, the Capacity Performance Payment Rate shall be \$9337/MWh. Thereafter, the Capacity Performance Payment Rate shall be \$3500/MWh." **[P]**
- **Conflict to know about:** ISO-NE's FCM parameter page, fetched the same day, still lists 9,337 for CCP 2026-27 **[L]**. A tariff outranks a web table, so I use \$3,500. I did not read the filing that changed the rate. Confirm with ISO-NE before settling real money.
- **Turkish comparison:** the closest term remains KÜPST (baseline section 6).

Corrected figures, same illustrative event as note 13 **[L]**:

| Item | Note 13 at \$9,337 | Correct at \$3,500 |
|---|---:|---:|
| Gas A, one interval | −\$281,222 | **−\$105,417** |
| CC B, one interval | \$22,509 | **\$8,438** |
| Solar C, one interval | \$38,904 | **\$14,583** |
| Gas A, 2 hours | −\$6.75m | **−\$2.53m** |
| Gas A, net month after base \$1.432m | −\$4.378m (stop-loss bound) | **−\$1.098m** (stop-loss not reached) |
| Hours of absence to lose a year of FCA 18 base, BR 0.9 | 5.11 h | **13.64 h** |
| Offer value of 6 expected hours at BR 0.9 | \$4.20/kW-month | **\$1.575/kW-month** |
| Effective rate on over-performance when capped | \$4,404/MWh | **\$1,651/MWh** |

Consequences for note 13's Inferences:
- "Most of the capacity price in these markets is a performance bond" no longer holds at this rate for New England. Withdraw it.
- PJM's \$3,130/MWh and ISO-NE's \$3,500/MWh are now close, a ratio of 0.894. The note's table implied a threefold gap.
- The Turkish contrast "about 850 times" concerns PJM and is handled in C10.

### C2. PJM's posted 2029/30 RTO curve is not FRR-adjusted (high)

- **Note 13 says:** Calculation 1.3 walks posted 2029/30 points at 157,125 to 168,235 MW as the real curve. Calculation 1.1 prints the formula with the FRR subtraction but uses 158,712.4.
- **Source:** the workbook lists `Total Peak Load of FRR Entities` 11,842.4 and `Preliminary FRR Obligation` 10,932.904, yet `Reliability Requirement adjusted for FRR` still reads 158,712.4 for RTO and 81,275.6 for PJM WEST **[P]**. In the 2028/29 workbook the same row is 145,149.085 = 156,012.885 − 10,863.8, and the posted curve sits on it. I rebuilt it: a 146,703.1, b 147,326.3, c 149,736.9, d 153,858.0, against posted 146,703.0, 147,326.3, 149,736.8, 153,858.0 **[L]**.
- **Reading:** on the current posting, the 2029/30 RTO and PJM WEST rows look un-subtracted. PJM may repost, and I could not determine which outcome applies. Do not stack an RPM-only supply curve against the posted 2029/30 points.

| 2029/30, if the FRR obligation is subtracted (mine, not posted) | MW |
|---|---:|
| Requirement | 147,779.5 |
| Point (a), the cap line ends | 149,491.7 |
| Point (b), the kink | 149,996.2 |
| Point (c), the floor line starts | 152,576.5 |
| Point (d) | 156,646.3 |

The shift is about 11,060 MW at (a). Prices are unchanged, so "the collar binds at the target" still holds. The note's \$19.57bn includes FRR load. On the RPM-only requirement the figure is \$18.22bn **[L]**.

### C3. ISO-NE formulas: replace "my assembly" with the rule text (high)

Note 13 wrote that III.13 "was not reachable". It is reachable (see the log). Status of each item:

| Note 13 item | Rule | Verdict |
|---|---|---|
| $BR=\min((Load+Res)/\sum CSO,1)$ | III.13.7.2.3 | Confirmed **[P]**. Zonal variants (a) to (d) also apply |
| Ratio cap "compliance proposed for 2026-10-01", whether effective unconfirmed | Text carries "shall not exceed a value of 1.0", stamped 10/1/26, ER26-3379-000 | **In the tariff text** **[P]**. FERC's acceptance order not read |
| Monthly limit "maximum clearing price" read as \$14.525 | III.13.7.3.1: Forward Capacity Auction Starting Price × CSO | Reading confirmed, label wrong **[P]**. Replace "Maximum clearing price" in the table with "Starting Price × CSO" |
| Annual limit "3 × maximum monthly net loss" = \$13.13m | III.13.7.3.2: a limit on cumulative payments, formula below | Holds **only as a net figure** |
| Pro rata scaling of over-performance, "my assumption" | III.13.7.4(a): in proportion to each resource's positive score **for the Obligation Month** | Confirmed, on a monthly basis **[P]** |
| Not mentioned | System-Backed Export Charge, III.13.7.2.A | **Missing**, see G2 |

The annual limit is on gross cumulative performance payments:

$$StopLoss=MaxCSO\times\left[3\times(FCA_{cp}-FCA_{sp})-12\times FCA_{cp}\right]$$

For 400 MW at \$3.58 and \$14.525: 400,000 kW × (−\$75.795) = **−\$30.318m**. Net of 12 months of base payment, that is −\$13.134m, which equals the note's number **[L]**. A reader who treats \$13.13m as the limit on charges understates it by \$17.2m.

### C4. AEP Texas residential delivery: the 0.1977¢ gap is closed (high)

- **Note 15 says:** delivery traced \$58.16, the broker's \$60.14 leaves 0.1977¢/kWh "in riders I did not read, such as the transition and system restoration charges".
- **Source:** AEP Texas tariff, effective 2026-09-29 **[P]**. The gap closes exactly **[L]**:

$$0.1217_{SRC}-0.0070_{ADFIT}+0.0830_{Mobile\ TEEE}=0.1977\ \text{¢/kWh}$$

$$3.2966+1.7194+0.1101+0.3660+0.1217-0.0070+0.0830=5.6898\ \text{¢/kWh}$$

| Rider | Rate, ¢/kWh | Status |
|---:|---:|---|
| SRC | 0.1217 | Former AEP Texas Central area only |
| ADFIT | −0.0070 | Former Central area only |
| Mobile TEEE | 0.0830 | Effective 2026-09-01 |
| NDC | 0.0186 | "**only billed in the month of June**", so not in a November bill |
| TC-3 Refund | −0.1801 | Effective 2026-01-30, for "the term that this schedule is in effect". The broker figure omits it. Zero since 2026-04-30, read 2026-12-28 in the [2026-11-06 edition](https://www.aeptexas.com/lib/docs/ratesandtariffs/Texas/AEP_TEXAS_TARIFF_Eff_Nov_6-2026-TC3.pdf), §6.1.1.2.1.1 **[P]** |

- **Corrected bill at 1,000 kWh:** **\$60.14**. Update 2026-12-28: this entry also gave \$58.34 in case the TC-3 Refund was still running. It is not: the rider has stood at zero for every class since 2026-04-30 **[P]** — [AEP Texas tariff, 2026-11-06 edition, §6.1.1.2.1.1](https://www.aeptexas.com/lib/docs/ratesandtariffs/Texas/AEP_TEXAS_TARIFF_Eff_Nov_6-2026-TC3.pdf)
- With the note's illustrative 9.5¢ energy: \$155.14, wires 38.8%. Note 15's \$153.16 is low by \$1.98.

### C5. The 12CP comparison uses the wrong rate (high)

- **Note 15 says:** a curtailing customer pays \$3.67M under 12CP and a new large load \$7.15M, both at the 4CP rate of \$5.956/kW-month. Its Inference says the bill rises five-fold.
- **Why it fails:** $r_{TSP}=TCOS_{TSP}/12CP_{ERCOT}$ in the note's own formula. Twelve-month average demand is lower than the four summer peaks, so the same cost over a smaller divisor raises the rate.

$$r^{12CP}=r^{4CP}\times\frac{4CP_{ERCOT}}{12CP_{ERCOT}}$$

Illustrative, 75,000 MW and 62,000 MW, both my assumptions: rate \$7.205/kW-month, ratio 1.21 **[L]**.

| Customer | Note 15 | Corrected |
|---|---:|---:|
| Curtailer, 51.33 MW | \$3.67M | **\$4.44M** |
| New large load, 100 MW | \$7.15M | **\$8.65M** |
| Rise for the curtailer against \$0.71M | About 5× | **About 6.2×** |

The direction of the note's conclusion stands, and the size was understated. Update 2026-12-28: [T&D World](https://www.tdworld.com/policy/news/55426106/puct-enacts-new-ercot-large-load-transmission-cost-rules-raising-btm-flexibility-concerns-ahead-2028-demand-surge) reports that the PUCT adopted 12CP on 2026-12-17 **[S]**. No official text was found on ercot.com on 2026-12-28, and the PUCT order was not read. The formula above is the method as proposed, §25.192(b)(2)-(4), p. 10 of the [proposal](https://www.ercot.com/files/docs/2026/07/23/PUCT-Project-58000-pfp_adopted-9-July-2026.pdf) **[P]**. It sets no calendar date: 12CP begins with the order in the next docket that sets the annual transmission charges (§25.192(l), p. 26).

### C6. PJM Bonus Performance formula omits the scheduling cap (high)

- **Note 13 says:** $Bonus_{r,i}=\max(Act_{r,i}-Exp_{r,i},0)$.
- **Source:** §10A(g): Actual Performance for this purpose "shall not exceed the megawatt level at which such resource was scheduled by the Office of the Interconnection". Expected Performance is zero for a non-capacity resource. M18 adds that for self-scheduled units Actual Performance "will not exceed the LMP Desired MW" **[P]**.

$$Bonus_{r,i}=\max\left(\min(Act_{r,i},\,Sched_{r,i})-Exp_{r,i},\,0\right)$$

- A unit with 150 MW above Expected but scheduled only 50 MW above it earns credit on 50 MW. In the note's example the same unit would receive \$6.0m, not \$18.0m, if the system total stayed at 2,000 MW **[L]**.
- Scope: the whole calculation covers only "the area defined by the Emergency Action", so BR is computed for that area, not always RTO-wide **[P]**.
- Turkish counterpart: none; KÜPST has no bonus leg.

### C7. Note 15's 1CP row is backwards (medium)

- **Says:** "80.00, only if the annual peak still falls in summer".
- **Correct:** PJM's 1CP is the customer's load at the *zonal* peak hour. If that hour stays in summer, the curtailed customer's determinant is **10 MW**. The 80 MW applies only if the zonal peak moves to May. The note reads the determinant as the customer's own maximum **[L]**.

### C8. ERCOT Peaker Net Margin: rule text replaces memory (medium)

Note 13 flagged its form as from memory. 16 TAC §25.509 **[P]**:

$$POC_d=10\times GasIndex_d,\qquad PNM_y=\sum_{t}\left(RTEP_t-POC_d\right)\times\frac{min_t}{60}\quad\text{for intervals with }RTEP_t-POC_d>0$$

$RTEP$: average system-wide real-time price, \$/MWh. $POC$: peaking operating cost, \$/MWh. $min_t$: minutes in the settlement interval. The result is \$/MW. The threshold of three times CONE is in \$/kW-yr, so 315 in that unit is \$315,000/MW. The note omitted the interval factor, which would overstate PNM four-fold on 15-minute data. Worked example in G3.

### C9. Tax credit transfer: basis reduction applies to the full credit (medium)

- **Note 15 models** a 30% ITC sold at 92¢ as `itc = 0.276`, which also shrinks the basis reduction to half of 27.6%.
- **Correct:** the basis cut stays at half of the full 30%, and only the cash falls.

| Case | Note 15 | Corrected |
|---|---:|---:|
| ATB solar, ITC 30% sold at 92¢ | \$38.44 | **\$38.58/MWh** |
| Cost of the haircut, ATB | \$1.16/MWh | **\$1.30/MWh** |
| Lazard wind, same case | \$19.91 | **\$20.20/MWh** |

Tagged **[L]**. The tax law reading is standard, and I did not cite a section for it here.

### C10. FX: pick the rate of the quantity's own date (medium)

The notes mix USDTRY 46.2878 (TEİAŞ June 2026 parameter) and 49.774 (2026-11-01). Rule: **convert a dated quantity at the rate of its date.**

| Statement | Used | Correct | Where |
|---|---:|---:|---|
| 4,500 TL DAM cap today | \$97 at 46.29 | **\$90.41** | Note 13, several places |
| KÜPST 170 TL, today's formula | \$3.67 | **\$3.42** | Note 13 |
| PJM rate as a multiple of KÜPST | About 850 | **About 917** | Note 13 |
| June 2026 capacity list per MWh | \$0.72 at 49.77 | **\$0.78** at June's rate | Note 15 |
| PJM household against that | About 37× | **About 34×** | Note 15 |

Note 13's other June figures are correct at 46.2878. The 28 TWh in the last two rows remains an assumption.

### C11. 2026/27 IRM: 19.1% or 18.6% (medium)

The notes disagree, and each copied PJM correctly: note 13 from the 2028/29 report's Table 2 (18.6%), note 15 from the 2026/27 report (19.1%). The 2026/27 report says target reserve margin 19.1% and FPR 0.917, and the 2027/28 report says "IRM increased from 19.1%" **[P]**. Use **19.1% and FPR 0.917** for that auction. PJM's later 18.6% is unexplained in what I read. Add a footnote to note 13's table.

### C12. Turkish imbalance shorthand drops two branches (medium)

Note 14 Calculation 29 and note 16's family table write the short price as max(PTF, SMF) × (1 + k). The baseline's eq. (17) is **[P]**:

$$\text{neg}=\begin{cases}AFL\times1.05\times(1+k)&\max(NPTF,SMF_N)=AFL\\ \max(V,NPTF,SMF_N)\times(1+k)&\text{otherwise}\end{cases}$$

- At the ceiling the wedge is 11.3% of AFL, not "3% or 6%": 4,500 × 1.05 × 1.06 = **5,008.50** TL/MWh, the baseline's own row.
- Note 14's conclusion that a position left to imbalance loses still holds, since these branches only worsen it.
- V is 100 TL/MWh from 2026-11-01.

### C13. Heating oil heat content (medium)

Note 16 uses 0.1387 MMBtu/gal from memory. EIA's own factors imply 22.45 / 163.45 = **0.13735 MMBtu/gal** **[P, L]**. At \$4.66/gal: oil \$33.93/MMBtu (not 33.60), switch price \$50.01 against oil steam (not 49.53), \$63.71 against an oil CT (not 63.09). Note 16's 117 lb/MMBtu is also memory: EIA's 116.65 gives \$1.305/MMBtu against the derived \$1.310.

### C14. FERC interest rate: the formula gives 6.75%, not an assumed 7.5% (medium)

Note 16's capacity release example assumes 7.5%, and note 15 calls the rate unread. Under 18 CFR 35.19a(a)(2)(iii) the Q4 2026 rate is the mean prime rate of June, July and August 2026 = **6.75%** **[P, L]**. FERC's page refused access, so this is computed, not read from FERC.

| Bid | PV at 7.5% | PV at 6.75% |
|---|---:|---:|
| A | \$2,229,997 | \$2,233,464 |
| B | \$2,046,480 | \$2,048,075 |
| C | \$1,873,197 | \$1,876,110 |

The winner does not change.

### C15. Other corrections (medium to low)

| # | Note | Says | Correct |
|---|---|---|---|
| a | 15 Takeaway | Non-wind and solar credits for "projects starting through 2033" | 100% through 2033, then 75% for 2034, 50% for 2035, 0% after. Calculation 12 has this right **[P]** |
| b | 13, 15 | Final price taken as BRA price | Load pays the **Final Zonal Capacity Price**, not posted until after the Third Incremental Auction. 2028/29 fields read "TBD" **[P]** |
| c | 15 Calc 7 | Scaling factor 1.02 | Illustrative. Real 2028/29 factors are 0.8844 to 0.9316 in the three zones I tested. A value above 1 overstates a bill, see G1 |
| d | 14 Calc 8 | $JOA_h$: "market-to-market value" | Only the **day-ahead** JOA value enters. The real-time value goes to balancing congestion, M28 §8.4.2 and §8.4.5 **[P]** |
| e | 13 Calc 1.6 | LDA as a hard floor | Clearing uses VRR "Curve(s)", and each modeled LDA has its own. A hard floor can over-clear local MW. With the note's inputs and a local curve where the last 50 MW is worth \$25, local clearing falls from 450 to 400 MW at the same \$150 + \$30 prices **[L]**. Illustrative only |
| f | 14 Calc 4 | Awards b1 650, b2 0 | **Not unique.** b1 400, b2 500 gives the same value \$29,300, revenue \$28,500 and all prices **[L]**. Report prices, not awards, from a degenerate example |
| g | 16 Calc 5.1 | Capacity shadow 0.2805 Oct, 0.5128 Nov | Degenerate. Oct is [0.2795, 0.3309], Nov is [0.4624, 0.5128], by direction of the step. Only the total for raising all months, **0.7933**, is robust **[L]** |
| h | 14 Calc 19 | Extrinsic "\$2.67 undiscounted" | Mixes a discounted value with an undiscounted intrinsic. PV basis **\$2.74**; undiscounted **\$2.80** **[L]** |
| i | 16 Calc 6.2 | Price rose 34.05 | **34.07** (80.69 − 46.62). The 10.61 ratio was right |
| j | 14 Calc 16 | $e_g\times A$ with 0.053 t/MMBtu | 0.053 is **metric**. RGGI prices short tons, so use 0.0583 short ton/MMBtu or the adder is 10% low |
| k | 16 Calc 4.4 | Ladder starts at Critical Day One | Add **Action Alert, \$0.2198/Dth**, TGP Art. X §3.4 **[P]** |
| l | 16 Calc 1.1 | Evening row "Not read" | 6:15 p.m. received, 6:30 p.m. quick response, 8:30 p.m. confirmations, TGP GT&C Art. IV **[P]** |
| m | 15 Calc 6 | 4CP sum | §25.192(d) excludes coincident demand "attributable to wholesale storage load" **[P]** |
| n | 14 Calc 12 | "Impossible" max values | **Explained:** RTO Deviation Max of 0.020 and 0.017 equal the Canceled Resources row, so the IMM's column is a print error. The averages are arithmetically consistent **[P]** |
| o | 14 Calc 12 | \$3.12 as the hurdle | It is a simple mean of daily rates, and the money is concentrated: January 2026 holds \$91.0m of the \$144.5m in H1 LOC credits (Table 4-6, PDF p. 13). A typical day is likely lower. The LOC maximum quoted here before is out, for the reason in row n. The sum also omits the Dispatch Differential LOC rate, 0.002 on average, which virtuals do not pay: M28 §5.3.6 charges it to real-time load and exports **[P]** |

### Cross-file definitions

| Item | Finding |
|---|---|
| CfD sign | Note 14's $CFD$ is positive when the developer **pays**. Baseline YEKBED is positive when the plant **receives**. Same economics, opposite sign. Do not reuse one function for both |
| FTR sign | $C_d-C_r$ is consistent across PJM, MISO and ISO-NE. NYISO's published congestion component is reversed, as note 14 says |
| Point-to-point divisor | Not one rule. H-26 divides by 1CP NSPL (line 15, 23,710 MW) **[P]**, while FE South's filing uses 7,677.0 MW for point-to-point against 8,937.6 MW for network. Notes 15 Calc 2 and Calc 5 are each right for their template |
| Efficiency | Note 14's $3,412/(HR\times1000)$ and note 16's $3.412/HR$ are identical |
| Gas CO₂ | Use EIA's 116.65 lb/MMBtu everywhere |
| Hub hours | HE convention is consistent. PJM on-peak HE08 to HE23 in notes 14 and 16 |

## Could not confirm

Nothing below should be relied on without a further check. All access results are from 2026-11-01.

| Item | Why | Effect |
|---|---|---|
| **Which Net CONE sets PJM's penalty rate after 2025/26** | Tariff §10A(e) says "for the LDA"; M18 §8.4A and §9.1.10 say RTO. The tariff outranks the manual, and the manual's revision note calls its text a correction. **Settled 2026-12-28:** RTO from 2026/27, accepted in 190 FERC ¶ 61,088, ER25-682, 2025-02-14 **[P]** | 2028/29: RTO \$3,130.45/MWh; ComEd \$5,544.74; DOM \$1,644.34 **[L]**. Large |
| ISO-NE \$3,500 against the FCM page's 9,337 | Filing that set it not read. Rule text is clear | See C1 |
| FERC acceptance of ER26-3379, the EL25-106 order, ER26-1556, and ER26-3515 (IRAS) | `ferc.gov` 403; PJM Inside Lines search 403 | Status only |
| Whether PJM reposts 2029/30 curves with FRR subtracted | Not determinable before posting | See C2 |
| PJM's 18.6% IRM for 2026/27 | No explanation found | See C11 |
| 12CP adoption | Texas Register issues of 10-16 and 10-30 show none; 10-02, 10-09 and 10-23 returned 403. **Update 2026-12-28:** [T&D World](https://www.tdworld.com/policy/news/55426106/puct-enacts-new-ercot-large-load-transmission-cost-rules-raising-btm-flexibility-concerns-ahead-2028-demand-surge) reports that the PUCT adopted 12CP on 2026-12-17 **[S]**. No official text was found on ercot.com on 2026-12-28, and the Texas Register issues of 12-18 and 12-25 did not carry it | PUCT order not read |
| Henry Hub final settlement method | CME Rule 220 and procedures 403. VWAP of the last 30 minutes remains memory **[S]** | Anchor of gas settlement |
| Inside FERC, Gas Daily and NGI index methods | Not retested; earlier refusals stand | Formulas remain "assumed form" |
| ERCOT Protocols §7, CRR and PTP settlement | 403 | Monitor and summaries only |
| CAISO CRR, convergence bids, EDAM | DNS failure | Unread |
| California RA: slice-of-day rules, penalties, RAAIM | CPUC DNS failure | Note 13 Calc 3.6 stays a sketch |
| NYISO manuals, Summer 2026 curve, peaker derating | DNS failure. Tariff points confirmed | Partial |
| SPP deficiency formula | Attachment AA not read. PRM 16% summer, 36% winter, is **[S]** via NERC 2025 LTRA, which adds 17% and 38% for 2029. **Read 2026-12-28:** [§14.2](https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/17057.pdf) and [§13](https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/17056.pdf), CONE \$139.85/kW-yr. The 16% and 36% are base PRMs; the accredited ones are 7.06% and 15.28% **[P]** | Closed; see note 13, Calculation 3.7 |
| TC-3 Refund end date | Not stated in the sections read. **Read 2026-12-28:** zero for every class since 2026-04-30, [2026-11-06 edition](https://www.aeptexas.com/lib/docs/ratesandtariffs/Texas/AEP_TEXAS_TARIFF_Eff_Nov_6-2026-TC3.pdf), §6.1.1.2.1.1 **[P]** | Closed; \$1.80 on a 1,000 kWh bill no longer applies |
| ISO-NE's 5/60 in the score | The rule says output "during the interval" and pays in \$/MWh. 5/60 follows, but is not printed | Used as in note 13 |
| 2028/29 PJM CC rating of 0.78 | Not re-read | Affects a 4.0× comparison |
| Lazard's printed values, National Grid rates, SNG and EPNG beyond the rows above | Not re-read. Arithmetic rerun only | Open |
| CARB redline digits (100.60, 105.76, 81.00) | **Read 2026-12-28** in [CARB's clean text](https://ww2.arb.ca.gov/sites/default/files/2025-08/2025_lcfs_fro_oal-approved_unofficial_08112025.pdf), Table 7-1. All three match, but 81.00 is a default. The grid CI for 2026 is 65.07 ([CARB, 2026-03-17](https://ww2.arb.ca.gov/sites/default/files/classic/fuels/lcfs/fuelpathways/comments/2026_elec_update.pdf)) | Closed; note 15 corrected |
| Kirk, Margrabe and Turnbull-Wakeman papers | Not opened. Checked by Monte Carlo only | Low |
| Payers of the Dispatch Differential LOC rate | Table 4-14 silent | About \$0.002/MWh |
| H-26 Attachment 3 true-up interest | Not read. Regulation applies, see G5 | Low |

## Examples rerun

All with code written for this audit. Scripts are in the session scratchpad at `/private/tmp/claude-501/-Users-egecanaktan-github-repositories-USA-Energy-Market/0c693983-7925-4d25-98a9-df3d0f82a142/scratchpad/vb/scripts/`, which is not permanent.

| Note | Arithmetic checks | Match | Mismatches |
|---|---:|---:|---|
| 13 | 175 | 174 | Area 2: 222,000 × 1.02624 is 227,825, printed 227,824. The factor is truncated; the posted value is right |
| 14 | 105 | 105 | None in the checks. Printed-value flag C15h |
| 15 | 141 | 141 | None in the checks. Logic flags C5, C7, C9 |
| 16 | 105 | 105 | None in the checks. Typo C15i |

### Optimization examples

Each was re-solved by a second route. Duals were confirmed by finite difference on the right-hand side (step 0.001 unless stated).

| Example | Method | Result | Note | Verdict |
|---|---|---|---:|---|
| 13 Calc 1.6 RPM LP | Dual simplex + FD | λ 150.00, μ 30.00, cleared 450 + 950 | Same | Match. See C15e on form |
| 13 Calc 3.2 PRA LP | Node balance with a free transfer + FD | North 120, South 200, shadow 80 | Same | Match |
| 13 Calc 3.6 slice of day | Own LP with cyclic state of charge | Buy 434.32, battery worth 94.12 MW, discharge hours 18 to 20 | Same | Match |
| 14 Calc 1 LMP | **B-theta form, no PTDF** | LMP 20, 40, 60; μ 60; CR \$30,000 | Same | Match |
| 14 Calc 3 SFT | Direct flows | 500, 550, 500 on A→C; post-contingency 900 | Same | Match |
| 14 Calc 4 auction | LP + FD + uniqueness test | μ 57, prices 38, 19, 19, −19, 38, revenue \$28,500 | Same | Prices match. **Awards not unique**, C15f |
| 14 Calc 5 ARR | KKT in closed form | PJM 50, 100; MISO 40, 120 | Same | Match |
| 14 Calc 7 outage | Same model, limit 400 | g 300, 600; LMP unchanged; CR \$24,000 | Same | Match |
| 14 Calc 18 commitment | **Dynamic programming, not MILP** | \$25,303; on HE7 to HE21; no-friction \$59,105; evening \$24,515 | Same | Match. Also holds if minimum run is enforced at day end |
| 15 Calc 11 battery | Interior point, own sparse build | \$0.03, import 0.68, export 6.69, discharge 12.82 | Same | Match |
| 16 Calc 5.1 storage | Own sparse LP + FD | \$1,076,868; every monthly row matches | Same | Match. Duals: C15g |
| 16 Calc 5.2 rolling | Own simulation, seed 777, 1,500 pairs | \$1,154,933, s.e. \$11,345 | \$1,159,038, s.e. \$8,106 | Agree, −0.29 joint s.e. |
| 16 Calc 6.4 dispatch | **Merit walk, no LP** | All 8 load cases match, including 185.68 and 443.64 | Same | Match. Oil cost silently includes a \$1.80 adder not stated in the note's text |
| 16 two-bus | Hand balance | W 11.38, E 45.89 | Same | Match |

### Option and simulation checks

| Example | Mine | Note |
|---|---:|---:|
| Kirk spark option | 6.3696; Monte Carlo 6.3677 (2M draws) | 6.37; 6.36 |
| Black-76 call, put | 5.84, 12.70 | Same |
| Average-price option, moment match | 8.92, σ 0.5708 | Same |
| Average-price option, Monte Carlo (200k) | 8.965, s.e. 0.046 | 8.85. Both within sampling error of 8.92 |
| Margrabe, Kirk storage | 1.3561, 1.3198 | Same |
| Lazard wind | 36.69; −2.28; 18.45; 40.97; 9.50; 25.19 | Same |
| ATB closed form | 51.77; 37.28; 32.45; 30.71; 55.05 | Same |

## Gaps filled

Calculations someone reproducing a price or settlement statement still needs. Each has a formula, a source and a run example. Code is at the end of this section.

### G1. PJM load side: from a customer's ticket to dollars

**Produces.** The daily capacity charge an LSE pays, on real factors. Notes 13 and 15 used illustrative factors.

$$LAOPL_z=ZLA_z\times\frac{ZWNSP_z}{ZPLDY_z-ZLA_z},\qquad AdjZWNSP_z=ZWNSP_z+LAOPL_z$$

$$BaseSF_z=\frac{BaseZonalUCAPOblig_z}{AdjZWNSP_z\times FPR},\qquad FinalSF_z=\frac{FinalZonalUCAPOblig_z}{AdjZWNSP_z\times FPR}$$

$$FinalZonalUCAPOblig_z=\frac{ZonalFinalPeak_z}{RTOFinalPeak}\times\left(\sum BuyBidsCleared-\sum SellOffersCleared\right)$$

$$DailyUCAP_{LSE}=OPL_{LSE}\times FinalSF_z\times FPR,\qquad LRC_{LSE}=DailyUCAP_{LSE}\times FZCP_z$$

$ZWNSP$: zonal weather-normalized summer peak, MW. $ZLA$: zonal load adjustment, MW. $ZPLDY$: zonal forecast for the delivery year, MW. $LAOPL$: the load adjustment scaled to the prior summer, MW. $OPL$: obligation peak load, MW. $FZCP$: Final Zonal Capacity Price, \$/MW-day.

**Prices.** After each incremental auction, the zonal price is the sum of the cleared-MW weighted average marginal value, the weighted average Locational Price Adder, and any make-whole adjustment. Final prices come after the Third Incremental Auction. The net cost after rights is $FZCP_z$ less the Final Zonal CTR Credit Rate, where

$$FinalZonalCTRCreditRate_z=\frac{FinalZonalEconomicValueOfCTRs_{LSEs}}{FinalZonalUCAPOblig_z}$$

**Source.** Manual 18 Rev. 63 §5.9.1, §5.9.2, §7.2.3, §7.3, §7.3.2, §7.3.3, §9.2.1 **[P]**.

**Worked example, real 2028/29 BRA file [L].** `2028/29 BRA results`, sheet `BRA Load Pricing Results`. All three factors reproduce to four decimals:

| Zone | ZWNSP | ZPLDY | ZLA | AdjZWNSP | SF, mine | Posted | \$/PLC-MW-day | \$/PLC-MW-yr |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| COMED | 19,090 | 20,141 | 1,663 | 20,808.1 | 0.9224 | 0.9224 | 281.82 | 102,864 |
| DOM | 22,700 | 28,023 | 6,956 | 30,195.2 | 0.8844 | 0.8844 | 270.21 | 98,626 |
| ATSI | 12,390 | 12,411 | 299 | 12,695.9 | 0.9316 | 0.9316 | 284.62 | 103,886 |

A 2.5 kW household ticket at the 2028/29 price is \$246.57 a year in DOM and \$257.16 in COMED, before final price changes. DOM's factor is lowest of the three because its adjusted peak exceeds its delivery-year forecast by the most (1.0775 times, against 1.0331 for COMED). Linking that to data center load is my reading of the large 6,956 MW adjustment, not a PJM statement.

**Published data.** BRA results workbook, sheets `BRA Load Pricing Results` and `BRA CTRs`. `Pricing Points` lists `AEP_FZonal` as TBD for 2028/29.

**Turkish counterpart.** None. Capacity cost enters the transmission tariff, with no customer ticket (baseline section 8).

### G2. ISO-NE performance settlement, end to end

**Source.** Market Rule 1 III.13.7.2.3 to III.13.7.4, stamped 10/1/26 **[P]**.

$$BR_t=\min\left(\frac{Load_t+ResReq_t}{\sum CSO},\,1\right),\qquad Score_{r,t}=Act_{r,t}-BR_t\times\max(CSO_r,0)$$

$$CPP_{r,t}=Score_{r,t}\times PPR,\qquad Monthly_r=Base_r+\sum_t CPP_{r,t}\quad\text{subject to the limits}$$

$$\text{Monthly limit}=FCA_{sp}\times CSO_r,\qquad\text{Annual limit: C3}$$

Limits exclude performance above the resource's own CSO. Scores are in MWh once multiplied by the interval length, 5/60 h. $PPR$ = \$3,500/MWh.

**Deficiency (III.13.7.4).**
- (a) Net positive payments, not caused by stop-loss: charged in proportion to each resource's positive score for the month.
- (b) Net negative: excess credited in proportion to CSO, excluding Energy Efficiency, with a credit reduced by any amount a stopped-out resource avoided.
- (c) Deficiency caused by stop-loss: charged to resources not at their limit, in proportion to CSO.

**System-Backed Export Charge, missing from note 13.**

$$NetSBE^{gen}=\min(Output+RQS-Export_{gen},\,0),\qquad NetSBE^{other}=\min(Purchases-Sales,\,0)$$

$$Charge=NetSBE\times PPR$$

$RQS$: Reserve Quantity For Settlement, MW. The charge is negative, and it is not treated as a Capacity Performance Payment.

**Worked example [L], illustrative.** 150 MW export against 100 MW output and 20 MW reserve: net −30 MW. For one interval, taking 5/60 as above: −30 × 5/60 × 3,500 = **−\$8,750**. Performance figures are in C1 and limits in C3.

**Published data.** ISO Express scarcity summaries. Rate: the tariff, not the FCM page, until ISO-NE aligns them.

**Turkish counterpart.** KÜPST is the nearest, every hour and without a transfer to over-performers (baseline section 6).

### G3. ERCOT Peaker Net Margin

Formula in C8. **Worked example [L], illustrative.** Gas \$3.20 gives POC \$32/MWh. Four 15-minute intervals at \$5,000, \$2,500, \$60 and \$25:

$$(4968+2468+28+0)\times0.25=1{,}866\ \$/\text{MW}$$

The fourth interval is below POC, so it adds nothing. At \$5,000 and this gas price, reaching \$315,000/MW takes **63.4 hours**, or 254 intervals.

**Published data.** ERCOT must post the value daily, §25.509. Its site returned 403 to me. **Turkish counterpart:** the DAM cap rule counts hours at the cap, not cumulative rent (baseline section 10), and is suspended.

### G4. Demand-billed commercial delivery bill

**Produces.** The monthly wires bill of a demand-metered commercial customer. Note 15's Texas bill is residential, so it never reaches kW determinants, ratchets or power factor.

$$kW^{PF}=\frac{kW\times0.95}{PF}\ \ (PF<0.95),\qquad kW^{R}=\max\left(kW^{PF}_{NCP},\ 0.8\times\max_{11\ mo}kW_{NCP}\right)$$

$$Bill=F+7.148\,kW^{PF}_{NCP}+6.232736\,kW^{PF}_{4CP}+(0.735577+0.17253)\,kW^{PF}_{NCP}+0.000743\,E+(0.347697-0.016619)\,kW^{R}$$

$F$ = \$2.28 customer + \$19.72 metering. $kW_{NCP}$: maximum 15-minute demand in the month. $kW_{4CP}$: average of the customer's 15-minute demands at the four ERCOT summer peaks of the previous year, fixed for the calendar year, for premises at or above 700 kW NCP. $E$: kWh. $PF$: power factor.

**Source.** AEP Texas tariff, §6.1.1.1.3, Riders TCRF, DCRF, EECRF, SRC, ADFIT, Mobile TEEE, and the power factor clause; bundle effective 2026-09-29 **[P]**. The 80% ratchet applies to TC, NDC, SRC and ADFIT riders by the schedule's own text. Distribution uses NCP.

**Worked example [L], real rates, illustrative load.** Former Central area, Secondary above 10 kW, 1,000 kW NCP, 700 kW 4CP, 365,000 kWh, PF 0.90, prior 11-month high 1,400 kW, non-June month:

| Line | Determinant | \$ |
|---|---:|---:|
| Customer and metering | | 22.00 |
| Distribution | 1,055.56 kW | 7,545.11 |
| TCRF | 738.89 kW | 4,605.30 |
| DCRF | 1,055.56 kW | 776.44 |
| Mobile TEEE | 1,055.56 kW | 182.11 |
| EECRF | 365,000 kWh | 271.19 |
| SRC | 1,120 kW | 389.42 |
| ADFIT | 1,120 kW | −18.61 |
| **Total** | | **13,772.97** |

- That is 3.773¢/kWh before energy.
- The TC-3 Refund (−\$0.574924/kW on 1,120 kW) does not lower this bill: it has been zero since 2026-04-30. Corrected 2026-12-28; this line gave \$13,129.06 with the refund.
- Correcting PF to 0.95 saves **\$689.95** a month. The ratchet sits above current demand here, so SRC and ADFIT do not move.

**Published data.** Utility tariff books. **Turkish counterpart:** I found no customer-level 4CP-style charge. Check whether reaktif enerji rules cover the power factor case, which I did not read.

### G5. FERC interest on true-ups and refunds

$$r_q=\frac{1}{3}\sum_{m\in\{-4,-3,-2\}}Prime_m,\qquad B_T=B_0\left(1+\frac{r}{4}\right)^{4T}$$

$r_q$: rate for quarter $q$, the mean of prime in the fourth, third and second months before the quarter's first month, to 0.01%. Compounded quarterly. $B$: balance, \$.

**Source.** 18 CFR 35.19a(a)(2)(iii)(A), (B) **[P]**. Prime: FRED `MPRIME` **[L]**.

**Worked example [L].** Q4 2026: (6.75 + 6.75 + 6.75) / 3 = 6.75%. Note 15's under-recovery of 4.00 over two years at a flat 6.75% is 4.00 × (1 + 0.0675/4)⁸ = **4.573**, against 4.558 with annual compounding. Rates change by quarter, so a real run compounds each quarter at its own rate. Q1 2027 uses September to November; September is already 6.87.

**Turkish counterpart.** GDDK corrections reach back up to 12 periods as invoice items (baseline). I did not check their interest treatment.

### G6. ISO-NE capacity charge to load

$$Charge_{LSE,z}=CLO_{LSE,z}\times\frac{ZoneFCACosts_z}{ZCO_z},\qquad ZoneFCACosts_z=TotalFCACosts\times\frac{ZCO_z\times CCP_z}{\sum_k ZCO_k\times CCP_k}$$

$$ZCO_z=\left(\sum CSO+HQICC\right)\times\frac{\text{LSE coincident contributions in }z}{\text{system peak contributions}}$$

$CLO$: Capacity Load Obligation, kW. $ZCO$: Zonal Capacity Obligation, kW. $CCP$: Capacity Clearing Price, \$/kW-month. $HQICC$: Hydro-Québec Interconnection Capability Credits, kW. The result is divided by days in the month for daily settlement. Peak contributions come from the calendar year one year before the period, for periods from 2022-06-01.

**Source.** Market Rule 1 III.13.7.5.1.1, III.13.7.5.1.1.1, III.13.7.5.2 **[P]**.

**Worked example [L], real FCA 18 totals, one zone, FCA charge only.** Costs: 31,556,000 kW × \$3.58 = \$112.97m a month. $ZCO$ = 31,556 + 1,041 = 32,597 MW. A 1,000 MW CLO pays \$3.466m a month, or **\$3.466/kW-month**. It is below \$3.58 because HQICC enters the divisor and not the cost. Reconfiguration and other adjustments are ignored.

**Turkish counterpart.** None. See G1.

### G7. PJM Non-Curtailment revenue allocation

$$Pool=\sum_iShort_i^{+}\times0.5\times Rate,\qquad ToOverperformers=\min\left(\frac{\sum|Short^{-}|}{\sum Short^{+}},1\right)\times Pool$$

The first share is prorated on negative shortfalls. The rest goes pro rata to LSEs charged a Locational Reliability Charge that day. Invoiced within three calendar months.

**Source.** OATT Att. DD §10B(c), (d), stamped 6/27/2026, ER26-2319-000 **[P]**.

**Worked example [L], illustrative.** Rate \$260.87/MW-interval. Positive shortfalls 100 MW, negative 40 MW. Pool \$13,043.50. Over-performers \$5,217.40. LSEs \$7,826.10.

### Still missing after this audit

These need sources that were closed to me, or more time than this pass allowed:
- PJM: Third Incremental Auction prices and final scaling factors for 2026/27 and 2027/28; RPM make-whole in a real auction; FRR obligation arithmetic by entity.
- ERCOT: CRR target payments, PTP option refunds, the ASDC tables.
- CAISO: CRR allocation, convergence bid settlement, Transmission Access Charge.
- MISO and SPP: Schedule 26 family, Highway/Byway, Attachment AA deficiency dollars.
- NYISO: TSC, NTAC, Locality requirements.
- Gas: Henry Hub final settlement, a real pipeline cash-out posting, intrastate tariffs.

### Code for the gap examples

Runs with plain Python 3. Output matches the figures above.

```python
# G1 zonal scaling, real 2028/29 inputs
FPR = .9401
for z, w, f, la, ob in [("COMED", 19090, 20141, 1663, 18043.4192), ("DOM", 22700, 28023, 6956, 25104.5497), ("ATSI", 12390, 12411, 299, 11118.4586)]:
    adj = w + la * w / (f - la)
    sf = ob / (FPR * adj)
    print(z, round(adj, 1), round(sf, 4), round(sf * FPR * 325, 2), round(sf * FPR * 325 * 365))
print("households", round(.0025 * .8844 * FPR * 325 * 365, 2), round(.0025 * .9224 * FPR * 325 * 365, 2))
# C1, C3, G2 ISO-NE at $3,500
PPR, br = 3500., (23000 + 2300) / 28000
for cso, act in [(400, 0), (300, 300), (0, 50)]:
    print("pay", round((act - br * cso) * 5 / 60 * PPR))
a2 = 24 * (-br * 400) * 5 / 60 * PPR
print("2h", round(a2), "month", round(400000 * 3.58 + a2), "hours", round(3.58 * 12000 / (.9 * PPR), 2), "eff", round(PPR * 1500 / 3180, 1))
cp, sp = 3.58, 14.525
print("annual", round(400000 * (3 * (cp - sp) - 12 * cp)), "net", round(400000 * 3 * (cp - sp)))
print("export charge", -30 * 5 / 60 * PPR)
# G3 PNM, 16 TAC 25.509
poc = 10 * 3.2
print("PNM", sum(max(p - poc, 0) * 15 / 60 for p in (5000, 2500, 60, 25)), "hours to 315k", round(315000 / (5000 - poc), 1))


# G4 AEP Texas demand bill
def bill(ncp, cp4, kwh, pf, high):
    k = .95 / pf if pf < .95 else 1
    p, c = ncp * k, cp4 * k
    r = max(p, .8 * high)
    return 22 + 7.148 * p + 6.232736 * c + (.735577 + .17253) * p + .000743 * kwh + (.347697 - .016619) * r, r


t, r = bill(1000, 700, 365000, .90, 1400)
print("bill", round(t, 2), "with TC-3", round(t - .574924 * r, 2), "PF .95", round(bill(1000, 700, 365000, .95, 1400)[0], 2))
# C4 residential
v = .032966 + .017194 + .001101 + .00366 + .001217 - .00007 + .00083
print("res", round(v, 6), round(3.24 + 1000 * v, 2), round(3.24 + 1000 * (v - .001801), 2))
# G5 interest, G6 load charge, G7 allocation
print("true-up", round(4 * (1 + .0675 / 4) ** 8, 3), round(4 * 1.0675 ** 2, 3))
print("CLO", round(31556000 * 3.58 / 32597000, 3))
pool = 100 * .5 * 260.87
print("NCC", round(pool, 2), round(.4 * pool, 2), round(.6 * pool, 2))
# C2 FRR-adjusted 2029/30 points (mine, not posted)
cone, e = 233111 / 365, 137559 / 365
p1 = (1.15 * cone - .75 * e) / .76
rr = 158712.4 - 10932.904
q1, q2, q3 = .99 * rr, 1.015 * rr, 1.06 * rr
cap, flo = 256.75 / .76, 138.25 / .76
print("FRR adj", round(rr, 1), round(q1 + (p1 - cap) / (p1 / 2) * (q2 - q1), 1), round(q2, 1), round(q2 + (p1 / 2 - flo) / (p1 / 2) * (q3 - q2), 1), round(q3, 1), round(rr * cap * 365 / 1e9, 2))
# C5 12CP rate, C14 rate, Could-not-confirm penalty rates
r12 = 5.956038 * 75000 / 62000
print("12CP", round(r12, 3), round(51330 * r12 * 12 / 1e6, 2), round(100000 * r12 * 12 / 1e6, 2))
print("NPCR", round(257.297 * 365 / 30, 2), round(455.732 * 365 / 30, 2), round(135.151 * 365 / 30, 2))
```
