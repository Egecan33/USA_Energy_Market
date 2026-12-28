# Scarcity pricing, operating reserves and ancillary services in US electricity markets: the calculations

State of knowledge as of 2026-11-01. The reader knows PTF, SMF and eptr2 and little about US markets. Each calculation below follows the same seven steps: what it produces and who pays, the formula, the source, how markets differ, one worked example, where it is published, and the closest Turkish calculation.

**Evidence tags.** **[P]** confirmed by a primary source I read: a tariff, manual, protocol, FERC order, regulation, or a market monitor's report for what the monitor itself measured. **[L]** confirmed by my own live test on 2026-11-01. **[S]** secondary, including a market monitor or consultant describing a rule whose operator text I could not read. **[C]** computed by the scripts in this note, which are reproduced in full under "Code" at the end of the last question. Lines under "Inferences" are my reasoning.

**Examples are illustrative.** Inputs are made up unless a source is named next to them. Only the rule is sourced.

**Access limits that shaped this note.**
- `www.ercot.com`, `api.ercot.com`, `www.puc.texas.gov` and `ftp.puc.texas.gov` returned HTTP 403 on every request from this machine. I could not read the ERCOT Nodal Protocols, the ORDC methodology document, or any NPRR, so the first version of the ERCOT rules rested on the ERCOT staff paper of 2013, ERCOT's public API repository, Texas rule text on a legal reprint, and the ERCOT market monitor. I did not try to get past the refusal. On 2026-12-28 ERCOT's own documents were read from another network where the site is open; what changed is marked below with that date.
- `nyiso.com`, `mis.nyiso.com`, `caiso.com`, `oasis.caiso.com`, `bpmcm.caiso.com` and `westerneim.com` did not resolve from this machine. NYISO's tariff is available through its eTariff viewer, so NYISO is covered. CAISO's tariff and manuals were not reachable by any route, so CAISO is the weakest part of this note.
- `etariff.ferc.gov` and `portal.spp.org` timed out, the second on two tries. `www.ferc.gov` returned 403, so FERC orders are read from the Federal Register and the eCFR.
- The session's WebSearch budget ran out after one query. Everything here comes from direct document fetches, with no search engines, proxies or archive services. Document downloads used a browser-style User-Agent header and the endpoint tests a plain one. Neither sent credentials.

**Currency.** 1 USD = 49.77 TL, derived from the baseline's first day-ahead row of 2026-11-01 (3,633.99 TL = 73.01 USD) **[C]**. It is used only to put Turkish numbers on the same scale.

**Vocabulary for a PTF and SMF reader.** LMP is a PTF computed for each node. ISO and RTO mean a system and market operator, roughly TEİAŞ and EPİAŞ in one company. SCED is the real-time dispatch optimization, which has no direct Turkish twin because SMF is a stack lookup. Reserve prices are in \$/MW per hour, which US documents often write as \$/MWh. It is the same unit as `anc-pfk` and `anc-sfk` (TL/MW per hour).

## How does the operating reserve demand curve work in ERCOT, with its loss of load probability, value of lost load and minimum contingency level, and how did RTC+B replace the adders with ancillary service demand curves?

### Takeaway
Until 2025-12-05 ERCOT held reserves fixed in dispatch and added an ORDC price adder equal to half-hourly loss of load probabilities times (VOLL minus system lambda); since then co-optimization prices shortages through a sloped demand curve for each ancillary service, so LMP carries scarcity natively, though the separate reliability deployment adder survives. Above 3,000 MW the four up-reserve curves together equal a fixed Aggregate ORDC, which runs to 10,702 MW at a VOLL of \$5,000; a \$15 floor covers the part that serves the AS Plan. Corrected 2026-12-28 from ERCOT's own texts, see Calculation 1.2; the earlier version gave a 10,000 MW length and no curve values.

### Cited Findings

#### Calculation 1.1: the ORDC price adders (ERCOT, 2014 to 2025-12-05, now retired)

1. **What it produces, who pays.** Two prices for each SCED interval. $P_S$ is the online reserve adder and is added to the real-time energy price. $P_{NS}$ is the offline reserve price. Generators earn $P_S$ on energy through the higher price. Reserves not deployed earn it through an AS imbalance settlement: "If the QSE is short on AS in Real-Time, then they will be charged the price adder for the short amount and if the QSE is long on AS in Real-Time, then they will be paid the price adder for the long amount" **[P]** — [ERCOT staff and Hogan, 2013, p. 9](https://lmpmarketdesign.com/papers/Back_Cast_of_Interim_Solution_B_Improve_Real_Time_Scarcity_Pricing_Whitepaper.pdf). Load bears the cost through the energy price.

2. **Formula** **[P]** — [ERCOT staff and Hogan, 2013, pp. 8 and 17](https://lmpmarketdesign.com/papers/Back_Cast_of_Interim_Solution_B_Improve_Real_Time_Scarcity_Pricing_Whitepaper.pdf). Read from the page images, because the equations are not in the text layer.

$$
\pi(R)=\begin{cases}\mathrm{LOLP}(R-X), & R-X\ge 0\\ 1, & R-X<0\end{cases}
$$

$$
\mathrm{LOLP}_{NS}(y)=1-\Phi\!\left(\frac{y-\mu}{\sigma}\right),\qquad
\mathrm{LOLP}_{S}(y)=1-\Phi\!\left(\frac{y-\mu'}{\sigma'}\right)
$$

$$
\mu'=\delta\mu=0.5\mu,\qquad \sigma'=\frac{\delta}{\sqrt{\delta^{2}+(1-\delta)^{2}}}\,\sigma=0.707\,\sigma,\qquad \delta=0.5\text{ h}
$$

$$
P_{NS}=v\,(1-0.5)\,\pi_{NS}(R_{SNS}),\qquad P_{S}=v\cdot 0.5\cdot\pi_{S}(R_{S})+P_{NS},\qquad v=\mathrm{VOLL}-\lambda
$$

| Term | Meaning | Unit |
|---|---|---|
| $R_S$ | Online reserves: unloaded capacity up to High Sustained Limit of units in SCED plus Load Resources providing RRS | MW |
| $R_{SNS}$ | $R_S$ plus offline units providing Non-Spin or able to start cold within 30 minutes | MW |
| $X$ | Minimum contingency level, below which LOLP is set to 1 | MW |
| $\mu,\sigma$ | Mean and standard deviation of the hourly reserve error: hour-ahead forecast reserves minus reserves available in the hour. 24 pairs, 4 seasons by 6 four-hour blocks | MW |
| $\Phi$ | Standard normal CDF | none |
| $\lambda$ | Marginal cost of energy, the SCED system lambda | \$/MWh |
| VOLL | Value of lost load, set equal to the system-wide offer cap in the study | \$/MWh |
| $v$ | Net value of load curtailment | \$/MWh |
| 0.5 | The hour split into two half-hours. Only online reserves can cover the first | none |

3. **Source and wording.** "The LOLP for reserve levels below the minimum contingency level (X) will be set to one." "The marginal cost of energy is subtracted from the VOLL to ensure that the final cost of energy does not go above the SWCAP" **[P]** — [same paper, p. 8](https://lmpmarketdesign.com/papers/Back_Cast_of_Interim_Solution_B_Improve_Real_Time_Scarcity_Pricing_Whitepaper.pdf). That paper is dated 2013-03-21 and is a back-cast of the proposal, not the final protocol. Hogan and Pope describe the implemented curve the same way: VOLL at X, LOLP times VOLL above X **[S]** — [Hogan and Pope, 2017-05-09, p. 15](https://lmpmarketdesign.com/papers/Hogan_Pope_ERCOT_050917.pdf). Hogan's appendix writes the general split with $\delta$ as eq. (8), $P_R=v\,\delta\,\mathrm{Lolp}_I(r_R)+P_{NS}$ and $P_{NS}=v(1-\delta)\,\mathrm{Lolp}_{I+II}(r_R+r_{NS})$ **[P]** — [same paper, p. 27](https://lmpmarketdesign.com/papers/Back_Cast_of_Interim_Solution_B_Improve_Real_Time_Scarcity_Pricing_Whitepaper.pdf). ERCOT's own field names confirm that two adders existed alongside system lambda: `SystemLambda`, `RTORPA`, `RTOFFPA`, `RTOLCAP`, `RTOFFCAP`, `RTORDPA` **[P]** — [ERCOT Current Day Reports schema](https://raw.githubusercontent.com/ercot/api-specs/main/cdr/Current_Day_Reports.xsd).

   Parameters by date:

| Parameter | Value | Date | Evidence |
|---|---|---|---|
| $X$ tested in the back-cast | 1,375 and 1,750 MW | 2013 | [P] [ERCOT staff and Hogan](https://lmpmarketdesign.com/papers/Back_Cast_of_Interim_Solution_B_Improve_Real_Time_Scarcity_Pricing_Whitepaper.pdf) |
| $X$ as implemented | 2,000 MW | As of 2017 | [S] [Hogan and Pope](https://lmpmarketdesign.com/papers/Hogan_Pope_ERCOT_050917.pdf) |
| VOLL | \$9,000/MWh | As of 2017 | [S] [Hogan and Pope](https://lmpmarketdesign.com/papers/Hogan_Pope_ERCOT_050917.pdf) |
| $X$ and VOLL, last values | 3,000 MW and \$5,000/MWh | 2022-01-01 to 2025-12-04. Added 2026-12-28 | [P] ERCOT ORDC methodology (2024-10-01) §4.1, §4.2; [2026 biennial report](https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf) PDF p. 54 |
| LOLP mean shift | 0.25 $\sigma$ twice, 0.5 $\sigma$ in total; one distribution per season from 2019 | March 2019 and March 2020. Added 2026-12-28 | [P] [2026 biennial report](https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf) PDF pp. 54, 55 |
| High offer cap (HCAP) | \$5,000/MWh and \$5,000/MW per hour for day-ahead offers; real-time offers are capped at \$2,000. Corrected 2026-12-28 | Current rule text | [P] [Nodal Protocols](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx) 4.4.11 table and (2), p. 4-78 (2026-12-01); [16 TAC 25.509 on a legal reprint](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509) |
| Low offer cap (LCAP) | \$2,000/MWh, from the second day after peaker net margin passes three times new entry cost to year-end | Current rule text | [P] [Nodal Protocols](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx) 4.4.11.1(3), p. 4-79 |
| $\mu,\sigma$ | Summer hours 15 to 18: −270.54 and 1,284.96 MW | 2013 study values | [P] [Table 11](https://lmpmarketdesign.com/papers/Back_Cast_of_Interim_Solution_B_Improve_Real_Time_Scarcity_Pricing_Whitepaper.pdf) |

4. **How it differs between markets.** Only ERCOT computed reserve value outside the dispatch. PJM, MISO, NYISO, ISO-NE and SPP put reserve requirements inside the optimization, so the shadow price enters LMP directly (see the next two questions). MISO scales LOLP by a System VOLL of \$35,000 and clamps it. ERCOT scaled by VOLL minus system lambda.

5. **Worked example, illustrative** **[C]**. Summer hours 15 to 18, $\mu=-270.54$, $\sigma=1{,}284.96$ (2013 values), VOLL \$5,000, $X$ = 2,000 MW, $\lambda$ = \$60, $R_S$ = 4,000 MW, $R_{SNS}$ = 4,800 MW.
   1. $v=5{,}000-60=4{,}940$.
   2. $\pi_{NS}=1-\Phi\big((4{,}800-2{,}000+270.54)/1{,}284.96\big)=0.00843$.
   3. $\pi_{S}=1-\Phi\big((2{,}000+135.27)/908.47\big)=0.00938$.
   4. $P_{NS}=4{,}940\times 0.5\times 0.00843=$ **\$20.83/MWh**.
   5. $P_{S}=4{,}940\times 0.5\times 0.00938+20.83=$ **\$43.99/MWh**.
   6. Energy price $=60+43.99=$ **\$103.99/MWh**. A QSE long 20 MW of online reserve for a 15-minute interval earns $20\times 43.99\times 0.25=$ **\$219.95**.

   | $R_S$ | $R_{SNS}$ | $X$ | $\pi_S$ | $\pi_{NS}$ | $P_{NS}$ | $P_S$ | Energy price |
   |---:|---:|---:|---:|---:|---:|---:|---:|
   | 4,000 | 4,800 | 2,000 | 0.00938 | 0.00843 | 20.83 | 43.99 | 103.99 |
   | 2,800 | 3,300 | 2,000 | 0.15162 | 0.11081 | 273.69 | 648.20 | 708.20 |
   | 1,900 | 2,600 | 2,000 | 1.00000 | 0.24905 | 615.15 | 3,085.15 | 3,145.15 |
   | 1,500 | 1,800 | 2,000 | 1.00000 | 1.00000 | 2,470.00 | 4,940.00 | 5,000.00 |
   | 4,000 | 4,800 | 3,000 | 0.10571 | 0.05355 | 132.27 | 393.38 | 453.38 |

   The fourth row shows why $v$ subtracts $\lambda$: with both reserves below $X$, price lands exactly on VOLL. The last row uses $X=3{,}000$ MW, the value in force from 2022-01-01 to 2025-12-04 (confirmed 2026-12-28). A 1,000 MW rise in $X$ multiplies the adder by nine at the same reserves.

6. **Published data.** ERCOT report type 13221, "Real-Time ORDC and Reliability Deployment Price Adders and Reserves by SCED Interval", per [gridstatus client code](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/ercot.py) **[S]**. Fields per the [CDR schema](https://raw.githubusercontent.com/ercot/api-specs/main/cdr/Current_Day_Reports.xsd) **[P]**. My test of `https://api.ercot.com/api/public-reports` returned 403 **[L]**. The monitor has stopped its adder chart: "With implementation of RTC, there is no longer an explicit shortage price adder calculated or produced by the market software" **[P]** — [ERCOT IMM FY2025-26 Q3 report](https://www.potomaceconomics.com/wp-content/uploads/2026/07/FY2025-26-Q3-IMM_Quarterly_Market_Report.pdf).

7. **Closest Turkish calculation.** None prices reserves into energy. The nearest things are the PTF cap with pro rata curtailment, Kesinti Oranı $=(\text{Talep}(P_{max})-\text{Arz}(P_{max}))/\text{Talep}(P_{max})$, and the imbalance ceiling case $\mathrm{EDT}(-)=\mathrm{EDM}(-)\times(\mathrm{AFL}\times 1.05)\times(1+k)$ from the baseline. Turkey has a VOLL concept in the price limit procedure, but the baseline shows the cap is administered at 4,500 TL/MWh, about \$90 **[C]**. ERCOT's cap is 55 times that at this exchange rate.

**Scale of the old adder.** The ORDC was active for 57 hours in 2025 and added under \$0.02/MWh to the annual average real-time price, its lowest since 2014 **[P]** — [ERCOT IMM, 2025 State of the Market, pp. 7–8](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf).

#### Calculation 1.2: ASDC shortage prices under real-time co-optimization (ERCOT, from 2025-12-05)

1. **What it produces, who pays.** An MCPC (market clearing price for capacity) for each ancillary service in each SCED interval, plus an LMP that includes shortage value. Providers are paid the MCPC on awards. Before RTC, reserves were fixed and SCED could not use them for energy without manual deployment. Now "the real-time market can go short on AS in favor of energy when system conditions are tight" **[P]** — [ERCOT IMM 2025, p. A-6](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf).

2. **Formula.** The optimization is the standard form, not ERCOT's own notation. The curve and the cap below it are protocol text. For up-reserve products $p$ with ASDC $D_p(\cdot)$:

$$
\min\;\sum_i c_i g_i+\sum_{i,p} o_{ip} r_{ip}-\sum_p\int_0^{Q_p} D_p(q)\,dq
\quad\text{s.t.}\quad \sum_i g_i=L\;[\lambda],\quad \sum_i r_{ip}=Q_p\;[\mathrm{MCPC}_p],\quad g_i+\sum_p r_{ip}\le \bar P_i
$$

   With a partly loaded unit the LMP becomes $\lambda=c_i+\mathrm{MCPC}_p-o_{ip}$, which the third question derives and tests.

   The curve, corrected 2026-12-28 from [Nodal Protocols Section 4](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx) (2026-12-01), 4.4.12(4), (6), (7) and (9), pp. 4-80 to 4-84 **[P]**, with $\mu^*$ and $\sigma^*$ from [ERCOT's parameter file](https://www.ercot.com/files/docs/2025/09/22/Aggregate-Operating-Reserve-Demand-Curve-AORDC-Regression-Fit-Parameters-for-RTC-B-Go-Live.xlsx) of 2025-09-22. ERCOT's texts were read on 2026-12-28 from another network, because ercot.com refuses this one:

$$
\mathrm{AORDC}(R)=\begin{cases}\mathrm{VOLL}, & R<3{,}000\\ \Big[1-\Phi\Big(\dfrac{R-3{,}000-\mu^*}{\sigma^*}\Big)\Big]\mathrm{VOLL}, & R\ge 3{,}000\end{cases}
$$

| VOLL | $\mu^*$ | $\sigma^*$ | 3,000 | 4,000 | 5,000 | 6,000 | 7,000 | 8,000 | 9,000 | 10,000 | Last MW at \$0.01 or more |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| \$5,000 | 675 | 1,524 | 3,355.43 | 2,077.82 | 961.54 | 317.78 | 72.82 | 11.35 | 1.19 | 0.08 | 10,702 |
| \$2,000 | 532 | 1,634 | 1,255.26 | 774.56 | 368.97 | 130.94 | 33.80 | 6.25 | 0.82 | 0.08 | 10,749 |

   I recomputed every value from the formula **[C]**. Four rules go with it:
   - *Sum rule.* The four up-reserve curves together equal the AORDC only above the minimum contingency level of 3,000 MW. Inside the first 3,000 MW they start at \$9,052 (Reg-Up), \$7,051 (RRS), \$5,050 (ECRS) and \$5,000 (Non-Spin) at a VOLL of \$5,000. Reg-Down is outside the AORDC and flat at VOLL.
   - *Remainder.* Every 1 MW step left after the AS Plan goes to Non-Spin until the price falls to \$0.01, without the floor. In [ERCOT's tool](https://www.ercot.com/files/docs/2025/10/08/Ancillary-Service-Demand-Curve-ASDC-Generator-and-Visualization-Tool.xlsm) a plan of 9,453 MW leaves 1,250 MW, from about \$0.37 down to \$0.01.
   - *Floor.* \$15 per MW per hour on every ASDC, only for the part that serves the AS Plan.
   - *Cap.* System Lambda and the MCPCs are capped at the VOLL in force. A bus LMP above VOLL becomes the greater of VOLL and LMP minus (System Lambda minus VOLL) ([Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), 6.5.7.3(14)(d)).

   The VOLL behind the curves falls to \$2,000 under the Emergency Pricing Program (System Lambda plus the energy deployment adder at or above \$5,000 for 12 hours in a rolling 24; 4.4.11(1)(a)(i), pp. 4-76 to 4-77) and after the peaker net margin threshold (4.4.11.1(3), p. 4-79).

3. **Source and wording.** The monitor's account **[S]**, from the [ERCOT IMM 2025 report](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). Where it differs from item 2, the protocols govern:
   - Go-live: "before RTC went live on December 5, 2025" (p. 8). "ERCOT implemented RTC in December 2025 and discontinued the ORDC."
   - The curves: "When ERCOT implemented RTC, it replaced the ORDC with a set of Ancillary Service Demand Curves (ASDCs) that define the penalty prices for shortages of each ancillary service. The individual ASDCs must aggregate to the same shape as the ORDC by Commission policy" (p. 125).
   - The aggregate: "The AORDC is a fixed curve that was formulated based on empirical pricing outcomes produced by the ORDC before the implementation of RTC. The AORDC is defined to 10,000 MW" (p. A-7). In the protocol 10,000 MW is a filter on the historical intervals used for the fit, not the end of the curve.
   - The extension: when the AS Plan for the four up-reserves is under 10,000 MW, "This excess volume is currently assigned to the ASDC for NSRS" (p. A-7). ERCOT procured nearly 1,400 MW of NSRS above plan on average from 2025-12-05 through February 2026 (p. A-8).
   - The floor: "ERCOT imposed a \$15 per MWh floor on any shortages of AS in the day-ahead and real-time markets through NPRR 1269" (p. 49).
   - NPRR 1268, sponsored by the monitor, also defines ASDCs (p. 12); the text in force is Section 4.4.12. VOLL behind the curves: the monitor says deep shortages are capped at \$5,000 and recommends \$35,000 to \$40,000 for the shallow segments (p. xi).
   - "ERCOT lists 'ASDC Review' as its top priority in its inventory of RTC Issues to Consider in 2026" (p. 125). The PUCT decided on 2026-08-20 that the ASDCs need not stay tied to the AORDC, and ERCOT expects to propose changes in 2027 **[P]** ([2026 biennial report](https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf), PDF p. 11).

4. **How it differs between markets.** ERCOT is the only market with a separate sloped curve per product that together fit a target shape. PJM uses two steps per service, MISO a sloped curve on total reserves only, NYISO steps, ISO-NE constants, SPP scarcity factors.

5. **Worked example, illustrative, solved with HiGHS** **[C]**. Case E4 in the code. Supply blocks: A 50,000 MW at \$25, B 8,000 MW at \$60, C 1,500 MW at \$300, D 500 MW at \$1,000. The curve is the AORDC at a VOLL of \$5,000 in 1 MW steps, with the \$15 floor inside an illustrative AS Plan of 8,600 MW. One aggregate product is my simplification. Corrected 2026-12-28; the earlier version used an invented stepped curve and gave \$75 at 53,800 MW and \$1,060 at 57,500 MW. The LMP is the change in the objective when load rises by 1 MW.

   | Load | Design | Energy dispatch | Reserves | AS price | LMP before the cap |
   |---:|---|---|---:|---:|---:|
   | 53,800 | Pre-RTC: 6,000 MW of AS fixed on block B | A 50,000, B 2,000, C 1,500, D 300 | 6,200 | Adder near 0 | \$1,000 + adder |
   | 51,800 | Post-RTC co-optimized | A 50,000, B 1,800 | 8,200 | \$15 (floor) | **\$75** |
   | 53,800 | Post-RTC co-optimized | A 50,000, B 3,800 | 6,200 | \$243.89 | **\$303.89** |
   | 57,500 | Post-RTC co-optimized | A 50,000, B 7,500 | 2,500 | \$5,000 | \$5,060, capped to **\$5,000** |
   | 59,400 | Post-RTC co-optimized | A 50,000, B 8,000, C 1,400 | 600 | \$5,000 | \$5,300, capped to **\$5,000** |

   In the post-RTC rows LMP minus AS price equals the marginal block's offer, \$60 or \$300, before the cap. The first row is deliberately extreme: all AS sits on the cheap block, so energy climbs the stack while cheap capacity idles. That is the monitor's point that the old constraint "often resulted in significantly more expensive energy dispatch solutions" (p. A-6).

6. **Published data.** Report types per [gridstatus code](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/ercot.py) **[S]**: 24893 DAM and SCED Ancillary Service Demand Curves (columns `ASType`, `DemandCurvePoint`, `Quantity`, `Price`, `RepeatedHourFlag`); 26382, 26383, 26384 hourly, daily and weekly RUC AS demand curves; 24891 Real-Time Clearing Prices for Capacity by SCED Interval; 24898 the 15-minute version; 24889 RTD Indicative Real-Time MCPC. `NP4-188-CD`, path `/np4-188-cd/dam_clear_price_for_cap`, filters `ancillaryType`, `MCPCFrom`, `MCPCTo` **[P]** — [ERCOT public API spec](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json). Corrected 2026-12-28 from "lists no ASDC or real-time MCPC path": the spec read that day lists ASDCs under `/np4-212-cd/dam_sced_as_demand_curves` (RUC versions under NP4-213, 214 and 215-CD) and real-time MCPCs under `/np6-331-cd/rt_clear_price_cap` and `/np6-332-cd/rt_clear_price_cap_sced`. I could not fetch any of these files. A request to `https://api.ercot.com/api/public-reports/np4-188-cd/dam_clear_price_for_cap?size=1` returned 403 **[L]**.

7. **Closest Turkish calculation.** None. Reserves are bought in separate capacity auctions, cleared before the energy markets (see the last question), and the reserve price never enters PTF or SMF.

#### Calculation 1.3: settlement after RTC, and the Reliability Deployment Price Adder

1. **What it produces, who pays.** Day-ahead AS awards became financial: "AS awards in the day-ahead market now function as financial positions, like energy awards." Virtual AS has been allowed since 2025-12-06 **[S]** — [ERCOT IMM 2025, p. A-4](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). The RDPA survives and "now produces separate price adders for energy and each AS product. The real-time market is run in two instances: one based on realized operating conditions and one counterfactual, as if no reliability actions had been taken. The AS RDPA is the difference in MCPCs for each AS product between these two runs" **[S]** — same source, p. A-10.

2. **Formula.** Corrected 2026-12-28 from my two-settlement reading to the protocol text, [Nodal Protocols Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx) (2026-12-01), 6.7.2.2, p. 6-323, for Reg-Up **[P]**. Dollars per QSE $q$ and 15-minute interval, positive means the QSE pays:

$$
\mathrm{RTRUIMBAMT}_q=-\Big[\sum_r\Big(\mathrm{RTRUREV}_{q,r}-\tfrac14\,\mathrm{PCRUR}_{r,q}\,P\Big)-\tfrac14\,\mathrm{DASARUQ}_q\,P+\tfrac14\,(\mathrm{RUTP}_q-\mathrm{RUTS}_q)\,P\Big]
$$

$$
\mathrm{RTRUREV}_{q,r}=\tfrac14\,\mathrm{RTRUAWD}_{q,r}\,\mathrm{RTMCPCRUR}_{q,r},\qquad P=\sum_y \mathrm{RNWF}_y\,(\mathrm{RTMCPCRUS}_y+\mathrm{RTRDPARUS}_y)
$$

| Term | Meaning | Unit |
|---|---|---|
| $P$ | RTMCPCRU, the 15-minute Reg-Up price (6.6.1.6(1), p. 6-151) | \$/MW per hour |
| RTMCPCRUS, RTRDPARUS | MCPC and deployment adder of SCED interval $y$ | \$/MW per hour |
| RNWF | The interval's share of the 15 minutes, by seconds | none |
| RTRUAWD, PCRUR | Real-time and day-ahead award of resource $r$ | MW |
| RTMCPCRUR | The same price, weighted by award × seconds for resource $r$ | \$/MW per hour |
| DASARUQ | Self-arranged quantity | MW |
| RUTP, RUTS | Reg-Up trades bought and sold | MW |

   Reg-Down (6.7.2.3), RRS (6.7.2.4), Non-Spin (6.7.2.5) and ECRS (6.7.2.6) have the same form. A day-ahead award with no resource behind it is charged back in full, $\tfrac14\,\mathrm{DARUOAWD}\,P$. The day-ahead leg, award times day-ahead MCPC, still rests on the monitor (p. A-4).

3. **Source.** *RDPA.* The price of the pricing run minus the price of the dispatch, a "positive difference" (6.5.7.3.1(2)(o) and (p)). During firm load shed under EEA Level 3 it is VOLL minus the SCED price. *Who pays.* 6.7.1 (p. 6-317) shares the day-ahead AS cost by real-time hourly load ratio share, and 6.7.3 (p. 6-343) charges the net of the real-time amounts to load by the same share. *Energy price.* $\mathrm{RTSPP}=\max\big(-251,\ \sum_y\mathrm{RNWF}_y(\mathrm{RTLMP}_y+\mathrm{RTRDPA}_y)\big)$ (6.6.1.1, p. 6-139). All **[P]**, read 2026-12-28.

4. **How it differs between markets.** This is the same two-settlement structure NYISO's tariff uses for regulation and reserves. ISO-NE's day-ahead product adds a strike-price close-out.

5. **Worked example** **[C]**. Prices are real averages, Reg-Up \$3.57 day-ahead and \$1.20 real-time, 2025-12-05 through February 2026 (Table A2, which misprints the start as "December 5, 2026") **[P]**. MW are illustrative: 50 MW day-ahead, 40 MW real-time. Day-ahead credit $50\times 3.57=178.50$. Per 15 minutes $\mathrm{RTRUIMBAMT}=-(\tfrac14\cdot40\cdot1.20-\tfrac14\cdot50\cdot1.20)=+3.00$, a charge, so \$12.00 for the hour; net **\$166.50**. The result is unchanged by the 2026-12-28 correction.

6. **Published data.** As in 1.2.

7. **Closest Turkish calculation.** The KÜPST and imbalance layers settle deviations from a day-ahead plan, but for energy. Turkish reserve awards have no real-time buy-back price.

Measured outcomes since go-live, 2025-12-05 through February 2026 **[P]** — [ERCOT IMM 2025, Tables A1 to A3](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf):

| Product | Duration rule for storage | Avg day-ahead | Avg real-time | Shortage hours | Avg MW short | Avg MCPC in shortage |
|---|---|---:|---:|---:|---:|---:|
| Reg Up | 30 min | \$3.57 | \$1.20 | none | none | none |
| Reg Down | not listed | \$1.79 | \$1.13 | none | none | none |
| RRS | 30 min | \$3.30 | \$0.41 | 1.6 | 35.2 | \$131.6 |
| ECRS | 1 hour | \$3.67 | \$0.71 | 4.0 | 214.6 | \$78.0 |
| NSRS | 4 hours | \$3.94 | \$1.10 | 25.9 | 702.2 | \$22.5 |
| Energy | 5 min | \$50.21 | \$37.03 | n/a | n/a | n/a |

### Inferences
- **The adder and the ASDC are the same idea in different places.** Under the adder, value was computed after dispatch and could not change dispatch. Under ASDCs it sits in the objective, so the optimizer trades energy against reserves. Same economics, different behaviour during tight hours.
- **The AORDC constraint turns NSRS into the residual.** The curve runs to 10,702 MW at a VOLL of \$5,000 while the AS Plan is smaller, and the last curve absorbs the rest at low prices. A plan of 8,600 MW leaves 2,102 MW, from \$3.07 down to \$0.01 (corrected 2026-12-28 from 1,400 MW at the floor). For a data product, NSRS awards above plan are a modelling artefact to flag, not a sign of tightness.
- **For a price forecaster, the old `RTORPA` history has no direct continuation.** Any backtest crossing 2025-12-05 needs a regime flag. The monitor says it can no longer produce the adder series at all.
- **\$15 can set the price when reserves sit just under the AS Plan.** The formula gives less than \$15 beyond 7,862 MW, so inside a larger plan the floor binds, as in the 51,800 MW row of E4. The remainder above the plan has no floor. I have not measured how often this binds.

### Gaps
- The seasonal $\mu,\sigma$ in numbers. ERCOT's table NP6-576-ER is no longer served, and the 2026 biennial report plots the values (PDF p. 55, Figure 32) without printing them. The later $X$, VOLL and mean shifts are confirmed, see Calculation 1.1.
- Closed 2026-12-28: the numeric AORDC, the split into ASDCs, the floor and the cap (Calculation 1.2).
- Whether the CDR schema on GitHub still reflects production after RTC+B.
- Closed 2026-12-28: who bears AS costs after RTC (Calculation 1.3). Still open: the protocol section that pays the day-ahead AS award.

## How do PJM, MISO, NYISO, ISO-NE, CAISO and SPP price reserve shortages, including penalty factors and demand curves?

### Takeaway
Five of the six put a soft reserve requirement inside the dispatch, so a shortage sets a shadow price that flows into LMP: PJM two steps at \$850 and \$300, MISO a flat \$600 step and, below the largest contingency, an LOLP curve held between \$1,100 and \$6,000 (corrected 2026-12-28, see Calculation 2.2), NYISO ten steps from \$20 to \$750, ISO-NE constants of \$50 to \$1,500 plus a capacity performance charge, SPP scarcity factors up to \$1,100. CAISO's tariff could not be reached, so its values are unconfirmed.

### Cited Findings

**Side by side, as of 2026-11-01.**

| Market | Curve shape | Top reserve price in the rule | Additive across products? | Energy offer cap | Source date |
|---|---|---|---|---|---|
| ERCOT | Sloped per product, together equal to a fixed AORDC above 3,000 MW | Reserve prices capped at VOLL, \$5,000 | Co-optimized | \$5,000 day-ahead, \$2,000 real-time | Nodal Protocols 2026-12-01. Corrected 2026-12-28 |
| PJM | 2 steps per service | \$850; sync price capped at \$1,700 | Yes, capped | \$2,000 | M11 Rev. 138, 2026-12-01 |
| MISO | Flat \$600 from the requirement down to the MSSC; below it $35{,}000\times$ LOLP, held between \$1,100 and \$6,000. Corrected 2026-12-28 | \$6,000 ORDC; LMP cap \$10,000 | Yes, sum capped at VOLL | \$1,000, up to \$2,000 if verified | Schedule 28 (46.0.0), 2026-08-04; BPM-002-r27, 2026-09-30 |
| NYISO | Steps by location | \$750 NYCA 30-min and 10-min, \$775 spin | Yes, cascaded | not read | MST pages 2026-09-16 |
| ISO-NE | Constants (RCPF) | \$1,500 ten-minute | Yes, cascaded | not read | MR1 pages 2026-11-01 |
| SPP | Factor × cap | \$1,100 contingency; \$600 regulation | Yes, stated as additive | \$1,000 safety net; \$2,000 virtual | Protocols v121, 2026-11-03 |
| CAISO | Not confirmed | Not confirmed | Not confirmed | Not confirmed | Tariff unreachable |

Sources in each calculation below. FERC requires the trigger everywhere it has jurisdiction: "Each Commission-approved independent system operator and regional transmission organization must trigger shortage pricing for any interval in which a shortage of energy or operating reserves is indicated during the pricing of resources for that interval" **[P]** — [18 CFR 35.28(g)(1)(iv)(A)](https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28).

**How far shortage prices actually reach.** NYISO's monitor: "Resources in ISO-NE and PJM can receive \$4,000 to \$12,000 per MWh during relatively small shortages, compared to \$750 to \$3,000 per MWh in NYISO even during deep shortages" **[S]** — [NYISO MMU, 2025 State of the Market](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf). Those upper figures include capacity performance charges and predate ISO-NE's rate cut in 2026-09.

#### Calculation 2.1: PJM reserve penalty factors and shortage LMP

1. **What it produces, who pays.** Three prices every five minutes: SRMCP (synchronized), NSRMCP (non-synchronized), SecRMCP (30-minute secondary). Assigned resources are paid the clearing price where they are located **[P]** — [PJM Manual 11 Rev. 138, section 4.4.5](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf). Charges and lost opportunity cost credits follow Manual 28 sections 6, 7 and 19 **[P]** — [PJM Manual 28 Rev. 105](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf). The LMP rises through the same shadow prices.

2. **Formula** **[P]** — [M11 sections 2.8, 2.9, 4.3, 4.3.3, 4.4.5](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf).

$$
\mathrm{SR}^{rel}=k_t\cdot LSC,\qquad \mathrm{PR}^{rel}=1.5\cdot \mathrm{SR}^{rel},\qquad \mathrm{M30}^{rel}=\max(\mathrm{PR}^{rel},\;3000,\;\text{largest gas contingency})
$$

$$
D_s(q)=\begin{cases}850 & q\le s^{rel}\\ 300 & s^{rel}<q\le s^{rel}+190+a\\ 0 & \text{otherwise}\end{cases}\qquad s\in\{\mathrm{SR},\mathrm{PR},\mathrm{M30}\}
$$

$$
\mathrm{SecRMCP}=\pi_{30},\quad \mathrm{NSRMCP}=\min(\pi_{30}+\pi_{PR},\;1{,}275),\quad \mathrm{SRMCP}=\min(\pi_{30}+\pi_{PR}+\pi_{SR},\;1{,}700)
$$

$$
\mathrm{LMP}^{energy}_{\max}=2{,}000+1{,}700=3{,}700\ \$/\text{MWh, plus or minus congestion and losses}
$$

| Term | Meaning | Unit |
|---|---|---|
| $LSC$ | Largest Single Contingency, dynamic in real time | MW |
| $k_t$ | Multiplier on LSC. 1.30 from 2023-05-19 to 2026-01-08, 1.20 from 2026-01-09, per the IMM | none |
| $a$ | Additional reserves for heavy load | MW |
| $\pi_{SR},\pi_{PR},\pi_{30}$ | Shadow price of each requirement from the pricing run, LPC | \$/MWh |
| 3,000 | The 30-minute floor in M11's table | MW |

3. **Source and wording.** M11 section 4.3.3: "The penalty factor represents the price at which reserves will be valued if the desired reserve MW cannot be met with the available reserves on the system, and also acts as a price cap beyond which reserves will not be procured through market clearing." Section 2.9: "The maximum energy component of LMP achievable during a Reserve Shortage is the \$2,000/MWh energy offer cap, plus \$1,700/MWh (two times the Penalty Factors from the first step on the demand curves)." The additive form is stated in section 2.8 for voltage reduction events: "Synchronized Reserve Clearing Price = Synchronized Reserve Penalty Factor + Primary Reserve Penalty Factor + 30-minute Reserve Penalty Factor (capped at 2 * Penalty Factor)." M11 section 4.4.5.1 adds a sentence that sits awkwardly with the caps: "The price for each reserve product will not exceed the greater of the price cap for the reserve product or the sum of the penalty factor and the prices for the lower quality reserve products for the same location." The requirement history is from the IMM: "From May 19, 2023, through January 8, 2026, PJM inappropriately set the synchronized reserve reliability requirement to 130 percent of the MSSC" and "On January 9, 2026, PJM decreased the size of the synchronized reserve reliability requirement in the RTO Reserve Zone to 120 percent of the MSSC, in effect setting the primary reserve reliability requirement to 180 percent of the MSSC" **[P]** — [IMM Q2 2026, section 10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf). M11 itself says only that PJM "may schedule additional Contingency Reserves on a temporary basis".

4. **How it differs between markets.** PJM's steps do not depend on system risk. The IMM calls the ORDC values "administrative" and opposes raising them; PJM is pursuing changes in the Reserve Certainty Senior Task Force **[S]** — [IMM Q2 2026, section 3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf). PJM also applies shortage only from the pricing run (LPC), not the dispatch run.

5. **Worked example, illustrative, solved with HiGHS** **[C]**. Case E5. LSC 1,210 MW, the M11 figure; $k=1.2$ gives SR 1,452, PR 2,178, M30 3,000 reliability MW, each plus 190 extended. Units: U1 40,000 MW at \$35 can give 1,000 MW of sync; U2 2,000 MW at \$60 can give 800 MW. Offline: 800 MW non-sync, 1,000 MW secondary, offered at zero.

   | Load | Sync | $\pi_{SR}$ | $\pi_{PR}$ | $\pi_{30}$ | Raw SRMCP | Capped SRMCP | NSRMCP | SecRMCP | LP LMP | LMP after the \$3,700 ceiling |
   |---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
   | 40,000 | 1,642 | 25 | 0 | 0 | 25 | 25 | 0 | 0 | 60 | 60 |
   | 40,500 | 1,500 | 300 | 300 | 0 | 600 | 600 | 300 | 0 | 635 | 635 |
   | 40,750 | 1,250 | 850 | 850 | 300 | 2,000 | 1,700 | 1,150 | 300 | 2,035 | **2,035** |
   | 41,100 | 900 | 850 | 850 | 850 | 2,550 | 1,700 | 1,275 | 850 | 2,585 | **2,585** |

   The first row has no shortage, and the \$25 is pure opportunity cost: U1 gives up energy margin $60-35$. In row 3, $2{,}035=35+850+850+300$. The reserve caps limit what reserve is paid, not LMP. The energy component keeps the full sum of the shadow prices, and only its own \$3,700 ceiling can cut it, applied to the pricing run's result outside the optimization **[P]** — [PJM, 2023-03-07, pp. 4-6](https://www.pjm.com/-/media/DotCom/markets-ops/energy/real-time/reserve-shortage-pricing-paper.pdf); [IMM Q3 2026, section 3, PDF p. 130](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec3.pdf). Corrected 2026-12-28: rows 3 and 4 gave \$1,735. A resource paid sync reserve at the cap for 100 MW over one interval earns $100\times 1{,}700/12=$ **\$14,166.67**.

6. **Published data.** Data Miner 2 feeds `reserve_market_results` and `da_reserve_market_results`, with fields including `service`, `mcp`, `mcp_capped`, `reg_ccp`, `reg_pcp`, `as_req_mw`, `total_mw`, `as_mw` **[S]** — [gridstatus client code](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/pjm.py). M11 names `http://dataminer2.pjm.com/feed/ancillary_services_fivemin_hrl` **[P]**. `https://dataminer2.pjm.com/feed/ancillary_services_fivemin_hrl` returned the page shell, 200, and `https://api.pjm.com/api/v1/ancillary_services_fivemin_hrl?rowCount=1` returned 403 with no key **[L]**. How often: 102 five-minute intervals with shortage pricing on 23 days in January to June 2026, 40 of them in the cold weather including Winter Storm Fern, while 2,330 intervals had at least one RT SCED solution short **[P]** — [IMM Q2 2026, section 3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf).

7. **Closest Turkish calculation.** Turkey's analogue of a penalty is not a price on missing reserves but a non-delivery charge on a provider who fails, Art. 30 of the Yan Hizmetler regulation, 25% of the capacity price (last question). TEİAŞ has no \$/MW value at which it stops buying reserve inside an energy clearing.

#### Calculation 2.2: MISO ORDC and the other reserve demand curves

1. **What it produces, who pays.** MCPs for Regulating, Spinning and Supplemental Reserve, Up and Down Ramp Capability and Short-Term Reserve, for each Reserve Zone and dispatch interval. Under scarcity, "the Demand Curve sets the price and the supply curve determines the amount supplied". Settlement in the Market Settlements guide: amounts are paid to the Asset Owner and costs distributed by the Cost Distribution charge types **[P]** — [BPM-002-r27 section 5.2](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip), [MS-OP-029-r61, effective 2026-11-11](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip).

2. **Formula** **[P]** — [Tariff Schedule 28](https://docs.misoenergy.org/miso12-legalcontent/Schedule_28_-_Demand_Curves_for_Operating_Reserve_and_Regulating_Reserve.pdf) Section III (46.0.0, effective 2026-08-04) for the curve, BPM-002-r27 section 5.2.3 for the price sums. The cases form is how I write the prose rule. Corrected 2026-12-28: LOLP enters only below the MSSC. The earlier version took the higher of \$600 and $35{,}000\times$ LOLP between the MSSC and the requirement, where the tariff sets a flat \$600. The tariff names the LOLP curve but prints no table; MISO charted it in its [filing of 2026-06-01, PDF p. 18](https://cdn.misoenergy.org/2026-06-01%20Docket%20No.%20ER26-2705-000761282.pdf).

$$
\mathrm{ORDC}(R)=\begin{cases}0 & R\ge Req\\ 600 & MSSC\le R<Req\\ \min\Big\{6{,}000,\;\max\big[1{,}100,\;35{,}000\cdot\mathrm{LOLP}(R)\big]\Big\} & R<MSSC\end{cases}
$$

$$
\mathrm{MCP}_{REG}=OR+RS+RR+GOR+GRS,\quad \mathrm{MCP}_{SPIN,G}=OR+RS+GOR+GRS,\quad \mathrm{MCP}_{SUPP,G}=OR+GOR
$$

$$
\mathrm{MCP}_{SPIN,D}=OR+RS,\quad \mathrm{MCP}_{SUPP,D}=OR,\quad \mathrm{MCP}_{URCP}=URCP,\quad \mathrm{MCP}_{STR}=STR
$$

| Curve | Price | Note |
|---|---|---|
| Market-wide Operating Reserve | As above | Stepped in SCED |
| Regulating Reserve | $\max(100,\ \text{Monthly Average Peaker Proxy Price})$ | Zero at or above requirement |
| Regulating plus Spinning | \$98 for any shortage since 2026-08-04 | One step, [Tariff Schedule 28](https://docs.misoenergy.org/miso12-legalcontent/Schedule_28_-_Demand_Curves_for_Operating_Reserve_and_Regulating_Reserve.pdf) V (46.0.0), 196 FERC ¶ 61,099. Corrected 2026-12-28; before that date \$65 applied from 90% to 100% of requirement |
| Up Ramp Capability | \$5 to \$96 since 2026-08-04 | The higher of Pricing VOLL × LOLP and \$98 × the probability of missing the Regulating plus Spinning requirement, Schedule 28 VI (46.0.0), 196 FERC ¶ 61,099. Corrected 2026-12-28 from \$5. Reserve zone minimum \$20 (BPM-002-r27, 5.2.2.5) |
| Short-Term Reserve | \$500 below 2,500 MW cleared, \$478 to 2,600, \$434 to 2,800, \$394 to 2,900, \$393 to 3,000, \$100 from there to the requirement | Six steps, Schedule 28 VIII (46.0.0). Corrected 2026-12-28 from one \$100 step |

| Term | Meaning | Unit |
|---|---|---|
| $OR$ | Shadow price of market-wide Operating Reserve balance | \$/MW |
| $RS$ | Shadow price of Regulating plus Spinning | \$/MW |
| $RR$ | Shadow price of Regulating Reserve | \$/MW |
| $GOR,GRS$ | Shadow prices of the generation-based minimums | \$/MW |
| Pricing VOLL | \$10,000, price cap and EEA3 administrative price | \$/MWh |
| System VOLL | \$35,000, ORDC scaling, from a composite \$36,888 | \$/MWh |
| $MSSC$ | Most severe single contingency | MW |

3. **Source and wording.** "There are two kinds of Value of Lost Load: (1) Value of Lost Load – Pricing (Pricing VOLL), which defaults to \$10,000/MWh to be used as a price cap and an administrative price; and (2) Value of Lost Load - System (System VOLL) which shall be equal to \$35,000/MWh to be used to scale the ORDC." Circuit breakers cut Pricing VOLL to \$5,000 after four hours of EEA3 load shedding or when shortage persists at the day-ahead close, then to \$2,000 at a further close. The \$600 step is the \$500 minimum Tier I emergency floor plus the \$100 contingency reserve offer cap. Revision r26, effective 2025-09-30, brought them in ("updates for VOLL and UDE"), and r27, effective 2026-09-30, keeps them **[P]** — [BPM-002-r27, section 5.2.1, PDF pp. 208-209](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip). The monitor confirms that MISO reformed the curves "to reflect a value of lost load of \$35,000 per MWh, capped at \$10,000 per MWh for deep shortages" **[S]** — [MISO IMM, 2025 State of the Market](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf).

   Two errors in the document set, so nobody copies them. Attachment D section 7.3.7 still says VOLL "is currently set at \$3,500 per MWh". Section 5.2.2.1 gives the minimum Tier II floor as \$1,100 in one sentence where section 5.2 gives \$1,000; \$1,000 plus \$100 is what yields the \$1,100 step **[P]** — same zip.

4. **How it differs between markets.** MISO is the only one that separates the VOLL scaling the curve (\$35,000) from the VOLL capping the price (\$10,000). Ex post prices use ELMP, which lets fast-start units and their start-up and no-load costs set price **[P]**.

5. **Worked examples.**
   - **Published example reproduced with HiGHS** **[C]**, case E2, BPM section 5.2.5.2. Load 1,475 MW, two 800 MW units, 50 MW Regulation, 100 MW Regulation plus Spin, 150 MW Operating Reserve, scarcity \$1,100. My solver output matches every published number: G1 675 MW, G2 800 MW, 25 MW short, $OR=1{,}100$, $RS=0$, $RR=1$, **LMP \$1,117**, Regulation \$1,101, Spin and Supplemental \$1,100.
   - **Curve shape, illustrative** **[C]**. Requirement 2,400 MW, MSSC 1,100 MW, a made-up normal LOLP with $\sigma=900$ MW:

   | Cleared reserve | LOLP | $35{,}000\times$LOLP | ORDC price | Which term sets it | LMP with \$60 energy, \$3 reserve offer |
   |---:|---:|---:|---:|---|---:|
   | 2,300 | 0.0053 | 186 | \$600 | Flat step | \$657 |
   | 1,500 | 0.0478 | 1,673 | \$600 | Flat step; still above the MSSC. Corrected 2026-12-28 from \$1,673 and \$1,730 | \$657 |
   | 1,050 | 0.1217 | 4,259 | \$4,259 | LOLP, floor \$1,100 not binding | \$4,316 |
   | 400 | 0.3284 | 11,493 | \$6,000 | Cap | \$6,057 |

6. **Published data.** `https://docs.misoenergy.org/marketreports/20261030_asm_expost_damcp.csv` and `20261030_asm_rtmcp_prelim.csv` both returned 200 with no login; `20261030_asm_rtmcp_final.csv` returned 404 **[L]**. Columns: node or zone, then `MCP Type`, then `HE 1` to `HE 24`, in EST. Types: `GENREGMCP`, `DEMREGMCP`, `GENSPINMCP`, `DEMSPINMCP`, `GENSUPPMCP`, `DEMSUPPMCP`, `SERREGMCP`, plus `REGMILEAGEMCP` in real time **[L]**. Ramp and STR prices are not in these two files **[L]**. MISO-wide values for 2026-10-30 **[L]**:

   | Type | Day-ahead avg, min, max | Real-time prelim avg, min, max |
   |---|---:|---:|
   | `GENREGMCP` | 20.08, 17.16, 28.03 | 17.07, 12.57, 24.86 |
   | `GENSPINMCP` | 2.82, 0.50, 7.00 | 1.16, 0.18, 3.85 |
   | `GENSUPPMCP` | 0.26, 0.18, 1.35 | 0.16, 0.15, 0.17 |
   | `REGMILEAGEMCP` | Not in file | 1.00, 0.66, 1.65 |

   The broker endpoints `getexantelmp` and `getlmpconsolidatedtable` returned 200 with `{"error": "no data"...}` **[L]**.

7. **Closest Turkish calculation.** The price limit procedure in the baseline also contains a VOLL, with the cap meant to fall toward 12.5% of VOLL after 20 capped hours, but the rule is suspended and the cap is administered. MISO's market price circuit breaker and Turkey's suspended 20-hour rule both cut the cap during long scarcity. MISO's is live.

#### Calculation 2.3: NYISO operating reserve demand curves and cascading

1. **What it produces, who pays.** Spinning, 10-Minute Non-Synchronized and 30-Minute Reserve prices for West, East, Southeast, New York City and Long Island, day-ahead hourly and real-time per interval. Suppliers are paid on schedules, with real-time balancing **[P]** — [NYISO MST Rate Schedule 4, pages effective 2026-09-16, docket ER25-2382-002](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf).

2. **Formula** **[P]** — MST 15.4.4.3, 15.4.5.1, 15.4.7. Prices are sums of shadow prices:

$$
P^{West}_{30}=SP_1,\quad P^{West}_{10}=SP_1+SP_2,\quad P^{West}_{Spin}=SP_1+SP_2+SP_3
$$

$$
P^{East}_{Spin}=SP_1+\dots+SP_6,\quad P^{SENY}_{Spin}=SP_1+\dots+SP_9,\quad P^{NYC}_{Spin}=SP_1+\dots+SP_{12},\quad P^{LI}_{Spin}=\sum_{i=1}^{9}SP_i+SP_{13}+SP_{14}+SP_{15}
$$

   Curve for the NYCA 30-minute requirement, where $T$ is the target level, $U$ the 30-minute Uncertainty Reserve Requirement, $d=T-q$ the shortage:

| Shortage $d$ | Price, \$/MW |
|---|---:|
| $d\le 0$ | 0 |
| $0<d<U$ | 20 |
| $U\le d<200+U$ | 40 |
| $200+U\le d<325+U$ | 100 |
| $325+U\le d<380+U$ | 175 |
| $380+U\le d<435+U$ | 225 |
| $435+U\le d<490+U$ | 300 |
| $490+U\le d<545+U$ | 375 |
| $545+U\le d<600+U$ | 500 |
| $600+U\le d<655+U$ | 625 |
| $d\ge 655+U$ | 750 |

   Other curves, each price applied up to the target:

| Requirement | Below target minus $U$ | Within $U$ of target |
|---|---:|---:|
| Total Spinning | \$775 (single step) | n/a |
| East Spinning; SENY Spinning | \$40 | n/a |
| NYC Spinning; Long Island Spinning | \$25 | n/a |
| Total 10-minute | \$750 | \$40 |
| East 10-minute | \$775 | \$40 |
| SENY 10-minute | \$40 | n/a |
| NYC 10-minute; Long Island 10-minute | \$25 | \$20 |
| East 30-minute | \$40 | \$20 |
| SENY 30-minute | \$500 below the extra SENY target band, \$40 in that band | \$20 |
| NYC 30-minute; Long Island 30-minute | \$25 | \$20 |

   Regulation curve, 15.3.7, shortage $d$ against the hourly target: \$25 for $0<d<25$, \$525 for $25\le d<80$, \$775 for $d\ge 80$ **[P]**.

3. **Source and wording.** "The ISO shall substitute higher quality Operating Reserves in place of lower quality Operating Reserves, when doing so lowers the total as-bid cost." "The market clearing price of higher quality Operating Reserves will not be set at a price below the market clearing price of lower quality Operating Reserves." Uncertainty: requirements are calculated "with the objective of ensuring that there is a 95 percent probability that uncertainty reserves will be sufficient to offset the net effect of uncertainty in these forecasts", and the rule applies to the day-ahead 30-minute and real-time 10- and 30-minute requirements **[P]** — [MST 15.4.4.3, 15.4.7](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf). Scarcity Reserve Requirements are added during EDRP and SCR activations, with separate curves (15.4.6.1.1, 15.4.6.2).

4. **How it differs between markets.** NYISO is the only market here with a 95% statistical uncertainty adder written into its curve definitions, and it has the most locations. Base requirements are 1,310 MW of 10-minute and 2,620 MW of 30-minute reserves **[S]** — [NYISO MMU 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf). The monitor recommends raising the curves and reports that Dynamic Reserves targets 2028 **[S]** — same source.

5. **Worked example, illustrative except for the two targets** **[C]**. $T=2{,}620$, $U=150$, 30-minute cleared 2,100, so $d=520$, which falls in $475\le d<530$: $SP_1=$ \$175. 10-minute target 1,310, $U_{10}=100$, cleared 1,250, so $d=60<100$: $SP_2=$ \$40. Spinning met: $SP_3=0$. East 30-minute within $U$: $SP_4=$ \$20.
   - West 30: \$175. West 10: \$215. West Spin: \$215.
   - East 30: \$195. East Spin: $175+40+0+20=$ **\$235**.
   - LBMP with a \$70 marginal energy bid, on a West spinner with zero availability bid: $70+215=$ **\$285/MWh**.
   - Regulation short 50 MW: **\$525/MW**.

6. **Published data.** Dataset names `rtasp` and `damasp` **[S]** — [gridstatus client code](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py). `http://mis.nyiso.com/public/csv/rtasp/20261030rtasp.csv` did not resolve from this machine **[L]**.

7. **Closest Turkish calculation.** Cascading has no Turkish equivalent because PFK and SFK are separate auctions. The uncertainty idea does: Art. 13(1)(b) has TEİAŞ announce a minimum and maximum range of the reserve it expects to need, set under the Grid Regulation (Elektrik Şebeke Yönetmeliği), but it is a quantity range, not a price.

#### Calculation 2.4: ISO-NE reserve constraint penalty factors, capacity performance and DASI

1. **What it produces, who pays.** Real-time reserve clearing prices for TMSR, TMNSR, TMOR by zone, integrated hourly. Separately, Capacity Performance Payments that move money between resources when a scarcity condition exists: "The resulting Capacity Performance Payment for an interval may be positive or negative." Day-ahead ancillary services credits go to obligation holders and are charged to Real-Time Load Obligation pro rata; close-out charges flow back to load the same way **[P]** — [Market Rule 1, III.2.7A, III.3.2.1(q), pages effective 2026-11-01, docket ER26-105-000](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf), [III.13.7.2](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf).

2. **Formula** **[P]**.

| Requirement | RCPF, \$/MWh |
|---|---:|
| Ten-Minute Reserve (TMSR + TMNSR, system) | 1,500 |
| Minimum Total Reserve (TMSR + TMNSR + TMOR, excludes Replacement) | 1,000 |
| Zonal Reserve | 250 |
| Total Reserve (includes Replacement) | 250 |
| Ten-Minute Spinning (TMSR) | 50 |

   Non-shortage price: "the highest unit-specific Real-Time Reserve Opportunity Cost", where opportunity cost is "the difference between (i) the Real-Time Energy LMP at the Location for the Resource and (ii) the offer price associated with the re-dispatch" (III.2.7A(b)). Prices cascade up: "from TMOR to TMNSR to TMSR".

$$
P_{TMOR}=\pi_{MinTot},\qquad P_{TMNSR}=\pi_{10}+P_{TMOR},\qquad P_{TMSR}=\pi_{Spin}+P_{TMNSR}
$$

   Capacity performance, III.13.7.2:

$$
BR_t=\min\left(1,\ \frac{Load_t+ReserveReq_t}{\sum CSO}\right),\quad
Score_{r,t}=ACP_{r,t}-CSO_r\cdot BR_t,\quad
Pay_{r,t}=Score_{r,t}\cdot Rate
$$

| Rate period | Rate, \$/MWh |
|---|---:|
| 2018-06-01 to 2021-05-31 | 2,000 |
| 2021-06-01 to 2024-05-31 | 3,500 |
| 2024-06-01 to 2025-05-31 | 5,455 |
| 2025-06-01 to 2026-08-31 | 9,337 |
| From 2026-09-01 | **3,500** |

   Day-Ahead Ancillary Services, III.1.8.2 and III.3.2.1(q):

$$
K_h=\max\Big(\max(\hat P^{hub}_h+10,\ 0),\ F_d\Big),\quad
\text{Credit}=Q\cdot P^{DA},\quad
\text{Close-out}=Q\cdot\max(P^{hub,RT}_h-K_h,\ 0)
$$

| Term | Meaning | Unit |
|---|---|---|
| $ACP$ | Actual Capacity Provided: output plus Reserve Quantity for Settlement, at or above zero | MWh per interval, my unit reading |
| $CSO$ | Capacity Supply Obligation | MW |
| $\hat P^{hub}$ | ISO forecast of the hourly Real-Time Hub Price | \$/MWh |
| $F_d$ | Daily floor: marginal cost of an efficient distillate combustion turbine, with emissions cost | \$/MWh |
| $Q$ | Day-Ahead Ten-Minute Spinning, Non-Spinning, Thirty-Minute or Energy Imbalance Reserve obligation | MWh |

3. **Source and wording.** A Capacity Scarcity Condition exists for an interval when the reserve price "is set based on the Reserve Constraint Penalty Factor pricing for: (i) the Minimum Total Reserve Requirement; (ii) the Ten-Minute Reserve Requirement; or (iii) the Zonal Reserve Requirement", but not "if the Reserve Constraint Penalty Factor pricing results only because of resource ramping limitations that are not binding on the energy dispatch" (III.13.7.2.1). So the \$50 spinning factor and the \$250 Total Reserve factor do not trigger it, while the \$250 Zonal factor does. "The final Forward Capacity Auction was held in February 2024 ... and no Forward Capacity Auctions shall be held thereafter" **[P]** — [III.13](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf). Day-ahead penalty factors equal the real-time ones, III.2.6.2(c).

4. **How it differs between markets.** ISO-NE is the only one of these with an option-style day-ahead reserve product and the only one with a capacity charge that switches on from a reserve price. PJM has a capacity performance regime too, but it is outside this note's scope and I did not read it.

5. **Worked examples, illustrative** **[C]**.
   - *Cascade.* Minimum Total, Ten-Minute and Spinning all short: TMOR \$1,000, TMNSR \$2,500, TMSR **\$2,550**. A zonal shortage adds \$250: **\$2,800**. I read Minimum Total and Total as alternatives rather than additive, following the wording of III.2.6.2(a)(i) for the day-ahead market.
   - *Performance.* $BR=(20{,}000+2{,}300)/28{,}000=0.7964$. Resource A, CSO 300 MW, delivering 340 MW for five minutes: $(340-0.7964\times 300)\times 5/60=8.423$ MWh, times \$3,500 = **+\$29,479**. Resource B, same CSO, forced out: $-19.911$ MWh = **−\$69,688** for one five-minute interval. Under the old \$9,337 they would be +\$78,642 and −\$185,906. I applied $5/60$ to both terms because the rule states no conversion and the rate is \$/MWh.
   - *DASI.* Forecast hub \$62, plus \$10 is \$72. Floor \$110. Strike = \$110. Hourly RT hub \$260, close-out rate \$150. 100 MWh of TMSR at \$18: credit \$1,800, close-out \$15,000. Unit did not run: **−\$13,200**. Unit ran at \$100 cost: energy margin \$16,000, net **+\$2,800**.

6. **Published data.** `https://www.iso-ne.com/transform/csv/fiveminlmp/current?type=prelim` returned 403 **[L]**, so I did not test the reserve price reports. The gridstatus client has a method for final five-minute reserve zone prices **[S]** — [isone.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/isone.py).

7. **Closest Turkish calculation.** Two matches. Performance payments resemble the capacity mechanism's Art. 5(5), where a plant delivering under 80% of instructed energy in a month loses that month's payment, except that ISO-NE's runs both ways and pays over-performers. The DASI close-out resembles KÜPST only loosely: each is a charge tied to real-time prices for failing to back a day-ahead position.

#### Calculation 2.5: SPP scarcity pricing

1. **What it produces, who pays.** Demand curve prices for Contingency Reserve, Regulation-Up, Regulation-Down, Ramp Capability Up and Down, and Uncertainty Reserve, in both DA Market and RTBM, on a Balancing Authority Area or Reserve Zone basis **[P]** — [SPP Integrated Marketplace Protocols v121, 2026-11-03, section 4.1.5](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip).

2. **Formula** **[P]** — sections 4.1.5, 4.1.5.2, 4.1.5.3, 8.2.5.

$$
P^{CR}=F^{CR}\times(\text{Safety-Net Energy Offer Cap}+\text{CR Offer Cap})=F^{CR}\times(1{,}000+100)
$$

$$
P^{RegUp}=\min\Big(600,\ \max\big[MC\cdot I_{cap},\ F^{Reg}\cdot B\big]\Big),\qquad B=\text{average of}\ \frac{SU+MRT\,(NL+E_{min})}{P_{min}}
$$

| Shortage | Factor |
|---|---:|
| Contingency Reserve, up to half the Reserve Sharing Group requirement above BAACRM | 0.25 |
| Half to all of that requirement | 0.5 |
| Above it | 1 |
| Regulation, up to 30% of requirement | 1 |
| 30% to 50% | 2 |
| 50% to 70% | 3 |
| 70% to 80% | 4 |
| 80% to 90% | 5 |
| Above 90% | Maximum, \$600 |

   Ramp Capability: maximum scarcity price is the average of (cold start plus Minimum Run Time times No-Load plus energy at minimum) over maximum capacity, for units with cold start and minimum run limits; levels of 1/6, 1/3, 1/2, 2/3, 5/6 and 1 at shortages of 5%, 10%, 15%, 25%, 40% and above; minimum \$10 up and \$0 down. Uncertainty Reserve: 0.05, 0.35, 0.55, 0.70, 0.95 times $B$ at shortages of 5%, 10%, 15%, 20% and above, minimum \$10.

| Term | Meaning | Unit |
|---|---|---|
| $B$ | Regulation Base Demand Price, monthly, from the last three months of offers | \$/MW |
| $MC\cdot I_{cap}$ | Marginal resource clearing cost, applied only in capacity scarcity, not ramp scarcity | \$/MW |
| BAACRM | Balancing Authority Area Contingency Reserve Methodology | MW |
| $SU,NL,E_{min}$ | Cold start cost, average no-load cost, average energy at minimum cost | \$ and \$/h |
| $MRT$ | Minimum run time | h |

3. **Source and wording.** Example in the Protocols: "if we assume that there is a 50 MW shortage of Supplemental Reserve, the Supplemental Reserve MCP would be set to \$1100/MW and the Spinning Reserve MCP, Regulation-Up Service MCP and the Energy LMP would also reflect the impacts of this \$1100/MW price" (section 4.1.5(2)(a)). Balancing area and zonal curves are "additive" (4.1.5(4)). Caps: Energy \$1,000 safety net, Virtual \$2,000, Regulation \$500, Contingency \$100, Uncertainty \$1,000; floors −\$500, −\$100 (8.2.5). The monitor confirms six-step regulation curves to \$600 and three-step contingency curves to \$1,100 **[P]** — [SPP MMU, 2025 State of the Market, p. 94](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf). The Protocols say "twelve Demand Curves" and list six, which fits six curves across two balancing areas (my reading).

4. **How it differs between markets.** SPP's prices scale with an offer-derived base, so the curve moves monthly with gas and start costs. No other market here derives its regulation shortage price that way, though MISO's Peaker Proxy Price is close. The regulation shortage is also split by cause: ramp scarcity uses the factor alone, capacity scarcity takes the higher of the factor price and marginal cost.

5. **Worked example, illustrative** **[C]**. Requirement above BAACRM 900 MW; $B$ = \$64.
   - CR short 300 MW, under 450: $0.25\times 1{,}100=$ **\$275**. Short 600 MW: **\$550**. Short 1,000 MW: **\$1,100**.
   - Reg-Up short 40%: factor 2, **\$128**. Short 85%: **\$320**. Short 95%: **\$600**.
   - Ramp: $(9{,}000+1\times 800+2{,}000)/100=$ \$118, giving steps \$20, \$39, \$59, \$79, \$98, \$118.
   - Uncertainty steps from $B$: \$10 (floored from \$3.2), \$22, \$35, \$45, \$61.

6. **Published data.** Portal folders `rtbm-mcp`, `da-mcp`, `operating-reserves` **[S]** — [gridstatus client code](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/spp.py). `https://portal.spp.org/file-browser-api/download/rtbm-mcp?path=/RTBM-MCP-latestInterval.csv` and `https://portal.spp.org/pages/rtbm-mcp` both timed out **[L]**. Rules and reports are open at `spp.org`; the listing is [SPP documents and filings, id 20867](https://www.spp.org/spp-documents-filings/?id=20867).

7. **Closest Turkish calculation.** The SPP base price is a cost-derived reference, as is TMB in the capacity mechanism (SMB + DMB). Both turn offer or cost data into a price by formula, but TMB pays a generator and $B$ prices a shortage.

#### Calculation 2.6: CAISO, what could and could not be confirmed

1. **What it produces, who pays.** Not confirmed from a primary source. The tariff, the market operations manual and OASIS were unreachable.

2. **Formula.** Only the general rule, from Scott Harvey, then a member of CAISO's Market Surveillance Committee, 2020-12-11: when short, one more MW of load removes one MW of reserves, so price is the energy offer plus the penalty.

$$
P=c_m+\text{penalty}
$$

3. **Source.** "The CAISO day-ahead market and real-time software uses penalty prices in this manner, with higher penalty prices used in the scheduling pass than in the pricing pass." "However, the CAISO currently enforces reserve requirements with arbitrarily large penalty prices in the real-time dispatch, so that instead of going short of reserves to balance load and generation, there will normally be a power balance violation" **[S]** — [Harvey, 2020-12-11, p. 6](https://lmpmarketdesign.com/papers/ScarcityPricingBackgroundDiscussionHarvey-Presentation-Dec11_2020.pdf). That is six years old. Order 755 in 2011 lists California ISO among markets that put opportunity cost into the capacity payment **[P]** — [Order 755, 76 FR 67261](https://www.govinfo.gov/content/pkg/FR-2011-10-31/pdf/2011-27622.pdf).

4. **How it differs between markets.** As of 2020 the reported difference was that real-time dispatch did not let reserves be short before power balance, which is the opposite of the ERCOT and PJM design.

5. **Worked example.** Harvey's own numbers, a generic example, not CAISO values: 10-minute reserve penalty \$500, lowest-cost energy offer \$125, price $=125+500=$ **\$625** **[C]**.

6. **Published data.** OASIS query names `AS_REQ`, `PRC_AS`, `AS_RESULTS` **[S]** — [gridstatus constants](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/caiso/caiso_constants.py). The test request, listed in the table below, did not resolve **[L]**.

7. **Closest Turkish calculation.** A pricing pass that differs from the dispatch pass has a loose parallel in SMF, which DUY Art. 109(2) lets an uninstructed offer set, as the baseline records. There is no Turkish reserve penalty to compare.

#### What changed in 2025 and 2026

| Date | Market | Change | Evidence |
|---|---|---|---|
| 2025-06-01 | ISO-NE | Performance rate \$9,337 starts | [P] III.13.7.2.5 |
| 2025-09-30 | MISO | BPM-002-r26: Pricing VOLL \$10,000, System VOLL \$35,000, new ORDC | [P] BPM-002 |
| 2025-10-01 | PJM | Regulation Phase 1, single signal, half-hour clearing; M11 Rev. 136 | [P] M11; IMM |
| 2025-12-05 | ERCOT | RTC+B live; ORDC adder ends | [S] IMM |
| 2025-12-06 | ERCOT | Virtual AS offers in DAM | [S] IMM |
| 2026-01-09 | PJM | Sync requirement 130% to 120% of MSSC | [P] IMM Q2 2026 |
| 2026-01-21 to 27 | ERCOT | Winter Storm Fern; 45% of NSRS shortage volume | [P] IMM |
| 2026-07-28 | PJM | M11 Rev. 137 | [P] M11 |
| 2026-09-01 | ISO-NE | Performance rate back to \$3,500 | [P] III.13.7.2.5 |
| 2026-09-16 | NYISO | Rate Schedule 3 and 4 pages carry this date, docket ER25-2382-002; the monitor said in May 2026 that uncertainty reserves were planned for 2026 under Balancing Intermittency | [P] MST; [S] MMU |
| 2026-10-16 | SPP | Protocols version 120 | [P] Protocols |
| 2026-11-01 | ISO-NE | Market Rule 1 pages carry this date, docket ER26-105-000. I did not determine what that docket changed | [P] MR1 |
| 2026-12-01 | PJM | Regulation Phase 2 in force: RegUp and RegDn, delayed from 2026-10-01. Updated 2026-12-28 | [P] M11 Rev. 138, M28 Rev. 105; IMM Q2 2026 |

#### Live endpoint tests, 2026-11-01, about 21:30 Istanbul time

All **[L]**. Read-only GET, no account, no key.

| Request | Result |
|---|---|
| `https://www.ercot.com/mktrules/nprotocols/current` | 403 |
| `https://www.ercot.com/api/1/services/read/dashboards/daily-prc.json` | 403, HTML block page |
| `https://api.ercot.com/api/public-reports` | 403, HTML block page |
| `https://api.ercot.com/api/public-reports/np4-188-cd/dam_clear_price_for_cap?size=1` | 403, HTML block page |
| `https://api.pjm.com/api/v1/ancillary_services_fivemin_hrl?rowCount=1` | 403 |
| `https://dataminer2.pjm.com/feed/ancillary_services_fivemin_hrl` | 200, 1,467-byte application shell, no data |
| `https://api.misoenergy.org/MISORTWDDataBroker/DataBrokerServices.asmx?messageType=getexantelmp&returnType=json` | 200, `{"error": "no data", ...}` |
| `https://api.misoenergy.org/MISORTWDDataBroker/DataBrokerServices.asmx?messageType=getlmpconsolidatedtable&returnType=json` | 200, `{"error": "no data", ...}` |
| `https://docs.misoenergy.org/marketreports/20261030_asm_expost_damcp.csv` | 200, 698,196 bytes, real prices |
| `https://docs.misoenergy.org/marketreports/20261030_asm_rtmcp_prelim.csv` | 200, 817,594 bytes, real prices, marked "Not settlement quality data" |
| `https://docs.misoenergy.org/marketreports/20261030_asm_rtmcp_final.csv` | 404, `BlobNotFound` |
| `https://portal.spp.org/file-browser-api/download/rtbm-mcp?path=/RTBM-MCP-latestInterval.csv` | Timed out twice, 30 s and 75 s |
| `https://portal.spp.org/file-browser-api/download/operating-reserves?path=/RTBM-OR-latestInterval.csv` | Timed out, 30 s |
| `https://portal.spp.org/pages/rtbm-mcp` | Timed out, 40 s |
| `https://www.spp.org/markets-operations/net-benefits-test/` | 200, links to monthly results through November 2026 |
| `https://www.iso-ne.com/transform/csv/fiveminlmp/current?type=prelim` | 403 |
| `http://mis.nyiso.com/public/csv/rtasp/20261030rtasp.csv` | Host does not resolve |
| `http://oasis.caiso.com/oasisapi/SingleZip?queryname=PRC_AS&market_run_id=DAM&startdatetime=20261030T07:00-0000&enddatetime=20261030T08:00-0000&version=1&resultformat=6` | Host does not resolve |
| `https://etariff.ferc.gov/TariffBrowser.aspx?tid=1270` | Timed out, 30 s |

The pattern (ERCOT and PJM API refusals, NYISO and CAISO not resolving) may be location-based, because this machine is outside the US, but I did not test that. A US reader may get different results.

### Inferences
- **Nesting makes a single small shortage expensive.** In PJM a sync shortage counts against primary and 30-minute too. In my E5 row 3 three requirements are short at once, so the raw price is \$2,000 before the cap.
- **The real difference between markets is the level at which reserves stop being bought.** A \$50 TMSR factor in ISO-NE means spinning shortfalls are tolerated cheaply; \$775 in NYISO means the opposite. For a battery or fast unit this changes revenue more than the curve shape does.
- **ISO-NE's September 2026 rate cut changes hedging arithmetic by a factor of 2.67.** Anything modelled at \$9,337 is stale.
- **PJM's "greater of" sentence looks like a carve-out for stacked locational prices.** If it applied in the simple RTO case, the caps in section 4.4.5 would do nothing. I applied the caps in E5 and flag the reading.

### Gaps
- **CAISO is essentially unconfirmed.** No scarcity reserve demand curve values, no penalty parameters, no status of the imbalance reserve and EDAM changes.
- PJM OA Schedule 1 and Tariff Attachment K text, which outrank the manual. The history of the ORDC since FERC's orders, including what 177 FERC ¶ 61,209 did. I saw that citation in the IMM report only.
- MISO Tariff Schedule 28 and 28C, including the LOLP table.
- SPP Attachment AE, which holds the mileage definitions.
- NYISO: whether docket ER25-2382 is the uncertainty reserve filing. The tariff text carries the uncertainty rule, but I could not open FERC's record.
- ISO-NE: the date DASI went live, and the content of docket ER26-105. The rule text does not state the first.

## How does co-optimization embed the reserve price in LMP? Show the opportunity cost result on a small LP solved with a real solver.

### Takeaway
A unit that can sell a MW as energy or as reserve must earn the same either way, so at the optimum the reserve price equals the reserve offer plus the energy margin given up, and the LMP equals the energy offer plus the reserve price minus the reserve offer, which is how an \$1,100 shortage becomes a \$1,117 LMP. HiGHS reproduced both of MISO's published examples exactly, and every dual in my own five-case system matched a finite difference.

### Cited Findings

#### Calculation 3.1: the opportunity cost identity

1. **What it produces, who pays.** One solve gives both the LMP and the reserve prices, so no separate lost opportunity payment is needed for marginal units. MISO states this directly: "The recovery of both Offered cost and Opportunity Costs via Market Clearing Prices is inherent in the simultaneously co-optimized SCED and SCED-Pricing formulations; thus, the separate calculation of Opportunity Costs is unnecessary" **[P]** — [BPM-002-r27, section 5.2](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip).

2. **Formula.** Single location, one reserve product, stepped shortage. Dual variables in brackets.

$$
\min_{g,r,s}\ \sum_i c_i g_i+\sum_i o_i r_i+\sum_k p_k s_k
$$

$$
\sum_i g_i=D\ [\lambda],\qquad \sum_i r_i+\sum_k s_k\ge R\ [\mu],\qquad g_i+r_i\le\bar P_i\ [\nu_i],\qquad r_i\le\bar r_i\ [\kappa_i],\qquad 0\le s_k\le w_k
$$

   Stationarity for a unit producing both products, with bounds on $g_i$ not binding:

$$
\lambda=c_i+\nu_i,\qquad \mu=o_i+\nu_i+\kappa_i
$$

   Eliminate the capacity rent $\nu_i$:

$$
\boxed{\ \mu=o_i+(\lambda-c_i)+\kappa_i\ }\qquad\Longleftrightarrow\qquad\boxed{\ \lambda=c_i+\mu-o_i-\kappa_i\ }
$$

   And for a shortage step that is partly used, $0<s_k<w_k$, stationarity gives $\mu=p_k$. So with $\kappa_i=0$:

$$
\lambda=c_i+p_k-o_i
$$

| Term | Meaning | Unit |
|---|---|---|
| $c_i,o_i$ | Energy offer and reserve offer of unit $i$ | \$/MWh, \$/MW |
| $p_k,w_k$ | Price and width of shortage step $k$ | \$/MW, MW |
| $\bar P_i,\bar r_i$ | Capacity and reserve limit, usually ramp | MW |
| $\lambda$ | Marginal cost of one more MWh of load: the LMP here | \$/MWh |
| $\mu$ | Marginal cost of one more MW of requirement: the reserve price | \$/MW |
| $\nu_i$ | Value of one more MW of capacity at unit $i$ | \$/MW |
| $\kappa_i$ | Value of one more MW of reserve capability, which is why $\lambda$ can fall below the identity | \$/MW |

   With several nested reserve products, each cleared product's price is the sum of the shadow prices of every requirement it counts toward, as in MISO's $\mathrm{MCP}_{REG}=OR+RS+RR$ and NYISO's $SP_1+SP_2+SP_3$.

3. **Source and wording.** The derivation is standard LP duality, done here by me. The statements it rests on: PJM, "to ensure such indifference, Regulation clearing prices account for the foregone above-cost revenue (i.e., profit)" **[P]** — [M11 section 3.6](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf). ISO-NE defines reserve opportunity cost as LMP minus the offer of the re-dispatched resource **[P]** — [III.2.7A(b)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf). Harvey: "the change in production costs from meeting a megawatt of load will be the sum of the energy offer price and the penalty price" **[S]** — [Harvey 2020](https://lmpmarketdesign.com/papers/ScarcityPricingBackgroundDiscussionHarvey-Presentation-Dec11_2020.pdf). Hogan and Pope: "Because a MW of most capacity can supply either energy or reserves but not both, the clearing price for operating reserves is naturally mirrored in and consistent with, the energy settlement price" **[S]** — [2017, p. 15](https://lmpmarketdesign.com/papers/Hogan_Pope_ERCOT_050917.pdf). PJM's three-part LMP records where the penalty lands: "The System Energy Price may include a portion of the defined reserve penalty factors should a reserve shortage exist" **[P]** — [M11 section 2.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf).

4. **How it differs between markets.**

| Market | Where opportunity cost enters | Separate make-whole? |
|---|---|---|
| MISO | Inside the uniform MCP | "Unnecessary" per the BPM, for marginal units |
| NYISO | Shadow price includes "any margins on the sale ... of Energy" forgone | Margin assurance and bid guarantees exist, 15.3.5.3 |
| ISO-NE | Reserve price is the highest unit-specific opportunity cost | Not read |
| PJM regulation | Estimated in clearing (ASO), actual in pricing (LPC), adjusted by performance | Yes: LOC credit, uplift |
| PJM reserves | Marginal cost including product substitution; LOC credits exist | Yes: M28 sections 6, 7, 19 |
| ERCOT | Through SCED since 2025-12-05; through the AS imbalance before | Not read |
| Turkey | Must be guessed inside the bid | None |

5. **Worked examples, solved with HiGHS via `scipy.optimize.linprog`, scipy 1.11.1** **[C]**.

   **E1: MISO BPM-002 section 5.2.5.1, no scarcity. Published inputs.** G1 800 MW, energy \$20, Regulation \$4, Spin \$5, Supplemental \$6. G2 800 MW, \$25, \$11, \$10, \$9. G3 offline, 200 MW, Supplemental \$8. Load 1,300 MW; Regulation 50 MW; Regulation plus Spin 100 MW; Operating Reserve 150 MW.

   | Quantity | Published | Solver |
   |---|---:|---:|
   | G1 energy, G2 energy | 700, 600 | 700, 600 |
   | Cleared Regulation on G1 | 100 | 100 |
   | Cleared Supplemental on G3 | 50 | 50 |
   | LMP | 25 | 25.00 |
   | Regulation MCP | 9 | 9.00 |
   | Spinning MCP | 9 | 9.00 |
   | Supplemental MCP | 8 | 8.00 |

   Shadow prices $OR=8$, $RS=1$, $RR=0$. The identity holds: Regulation MCP $=4+(25-20)=9$. G1's Regulation clears 100 MW because its Regulation offer (\$4) is below its Spin offer (\$5), so Regulation substitutes for Spin, and cleared Spin is zero while Spin's price is still \$9.

   **E2: MISO BPM-002 section 5.2.5.2, scarcity at \$1,100. Published inputs.** G1 \$20, \$4, \$3, \$3. G2 \$25, \$10, \$9, no Supplemental. Load 1,475 MW. Capacity is 1,600 MW and 150 MW of reserve is needed, so 25 MW is short.

   | Quantity | Published | Solver |
   |---|---:|---:|
   | G1, G2 energy | 675, 800 | 675, 800 |
   | Regulation, Spin, Supplemental on G1 | 50, 50, 25 | 50, 50, 25 |
   | LMP | 1,117 | 1,117.00 |
   | Regulation MCP | 1,101 | 1,101.00 |
   | Spinning and Supplemental MCP | 1,100 | 1,100.00 |

   Step by step: one more MW of load uses one more MW of G1 energy (+\$20), removes one MW of G1 Supplemental (−\$3), and adds one MW of shortage (+\$1,100). $20-3+1{,}100=$ **\$1,117**, the identity $\lambda=c_i+p_k-o_i$.

   **E3: my own system, illustrative.** A 600 MW, energy \$20, reserve offer \$1, reserve limit 100 MW. B 400 MW, \$35, \$2, 100 MW. C 200 MW, \$80, \$3, 60 MW. Requirement 150 MW; the first 50 MW short costs \$300, deeper shortage \$1,000. FD is a finite difference: re-solve with one more MW and subtract objectives.

   | Load | Energy A, B, C | Reserve A, B, C | Short | LMP | FD LMP | Reserve price | FD reserve | Regime |
   |---:|---|---|---:|---:|---:|---:|---:|---|
   | 700 | 600, 100, 0 | 0, 100, 50 | 0 | 35.00 | 35.00 | 3.00 | 3.00 | Reserve is plentiful; price is the offer of C |
   | 950 | 600, 310, 40 | 0, 90, 60 | 0 | 80.00 | 80.00 | 47.00 | 47.00 | Opportunity cost: $2+(80-35)$ |
   | 1,060 | 600, 320, 140 | 0, 80, 60 | 10 | 333.00 | 333.00 | 300.00 | 300.00 | First step: $35+300-2$ |
   | 1,120 | 600, 380, 140 | 0, 20, 60 | 70 | 1,033.00 | 1,033.00 | 1,000.00 | 1,000.00 | Second step: $35+1{,}000-2$ |
   | 1,170 | 600, 400, 170 | 0, 0, 30 | 120 | 1,077.00 | 1,077.00 | 1,000.00 | 1,000.00 | Marginal unit now C: $80+1{,}000-3$ |

   The 950 row is the result the brief asked for. No shortage exists, and no unit offered reserve above \$3, yet the reserve clears at \$47, because the marginal reserve MW comes from backing B off energy and running C at \$80 instead. Solver check of $\mu=o_i+(\lambda-c_i)$ on every unit with $g>0$ and $0<r<\bar r$: load 950 unit B $2+45=47$; load 1,060 unit B $2+298=300$; load 1,120 unit B $2+998=1{,}000$; load 1,170 unit C $3+997=1{,}000$. All four match.

6. **Published data.** LMP decomposition and reserve prices come from separate reports per market, listed under each calculation above. No market publishes $\nu_i$. It can be recovered as $\lambda-c_i$ from unit offers, which are published with a lag in the US markets, unlike Turkey.

7. **Closest Turkish calculation.** None. Turkey runs reserves and energy in sequence. Art. 12(2) of the Yan Hizmetler regulation forbids offering reserved capacity into the balancing mechanism or selling it bilaterally **[P]** — [Yan Hizmetler Yönetmeliği](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.24112.pdf). So the bidder must estimate the margin. Illustrative **[C]**: cost 2,700 TL/MWh, expected PTF 3,000, bid 300 TL/MW per hour. If PTF clears at 3,400, the margin given up is 700, the shortfall is 400 TL/MW, and a co-optimized market with a zero reserve offer would have paid 700. The Turkish uniform price (highest accepted bid) may cover this, but only by luck of the auction. From 2027-01-01 the auction ends at 10:30 on D-1, so the bid is always made before PTF is known.

#### A note on the limits of the identity

Two regimes from E3 show why it is tested only on units strictly inside their limits. At load 1,170, unit B is pinned at its capacity with zero reserve, so its rent $\nu_B=1{,}042$ equals $1{,}077-35$ and the identity no longer applies to B, which holds no reserve. At load 950, unit C holds its full 60 MW reserve limit, so $\kappa_C=47-3-0=44$ **[C]**.

### Inferences
- **A shortage is an energy event.** Anyone holding an MW of energy position during a reserve shortage faces the penalty through LMP even if they never touch the reserve market. For a Turkish reader, this is the biggest structural gap: SMF and PTF have no such term.
- **Reserve offers matter far less than energy offers in a tight hour.** In E3 at load 950, 96% of the \$47 reserve price is lost energy margin. Hence "zero-offer" reserve pricing in PJM's secondary and non-sync products still produces positive prices.
- **The MISO reproduction tells a modeller the formulation is right.** It covers substitution, nesting and scarcity in about 60 lines. That is a useful test harness for any price model Tideseed builds.

### Gaps
- All examples are single-location and single-interval. Multi-interval ramp products (MISO, SPP, CAISO flex ramp), ELMP convex hull pricing and transmission constrained reserves are not modelled.
- I did not read the formal LPC or SCED formulations in PJM's documents beyond the prose.

## How is regulation paid: capacity and mileage under FERC Order 755, performance scores, and the PJM regulation market redesign?

### Takeaway
Order 755 requires a capacity payment that includes the marginal unit's opportunity cost plus a performance payment for service actually provided; PJM, NYISO, MISO and SPP each implement it differently, ISO-NE's and CAISO's rules could not be read, and Turkey pays SFK capacity with an energy refund and no mileage. PJM removed RegA and RegD on 2025-10-01 and has bought separate up and down products since **2026-12-01**, first set for 2026-10-01 (updated 2026-12-28).

### Cited Findings

#### Calculation 4.1: the Order 755 requirement

1. **What it produces, who pays.** A rule, not a price. "Each Commission-approved independent system operator or regional transmission organization that has a tariff that provides for the compensation for frequency regulation service must provide such compensation based on the actual service provided, including a capacity payment that includes the marginal unit's opportunity costs and a payment for performance that reflects the quantity of frequency regulation service provided by a resource when the resource is accurately following the dispatch signal" **[P]** — [18 CFR 35.28(g)(8)](https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28).

2. **Formula.** The rule names components, not an equation:

$$
\text{Payment}=\underbrace{P^{cap}\cdot Q}_{\text{includes marginal }LOC}+\underbrace{P^{perf}\cdot M\cdot A}_{\text{mileage, accuracy}}
$$

3. **Source.** Order No. 755, Docket RM11-7-000, 76 FR 67260, 2011-10-31, effective 2011-12-30 **[P]** — [Federal Register PDF](https://www.govinfo.gov/content/pkg/FR-2011-10-31/pdf/2011-27622.pdf). "Thus, we will require certain things of all RTOs and ISOs: to institute a two-part payment for frequency regulation and to account for a resource's accuracy in its compensation" (76 FR 67270). The IMM cites the order as 137 FERC ¶ 61,064 **[S]**.

4. **How it differs between markets.**

| Market | Capacity price | Mileage price | Movement measure | Accuracy | Source |
|---|---|---|---|---|---|
| PJM | RMCCP = RMCP − RMMCP | RMMCP, highest adjusted mileage offer | Signal mileage, $\sum\lvert Reg_i-Reg_{i-1}\rvert$, via a ratio | 10-second precision score, five-minute | [P] M11, M12, M28 |
| NYISO | Shadow price minus marginal movement bid × multiplier | Marginal movement bid | Instructed change over six seconds | KPI from a performance index, plus charge at 1.1 | [P] MST 15.3 |
| MISO | Regulating Reserve MCP | `REGMILEAGEMCP`, greatest mileage offer among qualifying cleared units | Deployed mileage; expected cost folded into the offer by a monthly deployment factor | Failure Mileage Performance Test | [P] BPM-002, MS-OP-029 |
| SPP | Regulation-Up and Regulation-Down MCPs, separate | Mileage MCP | Four-second output, net of energy and reserve ramps | Actual against instructed; Attachment AE not read | [P] Protocols 4.5.5 |
| ISO-NE | Section III.14 not read | Not read | Not read | Not read | Gap |
| CAISO | Not read | Not read | Not read | Not read | Gap |

5. **Worked example.** See the market calculations below.

6. **Published data.** See below.

7. **Closest Turkish calculation.** SFK capacity, Art. 26 and 27. Same first term, no second term.

#### Calculation 4.2: PJM regulation (one product from 2025-10-01 to 2026-11-30, RegUp and RegDn since 2026-12-01)

1. **What it produces, who pays.** RMCP, RMMCP and RMCCP every five minutes, in \$/MW. Resources earn credits on assigned MW scaled by performance. "Cost of Regulation is charged by product to the Load Serving Entity's real-time load ratio share" **[P]** — [M11 Rev. 138, section 3.10, PDF p. 111](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf). Since 2026-12-01 each product has its own requirement, offers, clearing, prices, score and mileage ratio, so the formulas below run once per product; only the lost opportunity cost credit is one sum per resource, and self-scheduled regulation gets none. Capability and mileage credits are charged by obligation share per product, lost opportunity cost credits by share of net purchases **[P]**, [M28 Rev. 105, sections 4.1 to 4.3, PDF pp. 32-43](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf). Updated 2026-12-28. From 2025-10-01 to 2026-11-30 there was one product. Its half-hourly requirement was 550 effective MW nonramp, 650 shoulder, 750 ramp; the weighted clearing price was \$136.40 per MW and total cost \$138.61 per MW in January to June 2026 **[P]** — [IMM Q2 2026, section 10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf).

2. **Formula** **[P]** — [M11 sections 3.5, 3.6.2, 3.7.1 to 3.7.6, 3.8.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf) (equations read from the page images), [M28 Rev. 105, section 4.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf), [M12 Rev. 58, section 4.4.5](https://www.pjm.com/-/media/DotCom/documents/manuals/m12.pdf).

   Clearing:

$$
\text{Mileage}=\sum_{i=1}^{n}\lvert Reg_i-Reg_{i-1}\rvert
$$

$$
\mathrm{AdjCap}_r=\frac{CapOffer_r}{PS^{hist}_r},\quad
\mathrm{AdjMile}_r=\frac{MileOffer_r\cdot HistMileage}{PS^{hist}_r},\quad
\mathrm{AdjLOC}_r=\frac{LOC_r}{PS^{hist}_r}
$$

$$
Rank_r=\mathrm{AdjCap}_r+\mathrm{AdjLOC}_r+\mathrm{AdjMile}_r,\qquad EffMW_r=MW_r\cdot PS^{hist}_r
$$

$$
RMCP=\max_{r\in\text{cleared}}Rank_r,\quad RMMCP=\max_{r\in\text{cleared}}\mathrm{AdjMile}_r,\quad RMCCP=RMCP-RMMCP
$$

   Opportunity cost and ramp. M11 describes LOC as a geometric area, and the integral is my notation for it. M11 and M28 both apply the interval performance score to it:

$$
LOC_{r,t}=PS_{r,t}\int_{SP_{r,t}}^{D^{lmp}_{r,t}}\big(LMP_{t}-c_r(q)\big)\,dq,\qquad
D^{lmp}_t=D_{t-1}\pm Ramp_t,\qquad
RR^{reduced}=\max\Big(0,\ RR^{econ}-\frac{AREG}{5\text{ min}}\Big)
$$

   Performance, every 10 seconds, averaged over the interval:

$$
\bar S=\frac1n\sum_{i=1}^{n}\lvert S_i\rvert,\qquad
\varepsilon_i=\frac{\lvert R_i-S_i\rvert}{0.5\,\bar S+0.5\,AReg},\qquad
PS=1-\frac1n\sum_{i=1}^{n}\varepsilon_i
$$

   Settlement per five-minute interval $t$:

$$
C^{cap}_{r,t}=\frac{MW_{r,t}\cdot PS_{r,t}\cdot RMCCP_t}{12},\qquad
C^{mile}_{r,t}=\frac{MW_{r,t}\cdot PS_{r,t}\cdot MR_t\cdot RMMCP_t}{12},\qquad
MR_t=\frac{M_t}{M^{hist}}
$$

$$
C^{LOC}_{r,t}=\max\left(\frac{Offer+OC^{intra}+OC^{shoulder}}{12}-\big(C^{cap}_{r,t}+C^{mile}_{r,t}\big),\ 0\right)
$$

| Term | Meaning | Unit |
|---|---|---|
| $PS^{hist}_r$ | Historic score: rolling average of the last 200 intervals operated, blended with qualification score early on | 0 to 1 |
| $PS_{r,t}$ | Actual score for the interval. Below 25%, zero credit and zero LOC. Since 2026-12-01 the credit test is per product, and with both products assigned the LOC test uses their MW-weighted average score | 0 to 1 |
| $HistMileage$ | Rolling 30-day daily average of signal mileage | $\Delta$MW/MW |
| $CapOffer,MileOffer$ | Capability and mileage offers | \$/MW, \$/$\Delta$MW |
| $M_t,M^{hist}$ | Five-minute requested mileage, daily historic requested mileage | $\Delta$MW/MW |
| $SP_{r,t}$ | Regulation set point | MW |
| $D^{lmp}_t$ | Tracking Ramp-Limited Desired MW | MW |
| $AReg,AREG$ | Assigned Regulation | MW |
| $S_i,R_i$ | Signal and response, MW, 10-second samples, with a 10-second latency allowance | MW |
| 12 | Five-minute intervals in an hour | none |

3. **Source and wording.** "Mileage is the absolute summation of movement requested by the Regulation control signal a resource is following in a given time period." "One full cycle of movement from a full raise movement to a full lower movement and back to neutral represents four miles." "First the Regulation Market Mileage Clearing Price (RMMCP) is calculated for each product by finding the highest adjusted mileage offer price ... Next, the RMMCP is subtracted from the RMCP to calculate the Regulation Market Capability Clearing Price (RMCCP) for each product, which is the residual between the RMCP and RMMCP." "Should a Market Clearing Engine be unable to fulfill both the Regulation and Reserve Requirements, Regulation receives the higher priority" **[P]** — [M11 Rev. 138](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf). M11 Rev. 137 still used the older label RMPCP in section 2 and the new label RMMCP in section 3; Rev. 138 uses only RMMCP. The M12 Rev. 57 equation image contains a stray word ("1/n false"), which I treat as a typo.

4. **How it differs between markets.** PJM's uniform price is per effective MW and includes LOC in the clearing rank, then pays an after-the-fact LOC credit on top where needed. Order 755 described this split: PJM includes an ex ante estimate in the clearing price and also makes ex post make-whole payments, while ISO-NE then paid opportunity cost by resource **[P]** — [Order 755, 76 FR 67261](https://www.govinfo.gov/content/pkg/FR-2011-10-31/pdf/2011-27622.pdf).

5. **Worked example, illustrative, cleared with HiGHS** **[C]**. Case E6. Requirement 550 effective MW. Historic mileage 12 $\Delta$MW/MW.

   | Resource | MW | $PS^{hist}$ | Eff. MW | Cap offer | Mileage offer | LOC | AdjCap | AdjLOC | AdjMile | Rank |
   |---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
   | R1 battery | 200 | 0.95 | 190.0 | 18 | 0.10 | 0 | 18.947 | 0 | 1.263 | 20.211 |
   | R4 hydro | 100 | 0.90 | 90.0 | 30 | 0.05 | 8 | 33.333 | 8.889 | 0.667 | 42.889 |
   | R2 CT | 150 | 0.85 | 127.5 | 25 | 0.05 | 20 | 29.412 | 23.529 | 0.706 | 53.647 |
   | R5 DSR | 60 | 0.92 | 55.2 | 60 | 0.02 | 0 | 65.217 | 0 | 0.261 | 65.478 |
   | R3 steam | 200 | 0.80 | 160.0 | 15 | 0.02 | 45 | 18.750 | 56.250 | 0.300 | 75.300 |

   1. Cumulative effective MW: 190, 280, 407.5, 462.7. R3 clears the remaining 87.3 and is marginal.
   2. RMCP = **\$75.30**, the solver's dual. RMMCP = max adjusted mileage = **\$1.263**. RMCCP = $75.30-1.263=$ **\$74.037**.
   3. Performance example: AReg 10 MW, signal 10, 10, 8, 6, 7, 9, response 9, 9.5, 8, 5, 6.5, 8.5. $\bar S=8.333$, denominator 9.167, score **0.9364**. The IMM's pegged case gives 0.75; with a near-zero average signal the same 2.5 MW error gives 0.50.
   4. R1, 200 MW, interval score 0.93, mileage ratio 1.15: capability credit $200\times 0.93\times 74.037/12=$ \$1,147.57; mileage credit $200\times 0.93\times 1.15\times 1.263/12=$ \$22.51; total **\$1,170.09** for five minutes.
   5. R3, 109.125 actual MW, score 0.78, offer \$15.24/MW, LOC \$45/MW: $(1{,}663.06+3{,}830.29)/12=457.78$; clearing credit \$535.46; LOC credit **\$0**, because the uniform price already covers it.

6. **Published data.** M11 points to `ancillary_services_fivemin_hrl` and `reg_zone_prelim_bill` in Data Miner 2 **[P]**. `reserve_market_results` carries `reg_ccp` and `reg_pcp` per [gridstatus code](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/pjm.py) **[S]**. API returned 403 without a key **[L]**.

7. **Closest Turkish calculation.** Art. 26 sets the same uniform idea (highest accepted bid) and Art. 27 multiplies MW, price and a 0 or 1 participation factor. PJM's $PS$ is continuous from 0 to 1 with a 25% cut-off; Turkey's KS is binary. PJM scores every 10 seconds, TEİAŞ samples every 4 seconds under Art. 28(5)(g).

#### Calculation 4.3: the PJM redesign

1. **What it produces.** A change of market structure, dated below.

2. **Formula, before and after.** Old effective MW and offer conversion, from the IMM:

$$
EffMW^{RegA}=MW\cdot PS,\qquad EffMW^{RegD}=MW\cdot PS\cdot MBF
$$

   New: $EffMW=MW\cdot PS^{hist}$ for all resources, with no benefit factor (M11 section 3.7.2).

| Item | Before 2025-10-01 | Phase 1, from 2025-10-01 | Phase 2, since 2026-12-01 (added 2026-12-28) |
|---|---|---|---|
| Signals | RegA slow, RegD fast | One signal | One signal split at zero into two products: RegUp above, RegDn below |
| Clearing period | Hour | Half hour | Half hour, per product |
| Conversion | Marginal benefit factor and MRTS | None | None; $EffMW=MW\cdot PS^{hist}$ per product |
| Performance | Equal thirds: delay, correlation, precision | Precision only, M12 formula | The same formula, one score per product |
| LOC | Without ramp tracking | Tracking Ramp-Limited Desired MW | One sum per resource over both products, with a set point adjusted for the signal's bias (M28 Rev. 105, section 4.2.2, PDF pp. 34-39) |

3. **Source and wording.** All **[P]** unless noted.
   - Filing Docket ER24-1772-000, 2024-04-16; accepted 2024-06-14, 187 FERC ¶ 61,173, per the [IMM 2025 report, section 10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec10.pdf).
   - Phase 1 in M11 Rev. 136, 2025-10-01.
   - **Date correction.** The IMM's annual report says "Phase 2, to be implemented on October 1, 2026". Its later report says "The Phase 2 implementation has been delayed until December 1, 2026" — [IMM Q2 2026, section 10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf). M11 Rev. 137 of 2026-07-28 had no Phase 2 text. M11 Rev. 138, M12 Rev. 58 and M28 Rev. 105, all effective 2026-12-01, put Phase 2 in force on that date (read 2026-12-28).
   - The monitor's view of Phase 1: "The post-October 1, 2025, market results include an improved approach to opportunity cost but include an incorrect definition of opportunity cost that has significant effects on prices. The definition of performance is also incorrect." And: "the Phase 1 changes introduced new issues that are significantly increasing market prices above the efficient and competitive level."
   - The performance dispute: identical unit behaviour gets different scores depending on the average signal. In the IMM's example, a 100 MW unit scores 0.8450 under the IMM's method and 0.6981 under PJM's when the average signal is 2.7 MW, and 0.7249 if signal and response both shift up 10 MW — [IMM 2025, p. 621](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec10.pdf).
   - The old flaw: when the MBF was below 1, RegD "were paid too much", "up to 1,000 times the correct price" — same source, p. 622.

4. **How it differs between markets.** SPP has had separate up and down regulation for longer; PJM has it since 2026-12-01.

5. **Worked example** **[C]**. The IMM's own figures. A 1.0 MW RegD resource offering \$2 with MBF 0.5 and score 1.0 gives $1.0\times 0.5\times 1.0=0.5$ effective MW and $\$2/0.5=$ **\$4 per effective MW**. At MBF 0.001, 1 MW of RegD is 0.001 effective MW, so paying it as 1 MW overpays 1,000 times.

6. **Published data.** Same feeds as 4.2. Series cross two breaks: hourly clearing before 2025-10-01 and half-hourly after, and one product until 2026-11-30, then RegUp and RegDn.

7. **Closest Turkish calculation.** None needed: Turkey has one SFK product. The IMM's score dispute does have a Turkish parallel: Art. 29 decides "sağladı" or "sağlamadı" by tolerance, and the same question of how to scale error against signal size applies.

#### Calculation 4.4: NYISO regulation capacity and movement

1. **What it produces, who pays.** Day-ahead hourly capacity price, real-time capacity and movement prices each RTD interval, a performance charge on suppliers **[P]** — [MST Rate Schedule 3, 15.3.4 to 15.3.5, pages effective 2026-09-16](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf).

2. **Formula** **[P]**, KPI read from the page image.

$$
P^{cap}=SP^{Reg}-Bid^{Move}_{m}\cdot MM,\qquad P^{Move}_i=Bid^{Move}_{m,i}
$$

$$
Pay^{DA}=P^{cap,DA}\cdot Q^{DA},\qquad Bal_i=(Q^{RT}_i-Q^{DA})\cdot P^{cap,RT}_i,\qquad Pay^{Move}_i=P^{Move}_i\cdot Move_i\cdot K_{PI,i}
$$

$$
K_{PI,i}=\frac{PI_i-PSF}{1-PSF}
$$

$$
Charge_i=\Big[(1-K_{PI,i})\,RTRinc_i\,(-1.1)\,P^{RT}_i+(1-K_{PI,i})\,(RTRcap_i-RTRinc_i)\,(-1.1)\max(P^{DA},P^{RT}_i)\Big]\frac{S_i}{3600}
$$

| Term | Meaning | Unit |
|---|---|---|
| $SP^{Reg}$ | Shadow price of the Regulation constraint, including forgone energy and reserve margin | \$/MW |
| $Bid^{Move}_m$ | Movement bid of the marginal resource | \$/$\Delta$MW |
| $MM$ | Regulation Movement Multiplier, from history of capacity against instructed movement | $\Delta$MW/MW |
| $Move_i$ | Instructed Regulation Movement: "absolute value of the change in Energy over a six second interval" | $\Delta$MW |
| $PI_i$ | Performance index, 0 to 1 | none |
| $PSF$ | Payment scaling factor, "set initially at zero" | none |
| $RTRcap,RTRinc$ | Real-time regulation capacity, and the part above day-ahead | MW |
| $S_i$ | Seconds in the interval | s |

3. **Source.** As above. The tariff writes the first price as "minus the product of i) the Day-Ahead Regulation Movement Bid Price of the marginal Resource ... and ii) the applicable Regulation Movement Multiplier".

4. **How it differs between markets.** The explicit 1.1 multiplier means a poor performer pays back more than its lost revenue. PJM simply pays less.

5. **Worked example, illustrative** **[C]**. 30 MW day-ahead at \$14, real-time schedule 30 MW at \$12, movement price \$0.30, 40 $\Delta$MW instructed over a 300-second interval, $PI=0.90$, $PSF=0$.
   1. $K_{PI}=0.90$.
   2. Capacity value of the interval: $30\times 14\times 300/3{,}600=$ \$35.00. No balancing, schedules match.
   3. Movement: $0.30\times 40\times 0.90=$ **\$10.80**.
   4. Charge: $(1-0.9)\times 30\times(-1.1)\times\max(14,12)\times 300/3{,}600=$ **−\$3.85**.

6. **Published data.** `rtasp` and `damasp` **[S]**, not reachable from this machine **[L]**.

7. **Closest Turkish calculation.** Art. 30 and 31 charge 25% of the capacity price on failure. NYISO's charge is proportional to the shortfall; Turkey's is all-or-nothing by hour.

#### Calculation 4.5: MISO regulation and mileage

1. **What it produces, who pays.** Regulating Reserve MCP day-ahead and real-time, Regulation Mileage MCP in real time only. The Real-Time Regulation Amount nets real-time against day-ahead, and adds mileage terms **[P]** — [MS-OP-029-r61, D.18, effective 2026-11-11](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip).

2. **Formula** **[P]**.

$$
Offer^{Reg}=Offer^{cap}+f\cdot Offer^{mile},\qquad
\mathrm{MCP}_{RegMile}=\max_{r\in\text{eligible cleared}}Offer^{mile}_r
$$

$$
\mathrm{RT\_REG\_AMT}=\sum_{i}\frac{(\mathrm{RT\_SET\_REG\_MW}_i-\mathrm{DA\_SET\_REG\_VOL})\cdot\mathrm{RT\_REG\_MCP}_i}{12}
$$

$$
\mathrm{RT\_ADD\_REG\_MIL\_AMT}=\sum_i \mathrm{ADD\_REG\_MIL\_VOL}_i\cdot\mathrm{RT\_REG\_MIL\_MCP}_i
$$

$$
\mathrm{RT\_ASM\_REG}_{CPN}=-\mathrm{RT\_REG\_AMT}-\mathrm{RT\_ADD\_REG\_MIL\_AMT}+\mathrm{REG\_MIL\_UNDP\_AMT}-\mathrm{RT\_MIL\_TOT\_MWP}
$$

   $f$ is the Regulation Deployment Factor, updated monthly from the ratio of deployed mileage to cleared capacity. The negative signs on credits follow MISO's formula as printed.

3. **Source.** BPM-002-r27 sections on Regulating Reserve offers and 5.2.3. "A Regulation Mileage MCP is calculated ONLY for the Real-Time market."

4. **How it differs between markets.** MISO embeds expected mileage cost into the offer and then settles extra mileage above cleared MW, and charges for undeployed mileage. So the base payment is on capacity and mileage pays at the margin. PJM pays mileage on all MW.

5. **Worked example, live prices, illustrative MW** **[C]**. Hour ending 1 EST of 2026-10-30: day-ahead `GENREGMCP` \$18.98, real-time prelim \$15.47, `REGMILEAGEMCP` \$0.99 **[L]**. A unit clears 50 MW day-ahead and 40 MW in all 12 real-time intervals, with 10 MWh of additional mileage.
   1. Day-ahead credit: $50\times 18.98=$ \$949.00.
   2. $\mathrm{RT\_REG\_AMT}=12\times\big((40-50)\times 15.47\big)/12=$ −\$154.70.
   3. Additional mileage: $10\times 0.99=$ \$9.90.
   4. Net: **\$804.20** for the hour, before make-whole.

6. **Published data.** See 2.2. `REGMILEAGEMCP` appears only in the real-time file **[L]**.

7. **Closest Turkish calculation.** Art. 28's refund is the nearest thing to settling actual movement, but it is denominated in energy imbalance, not mileage.

#### Calculation 4.6: SPP mileage

1. **What it produces, who pays.** Actual Regulation-Up and Regulation-Down Mileage per dispatch interval, used in settlement **[P]** — [Protocols v121, section 4.5.5, PDF pp. 234-236](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip).

2. **Formula** **[P]**.

$$
O^{Reg}_t=O^{tele}_t-O_0-\frac{t\,\Delta E}{75}-\frac{t\,\Delta CR}{150},\qquad
M=\max\Big(0,\ \sum_t\big(O^{Reg}_t-O^{Reg}_{t-1}\big)\Big)
$$

   $t$ counts 4-second samples, $O_0$ is initial output, and the formula is my compact writing of the Protocols' steps. 75 is the number of 4-second samples in 5 minutes, 150 in 10 minutes. Movement opposite to the instruction counts as negative mileage, and the interval total cannot be below zero.

3. **Source.** Settlement formulas are in the [Settlements Calculation Guide 3.1](https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip) (2026-09-17), sections 2.6.4 and 2.7.4 for Reg-Up, read 2026-12-28; the lesson `regulasyon-diger` works them. Mileage settles at the instructed value when the actual is within the Regulation Mileage Operating Tolerance, 5% in [Attachment AE 1.1 R](https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/11933.pdf) (page effective 2026-12-15), and at the actual value otherwise. Corrected 2026-12-28 from "which I did not read". Mileage offer floors are \$0 (section 8.2.5).

4. **How it differs between markets.** SPP measures actual output; PJM's mileage ratio uses the requested signal and accuracy comes through the score.

5. **Worked example, the Protocols' own** **[C]**. Start 100 MW, energy instruction +50 MW, contingency deployment 10 MW. Energy ramp $50/75=0.6667$ MW per sample, reserve ramp $10/150=0.0667$. Expected move 0.7333 MW. Actual 100.9 MW, so regulation output is **0.1667 MW**. The Protocols round the same steps to 0.67, 0.067, .74 and .16; exact arithmetic differs in the last digit. In the Protocols' table of opposing instructions, four samples at 0.2 MW give **0.8 MW** of mileage while net output does not move.

6. **Published data.** Not found on public pages I could reach.

7. **Closest Turkish calculation.** Art. 28(4) also subtracts a reference from gross output every 4 seconds. SPP removes energy and reserve ramps; TEİAŞ subtracts the midpoint of the AGC band.

### Inferences
- **"Pay for performance" means different things.** PJM's score scales both capacity and mileage, so one 0.8 interval costs 20% of everything. MISO's capacity payment has no such multiplier in D.18, and accuracy works through a separate failure test.
- **A US regulation revenue model needs the score and the ratio, not just the price.** Averages like \$136.40 overstate what a low-scoring unit gets.
- **For a battery in PJM, 2026-12-01 is the break.** A one-product backtest does not carry past the Phase 2 start: from that day each product has its own requirement, price, score and mileage ratio (M11 Rev. 138, M28 Rev. 105). Updated 2026-12-28.
- **The IMM's two critiques work in opposite directions on who benefits.** Fixing LOC would lower the prices fast resources receive. Fixing the performance denominator would raise scores for slow or neutral-signal hours. I have not quantified either.

### Gaps
- ISO-NE Section III.14 was not in either Market Rule file I could open. Regulation capacity and service payments are unconfirmed there.
- CAISO's mileage multiplier and mileage clearing could not be read.
- ERCOT: no primary text on whether regulation pays for movement. 18 CFR 35.28(g) applies to Commission-approved ISOs and RTOs, and ERCOT's rules come from the Texas commission, so I expect Order 755 does not bind it, but I did not confirm that from a document.
- PJM Phase 2: the reason for the delay, and the megawatt requirement per product, which M12 Rev. 58 leaves to a table on PJM's website (section 4.3.3, PDF p. 40). The rules themselves were read on 2026-12-28.
- The current value of MISO's Regulation Deployment Factor and of NYISO's Regulation Movement Multiplier.

## How is demand response paid, including the Order 745 net benefits test?

### Takeaway
Order 745 requires full LMP for demand response that can balance supply and demand, but only when a monthly test finds it cost-effective, and that test is the point on last year's smoothed supply curve where supply elasticity equals 1. SPP's threshold for November 2026 is \$29.18/MWh, and Turkey has no such test because its demand-side service is a TEİAŞ capacity and activation procurement limited to critical hours.

### Cited Findings

#### Calculation 5.1: the billing unit effect and the net benefit condition

1. **What it produces, who pays.** A yes or no for paying LMP. "Pay to those demand response resources the market price for energy for these reductions when these demand response resources have the capability to balance supply and demand and when payment of the market price for energy to these resources is cost-effective as determined by a net benefits test accepted by the Commission." Costs go "proportionally to all entities that purchase from the relevant energy market in the area(s) where the demand response reduces the market price" **[P]** — [18 CFR 35.28(g)(1)(v)](https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28).

2. **Formula.** $L$ load before, $d$ demand response, $P_0$ price before, $P_1$ price after. Everyone paid at $P_1$; remaining load $L-d$ funds it.

$$
\text{Total}=(L-d)P_1+dP_1=LP_1,\qquad \text{Per MWh}=\frac{LP_1}{L-d}
$$

$$
\text{Net benefit}\iff \frac{LP_1}{L-d}<P_0\iff (P_0-P_1)(L-d)>P_1 d
$$

   The last form is SPP's: $\Delta LIP\times\text{MWh consumed}>LIP_{new}\times CLR$. Divide through and let $d$ be small:

$$
\frac{\Delta P}{P}>\frac{\Delta Q}{Q}\iff \varepsilon=\frac{P}{Q\,P'(Q)}<1
$$

3. **Source.** Order No. 745, 76 FR 16658, 2011-03-24, effective 2011-04-25 **[P]** — [Federal Register PDF](https://www.govinfo.gov/content/pkg/FR-2011-03-24/pdf/2011-6490.pdf). "The RTO or ISO should determine the threshold price corresponding to the point along the supply stack for each month beyond which the benefit to load from the reduced LMP resulting from dispatching demand response resources exceeds the increased cost to load associated with the billing unit effect" (76 FR 16671). Footnote 161: "find the price/quantity pair above which a one megawatt reduction in quantity that is paid LMP would result in a larger percentage decrease in price than the corresponding percentage decrease in quantity (billing units)." Elasticity form **[P]** — [SPP NBT documentation, May 2012](https://www.spp.org/documents/31617/Net%20Benefits%20Test%20Documentation%20and%20History.pdf). The Supreme Court upheld the rule, including LMP rather than LMP minus retail rate, in FERC v. EPSA **[S]** — [Hogan, 2016-02-15](https://lmpmarketdesign.com/papers/Hogan_DR_pricing_021516.pdf).

4. **How it differs between markets.** See 5.2.

5. **Worked example, SPP's own appendix** **[C]**.

   | Case | $L$ | $P_0$ | $P_1$ | $d$ | Gens paid | DR paid | Per MWh | $(P_0-P_1)(L-d)$ | $P_1 d$ | Result |
   |---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
   | 1 | 90 | 40 | 38 | 5 | 3,230 | 190 | 40.24 | 170 | 190 | **Net cost** |
   | 2 | 100 | 50 | 45 | 5 | 4,275 | 225 | 47.37 | 475 | 225 | **Net benefit** |

6. **Published data.** Threshold prices, below.

7. **Closest Turkish calculation.** No threshold test exists. The nearest economic logic is the capacity mechanism's formula eq. (3) in the baseline, which also keys a payment to where PTF sits against a reference.

#### Calculation 5.2: the monthly threshold

1. **What it produces, who pays.** One \$/MWh number per month, posted by the 15th of the prior month. Below it, demand response is not paid LMP or not dispatched.

2. **Formula.** PJM's steps **[P]** — [M11 section 10.3.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf):
   1. Offers from the same calendar month of the prior year.
   2. Fuel scaling: ratio of study month forward to reference month spot, Henry Hub for gas, New York Harbor for No. 2 oil, coal mix 20% Powder River, 50% Northern Appalachia, 30% Central Appalachia. Apply to 85% of each offer.
   3. Daily supply curves.
   4. Average to one curve for the study month.
   5. Non-linear least squares smoothing.
   6. Net benefit point where "the price elasticity of supply is equal to 1".

   SPP's fitted form and fuel adjustment **[P]** — [SPP NBT documentation](https://www.spp.org/documents/31617/Net%20Benefits%20Test%20Documentation%20and%20History.pdf):

$$
P(x)=A+Bx+Cx^2+Dx^3+e^{Fx+G},\qquad FAF=\frac{\text{Futures for study month}}{\text{Avg spot in reference month}},\qquad FAO=0.1\,O+0.9\,FAF\cdot O
$$

   The threshold $x^*$ solves $P(x)=x\,P'(x)$.

   ISO-NE **[P]** — [Market Rule 1, Demand Reduction Threshold Price](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf). The rule prints $DRTP=P_{th}X-\frac{FPI_c}{FPI_h}$. I read the X as multiplication, because subtracting a ratio from a price makes no sense:

$$
DRTP=P_{th}\times\frac{FPI_c}{FPI_h}
$$

3. **Source.** Each market's own text as cited. NYISO: "The Net Benefits Test shall establish the threshold price below which the dispatch of Energy from Demand Side Resources is not cost-effective", with four steps, MST 4.5.7.1 **[P]**. MISO: "The Net Benefits Price Threshold (NBPT) is a single value applicable for an entire month and is posted no later than the 15th of the prior month" and it is the Energy Offer Price Floor for DRR Type I and II **[P]** — [BPM-026-r14](https://cdn.misoenergy.org/BPM-026%20Demand%20Response49596.zip), [BPM-002-r27](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip).

4. **How it differs between markets.**

| Market | Name | Fuel adjustment | Offer share scaled | Effect below threshold | Source |
|---|---|---|---|---|---|
| PJM | Net Benefits Threshold | Forward over spot, three fuels | 85% | "will not be compensated" | [P] M11, M28 |
| SPP | Demand Reduction Threshold Price | Futures over spot, coal, gas, oil | 90% | An offer may not be below it; dispatched DR is always paid LMP. Corrected 2026-12-28 from "Not read in Attachment AE" | [P] SPP doc; Attachment AE [3.9](https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/12255.pdf), [8.5.24](https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/12256.pdf), [8.6.21](https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/12258.pdf); [Protocols 121](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) 4.2.2.5 |
| ISO-NE | Demand Reduction Threshold Price | Lesser of gas or heating oil index | Whole threshold | Offers below it are treated as equal to it | [P] MR1 |
| MISO | Net Benefits Price Threshold | Coal and gas prices are variables in a regression on historical offers | No fixed share | No energy credit when LMP is below it. Corrected 2026-12-28 from "Cost falls on the LSE behind the DRR" | [P] [Module C](https://docs.misoenergy.org/miso12-legalcontent/Module_C_-_Energy_and_Operating_Reserve_Markets.pdf) 38.7.1, 39.3.2C, 40.3.3.4; BPM-026 |
| NYISO | Monthly Net Benefit Threshold | "changes in fuel prices" | Not stated | Not cost-effective | [P] MST |

5. **Worked examples** **[C]**.
   - **SPP's real series.** Reference month Nov-24 to Nov-25, study month Nov-25 to Nov-26, all hours, \$/MWh **[P]** — [SPP results, November 2026](https://www.spp.org/documents/78008/Net%20Benefit%20Test%20Results%20Summary_All_hours_Nov2026.docx):

   | Nov-25 | Dec-25 | Jan-26 | Feb-26 | Mar-26 | Apr-26 | May-26 | Jun-26 | Jul-26 | Aug-26 | Sep-26 | Oct-26 | Nov-26 |
   |---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
   | 35.13 | 41.30 | 34.96 | 32.24 | 35.20 | 39.50 | 54.53 | 41.25 | 31.24 | 36.52 | 25.19 | 32.48 | **29.18** |

   Mean \$36.06, range \$25.19 to \$54.53.

   - **Synthetic curve, fitted with `scipy.optimize.curve_fit`, root found with `brentq`.** Supply prices are made up, with 3% noise. Fit in GW: $A=10.96$, $B=0.940$, $C=-0.0394$, $D=0.00176$, $F=0.3627$, $G=-6.687$. Threshold $x^*=$ **17.607 GW**, price **\$25.63/MWh**, elasticity 1.0000. Test around it with $d=50$ MW: at 14.61 GW, $P_0=22.01$ and load pays 22.04, a cost. At 20.61 GW, $P_0=31.18$ and load pays 31.14, a benefit. The sign flips where the theory says.

6. **Published data.** SPP [net benefits test page](https://www.spp.org/markets-operations/net-benefits-test/), fetched 2026-11-01 with monthly results through November 2026 **[L]**. PJM posts on pjm.com; MISO under market settlements; ISO-NE on its website by the 15th.

7. **Closest Turkish calculation.** None.

#### Calculation 5.3: paying and allocating demand response

1. **What it produces, who pays.** A credit to the curtailment provider, and a charge to buyers in zones where price exceeded the threshold.

2. **Formula** **[P]** — [M28 section 11](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf).

$$
Credit=\begin{cases}Q^{DA}\cdot LMP^{DA} & LMP^{DA}\ge NBT\\ 0 & \text{otherwise}\end{cases}
$$

$$
Charge_p=\text{Total Credits}\times\frac{Load_p+Exports_p}{\sum_{z\in Z}Load_z+Exports},\qquad Z=\{z:\ \overline{LMP}^{RT}_z\ge NBT\}
$$

   Real-time deviations from the day-ahead schedule settle at real-time LMP.

3. **Source and wording.** "An end-use customer or representative CSP that submits a load reduction bid day-ahead that is cleared by PJM when the applicable zonal or aggregate day-ahead LMP is less than the price determined under the Net Benefits Test for that month, will not be compensated by PJM for the reduction." MISO: "When the LMP equals or exceeds the NPBT, charges for the energy provided are recovered from all other real-time 'buyers' within the Reserve Zones that benefit; when the LMP falls short of the NPBT, then the LSE serving the load behind the DRR is charged" **[P]** — [BPM-026-r14](https://cdn.misoenergy.org/BPM-026%20Demand%20Response49596.zip). M11 Rev. 136 changed economic DR parameters under Docket ER24-3135, and Rev. 137 changed regulation-only economic load response under ER26-846 **[P]**; I did not compare the wording.

4. **How it differs between markets.** MISO keeps the DR dispatched but shifts who pays. PJM pays nothing. ISO-NE treats a low offer as equal to the threshold for price setting.

5. **Worked example, illustrative** **[C]**. 10 MWh cleared at \$62 with an NBT of \$30: **\$620**. At \$25: \$0. A participant with 1,200 MWh of 30,000 MWh in the applicable zones pays $620\times 0.04=$ **\$24.80**.

6. **Published data.** PJM's IMM reports on DR. Settlement statements are private.

7. **Closest Turkish calculation.** Talep Tarafı Katılımı Hizmeti, in the last question. TEİAŞ pays; there is no reference to PTF in the activation price; and the activation is for critical days only.

### Inferences
- **The test reads like a screen on the curve, not on the hour.** It is one number for the month, so it cannot see that a given hour's local supply stack is flat. That is the "dynamic" option FERC asked RTOs to study in 2011 (see Harvey's paper listed at [lmpmarketdesign.com](https://lmpmarketdesign.com/demand_response.php)).
- **Thresholds track gas.** SPP's 13 values range over a factor of two within one year, and May's \$54.53 is the top. I have not checked the fuel inputs.
- **For Turkey, a net benefits test would be a small calculation.** EPİAŞ's supply-demand curves (`supply-demand`) are the raw material. With PTF capped and one national price, the same elasticity point could be computed monthly. This is an idea, not a proposal anyone has made.

### Gaps
- PJM's, MISO's, NYISO's and ISO-NE's threshold values for November 2026. Their publishing pages were unreachable or not located without search.
- Customer baseline (CBL) calculations were not worked through.
- Whether the Order 745 net benefits test survives unchanged in every tariff. I read current text for PJM, ISO-NE, NYISO, MISO, and a 2012 method plus 2026 results for SPP.

## How do these compare with Turkish primary and secondary frequency control capacity prices?

### Takeaway
Turkish PFK and SFK are sequential pay-as-clear capacity auctions paid at the highest accepted bid with a 0 or 1 participation factor and a 25% non-delivery charge, with no demand curve, opportunity cost term, mileage or path into PTF and SMF, and from 2027-01-01 they close at 10:30 on D-1 with hourly or block bids, before day-ahead orders close. The one movement-related item is the Art. 28 refund, which keeps an SFK provider at PTF on the imbalance its service creates; this note also closes the baseline's open item by reading Art. 19, 27, 28, 31/E and 31/G from Official Gazette images.

### Cited Findings

All Turkish text is from the consolidated [Yan Hizmetler Yönetmeliği](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.24112.pdf), a PDF generated on 2026-10-19 **[P]**. That PDF shows every equation as a black box, so I took equations from the Gazette issues that introduced them.

#### Calculation 6.1: PFK and SFK capacity payment (Art. 18, 19, 26, 27)

1. **What it produces, who pays.** A monthly receivable for each provider. TEİAŞ pays. The rule names the highest accepted bid as the hourly capacity price for all regular providers. Extra reserve bought later is paid at its own bid (Art. 18(2), 26(2)).

2. **Formula** **[P]** — [RG 30252, 2017-11-26, images for Art. 19 and 27](https://www.resmigazete.gov.tr/eskiler/2017/11/20171126-8.htm), read from the images.

$$
PFKT_{f,p}=\sum_{y=1}^{k}\left(\sum_{s=1}^{m}\big(PRM_{f,p,y,s}\times PKB_{f,s}\times KS_{p,f,y,s}\big)\right)
$$

$$
SFKT_{f,p}=\sum_{y=1}^{k}\left(\sum_{s=1}^{m}\big(SRM_{f,p,y,s}\times SKB_{f,s}\times KS_{p,f,y,s}\big)\right)
$$

$$
PKB_{f,s}=\max_{b\in\text{accepted}}\text{Bid}_{b,s}
$$

| Term | Meaning | Unit |
|---|---|---|
| $PFKT_{f,p}$, $SFKT_{f,p}$ | Amount due to participant $p$ for billing period $f$ | TL |
| $PRM$, $SRM$ | Reserve provided by unit $y$ in hour $s$ | MW |
| $PKB$, $SKB$ | Hourly capacity price, or own bid for extra reserve | TL/MW |
| $KS$ | 1 if delivery confirmed under Art. 29, else 0 | none |
| $m$, $k$ | Hours in the period, units of the participant | count |

3. **Source and wording.** Art. 18(1): "Yürütülen tedarik süreci sonucunda belirlenen en yüksek teklif fiyatı ... tüm tüzel kişilere ödenecek saatlik kapasite bedeli (TL/MW) olarak saptanır." Art. 13(1)(ç): TEİAŞ selects bids in price order up to the reserve quantity for each settlement period. Art. 13(1)(g): unselected bids stay valid for the procurement period. Art. 15: evaluation considers transmission and plant limits to minimise cost.

   **From 2027-01-01.** RG 32789 of 2025-01-21 adds to Art. 13(1)(a) and 21(1)(a): "Tedarik sürecinde belirlenen tedarik dönemleri saatlik ve/veya blok tekliflerden oluşur. Tedarik süreci rezervin sağlanacağı günden bir gün önce saat 10.30'da tamamlanır." TEİAŞ may extend to 12:15, and if that fails "benzer bir gün seçilerek tedarik süreci tamamlanır." PFK bids move to unit level (Art. 13(1)(c)), and TEİAŞ may split PFK by "kaynak türü, tepki hızı, tedarik dönemi". Art. 10 of that regulation puts these on 2027-01-01, and Provisional Art. 11 gives TEİAŞ until 2026-12-31 to finish the systems **[P]** — [RG 32789](https://www.resmigazete.gov.tr/eskiler/2025/01/20250121-5.htm). The consolidated PDF does not yet show these sentences in Art. 13 or 21, only Provisional Art. 11 (Art. 21(1)(c) already says unit level for SFK).

4. **How it differs from the US.**

| Feature | Turkey | US co-optimized markets |
|---|---|---|
| Timing | Separate auction before energy. From 2027-01-01 it ends 10:30 on D-1, ahead of day-ahead order close (12:30 per EPİAŞ, 11:30 in DUY, per the baseline) | Same solve as energy, day-ahead and every five minutes |
| Price | Highest accepted bid | Shadow price |
| Opportunity cost | Bidder must estimate it | Computed by the solver; Order 755 requires it for regulation |
| Scarcity | No demand curve; TEİAŞ buys its range | Soft requirement, penalty or curve |
| Effect on energy price | None | Direct |
| Substitution between products | None | Cascading |
| Location | One national price; transmission limits considered in selection, Art. 15 | Reserve zones and sub-zones |
| Delivery metric | Binary hourly | Continuous, five-minute in PJM |
| Mileage | None | Required by Order 755 |
| Reserve energy | Imbalance, with refund for SFK only | At LMP |

5. **Worked example, illustrative** **[C]**. Bids 200, 250, 300 give 300 TL/MW per hour. 50 MW verified in 23 of 24 hours: $50\times 300\times 23=$ **345,000 TL**, about \$6,931, or \$6.03/MW per hour. This matches the baseline's example. Its one failed hour is treated in 6.3.

6. **Published data.** `anc-pfk`, `anc-pf-qty`, `anc-sfk`, `anc-sf-qty`, from the baseline. All need a ticket, so I have no real price in this note.

7. **Closest US calculation.** PJM's RMCCP with $PS$ fixed at 1 and no mileage.

#### Calculation 6.2: the SFK imbalance refund (Art. 28)

1. **What it produces, who pays.** A refund to a unit that is both SFK provider and balancing unit, for imbalance caused by following AGC. PFK has no such refund: Art. 12(3) says PFK energy deviation is treated as energy imbalance. Art. 28(3): no refund when monitoring finds that SFK was not provided.

2. **Formula** **[P]**. Art. 28(1) as amended 2025-12-29, read from the image: [RG 33122](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-3.htm), [equation image](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-3_dosyalar/image001.jpg). Art. 28(4) read from [RG 31377, 2021-01-27](https://www.resmigazete.gov.tr/eskiler/2021/01/20210127-5.htm).

$$
DGÖ_{f,p}=\sum_{y=1}^{n}\left(\sum_{u=1}^{m}GÖDM_{y,u}\times\Big\{[NPTF_{t,u}-NEDF_{t,u}]\times NDK_u+[NPTF_{t,u}-PEDF_{t,u}]\times PDK_u\Big\}\right)
$$

$$
NEDF_{t,u}=\begin{cases}(AFL_{t,u}\times 1.05)\times(1+k_u) & GÖDM<0,\ \max(NPTF,SMF\_N)=AFL\\ \max(V_{t,u},NPTF_{t,u},SMF\_N_{t,u})\times(1+k_u) & GÖDM<0,\text{ otherwise}\end{cases}
$$

$$
PEDF_{t,u}=\begin{cases}-1\times B_{t,u}\times(1+l_u) & GÖDM>0,\ \min(NPTF,SMF\_P)<V\\ \min(NPTF_{t,u},SMF\_P_{t,u})\times(1-l_u) & GÖDM>0,\text{ otherwise}\end{cases}
$$

$$
DM_{f,y,s}=\frac{\sum_{i=1}^{900}\Big(Pgen_i-\frac{MAXC_i+MINC_i}{2}\Big)\times Ksfk_{f,s,i}}{900}
$$

$$
GÖDM_{f,y,s}=\begin{cases}\max(DM_{f,y,s},\,-Rsfk_{y,f,s}) & DM<0\\ \min(DM_{f,y,s},\,Rsfk_{y,f,s}) & DM>0\end{cases}
$$

| Term | Meaning | Unit |
|---|---|---|
| $GÖDM$ | Imbalance basis for the refund | MWh |
| $NPTF$ | Final PTF | TL/MWh |
| $NEDF$, $PEDF$ | The negative and positive imbalance prices, DUY Art. 110 | TL/MWh |
| $NDK$, $PDK$ | 1 when the unit's SFK imbalance and the participant's imbalance are both negative, or both positive, else 0 | none |
| $Pgen_i$ | Gross output at sample $i$ | MW |
| $MAXC_i,MINC_i$ | Upper and lower limits of the unit in AGC | MW |
| $Ksfk$ | 1 if the response to the AGC signal is within tolerance | none |
| 900 | Four-second AGC signals in one hour, Art. 28(5)(g) | count |
| $Rsfk$ | SFK reserve obligation | MW |
| $k,l,V,B,AFL$ | As in the baseline's imbalance section | various |

3. **Source and wording.** Art. 28(1): the refund is paid "sekonder frekans kontrol rezervi tutarına ek olarak". This means the 2026 imbalance formula, including $V$, $B$ and the 1.05 ceiling factor, reaches SFK settlement. Art. 28(6): TEİAŞ computes the quantities and sends them to EPİAŞ.

4. **How it differs from the US.** In the US, a regulating unit sells deviation energy at LMP and the regulation payment comes on top. In Turkey the same energy would be priced at the penalised imbalance price, so Art. 28 undoes the penalty and leaves the unit at PTF. The Art. 28(4) quantity is also an hourly mean, so up and down movement inside the hour cancels. Mileage in the US measures exactly what this nets away.

5. **Worked example, illustrative, using the baseline's prices** **[C]**.
   1. Rsfk 40 MW. In-tolerance samples 810 of 900, mean deviation −13.33 MW. $DM=810\times(-13.33)/900=-12.0$ MWh. $GÖDM=\max(-12,-40)=-12.0$.
   2. Deficit hour: PTF 3,000, SMF 3,400, $k=0.06$. $NEDF=\max(100,3{,}000,3{,}400)\times 1.06=3{,}604$.
   3. $DGÖ=-12\times(3{,}000-3{,}604)=$ **+7,248 TL**.
   4. Long case: $GÖDM=+8$, surplus hour, SMF 2,500, $l=0.06$. $PEDF=2{,}350$. $DGÖ=8\times 650=$ **+5,200 TL**.
   5. Cap: mean deviation −62 MW gives $DM=-62$ but $GÖDM=-40$.

6. **Published data.** None for the refund. eptr2 has no calculator for it.

7. **Closest US calculation.** Mileage payments in spirit, LOC credits in effect. It is closest to NYISO's day-ahead margin assurance: a make-whole keyed to an energy reference.

#### Calculation 6.3: non-delivery (Art. 30, 31)

1. **What it produces, who pays.** A charge on the provider, on top of losing the capacity payment for that settlement period.

2. **Formula** **[P]**, printed in the regulation text.

$$
YGB_{p,f,y,s}=\max\left[\frac{PKB_{f,y,s}\times YGPRM_{f,p,y,s}}{4},\ TEM_{f,s}\times\frac{YGPRM_{f,p,y,s}}{TYGRM_{f,s}}\right]
$$

   Art. 31 has the same form with $SKB$ and $YGSRM$.

| Term | Meaning | Unit |
|---|---|---|
| $YGPRM$ | Obligated reserve judged "katılmadı" | MW |
| $TEM$ | TEİAŞ's total cost of the replacement reserve in that hour | TL |
| $TYGRM$ | Total reserve judged "katılmadı" in that hour | MW |
| 4 | The 25% rule | none |

3. **Source.** Art. 30(1), (4), (5), Art. 31(2), (3), as changed by RG 32755 in 2024. A notified fault exempts the capacity for the notifying hour and the next hour, Art. 30(2). Art. 30(5) defines the PFK terms by reference to Art. 21 and 26, which are the SFK articles. That looks like a drafting carry-over.

4. **How it differs from the US.** The Turkish floor of 25% and the replacement cost share are closest to PJM's Synchronized Reserve retroactive penalty charge (M28 section 6.3.3, not worked here) and to ISO-NE's performance charge, but with one difference of scale: ISO-NE's runs on \$3,500/MWh of shortfall.

5. **Worked example, illustrative** **[C]**. 50 MW failed at 300 TL/MW: $300\times 50/4=$ 3,750 TL. TEM 90,000 TL, TYGRM 120 MW: $90{,}000\times 50/120=$ 37,500 TL. $YGB=$ **37,500 TL**. If TEM is small the 25% floor binds: net for the day in 6.1 is $345{,}000-3{,}750=$ **341,250 TL**.

6. **Published data.** None.

7. **Closest US calculation.** ISO-NE's Capacity Performance Payment, negative case. In my example one five-minute forced outage of 300 MW CSO costs \$69,688, against about \$753 for the whole-hour Turkish case at the same exchange rate. Different products, but the ratio shows how much harder the US charge is.

#### Calculation 6.4: Talep Tarafı Katılımı Hizmeti (Art. 31/B to 31/G)

1. **What it produces, who pays.** A payment to aggregators (toplayıcı) for load reduction in critical days. Added by RG 32755, 2024-12-17, changed 2026-10-19.

2. **Formula** **[P]** — [RG 32755, images for Art. 31/E and 31/G](https://www.resmigazete.gov.tr/eskiler/2024/12/20241217-24.htm), [RG 33405, 2026-10-19, new Art. 31/E(3)](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-4.htm).

$$
TTKÖT_{t,f}=KBÖT_{t,f}\times\Big(1-\frac{c}{p}\Big)+ABÖT_{t,f}
$$

$$
KBÖT_{t,f}=\frac{(TTKKM_{t,f}\times TTKKB_{t,f,s})\times h}{KAS}+n\times\big(TTKKM_{t,f}\times TTKKB_{t,f,s}\times ATS\big)
$$

$$
ABÖT_{t,f}=\sum_{s=1}^{m}\big(TTKAYM_{t,f,s}\times TTKAB_{t,f,s}\big)+\big(TTKTM_{t,f,s}\times AFL_{f,s}\times k\big)
$$

$$
TTKYGB_{t,f}=\sum_{h=1}^{n}\sum_{s=1}^{m}\big(TTKARM_{t,f,s}\times TTKAB_{t,f,s}\big)\times p_{t,f}\times k
$$

| Term | Meaning | Unit |
|---|---|---|
| $TTKKM$ | Capacity procured | MW |
| $TTKKB$ | Hourly capacity price, the aggregator's own bid | TL/MW |
| $h$ | Maximum activation hours for the minimum critical days | h |
| $n$ | Critical days after the minimum | count |
| $KAS$ | Number of critical months | count |
| $ATS$ | Maximum activation hours per critical day | h |
| $TTKAYM$ | Load actually reduced | MWh |
| $TTKAB$ | Activation price, highest accepted bid | TL/MWh |
| $TTKTM,k$ | Availability test instruction, and its 0 or 1 flag | MWh |
| $c,p$ | Hours judged "katılmadı", hours instructed, in the critical month | h |
| In 31/G: $p_{t,f},k$ | 1 for a "katılmadı" period; penalty multiplier 1, 1, 2, 3, and removal at the fourth breach | none |

3. **Source and wording.** Capacity at own bid, activation at the highest accepted bid (Art. 31/E(1), (2)). Bid ceiling for capacity set no lower than 80% of the cap, activation no higher than 1.5 times the relevant price (Art. 31/C, 31/Ç). Critical months at most 3 in a row, critical hours at most 6 a day. Baseline: aggregators declare next-day hourly consumption by 15:30 for each meter and TEİAŞ sets the temel tüketim value (Art. 31/F(3)). Result bands: shortfall up to 10% "sağladı", 10% to 25% "sağlamadı", 25% or more "katılmadı". Over-delivery up to 50% counts as delivered (Art. 31/F(6), rewritten 2026-10-19). Eligibility: 5,000 MWh a year or 3 MW (Art. 31/B(7)).

   Forfeiture history for a "katılmadı" finding under Art. 31/G(2): the whole billing period's capacity payment as first enacted in 2024; the settlement period after RG 32789 of 2025-01-21; and since 2026-10-19 the fraction $c/p$ through the new Art. 31/E(3). Separately, RG 33405 Art. 5 moves the date in Provisional Art. 12, the date from which TEİAŞ itself runs ancillary performance tests, from 1/9/2026 to 31/12/2026.

4. **How it differs from the US.** Order 745 pays economic demand response the energy price in any hour that passes a threshold, as a resource in the energy market. Turkey's service is a scarcity capacity product bought by the system operator, closest to PJM's Emergency and Pre-Emergency Load Response. The price is a bid, not LMP, and no billing unit test applies.

5. **Worked example, illustrative** **[C]**. 20 MW at 3,000 TL/MW, $h=30$, $KAS=3$, $n=0$, $ATS=6$. Activation 160 MWh at 5,000 TL/MWh. One of eight instructed hours "katılmadı".
   1. $KBÖT=(20\times 3{,}000\times 30)/3=600{,}000$ TL.
   2. $ABÖT=160\times 5{,}000=800{,}000$ TL.
   3. $TTKÖT=600{,}000\times(1-1/8)+800{,}000=$ **1,325,000 TL**, about \$26,620. Without the $c/p$ term, which is the pre-2026-10-19 form, the same inputs give 1,400,000 TL before any settlement-period forfeiture.
   4. Non-delivery on one two-hour instruction of 20 MW, first breach: $2\times(20\times 5{,}000)\times 1\times 1=$ **200,000 TL**. Fourth breach: **600,000 TL** and removal.

6. **Published data.** Rows for this service in the 2027 list were not in the baseline.

7. **Closest US calculation.** PJM Emergency Load Response. ERCOT's Emergency Response Service is mentioned by the monitor as deployed when PRC falls under 3,000 MW **[S]**, and that is a closer product than Order 745.

#### Mapping table

| US item | Turkish item | Same | Different |
|---|---|---|---|
| LMP | PTF | Marginal price of energy | PTF has no reserve term and no location |
| Reserve shortage penalty | No equivalent | n/a | Nearest: pro rata curtailment at the cap |
| VOLL | VoLL in the price limit procedure | Named concept | Not used in clearing |
| ORDC, ASDC | No equivalent | n/a | TEİAŞ announces a min and max range of MW |
| SRMCP, regulation capacity price | PKB, SKB | \$/MW per hour, uniform | Highest bid, not shadow price |
| Mileage | No equivalent | n/a | Art. 28 energy refund only |
| Performance score | KS | Scales payment | Continuous against 0 or 1 |
| LOC credit | Art. 28 DGÖ | Make-whole | Energy imbalance only |
| Penalty, performance charge | YGB 25% or replacement cost | Charge on failure | Size and frequency |
| Economic DR at LMP | No equivalent | n/a | n/a |
| Emergency DR | Talep Tarafı Katılımı | Critical hours, capacity plus energy | TEİAŞ procurement, own-bid capacity |
| Pay for Performance | Capacity mechanism Art. 5(5) | Monthly delivery rule | One-way loss, no over-performance gain |

Scale, at 49.77 TL/USD **[C]**: AFL 4,500 TL = \$90.41/MWh. The imbalance ceiling case 5,008.5 TL = \$100.63/MWh. SKB of 450 TL/MW per hour, illustrative, = \$9.04.

#### Turkish changes, dated

| Date | Change | Evidence |
|---|---|---|
| 2017-11-26 | Regulation published, RG 30252, with the Art. 19, 27 and 28 equations | [P] [RG 30252](https://www.resmigazete.gov.tr/eskiler/2017/11/20171126-8.htm) |
| 2021-01-27 | Art. 18, 28 rewritten, including the $DM$ and $GÖDM$ formula with 900 samples | [P] [RG 31377](https://www.resmigazete.gov.tr/eskiler/2021/01/20210127-5.htm) |
| 2024-12-17 | Art. 31/B to 31/G added, demand-side service | [P] [RG 32755](https://www.resmigazete.gov.tr/eskiler/2024/12/20241217-24.htm) |
| 2025-01-21 | Hourly and block procurement, 10:30 close, unit-level PFK, in force 2027-01-01 | [P] [RG 32789](https://www.resmigazete.gov.tr/eskiler/2025/01/20250121-5.htm) |
| 2025-12-29 | Art. 28(1) and (2) follow the new imbalance formula, in force on publication | [P] [RG 33122](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-3.htm) |
| 2026-10-19 | Art. 31/E(3) adds $(1-c/p)$; Art. 31/F(6) bands rewritten; test date moved | [P] [RG 33405](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-4.htm) |
| 2026-12-31 | TEİAŞ deadline for the new procurement systems; TEİAŞ starts running performance tests | [P] Provisional Art. 11, 12 |
| 2027-01-01 | Hourly and block procurement in force | [P] RG 32789 Art. 10 |

#### Code

Run from the scratch directory, not the repository: `uv run --no-project --with scipy python scripts/lp_coopt.py`, and the same for `scripts/arith.py`. Versions: scipy 1.11.1, numpy 1.24.3, solver HiGHS through `linprog(method="highs")`. On 2026-12-28 case E5 and block C were corrected and both scripts run again with scipy 1.18.1; every other value is unchanged.

`lp_coopt.py`:

```python
#!/usr/bin/env python3
"""Energy and reserve co-optimization examples, solved with HiGHS through scipy.optimize.linprog.
Run from the scratch directory:  uv run --no-project --with scipy python scripts/lp_coopt.py

Sign conventions (scipy): linprog minimises c'x subject to A_ub x <= b_ub and A_eq x = b_eq.
res.eqlin.marginals[i]  = d(objective)/d(b_eq[i])
res.ineqlin.marginals[i] = d(objective)/d(b_ub[i]), which is <= 0 for a binding <= row.
A requirement written as -sum(r) <= -R therefore has shadow price  -marginal  in $/MW.
"""
import numpy as np
from scipy.optimize import linprog
from scipy.stats import norm
import scipy
print("scipy", scipy.__version__)


def solve(c, A_ub, b_ub, A_eq, b_eq, bounds):
    r = linprog(c, A_ub=np.array(A_ub, float), b_ub=np.array(b_ub, float),
                A_eq=np.array(A_eq, float), b_eq=np.array(b_eq, float),
                bounds=bounds, method="highs")
    assert r.status == 0, r.message
    return r


# ---------------------------------------------------------------------------
# E1, E2. Reproduce MISO BPM-002-r26 Section 5.2.5.1 and 5.2.5.2 (published examples)
# ---------------------------------------------------------------------------
def miso(units, load, reg_req, rs_req, or_req, penalty=None):
    """units: name, pmax, pmin, e, reg, spin, supp, online. None means no offer."""
    names, cost, bnds = [], [], []

    def add(n, c, lo, hi):
        names.append(n); cost.append(c); bnds.append((lo, hi)); return len(names) - 1
    idx = {}
    for u in units:
        k = u["n"]
        if u["online"]:
            idx["g" + k] = add("g" + k, u["e"], u["pmin"], u["pmax"])
        if u.get("reg") is not None:
            idx["r" + k] = add("r" + k, u["reg"], 0, u["pmax"])
        if u.get("spin") is not None:
            idx["s" + k] = add("s" + k, u["spin"], 0, u["pmax"])
        if u.get("supp") is not None:
            idx["q" + k] = add("q" + k, u["supp"], 0, u["pmax"])
    if penalty is not None:
        idx["short"] = add("short", penalty, 0, None)
    n = len(names)
    row = lambda: [0.0] * n
    Aeq = [row()]
    for k, j in idx.items():
        if k.startswith("g"):
            Aeq[0][j] = 1
    Aub, bub = [], []
    r1, r2, r3 = row(), row(), row()
    for k, j in idx.items():
        if k[0] == "r":
            r1[j] = -1; r2[j] = -1; r3[j] = -1
        if k[0] == "s" and k != "short":
            r2[j] = -1; r3[j] = -1
        if k[0] == "q" or k == "short":
            r3[j] = -1
    Aub += [r1, r2, r3]; bub += [-reg_req, -rs_req, -or_req]
    for u in units:
        k = u["n"]; rr = row(); any_ = False
        for p in "grsq":
            if p + k in idx:
                rr[idx[p + k]] = 1; any_ = True
        if any_:
            Aub.append(rr); bub.append(u["pmax"])
    res = solve(cost, Aub, bub, Aeq, [load], bnds)
    x = dict(zip(names, res.x))
    lam = res.eqlin.marginals[0]
    RR, RS, OR = [-m for m in res.ineqlin.marginals[:3]]
    return x, lam, RR, RS, OR, res.fun


print("\n=== E1  MISO 5.2.5.1, no scarcity. Published: G1 700, G2 600, Reg100, Supp(G3)50, LMP 25, RegMCP 9, SpinMCP 9, SuppMCP 8")
U1 = [dict(n="1", pmax=800, pmin=200, e=20, reg=4, spin=5, supp=6, online=True),
      dict(n="2", pmax=800, pmin=100, e=25, reg=11, spin=10, supp=9, online=True),
      dict(n="3", pmax=200, pmin=0, e=50, reg=None, spin=None, supp=8, online=False)]
x, lam, RR, RS, OR, f = miso(U1, 1300, 50, 100, 150)
print({k: round(v, 3) for k, v in x.items() if abs(v) > 1e-6})
print(f"LMP={lam:.2f} OR={OR:.2f} RS={RS:.2f} RR={RR:.2f}  MCPreg={OR+RS+RR:.2f} MCPspin={OR+RS:.2f} MCPsupp={OR:.2f} objective={f:.2f}")
print(f"Opportunity cost check: Reg MCP = offer 4 + (LMP {lam:.0f} - energy offer 20) = {4 + lam - 20:.2f}")

print("\n=== E2  MISO 5.2.5.2, reserve scarcity at $1100. Published: G1 675, G2 800, Reg50, Spin50, Supp25, LMP 1117, Reg 1101, Spin 1100, Supp 1100")
U2 = [dict(n="1", pmax=800, pmin=200, e=20, reg=4, spin=3, supp=3, online=True),
      dict(n="2", pmax=800, pmin=100, e=25, reg=10, spin=9, supp=None, online=True)]
x, lam, RR, RS, OR, f = miso(U2, 1475, 50, 100, 150, penalty=1100)
print({k: round(v, 3) for k, v in x.items() if abs(v) > 1e-6})
print(f"LMP={lam:.2f} OR={OR:.2f} RS={RS:.2f} RR={RR:.2f}  MCPreg={OR+RS+RR:.2f} MCPspin={OR+RS:.2f} MCPsupp={OR:.2f}")
print(f"LMP identity: energy offer 20 + scarcity 1100 - supp offer 3 = {20+1100-3}")


# ---------------------------------------------------------------------------
# E3. Original illustrative 3-unit system. Five regimes as load rises.
# Variables: gA gB gC rA rB rC s300 s1000
# ---------------------------------------------------------------------------
UN = [("A", 600, 20, 1, 100), ("B", 400, 35, 2, 100), ("C", 200, 80, 3, 60)]  # name, Pmax, energy offer, reserve offer, Rmax
REQ = 150


def e3(load, req=REQ):
    c = [u[2] for u in UN] + [u[3] for u in UN] + [300, 1000]
    bounds = [(0, u[1]) for u in UN] + [(0, u[4]) for u in UN] + [(0, 50), (0, None)]
    Aeq = [[1, 1, 1, 0, 0, 0, 0, 0]]
    Aub = [[0, 0, 0, -1, -1, -1, -1, -1]]   # reserve requirement
    bub = [-req]
    for i, u in enumerate(UN):
        rr = [0] * 8; rr[i] = 1; rr[3 + i] = 1
        Aub.append(rr); bub.append(u[1])
    r = solve(c, Aub, bub, Aeq, [load], bounds)
    lam = r.eqlin.marginals[0]
    mu = -r.ineqlin.marginals[0]
    nu = [-m for m in r.ineqlin.marginals[1:]]
    return r, lam, mu, nu


print("\n=== E3  Illustrative: units A(600 MW,$20,res $1,Rmax100) B(400,$35,$2,100) C(200,$80,$3,60); reserve req 150; shortage steps: first 50 MW short $300, deeper $1000")
print("load |  gA   gB   gC |  rA   rB   rC | short |  LMP    res.price | FD LMP  FD res | headroom rents nuA nuB nuC")
for L in [700, 950, 1060, 1120, 1170]:
    r, lam, mu, nu = e3(L)
    fd_l = e3(L + 1)[0].fun - r.fun
    fd_r = e3(L, REQ + 1)[0].fun - r.fun
    x = r.x
    print(f"{L:5d}|{x[0]:5.0f}{x[1]:5.0f}{x[2]:5.0f} |{x[3]:5.0f}{x[4]:5.0f}{x[5]:5.0f} |{x[6]+x[7]:5.0f}  |{lam:7.2f} {mu:9.2f} |{fd_l:7.2f}{fd_r:8.2f} | {nu[0]:7.2f} {nu[1]:7.2f} {nu[2]:7.2f}")
print("Identity test, for each unit with g>0 and 0<r<Rmax:  reserve price = reserve offer + (LMP - energy offer)")
for L in [700, 950, 1060, 1120, 1170]:
    r, lam, mu, nu = e3(L)
    for i, u in enumerate(UN):
        g, rr = r.x[i], r.x[3 + i]
        if g > 1e-6 and rr > 1e-6 and rr < u[4] - 1e-6:
            print(f"  load {L}, unit {u[0]}: {u[3]} + ({lam:.2f} - {u[2]}) = {u[3]+lam-u[2]:.2f}  vs price {mu:.2f}")


# ---------------------------------------------------------------------------
# E4. ERCOT style: fixed AS awards (pre RTC) against co-optimization with ERCOT's AORDC (post RTC).
# Curve: Nodal Protocols 4.4.12(6), parameters of 2025-09-22 at a VOLL of 5,000, in 1 MW steps.
# $15 floor inside an ILLUSTRATIVE 8,600 MW AS Plan. One aggregate product is a simplification.
# ---------------------------------------------------------------------------
BL = [("A", 50000, 25), ("B", 8000, 60), ("C", 1500, 300), ("D", 500, 1000)]
VOLL, X, MU, SIG, PLAN = 5000, 3000, 675, 1524, 8600


def aordc(k):
    return float(VOLL) if k < X else VOLL * norm.sf((k - X - MU) / SIG)


ASDC, k = [], 1
while aordc(k) >= 0.01:            # width MW, $/MW
    ASDC.append((1, max(aordc(k), 15) if k <= PLAN else aordc(k))); k += 1


def post_rtc(load):
    nb, ns = len(BL), len(ASDC)
    c = [b[2] for b in BL] + [-p for w, p in ASDC]
    bounds = [(0, b[1]) for b in BL] + [(0, w) for w, p in ASDC]
    Aeq = [[1] * nb + [0] * ns]
    Aub = [[1] * nb + [1] * ns]       # energy plus cleared reserve cannot exceed total capacity
    return solve(c, Aub, [sum(b[1] for b in BL)], Aeq, [load], bounds)


print("\n=== E4  ERCOT style. Blocks A 50,000@25 B 8,000@60 C 1,500@300 D 500@1000. AORDC at VOLL 5,000, plan 8,600 MW, floor $15")
print(f"curve ends at {len(ASDC)} MW, left for Non-Spin {len(ASDC) - PLAN} MW, first step {ASDC[PLAN][1]:.2f}, last step {ASDC[-1][1]:.2f}")
for L in [51800, 53800, 57500, 59400]:
    r = post_rtc(L)
    e = r.x[:4]; res = round(r.x[4:].sum())
    lam = post_rtc(L + 1).fun - r.fun     # LMP: cost of one more MW of load
    mu = ASDC[res - 1][1]                 # value of the last MW of reserve
    print(f"load {L}: energy by block {[round(v) for v in e]}, reserves cleared {res} MW, LMP={lam:.2f}, AS price={mu:.2f}, LMP - AS price={lam-mu:.2f}, capped {min(lam, VOLL):.2f}")
# pre RTC: 6,000 MW of AS sits on block B and cannot serve energy
avail = [("A", 50000, 25), ("B", 2000, 60), ("C", 1500, 300), ("D", 500, 1000)]
left = 53800
lam0 = None
for n, mw, p in avail:
    t = min(mw, left); left -= t
    if t > 0:
        lam0 = p
print(f"pre RTC, load 53800, AS fixed on B: system lambda before adders = {lam0}")


# ---------------------------------------------------------------------------
# E5. PJM style nested reserves with two-step curves, three reserve services.
# Largest Single Contingency 1,210 MW is the Manual 11 example; 120% is the IMM's post 2026-01-09 setting.
# ---------------------------------------------------------------------------
LSC = 1210
SR_RR = 1.2 * LSC
PR_RR = 1.5 * SR_RR
M30_RR = max(PR_RR, 3000)
EXT = 190
print(f"\n=== E5  PJM style. LSC {LSC}; SR reliability {SR_RR:.0f}; PR reliability {PR_RR:.0f}; 30-min reliability {M30_RR:.0f}; extended +{EXT}")
PEN1, PEN2 = 850, 300
SYNC_CAP, NS_CAP, SEC_CAP = 2 * PEN1, 1.5 * PEN1, 1 * PEN1


def pjm(load):
    # vars: g1 g2 r1 r2 n t ss300 ss850 ps300 ps850 ts300 ts850
    c = [35, 60, 0, 0, 0, 0, 300, 850, 300, 850, 300, 850]
    bounds = [(0, 40000), (0, 2000), (0, 1000), (0, 800), (0, 800), (0, 1000), (0, EXT), (0, None), (0, EXT), (0, None), (0, EXT), (0, None)]
    Aeq = [[1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]
    Aub = [[0, 0, -1, -1, 0, 0, -1, -1, 0, 0, 0, 0],
           [0, 0, -1, -1, -1, 0, 0, 0, -1, -1, 0, 0],
           [0, 0, -1, -1, -1, -1, 0, 0, 0, 0, -1, -1],
           [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
           [0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0]]
    bub = [-(SR_RR + EXT), -(PR_RR + EXT), -(M30_RR + EXT), 40000, 2000]
    r = solve(c, Aub, bub, Aeq, [load], bounds)
    return r, r.eqlin.marginals[0], [-m for m in r.ineqlin.marginals[:3]]


print("load  | sync nsync sec | shadow SR PR 30 | raw SRMCP NSRMCP SecRMCP | capped SR NS Sec | LMP raw | LMP energy component, ceiling 3700")
for L in [40000, 40500, 40750, 41100]:
    r, lam, (s1, s2, s3) = pjm(L)
    x = r.x
    sync = x[2] + x[3]
    rawS, rawN, rawT = s1 + s2 + s3, s2 + s3, s3
    capS, capN, capT = min(rawS, SYNC_CAP), min(rawN, NS_CAP), min(rawT, SEC_CAP)
    # The reserve caps limit what reserve is paid. LMP keeps the full sum of the shadow prices; only the energy
    # component's own ceiling, 2,000 + 2 * PEN1 = 3,700, can cut it after the pricing run. Corrected 2026-12-28.
    lam_cap = min(lam, 2000 + SYNC_CAP)
    print(f"{L} | {sync:5.0f} {x[4]:4.0f} {x[5]:5.0f} | {s1:4.0f} {s2:4.0f} {s3:4.0f} | {rawS:6.0f} {rawN:6.0f} {rawT:6.0f} | {capS:6.0f} {capN:6.0f} {capT:6.0f} | {lam:7.0f} | {lam_cap:7.0f}")


# ---------------------------------------------------------------------------
# E6. PJM style regulation clearing after 2025-10-01 (single signal). Merit order by LP.
# ---------------------------------------------------------------------------
R = [("R1 battery", 200, 18, 0.10, 0.95, 0), ("R2 CT", 150, 25, 0.05, 0.85, 20), ("R3 steam", 200, 15, 0.02, 0.80, 45),
     ("R4 hydro", 100, 30, 0.05, 0.90, 8), ("R5 DSR", 60, 60, 0.02, 0.92, 0)]
HIST = 12.0   # historic mileage, delta-MW per MW, illustrative
REQR = 550.0  # IMM: nonramp requirement in effective MW
print(f"\n=== E6  PJM style regulation clearing, requirement {REQR} effective MW, historic mileage {HIST}")
rank, emax, admile = [], [], []
for n, mw, cap, mile, ps, loc in R:
    a_cap, a_mile, a_loc = cap / ps, mile * HIST / ps, loc / ps
    rank.append(a_cap + a_mile + a_loc); emax.append(mw * ps); admile.append(a_mile)
    print(f"{n:11s} MW {mw:4d} perf {ps:.2f} eff {mw*ps:6.1f}  adjCap {a_cap:7.3f} adjLOC {a_loc:7.3f} adjMile {a_mile:6.3f}  rank {rank[-1]:7.3f}")
r = linprog(rank, A_ub=[[-1] * len(R)], b_ub=[-REQR], bounds=[(0, e) for e in emax], method="highs")
RMCP = -r.ineqlin.marginals[0]
cleared = r.x
RMMCP = max(a for a, q in zip(admile, cleared) if q > 1e-6)
RMCCP = RMCP - RMMCP
print("cleared effective MW", [round(v, 1) for v in cleared], "RMCP", round(RMCP, 3), "RMMCP", round(RMMCP, 3), "RMCCP", round(RMCCP, 3))
```

Output:

```text
scipy 1.11.1

=== E1  MISO 5.2.5.1, no scarcity. Published: G1 700, G2 600, Reg100, Supp(G3)50, LMP 25, RegMCP 9, SpinMCP 9, SuppMCP 8
{'g1': 700.0, 'r1': 100.0, 'g2': 600.0, 'q3': 50.0}
LMP=25.00 OR=8.00 RS=1.00 RR=0.00  MCPreg=9.00 MCPspin=9.00 MCPsupp=8.00 objective=29800.00
Opportunity cost check: Reg MCP = offer 4 + (LMP 25 - energy offer 20) = 9.00

=== E2  MISO 5.2.5.2, reserve scarcity at $1100. Published: G1 675, G2 800, Reg50, Spin50, Supp25, LMP 1117, Reg 1101, Spin 1100, Supp 1100
{'g1': 675.0, 'r1': 50.0, 's1': 50.0, 'q1': 25.0, 'g2': 800.0, 'short': 25.0}
LMP=1117.00 OR=1100.00 RS=0.00 RR=1.00  MCPreg=1101.00 MCPspin=1100.00 MCPsupp=1100.00
LMP identity: energy offer 20 + scarcity 1100 - supp offer 3 = 1117

=== E3  Illustrative: units A(600 MW,$20,res $1,Rmax100) B(400,$35,$2,100) C(200,$80,$3,60); reserve req 150; shortage steps: first 50 MW short $300, deeper $1000
load |  gA   gB   gC |  rA   rB   rC | short |  LMP    res.price | FD LMP  FD res | headroom rents nuA nuB nuC
  700|  600  100    0 |    0  100   50 |    0  |  35.00      3.00 |  35.00    3.00 |   15.00    0.00    0.00
  950|  600  310   40 |    0   90   60 |    0  |  80.00     47.00 |  80.00   47.00 |   60.00   45.00    0.00
 1060|  600  320  140 |    0   80   60 |   10  | 333.00    300.00 | 333.00  300.00 |  313.00  298.00  253.00
 1120|  600  380  140 |    0   20   60 |   70  |1033.00   1000.00 |1033.00 1000.00 | 1013.00  998.00  953.00
 1170|  600  400  170 |    0    0   30 |  120  |1077.00   1000.00 |1077.00 1000.00 | 1057.00 1042.00  997.00
Identity test, for each unit with g>0 and 0<r<Rmax:  reserve price = reserve offer + (LMP - energy offer)
  load 950, unit B: 2 + (80.00 - 35) = 47.00  vs price 47.00
  load 1060, unit B: 2 + (333.00 - 35) = 300.00  vs price 300.00
  load 1120, unit B: 2 + (1033.00 - 35) = 1000.00  vs price 1000.00
  load 1170, unit C: 3 + (1077.00 - 80) = 1000.00  vs price 1000.00

=== E4  ERCOT style. Blocks A 50,000@25 B 8,000@60 C 1,500@300 D 500@1000. AORDC at VOLL 5,000, plan 8,600 MW, floor $15
curve ends at 10702 MW, left for Non-Spin 2102 MW, first step 3.07, last step 0.01
load 51800: energy by block [50000, 1800, 0, 0], reserves cleared 8200 MW, LMP=75.00, AS price=15.00, LMP - AS price=60.00, capped 75.00
load 53800: energy by block [50000, 3800, 0, 0], reserves cleared 6200 MW, LMP=303.89, AS price=243.89, LMP - AS price=60.00, capped 303.89
load 57500: energy by block [50000, 7500, 0, 0], reserves cleared 2500 MW, LMP=5060.00, AS price=5000.00, LMP - AS price=60.00, capped 5000.00
load 59400: energy by block [50000, 8000, 1400, 0], reserves cleared 600 MW, LMP=5300.00, AS price=5000.00, LMP - AS price=300.00, capped 5000.00
pre RTC, load 53800, AS fixed on B: system lambda before adders = 1000

=== E5  PJM style. LSC 1210; SR reliability 1452; PR reliability 2178; 30-min reliability 3000; extended +190
load  | sync nsync sec | shadow SR PR 30 | raw SRMCP NSRMCP SecRMCP | capped SR NS Sec | LMP raw | LMP energy component, ceiling 3700
40000 |  1642  800  1000 |   25    0    0 |     25      0      0 |     25      0      0 |      60 |      60
40500 |  1500  800  1000 |  300  300    0 |    600    300      0 |    600    300      0 |     635 |     635
40750 |  1250  800  1000 |  850  850  300 |   2000   1150    300 |   1700   1150    300 |    2035 |    2035
41100 |   900  800  1000 |  850  850  850 |   2550   1700    850 |   1700   1275    850 |    2585 |    2585

=== E6  PJM style regulation clearing, requirement 550.0 effective MW, historic mileage 12.0
R1 battery  MW  200 perf 0.95 eff  190.0  adjCap  18.947 adjLOC   0.000 adjMile  1.263  rank  20.211
R2 CT       MW  150 perf 0.85 eff  127.5  adjCap  29.412 adjLOC  23.529 adjMile  0.706  rank  53.647
R3 steam    MW  200 perf 0.80 eff  160.0  adjCap  18.750 adjLOC  56.250 adjMile  0.300  rank  75.300
R4 hydro    MW  100 perf 0.90 eff   90.0  adjCap  33.333 adjLOC   8.889 adjMile  0.667  rank  42.889
R5 DSR      MW   60 perf 0.92 eff   55.2  adjCap  65.217 adjLOC   0.000 adjMile  0.261  rank  65.478
cleared effective MW [190.0, 127.5, 87.3, 90.0, 55.2] RMCP 75.3 RMMCP 1.263 RMCCP 74.037
```

`arith.py`:

```python
#!/usr/bin/env python3
"""Worked arithmetic for the notes. Inputs are illustrative unless a comment names a source.
Run from the scratch directory:  uv run --no-project --with scipy python scripts/arith.py"""
import math, numpy as np
from scipy.stats import norm
from scipy.optimize import curve_fit, brentq

print("=== A  ERCOT ORDC, the pre-RTC adder formula (ERCOT staff and Hogan 2013)")
mu, sig = -270.54, 1284.96          # Table 11, Summer, hours 15-18, 2013 back cast values
def lolp60(y): return 1 - norm.cdf(y, mu, sig)
def lolp30(y): return 1 - norm.cdf(y, 0.5*mu, 0.707*sig)
def ercot(RS, RSNS, X, VOLL, lam):
    pS = 1.0 if RS - X < 0 else lolp30(RS - X)
    pN = 1.0 if RSNS - X < 0 else lolp60(RSNS - X)
    v = VOLL - lam
    PNS = v*(1-0.5)*pN
    PS = v*0.5*pS + PNS
    return v, pS, pN, PNS, PS, lam + PS
for RS, RSNS, X in [(4000, 4800, 2000), (2800, 3300, 2000), (1900, 2600, 2000), (1500, 1800, 2000), (4000, 4800, 3000)]:
    v, pS, pN, PNS, PS, P = ercot(RS, RSNS, X, 5000, 60)
    print(f"RS={RS} RSNS={RSNS} X={X}: v={v} piS={pS:.5f} piNS={pN:.5f} PNS(offline)={PNS:.2f} PS(online)={PS:.2f} energy price={P:.2f}")
v, pS, pN, PNS, PS, P = ercot(4000, 4800, 2000, 5000, 60)
print("QSE long 20 MW of online reserve for one 15-minute interval earns", round(20*PS*0.25, 2))

print("\n=== B  ERCOT post-RTC two-settlement logic, prices are IMM averages Dec 2025 to Feb 2026, MW illustrative")
da, rt = 3.57, 1.20                 # Reg Up, Table A2
qda, qrt = 50, 40
print("DA credit", qda*da, " RT balance", (qrt-qda)*rt, " net for the hour", qda*da + (qrt-qda)*rt)

print("\n=== C  MISO ORDC shape. LOLP here is a made-up normal curve, MISO's own curve is a Monte Carlo result")
def miso_ordc(R, req, mssc, sigma=900, svoll=35000):
    # Tariff Schedule 28 III (46.0.0): flat 600 from the requirement down to the MSSC, LOLP only below it. Corrected 2026-12-28.
    if R >= req: return 0.0, 0.0
    L = 1 - norm.cdf(R, 0, sigma)
    if R >= mssc: return L, 600
    return L, min(6000, max(1100, svoll*L))
for R in [2300, 1500, 1050, 400]:
    L, p = miso_ordc(R, 2400, 1100)
    print(f"R={R}: LOLP={L:.4f} 35000*LOLP={35000*L:.0f} ORDC price={p:.0f}  LMP with $60 energy offer and $3 reserve offer={60+p-3:.0f}")

print("\n=== D  NYISO curves, Rate Schedule 4 15.4.7 and Rate Schedule 3 15.3.7")
def ny30(d, U):
    for lim, p in [(655, 750), (600, 625), (545, 500), (490, 375), (435, 300), (380, 225), (325, 175), (200, 100)]:
        if d >= lim + U: return p
    if d >= U and d > 0: return 40
    if d > 0: return 20
    return 0
def nyreg(d):
    return 775 if d >= 80 else 525 if d >= 25 else 25 if d > 0 else 0
def ny10(d, U):
    return 750 if d >= U and d > 0 else 40 if d > 0 else 0
for d in [100, 300, 400, 520, 600, 700, 950]:
    print(f"30-min shortage {d} MW with U=150: ${ny30(d,150)}/MW")
SP1, SP2, SP3 = ny30(520, 150), ny10(60, 100), 0
SP4 = 20
print("SP1,SP2,SP3,SP4",SP1,SP2,SP3,SP4)
print("West 30",SP1,"West 10",SP1+SP2,"West Spin",SP1+SP2+SP3,"East 30",SP1+SP4,"East Spin",SP1+SP2+SP3+SP4)
print("LBMP with $70 marginal energy bid, unit trading against West spin, zero availability bid:",70+SP1+SP2+SP3)
print("Regulation short 50 MW: $",nyreg(50))

print("\n=== E  ISO-NE RCPFs, Pay-for-Performance and DASI close-out")
TMOR = 1000; TMNSR = 1500 + TMOR; TMSR = 50 + TMNSR
print("All three system constraints short: TMOR",TMOR,"TMNSR",TMNSR,"TMSR",TMSR,"zone adds 250 ->",TMSR+250)
BR = min(1.0, (20000+2300)/28000)
for name, CSO, act in [("A overperformer",300,340),("B forced out",300,0)]:
    s = (act - BR*CSO)*5/60
    print(f"{name}: BR={BR:.4f} score MWh={s:.3f} at $3500={s*3500:.0f}  at old $9337={s*9337:.0f}")
strike = max(max(62+10, 0), 110)
close = max(260-strike, 0)
print("Strike",strike,"close-out rate",close,"DA credit",100*18,"close-out charge",100*close,"net without energy",100*18-100*close,"energy margin if it ran at $100 cost",100*(260-100),"net if it ran",100*18-100*close+100*(260-100))

print("\n=== F  SPP scarcity")
cap = 1000+100
req_cr = 900
for sh in [300, 600, 1000]:
    f = 0.25 if sh <= 0.5*req_cr else 0.5 if sh <= req_cr else 1
    print(f"CR short {sh} of {req_cr}: factor {f}: ${f*cap:.0f}")
base = 64
for pct, f in [(0.2,1),(0.4,2),(0.6,3),(0.75,4),(0.85,5)]:
    print(f"Reg-Up short {pct:.0%}: factor {f}: ${f*base}")
print("Reg-Up short over 90%: $", 500+100)
mx = (9000 + 1*800 + 2000)/100
print("Ramp max scarcity price",mx,[max(10,round(mx*k)) for k in (1/6,1/3,1/2,2/3,5/6,1)])
print("Uncertainty levels",[max(10,round(base*k)) for k in (.05,.35,.55,.70,.95)])
e=50/75; c=10/150
print("Mileage example: energy ramp",round(e,4),"CR ramp",round(c,4),"expected move",round(e+c,4),"reg output",round(100.9-(100+e+c),4))
print("Protocol example table, Reg-Up mileage over 4 intervals:",[round(0.2,1)]*4,"sum",round(0.2*4,1))

print("\n=== G  CAISO, Harvey's example")
print(125+500)

print("\n=== H  PJM regulation performance and settlement")
sig_ = np.array([10,10,8,6,7,9.]); resp=np.array([9,9.5,8,5,6.5,8.5]); A=10
den=.5*np.mean(np.abs(sig_))+.5*A
err=np.abs(np.abs(resp-sig_)/den)
print("avg abs signal",round(np.mean(np.abs(sig_)),3),"denominator",round(den,3),"score",round(1-err.mean(),4))
print("IMM pegged case",1-2.5/(.5*10+.5*10)," near-zero average signal case",1-2.5/(.5*0+.5*10))
RMCCP,RMMCP=74.037,1.263
c1=200*.93*RMCCP/12; c2=200*.93*1.15*RMMCP/12
print("R1 battery 5-min credits RMCCP",round(c1,2),"RMMCP",round(c2,2),"total",round(c1+c2,2))
mw=87.3/.8
offer=mw*(15+.02*12); oc=mw*45*.78
cred=mw*.78*RMCCP/12+mw*.78*1.15*RMMCP/12
print("R3 steam MW",round(mw,3),"offer $/h",round(offer,2),"OC $/h",round(oc,2),"(offer+OC)/12",round((offer+oc)/12,2),"clearing credit",round(cred,2),"LOC credit",round(max((offer+oc)/12-cred,0),2))
print("PJM sync reserve 100 MW for 5 min at $1700:",round(100*1700/12,2))

print("\n=== I  NYISO regulation")
KPI=(0.90-0)/(1-0)
print("KPI",KPI,"movement payment",round(.30*40*KPI,2))
pc=(((1-KPI)*0*-1.1*12)+(((1-KPI)*(30-0)*-1.1)*max(14,12)))*300/3600
print("performance charge",round(pc,2),"capacity value of the interval",30*14*300/3600)

print("\n=== J  MISO regulation, live prices HE1 2026-10-30 (EST)")
da,rt,mile=18.98,15.47,.99
print("DA credit",50*da,"RT_REG_AMT",round(sum(((40-50)*rt)/12 for i in range(12)),2),"RT_ADD_REG_MIL_AMT for 10 MWh",round(10*mile,2),"net",round(50*da+(40-50)*rt+10*mile,2))

print("\n=== K  Net benefits test")
for L,P0,P1,d in [(90,40,38,5),(100,50,45,5)]:
    c=L-d
    print(f"L={L} P0={P0} P1={P1} DR={d}: gens {c*P1} DR {d*P1} total {L*P1} per MWh {L*P1/c:.2f}; test dP*consumed {(P0-P1)*c} vs P1*DR {P1*d}: {'net benefit' if (P0-P1)*c>P1*d else 'net cost'}")
rng=np.random.default_rng(7)
x=np.arange(1,34.01,.25)
true=12+.5*x+.012*x**2+np.exp(.33*x-5.5)
y=true*(1+rng.normal(0,.03,x.size))
def f(x,A,B,C,D,F,G): return A+B*x+C*x**2+D*x**3+np.exp(F*x+G)
p,_=curve_fit(f,x,y,p0=[10,.5,.01,0,.3,-5],maxfev=200000)
print("fit A B C D F G",[round(v,5) for v in p])
def fp(x,A,B,C,D,F,G): return B+2*C*x+3*D*x**2+F*np.exp(F*x+G)
g=lambda z:f(z,*p)-z*fp(z,*p)
xs=brentq(g,5,33)
print("threshold quantity GW",round(xs,3),"threshold price",round(f(xs,*p),2),"elasticity there",round(f(xs,*p)/(xs*fp(xs,*p)),4))
for L in [xs-3,xs+3]:
    d=.05
    P0=f(L,*p);P1=f(L-d,*p)
    print(f"load {L:.2f} GW: P0={P0:.2f} P1={P1:.2f} load pays per MWh {L*P1/(L-d):.3f}: {'benefit' if L*P1/(L-d)<P0 else 'cost'}")
thr=[35.13,41.30,34.96,32.24,35.20,39.50,54.53,41.25,31.24,36.52,25.19,32.48,29.18]
print("SPP thresholds Nov-25..Nov-26 mean",round(sum(thr)/len(thr),2),"min",min(thr),"max",max(thr))
print("PJM DR credit",10*62,"recovery share",round(620*1200/30000,2))

print("\n=== M  Turkey")
fx=3633.99/73.01
print("TL per USD from the baseline first DAM row",round(fx,3))
print("AFL 4500 TL =",round(4500/fx,2),"USD; ceiling imbalance",round(4500*1.05*1.06,1),"TL =",round(4500*1.05*1.06/fx,2),"USD")
print("PFK 50 MW, 300 TL/MW-h, 23 of 24 hours",50*300*23,"penalty for the failed hour",50*300*.25,"net",50*300*23-50*300*.25)
print("YGB",max(300*50/4,90000*50/120))
print("SFK 40 MW at 450 for an hour",40*450)
NPTF=3000
NEDF=max(100,3000,3400)*1.06
PEDF=min(3000,2500)*(1-.06)
print("NEDF",NEDF,"PEDF",PEDF,"DGO short case",-12*(NPTF-NEDF),"DGO long case",8*(NPTF-PEDF))
print("AFL case NEDF",4500*1.05*1.06,"low price PEDF",-1*100*1.06)
print("450 TL/MW-h in USD",round(450/fx,2),"300 TL/MW-h in USD",round(300/fx,2))

print("\n=== N  Turkish sequential bid against a co-optimized reserve price, one MW for one hour")
cost, ptf_forecast, ptf_actual = 2700, 3000, 3400
bid = ptf_forecast - cost
lost = ptf_actual - cost
print("bid at expected margin", bid, "energy margin actually forgone", lost, "shortfall", lost - bid, "co-optimized reserve price with zero reserve offer", 0 + (ptf_actual - cost))

print("\n=== O  PJM pre-2025-10-01 effective MW with a benefit factor, IMM example")
mw, offer, mbf, perf = 1.0, 2.0, 0.5, 1.0
eff = mw * mbf * perf
print("effective MW", eff, "offer per effective MW", offer / eff)
print("MBF 0.001: 1 MW of RegD =", 1.0 * 0.001, "effective MW, paid", 1 / 0.001, "times too much")

print("\n=== P  Turkish SFK imbalance quantity, Art. 28(4), then refund, Art. 28(1)")
dev, n_ok = -40/3, 810                 # mean of Pgen minus band midpoint over in-tolerance samples, MW
DM = n_ok*dev/900                      # 900 four-second samples in an hour; samples out of tolerance count as zero
Rsfk = 40
GODM = max(DM, -Rsfk) if DM < 0 else min(DM, Rsfk)
print("DM", round(DM, 3), "GODM", round(GODM, 3), "refund at PTF 3000, SMF_N 3400, k 0.06:", round(GODM*(3000-3604), 2))
print("Same unit with 62 MW mean deviation on all 900 samples: DM", -62.0, "GODM", max(-62.0, -Rsfk))

print("\n=== Q  Turkish demand side service, Art. 31/E and 31/G")
TTKKM, TTKKB, h, KAS, n, ATS = 20, 3000, 30, 3, 0, 6
KBOT = ((TTKKM*TTKKB)*h)/KAS + n*(TTKKM*TTKKB*ATS)
TTKAYM, TTKAB = 160, 5000
ABOT = TTKAYM*TTKAB
c, p = 1, 8
print("KBOT", KBOT, "ABOT", ABOT, "TTKOT after 2026-10-19", KBOT*(1-c/p)+ABOT, "before", KBOT+ABOT)
print("in USD", round((KBOT*(1-c/p)+ABOT)/fx, 0))
print("TTKYGB one instruction, two hours, 20 MW, first breach", 1*2*(20*5000)*1*1, "fourth breach k=3", 1*2*(20*5000)*1*3)

print("\n=== R  Ratios and conversions quoted in the prose")
print("345000 TL in USD", round(345000/fx), "; 37500 TL in USD", round(37500/fx))
print("ERCOT HCAP over AFL at this rate", round(5000/(4500/fx), 1))
print("Adder ratio X=3000 vs X=2000", round(393.38/43.99, 2))
print("Performance rate cut", round(9337/3500, 2))
print("Share of the $47 reserve price that is lost margin", round(45/47, 3))
print("SPP threshold max over min", round(54.53/25.19, 2))
```

Output:

```text
=== A  ERCOT ORDC, the pre-RTC adder formula (ERCOT staff and Hogan 2013)
RS=4000 RSNS=4800 X=2000: v=4940 piS=0.00938 piNS=0.00843 PNS(offline)=20.83 PS(online)=43.99 energy price=103.99
RS=2800 RSNS=3300 X=2000: v=4940 piS=0.15162 piNS=0.11081 PNS(offline)=273.69 PS(online)=648.20 energy price=708.20
RS=1900 RSNS=2600 X=2000: v=4940 piS=1.00000 piNS=0.24905 PNS(offline)=615.15 PS(online)=3085.15 energy price=3145.15
RS=1500 RSNS=1800 X=2000: v=4940 piS=1.00000 piNS=1.00000 PNS(offline)=2470.00 PS(online)=4940.00 energy price=5000.00
RS=4000 RSNS=4800 X=3000: v=4940 piS=0.10571 piNS=0.05355 PNS(offline)=132.27 PS(online)=393.38 energy price=453.38
QSE long 20 MW of online reserve for one 15-minute interval earns 219.95

=== B  ERCOT post-RTC two-settlement logic, prices are IMM averages Dec 2025 to Feb 2026, MW illustrative
DA credit 178.5  RT balance -12.0  net for the hour 166.5

=== C  MISO ORDC shape. LOLP here is a made-up normal curve, MISO's own curve is a Monte Carlo result
R=2300: LOLP=0.0053 35000*LOLP=186 ORDC price=600  LMP with $60 energy offer and $3 reserve offer=657
R=1500: LOLP=0.0478 35000*LOLP=1673 ORDC price=600  LMP with $60 energy offer and $3 reserve offer=657
R=1050: LOLP=0.1217 35000*LOLP=4259 ORDC price=4259  LMP with $60 energy offer and $3 reserve offer=4316
R=400: LOLP=0.3284 35000*LOLP=11493 ORDC price=6000  LMP with $60 energy offer and $3 reserve offer=6057

=== D  NYISO curves, Rate Schedule 4 15.4.7 and Rate Schedule 3 15.3.7
30-min shortage 100 MW with U=150: $20/MW
30-min shortage 300 MW with U=150: $40/MW
30-min shortage 400 MW with U=150: $100/MW
30-min shortage 520 MW with U=150: $175/MW
30-min shortage 600 MW with U=150: $300/MW
30-min shortage 700 MW with U=150: $500/MW
30-min shortage 950 MW with U=150: $750/MW
SP1,SP2,SP3,SP4 175 40 0 20
West 30 175 West 10 215 West Spin 215 East 30 195 East Spin 235
LBMP with $70 marginal energy bid, unit trading against West spin, zero availability bid: 285
Regulation short 50 MW: $ 525

=== E  ISO-NE RCPFs, Pay-for-Performance and DASI close-out
All three system constraints short: TMOR 1000 TMNSR 2500 TMSR 2550 zone adds 250 -> 2800
A overperformer: BR=0.7964 score MWh=8.423 at $3500=29479  at old $9337=78642
B forced out: BR=0.7964 score MWh=-19.911 at $3500=-69688  at old $9337=-185906
Strike 110 close-out rate 150 DA credit 1800 close-out charge 15000 net without energy -13200 energy margin if it ran at $100 cost 16000 net if it ran 2800

=== F  SPP scarcity
CR short 300 of 900: factor 0.25: $275
CR short 600 of 900: factor 0.5: $550
CR short 1000 of 900: factor 1: $1100
Reg-Up short 20%: factor 1: $64
Reg-Up short 40%: factor 2: $128
Reg-Up short 60%: factor 3: $192
Reg-Up short 75%: factor 4: $256
Reg-Up short 85%: factor 5: $320
Reg-Up short over 90%: $ 600
Ramp max scarcity price 118.0 [20, 39, 59, 79, 98, 118]
Uncertainty levels [10, 22, 35, 45, 61]
Mileage example: energy ramp 0.6667 CR ramp 0.0667 expected move 0.7333 reg output 0.1667
Protocol example table, Reg-Up mileage over 4 intervals: [0.2, 0.2, 0.2, 0.2] sum 0.8

=== G  CAISO, Harvey's example
625

=== H  PJM regulation performance and settlement
avg abs signal 8.333 denominator 9.167 score 0.9364
IMM pegged case 0.75  near-zero average signal case 0.5
R1 battery 5-min credits RMCCP 1147.57 RMMCP 22.51 total 1170.09
R3 steam MW 109.125 offer $/h 1663.06 OC $/h 3830.29 (offer+OC)/12 457.78 clearing credit 535.46 LOC credit 0
PJM sync reserve 100 MW for 5 min at $1700: 14166.67

=== I  NYISO regulation
KPI 0.9 movement payment 10.8
performance charge -3.85 capacity value of the interval 35.0

=== J  MISO regulation, live prices HE1 2026-10-30 (EST)
DA credit 949.0 RT_REG_AMT -154.7 RT_ADD_REG_MIL_AMT for 10 MWh 9.9 net 804.2

=== K  Net benefits test
L=90 P0=40 P1=38 DR=5: gens 3230 DR 190 total 3420 per MWh 40.24; test dP*consumed 170 vs P1*DR 190: net cost
L=100 P0=50 P1=45 DR=5: gens 4275 DR 225 total 4500 per MWh 47.37; test dP*consumed 475 vs P1*DR 225: net benefit
fit A B C D F G [10.96169, 0.94016, -0.03941, 0.00176, 0.36265, -6.6866]
threshold quantity GW 17.607 threshold price 25.63 elasticity there 1.0
load 14.61 GW: P0=22.01 P1=21.96 load pays per MWh 22.040: cost
load 20.61 GW: P0=31.18 P1=31.07 load pays per MWh 31.141: benefit
SPP thresholds Nov-25..Nov-26 mean 36.06 min 25.19 max 54.53
PJM DR credit 620 recovery share 24.8

=== M  Turkey
TL per USD from the baseline first DAM row 49.774
AFL 4500 TL = 90.41 USD; ceiling imbalance 5008.5 TL = 100.63 USD
PFK 50 MW, 300 TL/MW-h, 23 of 24 hours 345000 penalty for the failed hour 3750.0 net 341250.0
YGB 37500.0
SFK 40 MW at 450 for an hour 18000
NEDF 3604.0 PEDF 2350.0 DGO short case 7248.0 DGO long case 5200.0
AFL case NEDF 5008.5 low price PEDF -106.0
450 TL/MW-h in USD 9.04 300 TL/MW-h in USD 6.03

=== N  Turkish sequential bid against a co-optimized reserve price, one MW for one hour
bid at expected margin 300 energy margin actually forgone 700 shortfall 400 co-optimized reserve price with zero reserve offer 700

=== O  PJM pre-2025-10-01 effective MW with a benefit factor, IMM example
effective MW 0.5 offer per effective MW 4.0
MBF 0.001: 1 MW of RegD = 0.001 effective MW, paid 1000.0 times too much

=== P  Turkish SFK imbalance quantity, Art. 28(4), then refund, Art. 28(1)
DM -12.0 GODM -12.0 refund at PTF 3000, SMF_N 3400, k 0.06: 7248.0
Same unit with 62 MW mean deviation on all 900 samples: DM -62.0 GODM -40

=== Q  Turkish demand side service, Art. 31/E and 31/G
KBOT 600000.0 ABOT 800000 TTKOT after 2026-10-19 1325000.0 before 1400000.0
in USD 26620.0
TTKYGB one instruction, two hours, 20 MW, first breach 200000 fourth breach k=3 600000

=== R  Ratios and conversions quoted in the prose
345000 TL in USD 6931 ; 37500 TL in USD 753
ERCOT HCAP over AFL at this rate 55.3
Adder ratio X=3000 vs X=2000 8.94
Performance rate cut 2.67
Share of the $47 reserve price that is lost margin 0.957
SPP threshold max over min 2.16
```

### Inferences
- **The Turkish design is cheap to run and blind to scarcity.** A reserve shortage in Turkey shows up as an operator problem and an SMF spike, not as a reserve price. If TEİAŞ ever moved to a demand curve, the first effect would appear in `anc-pfk` and `anc-sfk`, not in PTF, unless the auction moved inside GÖP.
- **The 10:30 close fixes the bidder's information problem into the rulebook.** A bidder prices PFK and SFK before knowing PTF, which is the 400 TL/MW error in my sequential example. Hourly and block bids let it shape risk across the day, but do not remove it.
- **The 2027 publication rows and the 2027 procurement rule disagree.** The baseline reads Decision 14968 rows 45 to 48 as D-2 for these prices. A price from an auction ending at 10:30 on D-1 cannot be published on D-2. Either the code reads differently from the baseline's mapping, or some procurement happens earlier. Check this before relying on either, and before wiring a publication time into `anc-pfk` and `anc-sfk`.
- **Splitting by "tepki hızı" would be a first step toward US-style fast products.** The rule permits it. Whether TEİAŞ uses it is unknown.
- **For eptr2, three calculators are now writable from this note:** Art. 19 and 27 capacity payment, Art. 28 refund, and Art. 30 and 31 penalty, plus Art. 31/E for aggregators. The baseline noted there was no ancillary payment calculator. The data keys exist for the first; the others need private inputs ($DM$, $TEM$).
- **The Art. 28 hourly mean hides movement.** A unit that swings ±30 MW every minute and averages zero gets no refund and no mileage. US regulation pays for exactly that swing, so a battery's revenue case differs more between the two countries than the capacity prices suggest.
- **Turkish scarcity value is capped by administrative numbers at about \$90 to \$100/MWh.** At that level, the case for fast reserve must come from PFK and SFK revenue, while in ERCOT or MISO the same asset is paid mainly in short scarcity events. Different business models, same hardware.

### Gaps
- No real PFK or SFK price appears here, because `anc-*` needs a ticket. All Turkish prices are illustrative.
- How TEİAŞ recovers PFK and SFK costs. The regulation says regional capacity rental payments are met "sistem işletim bedelleri aracılığıyla" (Art. 52(6)), but I found no parallel sentence for PFK and SFK in the articles I read.
- The Art. 29 tolerance values for $KS$ and $Ksfk$, which sit in procedures I did not open.
- The method decision for "temel tüketim değerinden sapma tutarı" under Art. 31/F(3).
- Whether an activation has yet happened under Art. 31, and any published result.
