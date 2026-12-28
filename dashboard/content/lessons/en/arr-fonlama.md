---
id: arr-fonlama
track: ftr
title: "ARRs and underfunding: who bears the shortfall?"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: [ftr-getirisi]
source_metadata_lang: tr
sources:
  - title: "PJM Manual 06: Financial Transmission Rights, Rev. 35, effective 2026-09-24"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf"
    section: "§2.2 ARR Target Allocation; §4.2-4.5 tahsis aşamaları, oranlama, s.30; §6.1 self-scheduling; §8.2, §8.4, §8.5 fonlama"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105, effective 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§8.4.1-8.4.6, s.96-100 FTR kredileri; §16.4, s.137-138 ARR gelir testi; §17.1, s.139-140 ARR kredileri"
  - title: "Monitoring Analytics, PJM State of the Market Q2 2026, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf"
    section: "Table 13-10, s.975 (ARR hedefleri ve residual ARR); Table 13-46, 13-47, 13-48; s.961, s.1015; 2024/25 ve 2025/26 planlama dönemleri"
  - title: "Monitoring Analytics, PJM State of the Market Q3 2026, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec13.pdf"
    section: "Table 13-47; 2025/26 ve 2026/27'nin ilk dört ayı"
  - title: "PJM FTR sayfası ve 2026/27 Annual FTR Auction dosyaları"
    url: "https://www.pjm.com/markets-and-operations/ftr"
    section: "Round 1-4 sonuçları, Obligation Nodal Prices; 2026-12-28'de okundu"
  - title: "PJM 2026/27 NSPL ve ARR kredileri, bölge bazında"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/ftr/annual-ftr-auction/2026-2027/2026-2027-nspl-arr-credits-zonal.xlsx"
    section: "Zone Name, NSPL MW, ARR Credit $ alanları ve dipnotlar; 2026-12-28'de okundu"
  - title: "PJM Market Operations Report, 2026-10-28"
    url: "https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf"
    section: "Slayt 48: Eylül 2026 FTR funding"
  - title: "MISO BPM-004: FTR and ARR, r29, effective 2026-07-31"
    url: "https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip"
    section: "§6.1, §6.2, Appendix B §8.1.3"
  - title: "MISO BPM-005, MS-OP-029 r61, effective 2026-11-11"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "C.1, C.3, C.5, C.7, C.8, s.140-170: FTR_HR_ALC, FTR_MN_ALC, FTR_YR_ALC, FTR_FFG, FTR_GUL"
  - title: "Potomac Economics, 2025 State of the Market Report for MISO"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf"
    section: "s.53; Figure 28"
  - title: "NYISO OATT, Attachment N"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf"
    section: "§20.2.1 Formula N-1; §20.2.4.1 Formula N-5, N-6, N-7; §20.2.4.2.2; §20.2.5 Formula N-15; §20.3 (sayfa tarihi 2018-09-19)"
  - title: "NYISO LBMP eğitim sunumu, dosya tarihi 2026-10-06"
    url: "https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6"
    section: "s. 8 ve 32: LBMP = Energy + Loss - Congestion. 2026-12-28'de ayrı bir oturumda okundu"
  - title: "EIA: NYISO saatlik day-ahead bölge fiyatları, 2025"
    url: "https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv"
    section: "Congestion işaretinin sınaması, 11 bölge, 2024 dosyasıyla birlikte 2024-01-01 ile 2025-06-24 arası. Gerçek zaman: nyiso_lmp_rt_5min_zones_2025Q1 ve 2025Q2"
  - title: "Potomac Economics, 2025 NYISO State of the Market Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "s.162: 2025 congestion surplus ve shortfall dağıtımı"
  - title: "ISO-NE Market Rule 1, Section III"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.5.2.5, III.5.2.6"
  - title: "ISO-NE Market Rule 1, Appendix C: Auction Revenue Rights"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_c.pdf"
    section: "III.C.1, III.C.2.2, III.C.3"
  - title: "ISO-NE Internal Market Monitor, 2025 Annual Markets Report"
    url: "https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf"
    section: "§9.2.2, s.193-194: FTR fonlaması"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "s.65-69; Figure 43"
  - title: "SPP MMU 2025 Annual State of the Market Report"
    url: "https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf"
    section: "s.152-153, s.181-183: TCR ve ARR funding"
  - title: "SPP Integrated Marketplace Protocols, Rev. 121, 2026-11-03"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§5, §5.1, s.257-262: ARR ve TCR süreci"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.6.14-18, s.155-172"
  - title: "W. Hogan, Financial Transmission Right Formulations, 2002"
    url: "https://belfercenter.org/sites/default/files/pantheon_files/files/publication/Financial%20Transmission%20Right%20Forumulations.pdf"
    section: "s.28, denklem 13"
  - title: "D.C. Circuit, Case 17-1101 memorandum, 2018-06-12"
    url: "https://media.cadc.uscourts.gov/judgments/docs/2018/06/17-1101-1735492.pdf"
    section: "Balancing congestion'ın FTR fonlamasından çıkarılması"
quiz:
  - q: "In PJM a line's limit is 80 MW. There are two ARR requests of 300 MW each, with effects on the line of 0.40 and 0.20. How many MW does each request receive after proration?"
    choices: ["100 MW and 200 MW", "150 MW and 150 MW", "133.33 MW and 66.67 MW", "80 MW and 80 MW"]
    answer: 0
    why: "The formula is F × (R/ΣR) × (1/e). 80 × 0.5 / 0.40 = 100 MW and 80 × 0.5 / 0.20 = 200 MW. Each puts 40 MW of flow on the line, 80 MW in total. PJM splits the line's capability by share of requested MW, then divides by the effect to get MW. So the request that loads the line less gets more MW. 150 and 150 would put 90 MW on the line, over the limit."
  - q: "In one PJM hour, day-ahead congestion revenue is 30,000 dollars. Net targets are +30,000, +20,000 and −5,000 dollars. The day-ahead JOA value is zero. What credit does the participant with the +20,000 dollar target receive for that hour?"
    choices: ["10,000 dollars", "12,000 dollars", "14,000 dollars", "20,000 dollars"]
    answer: 2
    why: "A negative target brings money into the pool: A = 30,000 − (−5,000) = 35,000 dollars. Positive targets total 50,000 dollars, so ρ = 0.70 and the credit is 20,000 × 0.70 = 14,000 dollars. 12,000 dollars forgets to add the negative target to the pool. 10,000 dollars subtracts it from the pool, which flips its sign."
  - q: "A PJM LSE holds an ARR. It did not self-schedule and took the ARR credit. Halfway through the planning year, congestion on its path turns out twice as high as expected. What happens?"
    choices: ["The ARR credit doubles too, because an ARR pays congestion", "The ARR target does not change, because it comes from the auction price. The increase goes to the target of whoever bought the FTR on this path. The LSE gets an indirect share only if there is a year-end surplus", "The LSE can cancel its ARR and switch to an FTR", "The congestion that load pays stays the same"]
    answer: 1
    why: "An ARR is a right to auction revenue, not to congestion. Its target is fixed by the formula q/R × Σ(price difference) once the auction closes. Protection against rising congestion belongs to whoever holds the FTR. In PJM in 2025/26, ARRs and self-scheduled FTRs offset only 55.7% of congestion, and FTR profits were 2.2 billion dollars. Year-end surplus flows to the ARR side, but it is not a hedge: amounts like 762.0 million dollars change from one period to the next."
  - q: "A 100 MW ARR from WESTERN HUB to DOM has a 2026/27 target of 10,082,454 dollars. The first LSE takes the credit. The second self-schedules in Round 1. If the realized average spread is 9.00 dollars/MWh over 8,760 hours and ρ = 1, where does the second LSE end up compared with the first?"
    choices: ["2,198,454 dollars behind", "2,198,454 dollars ahead", "No difference, because the ARR credit and the FTR cost cancel", "7,884,000 dollars behind"]
    answer: 0
    why: "When an ARR is self-scheduled, the ARR credit and the FTR cost cancel, and what remains is the FTR payment of 100 × 8,760 × 9.00 = 7,884,000 dollars. The first LSE received 10,082,454 dollars. The difference is 7,884,000 − 10,082,454 = −2,198,454 dollars. Self-scheduling does not zero out the price. It is a choice not to sell the realized congestion risk. At 14.00 dollars the same calculation would give +2,181,546 dollars."
  - q: "Because of a line outage, congestion revenue in one hour is 24,000 dollars while FTR/TCC targets are 30,000 dollars. Who bears the shortfall?"
    choices: ["Rights holders receive 80% everywhere", "In PJM rights holders receive 80% and the rest enters the waterfall. In NYISO the TCC holder receives the full 30,000 dollars, and the 6,000 dollar gap goes to the transmission owners", "Load pays the shortfall in both markets", "Transmission owners pay in PJM, TCC holders in NYISO"]
    answer: 1
    why: "The shortfall is the same: 60 × (500 − 400) = 6,000 dollars. In PJM, rights holders are prorated hour by hour, and whatever is left becomes uplift on FTR holders at year end. In NYISO, TCCs are paid in full. Formulas N-5 to N-7 charge the part caused by the outage to the responsible transmission owner, and Formula N-1 leaves the rest in Net Congestion Rents, which all transmission owners share. ISO-NE and ERCOT have other rules."
---

An ARR (auction revenue right) entitles load that takes transmission service to a share of the revenue from the FTR auction. An FTR (financial transmission right) pays the day-ahead congestion difference between two points. An ARR pays the auction price of the same path. That distinction runs through the whole lesson. Load pays congestion, and that money flows back to rights holders, but money and rights do not match hour by hour. If the rights holders' targets exceed the money collected, the result is underfunding; if they fall short of it, a surplus. The amounts are large. In PJM in 2025/26, day-ahead congestion revenue was \$5,652.3 million, ARR targets were \$1,918.1 million, and the remaining surplus paid to ARR holders was \$762.0 million. The original monthly payout ratio fell as low as 73.2% in March 2025. This lesson works through, with numbers, how ARRs are allocated, how they are paid, and in each market who is charged the shortfall.

## How it works

This lesson assumes you know how an FTR pays (the lesson "FTRs: contracts on congestion price differences") and how the auction works (the lesson "Simultaneous feasibility, FTR auctions and revenue adequacy"). The chain has five steps. We follow PJM, because it publishes the most detailed rules.

**1. Load pays congestion.** When a line is full, the LMP on the load side is higher than on the generator side. Load pays more than generators receive. The difference is congestion rent, the money left with the ISO.

**2. ARRs are allocated.** Before the planning year, in March in PJM, firm transmission customers receive ARRs free of charge. An ARR is a path in MW from a resource to a load zone. In PJM there were 1,626 ARR participants under 131 parent companies for 2026/27. The allocation runs in stages:

- Stage 1A: up to 60% of network service peak load (NSPL, the peak load that sets a customer's transmission service). For qualifying firm point-to-point customers the share is 50%.
- Stage 1B: up to NSPL minus the Stage 1A award.
- Stage 2: two rounds. In each round a customer can request half of its remaining share.

The allocation also has to pass a feasibility test. If requests overload a line, MW are cut. Stage 1A is not cut. PJM plans the grid to keep Stage 1A feasible and studies 10 years ahead at 60% of NSPL.

**3. The ARR holder makes a choice.** There are two options.

- Take the credit. The holder is paid at the path's Annual FTR Auction price. The rest of the congestion risk has in effect been sold to someone else.
- Self-schedule, that is, convert the ARR into an FTR. 25% of the MW chosen in Round 1 clears in each of the four rounds at that round's price. The ARR credit and the FTR cost come out equal, and the holder is left with the FTR.

For 2026/27, 26.5% of eligible ARRs were self-scheduled. In 2025/26, 3.4% of FTRs held were self-scheduled. These are two different measures.

**4. Each hour, the FTR target is calculated.** The target is called the target allocation. It is MW times the day-ahead congestion difference between the two points. If the hour's money covers the targets, everyone is paid in full. If not, positive targets are prorated. A participant with a negative target always pays in full.

**5. Shortfalls and surpluses go through a waterfall.** Surplus first covers shortfalls. If surplus is still left at year end, in PJM it goes to ARR holders. If a shortfall is still left, it is charged to FTR holders as uplift. So in PJM, FTR holders bear the shortfall and ARR holders keep the surplus. The surplus moved from FTR holders to ARR holders with M28 Rev. 80 on 2018-06-01.

The shortfall comes from a difference in networks. The auction assumed one network, and the day-ahead market was solved on another. The feasibility and revenue adequacy theorem is in the lesson "Simultaneous feasibility, FTR auctions and revenue adequacy". Here we follow where the shortfall goes as money.

In PJM, balancing congestion does not enter this pool. Since the 2017/2018 planning period it has been charged to real-time load plus exports. The D.C. Circuit upheld this on 2018-06-12. The court found reasonable FERC's finding that including balancing congestion reduces the effectiveness of FTRs as a hedge.

## Calculation

### 1. The pool: congestion rent and target allocation

::: formul
$$CR_h=\sum_{n}\bigl(W_{n,h}-I_{n,h}\bigr)\,\pi^{C}_{n,h}=\sum_{k}\mu_{k,h}\,F^{\max}_{k}$$

$$TA_{f,h}=Q_f\,\bigl(\pi^{C}_{sink,h}-\pi^{C}_{source,h}\bigr)$$
:::

The second equality is the duality of the linear program. It holds for a lossless dispatch that respects every limit.

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $CR_h$ | The hour's congestion rent, what load overpays | \$ | PJM M28 §8.4.2 |
| $W_{n,h}$, $I_{n,h}$ | Withdrawal and injection at node $n$ | MWh | M28 §8.2.1 |
| $\pi^{C}_{n,h}$ | Congestion component of LMP | \$/MWh | M28 §8.4.1 |
| $\mu_{k,h}$ | Shadow price of constraint $k$ | \$/MWh | LP dual |
| $F^{\max}_{k}$ | Limit of constraint $k$ | MW | Network model |
| $Q_f$ | FTR quantity | MW | Auction result |
| $TA_{f,h}$ | Target allocation | \$ | M28 §8.4.1 |

The formula runs the same way in PJM, MISO, SPP, ISO-NE and the NYISO tariff. NYISO's posted price files carry the opposite sign: its LBMP training deck writes LBMP = Energy + Loss - Congestion (pp. 8, 32), and EIA's copy of the day-ahead zone prices confirms it. See the lesson "FTRs: contracts on congestion price differences". In ERCOT the market monitor describes a CRR as paying the day-ahead price difference between sink and source. Protocols §7 did not open.

### 2. ARR allocation: stage limits and proration

In PJM, for a network customer with peak load $N$, the limits are:

::: formul
$$\sum ARR^{1A}\le 0.6\,N,\qquad \sum ARR^{1B}\le N-\sum ARR^{1A},\qquad ARR^{2,\text{round}}\le\tfrac12\Bigl(N-\sum ARR^{1}\Bigr)$$

$$a_i=F\times\frac{R_i}{\sum_j R_j}\times\frac{1}{e_i}$$
:::

The proration formula is simple to read. Split the capability by share of requested MW, then divide by the effect to convert to MW. Each request's share of the flow equals its share of the requests.

MISO does the same job with a weighted least squares penalty. With $r_i$ the cut:

::: formul
$$\min_{r}\ \sum_i\frac{r_i^{2}}{R_i}\quad\text{subject to}\quad\sum_i e_i\,r_i\ge\sum_i e_iR_i-F$$
:::

MISO gives the penalty as the squared MW reduction divided by the original ARR MW (BPM-004 Exhibit 8-3). The constraint is the feasibility test for one line.

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $N$ | Network service peak load | MW | M06 §4.2-4.5 |
| $ARR^{1A}$, $ARR^{1B}$ | Stage 1 awards | MW | M06 §4.2-4.5 |
| $ARR^{2,\text{round}}$ | Request limit in one round of Stage 2 | MW | M06 §4.2-4.5 |
| $a_i$ | Prorated award. Rounded to 0.1 MW in PJM | MW | M06 §4.2-4.5, p. 30 |
| $F$ | Line capability | MW | M06 p. 30 |
| $R_i$ | Request | MW | M06 p. 30 |
| $e_i$ | The request's effect per MW on the line | dimensionless | M06 p. 30 |
| $r_i$ | In MISO, the cut taken from the request | MW | BPM-004 Appendix B §8.1.3 |

### 3. ARR settlement

The ARR target is calculated from the auction price for each round, then shared out.

::: formul
$$TA^{ARR}=\sum_{r=1}^{R}\frac{q}{R}\,\bigl(P_{d,r}-P_{s,r}\bigr)$$

$$\text{Credit}_i=\begin{cases}TA_i&TA_i<0\\ \kappa\,TA_i&TA_i>0\end{cases}\qquad\kappa=\min\Bigl(1,\ \frac{A-\sum_{j:TA_j<0}TA_j}{\sum_{j:TA_j>0}TA_j}\Bigr)$$

$$A_d=\frac{R^{m}}{D^{m}}+\frac{R^{a}}{D^{p}}+\frac{R^{lt}}{D^{p}}$$
:::

In MISO the ARR price blends the round price on MW converted to FTRs with the equal-weighted three-round average on MW not converted.

::: formul
$$P=\frac{\sum_iP_iX_i+\bigl(X-\sum_iX_i\bigr)\sum_jP_j/3}{X}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $q$ | ARR quantity | MW | M06 §2.2 |
| $R$ | Number of rounds, 4 in PJM | count | M06 §2.2 |
| $P_{d,r}$, $P_{s,r}$ | Annual FTR obligation nodal price of the sink and the source in round $r$ | \$/MW | M06 §2.2 |
| $\kappa$ | ARR payout ratio | dimensionless | M28 §17.1 |
| $A$, $A_d$ | Net auction revenue for the period and for the day | \$ | M28 §16.4 |
| $R^{m}$, $R^{a}$, $R^{lt}$ | Net revenue from the monthly, annual and Long Term auctions | \$ | M28 §16.4 |
| $D^{m}$, $D^{p}$ | Days in the month and in the planning period | days | M28 §16.4 |
| $P$ | MISO's ARR price per MW | \$/MW | BPM-004 §6.2 |
| $P_i$, $X_i$ | Price of round $i$ and MW converted in that round | \$/MW, MW | BPM-004 §6.2 |
| $X$ | Total ARR MW | MW | BPM-004 §6.2 |

Negative targets are collected in full, and positive targets are prorated. M06 §8.2 says settlement is done daily, and M28 §17.1 says monthly. The two manuals disagree on the wording. In MISO, the remaining annual auction revenue goes to Stage 2-eligible holders in proportion to the gap between their nomination cap and the ARR MW they own.

### 4. FTR funding: hour, month, planning year

In PJM, for each hour:

::: formul
$$A_h=CR^{DA}_h+JOA^{DA}_h-\sum_{p:TA_{p,h}<0}TA_{p,h}$$

$$\rho_h=\min\Bigl(1,\ \frac{\max(A_h,0)}{\sum_{p:TA_{p,h}>0}TA_{p,h}}\Bigr)$$

$$\text{Credit}_{p,h}=\begin{cases}TA_{p,h}&TA_{p,h}<0\\ \rho_h\,TA_{p,h}&TA_{p,h}>0\end{cases}\qquad\text{Deficiency}_{p,h}=TA_{p,h}-\text{Credit}_{p,h}$$

$$\sum_kTA_k-CR=\sum_l\mu_l\bigl(Hy^f-F^{DA}\bigr)_l$$
:::

The last line is the cause of the shortfall. The shortfall equals the shadow price times the MW gap between the flow the auction assumed and the day-ahead limit.

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $CR^{DA}_h$ | Implicit and explicit day-ahead congestion charges | \$ | M28 §8.4.2 |
| $JOA^{DA}_h$ | Only the day-ahead part of the market-to-market value under the agreements with MISO and NYISO. The real-time part goes to balancing congestion | \$ | M28 §8.4.2, §8.4.5 |
| $TA_{p,h}$ | Participant $p$'s net hourly target | \$ | M28 §8.4.1 |
| $A_h$ | Money available for positive targets | \$ | M28 §8.4.2 |
| $\rho_h$ | The hour's payout ratio | dimensionless | M28 §8.4.3 |
| $\text{Deficiency}_{p,h}$ | Unpaid target | \$ | M28 §8.4.3 |
| $H$ | Shift factor (PTDF) matrix | MW/MW | Hogan 2002, p. 28 |
| $y^f$ | Net injections implied by the rights | MW | Hogan 2002, p. 28 |
| $\mu_l$, $F^{DA}$ | Shadow price and day-ahead limit of line $l$ | \$/MWh, MW | Hogan 2002, p. 28 |

After the hour, M28 §8.4.2-8.4.4 and M06 §8.4-8.5 apply this order:

1. Surplus from other hours, plus auction revenue left over after ARR targets, pays that month's deficiencies pro rata.
2. What remains pays earlier deficiencies of the planning period pro rata.
3. What remains carries forward to the next month.
4. At year end, surplus pays ARR deficiencies.
5. What remains goes to ARR holders with net positive targets.

Anything still unpaid at year end becomes a transmission rights uplift. It is charged to FTR holders by net positive target. Net negative holders "always" pay 100% of their target. If the month's total surplus is negative, it is charged to Day-Ahead Operating Reserve as a positive charge.

### 5. How the markets differ

| Market | ARR | Pool and time step | Who bears the shortfall | Where surplus goes | Latest data |
|---|---|---|---|---|---|
| PJM | Yes | DA congestion, negative targets, leftover auction revenue. Hour, month, year | FTR holders, through uplift | ARR holders | 2025/26: \$762.0 million to ARR holders |
| MISO | Yes. Registered entitlement, Stage 1A long-term, Stage 1B, Stage 2. Infeasible Stage 1A rights are kept and paid through uplift | DA congestion, obligation charge, JOA. Hour, month, calendar year | FTR holders, in proportion to period targets | Carried forward, then at year end to unpaid holders | 2025 fully funded. Surpluses covered the January and December shortfalls |
| SPP | Yes. Annual and monthly allocation to customers with verified firm transmission service | Under the name TCR. "TCR instruments will be fully funded in each hour" | TCR holders, through a daily uplift in proportion to the absolute value of their hourly TCR amounts | Repays the month's uplift, then the year's. What is left goes to holders of ARR nomination caps | 2025: TCR funding 85%, target 90-100%, shortfall \$358 million, ARR funding 128% |
| NYISO | No. Auction revenue goes to transmission owners through Net Auction Revenue | Congestion Rents, hourly, netted monthly | Transmission owners. TCCs are paid in full | Transmission owners | 2025: \$31 million net surplus (\$62 million surplus, \$31 million shortfall), allocated by TCC auction revenue |
| ISO-NE | Yes. Each month's net auction revenue goes to ARRs, held mainly by the load that pays congestion | DA and RT congestion revenue plus negative targets. Month, then calendar year | FTR holders, pro rata. Unpaid amounts wait for year end with interest | "the entities who paid Congestion Costs" | 2025 fully funded, \$8 million surplus |
| ERCOT | No. CRR revenue goes to load through CARD. NOIEs receive PCRRs | DAM congestion rent, balancing account. Monthly | First CRRs that sink at generator locations on the affected facility, then a pro rata charge on positive CRRs | Earlier short payments, a fund capped at \$10 million, the rest to LSEs | 2025: about \$293 million surplus, last short payment November 2020, derations cut \$33 million, funding about 99% |
| CAISO | Not read | Not read | Not read | Not read | The tariff site did not open |

In ERCOT, CARD allocates CRR auction revenue. The cross-zone part is allocated by system load ratio share, and the same-zone part by zonal share at the monthly coincident peak. A PCRR is a CRR granted to a Non-Opt-In Entity (NOIE) on the basis of generation ownership or contracts that predate retail competition. ERCOT Protocols §7 did not open, so this row rests on the market monitor's report.

In MISO the same logic is written in settlement codes:

::: formul
$$\text{FTR\_FFG\_HR}=\text{AO\_FTR\_TARG\_CR}+\text{FTR\_PTP\_OBL\_CHARGE}-\text{FTR\_HR\_ALC\_HR}$$
:::

`FTR_GUL_HR` is its negative. FFG is the full funding guarantee, GUL the uplift.

NYISO's explicit formula is the tariff version of the identity above. Formula N-5 gives the residual of each binding constraint:

::: formul
$$DCR_{a,h}=\text{ShadowPrice}_{a,h}\times\Bigl[\bigl(FLOW_{a,h,DAM}-FLOW_{a,h,TCC\,Auction}\bigr)+S_{a,h}\,\bigl(\text{UprateDerate}_{a,h}+\text{UnsoldCapacity}_{a,h}\bigr)\Bigr]$$
:::

Both flows belong to the TCCs that were sold, not to the day-ahead schedule. The first uses day-ahead shift factors, the second the shift factors of the auction's network. So a line that goes out appears in the first bracket, and a changed rating appears in $\text{UprateDerate}$. The shadow price is negative when relaxing the constraint would cut cost, and the sign factor $S_{a,h}$ is then −1. A negative $DCR$ is a shortfall charge to the responsible transmission owner; a positive one is a payment to it. Residuals below a set threshold count as zero and stay in Net Congestion Rents.

## Example

::: ornek
**Example 1, illustrative: the pool and an oversold book.** Three buses, equal reactance. G1 at bus 1, \$20, up to 400 MW. G2 at bus 2, \$45, up to 300 MW. Load of 300 MW at bus 3. Line 1-3 is limited to 120 MW. Shift factors to bus 3 are 2/3 and 1/3. The program was solved with HiGHS.

1. Dispatch: G1 60 MW, G2 240 MW. $\mu=75$ \$/MWh.
2. LMPs: bus 1 \$20, bus 2 \$45, bus 3 \$70.
3. Load pays 300 × 70 = \$21,000. Generators receive 60 × 20 + 240 × 45 = \$12,000.
4. Rent: \$9,000. Check: 75 × 120 = \$9,000.

Now try two FTR books.

| Book | 1→3 | 2→3 | Line flow | Target | $\rho$ | Result |
|---|---:|---:|---:|---:|---:|---|
| Feasible | 100 MW, \$5,000 | 80 MW, \$2,000 | 93.33 MW | \$7,000 | 1 | Surplus \$2,000 |
| Oversold | 150 MW, \$7,500 | 120 MW, \$3,000 | 140 MW | \$10,500 | 0.8571 | Shortfall \$1,500 |

In the second book the credits are \$6,428.57 and \$2,571.43. The shortfall formula gives the same result: 75 × (140 − 120) = \$1,500. Selling more rights than the network can carry is what creates underfunding.
:::

::: ornek
**Example 2: PJM's Exhibit 1, then the same inputs under MISO's rule.** First the stage limits. NSPL is 100 MW. Stage 1A is at most 60 MW. If Stage 1A is 60 MW, Stage 1B is at most 40 MW. If Stage 1 totals 70 MW, each round of Stage 2 is (100 − 70) / 2 = 15 MW.

Now proration. The line limit is 50 MW. Two requests of 200 MW each. Effects are 0.50 and 0.25. Requested flow is 150 MW against a 50 MW limit.

PJM:

1. Request #1: 50 × (200/400) × (1/0.50) = 50 MW.
2. Request #2: 50 × (200/400) × (1/0.25) = 100 MW.
3. Flow: 25 + 25 = 50 MW.

MISO. Objective $(r_1^2+r_2^2)/200$, constraint $0.5r_1+0.25r_2\ge100$:

1. The first-order conditions give $r_1=2r_2$.
2. $1.25r_2=100$, so $r_2=80$ and $r_1=160$.
3. Awards are 40 MW and 120 MW. Flow: 20 + 30 = 50 MW.

Same network, same requests, but the MW go to a different customer. The solver gave the same result.
:::

::: ornek
**Example 3: real prices, PJM 2026/27.** A 100 MW ARR from WESTERN HUB to DOM, 24-hour obligation prices. The path was chosen for illustration and is not a real allocation. Prices are from PJM's four round files, read on 2026-12-28.

| Round | DOM \$/MW | WESTERN HUB \$/MW | Spread \$/MW | \$ for 25 MW |
|---:|---:|---:|---:|---:|
| 1 | 213,854.85 | 112,731.45 | 101,123.40 | 2,528,085.00 |
| 2 | 215,185.00 | 113,569.00 | 101,616.00 | 2,540,400.00 |
| 3 | 216,500.34 | 117,717.35 | 98,782.99 | 2,469,574.75 |
| 4 | 221,222.89 | 119,447.12 | 101,775.77 | 2,544,394.25 |

1. Each round counts as 100/4 = 25 MW.
2. Target: 25 × (101,123.40 + 101,616.00 + 98,782.99 + 101,775.77) = \$10,082,454.
3. Per MWh over 8,760 hours: \$11.51.
4. Self-scheduling: the holder buys 25 MW in each round at the same prices and pays \$10,082,454. With $\kappa=1$ the ARR credit and the FTR cost cancel, and the holder is left with the FTR.

The value of the choice shows up at year end. The realized spreads below are illustrative.

| Realized average spread | $\rho$ | FTR payment | Versus the ARR credit |
|---:|---:|---:|---:|
| \$14.00/MWh | 1 | \$12,264,000 | +\$2,181,546 |
| \$9.00/MWh | 1 | \$7,884,000 | −\$2,198,454 |
| \$14.00/MWh | 0.90 | \$11,037,600 | +\$955,146 |
:::

::: ornek
**Example 4, illustrative: ARR proration and the MISO price.** In PJM's form, targets are +\$100, +\$80 and −\$30. Net auction revenue is \$120.

1. $\kappa=\min(1,\ (120+30)/180)=0.8333$.
2. Credits: \$83.33, \$66.67, −\$30.
3. The \$30 deficiency waits for year-end surplus.

MISO's example: 150 MW in total, round prices of \$1,000, \$2,000 and \$3,000, 20 MW converted in each round and 90 MW not converted. $P=(20,000+40,000+60,000+90\times2,000)/150=$ \$2,000/MW. If conversion is uneven, the result changes. If 60 MW are converted in Round 1 only, it becomes $(60\times1,000+90\times2,000)/150=$ \$1,600/MW.

At real scale, PJM 2026/27. Net revenue from the Annual FTR Auction was \$3,755.8 million, or 3,755.8 / 365 = \$10.290 million a day. ARR credits in the zonal file total \$3,818.8 million, or \$10.462 million a day. If we treat that file total as the target, monthly and Long Term revenue has to cover about \$0.173 million a day. This is our reading; the source makes no such reconciliation. A similar margin turned into a shortfall in July 2025. PJM pays residual ARRs month by month, and their targets jumped to \$23.2 million. Total ARR targets of \$179,150,126 met auction revenue of \$178,920,600, so \$229,526 stayed unpaid. It was the first monthly ARR deficiency on record, and congestion surplus covered it at the end of the period.
:::

::: ornek
**Example 5, illustrative: PJM's waterfall from start to finish.** One hour. Day-ahead congestion is \$24,000. Net targets: P +\$24,000, Q +\$10,000, R −\$4,000.

1. $A_h=24,000-(-4,000)=$ \$28,000.
2. Positive targets total \$34,000, so $\rho=0.8235$.
3. Credits: P \$19,764.71, Q \$8,235.29, R −\$4,000.
4. Deficiencies: P \$4,235.29, Q \$1,764.71, \$6,000 in total.
5. Check: \$28,000 goes out to positive targets, and 24,000 + 4,000 = \$28,000 comes into the pool.

Month end, stage 1. Surplus from other hours is \$3,500 and leftover auction revenue \$1,000, \$4,500 in total. P receives \$3,176.47 and Q \$1,323.53. Both reach 95.59% of target. \$1,500 stays unpaid.

The next month can go two ways. In both, that month's own deficiency is \$2,000.

| Step | Ample surplus | Thin surplus |
|---|---:|---:|
| The month's surplus | \$9,000 | \$1,000 |
| Stage 1: the month's deficiency | \$2,000 paid, \$7,000 left | \$1,000 paid, \$0 left |
| Stage 2: earlier deficiency of \$1,500 | \$1,500 paid, \$5,500 left | Cannot be paid |
| Stage 3: carried forward | \$5,500 | \$0 |
| Year end, stage 4: ARR deficiency of \$1,800 | \$1,800 paid, \$3,700 left | Cannot be paid |
| Year end, stage 5 | \$3,700 to ARR holders | \$0 |
| Unpaid FTR deficiency | \$0 | \$2,500 |

On the thin-surplus path, \$2,500 becomes uplift. If the year's net positive targets are P \$600,000 and Q \$400,000, P pays \$1,500 and Q \$1,000, or 0.25% of target. The shortfall stays within the rights holders.
:::

::: ornek
**Example 6, illustrative: the same shortfall, other markets.** The line is derated. A→C 600 MW and B→C 300 MW were sold against a 500 MW limit. The day-ahead limit fell to 400 MW, and LMPs stayed at 20, 40 and 60. Targets are \$30,000, and rent is 60 × 400 = \$24,000. The shortfall is \$6,000 and the ratio 80%. Formula check: 60 × (500 − 400) = \$6,000.

| Market | Calculation | Result |
|---|---|---|
| PJM | $\rho=0.80$, the rest to the waterfall | Rights holders receive 80%, and the shortfall moves to the later stages |
| MISO, different numbers | Targets A \$12,000, B \$8,000, funds \$15,000 | `FTR_HR_ALC` \$9,000 and \$6,000. `FTR_FFG` +\$3,000 and +\$2,000. `FTR_GUL` −\$3,000 and −\$2,000 |
| NYISO | Rents 24,000 − TCC 30,000. N-5: the TCC flow is 500 MW on both networks, the derating is −100 MW and $S=-1$, so −60 × [0 + 100] = −\$6,000 | TCCs are paid in full. The responsible transmission owner is charged \$6,000, and Net Congestion Rents is zero. If no owner were responsible, the −\$6,000 would be shared by all owners |
| ISO-NE, different numbers | 900,000 − 100,000 + 50,000 = \$850,000, positive targets \$1,000,000 | 85% for the month. The remaining 15% waits for year end with interest |

In MISO, targets are first guaranteed within the hour, and uplift covers them in the same hour. The difference appears later, because the monthly and yearly uplift is reallocated in proportion to period targets. MISO notes that this can leave a participant bearing more of the cost than it received.
:::

::: ornek
**Example 7, real data: two years of PJM.** ARR targets are from the monitor's Table 13-10, the rest from Tables 13-47 and 13-48, \$ million.

| Item | 2024/25 | 2025/26 |
|---|---:|---:|
| ARR targets, annual and residual | 1,468.7 | 1,918.1 |
| FTR auction revenue | 1,664.9 | 2,158.1 |
| Hourly congestion revenue | 2,494.9 | 5,652.3 |
| Net FTR targets | 2,731.0 | 5,130.3 |
| Payout, with congestion and ARR surplus | 98.8% | 100.0% |
| Remaining deficiency | 39.9 | 0 |
| Remaining surplus to ARR holders | 0 | 762.0 |

Let's rebuild 2025/26.

1. Congestion surplus: 5,652.3 − 5,130.3 = 522.0. The monitor reports \$522.1 million.
2. Auction surplus: 2,158.1 − 1,918.1 = 240.0. The monitor reports \$239.9 million; the difference is rounding. The two add up to the \$762.0 million.
3. Total to ARR holders: 1,918.1 + 762.0 = 2,680.1, which is 39.7% above target.

In 2024/25 the sign turns. Congestion is 2,494.9 − 2,731.0 = −236.1 and auction 1,664.9 − 1,468.7 = +196.2. The total is −39.9, exactly the published remaining deficiency. That deficiency was charged to FTR holders as uplift.

A yearly average hides the months. The original monthly payout ratio was 73.2% in March 2025 and 86.2% in March 2026. In January 2026, during Winter Storm Fern, revenue was \$1,359.7 million against a target of \$996.0 million. That is a surplus of \$363.7 million, a ratio of 1.365. According to PJM's 2026-10-28 report, the September 2026 payout was 88% (−\$57.4 million) and the 2026/27 period so far is at 100% (+\$279.1 million).
:::

::: dikkat
**An ARR does not pay congestion.** An ARR holder receives the auction price, not realized congestion. The target is fixed by the auction. If congestion rises, the increase goes to the FTR holder. According to PJM's monitor, ARRs and self-scheduled FTRs offset 55.7% of congestion in 2025/26, and 65.7% cumulatively since 2011/12. In the same period FTR profits were \$2.2 billion, with \$1,578.4 million going to financial entities and \$595.3 million to physical ones. Funding can be complete while load is still not protected.
:::

::: dikkat
**The cut depends on the portfolio.** PJM applies the ratio to a participant's net hourly target. With the $\rho$ of Example 5, a holder with a net +\$10,000 loses \$1,764.71. A holder of the same path netted against a −\$8,000 position loses \$352.94, on +\$2,000. The numbers are illustrative.
:::

::: dikkat
**Do not read the monitor's table raw.** Table 13-47 lists ARR targets of 1,448.1 and 1,885.5, lower than the 1,468.7 and 1,918.1 of Table 13-10. Subtract those from auction revenue and you get 216.8 and 272.6, not the real surplus of 196.2 and 239.9. Table 13-10 includes all residual ARR targets, and only its totals rebuild the result. There is a second trap in the 2024/25 column: the printed "Positive" and "FTR Target Allocations" rows appear to be swapped. 3,304.4 − 573.4 = 2,731.0, and Table 13-48 totals 2,731.0. The printed 75.5% congestion payout is 2,494.9 / 3,304.4; on a net basis it would be 91.35%. In 2025/26, 6,530.4 − 1,400.2 = 5,130.2 against a printed 5,130.3, which is rounding. This is our reading of the arithmetic; the monitor has not confirmed it.
:::

One debate stays open. The monitor rejects the framing. It argues that willing buyers set the auction revenue, so all of it belongs to ARR holders and none of it is "surplus". It adds that "Target allocations are not congestion". In its view a target is a promise, while congestion is money load actually paid. The monitor says load was underpaid by \$2.2 billion in 2025/26. 90.0% of congestion came from constraints outside the load zone, while only 21.4% of ARR MW source outside it. On the other side, the same monitor rates the market structure competitive, and profits swing: financial entities earned \$227 million in 2023/24 and \$1.58 billion in 2025/26. These figures come from a single organization's report.

### What changed in 2025 and 2026

| Date | Change | Status |
|---|---|---|
| July 2025 | ARR funding in PJM fell short for the first time | Closed within the planning period |
| November 2025 | ERCOT NPRR 1288 ended multi-month block purchases | In effect |
| June 2026 | Per M06, PJM's old off-peak FTRs expire by this date. Daily off-peak and weekend on-peak replace them | M06 §6.1 |
| 2026/27 | Annual FTR Auction net revenue \$3,755.8 million, against \$1,895.3 million the year before | About twice as much |
| June to September 2026 | ARR targets \$3,809.3 million for the year, against auction revenue of \$4,042.8 million. \$280.2 million would go to ARR holders if the period ended now | IMM Q3 2026, still open |
| 2026-07-31 | MISO BPM-004 r29 updated the base-loading description in §4.10.8.2 | In effect |
| 2026-09-24 | PJM M06 Rev. 35, conforming language for docket ER22-2110 | In effect |
| Proposal | MISO's monitor recommends cutting the annual auction's share from 90% to about one third | A recommendation, not a rule |

## Lab

Select the "Use the funding ratio" preset, lower day-ahead congestion revenue below \$24,000, and watch $\rho$ and the shortfall left in the waterfall.

{{lab:ftr-getirisi}}

## Where to find it in the data

::: veri
| System | Report or feed | Field |
|---|---|---|
| PJM FTR page | `2026-2027-1a-mw-and-nspl.xlsx`, `2026-2027-annual-arr-bids.xlsx`, `2026-2027-stage-1-resources-by-zone.xlsx`, `2026-2027-stage-1a-over-allocation.xlsx`, `2026-2027-facilities-loaded-95-percent-after-stage-1.xlsx` | Allocation inputs |
| PJM FTR page | `2026-2027-annual-auction-round-{1..4}-results.xlsx` | `Obligation Nodal Prices RD n`, column 24H. The ARR target is built from these |
| PJM FTR page | `2026-2027-nspl-arr-credits-zonal.xlsx` | `Zone Name`, `NSPL MW`, `ARR Credit $ (Physical)`, `ARR Credit $ (Residual)`, `Total ARR Credit $`. 2026/27 total \$3,818.8 million. DOM \$1,482.7 million on 24,678.1 MW, about \$60,080 per MW of peak |
| PJM bill | M28 billing line items | Transmission Congestion Credits, FTR Auction charge and credit, ARR credit, Transmission Congestion (Day-ahead) charges, (Balancing) charges |
| PJM monitor | State of the Market §13 | Tables 13-47 and 13-48: target, revenue, payout, remaining surplus and deficiency |
| PJM operations report | Market Operations Report, 2026-10-28, slide 48 | Monthly and planning-period-to-date FTR funding |
| MISO | Settlement statement | `FTR_HR_ALC`, `FTR_FFG`, `FTR_GUL`. Monitor report Figure 28 |
| SPP | Settlement charge types | `TcrFundHrlyAmt`, `TcrUpliftDlyAmt`. MMU funding tables |
| ISO-NE | `cong-rev-summary` | Congestion revenue summary |
| ERCOT | Monitor report | Figure 43 |

"Residual" in this file means residual metered load as the sink zone, not residual ARRs.
:::
