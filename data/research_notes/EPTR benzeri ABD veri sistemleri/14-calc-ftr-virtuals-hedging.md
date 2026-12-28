# How transmission rights, virtual trades and power hedges are valued in US electricity markets

State of knowledge as of 2026-11-01. Companion to [[00-baseline-eptr2]], which holds every Turkish formula quoted here.

Evidence tags, same as the baseline: **[P]** confirmed by a primary source I read in full text (tariff, manual, rulebook, exchange specification, market monitor report, court order). **[L]** confirmed by my own live test or computation on public data on 2026-11-01. **[S]** secondary, or a primary page I saw only as a search-result summary. Lines under "Inferences" are my reasoning. "Illustrative" means the inputs are invented and only the rule is sourced. Every worked example was run in Python, and the code and its output sit at the end of each question's findings. Optimization problems were solved with HiGHS through `scipy.optimize.linprog` and `scipy.optimize.milp`.

Reading aids for someone who thinks in PTF and SMF:

- **LMP (locational marginal price)** is PTF computed per node instead of once per country. Components: energy (same everywhere), congestion (node-specific), losses (node-specific).
- **DA and RT** are two settlements. Day-ahead (DA) is close to GÖP. Real-time (RT) is a five-minute dispatch price, close in purpose to SMF but set by the same dispatch optimization, not by a stack lookup, and with no imbalance wedge.
- **HE** means hour ending. HE08 is 07:00 to 08:00.
- **Peak block notation**: 5x16 is 16 hours on 5 weekdays, 2x16 is the same hours on weekends and holidays, 7x8 is the 8 night hours on all 7 days.

## How do ARRs and FTRs or CRRs work: payoff formulas, the simultaneous feasibility test, auction clearing, revenue adequacy and underfunding?

### Takeaway

An FTR pays the day-ahead congestion price difference between two points, so it is a forward on a spread that Turkey does not have, because Turkey has one PTF. The auction is a linear program whose constraint duals set the prices, the feasibility test is what keeps payouts within congestion revenue, and every "underfunding" story is a gap between the network the auction assumed and the network the day-ahead market actually used. Markets differ mainly in who eats that gap: FTR holders pro rata in PJM, MISO and SPP, the transmission owners in NYISO, and targeted CRR holders backed by a capped balancing account in ERCOT.

### Cited Findings

#### Live tests for this note

All on 2026-11-01, no account, no credentials. Saved files were parsed locally.

| URL | Result |
|---|---|
| `https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf` | 200, Revision 35, effective 2026-09-24 **[L]** |
| `https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf` and `.../oa.pdf` | 200, 6,605 and 715 pages, generated 2026-11-01. The older path `/directory/merged-tariffs/` answers 308 to this one **[L]** |
| `https://www.pjm.com/markets-and-operations/ftr` | 200, lists 453 links, including `annual-ftr-auction/2026-2027/` files **[L]** |
| `https://www.pjm.com/-/media/DotCom/markets-ops/ftr/annual-ftr-auction/2026-2027/2026-2027-annual-auction-round-{1..4}-results.xlsx` | 200, four workbooks, 8.7 to 10.4 MB, sheets for results, binding constraints, obligation nodal prices and option path prices **[L]** |
| `https://www.pjm.com/-/media/DotCom/markets-ops/ftr/annual-ftr-auction/2026-2027/2026-2027-nspl-arr-credits-zonal.xlsx` | 200, ARR credit by zone **[L]** |
| `https://dataminer2.pjm.com/list` | 200, a 1,467-byte single-page app shell with no data **[L]**. The sibling note [[06-aggregators]] records `api.pjm.com` as 403 |
| `https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv` | 200, 1.2 MB, columns `Node, Type, Value, HE 1..HE 24`, with `Value` in LMP, MCC, MLC **[L]** |
| `https://docs.misoenergy.org/marketreports/20261030_da_bc.xls` | 200, 93 KB **[L]** |
| `https://docs.misoenergy.org/marketreports/20261030_rt_bc_HIST.csv` | 404 **[L]** |
| `https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261030.csv` | 200, 2.5 MB, 28,968 rows, 1,207 locations **[L]** |
| `https://www.ice.com/api/productguide/info/codes/all/csv` | 200, product list with IDs **[L]** |
| `https://www.ice.com/products/6590369` and eight other product pages | 200, full specification text **[L]** |
| `https://www.ice.com/api/productguide/spec/6590473/pdf` | 200, 2-page PDF dated 2026-11-01 **[L]** |
| `https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx` | 200, 1,060 data rows, last PJM row is trade date 2026-10-27 **[L]** |
| `https://www.ercot.com/mktrules/nprotocols/current`, `.../files/docs/2021/08/01/07-120525_Nodal.docx` | 403. The first URL also gave 403 in a real browser **[L]** |
| `https://www.cmegroup.com/rulebook/NYMEX/7/770.pdf` | 403 **[L]** |
| `www.caiso.com`, `oasis.caiso.com`, `www.nyiso.com`, `mis.nyiso.com` | Local resolver failed. I did not route around it. NYISO's tariff viewer `nyisoviewer.etariff.biz` did answer, so NYISO's tariffs below are primary **[L]** |

#### 1. The congestion component of LMP, the number everything settles on

**Produces.** A \$/MWh price at each node. Nobody pays it directly as a separate item in a simple sense: load pays it inside LMP, generators receive it inside LMP, and the difference between the two sums is the congestion revenue that funds FTRs.

**Formula.** With a lossless DC network, reference bus $r$, and PTDF $H_{l,n}$ (MW on line $l$ per MW injected at node $n$ and withdrawn at $r$):

$$LMP_n=\lambda+C_n+L_n,\qquad C_n=-\sum_{l}\mu_l\,H_{l,n}$$

- $\lambda$: energy component, \$/MWh, the same at every node.
- $\mu_l\ge 0$: shadow price of the limit on $l$, \$/MWh per MW of relief.
- $H_{l,n}$: dimensionless, MW per MW.
- $C_n$: congestion component, \$/MWh.
- $L_n$: marginal loss component, \$/MWh.

Congestion revenue, which the Turkish reader should think of as the money that would exist if PTF were split by zone:

$$CR=\sum_n LMP_n\,w_n-\sum_n LMP_n\,g_n=\sum_l\mu_l F_l$$

where $w_n$ and $g_n$ are cleared withdrawals and injections in MW and $F_l$ is the binding limit in MW. The last equality holds in the lossless case because $\sum_n(g_n-w_n)=0$ and $\mu_l$ is non-zero only where flow equals the limit.

**Source.** PJM: an offer "is calculated as the sum of the following three components of LMP: System Energy Price, Congestion Price, and Loss Price" **[P]** — [PJM Manual 11, Rev. 138, effective 2026-12-01](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf). The market-equilibrium form $p^t=\lambda\iota^t+\lambda\nabla L_y+\eta^t\nabla K_y$ **[P]** — [Hogan, Financial Transmission Right Formulations, 2002-03-31, p. 30](https://belfercenter.org/sites/default/files/pantheon_files/files/publication/Financial%20Transmission%20Right%20Forumulations.pdf). The reduced form above is my restatement for the DC case.

**How markets differ.**

| Market | Published split | Sign to watch |
|---|---|---|
| PJM | `system_energy_price_da`, `congestion_price_da`, `marginal_loss_price_da`, `total_lmp_da` **[P]** — [gridstatus pjm.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/pjm.py) | Higher congestion price means higher LMP |
| MISO | LMP, MCC, MLC. MEC is not in the file, so MEC = LMP − MCC − MLC **[L]** — [da_expost file](https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv) | Same |
| ISO-NE | Locational Marginal Price, Energy, Congestion and Marginal Loss Components **[L]** — [WW_DALMP file](https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261030.csv) | Same |
| NYISO | LBMP, Marginal Cost Losses, Marginal Cost Congestion | Reversed in published files: "a negative congestion number means a higher LMP" **[S]** — [gridstatus nyiso.py comment](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/nyiso.py). Tested 2026-12-28 on EIA's copies of NYISO's zone prices: only the reversed sign gives every zone the same energy price, in 9,312 of 9,312 congested day-ahead hours (January 2024 to June 2025) and 37,327 of 37,327 real-time intervals of 2025 ([EIA day-ahead file](https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv)). The tariff's shadow price is also negative when relaxing a limit lowers cost **[P]** — [NYISO OATT 20.2.4.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf) |
| CAISO | MCE, MCC, MCL, MGHG (greenhouse gas component) **[P]** — [gridstatus caiso.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/caiso/caiso.py). Text of the tariff not read | Not confirmed |
| ERCOT | Publishes DAM Settlement Point Prices as NP4-190-CD and DAM LMPs by bus as NP4-183-CD **[P]** — [gridstatus ercot.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot.py) | Not confirmed |

**Worked example, illustrative.** Three nodes in a triangle with equal reactance. Load 900 MW at C. Generator G1 at A offers \$20, G2 at B offers \$40, both 1,000 MW. Limit on line A→C is 500 MW. PTDFs with slack at C are:

| Line | Inject at A | Inject at B |
|---|---:|---:|
| A→B | 1/3 | −1/3 |
| A→C | 2/3 | 1/3 |
| B→C | 1/3 | 2/3 |

1. Without the limit, G1 serves 900 MW and A→C flow is 600 MW, above 500.
2. Binding the limit: $\tfrac23 g_1+\tfrac13 g_2=500$ with $g_1+g_2=900$ gives $g_1=600$, $g_2=300$.
3. One more MW at C needs $\Delta g_1+\Delta g_2=1$ and $\tfrac23\Delta g_1+\tfrac13\Delta g_2=0$, so $\Delta g_1=-1$, $\Delta g_2=2$, and $LMP_C=-20+80=$ \$60.
4. $\mu_{AC}$ solves $60-\tfrac23\mu=20$, so $\mu=60$. Check B: $60-\tfrac13(60)=40$.
5. Load pays $900\times 60=$ \$54,000. Generators receive $600\times20+300\times40=$ \$24,000. Congestion revenue is **\$30,000**, equal to $\mu F=60\times500$.

Real numbers from public files **[L]**. MISO, day-ahead 2026-10-30, HE18, INDIANA.HUB: LMP 77.34, MCC 6.47, MLC 1.14, so MEC is 69.73. ISO-NE, same day, HE18, `.H.INTERNAL_HUB`: 40.35 = 39.97 + 0.01 + 0.37. Across all 28,968 ISO-NE rows, LMP minus the three components is zero.

**Published data.** The fields in the table above. Binding constraints: MISO `YYYYMMDD_da_bc.xls` **[L]**, ERCOT DAM Shadow Prices NP4-191-CD **[P]** — [gridstatus ercot.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot.py).

**Turkish counterpart.** PTF has no congestion component. If flows between zones fit, one price stands: KPTF becomes NPTF (DUY Art. 58 to 60; baseline, section 1). Congestion is priced after the fact by tag-1 balancing instructions, and the cost appears in `congestion-cost` and then in the zero balance account, not in any location's price. So a Turkish analyst has `mcp` and no $C_n$ at all.

#### 2. FTR payoff and position value (obligation and option)

**Produces.** An hourly amount in \$. Holder receives it, or pays it if negative. For a load, it refunds congestion paid between source and sink.

**Formula.**

$$TA_{h}=q\,(C^{DA}_{d,h}-C^{DA}_{r,h})\quad\text{(obligation)},\qquad TA_{h}=q\,\max(C^{DA}_{d,h}-C^{DA}_{r,h},\,0)\quad\text{(option)}$$

$$\Pi=\sum_{h\in T}\rho_h\,TA_h-q\,P$$

- $TA_h$: target allocation in hour $h$, \$.
- $q$: FTR size, MW.
- $C^{DA}_{d,h}$, $C^{DA}_{r,h}$: day-ahead congestion price at the delivery (sink) and receipt (source) point, \$/MWh.
- $T$: hours in the product and term.
- $\rho_h$: payout ratio, dimensionless, 1 when fully funded.
- $P$: auction clearing price, \$/MW for the term.

For an aggregate sink, the formula becomes $TA=q\sum_i s_i(C_{i}-C_r)$ with $s_i$ the load share of bus $i$ at annual peak.

**Source.** Quote: "Target Allocation = FTR*(DALMPDelivery − DALMPReceipt)", where those are "The Day-ahead Congestion LMP" **[P]** — [PJM Manual 6, Rev. 35, §8.3, effective 2026-09-24](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf). Options: value "when that difference is positive", and zero otherwise **[P]** — same, §1.2.2. "FTRs do not hedge the FTR owner against payment for losses" **[P]** — same, §6.1. The holder "is not required to deliver energy" **[P]** — same, §1.1.

**How markets differ.**

| Market | Name | Pays on | Forms | Time blocks |
|---|---|---|---|---|
| PJM | FTR | DA congestion price difference | Obligation and option, option on a subset of paths and not in long-term auctions | On-peak HE08 to HE23 weekdays; weekend and holiday on-peak HE08 to HE23; daily off-peak HE24 to HE07 all days; 24-hour. Old off-peak product "will expire by June 2026" **[P]** — [M06 §6.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf) |
| MISO | FTR | DA MCC difference | "Only obligation type FTRs are currently available" **[P]** — [MS-OP-029 r61 C.1, effective 2026-11-11](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) | Peak HE07 to HE22 EST with no daylight saving, off-peak the rest; four seasons in the annual auction **[P]** — [BPM-004 r29 §4.10.8.1, effective 2026-07-31](https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip) |
| ISO-NE | FTR | DA Congestion Component difference | Options only "When the ISO has the necessary software and hardware" **[P]** | On-peak HE08 to HE23 weekdays except holidays, off-peak the rest **[P]** — [Market Rule 1 III.5.2.4, III.7.3.4, III.7.3.12](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) |
| NYISO | TCC | $(CCPOW-CCPOI)\times TCCMW$, Formula N-4 **[P]** — [OATT 20.2.3](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf) | Obligation: the ISO "shall charge or pay" | Not read |
| ERCOT | CRR | Day-ahead price at the sink minus the day-ahead price at the source, times MW. So ERCOT pays on the whole price difference, not a congestion component **[P]** — [ERCOT IMM 2025 SOM, pp. 59-60](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf), read 2026-12-28. The Protocols' own formula was not read | Obligation and option **[P]** — same, p. 60 | "Each CRR is valid for the full month for which it is purchased", sold in long-term auctions up to 36 months out and in monthly auctions **[P]** — [ERCOT IMM 2025 SOM, p. 65](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| SPP | TCR, with ARRs allocated to load | Not read in the protocols | Not read | Not read |
| CAISO | CRR | Not read, host unreachable | Not read | Not read |

**Worked example, illustrative.** PJM, 50 MW on-peak obligation from source X to sink Y for December 2026. The month has 352 on-peak hours (question 4). Bought at the equivalent of \$4.20/MWh. Realized mean DA congestion spread is \$6.35/MWh.

1. Cost: $50\times352\times4.20=$ \$73,920.
2. Target allocations: $50\times352\times6.35=$ \$111,760.
3. Profit at full funding: **\$37,840**.
4. At a 95% payout: $50\times352\times(6.35\times0.95-4.20)=$ **\$32,252**.

Real prices **[L]**. Annual auction for 2026/27, Round 4, obligation nodal prices in \$/MW for the year: WESTERN HUB 119,447.12, DOM 221,222.89. So a 24-hour Western Hub → DOM obligation cleared at 101,775.77 \$/MW-year, or \$11.62/MWh over 8,760 hours. On-peak alone it cleared at 63,753.42 \$/MW-year, or \$15.56/MWh over 4,096 hours. The market was paying more than \$11/MWh to own that spread for a year.

**Published data.** PJM: `2026-2027-annual-auction-round-4-results.xlsx`, sheet `Annual 2026-27 Results RD 4`, fields `FTRID, Class Type, Period Type, Participant, Source Node, Source PNODEID, Sink Node, Sink PNODEID, Trade Type, Hedge Type, Cleared MW, Obligation MCP, Option MCP`. Sheet `Obligation Nodal Prices RD 4`, fields `Node, PNODEID, Period Type, LMP` by 24H, On Peak, Wknd On Peak, Daily Off Peak. Sheet `Option Path Prices RD 4` **[L]**. Note that participant short names are public in the results sheet **[L]**. MISO charge types: `FTR_HR_ALC`, `FTR_MN_ALC`, `FTR_YR_ALC`, `FTR_TXN`, `FTR_FFG`, `FTR_GUL` **[P]** — [MS-OP-029 r61](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip).

**Turkish counterpart.** None by formula, since $C_d-C_r=0$ in a single-price market. The nearest instrument in purpose is cross-border capacity, which TEİAŞ allocates and which shows up as `line-capacities`, `capacity-demand` and `nominal-capacity` (baseline, ancillary table). That is a physical right on a border, used by scheduling, not a financial claim on a price difference.

#### 3. The simultaneous feasibility test (SFT)

**Produces.** A yes or no, and in auctions a limit on awards. Nobody pays it. It decides how many rights exist.

**Formula.** For the set of rights $k$, each $q_k$ MW from $r_k$ to $d_k$, with distribution factor $D_{l,k}=H_{l,r_k}-H_{l,d_k}$:

$$\sum_{k\in\text{Obl}}q_k D_{l,k}+\sum_{k\in\text{Opt}}q_k\max(D_{l,k},0)\le F_l-U_l\qquad\forall\,l,\ \text{both directions}$$

$$\sum_{k\in\text{Obl}}q_k D^{(c)}_{l,k}+\sum_{k\in\text{Opt}}q_k\max(D^{(c)}_{l,k},0)\le F^{E}_l-U_l\qquad\forall\,l,c$$

$$D^{(c)}_{l,k}=D_{l,k}+\Lambda_{l,c}D_{c,k},\qquad\Lambda_{l,c}=\frac{D_{l,c}}{1-D_{c,c}}$$

- $F_l$: normal rating, MW. $F^E_l$: emergency rating, MW.
- $U_l$: assumed uncompensated parallel flow, MW.
- $c$: a single contingency.
- $\Lambda_{l,c}$: line outage distribution factor, dimensionless. $D_{l,c}$ is the factor for a transfer across the two ends of the outaged element.

The first line is the pre-contingency test and the second the post-contingency test. The option term implements "Counterflow created by an FTR option is ignored".

**Source.** "The Simultaneous Feasibility Test (SFT) is a market feasibility test ... that provides revenue adequacy by ensuring that the Transmission System can support the subscribed set of FTRs or ARRs during normal system conditions." It "uses a DC power flow model". Inputs include outages "expected to last for 2 months or more" for the annual auction, "five days or more" for monthly auctions, and "estimates of uncompensated power flow circulation". Each constraint is "monitored for limit violation by the worst-case scenario combination of awarded FTR options and obligations" **[P]** — [PJM M06 §9.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf). Definition of simultaneous feasibility, eq. (13) **[P]** — [Hogan 2002, p. 28](https://belfercenter.org/sites/default/files/pantheon_files/files/publication/Financial%20Transmission%20Right%20Forumulations.pdf). The contingency algebra is the standard LODF form written by me and checked in code.

**How markets differ.** PJM and MISO both use a DC SFT with contingencies **[P]** — [BPM-004 Appendix A](https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip). ERCOT reduces capacity by design: "offering only 90% of forecasted transmission capability", and it sells a rising share in successive auctions **[P]** — [ERCOT IMM 2025 SOM, pp. 65, 68](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). MISO makes 90 percent of capacity available for ARR allocation and sale in the annual auction, and its monitor recommends "a smaller share of transmission capacity (e.g., one third)" because many outages are unknown at that point **[P]** — [MISO IMM 2025 SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf). PJM offers 20% per round in long-term auctions and 25% per round in annual auctions **[P]** — [M06 §6.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf).

**Worked example, illustrative, same network, limits A→B 400, A→C 500, B→C 500.**

| Set | Rights | Flow A→B | Flow A→C | Flow B→C | Result |
|---|---|---:|---:|---:|---|
| 1 | A→C 600, B→C 300 | 100 | **500** | 400 | Pass, at the limit |
| 2 | Set 1 plus A→B 150 | 200 | **550** | 350 | Fail, A→C over by 50 |
| 3 | Set 2 plus counterflow C→A 75 | 175 | **500** | 325 | Pass |

Step for set 2: A→B has $D=\tfrac23-\tfrac13=\tfrac13$ on A→C, so 150 MW adds 50 MW. Step for set 3: C→A has $D=-\tfrac23$, so 75 MW removes 50 MW. A counterflow obligation creates room, and an option would not.

Contingency check: outage of B→C. $\Lambda_{AC,BC}=\frac{1/3}{1-2/3}=1$, so the post-contingency factors for injections at A and B on A→C are $\tfrac23+1\cdot\tfrac13=1$ and $\tfrac13+1\cdot\tfrac23=1$. Set 1 then loads A→C with $600+300=$ **900 MW**. With an emergency rating of 800 MW, set 1 fails even though the normal-state test passed. This is why auction capacity is usually set by a contingency cut rather than a line's normal rating.

**Published data.** PJM per-auction files: `...-annual-auction-contingencies-modeled`, `...-annual-transmission-outages.xlsx`, `...-uncompensated-flow-modeled-on-historically-congested-facilities.xlsx`, and `Binding Constraints RD 4` with `Constraint, Ctg Id, Period Type, Marginal Value, Limit` **[L]** — [PJM FTR page](https://www.pjm.com/markets-and-operations/ftr).

**Turkish counterpart.** Two weak ones. The check in PTF that flows fit the inter-zone limits before KPTF becomes NPTF (baseline, section 1), and interconnector NTC limits (`line-capacities`). Neither tests a set of rights.

#### 4. FTR auction clearing

**Produces.** Awards in MW and a clearing price per path, in \$/MW for the period. Buyers pay. Sellers receive. Net revenue goes to ARR holders.

**Formula.** A linear program. For each round and period:

$$\max_{x}\ \sum_{b}p_b\,x_b-\sum_{o}p_o\,x_o\quad\text{s.t. the SFT above, with existing rights as fixed flows},\quad 0\le x_b\le Q_b,\ 0\le x_o\le Q_o$$

$$P_k^{\text{Obl}}=\sum_l\left(\mu^{+}_l-\mu^{-}_l\right)D_{l,k},\qquad P_k^{\text{Opt}}=\sum_l\left(\mu^{+}_l[D_{l,k}]^{+}+\mu^{-}_l[-D_{l,k}]^{+}\right)$$

- $p_b$, $p_o$: bid and offer price, \$/MW.
- $x_b$, $x_o$: awarded MW.
- $\mu^{+}_l$, $\mu^{-}_l$: duals of the forward and reverse limits on $l$, \$/MW per MW of capacity.
- $[z]^{+}=\max(z,0)$.

**Source.** "Objective Function = Sum (Bid Price × LP Bid MW) – Sum (Offer Price × LP Offer MW)", and LP variables are bid and offer MW **[P]** — [BPM-004 r29 §10.1.3](https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip). Price of an obligation: "the sum over all transmission constraints of the product of the Power Transfer Distribution Factor ... of the Obligation on the constraint times the shadow price". Price of an option: "the sum over all transmission constraints of the positive values of the product" **[P]** — same, §4.10.7. PJM: "The clearing price of an A-to-B FTR Obligation is equal to the negative of the clearing price of a B-to-A FTR Obligation", an option price "cannot be computed directly from the nodal prices", and it is "greater than or equal to the clearing price of an FTR Obligation for the same path". "\$0 bids will not be awarded on paths with a clearing price of \$0", and options clearing under one dollar are not awarded **[P]** — [M06 §6.1, §6.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf). Auction as an optimization with prices from the dual, eq. (14) **[P]** — [Hogan 2002, pp. 29-30](https://belfercenter.org/sites/default/files/pantheon_files/files/publication/Financial%20Transmission%20Right%20Forumulations.pdf).

**How markets differ.**

| Market | Auction design | Source |
|---|---|---|
| PJM | Long-term: 3 planning years, 5 rounds, obligations only. Annual: 4 rounds. Monthly: single round on the residual, for any remaining month. Self-schedule only in Round 1 at price-taker. Up to 20,000 quotes per holder per period | **[P]** [M06 §6](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf) |
| MISO | Annual: three rounds, eight independent auctions, Peak and Off-Peak for four seasons. 6,000 bids and offers per period per participant. Multi-Period Monthly Auction. Bid price limit ±\$150,000/MW since 2023-04-06 | **[P]** [BPM-004 §4.10.8](https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip) |
| ERCOT | Long-term auctions twice a year up to 36 months out, monthly auctions after. NPRR 1288, approved November 2025, removed multi-month blocks, so bids are for single months | **[P]** [ERCOT IMM, p. 65](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| NYISO | Centralized TCC Auction with sub-auctions and reconfiguration auctions. Pre-existing TCCs are fixed injections and withdrawals. Table 1 ETCNL/TCCs enter with a bid curve so they can be reduced, and the software maximizes the area under those curves | **[P]** [OATT Att. M §19.8, effective 2026-03-16](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf) |
| ISO-NE | Separate on-peak and off-peak auctions, annual and monthly, base FTR model with outstanding FTRs | **[P]** [MR1 III.7.3](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) |

**Worked example, illustrative, solved with HiGHS.** Same network and limits. Bids in \$/MW for one hour:

| Bid | Path | Max MW | Bid | Award | Clearing price | Paid |
|---|---|---:|---:|---:|---:|---:|
| b1 | Obligation A→C | 800 | 38 | 650 | 38 | 24,700 |
| b2 | Obligation B→C | 500 | 19 | 0 | 19 | 0 |
| b3 | Obligation A→B | 300 | 15 | 0 | 19 | 0 |
| b4 | Obligation C→B | 200 | −16 | 200 | −19 | −3,800 |
| b5 | Option A→C | 200 | 39 | 200 | 38 | 7,600 |

Reading the solution by hand:

1. Only A→C binds, with dual $\mu=57$ \$/MW per MW.
2. Value per MW of A→C capacity: b5 gives $39/(2/3)=58.5$, b1 gives $38/(2/3)=57$, b2 gives $19/(1/3)=57$, b3 gives $15/(1/3)=45$.
3. b5 fills first. The b4 counterflow costs $16/(1/3)=48$ per MW of capacity created, which is below 57, so it clears and gets paid.
4. Capacity used: $650\cdot\tfrac23-200\cdot\tfrac13+200\cdot\tfrac23=500$.
5. Prices: A→C $=57\cdot\tfrac23=38$. B→C $=57\cdot\tfrac13=19$. A→B $=19$. C→B $=-19$. b2 ties at its bid and b3 is priced out.
6. Revenue: $24{,}700-3{,}800+7{,}600=$ **\$28,500**, equal to $\mu F=57\times500$. Revenue always equals the dual value of capacity sold.

With one binding constraint the option and obligation prices match. With a second constraint where the path has a negative factor, say $D=-\tfrac13$ and $\mu=30$, the obligation would price at $38-10=28$ and the option stays at 38, which is why PJM says the two differ.

Real check **[L]**, 2026/27 Annual Auction Round 4, using PJM's own file:

- All 134,067 obligation rows satisfy Obligation MCP = sink nodal price − source nodal price, to the cent.
- All 5,296 option rows have Option MCP ≥ Obligation MCP.
- The 24H nodal price equals the sum of On Peak, Wknd On Peak and Daily Off Peak at all 15,538 nodes, to one cent.
- The sum of cleared MW × MCP, buys minus sells, over four rounds is \$3,755.8 million. The market monitor reports \$3,755.8 million of net revenue for that auction **[P]** — [PJM IMM Q2 2026 SOM §13, p. 960](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf).
- 987 constraints bound in Round 4. The largest on-peak marginal value was −250,000 on `Pres - Tibbs 138 kV l/o Commodore - Jord 345_kV`, limit 46 MW.

**Published data.** As in calculation 2. MISO posts results with bidder, MW, period, round, term, points and clearing price **[P]** — [BPM-004 §4.10.8.1(g)](https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip). ISO-NE: `/isoexpress/web/reports/auctions/-/tree/auction-results-ftr` **[L]**, and congestion revenue under `/isoexpress/web/reports/billing/-/tree/cong-rev-summary` **[L]**.

**Turkish counterpart.** PTF clearing (baseline, section 1). Both maximize declared value with network or balance constraints, and both take a price from an optimization. The differences: PTF is a mixed-integer quadratic program with block rules on a single commodity, while the FTR auction is a pure LP on a spread and has no integer orders, so duals exist cleanly and no side payment is needed.

#### 5. ARR allocation

**Produces.** A MW entitlement from a source to a load sink. It is free to firm transmission customers and it entitles the holder to auction revenue, not congestion.

**Formula.** Stage limits for a network customer with peak load $N$:

$$\sum ARR^{1A}\le0.6\,N,\qquad \sum ARR^{1B}\le N-\sum ARR^{1A},\qquad ARR^{2,\text{round}}\le\tfrac12\left(N-\sum ARR^{1}\right)$$

Proration when requests fail the SFT:

$$a_i=F\times\frac{R_i}{\sum_j R_j}\times\frac{1}{e_i}$$

- $a_i$: awarded MW.
- $F$: line capability, MW.
- $R_i$: requested MW.
- $e_i$: effect per MW on the binding line, dimensionless.

**Source.** Stage 1A: "up to 60% of the network service peak load (NSPL)". Stage 1B: "up to value of network service peak load minus awarded ARRs from Stage 1A". Stage 2 "is a two-round allocation procedure", with requests limited "to one half of the Network customer's peak load remaining unallocated". Example: load 100, Stage 1 award 70, so $(100-70)/2=15$ MW per round. Qualifying firm point-to-point customers get 50% in Stage 1A. ARRs are "specified to the nearest 0.1 MW". The proration equation is an image in the PDF, which I read from the page: "Prorated ARR Amount Awarded = (Line Capability MW) x (Requested MW / Total Requested ARR MW) x (1/ ARR Effect per MW on Line A-B)" **[P]** — [M06 §4.2, §4.3, §4.5, p. 30](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf). Stage 1A is preserved: PJM plans upgrades "to maintain the feasibility of Stage 1A ARRs" and analyses 10 years ahead at 60% of NSPL **[P]** — same, §4.2. "Stage 1A ARR allocations cannot be prorated" **[P]** — [IMM Q2 2026 §13, p. 1015](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf).

**How markets differ.** MISO uses registered entitlements, Stage 1A long-term rights, Stage 1B and Stage 2, and infeasible Stage 1A rights are kept and paid by uplift on long-term right holders. Its reduction method is a weighted least squares penalty, which from the exhibit values is $r^2/MW$ **[P]** — [BPM-004 §6.2, Appendix B §8.1.3](https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip). NYISO has no ARR: auction revenue goes to transmission owners through Net Auction Revenue, and existing rights are grandfathered **[P]** — [OATT Att. N §20.3](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf). ERCOT has no ARR either: CRR auction revenue goes to load through CARD, cross-zone by system load ratio share and same-zone by zonal share at the monthly coincident peak, and ERCOT grants "Congestion Revenue Rights, or PCRRs, to Non-Opt-In Entities (NOIEs) based on generation ownership or contractual arrangements that predate retail competition" **[P]** — [ERCOT IMM, p. 66](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). SPP uses ARRs that are updated from OASIS reservations **[S]** — [LEI evaluation for MISO, 2023-01-12](https://cdn.misoenergy.org/20230112_LEI%20ARR-FTR%20Market%20Evaluation%20Report627572.pdf).

**Worked example, reproducing PJM's Exhibit 1, then the same inputs under MISO's method.** Line limit 50 MW. Two requests, 200 MW each, effects 0.50 and 0.25. Requested flow is $100+50=150$ MW.

PJM: $50\times\frac{200}{400}\times\frac{1}{0.50}=$ **50 MW** and $50\times\frac{200}{400}\times\frac{1}{0.25}=$ **100 MW**. Flow check: $25+25=50$.

MISO weighted least squares: minimize $(r_1^2+r_2^2)/200$ subject to $0.5r_1+0.25r_2\ge100$. The first-order conditions give $r_1=2r_2$, so $1.25r_2=100$, $r_2=80$, $r_1=160$. Awards are **40 MW** and **120 MW**. Flow check: $20+30=50$. The solver agrees. Same network, same requests, and a different customer gets more.

**Published data.** PJM `2026-2027-1a-mw-and-nspl.xlsx`, `2026-2027-annual-arr-bids.xlsx`, `2026-2027-stage-1-resources-by-zone.xlsx`, `...-stage-1a-over-allocation.xlsx`, `...-facilities-loaded-95-percent-after-stage-1.xlsx` **[L]** — [PJM FTR page](https://www.pjm.com/markets-and-operations/ftr).

**Turkish counterpart.** None. The closest idea is how capacity payments go to a listed fleet by formula, but that is unrelated to the network.

#### 6. ARR settlement and self-scheduling

**Produces.** A planning-year credit or charge in \$, paid to the ARR holder from auction revenue.

**Formula.**

$$TA^{ARR}=\sum_{r=1}^{R}\frac{q}{R}\,\left(P_{d,r}-P_{s,r}\right)$$

$$\text{Credit}_i=\begin{cases}TA_i&TA_i<0\\ \kappa\,TA_i&TA_i>0\end{cases},\qquad\kappa=\min\left(1,\ \frac{A-\sum_{j:TA_j<0}TA_j}{\sum_{j:TA_j>0}TA_j}\right)$$

- $q$: ARR MW.
- $R$: rounds, 4 in PJM.
- $P_{d,r}$, $P_{s,r}$: annual FTR obligation nodal prices at sink and source in round $r$, \$/MW.
- $A$: net auction revenue in the period, \$.

Self-scheduled FTR in PJM: 25% of the MW clears in each round at that round's price, so the FTR cost equals the ARR target exactly.

**Source.** "ARR Target Allocation = (ARR MW / # of rounds) * (LMPSink − LMPSource)", with those LMP values being "results for FTR Obligations from the appropriate round of the Annual FTR auction" **[P]** — [M06 §2.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf). Negative targets are charged in full and positive targets are prorated **[P]** — [PJM Manual 28, Rev. 105, §17.1, effective 2026-12-01](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf). Daily test against revenue: monthly auction net revenue over days in month plus annual net revenue over days in planning period plus long-term net revenue over days in planning period **[P]** — same, §16.4. "25% of the MW amount self-scheduled in Round 1 will clear in each round" **[P]** — [M06 §6.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf). M06 §8.2 says settlements are "performed on a daily basis" and M28 §17.1 says "on a monthly basis", so the two manuals disagree on wording.

**How markets differ.** MISO's ARR price blends the round price on converted MW with the equal-weighted average on unconverted MW:

$$P=\frac{\sum_iP_iX_i+\left(X-\sum_iX_i\right)\sum_jP_j/3}{X}$$

MISO's exhibit gives $(20{,}000+40{,}000+60{,}000+90\times2{,}000)/150=$ \$2,000 per MW **[P]** — [BPM-004 §6.2](https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip). Remaining annual auction revenue goes to Stage 2-eligible holders pro rata to the gap between nomination cap and ARR MW owned **[P]** — same, §6.1.

**Worked example, real prices, PJM 2026/27.** A 100 MW ARR from WESTERN HUB to DOM, 24-hour obligation prices **[L]**:

| Round | DOM \$/MW | WESTERN HUB \$/MW | Spread \$/MW |
|---:|---:|---:|---:|
| 1 | 213,854.85 | 112,731.45 | 101,123.40 |
| 2 | 215,185.00 | 113,569.00 | 101,616.00 |
| 3 | 216,500.34 | 117,717.35 | 98,782.99 |
| 4 | 221,222.89 | 119,447.12 | 101,775.77 |

1. Each round counts 25 MW.
2. $25\times(101{,}123.40+101{,}616.00+98{,}782.99+101{,}775.77)=$ **\$10,082,454**.
3. Per MWh over 8,760 hours: \$11.51.
4. If self-scheduled, the holder buys 25 MW each round at those same prices and pays \$10,082,454, so ARR credit and FTR cost cancel and the holder is left with the FTR.

Proration, illustrative. Targets +100, +80, −30. Net auction revenue 120. Then $\kappa=\min(1,(120+30)/180)=0.8333$. Credits are 83.33, 66.67 and −30. The deficiency of 30 waits for year-end excess congestion charges.

**Published data.** PJM `2026-2027-nspl-arr-credits-zonal.xlsx`, fields `Zone Name, NSPL MW, ARR Credit $ (Physical), ARR Credit $ (Residual), Total ARR Credit $`. Total \$3,818.8 million for 2026/27, of which DOM \$1,482.7 million on 24,678.1 MW, about \$60,080 per MW of peak load **[L]**. "Residual" there means residual metered load as the sink zone, not residual ARRs **[L]**.

**Turkish counterpart.** None. The zero balance account returns balancing surpluses to the system, not to load holding a right.

#### 7. Revenue adequacy

**Produces.** A property, not a payment: if the rights passed the SFT on the same network the day-ahead market uses, day-ahead congestion revenue covers them.

**Formula.** Let $y^*$ be net injections in the day-ahead solution and $y^f=\sum_kq_k(e_{r_k}-e_{d_k})$ the injections implied by rights, both summing to zero. With $\pi=\lambda\mathbf 1-H^\top\mu$:

$$CR=-\pi^\top y^*=\mu^\top Hy^*=\mu^\top F,\qquad\sum_kTA_k=-\pi^\top y^f=\mu^\top Hy^f\le\mu^\top F=CR$$

The inequality uses $\mu\ge0$ and $Hy^f\le F$. If the auction used limit $F^{A}$ and the day-ahead market used $F^{DA}$, the shortfall is

$$\sum_kTA_k-CR=\sum_l\mu_l\left(Hy^f-F^{DA}\right)_l$$

**Source.** Hogan's eq. (13) and the following statement: "at the market equilibrium prices the net payments collected by the system operator through the actual dispatch ... would be greater than or equal to the payments required under the PTP-FTR forward obligations" **[P]** — [Hogan 2002, p. 28](https://belfercenter.org/sites/default/files/pantheon_files/files/publication/Financial%20Transmission%20Right%20Forumulations.pdf). Monitor's plain version: "If the FTRs issued by MISO are physically feasible ... MISO will always collect enough congestion revenue in the day-ahead market to 'fully fund' the FTR entitlements" **[P]** — [MISO IMM 2025 SOM, p. 53](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf). Original theory: Hogan, Contract Networks for Electric Power Transmission, Journal of Regulatory Economics, 1992 **[S]**, not read. Hogan's condition needs feasibility at some control setting, not at the dispatched one **[P]** — Hogan 2002, p. 28. The proof is for the DC model, and a nonlinear proof is not generally available **[S]** — [Lesieutre and Hiskens, summarized by search](https://web.eecs.umich.edu/~hiskens/publications/ps_nov05_1.pdf).

**How markets differ.** NYISO writes the shortfall formula into its tariff almost exactly as above. Formula N-5 is:

$$DCR_{a,h}=\text{ShadowPrice}_{a,h}\times\left(FLOW_{a,h,DAM}-FLOW_{a,h,TCC\,Auction}\right)+\ldots$$

with two more terms for ratings changes and for unsold capacity **[P]** — [OATT 20.2.4.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf). The PJM monitor rejects the framing: "Based on market logic, there is no such thing as surplus FTR auction revenue and there is no such thing as revenue inadequacy", and "Target allocations are not congestion" **[P]** — [IMM Q2 2026 §13, pp. 961, 1015](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf).

**Worked example, illustrative.** Rights set 1 (A→C 600, B→C 300) were sold with a 500 MW limit.

1. Normal day: $\mu=60$. Target allocations are $600\times40+300\times20=$ \$30,000. Congestion revenue is $60\times500=$ \$30,000. Fully funded.
2. Outage day: the day-ahead limit falls to 400 MW. Dispatch moves to $g_1=300$, $g_2=600$. LMPs stay 20, 40, 60 because the same units stay marginal.
3. Load pays \$54,000, generators get \$30,000, so congestion revenue is $60\times400=$ \$24,000.
4. Targets stay \$30,000. Shortfall **\$6,000**, payout ratio 80%. Formula check: $60\times(500-400)=$ \$6,000.

NYISO's Formula N-5 gives the same magnitude from the same numbers: $-60\times(400-500)=6{,}000$, using the tariff's negative shadow price.

**Published data.** PJM IMM Tables 13-47 and 13-48 **[P]**. MISO IMM Figure 28 **[P]**. ERCOT IMM Figure 43 **[P]**. SPP MMU funding tables **[P]**.

**Turkish counterpart.** The zero balance account, eq. (21): $SBDT=\sum(KEYATT-KEYALT)-\sum EDT+\sum K\ddot{U}PST$ (baseline, section 10). It is the same accounting idea, a residual that makes the operator neutral, but it holds balancing and imbalance money and has no rights on the other side.

#### 8. Underfunding and the funding waterfall

**Produces.** The actual credit each holder receives, which can be below target.

**Formula, PJM.** For each hour:

$$A_h=CR^{DA}_h+JOA_h-\sum_{p:TA_{p,h}<0}TA_{p,h},\qquad\rho_h=\min\left(1,\frac{\max(A_h,0)}{\sum_{p:TA_{p,h}>0}TA_{p,h}}\right)$$

$$\text{Credit}_{p,h}=\begin{cases}TA_{p,h}&TA_{p,h}<0\\ \rho_hTA_{p,h}&TA_{p,h}>0\end{cases},\qquad\text{Deficiency}_{p,h}=TA_{p,h}-\text{Credit}_{p,h}$$

- $CR^{DA}_h$: implicit plus explicit day-ahead congestion charges, \$.
- $JOA_h$: market-to-market value with MISO and NYISO, \$.
- $TA_{p,h}$: participant $p$'s net hourly target, \$.

Then the month and year stages:

1. Excess charges from other hours, plus FTR auction revenue above ARR targets, pay deficiencies of that month pro rata.
2. What remains pays earlier deficiencies of the planning period pro rata.
3. What remains carries forward.
4. At year end, excess pays ARR deficiencies.
5. What remains goes to ARR holders with net positive targets.

Anything still unpaid at year end becomes a transmission rights uplift, charged to FTR holders by net positive target.

**Source.** [M28 §8.4.2 to §8.4.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) and [M06 §8.4, §8.5](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf) **[P]**. Net negative holders "will always receive 100% of their FTR Target Allocations as negative Day-Ahead Transmission Congestion Credits". A negative monthly total excess is "allocated as a positive charge to Day-Ahead Operating Reserve" **[P]** — M28 §8.4.3, §8.4.4. Balancing congestion goes to load: "allocated ... in proportion to their real-time load (de-rated for transmission losses) plus their real-time PJM exports" **[P]** — M28 §8.4.6. History: the direct assignment of balancing congestion and market-to-market payments to load began in the 2017/2018 planning period **[P]** — [IMM Q2 2026 §13, p. 1015](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf). The D.C. Circuit upheld the exclusion on 2018-06-12: "FERC reasonably determined that including balancing congestion 'reduces the efficacy of FTRs as a hedge'" **[P]** — [Case 17-1101 memorandum](https://media.cadc.uscourts.gov/judgments/docs/2018/06/17-1101-1735492.pdf).

**How markets differ.**

| Market | Funding pool | Time step | Shortfall falls on | Surplus goes to | Latest result |
|---|---|---|---|---|---|
| PJM | DA congestion, negative targets, excess auction revenue | Hour, month, planning year | FTR holders, by uplift | ARR holders | 2025/26: \$762.0 million surplus to ARR holders **[P]** |
| MISO | DA congestion plus obligation charges; JOA adjustments | Hour, month, calendar year. Formula: $\text{FTR\_FFG\_HR}=\text{AO\_FTR\_TARG\_CR}+\text{FTR\_PTP\_OBL\_CHARGE}-\text{FTR\_HR\_ALC\_HR}$, and `FTR_GUL_HR` is its negative **[P]** — [MS-OP-029 C.7, C.8](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) | FTR holders, pro rata to period targets | Rolled forward, then year-end pro rata to unpaid holders | 2025 fully funded, with surpluses offsetting large shortfalls in January and December **[P]** — [MISO IMM, p. 53](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf) |
| ISO-NE | DA revenue, RT revenue and negative targets, monthly | Month, then calendar year-end, with interest on unpaid amounts | FTR holders, proportional | "the entities who paid Congestion Costs" **[P]** — [MR1 III.5.2.5, III.5.2.6](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) | Not read |
| NYISO | Congestion Rents | Hour, netted monthly | Transmission owners: TCC paid in full, and $NetCongestionRents_h=CongestionRents_h-TCCPayments_h-\ldots$ goes to owners by allocation factor, Formulas N-1 and N-15 **[P]** — [OATT 20.2.1, 20.2.5](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf) | Transmission owners | 2025: \$62 million surpluses and \$31 million shortfalls allocated by TCC auction revenue **[P]** — [NYISO IMM 2025 SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf) |
| ERCOT | DAM congestion rent, balancing account | Month | First, CRRs sinking at generator locations on the affected facility, by the loss of day-ahead transfer capability. Then a prorated charge on all positive CRRs | Refund prior short pays. Fund capped at \$10 million. Rest to LSEs | 2025: about \$293 million surplus, last short payment November 2020, but derations cut \$33 million and funding to about 99% **[P]** — [ERCOT IMM, pp. 67-69](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| SPP | DA congestion | Not read | Not read | ARR surplus | 2025: TCR funding 85% against a 90 to 100% target, shortfall \$358 million, ARR funding 128%, LSEs hedged at 158% of congestion cost **[P]** — [SPP MMU 2025 report](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf) |
| CAISO | Balancing account, then pro rata to positive CRRs in the older design. Track 1B proposed shortfall allocation "on a constraint-by-constraint basis" | Daily by constraint, month-end settlement | CRRs with flow on the constraint | Measured demand **[S]** — [CAISO Track 1B presentation, search summary](https://www.caiso.com/Documents/Presentation-CongestionRevenueRightsAuctionEfficiencyTrack1B.pdf), [FERC order ER19-26, listing only](https://www.caiso.com/Documents/Nov9-2018-OrderAcceptingTariffRevisions-CRRTrack1BModification-ER19-26.pdf) | Not read |

**Worked example, illustrative, PJM.** One hour. Day-ahead congestion charges \$24,000. Net targets: P +24,000, Q +10,000, R −4,000.

1. $A_h=24{,}000-(-4{,}000)=$ \$28,000.
2. Positive targets sum to \$34,000, so $\rho=28{,}000/34{,}000=0.8235$.
3. Credits: P \$19,764.71, Q \$8,235.29, R −\$4,000.
4. Deficiencies: P \$4,235.29, Q \$1,764.71, total \$6,000.
5. Month end: excess from other hours \$3,500 plus \$1,000 of surplus auction revenue gives \$4,500. Top-ups pro rata: P \$3,176.47, Q \$1,323.53.
6. **\$1,500** stays unpaid and moves to the next stage.

MISO, same idea with its names, illustrative: targets A 12,000, B 8,000, funds 15,000. `FTR_HR_ALC` A 9,000, B 6,000. `FTR_FFG` A +3,000, B +2,000. `FTR_GUL` A −3,000, B −2,000. The guarantee and the uplift cancel hour by hour. They differ later because the monthly and yearly uplift is restated pro rata to period target credit, and MISO warns that this "may result in an AO bearing a larger portion of the cost than it received".

ISO-NE, illustrative: DA revenue 900,000, RT revenue −100,000, negative targets 50,000, so the pool is \$850,000 against positive targets of \$1,000,000. Payout 85% for the month, and the unpaid 15% waits for year end with interest.

NYISO, illustrative: rents 24,000, TCC payments 30,000. TCC holders get all 30,000. Net Congestion Rents is −\$6,000. Under the tariff the part traceable to a facility status change goes to the responsible owner, and the rest goes to all owners by allocation factor.

Real PJM funding **[P]** — [IMM Q2 2026 §13, Tables 13-47 and 13-48; ARR targets from Table 13-10, p. 975](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf):

| \$ million | 2024/25 | 2025/26 |
|---|---:|---:|
| ARR target allocations, all residual ARRs included | 1,468.7 | 1,918.1 |
| FTR auction revenue | 1,664.9 | 2,158.1 |
| Hourly congestion revenue | 2,494.9 | 5,652.3 |
| Net FTR target allocations | 2,731.0 | 5,130.3 |
| Payout, congestion and ARR surplus | 98.8% | 100.0% |
| Remaining deficiency | 39.9 | 0 |
| Remaining surplus to ARR holders | 0 | 762.0 |

Corrected 2026-12-28: this table carried the ARR targets of Table 13-47, \$1,448.1 million and \$1,885.5 million. They leave part of the residual ARRs out. Only the Table 13-10 totals rebuild the auction surplus: 1,664.9 − 1,468.7 = 196.2, and 2,158.1 − 1,918.1 = 240.0 against a published 239.9, which is rounding.

Two warnings on that table. In the 2024/25 column the printed "Positive" and "FTR Target Allocations" rows look swapped, because $3{,}304.4-573.4=2{,}731.0$ and Table 13-48 totals 2,731.0. The printed "Congestion" payout of 75.5% is 2,494.9/3,304.4, so on the net basis it would be 91.4%. In the 2025/26 column, 6,530.4 − 1,400.2 = 5,130.2 against a printed 5,130.3, which is rounding.

Monthly original payout ratios were as low as 73.2% in March 2025 and 86.2% in March 2026 before end-of-period adjustments **[P]** — same, Table 13-48. January 2026 alone had revenue \$1,359.7 million against target \$996.0 million, in Winter Storm Fern **[P]** — same.

**Published data.** Tables above. PJM billing line items: Transmission Congestion Credits, FTR Auction charge and credit, ARR credit **[P]** — [M28](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf). ISO-NE `cong-rev-summary` **[L]**. MISO settlement statement **[P]**.

**Turkish counterpart.** Fark Tutarı (`dam-diff`) is the closest allocation rule: uplift on sell orders is charged to DAM buyers by share of purchases, uplift on buy orders to DAM sellers (baseline, section 10). Nobody holds a right that gets prorated, so there is no payout ratio.

#### 9. FTR credit requirement

**Produces.** Collateral in \$ that a participant must post with the RTO. It is not a cost, but its carry is.

**Formula, PJM, Attachment Q.**

$$CR^{FTR}=\max\left\{\max\left(IM-ARR-MTA,\ 0.10\times MWh\right)-RG,\ 0\right\}$$

$$IM=IM^{\text{Obl}}+IM^{\text{Opt}},\qquad IM^{\text{Opt}}=\sum\left(\text{cost}-HV\right)$$

$$HV=(0.5\,V_1+0.3\,V_2+0.2\,V_3)\times(1\pm0.10)$$

- $IM$: initial margin, \$.
- $IM^{\text{Obl}}$: historical simulation value-at-risk at 99%, straight sum for long-term positions and 20% straight sum plus 80% weighted root sum of squares for balance-of-planning-period positions.
- $ARR$: prorated ARR credits held, \$.
- $MTA$: mark-to-auction, the sum of (latest cleared price − original price) × quantity, \$.
- $MWh$: portfolio volume, with cleared sells subtracted.
- $RG$: realized gains or losses not yet paid out, \$.
- $V_1,V_2,V_3$: value of the path in the last three years, most recent first.
- $HV$: raised 10% for counterflow, lowered 10% for prevailing flow.

**Source.** The formula and each term **[P]** — [PJM OATT Attachment Q §VI.C, stamped effective 2026-03-10, docket ER26-980-000](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf). Weights 50%, 30%, 20% **[P]** — OATT Definitions, "FTR Historical Value".

**How markets differ.** NYISO's TCC credit uses term-based formulas in Attachment K §26.4.2.4 **[P]** — [NYISO MST, stamped 2026-10-21, ER26-3586-000](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf). MISO requires security posted 5 business days before the bid window **[S]** — [MISO auction workshop, search summary](https://cdn.misoenergy.org/20260401%20FTR%20Auction%20Workshop%20Presentation747785.pdf). ERCOT uses TPES for positional CRR risk, and over the last two years "exposure to positional risks from CRRs has driven most of this collateral" **[P]** — [ERCOT IMM 2025 SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf).

**Worked example, illustrative.** Obligation IM \$1,200,000, option IM \$100,000, ARR credits \$200,000, mark-to-auction −\$150,000, 2,000,000 MWh, realized gain \$50,000.

1. $IM-ARR-MTA=1{,}300{,}000-200{,}000+150{,}000=$ \$1,250,000.
2. Floor: $0.10\times2{,}000{,}000=$ \$200,000, not binding.
3. Requirement: $1{,}250{,}000-50{,}000=$ **\$1,200,000**.

One month of a prevailing-flow option: cost \$20,000, values 18,000, 22,000, 26,000. $HV=0.5(18{,}000)+0.3(22{,}000)+0.2(26{,}000)=$ \$20,800, reduced 10% to \$18,720. Contribution: **\$1,280**.

**Published data.** Not published per participant. PJM reports two collateral and four payment defaults in the first six months of 2026 **[P]** — [IMM Q2 2026 §13, p. 959](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf).

**Turkish counterpart.** VEP collateral has the same family of items: entry, contract, physical delivery, net loss, mark-to-market update, and spread discounts **[P]** — [EPİAŞ VEP collateral pages](https://www.epias.com.tr/teminat/vadeli-elektrik-piyasasi-kapsamindaki-teminatlar/toplam-vadeli-elektrik-piyasasi-teminati/fiziksel-teslimat-teminati/). The US version adds a tail model on a spread that can reach large values, where VEP margins a single national base-load price.

#### What changed in 2025 and 2026 for transmission rights

- PJM's old off-peak product ends: "Existing off-peak FTRs will expire by June 2026", replaced by daily off-peak and weekend on-peak **[P]** — [M06 §6.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf).
- July 2025: "July ARR funding was deficient for the first time since ARRs were introduced", because residual ARR targets exceeded monthly auction revenue. It was funded later **[P]** — [IMM Q2 2026 §13](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf).
- 2025/26: FTR profits \$2.2 billion, the highest since at least 2010/11, with financial entities at \$1.6 billion and physical at \$595.3 million **[P]** — same, p. 961.
- 2025/26: ARRs and self-scheduled FTRs offset 55.7% of congestion **[P]** — same.
- 2026/27 Annual FTR Auction: net revenue \$3,755.8 million, up 98.2% from \$1,895.3 million **[P]** — [IMM Q2 2026 §13, Table 13-47](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf). The \$3,755.8 million is reproduced from PJM's files **[L]**. Corrected 2026-12-28: this line had \$1,875.3 million, which stands only in the report's overview and does not give 98.2%.
- Financial entities owned 89.2% of FTRs in 2025/26, and self-scheduled FTRs were 3.4% of those held **[P]** — same.
- PJM M06 Rev. 35 took effect 2026-09-24, with conforming changes for docket ER22-2110 only **[P]** — [M06, Current Revision](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf). Rev. 34 (May 2025) added market suspension rules **[S]**.
- MISO: BPM-004 r29 effective 2026-07-31, revising the base-loading description in §4.10.8.2 **[P]**. Its monitor recommends cutting the annual auction's share from 90 percent to about one third **[P]** — [MISO IMM 2025 SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf).
- ERCOT: NPRR 1288, November 2025, ended multi-month block purchases **[P]** — [ERCOT IMM, p. 65](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). The Protocols' Section 7 has a 2025-12-05 version, which coincides with RTC+B go-live **[S]**.

#### Code for question 1

```python
# q1: congestion, FTR, SFT, auction, ARR, funding, credit. Illustrative inputs unless marked real.
# Run from a scratch directory: uv run --no-project --with scipy --with numpy python q1.py
import numpy as np
from scipy.optimize import linprog, minimize

buses, lines = ["A", "B", "C"], [("A", "B"), ("A", "C"), ("B", "C")]
n, m, idx = 3, 3, {"A": 0, "B": 1, "C": 2}
A = np.zeros((m, n))
for k, (f, t) in enumerate(lines):
    A[k, idx[f]], A[k, idx[t]] = 1, -1
B = A.T @ A                                   # unit susceptance
keep = [0, 1]                                 # slack = C
X = np.zeros((n, n))
X[np.ix_(keep, keep)] = np.linalg.inv(B[np.ix_(keep, keep)])
H = A @ X                                     # PTDF, MW on line per MW injected at bus and withdrawn at C
print("PTDF rows AB,AC,BC cols A,B,C", np.round(H, 4).tolist())


def dispatch(lim_ac, load=900.0):
    F = np.array([400.0, lim_ac, 500.0])
    Hg = H[:, :2]
    r = linprog([20.0, 40.0], A_ub=np.vstack([Hg, -Hg]), b_ub=np.hstack([F, F]),
                A_eq=[[1, 1]], b_eq=[load], bounds=[(0, 1000)] * 2, method="highs")
    lam = r.eqlin.marginals[0]
    mu = -(r.ineqlin.marginals[:m] - r.ineqlin.marginals[m:])   # >=0 when the forward limit binds
    lmp = lam - H.T @ mu
    ms = load * lmp[2] - r.x[0] * lmp[0] - r.x[1] * lmp[1]
    return r.x, lam, mu, lmp, ms, F


g, lam, mu, lmp, ms, F = dispatch(500.0)
print("DA dispatch", g, "lambda", lam, "mu", mu, "LMP", np.round(lmp, 2))
print("flows", np.round(H @ np.array([g[0], g[1], -900.0]), 2), "MS", ms, "mu*F", float(mu @ F))


def vec(s, k):
    v = np.zeros(n); v[idx[s]] += 1; v[idx[k]] -= 1
    return v


flow = lambda fs: H @ sum(q * vec(s, k) for s, k, q in fs)
pay = lambda fs, p: sum(q * (p[idx[k]] - p[idx[s]]) for s, k, q in fs)
s1 = [("A", "C", 600.0), ("B", "C", 300.0)]
s2 = s1 + [("A", "B", 150.0)]
s3 = s2 + [("C", "A", 75.0)]
print("set1 flows", np.round(flow(s1), 2), "pay", pay(s1, lmp))
print("set2 flows", np.round(flow(s2), 2))
print("set3 flows", np.round(flow(s3), 2), "pay", pay(s3, lmp))
g2, _, mu2, lmp2, ms2, _ = dispatch(400.0)
print("derate: dispatch", g2, "LMP", np.round(lmp2, 2), "MS", ms2, "target", pay(s1, lmp2), "ratio", ms2 / pay(s1, lmp2))
L = H[1, 1] / (1 - H[2, 1])                   # LODF of AC for outage of BC; B->C transfer
otdf = H[1, :2] + L * H[2, :2]
print("LODF", round(L, 4), "OTDF A,B", np.round(otdf, 4), "post-contingency AC flow set1", 600 * otdf[0] + 300 * otdf[1])

bids = [("b1 Obl A-C", "obl", "A", "C", 800, 38), ("b2 Obl B-C", "obl", "B", "C", 500, 19),
        ("b3 Obl A-B", "obl", "A", "B", 300, 15), ("b4 Obl C-B", "obl", "C", "B", 200, -16),
        ("b5 Opt A-C", "opt", "A", "C", 200, 39)]
Lim = np.array([400.0, 500.0, 500.0])
Au = np.zeros((2 * m, len(bids)))
for j, (nm, t, s, k, q, p) in enumerate(bids):
    f = H @ vec(s, k)
    Au[:m, j], Au[m:, j] = (f, -f) if t == "obl" else (np.maximum(f, 0), np.maximum(-f, 0))
r = linprog([-b[5] for b in bids], A_ub=Au, b_ub=np.hstack([Lim, Lim]),
            bounds=[(0, b[4]) for b in bids], method="highs")
mf, mr = -r.ineqlin.marginals[:m], -r.ineqlin.marginals[m:]
print("auction award", np.round(r.x, 2), "objective", -r.fun, "shadow fwd", mf, "rev", mr)
rev = 0.0
for j, (nm, t, s, k, q, p) in enumerate(bids):
    f = H @ vec(s, k)
    pr = float((mf - mr) @ f) if t == "obl" else float(mf @ np.maximum(f, 0) + mr @ np.maximum(-f, 0))
    rev += pr * r.x[j]
    print(f"  {nm} award {r.x[j]:.1f} bid {p} clearing {pr:.2f} pays {pr * r.x[j]:.2f}")
print("revenue", round(rev, 2), "sum mu*F", round(float(mf @ Lim), 2))

req = {"#1": (200.0, .50), "#2": (200.0, .25)}
tot = sum(v[0] for v in req.values())
print("PJM ARR proration", {k: 50 * v[0] / tot / v[1] for k, v in req.items()})
w = minimize(lambda x: (x[0] ** 2 + x[1] ** 2) / 200, [100, 100], method="SLSQP", bounds=[(0, 200)] * 2,
             constraints=[{"type": "ineq", "fun": lambda x: .5 * x[0] + .25 * x[1] - 100}])
print("MISO WLS reductions", np.round(w.x, 2), "awards", np.round(200 - w.x, 2))
r_wh_dom = [213854.85 - 112731.45, 215185.00 - 113569.00, 216500.34 - 117717.35, 221222.89 - 119447.12]  # real, 24H, $/MW-yr
print("real WH-DOM by round", np.round(r_wh_dom, 2), "ARR target 100 MW", round(sum(100 / 4 * x for x in r_wh_dom), 2),
      "$/MWh", round(sum(100 / 4 * x for x in r_wh_dom) / 100 / 8760, 3))
tgt = {"X": 100.0, "Y": 80.0, "Z": -30.0}
ratio = min(1, (120 - sum(v for v in tgt.values() if v < 0)) / sum(v for v in tgt.values() if v > 0))
print("ARR credit ratio", round(ratio, 4), {k: round(v * ratio if v > 0 else v, 2) for k, v in tgt.items()})
print("MISO ARR clearing", (20 * 1000 + 20 * 2000 + 20 * 3000 + 90 * 2000) / 150)

ta = {"P": 24000.0, "Q": 10000.0, "R": -4000.0}
avail = 24000.0 - sum(v for v in ta.values() if v < 0)
pos = sum(v for v in ta.values() if v > 0)
rho = min(1, avail / pos)
cr = {k: (v * rho if v > 0 else v) for k, v in ta.items()}
de = {k: ta[k] - cr[k] for k in ta}
print("PJM hour avail", avail, "pos", pos, "rho", round(rho, 4), "credits", {k: round(v, 2) for k, v in cr.items()},
      "deficiency", {k: round(v, 2) for k, v in de.items()})
pool = 3500.0 + 1000.0
print("PJM month top-up", {k: round(pool * v / sum(de.values()), 2) for k, v in de.items()}, "left", sum(de.values()) - pool)
t = {"A": 12000.0, "B": 8000.0}
hr = {k: v * 15000 / 20000 for k, v in t.items()}
print("MISO hourly", hr, "FFG", {k: t[k] - hr[k] for k in t}, "GUL", {k: hr[k] - t[k] for k in t})
print("ISO-NE month", 900000 - 100000 + 50000, "ratio", (900000 - 100000 + 50000) / 1000000)
print("NYISO net rents", 24000 - 30000, "DCR", -60 * (400 - 500))
print("FTR P&L", 50 * 352 * 4.20, 50 * 352 * 6.35, round(50 * 352 * (6.35 - 4.20), 2), round(50 * 352 * (6.35 * .95 - 4.20), 2))
print("forfeit", max(.1, .1 * 100), 80 * .25, 22 - 5, min(80 * .25, 22 - 5) * 50)
im = 1200000 + 100000
print("FTR credit", max(max(im - 200000 + 150000, .10 * 2000000) - 50000, 0))
hv = .5 * 18000 + .3 * 22000 + .2 * 26000
print("option IM month", hv, hv * .9, 20000 - hv * .9)
```

Output:

```text
PTDF rows AB,AC,BC cols A,B,C [[0.3333, -0.3333, 0.0], [0.6667, 0.3333, 0.0], [0.3333, 0.6667, 0.0]]
DA dispatch [600. 300.] lambda 60.0 mu [-0. 60. -0.] LMP [20. 40. 60.]
flows [100. 500. 400.] MS 30000.0 mu*F 30000.0
set1 flows [100. 500. 400.] pay 30000.0
set2 flows [200. 550. 350.]
set3 flows [175. 500. 325.] pay 30000.0
derate: dispatch [300. 600.] LMP [20. 40. 60.] MS 24000.0 target 30000.0 ratio 0.8
LODF 1.0 OTDF A,B [1. 1.] post-contingency AC flow set1 899.9999999999998
auction award [650.   0.   0. 200. 200.] objective 29300.000000000004 shadow fwd [ 0. 57.  0.] rev [0. 0. 0.]
  b1 Obl A-C award 650.0 bid 38 clearing 38.00 pays 24700.00
  b2 Obl B-C award 0.0 bid 19 clearing 19.00 pays 0.00
  b3 Obl A-B award 0.0 bid 15 clearing 19.00 pays 0.00
  b4 Obl C-B award 200.0 bid -16 clearing -19.00 pays -3800.00
  b5 Opt A-C award 200.0 bid 39 clearing 38.00 pays 7600.00
revenue 28500.0 sum mu*F 28500.0
PJM ARR proration {'#1': 50.0, '#2': 100.0}
MISO WLS reductions [160.  80.] awards [ 40. 120.]
real WH-DOM by round [101123.4  101616.    98782.99 101775.77] ARR target 100 MW 10082454.0 $/MWh 11.51
ARR credit ratio 0.8333 {'X': 83.33, 'Y': 66.67, 'Z': -30.0}
MISO ARR clearing 2000.0
PJM hour avail 28000.0 pos 34000.0 rho 0.8235 credits {'P': 19764.71, 'Q': 8235.29, 'R': -4000.0} deficiency {'P': 4235.29, 'Q': 1764.71, 'R': 0.0}
PJM month top-up {'P': 3176.47, 'Q': 1323.53, 'R': 0.0} left 1500.0000000000018
MISO hourly {'A': 9000.0, 'B': 6000.0} FFG {'A': 3000.0, 'B': 2000.0} GUL {'A': -3000.0, 'B': -2000.0}
ISO-NE month 850000 ratio 0.85
NYISO net rents -6000 DCR 6000
FTR P&L 73920.0 111760.0 37840.0 32252.0
forfeit 10.0 20.0 17 850
FTR credit 1200000
option IM month 20800.0 18720.0 1280.0
```

Live checks on the saved public files:

```python
# q0: live checks on files saved 2026-11-01. Arguments: folder with r1..r4.xlsx (PJM), isone csv, miso csv.
import csv, sys, openpyxl
base = sys.argv[1]
net = 0.0
for r in (1, 2, 3, 4):
    wb = openpyxl.load_workbook(f"{base}/pjmx/r{r}.xlsx", read_only=True, data_only=True)
    it = wb[f"Annual 2026-27 Results RD {r}"].iter_rows(values_only=True); next(it)
    buy = sell = 0.0
    for t in it:
        v = t[10] * (t[11] if t[9] == "Obligation" else (t[12] or 0))
        if t[8] == "Buy": buy += v
        else: sell += v
    net += buy - sell
    print("round", r, "buy $M", round(buy / 1e6, 1), "sell $M", round(sell / 1e6, 1))
print("net $M", round(net / 1e6, 1))
col = {"24H": 3, "OnPeak": 4, "WkndOnPeak": 5, "DailyOffPeak": 6}
it = wb["Obligation Nodal Prices RD 4"].iter_rows(values_only=True); next(it); next(it)
nod = {r[1]: r for r in it}
print("24H = sum of 3 periods, max error", round(max(abs(r[3] - r[4] - r[5] - r[6]) for r in nod.values() if None not in r[3:7]), 3), "nodes", len(nod))
it = wb["Annual 2026-27 Results RD 4"].iter_rows(values_only=True); next(it)
n = bad = o = obad = 0
for t in it:
    if t[9] == "Obligation" and t[5] in nod and t[7] in nod and t[1] in col:
        n += 1; bad += abs(nod[t[7]][col[t[1]]] - nod[t[5]][col[t[1]]] - t[11]) > .02
    if t[9] == "Option":
        o += 1; obad += (t[12] or 0) < (t[11] or 0) - .02
print("obligation rows", n, "MCP != sink-source", bad, "| option rows", o, "option MCP < obligation MCP", obad)
it = wb["Binding Constraints RD 4"].iter_rows(values_only=True); next(it); next(it)
rows = list(it)
sm = sum(abs(r[3 + i] or 0) * (r[6 + i] or 0) for r in rows for i in range(3))
print("binding rows", len(rows), "sum |marginal value| x limit, $M", round(sm / 1e6, 1))
top = max(rows, key=lambda r: abs(r[3] or 0)); print("largest on-peak", top[0], top[1], top[3], top[6])
rows_ = [r for r in csv.reader(open(f"{base}/live/isone_da", errors="ignore")) if r and r[0] == "D"]
print("ISO-NE rows", len(rows_), "max |LMP-E-C-L|", max(abs(float(r[6]) - float(r[7]) - float(r[8]) - float(r[9])) for r in rows_))
g = {r[2]: r for r in rows_ if r[4] == ".H.INTERNAL_HUB"}; k = {r[2]: r for r in rows_ if r[4] == "UN.ALTRESCO13.8ALTR"}
h = [f"{x:02d}" for x in range(8, 24)]
print("on-peak hub", round(sum(float(g[x][6]) for x in h) / 16, 2), "node", round(sum(float(k[x][6]) for x in h) / 16, 2),
      "cong diff", round(sum(float(k[x][8]) - float(g[x][8]) for x in h) / 16, 3), "loss diff", round(sum(float(k[x][9]) - float(g[x][9]) for x in h) / 16, 3))
L = list(csv.reader(open(f"{base}/live/miso_da_expost", errors="ignore")))
d = {(r[0], r[2]): [float(x) for x in r[3:27]] for r in L[5:] if len(r) > 10}
print("MISO rows", len(d), "INDIANA.HUB HE18", [d[("INDIANA.HUB", v)][17] for v in ("LMP", "MCC", "MLC")],
      "EAI.WSTMMP.ARR HE18", [d[("EAI.WSTMMP.ARR", v)][17] for v in ("LMP", "MCC", "MLC")])
wh, dom = nod[51288], nod[34964545]
print("WH-DOM 24H", round(dom[3] - wh[3], 2), round((dom[3] - wh[3]) / 8760, 2), "OnPeak", round(dom[4] - wh[4], 2), round((dom[4] - wh[4]) / 4096, 2))
ws = openpyxl.load_workbook(f"{base}/pjmx/nspl.xlsx", read_only=True, data_only=True).worksheets[0]
for r in ws.iter_rows(values_only=True):
    if r[0] in ("DOM", "Total"):
        print(r[0], r[1], [round(x / 1e6, 1) for x in r[2:5]], round(r[4] / r[1], 0) if r[1] else "")
ws = openpyxl.load_workbook(f"{base}/pjmx/ice_elec.xlsx", read_only=True, data_only=True).worksheets[0]
pj = [r for r in ws.iter_rows(values_only=True) if r[0] and "PJM" in str(r[0])]
for r in pj[-2:]:
    print(r[0], r[1].date(), r[2].date(), r[4:7], r[8:11])
```

Output:

```text
round 1 buy $M 976.8 sell $M 57.4
round 2 buy $M 984.6 sell $M 43.2
round 3 buy $M 998.3 sell $M 34.8
round 4 buy $M 1035.7 sell $M 104.3
net $M 3755.8
24H = sum of 3 periods, max error 0.01 nodes 15538
obligation rows 134067 MCP != sink-source 0 | option rows 5296 option MCP < obligation MCP 0
binding rows 987 sum |marginal value| x limit, $M 4921.4
largest on-peak Pres - Tibbs 138 kV l/o Commodore - Jord 345_kV GNRC -250000 46
ISO-NE rows 28968 max |LMP-E-C-L| 1.4210854715202004e-14
on-peak hub 38.13 node 37.1 cong diff 0.0 loss diff -1.028
MISO rows 7884 INDIANA.HUB HE18 [77.34, 6.47, 1.14] EAI.WSTMMP.ARR HE18 [109.48, 42.4, -2.65]
WH-DOM 24H 101775.77 11.62 OnPeak 63753.42 15.56
DOM 24678.1 [10.7, 1471.9, 1482.7] 60080.0
Total None [262.2, 3556.6, 3818.8] 
PJM WH Real Time Peak 2026-10-26 2026-10-27 (67, 63.65, 64.89) (36800, 43, 28)
PJM WH Real Time Peak 2026-10-27 2026-10-28 (65, 63, 63.91) (37600, 46, 21)
```

### Inferences

- **The FTR is a spread forward with a network-shaped supply curve.** Supply is not chosen by anyone. It is the feasible region of the SFT. So FTR "supply" falls when PJM models more outages, and the monitor's complaint about outage selection is a complaint about a supply decision.
- **Underfunding is a modeling gap with a price tag.** Calculation 7 shows that shortfall is shadow price times the MW difference between auction and day-ahead flow. NYISO bills that exact product to the owner of the outage. PJM spreads it across holders. A trader should therefore price a path's expected payout ratio off the outage schedule.
- **Option clearing is the reason PJM limits option paths.** Options add worst-case loading with no counterflow, so they consume capacity inefficiently. That follows from the SFT term, and it fits PJM's stated reason, "to prevent potential auction clearing performance issues".
- **PJM's 2026/27 price jump looks like a re-rating of congestion after Fern and data center load.** Net revenue nearly doubled, but the sources I read do not decompose it, so the causes are my reading.
- **ERCOT is the odd market.** It pays on the full price spread and has no ARR. A Turkish reader might find it the easiest to read, since a CRR there behaves like a contract on two named prices.

### Gaps

- **ERCOT Protocols Section 7** returned 403, so §7.9 formulas, including the deration calculation and PCRR terms, are from the monitor and search summaries.
- **CAISO tariff and BPM for CRR** could not be reached, since `caiso.com` does not resolve here. Sibling note 03 traces this to the host's name servers from this network, and a resolver override was refused by this session's permission system in sibling note 04, so I did not try one. From memory only and unverified: CAISO allocates CRRs to load-serving entities, auctions the remainder, and uses seasonal and monthly time-of-use products. Treat this as a lead, not a finding. Whether the Track 1B rule stands today, and what EDAM changed for CRRs in 2026, I could not confirm.
- **SPP protocols** were not read. Figures are from the MMU report.
- **Round-level reconciliation of duals.** The sum of absolute marginal value × limit across Round 4 is \$4,921 million, against about \$931 million of net revenue. The difference probably comes from fixed pre-existing positions, the round capacity share and period scaling, but I did not reconcile it.
- **A reported 2026 D.C. Circuit ruling on PJM congestion revenues.** One trade-press headline surfaced in search, and I could not confirm a date or docket. Treat it as unverified.
- **What dockets ER26-980 and ER26-2446 changed.** They are the effective-date stamps on Attachment Q and OA Schedule 1 §1.10, and I did not read the filings.
- **Hogan 1992** was not opened. The theorem is cited from Hogan 2002.
- **The IMM's Table 4-13 and 13-47 oddities** are flagged from arithmetic. I did not ask anyone to confirm them.

## How do virtual bids work: INC and DEC profit and loss, up-to-congestion transactions, credit and uplift exposure?

### Takeaway

A virtual is a day-ahead position that the market automatically closes at the real-time price, so its gross profit is the DA minus RT spread with nothing physical behind it. The cost that decides whether it works is uplift, and that varies by market: in the first half of 2026 a PJM INC in the East region paid about \$3.12/MWh in average deviation rates, which is a larger number than many spreads. Turkey has no such product, and its imbalance formula makes the nearest substitute, sitting long or short after GÖP, lose money by design.

### Cited Findings

#### 10. INC and DEC profit and loss

**Produces.** An hourly \$ amount for the participant. The counterparty is the market. An INC (increment offer) sells DA and buys back RT. A DEC (decrement bid) buys DA and sells back RT.

**Formula.**

$$\Pi^{INC}_h=q_h\left(LMP^{DA}_{n,h}-\overline{LMP}^{RT}_{n,h}\right)-q_h\,u^{INC}_h-f,\qquad\Pi^{DEC}_h=q_h\left(\overline{LMP}^{RT}_{n,h}-LMP^{DA}_{n,h}\right)-q_h\,u^{DEC}_h-f$$

$$\overline{LMP}^{RT}_{n,h}=\frac{1}{12}\sum_{i=1}^{12}LMP^{RT}_{n,i}$$

- $q_h$: cleared MW in the hour.
- $LMP^{DA}_{n,h}$: day-ahead LMP at node $n$, \$/MWh.
- $LMP^{RT}_{n,i}$: real-time LMP in five-minute interval $i$, \$/MWh. PJM flat-profiles the hourly DA MW across the 12 intervals, so the close is the simple mean.
- $u_h$: uplift rate, \$/MWh.
- $f$: administrative charges, \$.

All three LMP components settle: energy, congestion and losses.

**Source.** "The seller of an INC must buy energy in the real-time energy market to fulfill the financial obligation to provide energy. If the day-ahead price for energy is higher than the real-time price for energy, after uplift and administrative charges, the INC is profitable" **[P]** — [PJM IMM Q2 2026 SOM §3, p. 245](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf). PJM "will take the hourly sum of each Market Participant's scheduled day-ahead energy injections and flat-profile this value across each of the five minute intervals", and balancing charges are computed per interval with a divisor of 12 **[P]** — [M28 §3.8, §8.2.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf). Eligible at hubs, nodes where physical generation or load settles, residual metered load and interfaces, with a price limit of \$2,000/MWh **[P]** — [OA Schedule 1 §1.10.1A(c-2), (c-3), stamped effective 2026-10-01](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf). PJM may cap a participant at 3,000 virtual segments **[P]** — [M11 §2.3.2.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf).

**How markets differ.**

| Market | Product | Where | Close price | Source |
|---|---|---|---|---|
| PJM | INC, DEC, UTC | Hubs, settled nodes, RML, interfaces. UTC at hubs, RML and interfaces | Mean of 12 five-minute LMPs | **[P]** above |
| MISO | Virtual Bid, Virtual Offer | CPNodes. Bids and offers are netted by Asset Owner at each CPNode | Hourly RT Ex-Post LMP. "The Real-Time virtual schedule volume is equal to the Day-Ahead volume multiplied by minus one" | **[P]** [MS-OP-029 r61 D.17, BPM-005 §2.8.3](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) |
| NYISO | Virtual Load, Virtual Supply | "at a load bus specified for Virtual Transactions", with credit set per Load Zone | Not read | **[P]** [NYISO MST definitions and §26.4.2.6](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| ISO-NE | Increment Offer, Decrement Bid | "apply to the Day-Ahead Energy Market only" and must state "amount, location and price" | Not read in detail | **[P]** [Market Rule 1, scheduling rules, item (k) Virtuals](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) |
| ERCOT | PTP Obligation bids in the DAM, and "an energy-only, or virtual, bid or offer" | Settlement points | PTP purchased at the DA price difference, "liquidated based on the real-time price difference" | **[P]** [ERCOT IMM, pp. 54-55](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| CAISO | Convergence bids | Not confirmed | Not confirmed | Host unreachable |

Virtual volume and gross profit, 2025 **[P]** — [MISO IMM 2025 SOM, Table 2](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf):

| Market | Virtual load, % of load | Avg profit \$/MWh | Virtual supply, % of load | Avg profit \$/MWh |
|---|---:|---:|---:|---:|
| MISO | 15.5% | −0.30 | 15.5% | 1.49 |
| NYISO | 6.1% | 3.39 | 7.7% | 1.25 |
| ISO-NE | 4.5% | −3.19 | 8.0% | 2.67 |
| SPP | 11.6% | 1.80 | 16.7% | 3.60 |
| PJM | 5.9% | 1.01 | 6.0% | 1.24 |

**Worked example, illustrative prices, real uplift rates.** PJM, East region. 50 MW INC at a node. DA LMP \$62.40. Twelve five-minute RT LMPs: 58.2, 57.9, 55.0, 54.6, 53.1, 52.8, 54.9, 55.2, 55.6, 55.0, 54.5, 54.3.

1. RT close: the mean is \$55.0917.
2. Gross: $50\times(62.40-55.0917)=$ \$365.42.
3. Uplift, H1 2026 average rates: RTO deviation 1.288 + East deviation 0.958 + lost opportunity cost 0.875 + canceled resources 0.000 = \$3.121/MWh, or \$156.05.
4. Net: **\$209.37**, before administrative charges.

A DEC at the same prices grosses −\$365.42 and nets **−\$521.47**. Uplift makes the DA–RT band where neither side wins about \$6.24 wide.

**Published data.** Prices: PJM `da_hrl_lmps`, `rt_hrl_lmps`, `rt_fivemin_hrl_lmps` **[P]** — [gridstatus pjm.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/pjm.py). Statistics: IMM Tables 3-46 and 3-47. In H1 2026, 55.1% of 2,768,804 cleared INCs and 31.2% of 2,379,925 cleared DECs were profitable, excluding PJM administrative charges **[P]** — [IMM Q2 2026 §3, p. 246](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf). MISO charge types `DA_VIRT_EN`, `RT_VIRT_EN` **[P]**. I did not find an open PJM feed of cleared virtuals by node from here, see Gaps.

**Turkish counterpart.** There is no virtual bid, and the nearest trade fails. A party with no asset can buy in GÖP and do nothing, which leaves a positive imbalance. See calculation 29 for the numbers: it always loses against PTF while PTF is positive and above V. The closest working trade is GÖP against GİP, $(AOF-PTF)\times q$, a spread between two forward markets rather than a forward and a dispatch price.

#### 11. Up-to-congestion transactions (UTC)

**Produces.** An hourly \$ amount from a paired position: sell DA at source, buy DA at sink, then reverse in RT.

**Formula.**

$$\text{Clear if}\ \ S^{DA}_h=LMP^{DA}_{k,h}-LMP^{DA}_{s,h}\le b_h,\qquad -50\le b_h\le50$$

$$\Pi^{UTC}_h=q_h\left(S^{RT}_h-S^{DA}_h\right)-q_h\,u^{UTC}_h,\qquad S^{RT}_h=\overline{LMP}^{RT}_{k,h}-\overline{LMP}^{RT}_{s,h}$$

- $s$, $k$: source and sink.
- $b_h$: maximum spread bid, \$/MWh.
- $S^{DA}_h$, $S^{RT}_h$: DA and RT total-LMP spreads, \$/MWh.

Equivalent reading: $\Pi=q(LMP^{DA}_s-\overline{LMP}^{RT}_s)+q(\overline{LMP}^{RT}_k-LMP^{DA}_k)$, an INC at source plus a DEC at sink. The energy component cancels because the MW match at both ends, so the settled amounts are the explicit congestion and loss differences.

**Source.** "a form of Virtual Transaction that combines an offer to sell energy at a source, with a bid to buy the same megawatt quantity of energy at a sink where such transaction specifies the maximum difference between the Locational Marginal Prices at the source and sink ... limited to +/- \$50/MWh" **[P]** — [OA Schedule 1 §1.10.1A(c-1)](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf). "cleared based on the total LMP price difference" **[P]** — [M11 §2.3.2.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf). Explicit congestion on the leg: "(Sink Day-ahead Congestion Price – Source Day-ahead Congestion Price)" **[P]** — [M28 §8.2.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf). The same transaction pays Explicit Loss Charges on the source and sink Loss Prices **[P]** — [M28 §9.2.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf). Sibling note 11 says UTCs pay only the congestion difference, and §9.2.2 adds the loss difference. "The profit of a UTC transaction is the net of the separate revenues of the component INC and DEC, after uplift and administrative charges" **[P]** — [IMM Q2 2026 §3, p. 246](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf). The clearing inequality above is my reading of "the maximum difference" together with "will schedule these transactions only to the extent this difference ... is within the maximum amount".

**How markets differ.** MISO has no spread product. Its monitor still lists "Introduce a virtual spread product" as recommendation 2012-5, and traders submit matched price-insensitive supply and demand instead **[P]** — [MISO IMM 2025 SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf). ERCOT's PTP Obligation is the closest match, a purchase at the DA spread settled at the RT spread. It "represents a scheduled flow from a source node to a sink node" and paid 10.9% more in RT than its DA cost in 2025 **[P]** — [ERCOT IMM, p. 55](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). PTP bids can be linked to CRR options, and the monitor has an open recommendation for a PTP bid fee (2020-4) **[P]** — same.

**Worked example, illustrative.** PJM. 100 MW UTC, bid \$20. DA source \$31.20, DA sink \$44.70. RT source \$30.10, RT sink \$50.90.

1. DA spread $44.70-31.20=$ \$13.50, at or below \$20, so it clears.
2. RT spread $50.90-30.10=$ \$20.80.
3. Gross: $100\times(20.80-13.50)=$ \$730.
4. Check by legs: INC at source $100\times(31.20-30.10)=$ \$110. DEC at sink $100\times(50.90-44.70)=$ \$620. Sum \$730.
5. Uplift: day-ahead 0.000 + RTO deviation 1.288 + East deviation 0.958 = \$2.246/MWh, or \$224.60.
6. Net: **\$505.40**.

ERCOT PTP, illustrative: 80 MW bought at DA spread $38.00-24.50=$ \$13.50, RT spread $96.00-21.00=$ \$75.00. Profit $80\times61.50=$ **\$4,920**.

**Published data.** IMM H1 2026: cleared UTCs 33.6 million MWh, down 23.5% from 43.9 million **[P]**. 42.1% of 3,344,926 cleared UTCs were profitable. 64.2% were profitable at source, 33.3% at sink, 9.4% at both **[P]** — [IMM Q2 2026 §3, Tables 3-31 and 3-46](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf). ERCOT: DAM PTP Obligation bids and awards reports **[P]** — [gridstatus ercot.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot.py).

**Turkish counterpart.** None. It needs two prices.

#### 12. Uplift exposure

**Produces.** A daily charge on virtuals, in \$, that funds make-whole payments to generators (PJM "operating reserves" or "energy uplift", MISO RSG, ISO-NE NCPC).

**Formula, PJM.** Each rate is a pool divided by a volume, and the participant's charge is its share:

$$\text{DA OR charge}_p=C^{DA}\times\frac{D_p+DEC_p+UTC_p+X_p-DR_p}{\sum_j\left(D_j+DEC_j+UTC_j+X_j-DR_j\right)}$$

$$\text{BOR deviation charge}_{p,R}=C^{dev}_R\times\frac{\Delta_{p,R}}{\sum_j\Delta_{j,R}}$$

$$\Delta^{W}_{p,loc}=\sum_{i=1}^{12}\frac{\left|D^{DA}+DEC+UTC^{sink}+X^{DA}-L^{RT}-X^{RT}-DR\right|_i}{12},\qquad\Delta^{I}_{p,loc}=\sum_{i=1}^{12}\frac{\left|INC+M^{DA}-M^{RT}\right|_i}{12}$$

- $C^{DA}$, $C^{dev}_R$: total credits to recover, \$, for the RTO and for region $R$ in (RTO, East, West).
- $D$: cleared DA demand, MWh. $DEC$: decrements. $UTC$: up-to congestion at the sink. $X$: exports. $DR$: cleared DA load response, subtracted where applicable.
- $L^{RT}$: real-time load net of losses.
- $M$: imports.
- $loc$: zone, hub or interface. Deviations net within a location, and hubs and aggregates fully inside a zone net with that zone.

The per-MWh rates that result, by transaction type:

$$u^{INC}=r^{RTO}_{dev}+r^{reg}_{dev}+r_{LOC}+r_{canc},\qquad u^{DEC}=u^{INC}+r_{DA},\qquad u^{UTC}=r_{DA}+r^{RTO}_{dev}+r^{reg}_{dev}$$

**Source.** Day-ahead allocation, deviation definitions, netting and the 5% and 5 MWh rules for generators **[P]** — [M28 §5.3.1, §5.3.2.2 to §5.3.2.5](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf). Who pays which rate: "The INCs are responsible for paying the RTO deviation rate, the regional deviation rate, the LOC rate, and the canceled resources rate" **[P]**, and Table 4-14 **[P]** — [IMM Q2 2026 §4, p. 369](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf). "Virtual transactions, including UTCs since November 1, 2020, are required to pay uplift charges", and "Cleared UTCs are treated, for uplift purposes, like DECs at the UTC sink point" **[P]** — [IMM Q2 2026 §3, p. 246](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf). M28's revision history records this as "Updates for compliance with EL14-37, Allocation of uplift to up-to congestion transactions" **[P]**.

**How markets differ.** MISO charges day-ahead RSG on demand including cleared virtual demand bids, with an exemption flag `DA_RSG_DIST_XMPT`, and real-time RSG first-pass through two channels: a constraint management charge (`CMC_DIST`) and a day-ahead deviation and headroom charge (`DDC_DIST`) **[P]** — [MS-OP-029 r61 B.11, D.14](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip). MISO's monitor credits its "more efficient allocation of RSG costs" for high virtual volume, and says virtual supply earns more gross than virtual load "because of the RSG cost allocation" **[P]** — [MISO IMM 2025 SOM, pp. 36-37](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf). ISO-NE's monitor says it "overallocates real-time Net Commitment Period Compensation ('NCPC') charges to virtual transactions and other real-time deviations", which keeps virtual volume low **[P]** — [ISO-NE EMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf).

**Worked example, real rates.** PJM rates, January to June 2026 averages, \$/MWh **[P]** — [IMM Table 4-13](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf):

| Rate | 2025 H1 | 2026 H1 |
|---|---:|---:|
| Day-ahead | 0.000 | 0.000 |
| RTO deviation | 0.545 | 1.288 |
| East deviation | 0.158 | 0.958 |
| West deviation | 0.018 | 0.034 |
| Lost opportunity cost | 0.114 | 0.875 |
| Canceled resources | 0.000 | 0.000 |

1. INC in East 2026: $1.288+0.958+0.875+0=$ **\$3.121/MWh**. In West: $1.288+0.034+0.875=$ **\$2.197/MWh**.
2. UTC sinking in East: $0+1.288+0.958=$ **\$2.246/MWh**.
3. The same East INC in H1 2025: $0.545+0.158+0.114=$ **\$0.817/MWh**. The hurdle rose by a factor of 3.8. The monitor ties the elevated reliability rate to Winter Storm Fern, and I did not separate how much of the deviation rate rise came from the same event.

The min and max columns of that table contain impossible values, for example RTO deviation max 0.017 against an average of 1.288, so I use only the averages.

**Published data.** IMM Tables 4-13 and 4-14 **[P]**. Daily rates are published by PJM, but I could not confirm the feed name.

**Turkish counterpart.** Two pieces. Fark Tutarı (`dam-diff`) resembles DA operating reserves: both spread a make-whole across DAM volume. SBDT resembles balancing operating reserves, except that it is a residual settled with TEİAŞ rather than a rate on deviations. Turkey's penalty for deviating comes through the imbalance wedge $k$, $l$ and KÜPST, which act on physical parties, so a Turkish reader should read PJM's deviation rate as a much smaller, ex post cousin of $k$.

#### 13. Credit exposure on virtuals

**Produces.** A pre-market screen, in \$, that rejects bids when credit is short. It is a limit, not a charge.

**Formula, PJM.**

$$VCE=\sum_{n,h}\max(MWh^{bid}_{n,h},MWh^{off}_{n,h})\,NRP_n+\sum_{n,h}\left|MWh^{bid,clr}_{n,h}-MWh^{off,clr}_{n,h}\right|NRP_n+E^{UTC}$$

$$E^{UTC}=\sum_{u,h}MWh^{bid}_{u,h}\,(b_{u,h}-RP_u)+\sum_{u,h}\max\left(0,\ MWh^{clr}_{u,h}\,(c_{u,h}-RP_u)\right)$$

- $NRP_n$: Nodal Reference Price, the 97th percentile of the DA minus RT differential at $n$ in the same two-month window of the prior year, \$/MWh.
- $RP_u$: Up-to Congestion Reference Price, the percentile of the historical RT sink minus source spread, averaged over the prior two historical months. Prevailing flow 30th percentile, counterflow when bid 20th, counterflow when cleared 5th.
- $b$: bid. $c$: cleared DA spread.

The tariff adds that "hours for which the calculation for an Up-to Congestion Transaction is negative ... shall be deemed to have a zero contribution". I placed the $\max$ on the second term, where the proviso sits in the sentence, and the wording could also reach the first term.

**Source.** [PJM OATT Attachment Q §VI.A.2, stamped effective 2026-03-10, docket ER26-980-000, and Definitions N and U](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf) **[P]**.

**How markets differ.** NYISO:

$$VLCR=\sum VLG_{MWh}\times VLG_{CS},\qquad VSCR=\sum VSG_{MWh}\times VSG_{CS}$$

There are 33 supply groups and 28 load groups by season, day type and time of day. $VSG_{CS}$ is the 98th percentile of the DA minus RT differential and $VLG_{CS}$ the 97th, each weighted 1/3 on the last year and 2/3 on the last five **[P]** — [NYISO MST Att. K §26.4.2.6, stamped 2026-10-21](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf). ERCOT runs collateral through its TPE measures, \$6.9 billion in total in 2025 **[P]** — [ERCOT IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf).

**Worked example, illustrative.** PJM. One node, one day, 24 hours: 50 MW INC and 30 MW DEC bid, the same cleared the previous day, NRP \$38. UTC 100 MW, bid \$20, cleared spread \$13.50, reference price −\$3 for the bid and +\$1.50 for cleared.

1. INC and DEC, bid: $\max(50,30)\times24\times38=$ \$45,600.
2. INC and DEC, previous cleared: $20\times24\times38=$ \$18,240.
3. UTC bid: $100\times24\times(20+3)=$ \$55,200.
4. UTC cleared: $100\times24\times(13.50-1.50)=$ \$28,800.
5. Total exposure: **\$147,840**.

NYISO, illustrative: 200 MW for 16 hours in a virtual load group, with a one-year 97th percentile differential of \$36 and a five-year figure of \$45. Credit support $\tfrac13(36)+\tfrac23(45)=$ \$42, so $VLCR=200\times16\times42=$ **\$134,400**.

**Published data.** None per participant.

**Turkish counterpart.** Teminat, in particular GÖP and GİP collateral (baseline, regulation and Art. 132/E note). The Turkish calculation is about payment risk on a physical position, not a spread percentile.

#### 14. FTR forfeiture rule

**Produces.** A reduction in FTR credit, in \$, when a holder's own virtuals inflate the FTR's value. PJM keeps it out of the holder's pocket.

**Formula.** For each FTR $k$ and hour $h$:

Trigger, for binding constraint $l$:

$$\left|\sum_{v}q_v\,D_{l,v}\right|>\max(0.1,\ 0.10\,F_l),\qquad S^{DA}_{k,h}>S^{RT}_{k,h}$$

Amount:

$$\text{Forfeit}_{k,h}=\max\left(0,\ \min\left(\sum_{l\in\text{trig}}\left|\mu_l\,D_{l,k}\right|,\ \ TA_{k,h}/q_k-\frac{P_k}{H_k}\right)\right)\times q_k$$

- $v$: the holder's cleared virtuals, net portfolio.
- $D_{l,v}$: distribution factor of each virtual relative to the DA load-weighted reference bus.
- $\mu_l$: DA shadow price.
- $D_{l,k}$: FTR's factor on $l$.
- $P_k$: price paid for the FTR, \$/MW. $H_k$: hours in the period.

**Source.** "the Market Participant shall not receive any Transmission Congestion Credit ... that is attributable to the absolute value (i.e., the product of the constraint's shadow price times the distribution factor (dfax) ...) ... but no more than the excess of one divided by the number of hours in the applicable period multiplied by the amount that the Market Participant paid" **[P]** — [OA Schedule 1 §5.2.1(b), stamped effective 2024-06-30](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf). "exceeds the physical limit of such binding constraint by the greater of 0.1 MW or ten percent" **[P]** — §5.2.1(c). "In no case will the forfeit amount be less than \$0" **[P]** — [M06 §8.6](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf). The monitor reads the "greater of" as 10% of the line limit, and gives the case of paying \$5.00 with congestion at \$7.00, so a \$2.00 forfeiture **[P]** — [IMM Q2 2026 §13, pp. 1030-1031](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf). My formula is my reading of those two texts.

History: FERC upheld the rule on 2017-01-19 (158 FERC ¶ 61,038). A 2021 order struck the \$0.01 test, leaving no rule from 2021-05-21 to 2022-02-01. A constraint-based version took effect 2022-02-01 (178 FERC ¶ 61,079), affirmed in XO Energy v. FERC, D.C. Cir., 2023 **[P]** — same source, citing those orders.

**How markets differ.** MISO's monitor reports rent-seeking virtual profits from modeling gaps, and I found no equivalent automatic forfeiture in the MISO texts I read. CAISO has a CRR settlement rule for convergence bids **[S]**, unread. ERCOT PTP Obligations can be bought with links to CRRs, which is a designed link rather than a forfeiture **[P]** — [ERCOT IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf).

**Worked example, illustrative.** 50 MW FTR. Line limit 100 MW, so threshold $\max(0.1,10)=10$ MW. Holder's net virtual flow on it is 14 MW, so the test is met. DA path spread \$22, RT path spread \$6, so the second test is met. Shadow price \$80, FTR factor 0.25, so attributable value is \$20/MWh. FTR hourly cost \$5, so profit is \$17/MWh. Forfeit $\min(20,17)\times50=$ **\$850** for the hour.

**Published data.** IMM: \$6,687,074 forfeited in 2025/26, up 67.2%, and financial participants accounted for 86.4% **[P]** — [IMM Q2 2026 §13, Table 13-56](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf).

**Turkish counterpart.** No formula. The new regulation on market abuse (RG 33168, baseline) covers manipulation by conduct, not by an automatic settlement rule.

#### What changed in 2025 and 2026 for virtuals

- 2026-05-26: "a \$24.5 million single day of profits to UTCs during a transmission outage ... in Data Center Alley", described as "a record day in UTC profits for the first six months of 2026, which must be paid for by customers through higher prices or balancing congestion charges" **[P]** — [IMM Q2 2026 §3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf).
- UTC bid MW fell 18.0% and cleared MW fell 23.5% in H1 2026 against H1 2025 **[P]** — same.
- PJM's deviation rates rose sharply in H1 2026, see calculation 12.
- ERCOT: virtual ancillary service trading began after RTC went live on 2025-12-05 **[S]** — sibling note wholesale-design.
- Effective dates on PJM rules: Attachment Q §VI stamped 2026-03-10, OA Schedule 1 §1.10 stamped 2026-10-01 **[L]**. I did not read those filings.

#### Code for question 2

```python
# q2: virtual bids. Prices illustrative; uplift rates are PJM IMM Table 4-13 H1 2026 averages.
mw, da = 50.0, 62.40
rt5 = [58.2, 57.9, 55.0, 54.6, 53.1, 52.8, 54.9, 55.2, 55.6, 55.0, 54.5, 54.3]
rt = sum(rt5) / 12
rto, east, loc, canc, dar = 1.288, 0.958, 0.875, 0.000, 0.000
print("RT mean", round(rt, 4), "INC gross", round(mw * (da - rt), 2), "DEC gross", round(mw * (rt - da), 2))
up_inc = rto + east + loc + canc
print("INC uplift rate", round(up_inc, 3), "net", round(mw * (da - rt - up_inc), 2), "DEC rate", round(up_inc + dar, 3),
      "DEC net", round(mw * (rt - da - up_inc - dar), 2))
q, s_da, k_da, s_rt, k_rt, bid = 100.0, 31.20, 44.70, 30.10, 50.90, 20.0
sp_da, sp_rt = k_da - s_da, k_rt - s_rt
up_utc = dar + rto + east
print("UTC DA spread", round(sp_da, 2), "clears", sp_da <= bid, "RT spread", round(sp_rt, 2), "gross", round(q * (sp_rt - sp_da), 2),
      "legs", round(q * (s_da - s_rt), 2), round(q * (k_rt - k_da), 2), "uplift", round(up_utc, 3), "net", round(q * (sp_rt - sp_da - up_utc), 2))
print("INC/DEC exposure", 50 * 24 * 38, 20 * 24 * 38, "UTC exposure", 100 * 24 * (20 + 3), round(100 * 24 * (sp_da - 1.5), 2))
print("ERCOT PTP", 80 * ((96 - 21) - (38 - 24.5)))
print("NYISO VLCR", 200 * 16 * 42, "weights", round((1 / 3) * 36 + (2 / 3) * 45, 2))
```

Output:

```text
RT mean 55.0917 INC gross 365.42 DEC gross -365.42
INC uplift rate 3.121 net 209.37 DEC rate 3.121 DEC net -521.47
UTC DA spread 13.5 clears True RT spread 20.8 gross 730.0 legs 110.0 620.0 uplift 2.246 net 505.4
INC/DEC exposure 45600 18240 UTC exposure 55200 28800.0
ERCOT PTP 4920.0
NYISO VLCR 134400 weights 42.0
```

### Inferences

- **Uplift is the real bid-ask spread of virtuals.** The 2026 East hurdle of \$3.12/MWh exceeds the monitor's average 2025 gross profit of \$1.01 to \$1.24/MWh in PJM. The two figures are different periods, but the gap explains why deviation netting and location choice are central to a virtual desk.
- **Why UTCs are sensitive.** They pay a lower rate than an INC plus a DEC, and only at the sink, so a spread trade carries less uplift than its two legs bought separately.
- **Ex post uplift means a virtual's cost is not known when it is bid.** Rates are computed daily after the event. A Turkish trader used to known $k$, $l$, $V$, $B$ parameters should treat that as an extra risk.
- **DEC profitability of 31.2% against INC 55.1%** suggests DA prices sat below RT on fewer hours than the reverse, or that one-off events gave DECs large wins in few hours. I did not test this.

### Gaps

- **CAISO convergence bidding** rules, fees and CRR settlement rule could not be read.
- **ISO-NE virtual NCPC formula** was not extracted. I only cite the monitor. The EMM's rate history is quoted in the sibling note wholesale-design, not re-read here.
- **PJM administrative rates** per virtual MWh were not found.
- **An open PJM feed of cleared virtuals.** `api.pjm.com` is blocked to me, and the Data Miner front end is a shell, so I could not list feeds.
- **MISO RSG first-pass arithmetic** was not worked through. I confirmed names and structure, not a full example.
- **Whether the UTC negative-value proviso reaches the first term.** The tariff sentence is ambiguous.

## How do hub-to-node basis, spark and dark spreads, heat rates and tolling value work?

### Takeaway

Hub-to-node basis is congestion plus losses, and an FTR can only hedge the congestion half, as a real ISO-NE hour shows with a \$1.90 basis that was entirely losses. A spark spread is the margin of a gas plant at a stated heat rate. Its value as an asset is an option on that margin, and commitment rules cut it hard: on a real MISO price day, a 500 MW plant was worth \$59,105 with no frictions and \$25,303 after start and minimum-run costs.

### Cited Findings

#### 15. Hub-to-node basis

**Produces.** A \$/MWh difference. A generator selling at a hub and producing at a node, or a load buying at a hub and consuming at a node, receives or pays it.

**Formula.**

$$B_{n,h}=LMP_{n,h}-LMP_{H,h}=\left(C_{n,h}-C_{H,h}\right)+\left(L_{n,h}-L_{H,h}\right)$$

$$LMP_{H,h}=\sum_{i\in H}w_i\,LMP_{i,h},\qquad\sum_iw_i=1$$

The energy component cancels. Hedged position of a load at $n$ buying forward at hub price $F$, holding an FTR from $H$ to $n$ for the full quantity:

$$\text{Cost}_h=F+B_{n,h}-\left(C^{DA}_{n,h}-C^{DA}_{H,h}\right)+\frac{P}{T}=F+\left(L^{DA}_{n,h}-L^{DA}_{H,h}\right)+\frac{P}{T}$$

- $C$, $L$: congestion and loss components, \$/MWh.
- $w_i$: bus weight in the hub, dimensionless.
- $P/T$: FTR cost per MWh.

The cost line assumes the load settles at DA at the hub and node. Any RT settlement adds the DA minus RT difference of the congestion spread as an unhedged term.

**Source.** "FTRs do not hedge the FTR owner against payment for losses" **[P]** — [M06 §6.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf). FTRs can be decomposed through a hub: "$(p_2-p_{HUB})+(p_{HUB}-p_1)=(p_2-p_1)$. This provides support for trading at market hubs" **[P]** — [Hogan 2002, p. 28](https://belfercenter.org/sites/default/files/pantheon_files/files/publication/Financial%20Transmission%20Right%20Forumulations.pdf). "FTRs will not protect Market Participants from congestion charges related to Hourly Real-Time Ex Post LMPs" **[P]** — [BPM-004 §4.3(e)](https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip). "Hubs are aggregations of nodes" **[S]** — [Norton Rose Fulbright, 2020](https://www.projectfinance.law/publications/2020/june/corporate-vppas-risks-and-sensitivities). The hub weight formula is the standard form, and I did not read a hub definition document.

**How markets differ.** ERCOT's CRR settles on the day-ahead price difference between sink and source **[P]** — [ERCOT IMM 2025 SOM, pp. 59-60](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf), so it would carry whatever is in the settlement point price, with no separate loss component to leave unhedged. ISO-NE's and PJM's rights leave losses out **[P]**. Outside ISO markets, bilateral hubs such as Mid C and Palo Verde appear in the ICE data with no published LMP split **[L]** — [EIA ICE file](https://www.eia.gov/electricity/wholesale/). How basis works there was not researched.

**Worked example, real prices.** All inputs from the public files **[L]**.

ISO-NE day-ahead, 2026-10-30, HE18:

| Location | LMP | Energy | Congestion | Loss |
|---|---:|---:|---:|---:|
| `.H.INTERNAL_HUB` | 40.35 | 39.97 | 0.01 | 0.37 |
| `UN.ALTRESCO13.8ALTR` | 38.45 | 39.97 | 0.01 | −1.53 |

Basis is $38.45-40.35=$ **−\$1.90**. Congestion part 0.00. Loss part −1.90. An FTR pays zero. On-peak (HE08 to HE23) that day: hub \$38.13, node \$37.10, mean congestion difference 0.000, mean loss difference −1.028.

MISO day-ahead, same day, HE18: INDIANA.HUB LMP 77.34, MCC 6.47, MLC 1.14. `EAI.WSTMMP.ARR` LMP 109.48, MCC 42.40, MLC −2.65. Basis **+\$32.14** = congestion +35.93 + loss −3.79. A load at that node buying at the hub at an illustrative \$60 would pay \$92.14 unhedged and \$56.21 with a hub-to-node FTR before its cost. The hedge overshoots by the loss term.

**Published data.** The MISO and ISO-NE files above. PJM `congestion_price_da` and `marginal_loss_price_da` per `pnode_id` **[P]** — [gridstatus pjm.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/pjm.py). For forward prices by location, ICE lists futures by hub and zone, and none in its electricity group has "Basis" in the name **[L]** — [ICE product list](https://www.ice.com/api/productguide/info/codes/all/csv). Nodal Exchange lists "commercially significant hubs, zones, and nodes" **[P]** — [Nodal Exchange power page](https://www.nodalexchange.com/products/power/).

**Turkish counterpart.** There is no nodal basis. All of Turkey settles at one PTF, and the single "offer zone" in VEP is "Türkiye" **[P]** — [VEP contract summary](https://www.epias.com.tr/wp-content/uploads/2022/05/Aylik-Baz-Yuk-Elektrik-Kontrat-Ozet-Bilgiler.docx). The nearest spread risks are SMF minus PTF, which is a time basis, and plant-specific KÜPST, which is a schedule-deviation basis. Transmission losses appear only through İSKK, an adjustment of quantities rather than a price component.

#### 16. Spark spread, dark spread and implied heat rate

**Produces.** A \$/MWh margin, or an implied heat rate in MMBtu/MWh. The plant owner earns it. It is also a quoted number for trading.

**Formula.**

$$SS=P-HR\times(G+B_g)-V-HR\times e_g\times A$$

$$DS=P-HR_c\times\frac{p_c}{h_c}-V_c-HR_c\times e_c\times A$$

$$IHR=\frac{P}{G},\qquad IHR^{net}=\frac{P-V}{G+B_g},\qquad\eta=\frac{3{,}412}{HR\times1000}$$

- $P$: power price, \$/MWh.
- $HR$: heat rate, MMBtu/MWh.
- $G$: gas hub price, \$/MMBtu. $B_g$: gas basis plus transport, \$/MMBtu.
- $V$: variable O&M, \$/MWh.
- $e_g$: emission factor, tCO₂/MMBtu. $A$: allowance price, \$/t. Zero where no carbon program applies.
- $p_c$: coal price, \$/short ton. $h_c$: heat content, MMBtu/short ton.
- $\eta$: efficiency, with 3,412 Btu per kWh.

**Source.** "Spark spread (\$/MWh) = power price (\$/MWh) – [natural gas price (\$/mmBtu) * heat rate (mmBtu/MWh)]", with a benchmark of 7,000 Btu/kWh and the note that "One kWh has a heat content of 3,412 Btu" **[P]** — [EIA, Today in Energy, 2013-02-08](https://www.eia.gov/todayinenergy/detail.php?id=9911). EIA's stated limitation: it leaves out "pipeline costs or fuel-related finance charges, and other variable costs" **[P]** — same. The dark spread and carbon terms are the same structure, written by me.

**How markets differ.** US spark spreads are built from two legs. ICE's electricity list shows German and UK spark spread products and no listed US one, and it lists "ERCOT Panhandle Heat Rate" contracts on NGX **[L]** — [ICE product list](https://www.ice.com/api/productguide/info/codes/all/csv). Power indexes vary by hub, and the gas leg must match the plant's delivery point, so a Western Hub spark uses a regional gas index rather than Henry Hub. Carbon cost applies in RGGI states and California but not at most PJM West plants. The state facts come from the sibling note environmental-markets and I did not re-verify them.

**Worked example, illustrative gas, real power.** ICE next-day PJM WH Real Time Peak, trade date 2026-10-27, delivery 2026-10-28: weighted average \$63.91, with \$64.89 for the prior day's trade **[L]**. Using 64.89, gas \$3.10, basis \$0.45, heat rate 7.0, VOM \$3:

1. EIA-style gross: $64.89-7\times3.10=$ \$43.19.
2. Delivered gas: $64.89-7\times3.55=$ \$40.04.
3. After VOM: **\$37.04/MWh**.
4. With an illustrative \$22/t carbon cost and 0.053 t/MMBtu: emissions 0.371 t/MWh, so **\$28.88/MWh**.
5. Implied heat rate: $64.89/3.10=$ 20.93 MMBtu/MWh gross, $(64.89-3)/3.55=$ 17.43 net. Efficiency of a 7.0 unit: $3{,}412/7{,}000=48.7\%$.

Coal, illustrative: \$52/ton at 22 MMBtu/ton is \$2.364/MMBtu. $64.89-10.5\times2.364-4.50=$ **\$35.57/MWh** dark spread. At 0.0956 t/MMBtu and \$22/t it falls to **\$13.49**, which is how carbon flips coal below gas.

**Published data.** Power: ICE via EIA's `ice_electric-2026.xlsx`, fields `Price hub, Trade date, Delivery start date, Delivery end date, High price $/MWh, Low price $/MWh, Wtd avg price $/MWh, Change, Daily volume MWh, Number of trades, Number of counterparties` **[L]** — [EIA wholesale page](https://www.eia.gov/electricity/wholesale/). Hubs in that file: Indiana Hub RT Peak, Mid C Peak, NP15 EZ Gen DA LMP Peak, Nepool MH DA LMP Peak, PJM WH Real Time Peak, Palo Verde Peak, SP15 EZ Gen DA LMP Peak **[L]**. No ERCOT hub appears there **[L]**. Heat rates by plant: EIA-923 and -860, not fetched here.

**Turkish counterpart.** Same formula in TL: $PTF-HR_{th}\times p_g-V$. With an illustrative 2.05 MWh-thermal per MWh, gas at 1,250 TL/MWh-thermal and VOM 150 TL: $3{,}200-2{,}562.5-150=$ **487.5 TL/MWh**. The difference is the gas price. My understanding, not sourced here, is that Turkish gas plants buy largely at a BOTAŞ tariff rather than off a liquid forward strip, with GRF (`ng-drp`) as the spot reference, so a Turkish spark is a statement about a tariff as much as a market. The capacity mechanism's DMB plays the role of the variable cost term (baseline, section 8; see calculation 30).

#### 17. Tolling value: block intrinsic

**Produces.** A \$ value per month for the toller, who pays a capacity fee, supplies fuel and takes power. The plant owner receives the fee and keeps availability and heat-rate risk within guarantees.

**Formula.**

$$V^{I}_m=K\sum_{b\in\{on,off\}}H_{b,m}\,\max\left(F_{b,m}-HR\,F^g_{m}-V,\ 0\right)$$

$$\Pi_m=V^{I}_m-1000\,K\,f$$

- $K$: capacity, MW.
- $H_{b,m}$: hours in block $b$ of month $m$.
- $F_{b,m}$: power forward, \$/MWh. $F^g_m$: gas forward at the plant, \$/MMBtu.
- $f$: capacity fee, \$/kW-month.

**Source.** The structure is standard practice and I found no operator document that defines it. The spread is EIA's **[P]**. Treat this as method, not a sourced fact.

**How markets differ.** Value differs by whether capacity revenue is available to the owner. PJM has RPM, while ERCOT is energy-only, so an ERCOT toll must recover fixed costs from spreads and ancillary services. Sibling note capacity-adequacy covers this.

**Worked example, illustrative.** 500 MW, December 2026, 352 peak and 392 off-peak hours. Forwards \$68 and \$42. Gas \$3.55, heat rate 7.0, VOM \$3.

1. Peak spread: $68-24.85-3=$ \$40.15.
2. Off-peak spread: $42-24.85-3=$ \$14.15.
3. Value: $500\times(352\times40.15+392\times14.15)=$ **\$9,839,800**, or \$19.68/kW-month.
4. At a \$9/kW-month fee the toller pays \$4,500,000 and keeps **\$5,339,800** of intrinsic value.

**Published data.** None. Tolling terms are private. Inputs come from forward curves.

**Turkish counterpart.** Tolling exists as private bilateral contracts, which are unpublished in price (`bi-long` and `bi-short` are volume only, baseline). The public cousin is the capacity mechanism (calculation 30), which pays a fixed-cost component by formula.

#### 18. Tolling value: commitment-constrained intrinsic, solved with a MILP

**Produces.** A \$ value for a single day that respects start cost, no-load cost and minimum run.

**Formula.**

$$\max_{p,u,v}\ \sum_{t}\left[(P_t-HR\,G-V)\,p_t-c^{nl}u_t-c^{s}v_t\right]$$

$$\text{s.t.}\quad P^{min}u_t\le p_t\le P^{max}u_t,\quad u_t-u_{t-1}\le v_t,\quad\sum_{s=t-T^{up}+1}^{t}v_s\le u_t,\quad u_t,v_t\in\{0,1\}$$

- $p_t$: output, MW.
- $u_t$: on status. $v_t$: start.
- $c^{nl}$: no-load cost, \$/h. $c^s$: start cost, \$.
- $T^{up}$: minimum up time, hours.

**Source.** No-load: "the hourly cost required to theoretically operate a synchronized unit at zero MW" **[P]** — [PJM OATT Definitions](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf). The formulation is a textbook unit commitment. Ramp limits are left out.

**How markets differ.** In ISO markets the plant could offer into the DA market with these parameters and receive make-whole payments, which adds a floor that this self-schedule value leaves out. PJM's operating reserve credits, MISO's RSG and ISO-NE's NCPC are those floors (calculation 12).

**Worked example, real prices, illustrative plant.** MISO INDIANA.HUB day-ahead LMPs for 2026-10-30 **[L]**. 500 MW, $P^{min}$ 200 MW, heat rate 7.0, gas \$5.10, VOM \$3, so marginal cost is \$38.70. No-load \$450/h, start \$18,000, minimum run 4 hours. Margins by hour are in the output below. Result from HiGHS, solved to zero gap:

| Hours | Output MW | Hourly margins \$/MWh | Contribution \$ |
|---|---:|---|---:|
| HE7 to HE8 | 500 | 15.90, 11.88 | 13,890 |
| HE9 to HE15 | 200 | −6.69 to −3.21 | −9,052 |
| HE16 to HE21 | 500 | 1.03 to 38.64 | 45,215 |
| No-load, 15 h | | | −6,750 |
| One start | | | −18,000 |
| **Total** | | | **25,303** |

Hand check: $13{,}890-9{,}052+45{,}215-6{,}750-18{,}000=25{,}303$. Compare:

- No frictions, every positive hour at 500 MW: \$59,105.
- Evening run only, one start: \$24,515.
- Optimal: stay on at minimum through midday and catch both peaks, \$25,303.

Friction removes 57% of the naive value on that day.

**Published data.** Real inputs: `20261030_da_expost_lmp.csv` **[L]**. Plant parameters are confidential. Monitors publish average offer parameters.

**Turkish counterpart.** The same problem sits inside KGÜP planning: a Turkish plant owner decides a plan against PTF, with DGP as the recourse. Block and flexible orders (baseline, section 1) carry the same commitment logic into the market, and that is why GÖP has them.

#### 19. Spread option value of a toll (Kirk approximation)

**Produces.** A \$/MWh value of the right, not the obligation, to convert gas to power over a period. It adds extrinsic value to calculation 17.

**Formula.** Kirk's approximation for $\max(F_1-F_2-K,0)$, where $F_1$ is power, $F_2=HR\times F^g$ and $K$ is variable cost:

$$C=e^{-rT}\left[F_1N(d_1)-(F_2+K)N(d_2)\right]$$

$$d_1=\frac{\ln\left(F_1/(F_2+K)\right)+\tfrac12\sigma^2T}{\sigma\sqrt T},\qquad d_2=d_1-\sigma\sqrt T$$

$$\sigma=\sqrt{\sigma_1^2-2\rho\,\sigma_1\sigma_2a+(\sigma_2a)^2},\qquad a=\frac{F_2}{F_2+K}$$

- $\sigma_1$, $\sigma_2$: annualized volatilities of power and gas.
- $\rho$: correlation.
- $T$: years to expiry. $r$: discount rate.
- $N$: standard normal distribution function.

With $K=0$ this reduces to Margrabe's exchange option.

**Source.** Kirk (1995), Margrabe (1978), recalled, not read here **[S]**. I checked the formula with a Monte Carlo run.

**How markets differ.** The method is market-neutral. Inputs differ: ERCOT's scarcity pricing fattens the tail, so log-normal models understate value there. That is my reasoning.

**Worked example, illustrative.** A shoulder-month peak block: $F_1=34$, gas 3.90, heat rate 7.0, so $F_2=27.30$, $K=3$, $\sigma_1=60\%$, $\sigma_2=50\%$, $\rho=0.60$, $T=0.5$, $r=4\%$.

1. $a=27.30/30.30=0.9010$.
2. $\sigma=\sqrt{0.36-2(0.6)(0.6)(0.5)(0.901)+(0.5\times0.901)^2}=0.4885$.
3. $d_1=0.5063$, $d_2=0.1609$.
4. $C=$ **\$6.37/MWh**. Monte Carlo with one million draws gives \$6.36.
5. Intrinsic is $34-27.30-3=$ \$3.70, so extrinsic is about \$2.67 undiscounted.
6. For 500 MW and 352 hours: \$1,121,056, or **\$2.24/kW-month**.

A peak block deep in the money, as in calculation 17, has almost no extrinsic value. The option matters in months near the money.

**Published data.** Implied volatilities are not public in full. ICE and Nodal settlement data are commercial products.

**Turkish counterpart.** No listed electricity option in the VİOP document I read, so there is no market-implied volatility for PTF. See also the put-spread reading of capacity payments in calculation 30.

#### Code for question 3

```python
# q3: basis, spreads, tolling. Real inputs marked; everything else illustrative.
import math
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.stats import norm
print("ISO-NE real HE18", round(38.45 - 40.35, 2), round(.01 - .01, 2), round(-1.53 - .37, 2))
print("MISO real HE18", round(109.48 - 77.34, 2), round(42.40 - 6.47, 2), round(-2.65 - 1.14, 2))
print("LSE at node, hub forward 60: unhedged", round(60 + 32.14, 2), "with hub-node FTR before FTR cost", round(60 + 32.14 - 35.93, 2))
P, G, B, HR, V = 64.89, 3.10, .45, 7.0, 3.0
print("spark EIA", round(P - HR * G, 2), "delivered", round(P - HR * (G + B), 2), "net VOM", round(P - HR * (G + B) - V, 2),
      "IHR", round(P / G, 2), "IHR net", round((P - V) / (G + B), 2), "eff", round(3412 / 7000, 4))
print("CO2", round(HR * .053, 3), "clean spark", round(P - HR * (G + B) - V - HR * .053 * 22, 2))
c = 52 / 22
print("coal", round(c, 3), "dark", round(P - 10.5 * c - 4.5, 2), "clean dark", round(P - 10.5 * c - 4.5 - 10.5 * .0956 * 22, 2))
gas, hp, ho = 3.55, 352, 392
sp, so = 68 - 7 * gas - 3, 42 - 7 * gas - 3
iv = 500 * (hp * sp + ho * so)
print("block spreads", round(sp, 2), round(so, 2), "intrinsic $", round(iv, 0), "$/kW-mo", round(iv / 500 / 1000, 2), "net of $9 fee", round(iv - 9 * 500000, 0))
price = np.array([31.96, 31.24, 30.3, 30.41, 32.39, 38.27, 54.6, 50.58, 32.01, 28.81, 30.56, 31.0, 32.92, 34.85, 35.49,
                  39.73, 48.86, 77.34, 64.24, 51.49, 40.97, 37.08, 35.29, 35.83])   # real MISO INDIANA.HUB DA, 30 Oct 2026
T, gm, vom, heat, pmin, pmax, nl, st, mu = 24, 5.10, 3.0, 7.0, 200.0, 500.0, 450.0, 18000.0, 4
marg = price - heat * gm - vom
print("margins", np.round(marg, 2).tolist())
N = 3 * T
c_ = np.concatenate([-marg, np.full(T, nl), np.full(T, st)])
A, lo, up = [], [], []
for t in range(T):
    a = np.zeros(N); a[t] = 1; a[T + t] = -pmax; A.append(a); lo.append(-np.inf); up.append(0)
    a = np.zeros(N); a[t] = 1; a[T + t] = -pmin; A.append(a); lo.append(0); up.append(np.inf)
    a = np.zeros(N); a[T + t] = 1; a[2 * T + t] = -1
    if t: a[T + t - 1] = -1
    A.append(a); lo.append(-np.inf); up.append(0)
    a = np.zeros(N); a[T + t] = -1
    for s in range(max(0, t - mu + 1), t + 1): a[2 * T + s] = 1
    A.append(a); lo.append(-np.inf); up.append(0)
res = milp(c_, constraints=LinearConstraint(np.array(A), lo, up), integrality=np.array([0] * T + [1] * (2 * T)),
           bounds=Bounds(np.zeros(N), np.array([pmax] * T + [1] * (2 * T))), options={"mip_rel_gap": 0})
print("MILP value", round(-res.fun, 2), "MW", [int(round(x)) for x in res.x[:T]], "starts HE", [t + 1 for t in range(T) if res.x[2 * T + t] > .5])
print("no-friction", round(float(pmax * np.maximum(marg, 0).sum()), 2), "evening only", round(500 * marg[15:21].sum() - 6 * nl - st, 2))
print("hand check", round(500 * (marg[6] + marg[7]) + 200 * marg[8:15].sum() + 500 * marg[15:21].sum() - 15 * nl - st, 2))


def kirk(F1, F2, K, s1, s2, rho, Tm, r):
    a = F2 / (F2 + K)
    s = math.sqrt(s1 ** 2 - 2 * rho * s1 * s2 * a + (s2 * a) ** 2)
    d1 = (math.log(F1 / (F2 + K)) + .5 * s * s * Tm) / (s * math.sqrt(Tm))
    d2 = d1 - s * math.sqrt(Tm)
    return math.exp(-r * Tm) * (F1 * norm.cdf(d1) - (F2 + K) * norm.cdf(d2)), s, a, d1, d2


Fp, Fg, h, K, s1, s2, rho, Tm, r = 34.0, 3.90, 7.0, 3.0, .60, .50, .60, .5, .04
val, s, a, d1, d2 = kirk(Fp, h * Fg, K, s1, s2, rho, Tm, r)
print("Kirk a", round(a, 4), "sigma", round(s, 4), "d1", round(d1, 4), "d2", round(d2, 4), "value", round(val, 4), "intrinsic", round(Fp - h * Fg - K, 2))
np.random.seed(7)
z1 = np.random.standard_normal(1000000)
z2 = rho * z1 + math.sqrt(1 - rho ** 2) * np.random.standard_normal(1000000)
Pt = Fp * np.exp(-.5 * s1 ** 2 * Tm + s1 * math.sqrt(Tm) * z1)
Gt = Fg * np.exp(-.5 * s2 ** 2 * Tm + s2 * math.sqrt(Tm) * z2)
print("MC", round(float(math.exp(-r * Tm) * np.maximum(Pt - h * Gt - K, 0).mean()), 4),
      "toll month 500 MW 352 h $", round(val * 500 * 352, 0), "$/kW-mo", round(val * 352 / 1000, 2))
```

Output:

```text
ISO-NE real HE18 -1.9 0.0 -1.9
MISO real HE18 32.14 35.93 -3.79
LSE at node, hub forward 60: unhedged 92.14 with hub-node FTR before FTR cost 56.21
spark EIA 43.19 delivered 40.04 net VOM 37.04 IHR 20.93 IHR net 17.43 eff 0.4874
CO2 0.371 clean spark 28.88
coal 2.364 dark 35.57 clean dark 13.49
block spreads 40.15 14.15 intrinsic $ 9839800.0 $/kW-mo 19.68 net of $9 fee 5339800.0
margins [-6.74, -7.46, -8.4, -8.29, -6.31, -0.43, 15.9, 11.88, -6.69, -9.89, -8.14, -7.7, -5.78, -3.85, -3.21, 1.03, 10.16, 38.64, 25.54, 12.79, 2.27, -1.62, -3.41, -2.87]
MILP value 25303.0 MW [0, 0, 0, 0, 0, 0, 500, 500, 200, 200, 200, 200, 200, 200, 200, 500, 500, 500, 500, 500, 500, 0, 0, 0] starts HE [7]
no-friction 59105.0 evening only 24515.0
hand check 25303.0
Kirk a 0.901 sigma 0.4885 d1 0.5063 d2 0.1609 value 6.3696 intrinsic 3.7
MC 6.3592 toll month 500 MW 352 h $ 1121056.0 $/kW-mo 2.24
```

### Inferences

- **"Hedged with an FTR" is a statement about congestion only.** On days with low congestion and long lines, as in the ISO-NE hour, basis is all losses. A US desk needs a separate view on marginal loss spreads.
- **Market spark spreads overstate plant value.** The MISO example shows more than half of naive value going to friction. That size is specific to my inputs, but the direction is general.
- **The extrinsic share of a toll is concentrated in near-the-money periods.** So a toll's value is most sensitive in shoulder months, and winter or summer strips drive intrinsic.
- **For Tideseed, the transferable piece is the MILP.** Replace LMP with PTF and add imbalance costs from eptr2's calculators, and the same model values a Turkish plant.

### Gaps

- **Hub definitions.** I did not read a document listing Western Hub's buses or weights.
- **Real gas forwards** were not fetched, so gas inputs are illustrative. Sibling note natural-gas has spot figures.
- **Kirk, Margrabe, Black** original papers were not opened.
- **Ramp limits, outages, heat-rate curves and fuel constraints** are left out of the MILP.
- **Plant-level emission rates** and current RGGI prices were not checked. Both carbon inputs are illustrative.
- **Turkish gas tariff and GRF levels** were not checked. The TL spark uses invented inputs.

## How are forward power products defined and settled: on-peak and off-peak blocks, ICE and NYMEX monthly futures, and options?

### Takeaway

A US power future is a cash-settled claim on the average of published hourly LMPs at a named hub over a named block of hours, so a contract "size" of 1 MW means 1 MW times however many block hours that month has. The contract is defined by four choices: hub, DA or RT, block, and term. On ICE the monthly option is American and exercises into the future two business days before delivery, while the average-price option settles on the month's daily LMPs, and those are different risks.

### Cited Findings

#### 20. Block definitions and hours

**Produces.** The hour count that turns a price into dollars. Nobody pays it as such, and it is the first thing to get right.

**Formula.**

$$H^{on}_m=16\times N^{wd}_m,\qquad H^{off}_m=H^{tot}_m-H^{on}_m,\qquad H^{tot}_m=24\times D_m+\Delta^{DST}_m$$

$$F^{ATC}_m=\frac{F^{on}_mH^{on}_m+F^{off}_mH^{off}_m}{H^{tot}_m}$$

- $N^{wd}_m$: weekdays in month $m$ that are not NERC holidays.
- $D_m$: calendar days.
- $\Delta^{DST}_m$: +1 in the fall-back month, −1 in the spring-forward month, 0 otherwise.
- $F$: \$/MWh. ATC means around the clock.

NERC holidays: New Year's, Memorial Day, Fourth of July, Labor Day, Thanksgiving, Christmas, moved to Monday if on a Sunday.

**Source.** PJM peak: "Average of LMPs for all hours ending 0800-2300 EPT", on "Each Monday through Friday, excluding NERC holidays" **[P]** — [ICE PMI specification](https://www.ice.com/products/6590369). Off-peak: weekdays HE0100 to 0700 and HE2400, weekends and NERC holidays HE0100 to 2400 **[P]** — [ICE OPJ](https://www.ice.com/products/6590424). Holiday list and Sunday rule **[P]** — [MISO BPM-004 §4.10.8.1(c)](https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip). ICE and PJM FTR on-peak use the same window **[P]** — [M06 §6.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf).

**How markets differ.** The block moves with the clock of the hub:

| Hub | Peak window | Source |
|---|---|---|
| PJM Western Hub | HE08 to HE23 EPT | **[P]** ICE PMI |
| ERCOT North 345kV | HE07 to HE22 CPT, on SPPs | **[P]** [ICE ERN](https://www.ice.com/products/6590337) |
| MISO FTR peak | HE07 to HE22 EST, no daylight saving | **[P]** BPM-004 |
| ISO-NE FTR on-peak | HE08 to HE23 | **[P]** MR1 III.7.3.4 |

ICE also lists finer shapes: 2x16 (PW2), 7x8 (PW8), HE1000 to 1700 7x (PJJ) and HE1800 to 2200 7x (PJW) at Western Hub, and "TB4" and HE-window products on ERCOT Houston **[L]** — [ICE product list](https://www.ice.com/api/productguide/info/codes/all/csv). Nodal Exchange has hourly contracts "across 7 locations for PJM and ERCOT hubs" **[P]** — [Nodal Exchange power page](https://www.nodalexchange.com/products/power/).

**Worked example, computed from the calendar.**

| Month | Peak days | Other days | Peak hours | Off-peak hours | Total |
|---|---:|---:|---:|---:|---:|
| Nov 2026 | 20 | 10 | 320 | 401 | 721 |
| Dec 2026 | 22 | 9 | 352 | 392 | 744 |
| Jan 2027 | 20 | 11 | 320 | 424 | 744 |
| Mar 2027 | 23 | 8 | 368 | 375 | 743 |
| Jul 2027 | 21 | 10 | 336 | 408 | 744 |

Steps for December 2026: 23 weekdays less Christmas (Friday) is 22, and $22\times16=352$. The 2026/27 planning year gives 4,096 on-peak, 1,744 weekend on-peak and 2,920 daily off-peak hours, summing to 8,760.

Block average, illustrative: peak \$68, off-peak \$42. $F^{ATC}=(68\times352+42\times392)/744=$ **\$54.30/MWh**.

**Published data.** ICE `Peak Futures (1 MW)`, screen name `PJM WH RT` **[P]**. Hourly inputs: PJM Data Miner 2 **[P]**.

**Turkish counterpart.** Turkey lists only base load: VEP and VİOP have no peak product. The DST handling matches: VEP counts 23 or 25 hours on clock-change days **[P]** — [VEP contract summary](https://www.epias.com.tr/wp-content/uploads/2022/05/Aylik-Baz-Yuk-Elektrik-Kontrat-Ozet-Bilgiler.docx). Peak risk is left to bilateral contracts, whose prices are unpublished.

#### 21. Monthly futures: size, settlement and profit

**Produces.** Daily variation margin in \$ between clearing members, and a final cash settlement. Delivery is never physical on these contracts.

**Formula.**

$$FSP^{on}_m=\frac{1}{N^{wd}_m}\sum_{d}\frac{1}{16}\sum_{h=8}^{23}LMP_{d,h},\qquad FSP^{off}_m=\frac{1}{D_m}\sum_{d}\frac{1}{n_d}\sum_{h\in\text{off}(d)}LMP_{d,h}$$

$$\Pi=\sum_{\text{lots}}H^{b}_m\times c\times(FSP_m-F_0)$$

- $FSP$: final settlement price, \$/MWh.
- $F_0$: trade price, \$/MWh.
- $c$: contract size in MW, 1 on ICE PMI.
- $n_d$: 8 on a weekday, 24 on a weekend or holiday.

For peak, the two levels of averaging equal one simple hourly average, because each day has 16 hours. For off-peak they do not.

**Source.** "A monthly cash settled Exchange Futures Contract based upon the mathematical average of daily prices calculated by averaging the peak hourly electricity prices published by PJM". Contract Size "1 MW". Listing cycle "Up to 110 consecutive monthly Contract Periods". Last Trading Day "The last Business Day of the Contract Period". Final Settlement "Average of Reference Price A Prices". Final payment "The second Clearing Organization business day following the Last Trading Day". MIC `IFED`, clearing venue `ICEU`, rules in Chapter 18 **[P]** — [ICE PMI, fetched 2026-11-01](https://www.ice.com/products/6590369). The off-peak averaging formula is my reading of the OPJ specification **[P for the text]** — [ICE OPJ](https://www.ice.com/products/6590424). I have not seen a settlement worked example from ICE, so the equal-weight reading is an inference.

**How markets differ.**

| Contract | Index | Size | Settles | Source |
|---|---|---|---|---|
| ICE PMI, PJM WH RT Peak | RT LMP | 1 MW × peak hours | Cash at month-end average | **[P]** ICE |
| ICE PJC, PJM WH DA Peak | DA LMP | 1 MW, up to 50 months | Cash | **[P]** [ICE PJC](https://www.ice.com/products/6590366) |
| ICE OPJ, RT Off-Peak | RT LMP, day-averaged | 1 MW, up to 86 months | Cash | **[P]** ICE |
| ICE PMJ, RT Peak 50 MW | RT LMP | 50 MW | Cash | **[L]** product list |
| ICE PDQ, Daily Look Back | Peak hours of one day | 800 MWh | Cash | **[P]** [ICE PDQ PDF](https://www.ice.com/api/productguide/spec/6590473/pdf) |
| ICE ERN, ERCOT North RT Peak | SPP, HE07 to HE22 CPT | 1 MW | Cash, sixth clearing business day | **[P]** ICE |
| ICE ADR, AEP Dayton DA Energy + Congestion | $E^{DA}_{\text{Western Hub}}+C^{DA}_{\text{AEP Dayton}}$, so no loss component | 1 MW | Cash, last trade before the contract period | **[P]** [ICE ADR](https://www.ice.com/products/81935217). 12 such contracts are listed **[L]** |
| CME L1, PJM Western Hub Peak Calendar-Month RT LMP | RT LMP | 5 MW = 80 MWh per peak day. Clears in multiples of peak days. Before delivery each position converts into a strip of daily futures | Cash | **[S]** [CME contract page, search summary](https://cmegroup.com/markets/energy/electricity/pjm-western-hub-peak-calendar-month-real-time-lmp.contractSpecs.html). CME pages returned 403 to me |
| Nodal Exchange | Hub, zone, node; monthly, daily, hourly | Not read | Cash via Nodal Clear | **[P]** [Nodal Exchange](https://www.nodalexchange.com/products/power/) |

**Worked example, illustrative.** Long 10 lots of PMI December 2026 at \$66.25. Final settlement \$71.40.

1. One lot is $1\times352=$ 352 MWh, worth $352\times68=$ \$23,936 at \$68.
2. Profit: $10\times352\times(71.40-66.25)=$ **\$18,128**.

Off-peak averaging, illustrative: weekday off-peak average \$30 on 22 days, weekend and holiday average \$36 on 9 days. Equal-day average: $(22\times30+9\times36)/31=$ \$31.74. Hour-weighted: $(22\times8\times30+9\times24\times36)/392=$ \$33.31. Over one 392 MWh lot, the gap is **\$613.16**. A physical off-peak position is hour-weighted, so an OPJ hedge has this basis if my reading is right.

CME style, illustrative: 22 lots of 80 MWh is 1,760 MWh for December.

**Published data.** Real day-ahead bilateral prints: EIA's ICE file. PJM WH Real Time Peak, delivery 2026-10-28: high \$65.00, low \$63.00, weighted average \$63.91, 37,600 MWh, 46 trades, 21 counterparties **[L]** — [EIA wholesale page](https://www.eia.gov/electricity/wholesale/). 37,600 MWh is 47 blocks of 800 MWh. Open interest and settlement curves are commercial data at ICE and Nodal, and I did not test a free route.

**Turkish counterpart.** VİOP monthly: same cash settlement to a spot average, but on base load and on KPTF (calculation 26). VEP: physical (calculation 27). Daily index: VEP GGF (`vep-ggf`) is a volume-weighted price with fallback rules, used for margin **[P]** — [VEP contract summary](https://www.epias.com.tr/wp-content/uploads/2022/05/Aylik-Baz-Yuk-Elektrik-Kontrat-Ozet-Bilgiler.docx). ICE's daily settlement method for power was not read.

#### 22. Options: monthly, average-price and daily

**Produces.** A premium in \$ paid by the buyer. The payoff depends on the type.

**Formula.** Black-76 for a European call and put on a future:

$$c=e^{-rT}\left[FN(d_1)-KN(d_2)\right],\qquad p=c-e^{-rT}(F-K)$$

$$d_1=\frac{\ln(F/K)+\tfrac12\sigma^2T}{\sigma\sqrt T},\qquad d_2=d_1-\sigma\sqrt T$$

Average-price option, payoff and moment matching (Turnbull-Wakeman style, with flat $F$):

$$\text{Payoff}=\max\left(\frac1n\sum_{i=1}^{n}S_{t_i}-K,\ 0\right),\qquad E[A^2]=\frac{F^2}{n^2}\sum_{i}\sum_{j}e^{\sigma_d^2\min(t_i,t_j)},\qquad\sigma_A^2=\frac{1}{t_n}\ln\frac{E[A^2]}{F^2}$$

- $F$: future, \$/MWh. $K$: strike. $T$: years to expiry.
- $\sigma$: option's implied volatility. $\sigma_d$: volatility of the daily fixing.
- $n$: pricing days in the month. $t_i$: time to each fixing.
- Premium in \$ is price × block hours × MW.

**Source.** PMI option: "A monthly Option on the corresponding Contract Period of the PJM Western Hub Real-Time Peak Mini Fixed Price Future". Settlement "Exercise into Underlying Futures Contract". Option Style "American". Last Trading Day "At 2:30pm EPT on the second Business Day prior to the first calendar day of the Contract Period". Strikes: a minimum of ten in \$1.00 increments, and user-defined strikes in \$0.05 increments **[P]** — [ICE option PMI](https://www.ice.com/products/6590526). Average price option: "A monthly Option that settles against the average Real-Time Peak LMPs for the contract period", Option Style "European", "Automatic Only" **[P]** — [ICE PJG](https://www.ice.com/products/65898926). ICE also lists daily, daily look-back and weekly average price structures and calendar-year options at Western Hub **[L]** — [ICE product list](https://www.ice.com/api/productguide/info/codes/all/csv). Black-76 and Turnbull-Wakeman are recalled, and code-checked by Monte Carlo for the average-price case **[S]**.

**How markets differ.** CME: options on L1, Chapter 1177, "A call option represents an option to assume one long position per peak day in the underlying futures" **[S]** — [NYMEX rulebook, search summary](https://www.cmegroup.com/rulebook/NYMEX/11/1177.pdf). CME also lists average price options (Chapter 1392) **[S]**. Nodal Exchange: monthly options at eight locations, and calendar-year options on PJM Western Hub, AEP-Dayton and NYISO West **[P]** — [Nodal Exchange](https://www.nodalexchange.com/products/power/).

**Worked example, illustrative.** $F=68$, $K=75$, $\sigma=45\%$, $T=0.5$, $r=4\%$.

1. $d_1=\frac{\ln(68/75)+0.050625}{0.3182}=-0.1488$, $d_2=-0.4670$.
2. Call: **\$5.84/MWh**. One December lot of 352 MWh: **\$2,056.17**.
3. Put by parity: \$12.70/MWh.

The American feature adds little on a future with low rates, so Black-76 is a fair first number for PMI. That is my judgment.

Average-price option, same $F$ and $K$, 22 fixings over 30 days starting at 0.5 years, daily volatility 60%: moment-matched volatility 57.1% over 0.58 years. Value **\$8.92/MWh**, against \$8.85 by Monte Carlo with 200,000 paths. The APO pays on the realized average, so it carries the delivery-month volatility that the PMI option, expiring before the month, never sees.

**Published data.** ICE settlement and volatility reports are commercial. I did not find a public source for implied volatilities.

**Turkish counterpart.** The VİOP document I read lists futures and no electricity options, and VEP is futures only **[P]** — [Borsa İstanbul, May 2018](https://www.borsaistanbul.com/files/VIOP_Enerji_Emtia_Sozlesmeleri.pdf). I could not confirm whether anything newer exists. The closest embedded options are the capacity put spread (calculation 30) and YEKDEM (calculation 31).

#### What changed in 2025 and 2026 for forwards

- ICE lists solar-shaped and evening shapes at PJM and ERCOT hubs, such as `PJM Western Hub Real-Time Peak HE 1000-1700 Fixed Price Future, 7X` and `ERCOT Houston 345KV Real-Time TB4 Fixed Price Future, 7X` **[L]**. Product IDs in the 82 to 83 million range suggest recent listings, but the list carries no dates, so I cannot date them.
- ICE list also holds ERCOT ancillary futures, such as `ERCOT Contingency Reserve Service Future` **[L]**.
- Exchange texts fetched 2026-11-01 are current as of that date **[L]**.

#### Code for question 4

```python
# q4: peak-hour counts, block prices, settlement, options. Illustrative prices.
import datetime as dt, math
import numpy as np
from scipy.stats import norm


def nerc(y):
    obs = lambda d: d + dt.timedelta(1) if d.weekday() == 6 else d
    H = {obs(dt.date(y, 1, 1)), obs(dt.date(y, 7, 4)), obs(dt.date(y, 12, 25))}
    d = dt.date(y, 5, 31)
    while d.weekday() != 0: d -= dt.timedelta(1)
    H.add(d)
    d = dt.date(y, 9, 1)
    while d.weekday() != 0: d += dt.timedelta(1)
    H.add(d)
    d, c = dt.date(y, 11, 1), 0
    while True:
        c += d.weekday() == 3
        if c == 4: break
        d += dt.timedelta(1)
    H.add(d)
    return H


def month(y, m):
    d, pk, np_ = dt.date(y, m, 1), 0, 0
    while d.month == m:
        if d.weekday() < 5 and d not in nerc(y): pk += 1
        else: np_ += 1
        d += dt.timedelta(1)
    t = (pk + np_) * 24 + ((y, m) == (2026, 11)) - ((y, m) == (2027, 3))
    return pk, np_, pk * 16, t - pk * 16, t


for ym in [(2026, 11), (2026, 12), (2027, 1), (2027, 3), (2027, 7)]:
    print(ym, month(*ym))
pk, np_, hp, ho, ht = month(2026, 12)
print("ATC", round((68 * hp + 42 * ho) / ht, 3), "lot MWh", hp, "value", 68 * hp, "10 lots P&L", round(10 * hp * (71.40 - 66.25), 2))
dw, hw = (pk * 30 + np_ * 36) / (pk + np_), (pk * 8 * 30 + np_ * 24 * 36) / (pk * 8 + np_ * 24)
print("off-peak day-weight", round(dw, 4), "hour-weight", round(hw, 4), "gap on one lot", round((hw - dw) * ho, 2))
print("CME-style", 5 * 16, "MWh per peak day;", pk, "lots", pk * 80, "MWh")


def b76(F, K, T, s, r):
    d1 = (math.log(F / K) + .5 * s * s * T) / (s * math.sqrt(T))
    d2 = d1 - s * math.sqrt(T)
    return math.exp(-r * T) * (F * norm.cdf(d1) - K * norm.cdf(d2)), d1, d2


F, K, s, r, T = 68.0, 75.0, .45, .04, .5
c, d1, d2 = b76(F, K, T, s, r)
print("Black-76", round(c, 4), round(d1, 4), round(d2, 4), "one lot", round(c * hp, 2), "put by parity", round(c - math.exp(-r * T) * (F - K), 4))
times = np.linspace(.5, .5 + 30 / 365, pk)
sd = .60
EA2 = sum(F * F * math.exp(sd * sd * min(a, b)) for a in times for b in times) / pk ** 2
Tn = times[-1]
sa = math.sqrt(math.log(EA2 / F ** 2) / Tn)
print("APO vol", round(sa, 4), "APO", round(b76(F, K, Tn, sa, r)[0], 4))
np.random.seed(7)
dts = np.diff(np.concatenate([[0], times]))
p = F * np.exp(np.cumsum(-.5 * sd * sd * dts + sd * np.sqrt(dts) * np.random.standard_normal((200000, pk)), axis=1))
print("APO MC", round(float(math.exp(-r * Tn) * np.maximum(p.mean(axis=1) - K, 0).mean()), 4))
d, on, wk = dt.date(2026, 6, 1), 0, 0
H = nerc(2026) | nerc(2027)
while d <= dt.date(2027, 5, 31):
    if d.weekday() < 5 and d not in H: on += 16
    else: wk += 16
    d += dt.timedelta(1)
print("2026/27 hours on-peak", on, "weekend on-peak", wk, "daily off-peak", 365 * 8, "total", on + wk + 365 * 8)
```

Output:

```text
(2026, 11) (20, 10, 320, 401, 721)
(2026, 12) (22, 9, 352, 392, 744)
(2027, 1) (20, 11, 320, 424, 744)
(2027, 3) (23, 8, 368, 375, 743)
(2027, 7) (21, 10, 336, 408, 744)
ATC 54.301 lot MWh 352 value 23936 10 lots P&L 18128.0
off-peak day-weight 31.7419 hour-weight 33.3061 gap on one lot 613.16
CME-style 80 MWh per peak day; 22 lots 1760 MWh
Black-76 5.8414 -0.1488 -0.467 one lot 2056.17 put by parity 12.7028
APO vol 0.5708 APO 8.9203
APO MC 8.8518
2026/27 hours on-peak 4096 weekend on-peak 1744 daily off-peak 2920 total 8760
```

### Inferences

- **A "1 MW" contract is not comparable across months.** A lot moves from 320 to 368 MWh, so desks should hedge in MWh.
- **Pick the index first.** A DA-settled hedge against an RT-settled physical position leaves DA–RT risk, the same spread virtuals trade.
- **The Energy + Congestion contracts are the listed cousin of an FTR.** Long ADR and short a Western Hub DA future isolates the congestion spread plus any energy mismatch, with no auction and no funding risk. That comparison is my own and has not been priced.
- **The off-peak averaging quirk is worth testing against actual ICE settlements** before anyone relies on it.

### Gaps

- **CME rulebook text** returned 403. L1, JD/JDL and chapter numbers are from a search summary, and I could not confirm current liquidity.
- **ICE daily settlement methodology, margin rates and Chapter 18 text** were not read. The specification pages cite Chapter 18 and Resolution 1.
- **Liquidity by contract.** No open interest figures.
- **Nodal Exchange specifications.** The page says "All Nodal Exchange Contract Specifications & Resources", and I did not retrieve the sheet.

## How do physical and virtual PPAs settle, including hub, node and shape risk?

### Takeaway

A PPA is the same fixed price with risk sitting in different places: a busbar PPA leaves all location and shape risk with the buyer, a hub-settled virtual PPA moves basis to the seller, and a fixed-shape deal moves volume risk to the seller as well. In the six-hour example below, the same \$28 contract gives the developer \$28.00, \$15.70 or \$2.85 per MWh, depending only on these terms.

### Cited Findings

#### 23. Physical PPA settlement

**Produces.** A monthly invoice in \$. The offtaker pays the seller for delivered MWh.

**Formula.**

$$R^{busbar}_{dev}=\sum_tq_tK,\qquad\Pi^{busbar}_{off}=\sum_tq_t(P^{n}_t-K)$$

$$R^{hub}_{dev}=\sum_tq_tK+\sum_tq_t(P^{n}_t-P^{H}_t),\qquad\Pi^{hub}_{off}=\sum_tq_t(P^{H}_t-K)$$

- $q_t$: generated MWh in hour $t$.
- $K$: contract price, \$/MWh.
- $P^n_t$: LMP at the project node. $P^H_t$: LMP at the hub.

**Source.** "Physical Busbar ... Delivered at local busbar and settles there" and "Usually w/ Utilities" **[S]** — [J. Andrepont, ENGIE, University of Houston slides, 2022](https://uh.edu/energy/_docs/andrepont-jordan-renewables-presentation-r1.pdf). The hub line assumes delivery at the hub, with the seller paying the node-to-hub transfer, and is my formulation.

**How markets differ.** In an ISO market a physical PPA is settled against the ISO's LMP. PJM records bilateral deals as Internal Bilateral Transactions in InSchedule, which are excluded from balancing deviation calculations since 2018-11-01 **[P]** — [M28 §5.3.2.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf). Outside ISO markets, a physical PPA relies on utility tariffs, which this note does not cover.

**Worked example, illustrative.** Six sample hours for a solar plant. $K=$ \$28.

| Hour | $q$ MWh | Hub \$/MWh | Node \$/MWh |
|---:|---:|---:|---:|
| 1 | 20 | 32 | 30 |
| 2 | 70 | 22 | 14 |
| 3 | 90 | 14 | −6 |
| 4 | 70 | 20 | 8 |
| 5 | 20 | 48 | 44 |
| 6 | 0 | 70 | 70 |

Total 270 MWh. Hub-weighted revenue \$5,800. Node-weighted revenue \$2,480.

1. Busbar: developer gets $270\times28=$ **\$7,560**. Offtaker's value at node is $2{,}480-7{,}560=$ **−\$5,080**.
2. Hub-delivered: developer gets $7{,}560+(2{,}480-5{,}800)=$ **\$4,240**. Offtaker: $5{,}800-7{,}560=$ −\$1,760.

**Published data.** Contract prices are private. Aggregate PPA prices: Berkeley Lab's Utility-Scale Solar, 2026 Edition covers PPA pricing and "Wholesale Market Value and Net Value", and plant-level hourly value data is on OEDI **[P, title and table of contents only]** — [LBNL](https://emp.lbl.gov/utility-scale-solar).

**Turkish counterpart.** A bilateral contract (İkili Anlaşma) enters the imbalance equation as $(\sum SAM-\sum SSM)$-style scheduled quantities (baseline, eq. 18, with UEİAM for bilaterals). Volume is on EPTR by `bi-long` and `bi-short` with no price. There is no node, so hub-delivered and busbar are the same thing.

#### 24. Virtual PPA (contract for differences)

**Produces.** A monthly cash settlement between developer and buyer, plus RECs to the buyer. No power flows to the buyer.

**Formula.** As-generated, hub-settled:

$$CFD=\sum_tq_t(P^{H}_t-K)$$

Positive means the developer pays the buyer. Developer's revenue:

$$R_{dev}=\sum_tq_tP^n_t-CFD=\sum_tq_tK+\sum_tq_t(P^n_t-P^H_t)$$

Buyer's result: $+CFD$ plus REC value, on top of its own retail bill. With a floor $\underline P$ on the floating price, replace $P^H_t$ by $\max(P^H_t,\underline P)$.

**Source.** "a purely financial contract that exchanges a fixed-price cash flow for a variable cash flow and often renewable energy credits", "typically settles monthly", and "not affected by the buyer's actual electricity usage or the geographic location of its actual offtake" **[S]** — [Norton Rose Fulbright, 2020](https://www.projectfinance.law/publications/2020/june/corporate-vppas-risks-and-sensitivities). "Hub settlement requires the project to purchase the same volume of energy at the hub as it sells at the node in order to manage settlements. If hub prices are greater than the node price, then the project suffers losses" **[S]** — same. Floors: "For solar projects, the price floor is typically set at \$0", and for wind with tax equity a negative amount equal to the value of the PTC **[S]** — same. Settlement arithmetic: "ISO Revenue = Nodal price * MW Gen'd", "Swap Settlement = (contract price – hub price) * MW" **[S]** — [ENGIE slides](https://uh.edu/energy/_docs/andrepont-jordan-renewables-presentation-r1.pdf). The slide's line "Total Revenue = ISO revenue – swap settlement" has the wrong sign with that definition, and its later slide uses a plus, so I use plus. Curtailment: in August 2019 "the ERCOT North hub saw prices spike up to \$9,000 per megawatt hour of electricity, while node prices were only \$1,000" **[S]** — Norton Rose.

**How markets differ.** The risk mix follows the market's prices:

| Market feature | Effect on a hub-settled VPPA |
|---|---|
| Clustered wind, as in the northwest Texas example | Node falls below hub in windy hours **[S]** — Norton Rose |
| PJM, MISO, ISO-NE | An FTR can cover only the congestion part of the basis, at fixed MW (calculation 15) |
| Any market with RT settlement | RT index is more volatile. "Corporate buyers generally perceive day-ahead prices to be higher and prefer their predictability", and developers want RT to match their physical sale **[S]** — Norton Rose |

**Worked example, illustrative, same six hours.**

1. Settlement: $CFD=5{,}800-270\times28=$ **−\$1,760**, so the buyer pays the developer \$1,760.
2. Developer: $2{,}480+1{,}760=$ **\$4,240**, or \$15.70/MWh.
3. Check: $28+(9.1852-21.4815)=15.7037$. Basis cost is \$12.30/MWh.
4. Node-settled alternative: developer **\$7,560**, buyer −\$5,080. All basis moves to the buyer.
5. Floor, with hub −\$10 in hour 3: no floor $CFD=$ −\$3,920, buyer pays that. With a \$0 floor, $CFD=$ −\$3,020, and the developer loses \$900.

**Published data.** None for contracts. Basis: nodal and hub prices as in calculation 15.

**Turkish counterpart.** YEKDEM is a state CfD, with the same payoff shape (calculation 31). The private equivalent, a financial CfD on PTF, is not a listed product. There is no hub-to-node term.

#### 25. Shape and volume risk

**Produces.** Measures: capture price, capture rate, and the developer's result under a fixed-shape hedge.

**Formula.**

$$\bar P^{cap}=\frac{\sum_tq_tP_t}{\sum_tq_t},\qquad CR=\frac{\bar P^{cap}}{\frac{1}{T}\sum_tP_t},\qquad\text{Shape}=\bar P^{cap}-\bar P^{ATC}$$

Fixed-shape swap with scheduled $\hat q_t$:

$$CFD^{fs}=\sum_t\hat q_t(P^H_t-K),\qquad R_{dev}=\sum_tq_tP^n_t-CFD^{fs}$$

$$\text{Basis impact}=\sum_t\hat q_t(P^H_t-P^n_t)$$

**Source.** "Structured Offtake: Based on a fixed shape that comes from the resource assessment and some probabilistic model for expected generation". "Proxy Revenue Swap: Settles based on the expected generation for a given wind speed or irradiance". "Swap Settlement = (contract price – hub price) * Fixed Shape MW" and "Basis Impact = (hub price – nodal price) * Fixed shape MW" **[S]** — [ENGIE slides](https://uh.edu/energy/_docs/andrepont-jordan-renewables-presentation-r1.pdf). The capture formulas are standard and written by me.

**How markets differ.** Shape depends on the resource mix at each hub, and this note did not measure it by region. One monitor finding shows the link to settlement: wind suppliers in MISO under-schedule day-ahead, which the monitor ties to "the suppliers' contracts and the financial risk related to RSG allocations to over-scheduled wind", and virtual supply fills the gap **[P]** — [MISO IMM 2025 SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf).

**Worked example, illustrative, same six hours.**

1. ATC hub $=(32+22+14+20+48+70)/6=$ \$34.33. Hub capture \$21.48. Capture rate **62.6%**. Shape cost −\$12.85/MWh against ATC.
2. Flat block of the same 270 MWh, 45 MW in each of six hours: $CFD=45\times(206-168)=$ +\$1,710, so the developer pays \$1,710. Developer result: $2{,}480-1{,}710=$ **\$770**, or \$2.85/MWh. A flat block leaves the whole solar shape with the seller.
3. Fixed shape at the expected profile, with output 40% low and prices unchanged: $CFD$ stays −\$1,760, physical revenue falls to \$1,488, so developer gets **\$3,248** on 162 MWh, or \$20.05/MWh. As-generated it would be \$15.70/MWh on that volume.
4. That last result looks good only because low output happened with unchanged prices. If the shortfall comes with high prices, the fixed shape loses: the seller owes the swap on MWh it did not produce.

Summary of the same day:

| Structure | Developer \$ | \$/MWh | Who holds basis | Who holds shape | Who holds volume |
|---|---:|---:|---|---|---|
| Busbar physical or node-settled VPPA | 7,560 | 28.00 | Buyer | Buyer | Buyer |
| Hub-settled, as-generated | 4,240 | 15.70 | Developer | Buyer | Buyer |
| Hub-settled, flat block | 770 | 2.85 | Developer | Developer | Developer |

**Published data.** LBNL's value data via OEDI **[P, title]**. Nodal prices from the ISO files. Solar-shaped ICE contracts (calculation 20).

**Turkish counterpart.** Shape exists in Turkey without basis. A solar plant's capture of PTF differs from the base-load average, and VEP and VİOP hedge only base load. The baseline's live data shows midday PTF collapse on 2026-11-01: 324.99 TL at 12:00 and 500.01 TL at 10:00 against 3,633.99 at 00:00. A base-load hedge would have left that shape open.

#### What changed in 2025 and 2026 for PPAs

- Berkeley Lab published its 2026 edition **[P, title]**, not read in detail.
- Federal tax law changes are covered in sibling note federal-policy-tax. The VPPA arithmetic here is unaffected, but wind floors tied to PTC value move with them.
- I could not reach LevelTen's price index, and web search ran out, so I give no current price level.

#### Code for question 5

```python
# q5: PPA settlement over six sample hours. Illustrative.
import numpy as np
q = np.array([20, 70, 90, 70, 20, 0.]); hub = np.array([32, 22, 14, 20, 48, 70.]); node = np.array([30, 14, -6, 8, 44, 70.])
K, Q = 28.0, q.sum()
hr, nr = (q * hub).sum(), (q * node).sum()
print("Q", Q, "ATC", round(hub.mean(), 4), "hub rev", hr, "capture", round(hr / Q, 4), "node rev", nr, "node capture", round(nr / Q, 4), "rate", round(hr / Q / hub.mean(), 4))
print("basis", nr - hr, round((nr - hr) / Q, 4), "shape", round(hr / Q - hub.mean(), 4))
print("busbar dev", Q * K, "offtaker", nr - Q * K)
print("hub physical dev", Q * K + nr - hr, "offtaker", hr - Q * K)
v = hr - Q * K
print("VPPA to buyer", v, "dev", nr - v, round((nr - v) / Q, 4))
f = (np.full(6, Q / 6) * (hub - K)).sum()
print("flat 45 MW to buyer", f, "dev", nr - f, round((nr - f) / Q, 4))
q2 = q * .6
print("-40%: as-gen", round(((q2 * node).sum() - (q2 * (hub - K)).sum()) / q2.sum(), 4), "fixed shape", (q2 * node).sum() - v, round(((q2 * node).sum() - v) / q2.sum(), 4))
h2 = hub.copy(); h2[2] = -10
print("hub -10: no floor", (q * (h2 - K)).sum(), "$0 floor", (q * (np.maximum(h2, 0) - K)).sum())
```

Output:

```text
Q 270.0 ATC 34.3333 hub rev 5800.0 capture 21.4815 node rev 2480.0 node capture 9.1852 rate 0.6257
basis -3320.0 -12.2963 shape -12.8519
busbar dev 7560.0 offtaker -5080.0
hub physical dev 4240.0 offtaker -1760.0
VPPA to buyer -1760.0 dev 4240.0 15.7037
flat 45 MW to buyer 1710.0 dev 770.0 2.8519
-40%: as-gen 15.7037 fixed shape 3248.0 20.0494
hub -10: no floor -3920.0 $0 floor -3020.0
```

### Inferences

- **A VPPA's headline price says little without settlement point and shape.** Moving from node to hub cost \$12.30/MWh in this example, and that is the size of many developers' margins.
- **Basis and shape correlate.** Midday node prices fall exactly when output peaks, so $\sum q_t(P^n_t-P^H_t)$ is worse than the simple average basis. Using average basis for a PPA model understates the risk.
- **An FTR cannot fix this for a generator.** FTRs are fixed MW, generation varies, and losses stay open. A fixed FTR from node to hub on a solar plant is itself a shape mismatch.

### Gaps

- **Sources are law-firm and practitioner material**, not ISO documents. No operator defines a VPPA.
- **Accounting** (ASC 815 and any 2025 FASB update) was not researched.
- **Current PPA price indices** could not be retrieved.
- **Real basis statistics by region** were not computed. A real capture-rate study is possible with the public MISO and ISO-NE files, and I did not run one.

## How do these compare with VIOP, bilateral contracts and hedging in Turkey, where there is no nodal basis?

### Takeaway

Turkey needs fewer instruments because it has one price, one zone and no location spread, so its hedge set is a base-load forward (VEP, physical), a base-load future (VİOP, cash), unpublished bilaterals and the state's CfD. What it lacks compared with the US is any way to hedge shape or to take a pure DA-to-real-time position, and its imbalance formula is written so that such a position loses by construction. The closest structural parallels are that YEKDEM is a VPPA with PTF as the hub and the capacity mechanism is a put spread on PTF.

### Cited Findings

#### 26. VİOP base-load electricity future

**Produces.** Daily cash mark-to-market and a final cash settlement against the month's PTF average.

**Formula.**

$$FSP_m=\frac{1}{H_m}\sum_{h}KPTF_h,\qquad\text{Size}=H_m\times0.1\ \text{MWh},\qquad\Pi=N\times0.1\,H_m\times(FSP_m-F_0)$$

- $KPTF_h$: Kısıtsız PTF, TL/MWh.
- $H_m$: hours in month.
- $N$: contracts.
- Tick: 0.10 TL.
- Quarterly and yearly contracts cascade ("basamaklandırma") into shorter ones and have no final settlement of their own.

**Source.** "Aylık Baz Yük Elektrik Vadeli İşlem Sözleşmesi = Vade ayındaki saat sayısı x 0,1 MWh", and "Vade ayının her bir saati için Piyasa İşletmecisi tarafından açıklanan Kısıtsız Piyasa Takas Fiyatlarından (KPTF) hesaplanan basit aritmetik ortalama son uzlaşma fiyatı olur" **[P]** — [Borsa İstanbul, document dated May 2018](https://www.borsaistanbul.com/files/VIOP_Enerji_Emtia_Sozlesmeleri.pdf). VİOP is outside the EPTR list (baseline).

**How it differs from the US.** The closest US contract is ICE's PJM ATC strip, but ICE's month has peak and off-peak legs. VİOP has one base-load leg and one location. The index is an unconstrained price, so no location term can enter.

**Worked example, illustrative, and the exchange's own.** Exchange example: June, 72 MWh per contract, bought at 157, settled at 160, gives $(160-157)\times72=$ **216 TL**, as in the document, reproduced in code. Illustrative December: 100 contracts of 74.4 MWh, long at 3,000, settled at 3,200: **1,488,000 TL**.

**Published data.** Not on EPTR. Borsa İstanbul publishes it.

**US counterpart.** ICE PMI plus OPJ (calculation 21).

#### 27. VEP base-load physical future

**Produces.** A physical obligation to deliver or take equal MW in every hour of the delivery period, plus a monthly payment at the trade price.

**Formula.**

$$\text{Payment}=q\times D\times24\times P^{match},\qquad EDM_{h}\supset VEPM_h$$

- $q$: MW, in 0.1 MW lots.
- $D$: days. Clock-change days count 23 or 25 hours.
- $P^{match}$: "the price of the offer that entered the book first".
- $VEPM_h$: VEP position counted in the imbalance quantity.

**Source.** "Fiziki Teslimattır", 1 Lot = 0,1 MW, teklif bölgesi Türkiye, delivery up to 15 months ahead, daily price limit ±7% of the opening price, trading 13:00 to 16:00, and "Uzun pozisyon sahibi piyasa katılımcısı ... gün sayısı x 24 saat x eşleşme fiyatı (TL/MWh) x eşleşme miktarı (MW) kadar tutarı piyasa işletmecisine öder" **[P]** — [EPİAŞ monthly contract summary, 2022 upload](https://www.epias.com.tr/wp-content/uploads/2022/05/Aylik-Baz-Yuk-Elektrik-Kontrat-Ozet-Bilgiler.docx). "Vadeli elektrik piyasasının fiziksel teslimatlı olması nedeniyle, VEP te gerçekleştirilen ticaret miktarları enerji dengesizlik hesaplamalarına dahil edilmektedir" **[P]** — [EPİAŞ VEP settlement page](https://www.epias.com.tr/uzlastirma/vadeli-elektrik-piyasasi-uzlastirmasi/). Products: balance of month, monthly, quarterly, yearly base load **[P]** — [EPİAŞ contract page](https://www.epias.com.tr/vadeli-elektrik-piyasasi/kontrat-ozet-bilgiler/). Position limits by a stated method **[P]** — same document.

**How it differs from the US.** No US exchange power future I read is physically delivered into the operator's settlement like this. US futures settle in cash on an index. VEP's closest US analog is a physical bilateral schedule traded on an exchange and cleared. If a VEP long consumes less, it settles the difference in imbalance, with the $k$ and $l$ wedge. A US futures long has no such link.

**Worked example, illustrative.** 100 lots of December 2026 at 3,000 TL. 100 lots is 10 MW, so 7,440 MWh and a payment of **22,320,000 TL** in January. If in one hour the buyer consumes only 8 MWh with nothing else on its book, the 2 MWh surplus is a positive imbalance: at PTF 3,000 and SMF 3,400 it earns 2,910 instead of 3,000, a loss of **180 TL** against PTF.

**Published data.** `vep-ggf`, `vep-contract-price-summary`, `vep-matching-quantity`, `vep-trade-volume`, `vep-transaction-history`, `vep-open-positions`, `vep-price-summaries` (baseline).

**US counterpart.** None exact.

#### 28. Bilateral contracts

**Produces.** A scheduled quantity in the imbalance equation and a private price.

**Formula.** Hedged generator in an hour, selling $Q$ at $K$ and generating $g$:

$$R=QK+EDT(g-Q)$$

where $EDT$ is the imbalance amount under DUY Art. 110 at positive or negative prices (baseline, section 4).

**Source.** Eq. (18) and Art. 110 (baseline). Listed rows give quantities only, so "Bilateral prices are not published" (baseline).

**How it differs from the US.** In a US ISO, an unmatched generator settles RT LMP with no wedge, and the contract and the imbalance are separate cash flows. In Turkey the imbalance side costs a designed penalty, and KÜPST can apply on top.

**Worked example, illustrative.** Plant sold 100 MWh at 3,150 TL, generates 88. Short 12 MWh at the negative imbalance price 3,604 (PTF 3,000, SMF 3,400). Revenue $315{,}000-43{,}248=$ **271,752 TL**, before KÜPST. Group tolerance would change this (baseline, section 5).

**Published data.** `bi-long`, `bi-short`, `bi-euas` (baseline).

**US counterpart.** PJM Internal Bilateral Transactions. Their settlement is the buyer paying congestion when specified, per M28 §8.2.2 **[P]**.

#### 29. The imbalance formula as an anti-virtual

**Produces.** A proof by arithmetic that a position opened at PTF and left to imbalance loses.

**Formula.** From baseline Art. 110, while $\min(PTF,SMF)\ge V$:

$$\Pi^{long}=\left[\min(PTF,SMF)(1-l)-PTF\right]q<0,\qquad\Pi^{short}=\left[PTF-\max(PTF,SMF)(1+k)\right]q<0$$

**Source.** [[00-baseline-eptr2]] section 4, with Decision 14030 parameters and eptr2 outputs **[P]**.

**How it differs from the US.** An INC's return is $LMP^{DA}-LMP^{RT}$, which has either sign. In Turkey both signs are ruled out once $PTF>0$, because $\min(\cdot)\le PTF$ and $\max(\cdot)\ge PTF$, and the wedge $k,l>0$ finishes it. The only exception is the low-price branch, where a long pays $-B(1+l)$, which is worse.

**Worked example, using the baseline's own prices.**

| Case | Pos price | Neg price | Bought in GÖP, sat long | Sold in GÖP, sat short |
|---|---:|---:|---:|---:|
| Deficit, PTF 3,000, SMF 3,400 | 2,910 | 3,604 | **−90** | **−604** |
| Surplus, PTF 3,000, SMF 2,500 | 2,350 | 3,090 | **−650** | **−90** |

In TL/MWh. Even correctly guessing the direction, the side with the system loses 90. The working alternative is GÖP against GİP: buy 20 MWh at PTF 3,000, sell at AOF 3,120, for **+2,400 TL**.

**Published data.** `mcp-smp-imb`, `wap`, `idm-log` (baseline).

**US counterpart.** Calculations 10 and 11.

#### 30. Capacity mechanism as a put spread on PTF

**Produces.** Monthly TL per plant, paid by TEİAŞ. It is a Turkish plant's closest thing to a toll's capacity fee.

**Formula.** Baseline eq. (3), the route for the second 50% of the budget, per hour is:

$$K\ddot{O}_h=KKO\times KG\times\begin{cases}SMB&PTF\le DMB\\ TMB-PTF&DMB<PTF<TMB\\ 0&PTF\ge TMB\end{cases}$$

With $TMB=SMB+DMB$, that equals

$$K\ddot{O}_h=KKO\times KG\times\left[\max(TMB-PTF,0)-\max(DMB-PTF,0)\right]$$

which is a long put at TMB and a short put at DMB. Add the market margin $\max(PTF-DMB,0)$ and the sum is $\max(SMB,\ PTF-DMB)$, a floor at the fixed cost.

**Source.** Eq. (3) (baseline, section 8). The first 50% is a budget share and has no PTF term, and eq. (4) and (5) scale payments when the budget is short, so the put spread describes eq. (3) before scaling. The option reading is mine.

**How it differs from the US.** A PJM capacity payment is a \$/MW-day price from an auction, not linked hour by hour to energy prices (sibling note capacity-adequacy). A toll's fee is fixed too. The Turkish eq. (3) payment falls as PTF rises, so it behaves as a designed hedge of the spark spread, not a separate revenue.

**Worked example, illustrative.** SMB 900, DMB 2,800, TMB 3,700, per MWh of KG with KKO = 1.

| PTF | Capacity | Put spread | Market margin | Sum |
|---:|---:|---:|---:|---:|
| 1,000 | 900 | 900 | 0 | 900 |
| 2,800 | 900 | 900 | 0 | 900 |
| 3,200 | 500 | 500 | 400 | 900 |
| 3,700 | 0 | 0 | 900 | 900 |
| 4,200 | 0 | 0 | 1,400 | 1,400 |

**Published data.** TEİAŞ payment lists, not on EPTR (baseline).

**US counterpart.** A toll's capacity fee plus the spread option (calculations 17 and 19).

#### 31. YEKDEM as a CfD on PTF

**Produces.** A support amount by plant, positive or negative.

**Formula.** Baseline eq. 18(1): $YEKBED_i=\sum\sum\sum UEVM\times y\times[YEKF-(PTF\times j)]$. Compare the VPPA with $j=y=1$, hub = node = PTF:

$$\text{Developer}=\sum_tq_t\,PTF_t+\sum_tq_t(YEKF-PTF_t)=\sum_tq_t\,YEKF$$

**Source.** [[00-baseline-eptr2]], YEKDEM section.

**How it differs from the US.** The US buyer is a corporation, and the Turkish counterparty is the system. No basis term exists, because the node and hub are the same price. Shape is removed for the plant because it settles as-generated at each hourly PTF.

**Worked example, using the baseline's numbers.** PTF 2,500. Wind 400,000 MWh at YEKF 2,600: support **+40,000,000 TL**. Solar 200,000 MWh at YEKF 2,300: **−40,000,000 TL**, paid back.

**Published data.** `ren-lic-cost`, `ren-income`, `ren-total-cost`, `ren-unit-cost` (baseline).

**US counterpart.** Calculation 24, node-settled.

#### Side-by-side

| Risk | US tool | Turkish tool | What Turkey lacks |
|---|---|---|---|
| Energy price level | ICE, CME, Nodal futures; bilateral | VEP, VİOP, bilateral | Depth in shape and tenor |
| Peak or solar shape | 5x16, 2x16, 7x8, HE-window futures | None listed | The whole product family |
| Location | FTR, CRR, TCC; hub-to-node products | None needed | Nothing, unless zones return |
| DA to real-time | INC, DEC, UTC, PTP | GÖP against GİP, with imbalance as a penalty | A clean position against SMF |
| Volatility | Monthly, daily, average-price options | None listed | Options |
| Volume | As-generated VPPA, proxy revenue swap | YEKDEM as-generated, group netting in DSG | A private market for it |
| Congestion cost to load | FTR via ARR, or uplift | Socialized through SBDT | Any hedge, and any visible price |

#### What changed in 2025 and 2026 in Turkey that affects these calculations

- 2026-01-01: imbalance parameters $k$, $l$ moved to 0.03/0.06 by system direction (Decision 14030), and V and B entered the formula. V fell to 100 on 2026-11-01 (baseline).
- 2027-01-01: 15-minute DGP periods may start, so a real-time position would then face SMF_N and SMF_P (baseline).

#### Code for question 6

```python
# q6: Turkey. Rules from the baseline, EPIAS and Borsa Istanbul; inputs illustrative.
h = 744
print("VIOP lot MWh", round(.1 * h, 1), "P&L 100 lots", round(100 * .1 * h * (3200 - 3000), 2), "doc example", (160 - 157) * 72)
print("VEP 100 lots MW", 100 * .1, "MWh", 10 * h, "payment", 10 * h * 3000)
ptf = 3000
for smf, nm, k, l in [(3400, "deficit", .06, .03), (2500, "surplus", .03, .06)]:
    pos, neg = min(ptf, smf) * (1 - l), max(ptf, smf) * (1 + k)
    print(nm, "pos", round(pos, 2), "neg", round(neg, 2), "long", round(pos - ptf, 2), "short", round(ptf - neg, 2))
print("DAM-IDM", 20 * (3120 - 3000))
smb, dmb = 900., 2800.
tmb = smb + dmb
for p in [1000, 2800, 3200, 3700, 4200]:
    cap = smb if p <= dmb else max(tmb - p, 0)
    print(p, "capacity", cap, "put spread", max(tmb - p, 0) - max(dmb - p, 0), "margin", max(p - dmb, 0), "sum", cap + max(p - dmb, 0))
print("YEKBED", 400000 * (2600 - 2500), 200000 * (2300 - 2500))
print("bilateral", 100 * 3150, "short 12 at neg", 12 * 3604, 100 * 3150 - 12 * 3604)
print("TL spark", round(3200 - 2.05 * 1250 - 150, 2))
```

Output:

```text
VIOP lot MWh 74.4 P&L 100 lots 1488000.0 doc example 216
VEP 100 lots MW 10.0 MWh 7440 payment 22320000
deficit pos 2910.0 neg 3604.0 long -90.0 short -604.0
surplus pos 2350.0 neg 3090.0 long -650.0 short -90.0
DAM-IDM 2400
1000 capacity 900.0 put spread 900.0 margin 0 sum 900.0
2800 capacity 900.0 put spread 900.0 margin 0.0 sum 900.0
3200 capacity 500.0 put spread 500.0 margin 400.0 sum 900.0
3700 capacity 0.0 put spread 0.0 margin 900.0 sum 900.0
4200 capacity 0 put spread 0 margin 1400.0 sum 1400.0
YEKBED 40000000 -40000000
bilateral 315000 short 12 at neg 43248 271752
TL spark 487.5
```

### Inferences

- **If Turkey ever goes zonal, FTRs become necessary, not optional.** The DUY still carries a bidding-zone index (baseline). The moment PTF splits, every VEP and VİOP contract with "teklif bölgesi: Türkiye" has a basis, and load in the import zone has no hedge. The US sequence of LMP, then rights, then auctions is the template.
- **Turkey hides congestion cost where the US prices it.** A tag-1 instruction cost in `congestion-cost` is the Turkish cousin of $\sum_l\mu_lF_l$, but nobody can trade it.
- **The US virtual is a tool Turkey has chosen not to have.** The imbalance wedge blocks speculation against SMF by design, which protects the operator's balance but leaves GÖP without a convergence arbitrage. The nearest Turkish test of that cost would compare GÖP–GİP spreads over time, which eptr2's `wap` and `mcp` keys allow.
- **Tideseed's calculators map one to one for imbalance and KÜPST, but not for FTRs.** Adding a US module would mean adding network data, which EPTR does not have.

### Gaps

- **VİOP's document is from May 2018,** and the VEP contract documents are 2022 uploads. Current size, ticks and limits should be rechecked.
- **Whether electricity options exist on VİOP today** was not confirmed.
- **Cross-border capacity rules** (TEİAŞ auctions, whether rights are use-it-or-lose-it) were not read, so the "closest to an FTR" comparison is at the level of the data keys.
- **Turkish corporate PPA practice** and any standard contract were not researched.
- **Gas price basis for a Turkish spark spread** was not sourced.
- **The session's web search budget ran out twice during this work,** so several items above rest on direct fetches of documents I could already name. More searching would help most on CAISO, CME and PPA price levels.
