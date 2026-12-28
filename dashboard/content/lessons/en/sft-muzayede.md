---
id: sft-muzayede
track: ftr
title: "Simultaneous feasibility, FTR auctions and revenue adequacy"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "PJM Manual 6: Financial Transmission Rights, Rev. 35, yürürlük 2026-09-24"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf"
    section: "§6, §6.1, §6.2, §8.3, §8.4, §8.5, §9.1, §10.1"
  - title: "Hogan, Financial Transmission Right Formulations, 2002-03-31"
    url: "https://belfercenter.org/sites/default/files/pantheon_files/files/publication/Financial%20Transmission%20Right%20Forumulations.pdf"
    section: "Basılı s. 28-30, denklem (13) ve (14)"
  - title: "MISO BPM-004 FTR and ARR, r29, yürürlük 2026-07-31"
    url: "https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip"
    section: "§4.3, §4.10.7, §4.10.8, §4.10.8.1, §4.10.8.2, Exhibit 4-3, §10.1.3"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§8.4.2, §8.4.3, §8.4.4"
  - title: "MISO BPM-005 Market Settlements, MS-OP-029 r61, yürürlük 2026-11-11"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "C.1, C.7, C.8"
  - title: "SPP MMU, 2025 Annual State of the Market Report"
    url: "https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf"
    section: "s. 153, 181-183: TCR fonlaması"
  - title: "SPP Integrated Marketplace Protocols, Rev. 121, 2026-11-03"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§3 s. 48, §5.4, §5.7, Exhibit 5-2, s. 259, 275-281: TCR müzayedesi"
  - title: "SPP Settlements Calculation Guide 3.1"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.6.14-18: TCR uplift"
  - title: "NYISO OATT, Att. M ve Att. N"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf"
    section: "§19.8.4, §19.8.5 (sayfa tarihi 2026-03-16), §20.2.1, §20.2.3, §20.2.4.1, §20.2.5 (sayfa tarihi 2018-09-19)"
  - title: "ISO-NE Market Rule 1"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.5.2.5, III.5.2.6, III.7.1.1, III.7.3, III.7.3.4, III.7.3.12"
  - title: "Potomac Economics, 2025 State of the Market Report for MISO"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf"
    section: "s. 53, Şekil 28, kapasite payı önerisi"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "s. 60, 65, 67-69, Şekil 43"
  - title: "Monitoring Analytics, PJM State of the Market Q2 2026, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf"
    section: "s. 960, 961, 1015, Tablo 13-47, Tablo 13-48"
  - title: "PJM 2026/27 Annual FTR Auction, Round 1-4 sonuç dosyaları; bağlantı Round 4, 2026-12-28'de okundu"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/ftr/annual-ftr-auction/2026-2027/2026-2027-annual-auction-round-4-results.xlsx"
    section: "Annual 2026-27 Results RD 4, Obligation Nodal Prices RD 4, Option Path Prices RD 4, Binding Constraints RD 4"
  - title: "PJM FTR sayfası"
    url: "https://www.pjm.com/markets-and-operations/ftr"
    section: "Müzayede başına model girdi dosyaları"
  - title: "Lesieutre ve Hiskens, Convexity of the Set of Feasible Injections and Revenue Adequacy in FTR Markets, IEEE Transactions on Power Systems 20(4), Kasım 2005"
    url: "https://web.eecs.umich.edu/~hiskens/publications/ps_nov05_1.pdf"
    section: "Özet, §V, §VI: AC modelde gelir yeterliliği"
  - title: "Joskow ve Tirole, Merchant Transmission Investment, NBER Working Paper 9534, Şubat 2003"
    url: "https://www.nber.org/papers/w9534"
    section: "Çıkarılmış PDF s. 16–17 (koşullu marjinal yatırım modeli), s. 23 (bölünemeyen genişleme); okunan sürüm 2003 çalışma makalesi, son 2005 dergi makalesi değil"
quiz:
  - q: "In a triangle network the A→C line carries exactly 500 MW against a 500 MW limit. The factors on the A→C line are 1/3 for the A→B path and −2/3 for the C→A path. You want to add a 300 MW A→B obligation. What is the smallest C→A obligation, in MW, that lets the set pass the SFT?"
    choices:
      - "100 MW"
      - "150 MW"
      - "225 MW"
      - "300 MW"
    answer: 1
    why: "300 × 1/3 = 100 MW of new flow. Each MW on the C→A path removes 2/3 MW. 100 / (2/3) = 150 MW. The 100 MW answer treats the flow to be removed as if it were MW of rights. The SFT adds up the rights' flows, each MW multiplied by D, not the MW themselves."
  - q: "Same setup, but the A→C line now carries 550 MW against a 500 MW limit. You add 75 MW in the C→A direction, as an option rather than an obligation. What does the SFT say?"
    choices:
      - "Pass, because 75 × 2/3 = 50 MW of counterflow brings the line down to 500"
      - "Pass, because an option creates no physical flow"
      - "Fail, because the option's counterflow is not counted and the line stays at 550"
      - "Fail, because an option counts double and the line goes to 600"
    answer: 2
    why: "For an option the SFT counts only positive flow, the value [D]+. On the A→C line the C→A path has D = −2/3, so its contribution is zero. The holder will not exercise the option when the price runs the wrong way, so its counterflow cannot be relied on. PJM: Counterflow created by an FTR option is ignored."
  - q: "Only the A→C line binds in the auction, with μ = 45 dollars/MW. The C→B path has a factor of −1/3 on that line. You bid −10 dollars/MW for a C→B obligation. What happens?"
    choices:
      - "It does not clear, because negative bids are not accepted"
      - "It clears, and the ISO pays you 10 dollars per MW"
      - "It clears, and the ISO pays you 15 dollars per MW"
      - "It clears, and you pay the ISO 15 dollars per MW"
    answer: 2
    why: "The price is 45 × (−1/3) = −15. Your bid of −10 means you want to be paid at least 10 per MW. The price beats that, so the bid clears. Clearing is uniform-price: you get the path's price, not your own bid. Counterflow creates capacity, and the ISO pays for it."
  - q: "Rights were sold against a 500 MW limit and put 500 MW of flow on the line. On the day-ahead day the same line's limit is 350 MW, with μ = 80 dollars/MWh. If target allocations total 40,000 dollars, what are the shortfall and the payout ratio?"
    choices:
      - "No shortfall, because the rights passed the SFT"
      - "Shortfall 12,000 dollars, payout ratio 70%"
      - "Shortfall 12,000 dollars, payout ratio 30%"
      - "Shortfall 28,000 dollars, payout ratio 30%"
    answer: 1
    why: "Congestion revenue is 80 × 350 = 28,000 dollars. The shortfall is 80 × (500 − 350) = 12,000 dollars. The ratio is 28,000 / 40,000 = 70%. The SFT passed on the auction network, not on the day-ahead network. The inequality only holds on the same network."
  - q: "Two constraints bind: A→B in the forward direction with μ = 30, and A→C in the forward direction with μ = 60. The B→C path has factors of −1/3 on A→B and +1/3 on A→C. What are the obligation and option prices on this path?"
    choices:
      - "Obligation 10, option 10"
      - "Obligation 30, option 30"
      - "Obligation 10, option 20"
      - "Obligation −10, option 0"
    answer: 2
    why: "The obligation adds both terms: 30 × (−1/3) + 60 × (1/3) = 10. The option drops the negative term: 60 × (1/3) = 20. An option price cannot be read from nodal price differences, and it cannot be lower than the obligation price."
---

An FTR (Financial Transmission Right) is a financial right that pays the day-ahead congestion price difference between two points. The ISO sells the rights, but nobody picks by hand how many MW it sells. The simultaneous feasibility test (SFT) decides that: if every right sold became a physical flow at the same moment, could the grid carry it? The rights are sold at auction. The auction is a linear program, and its prices come from the shadow prices of the grid constraints. Revenue adequacy is where the chain ends: if the rights are also feasible on the day-ahead network, day-ahead congestion revenue covers what the rights pay. If the network changes, it may not. PJM's 2026/27 annual FTR auction brought in \$3,755.8 million of net revenue. To read an FTR price or a story about underfunding, you need all three calculations.

## How it works

The chain has five steps, and all of them rest on the same network model.

1. **The ISO builds a model.** The model uses a DC power flow, a lossless, linear flow calculation. Each FTR counts as an injection at its source and a withdrawal at its sink. For the annual auction PJM models outages "expected to last for 2 months or more", and for monthly auctions outages of "five days or more". Flow that no FTR covers is deducted using "estimates of uncompensated power flow circulation".
2. **The SFT caps supply.** The flows of all the rights are added up. The total must not push any line above its normal limit. After the loss of a single element (a contingency), it must not push any line above its emergency limit either. PJM's manual says the SFT "provides revenue adequacy" by checking that the grid can support all FTRs and ARRs under normal system conditions.
3. **The auction prices that supply.** Participants submit MW and a price for each path. A holder who wants to sell a right submits an offer. The optimizer maximizes the value of the bids, with the SFT as the constraint. Rights from earlier rounds count as fixed flows. Clearing is uniform-price: every winner on a path pays the same price. That price can be negative. The ISO then pays whoever takes the right, because counterflow creates capacity. In PJM net revenue goes to holders of Auction Revenue Rights (ARRs).
4. **The day-ahead market produces the money.** Load pays at the expensive bus, and generators are paid at the cheap bus. The difference stays with the ISO as congestion revenue. Each right earns a target allocation: its MW times the difference in congestion price between sink and source.
5. **Revenue adequacy compares the two.** If target allocations add up to more than congestion revenue, holders are not paid in full. The share they do get is published as the payout ratio. Who bears the gap depends on the market. The details are in the lesson "ARRs and underfunding: who bears the shortfall?".

Three terms come up everywhere.

- **An obligation** creates payments in both directions. If the price difference flips, the holder pays.
- **An option** pays only a positive difference. On a negative day it is worth zero.
- **A distribution factor** is the MW of flow that 1 MW on a path puts on a line. It is also called a Power Transfer Distribution Factor (PTDF).

The SFT counts the two kinds of right differently, and that difference drives everything else. An obligation holder pays on a bad day too, so its counterflow is real capacity. An option holder walks away on a bad day, so its counterflow cannot be relied on. PJM puts it in one sentence: "Counterflow created by an FTR option is ignored". Each constraint is monitored against the "worst-case scenario combination of awarded FTR options and obligations".

## Calculation

### Simultaneous feasibility test

::: formul
$$D_{l,k}=H_{l,r_k}-H_{l,d_k}$$

$$\sum_{k\in\text{Obl}}q_k\,s\,D_{l,k}+\sum_{k\in\text{Opt}}q_k\,[s\,D_{l,k}]^{+}\le F_l-U_l\qquad\forall\,l,\ s=\pm1$$

$$\sum_{k\in\text{Obl}}q_k\,s\,D^{(c)}_{l,k}+\sum_{k\in\text{Opt}}q_k\,[s\,D^{(c)}_{l,k}]^{+}\le F^{E}_l-U_l\qquad\forall\,l,c,\ s=\pm1$$

$$D^{(c)}_{l,k}=D_{l,k}+\Lambda_{l,c}\,D_{c,k},\qquad\Lambda_{l,c}=\frac{D_{l,c}}{1-D_{c,c}},\qquad[z]^{+}=\max(z,0)$$
:::

The first inequality tests the intact network, the second the network after a loss. $s$ tries each direction of the line in turn. The $[\cdot]^{+}$ in the option term removes counterflow.

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $k$ | A right. Each right has a source $r_k$ and a sink $d_k$ | | M06 §9.1 |
| $q_k$ | Size of the right | MW | M06 §9.1 |
| $H_{l,n}$ | PTDF: the flow on line $l$ from 1 MW injected at $n$ and withdrawn at the reference bus | MW/MW | DC model, M06 §9.1 |
| $D_{l,k}$ | Flow on line $l$ per MW of the right (PTDF of the path) | MW/MW | BPM-004 §4.10.7 |
| $F_l$ | Normal limit | MW | M06 §9.1 |
| $F^{E}_l$ | Emergency limit | MW | M06 §9.1 |
| $U_l$ | Assumed uncompensated parallel flow | MW | M06 §9.1 |
| $c$ | Loss of a single element | | M06 §9.1 |
| $\Lambda_{l,c}$ | Line outage distribution factor (LODF): the share of the lost element's flow that shifts onto $l$ when $c$ trips | ratio | Standard DC algebra |
| $D_{l,c}$, $D_{c,c}$ | Factor on $l$ and on $c$ for a transfer between the two ends of the lost element | MW/MW | Standard DC algebra |

PJM's Manual 6 states the rule in words, not algebra. The definition of feasibility is Hogan's equation (13). The LODF line is the standard DC form. It is not tariff text; we checked it by taking the line out of the example network and solving the flows again.

### The auction

::: formul
$$\max_{x}\ \sum_{b}p_b\,x_b-\sum_{o}p_o\,x_o\quad\text{s.t. SFT},\quad0\le x_b\le Q_b,\quad0\le x_o\le Q_o$$

$$P_k^{\text{Obl}}=\sum_l\left(\mu^{+}_l-\mu^{-}_l\right)D_{l,k},\qquad P_k^{\text{Opt}}=\sum_l\left(\mu^{+}_l[D_{l,k}]^{+}+\mu^{-}_l[-D_{l,k}]^{+}\right)$$

$$p_k>P_k\Rightarrow x_k=Q_k,\qquad p_k<P_k\Rightarrow x_k=0,\qquad p_k=P_k\Rightarrow0\le x_k\le Q_k$$

$$R=\sum_kP_k\,x_k=\sum_l\left(\mu^{+}_l+\mu^{-}_l\right)\left(F_l-U_l\right)$$
:::

The last line is linear programming duality: revenue equals the dual value of the capacity sold. It holds because $\mu$ is nonzero only on lines at their limit. If there are fixed flows, the remaining capacity replaces $F_l-U_l$. Contingency constraints are separate rows of the same sum: in the price, $D^{(c)}$ replaces $D$, and in the revenue, $F^{E}_l$ replaces $F_l$. The third line says who wins, but at a tie it does not decide.

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $p_b$, $p_o$ | Bid price and offer price | \$/MW, for the period | BPM-004 §10.1.3 |
| $x_b$, $x_o$ | Cleared MW | MW | BPM-004 §10.1.3 |
| $Q_b$, $Q_o$ | MW bid or offered | MW | BPM-004 §10.1.3 |
| $\mu^{+}_l$, $\mu^{-}_l$ | Duals of the line's forward and reverse limits | \$/MW, per MW of capacity | BPM-004 §4.10.7 |
| $P_k$ | Clearing price of the path | \$/MW, for the period | BPM-004 §4.10.7, M06 §6.2 |
| $R$ | Auction revenue | \$ | Hogan 2002, pp. 29-30 |

MISO's manual states the same problem: the objective is bid value minus offer cost. The obligation price is the sum over all constraints of the path's distribution factor times the constraint's shadow price. The option price takes only the positive terms of that sum. After a contingency, the factor is called an outage transfer distribution factor (OTDF).

PJM adds three rules. The price of an A-to-B obligation is the negative of the price of a B-to-A obligation. An option price "cannot be computed directly from the nodal prices", and it cannot be lower than the obligation price on the same path. "\$0 bids will not be awarded on paths with a clearing price of \$0", and options that clear below 1 dollar are not awarded either.

| Market | Name of the right | Auctions | Form | Share of capacity |
|---|---|---|---|---|
| PJM | FTR | Long-term: 3 planning years, 5 rounds, obligations only. Annual: 4 rounds. Monthly: a single round for the remaining capacity. 20,000 quotes per participant per period | Obligation and option. Options only on a subset of paths | 20% per round long-term, 25% per round annual |
| MISO | FTR | Annual: 3 rounds, eight independent auctions (four seasons, peak and off-peak). Multi-Period Monthly Auction. Price limit ±\$150,000/MW since 2023-04-06 | "Only obligation type FTRs are currently available" | 90% for the annual ARR allocation and sale |
| SPP | TCR | Annual, in May: a single round, one auction for each month from June to September and one for each of fall, winter and spring, on-peak and off-peak. Then monthly | Obligation. Options only for the DC part of paths over the West DC ties | Annual: 100% for June, 90% for July to September, 60% for the seasons. Monthly: 100% |
| ERCOT | CRR | Two long-term auctions a year, up to 36 months out, then monthly. NPRR 1288 (November 2025) removed multi-month blocks, so bids are for single months | Obligation and option (from the market monitor; Protocols §7 did not open) | "offering only 90% of forecasted transmission capability", with a rising share in later auctions |
| NYISO | TCC | Centralized TCC Auction before each Capability Period, split into sub-auctions by term, normally at least four rounds each. A single-round reconfiguration auction every month. Pre-existing TCCs are fixed injections and withdrawals. Table 1 ETCNL/TCCs enter with a bid curve and can be reduced | Obligation | The ISO sets the share of each round and announces it before the sub-auctions |
| ISO-NE | FTR | Separate on-peak and off-peak auctions. Annual: 2 rounds for a calendar year. Monthly: one auction for each month left in the year | Options only "When the ISO has the necessary software and hardware" | Annual: 25% in round 1; in round 2, 50% less what round 1 sold. A month's early auctions: 50%. Its final auction: all that is still feasible |

MISO's market monitor recommends selling "a smaller share of transmission capacity (e.g., one third)" in the annual auction, because many outages are still unknown at that point. This is a recommendation, not a rule (2025 report). PJM Manual 6 says of the old off-peak product: "Existing off-peak FTRs will expire by June 2026". Daily off-peak and weekend on-peak products replace it. MISO and PJM both run the SFT on a DC model with contingencies. CAISO is not in the table, because its tariff site did not open.

### Revenue adequacy

::: formul
$$CR=-\pi^\top y^*=\mu^\top Hy^*=\mu^\top F$$

$$\sum_kTA_k=-\pi^\top y^f=\mu^\top Hy^f\le\mu^\top F=CR$$

$$\sum_kTA_k-CR=\sum_l\mu_l\left(Hy^f-F^{DA}\right)_l$$
:::

The proof takes three steps. Because $\pi=\lambda\mathbf 1-H^\top\mu$, the energy term drops out when net injections sum to zero. What is left is $\mu^\top H y$. In the day-ahead solution $\mu$ is nonzero only on lines at their limit, so $\mu^\top Hy^*=\mu^\top F$. If the rights are feasible on the same network, $Hy^f\le F$, and since $\mu\ge0$ the inequality follows. The third line is the exact size of the shortfall when the network changes.

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $CR$ | Day-ahead congestion revenue | \$ | Hogan 2002, p. 28 |
| $TA_k$ | Target allocation of the right, $q_k(C_{d}-C_{r})$ | \$ | M06 §8.3 |
| $\pi$ | Vector of nodal prices in the lossless DC model | \$/MWh | Hogan 2002, p. 30 |
| $y^*$ | Net injections in the day-ahead solution, summing to zero | MW | Hogan 2002, p. 28 |
| $y^f$ | Injections implied by the rights, $\sum_kq_k(e_{r_k}-e_{d_k})$ | MW | Hogan 2002, p. 28 |
| $e_n$ | Unit vector, 1 at bus $n$ and 0 elsewhere | | Notation |
| $\mu_l$ | Day-ahead constraint shadow price, $\mu\ge0$ | \$/MWh, per MW | Hogan 2002, p. 30 |
| $F^{DA}$ | Limit used by the day-ahead market | MW | This lesson's reduction |

The theorem comes from Hogan: at equilibrium prices, what the system operator collects is at least what the obligations are owed. Hogan's condition is that the rights be feasible at some control setting, not necessarily at the one dispatched. The three-step proof above is for the DC model. In the full AC model the set of feasible injections is not convex, and Lesieutre and Hiskens (2005) show with small examples that revenue adequacy can then fail even when the rights are feasible.

NYISO wrote the third line into its tariff almost word for word. Formula N-5:

::: formul
$$DCR_{a,h}=\text{ShadowPrice}_{a,h}\times\Bigl[\bigl(FLOW_{a,h,DAM}-FLOW_{a,h,TCC\,Auction}\bigr)+S_{a,h}\,\bigl(\text{UprateDerate}_{a,h}+\text{UnsoldCapacity}_{a,h}\bigr)\Bigr]$$
:::

Both flows are flows of the TCCs that were sold: once on the day-ahead network, once on the auction network. A change in the line's rating enters through $\text{UprateDerate}$ (OATT §20.2.4.1). NYISO's shadow price is negative when relaxing the limit lowers cost, and $S_{a,h}$ is then −1. A negative $DCR$ is a shortfall.

| Market | Who bears the shortfall | Source |
|---|---|---|
| PJM | FTR holders. Net negative holders pay 100% of their target | M28 §8.4.2 - §8.4.4, M06 §8.4, §8.5 |
| MISO | FTR holders, in proportion to their period targets | MS-OP-029 C.7, C.8 |
| ISO-NE | FTR holders, in proportion | Market Rule 1 III.5.2.5, III.5.2.6 |
| SPP | TCR holders, through a daily uplift in proportion to the absolute value of their hourly TCR amounts. Later surplus repays it first within the month, then within the year. 2025 funding was 85% against a target of 90 - 100% | Settlements Guide §2.6.14 - §2.6.17, SPP MMU 2025 |
| NYISO | TCCs are paid in full. The shortfall goes to the transmission owners: the part caused by a change in facility status to the responsible owner, the rest by allocation factor | OATT §20.2.1, §20.2.5 |
| ERCOT | First the CRRs that sink at generator locations on the affected facility, then all positive CRRs pro rata. Surplus revenue goes first to earlier short payments, then to a fund capped at \$10 million, and the rest to LSEs (load-serving entities) | ERCOT IMM pp. 67-69 |

PJM's market monitor (IMM) rejects this framing. It says that revenue inadequacy does not exist in market logic, because "Target allocations are not congestion" (Q2 2026, pp. 961, 1015). MISO's monitor uses the standard framing: if the rights are physically feasible, MISO "will always collect enough congestion revenue" to fund them fully (2025, p. 53). The arithmetic is the same under both readings. The argument is over whether the gap counts as a shortfall.

## Example

::: ornek
**Example, illustrative numbers.** The network is the same in every part: three buses, three lines of equal reactance. Limits are A→B 400, A→C 500 and B→C 500 MW. $U_l=0$. Solved in code with HiGHS.

**Step 1, distribution factors.** The reference bus is C.

| Line | $H$ A | $H$ B | A→C path | B→C path | A→B path | C→A path | C→B path |
|---|---:|---:|---:|---:|---:|---:|---:|
| A→B | 0.3333 | −0.3333 | 0.3333 | −0.3333 | 0.6667 | −0.3333 | 0.3333 |
| A→C | 0.6667 | 0.3333 | 0.6667 | 0.3333 | 0.3333 | −0.6667 | −0.3333 |
| B→C | 0.3333 | 0.6667 | 0.3333 | 0.6667 | −0.3333 | −0.3333 | −0.6667 |

**Step 2, SFT on the intact network.** For each row we add up the flow as $\sum q_kD_{l,k}$.

| Set | Rights | A→B | A→C | B→C | Result |
|---|---|---:|---:|---:|---|
| 1 | A→C 600, B→C 300 | 100 | 500 | 400 | Pass, at the limit |
| 2 | Set 1 + A→B 150 | 200 | 550 | 350 | Fail, 50 MW over |
| 3 | Set 2 + C→A 75 obligation | 175 | 500 | 325 | Pass |
| 3b | Set 2 + C→A 75 option | 200 | 550 | 350 | Fail |

Set 2: $150\times\tfrac13=50$ MW is added. Set 3: $75\times(-\tfrac23)=-50$ MW is removed. In set 3b the option is the same 75 MW, but since $[-\tfrac23]^{+}=0$ it removes nothing.

**Step 3, SFT after a single loss.** Take B→C out and monitor A→C. Let the emergency limit be 800 MW.

$$\Lambda_{AC,BC}=\frac{1/3}{1-2/3}=1$$

For the A→C path, $D^{(c)}=\tfrac23+1\cdot\tfrac13=1$. For the B→C path, $D^{(c)}=\tfrac13+1\cdot\tfrac23=1$. Without the B→C line, everything headed for C goes over A→C. Set 1 puts $600+300=900$ MW on that line, 100 MW over the 800. Set 1 passed the intact test and failed the contingency test. Capacity is usually set by a post-contingency constraint, not by a line's normal limit.

**Step 4, the auction.** This step uses normal limits only. Bids are in \$/MW for one hour.

| Bid | Path | Max MW | Price bid | Cleared | Clearing price | Paid |
|---|---|---:|---:|---:|---:|---:|
| b1 | Obligation A→C | 800 | 38 | 650 | 38 | 24,700 |
| b2 | Obligation B→C | 500 | 19 | 0 | 19 | 0 |
| b3 | Obligation A→B | 300 | 15 | 0 | 19 | 0 |
| b4 | Obligation C→B | 200 | −16 | 200 | −19 | −3,800 |
| b5 | Option A→C | 200 | 39 | 200 | 38 | 7,600 |

Only the forward A→C limit binds, with $\mu=57$. You can read the solution by hand. Divide each bid by its A→C factor to get what it is worth per MW of capacity:

| Bid | Calculation | Per MW of capacity |
|---|---|---:|
| b5 | $39/(2/3)$ | 58.5 |
| b1 | $38/(2/3)$ | 57 |
| b2 | $19/(1/3)$ | 57 |
| b4 | $16/(1/3)$, the cost of creating capacity | 48 |
| b3 | $15/(1/3)$ | 45 |

b5 fills first. The capacity b4 creates costs 48 dollars, which is cheaper than 57, so it clears too. b1 takes the rest: $650\cdot\tfrac23-200\cdot\tfrac13+200\cdot\tfrac23=500$ MW. b3 is worth 45 and stays out.

Prices: A→C $57\cdot\tfrac23=38$. B→C $57\cdot\tfrac13=19$. A→B $57\cdot\tfrac13=19$. C→B $57\cdot(-\tfrac13)=-19$. Option A→C 38. b5 and b1 pay the same price, because with one binding constraint the option and the obligation on this path do not diverge.

Revenue: $24{,}700-3{,}800+7{,}600=\$28{,}500$. Dual value: $57\times500=\$28{,}500$. The objective function comes to \$29,300. The \$800 difference is the bidders' surplus: b5 $(39-38)\times200=200$, b4 $(-16+19)\times200=600$.

With the same dual, the option price on the C→B path is 0 and the obligation price is −19. An option has no negative payoff, so its counterflow earns no price.

**Step 5, a tie.** b2's bid equals its price, so the awards are not unique. At the optimum the code gives a range of [400, 650] for b1 and [0, 500] for b2. b1 at 400 with b2 at 500 gives the same \$29,300 value, the same \$28,500 revenue and the same prices. The prices are fixed; the awards are not. The contingency test separates the two: the 650 and 0 pair puts 650 MW on A→C after the loss, and the 400 and 500 pair puts 900 MW.

**Step 6, a contingency constraint enters the price.** Add the constraint from Step 3 to the auction with $F^{E}=620$ MW. Now two constraints bind and the awards are unique. b3 and b1 set the duals. The A→B path has a post-contingency factor of 0:

$$15=\tfrac13\mu\Rightarrow\mu=45,\qquad38=\tfrac23\mu+\nu\Rightarrow\nu=8$$

| Bid | Path | Cleared | Price | Price, Step 4 |
|---|---|---:|---:|---:|
| b1 | Obligation A→C | 620 | 38 | 38 |
| b2 | Obligation B→C | 0 | 23 | 19 |
| b3 | Obligation A→B | 60 | 15 | 19 |
| b4 | Obligation C→B | 200 | −23 | −19 |
| b5 | Option A→C | 200 | 38 | 38 |

Revenue comes to \$27,460, the same as $45\times500+8\times620$. The A→C price did not move, but the balance between B→C and A→B did. The contingency constraint loads B→C and does not load A→B.

**Step 7, two constraints, and option and obligation part ways.** A new auction: \$48 for a 2,000 MW A→C obligation and \$39 for a 2,000 MW A→B obligation. Awards are 600 and 300 MW. Both A→B and A→C fill, with $\mu_{AB}=30$ and $\mu_{AC}=57$. Revenue is $600\times48+300\times39=\$40{,}500=30\times400+57\times500$.

| Path | Factors (A→B, A→C) | Obligation | Option |
|---|---|---:|---:|
| A→C | 1/3, 2/3 | 48 | 48 |
| A→B | 2/3, 1/3 | 39 | 39 |
| B→C | −1/3, 1/3 | 9 | 19 |
| C→B | 1/3, −1/3 | −9 | 10 |
| B→A | −2/3, −1/3 | −39 | 0 |

The obligation on the B→C path: $30(-\tfrac13)+57(\tfrac13)=9$. The option drops the negative term: $57(\tfrac13)=19$. The nodal difference gives 9, that is, 48 − 39. You cannot read 19 from it.

**Step 8, a normal day-ahead day.** G1 at A offers \$20 and G2 at B offers \$40, each with 1,000 MW. Load at C is 900 MW. The A→C limit is 500.

| Item | Value |
|---|---:|
| Output | $g_1=600$, $g_2=300$ |
| LMP at A, B, C | 20, 40, 60 |
| $\mu_{AC}$ | 60 |
| Load pays | $900\times60=54{,}000$ |
| Generators receive | $600\times20+300\times40=24{,}000$ |
| Congestion revenue | $54{,}000-24{,}000=30{,}000=60\times500$ |
| Set 1 target allocation | $600\times40+300\times20=30{,}000$ |

The rights are fully funded. The Step 4 awards claim the same money: $650\times40+200\times(-20)+200\times40=30{,}000$. The 400 and 500 pair also claims 30,000, because both pairs put 500 MW on A→C. The holders paid 28,500 and received 30,000. Their total profit is \$1,500, which in this example is $(60-57)\times500$. The 28,500 went to ARR holders.

**Step 9, an outage day.** The rights were sold against a 500 MW limit. On the day-ahead day the limit is 400 MW.

| Item | Value |
|---|---:|
| Output | $g_1=300$, $g_2=600$ |
| A→C flow | $\tfrac23\cdot300+\tfrac13\cdot600=400$ |
| LMP at A, B, C | 20, 40, 60, the same units are marginal |
| Load pays | 54,000 |
| Generators receive | $300\times20+600\times40=30{,}000$ |
| Congestion revenue | $24{,}000=60\times400$ |
| Set 1 target allocation | 30,000 |
| Shortfall | \$6,000 |
| Payout ratio | $24{,}000/30{,}000=$ 80% |

The formula gives the same answer: $60\times(500-400)=\$6{,}000$. NYISO's Formula N-5 gives the same amount with a minus sign: $-60\times[0+100]=-6{,}000$, a charge to the owner responsible for the lower rating. In this example load paid the same amount, the LMPs did not change and the rights' targets did not change. On the money side, the only line that changed is what generators received. The outage leaves no trace on the price screen. For the Step 4 awards, holders as a group receive 24,000 after paying 28,500, so they lose \$4,500. The rule for splitting that loss right by right is in the lesson "ARRs and underfunding: who bears the shortfall?".

**Step 10, the other direction.** Suppose only 450 MW of A→C rights were sold. On a normal day they put $450\cdot\tfrac23=300$ MW on the line. The target allocation is $450\times40=18{,}000$, congestion revenue is 30,000, and the surplus is \$12,000. Formula: $60\times(300-500)=-12{,}000$. Shortfall and surplus come from the same equation.
:::

::: dikkat
**Passing the SFT does not guarantee payment.** The inequality holds only on the same network. The auction assumes one network, and the day-ahead market runs on another. Step 9 gives the hourly source of the shortfall: shadow price times the difference in flow. That is why a path's expected payout ratio depends on the outage schedule.
:::

::: dikkat
**Revenue adequacy does not show that investment will be efficient.** That rights can be paid out of congestion revenue on the same network model does not prove that new transmission will be built at the socially efficient scale or will recover its cost. In Joskow and Tirole's model in NBER WP9534, dated February 2003, the private return on a marginal investment lines up with its social benefit only under strict conditions, such as competitive nodal prices, no increasing returns to scale and well-defined rights.

For a large, lumpy expansion, the revenue an investor earns from the post-expansion price difference can fall short of the total savings in congestion cost. In this model the new rights are valued at the price difference that has narrowed after the expansion, while the savings cover the gain across the whole expansion. This is a historical theoretical distinction, not a current PJM payment rule ([Joskow and Tirole, 2003 working paper, extracted PDF pp. 16–17 and 23](https://www.nber.org/papers/w9534)).
:::

::: dikkat
**In a degenerate auction, report the price, not the award.** In Steps 4 and 5 two different sets of awards give the same value, and the prices are unique. The award a solver reports depends on which corner it lands on among tied bids. The reverse also happens: if the number of binding constraints exceeds the number of awards strictly between their bounds, the awards are unique and the duals are not. Solve Step 6 with $F^{E}=600$ and three constraints bind while two awards stay between their bounds. The A→B limit is then worth 0 in the upward direction and 22.5 in the downward direction. That is why the example uses 620.
:::

## Where to find it in the data

::: veri
| System | Report or feed | Field |
|---|---|---|
| PJM FTR page | `2026-2027-annual-auction-round-4-results.xlsx`, sheet `Annual 2026-27 Results RD 4` | `FTRID`, `Period Type`, `Source Node`, `Sink Node`, `Trade Type`, `Hedge Type`, `Cleared MW`, `Obligation MCP`, `Option MCP` |
| Same file | `Obligation Nodal Prices RD 4` | `Node`, `PNODEID`, nodal price by period: 24H, On Peak, Wknd On Peak, Daily Off Peak |
| Same file | `Option Path Prices RD 4` | Option price by path |
| Same file | `Binding Constraints RD 4` | `Constraint`, `Ctg Id`, `Period Type`, `Marginal Value`, `Limit` |
| PJM FTR page, SFT inputs | `...-annual-auction-contingencies-modeled`, `...-annual-transmission-outages.xlsx`, `...-uncompensated-flow-modeled-on-historically-congested-facilities.xlsx` | Contingencies, outages, $U_l$ estimates |
| MISO | FTR auction results, BPM-004 §4.10.8.1(g) | Bidder, MW, period, round, term, points, clearing price |
| ISO-NE ISO Express | `/isoexpress/web/reports/auctions/-/tree/auction-results-ftr` | Auction results |
| ISO-NE ISO Express | `/isoexpress/web/reports/billing/-/tree/cong-rev-summary` | Congestion revenue |
| Day-ahead shadow price | MISO `YYYYMMDD_da_bc.xls`, ERCOT DAM Shadow Prices NP4-191-CD | Binding constraint and shadow price |
| Funding | PJM IMM Tables 13-47 and 13-48, MISO IMM Figure 28, ERCOT IMM Figure 43, SPP MMU funding tables | Target allocation, revenue, payout ratio |

**A real check: PJM's 2026/27 annual auction files, read again on 2026-12-28.**

| Round | Buys, \$ million | Sells, \$ million | Net, \$ million |
|---|---:|---:|---:|
| 1 | 976.8 | 57.4 | 919.4 |
| 2 | 984.6 | 43.2 | 941.4 |
| 3 | 998.3 | 34.8 | 963.5 |
| 4 | 1,035.7 | 104.3 | 931.4 |

The rounded net rows add up to 3,755.7. The exact total from the file is \$3,755.8 million, the same net revenue PJM's IMM reports (Q2 2026 §13, p. 960).

In Round 4, all 134,067 obligation rows satisfy Obligation MCP = sink nodal price − source nodal price. All 5,296 option rows have Option MCP ≥ Obligation MCP. At all 15,538 nodes the 24H price equals the sum of On Peak, Wknd On Peak and Daily Off Peak to within one cent.

Reading one path: the Western Hub nodal price is \$119,447.12/MW-year and DOM is \$221,222.89/MW-year. The 24-hour Western Hub → DOM obligation cleared at \$101,775.77/MW-year, which comes to \$11.62/MWh over 8,760 hours.

Round 4 lists 987 constraint rows that bind in at least one time block. The largest on-peak `Marginal Value` is −250,000, on the constraint `Pres - Tibbs 138 kV l/o Commodore - Jord 345_kV`, limit 46 MW. The `l/o` in the name is usually read as "loss of". So the monitored line is Pres - Tibbs, and the assumed loss is Commodore - Jord. This is the real-world counterpart of Steps 3 and 6.
:::

::: dikkat
**The sign of `Marginal Value` in PJM's files is the opposite of this lesson's $\mu\ge0$.** Every marginal value in the four round files is negative. NYISO's tariff shadow price is usually negative too. Turn the sign before comparing. Also, do not apply $R=\mu F$ directly to the real file. The per-round capacity share, fixed positions and period scaling all come into it, and that reconciliation was not done here.
:::
