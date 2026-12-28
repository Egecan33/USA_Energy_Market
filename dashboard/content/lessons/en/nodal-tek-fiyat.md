---
id: nodal-tek-fiyat
track: gecis
title: "Why nodal pricing: a first two-bus example"
minutes: 15
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 138, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "PDF s. 22 (LMP bileşenleri); PDF s. 23 (day-ahead amacı); §2.5.3.2, PDF s. 60 (N+1 marjinal kaynak); §2.17, PDF s. 81-82 (ceza faktörleri); §4.3.2, PDF s. 126 (reactive transfer interface)"
  - title: "PJM Manual 03: Transmission Operations"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m03.pdf"
    section: "PDF s. 28, 31 (normal ve emergency rating, kontenjans sonrası yüklenmenin kontrolü)"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/directory/merged-tariffs/oa.pdf"
    section: "§2.5(c), PDF s. 334-335 (System Energy Price, Congestion Price ve Loss Price tanımı)"
  - title: "ISO-NE Internal Market Monitor, Markets Primer"
    url: "https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf"
    section: "PDF s. 22-23 (LMP bileşenleri; dipnot 15: referans, yük ağırlıklı ortalama)"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27, yürürlük 2026-09-30"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§5.1.1, denklem 5-1 ile 5-11, PDF s. 197-203; §8.2.6.1 (Transmission Constraint Demand Curve); ana metnin r27 redline dosyası okundu"
  - title: "NYISO Market Services Tariff, yayım 2026-12-07, Attachment B yürürlük 2026-09-16"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§2.18 (Reference Bus), §17.1.1 (LBMP), §17.1.4 (Transmission Shortage Cost)"
  - title: "SPP Integrated Marketplace Protocols 121 (Active Version), 2026-11-03"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§4.5.3.1, PDF s. 225-226"
  - title: "PJM, LMP Bus Model, 2026-09-16"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-bus-model-updates/lmp-bus-model.xlsx"
    section: "Düğüm listesi; 2026-12-28'de okundu"
  - title: "MISO, day-ahead ExPost LMP, 2026-11-01"
    url: "https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv"
    section: "HE1; hub ve düğüm değerleri"
  - title: "ISO-NE, day-ahead LMP dosyası, 2026-11-01"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261101.csv"
    section: "Alan adları ve lokasyon sayısı"
  - title: "Monitoring Analytics, 2025 State of the Market Report for PJM, Section 11"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec11.pdf"
    section: "Section 11 (tıkanıklık tanımı, yük ağırlıklı referans)"
  - title: "Monitoring Analytics, 2025 State of the Market Report for PJM, Volume 1"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf"
    section: "s. 85 (2025 tıkanıklık maliyeti)"
  - title: "Monitoring Analytics, 2025 State of the Market Report for PJM, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec13.pdf"
    section: "s. 2 (FTR'nin amacı), s. 5 (FTR sahipliği)"
  - title: "Monitoring Analytics, Q3 2026 State of the Market Report for PJM, Section 1"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec1.pdf"
    section: "PDF s. 36 (control limit ve ceza faktörü), s. 82-83 (ilk dokuz ay tıkanıklık, 2026/27 dengelemesi)"
  - title: "Monitoring Analytics, Q2 2026 State of the Market Report for PJM, Section 1"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf"
    section: "PDF s. 84 (2025/26 ARR ve FTR dengelemesi)"
  - title: "Monitoring Analytics, Q3 2026 State of the Market Report for PJM, Section 3"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec3.pdf"
    section: "PDF s. 57-58 ($30,000 ile $2,000 ayrımının sonuçları)"
  - title: "NERC, State of Reliability 2026 Technical Assessment"
    url: "https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf"
    section: "PDF s. 60 (IROL tanımı, 30 dakika sınırı)"
  - title: "gridstatus, pjm.py (ikincil kaynak: PJM alan adları)"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/pjm.py"
    section: "da_hrl_lmps alanları"
  - title: "NYISO LBMP eğitim sunumu, dosya tarihi 2026-10-06"
    url: "https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6"
    section: "s. 8 ve 32: LBMP = Energy + Loss - Congestion. 2026-12-28'de ayrı bir oturumda okundu"
  - title: "EIA: NYISO saatlik day-ahead bölge fiyatları, 2025"
    url: "https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv"
    section: "Congestion işaretinin sınaması, 11 bölge, 2024 dosyasıyla birlikte 2024-01-01 ile 2025-06-24 arası. Gerçek zaman: nyiso_lmp_rt_5min_zones_2025Q1 ve 2025Q2"
  - title: "gridstatus, nyiso.py (ikincil kaynak: NYISO alan adları)"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/nyiso.py"
    section: "damlbmp alanları"
  - title: "gridstatus, caiso.py (ikincil kaynak: CAISO bileşen adları)"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/caiso/caiso.py"
    section: "PRC_LMP bileşenleri"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 81 (LMP, congestion rent ve CRR); s. 84 (2025 shadow price cap'leri)"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP4-183-CD, NP6-86-CD, LMPs by Resource Nodes"
quiz:
  - q: "G1 at bus A offers $30/MWh and G2 at bus B offers $70/MWh. All 600 MW of load is at B. The A-to-B line limit is 400 MW. There are no losses, and both units have enough capacity. What are the LMPs and congestion rent?"
    choices:
      - "A $30, B $70, rent $16,000"
      - "A $70, B $70, rent $0"
      - "A $30, B $70, rent $8,000"
      - "A $30, B $30, rent $16,000"
    answer: 0
    why: "G1 produces the 400 MW the line can carry; G2 supplies the remaining 200 MW. Both units operate below capacity, so each bus has a marginal unit. LMP_A = 30, LMP_B = 70, and the shadow price is 40. Load pays 600 × 70 = $42,000; generators receive 400 × 30 + 200 × 70 = $26,000. The difference is $16,000, or 40 × 400. The $8,000 choice multiplies the price spread by G2's 200 MW instead of the line flow."
  - q: "In the two-bus example, LMP_A = $25 and LMP_B = $60. You move the reference from A to a load distribution weighted A 25% and B 75%. What are the energy component and B's congestion component?"
    choices:
      - "Energy $25, B's MCC +$35; the reference changes neither the LMP nor the component"
      - "Energy $51.25, B's MCC +$8.75; LMP_B remains $60"
      - "Energy $42.50, B's MCC +$17.50; LMP_B remains $60"
      - "Energy $51.25, B's MCC +$8.75; LMP_B becomes $51.25"
    answer: 1
    why: "The energy component is the reference-weighted price: 0.25 × 25 + 0.75 × 60 = 51.25. B's component is 60 − 51.25 = 8.75; A's is 25 − 51.25 = −26.25. The LMPs do not change. Neither does the spread between buses: 8.75 − (−26.25) = 35. An individual MCC value says little on its own; the difference between nodes is what matters."
  - q: "You increase the example's line limit from 500 MW to 600 MW. Load remains 800 MW and offers stay the same. What happens?"
    choices:
      - "The LMP spread narrows, rent falls, and production cost falls"
      - "LMPs stay the same, rent rises to $21,000, and production cost falls to $27,000"
      - "LMPs stay the same, rent stays at $17,500, and production cost falls to $27,000"
      - "Both buses are now at $25 because the line is no longer full"
    answer: 1
    why: "The line is still full because G1 would supply all 800 MW at B if it could. G1 produces 600 MW and G2 produces 200 MW. The same units remain marginal at each bus, so prices stay at 25 and 60 and the shadow price stays at 35. Rent rises to 35 × 600 = $21,000. Production cost falls to 600 × 25 + 200 × 60 = $27,000. The extra cost relative to the unconstrained case falls from $10,500 to $7,000. Rent and the actual cost of congestion can move in opposite directions."
  - q: "As a thought experiment, you clear the same example at a single price. The price is $25 and G1 sells 800 MW. The operator shifts 300 MW from G1 to G2. G2's up-offer is $60. G1's down-offer is $20 rather than $25. What is the redispatch cost, and why?"
    choices:
      - "$10,500, because the cost depends only on the units' actual production costs"
      - "$18,000, because only the upward payment counts"
      - "$12,000, because the payment is 300 × (60 − 20) and G1 earns $1,500 on the 300 MW it does not produce"
      - "$12,000, because the price becomes $60 and G1 repays at that price"
    answer: 2
    why: "The cost is 300 × 60 − 300 × 20 = $12,000. G1 receives $25 for the 300 MW it sold and repays $20, earning $5 per MWh, or $1,500 in total. Physical production cost stays at $30,500, so this payment covers no physical cost. Nodal pricing leaves no such opening in this example because G1 sells 500 MW at $25 from the outset."
  - q: "Make just one change to the example: G1's capacity is 450 MW rather than 1,000 MW. The line limit is 500 MW and load is 800 MW. What happens to prices and rent?"
    choices:
      - "A $25, B $60, rent $15,750, because G1 receives its own offer"
      - "A $25, B $60, rent $17,500, because the limit has not changed"
      - "A $25, B $25, rent $0, because G1 is still the cheapest unit"
      - "A $60, B $60, rent $0, because the line is not full and G1 is at capacity"
    answer: 3
    why: "Flow is 450 MW against a 500 MW limit. The line does not bind, its shadow price is 0, and both buses have the same price. G1 is at capacity and therefore is not marginal. The next MW at either bus comes from G2, setting a price of $60. G1 earns a margin above its offer of 450 × 35 = $15,750, but that is not congestion rent. Generators receive $48,000, equal to what load pays. Prices separate when the line binds, not simply when the cheap unit reaches its limit."
---

LMP (locational marginal price) is the cost of serving 1 MW of additional load at a particular point on the grid. US organized markets (PJM, MISO, SPP, NYISO, ISO-NE, ERCOT, CAISO) clear electricity at a separate price for each node. The reason is physical: when a line is full, cheap generation cannot reach the load, so electricity has different values at different locations in the same hour. PJM's market monitor reported congestion costs of \$3.17 billion in 2025 and \$4.91 billion in the first nine months of 2026 alone. This lesson builds nodal prices by hand and with a solver in the smallest possible network: two buses and one line.

## How it works

An RTO or ISO (regional transmission organization, independent system operator) runs an organized market. It both clears the market and operates the system. A node, or bus, is an electrical point on the grid. This lesson uses the terms interchangeably.

Clearing has four steps:

1. The model takes all offers, load at each node, and line limits together. It minimizes total production cost. This is how PJM sets up its day-ahead market, where energy and reserves are cleared together (Manual 11, PDF p. 23).
2. The cheapest generation flows up to the line limit.
3. Once the line is full, the node on the importing side cannot receive more cheap generation. The constraint is binding. The next MW there must come from the local unit. There are now two marginal units and two prices.
4. The difference between the prices is the constraint's shadow price. It measures how much total cost would fall if the limit rose by 1 MW.

When prices separate, payments do too. Load pays at the expensive node; generation receives the price at the cheap node. The RTO retains the difference, called congestion rent. This money funds financial transmission rights, or FTRs. An FTR pays the price spread between two nodes. In PJM's design, its purpose is to offset the congestion charges paid by load (PJM IMM 2025, §13, p. 2). ERCOT calls the equivalent instrument a CRR.

The example treats the line limit as a fixed number. Actual operating limits have several layers. PJM keeps lines within normal ratings and ensures that the remaining facilities would stay within emergency ratings after a single failure. It controls that potential loading before the failure, using tools that include redispatch (Manual 03). A binding constraint therefore often concerns the flow that would follow another line's outage, rather than the flow on the intact system. Reactive transfer interfaces such as AP South are a separate constraint class (Manual 11). An IROL (Interconnection Reliability Operating Limit) is a limit whose exceedance could cause instability, uncontrolled separation, or cascading. It may be exceeded for no more than 30 minutes (NERC, 2026).

Actual networks have many nodes. PJM's Bus Model file lists 14,098 nodes as of September 16, 2026. MISO published hourly prices for 2,628 CPNodes on 2026-11-01. The ISO-NE day-ahead file for the same day contains 1,207 locations.

## Calculation

::: formul
$$LMP_{n,t}=\lambda_t+MCC_{n,t}+MLC_{n,t}$$

$$MCC_{n,t}=-\sum_{k}S_{n,k}\,\mu_{k,t}$$

The clearing problem for two buses and one line:

$$\min_{g_A,\,g_B}\ c_A\,g_A+c_B\,g_B$$

$$g_A+g_B=d_A+d_B\ \ [\lambda],\qquad g_A-d_A\le\bar F\ \ [\mu\ge 0],\qquad 0\le g_i\le\bar g_i$$

The Lagrangian, excluding capacity bounds:

$$\mathcal{L}=c_Ag_A+c_Bg_B+\lambda\,(d_A+d_B-g_A-g_B)+\mu\,(g_A-d_A-\bar F)$$

LMP is the derivative of minimum cost with respect to load:

$$LMP_A=\frac{\partial C^{*}}{\partial d_A}=\lambda-\mu,\qquad LMP_B=\frac{\partial C^{*}}{\partial d_B}=\lambda$$

For a unit operating between its output bounds, the derivative is zero:

$$c_A-\lambda+\mu=0,\qquad c_B-\lambda=0\quad\Rightarrow\quad\lambda=c_B,\quad\mu=c_B-c_A$$

Moving the reference from bus $r$ to a load distribution with weights $w$:

$$S^{(w)}_{i,k}=S^{(r)}_{i,k}-\sum_j w_j S^{(r)}_{j,k},\qquad\lambda^{(w)}=\sum_j w_j\,LMP_j$$

Congestion rent:

$$R=\sum_{i}LMP_i\,(d_i-g_i)=\sum_{k}\mu_k\,F_k$$
:::

| Term | Meaning | Unit | Definition source |
|---|---|---|---|
| $LMP_{n,t}$ | Price at node $n$ in interval $t$ | \$/MWh | PJM M11 PDF p. 22; MISO BPM-002 §5.1.1 equation 5-1; NYISO MST §17.1.1; SPP §4.5.3.1 |
| $\lambda_t$ | Energy component, common to every node and measured at the reference | \$/MWh | MISO calls it $MEC_r$, equations 5-2 and 5-9. PJM calls it the system energy price. It can include part of a reserve penalty factor during a reserve shortage (M11 PDF p. 22) |
| $MCC_{n,t}$ | Marginal congestion component | \$/MWh | MISO equations 5-7, 5-10; SPP §4.5.3.1. In MISO it also includes reserve procurement terms |
| $MLC_{n,t}$ | Marginal loss component, assumed to be 0 in this lesson | \$/MWh | Same sections; see the `marjinal-kayip` lesson for details |
| $S_{n,k}$ | Shift factor: inject 1 MW at $n$ and withdraw it at the reference; the factor is the MW passing through constraint $k$ | MW/MW | NYISO uses $GF_{ik}$; MISO and SPP use $Sens_{ik}$ |
| $\mu_{k,t}$ | Shadow price of constraint $k$ | \$/MWh | NYISO uses $\mu_k$; SPP uses $SP_k$ |
| $w_j$ | Reference weight; weights sum to 1 | dimensionless | MISO's load share, equation 5-9 |
| $c_i$ | Unit's energy offer | \$/MWh | Offer data |
| $g_i$, $\bar g_i$ | Generation and its upper bound | MW | Model variable |
| $d_i$ | Load at the bus | MW | Input |
| $F_k$, $\bar F$ | Constraint flow and limit | MW | Input |
| $C^{*}$ | Optimal total cost | \$/h | Model output |
| $R$ | Congestion rent | \$/h | Definition: "load pays more for energy than generation is paid to produce that energy", PJM IMM 2025, Section 11 |

For two buses, $S$ is straightforward. The line runs from A to B. With B as the reference, all of a 1 MW injection at A crosses the line, so $S_A=1$ and $S_B=0$. The formula gives $LMP_B=\lambda$ and $LMP_A=\lambda-\mu$, matching the Lagrangian.

There are two cases:

- **The line has spare capacity:** $\mu=0$, $LMP_A=LMP_B=\lambda$. Prices are equal.
- **The line is full and each bus has a unit operating between its output bounds:** $LMP_A=c_A$, $LMP_B=c_B$, $\mu=c_B-c_A$.

The second case is the smallest version of the general rule: $N$ binding constraints require $N+1$ marginal resources. PJM uses the same count for its solver (M11 §2.5.3.2). One constraint and two marginal units give two equations that determine $\lambda$ and $\mu$. In a three-bus network, $S$ takes fractional values; see `lmp-bilesenleri`.

$\mu$ is not unlimited. If the solver cannot control the flow, it violates the constraint and the penalty factor sets $\mu$. Markets handle this differently. The table gives the position on 2026-12-28:

| Market | Rule | Source |
|---|---|---|
| PJM | Default \$30,000/MWh in the day-ahead dispatch run; \$2,000/MWh in the day-ahead pricing run and in real time | M11 Rev. 138, §2.17, PDF p. 81 |
| NYISO | Six-step Transmission Shortage Cost curve for most constraints: \$200, \$350, \$600, \$1,500, \$2,500, \$4,000. Identified export-constrained facilities have two steps, \$100 and \$250 | MST §17.1.4 |
| MISO | Transmission Constraint Demand Curve with a Marginal Value Limit | BPM-002 §8.2.6.1 |
| ERCOT | Shadow price cap by constraint type in 2025: \$5,251/MW for base-case constraints, \$4,500 at 345 kV, \$3,500 at 138 kV, \$2,800 at 69 kV | ERCOT 2025 State of the Market, PDF p. 84 |

This parameter is disputed. PJM's market monitor argues that the \$30,000 versus \$2,000 split creates an inconsistency between the dispatch run and the pricing run (Q3 2026, §3, PDF p. 57). The same monitor says that reduced control limits unnecessarily trigger penalty factors. It puts the contribution of penalty factors at \$9.0 billion in the first nine months of 2026 (Q3 2026, §1, PDF p. 36). That is one party's estimate. This lesson's sources do not include PJM's response.

**How markets separate the LMP components:**

| Market | Identity | Reference | Congestion sign |
|---|---|---|---|
| PJM | `total_lmp = system_energy_price + congestion_price + marginal_loss_price` | Load-weighted, rather than a fixed location | Add the component |
| MISO | LMP = MEC + MCC + MLC | Fixed market load distribution. Day-ahead weights use fixed demand bids; real-time weights use the short-term forecast | Add the component |
| SPP | LMP = MEC + MLC + MCC | Distributed load bus; MEC by Balancing Authority area | Add the component |
| NYISO | $\gamma_i=\lambda_R+\gamma_{Li}+\gamma_{Ci}$ | Fixed bus: Marcy 345 kV | **Published sign is reversed:** LBMP = energy + losses − published congestion (NYISO LBMP deck, pp. 8, 32) |
| ISO-NE | LMP = Energy + Congestion + Marginal Loss | Load-weighted average of all nodal prices, rather than a fixed location. The energy component is a single value per hour | Add the component |
| ERCOT | `LMPs by Resource Nodes` reports only LMP | Not verified: ERCOT's protocols did not open | This report has no components |
| CAISO | LMP = MCE + MCC + MCL + MGHG (secondary source) | Not verified: CAISO's tariff did not open | Not verified |

Neither PJM Manual 11 nor the Operating Agreement explicitly writes out the shift-factor equation. PJM defines the components in words (OA Schedule 1, §2.5(c)). MISO, NYISO and SPP provide explicit equations. MISO calculates the identity in a different order in its two markets. In day-ahead, LMP is the shadow price and MCC is the residual (equation 5-10). In real time, MEC is the shadow price and LMP is the sum (equation 5-11). The published values satisfy the same identity.

To test why nodal pricing matters, consider a counterfactual design that leaves the network out of the price. It first finds a single price, then the operator removes any overload through redispatch. A transfer from bus $a$ to bus $b$ of $x$ MW removes an overload of $\Delta F$:

::: formul
$$x=\frac{\Delta F}{S_{a,k}-S_{b,k}},\qquad \text{Redispatch cost}=x\,\bigl(O^{up}_b-O^{dn}_a\bigr)$$
:::

| Term | Meaning | Unit | Definition source |
|---|---|---|---|
| $x$ | Generation shifted | MW | This lesson's thought experiment, not a tariff term |
| $\Delta F$ | Overload | MW | Same |
| $O^{up}_b$ | Up-offer of the unit at bus $b$ | \$/MWh | Same |
| $O^{dn}_a$ | Down-offer of the unit at bus $a$: the price it repays for each MWh it does not produce | \$/MWh | Same |

## Example

::: ornek
**These numbers are illustrative, not market data.** The rules come from the cited sources. Prices are dual values returned by scipy with HiGHS, rather than values assigned by hand. The example covers a single interval and excludes reserves and losses.

| Input | Value |
|---|---|
| G1 at bus A | \$25/MWh, 1,000 MW (assumed capacity) |
| G2 at bus B | \$60/MWh, 1,000 MW (assumed capacity) |
| Load | 800 MW, all at B |
| A-to-B line limit | 500 MW |
| Losses | None |

**Step 1. Ignore the network.** G1 produces 800 MW and G2 produces nothing. Both buses have a price of \$25. Load pays 800 × 25 = \$20,000 and generation receives \$20,000. Rent is 0.

**Step 2. Check the line.** Flow is 800 MW against a 500 MW limit. The overload $\Delta F$ = 300 MW. This dispatch is physically infeasible.

**Step 3. Solve with the limit.** The solver returns:

| Output | Value |
|---|---|
| G1 | 500 MW |
| G2 | 300 MW |
| Line flow | 500 MW |
| $\mu$ | \$35/MWh |
| $LMP_A$ | \$25/MWh |
| $LMP_B$ | \$60/MWh |

**Step 4. Test the prices.** A dual measures the cost of a small change. Solving the problem three more times gives:

| Change | Change in total cost | Quantity |
|---|---|---|
| Load at B +1 MW | +\$60 | $LMP_B$ |
| Load at A +1 MW | +\$25 | $LMP_A$ |
| Line limit +1 MW | −\$35 | $-\mu$ |

**Step 5. Follow the payments.**

| Item | Calculation | \$ |
|---|---|--:|
| Load pays | 800 × 60 | 48,000 |
| G1 receives | 500 × 25 | 12,500 |
| G2 receives | 300 × 60 | 18,000 |
| Total paid to generators | 12,500 + 18,000 | 30,500 |
| Congestion rent, payment difference | 48,000 − 30,500 | 17,500 |
| Congestion rent, $\mu F$ | 35 × 500 | 17,500 |
| Rent, $\sum LMP_i(d_i-g_i)$ | 25 × (0 − 500) + 60 × (800 − 300) | 17,500 |

All three methods give the same result. A 500 MW A-to-B FTR pays 500 × 35 = \$17,500. If load holds this FTR, its net cost is 48,000 − 17,500 = \$30,500, equal to production cost.

Rent depends on flow rather than where load sits. Split the same 800 MW into 200 at A and 600 at B. The solver dispatches G1 at 700 MW and G2 at 100 MW; prices stay the same. Load pays \$41,000, generators receive \$23,500, and rent is still \$17,500, or 35 × 500.

**Step 6. Separate the components.** The LMPs stay fixed, but the components depend on the reference. The reference-change formula gives this table:

| Reference weights (A, B) | $S_A$ | $S_B$ | $\lambda$ | $MCC_A$ | $MCC_B$ | $LMP_A$ | $LMP_B$ | $MCC_B-MCC_A$ |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| (1, 0) | 0 | −1 | 25.00 | 0.00 | +35.00 | 25 | 60 | 35 |
| (0, 1) | 1 | 0 | 60.00 | −35.00 | 0.00 | 25 | 60 | 35 |
| (0.5, 0.5) | 0.5 | −0.5 | 42.50 | −17.50 | +17.50 | 25 | 60 | 35 |
| (0.25, 0.75) | 0.75 | −0.25 | 51.25 | −26.25 | +8.75 | 25 | 60 | 35 |

**Step 7. Reach the same dispatch with a single price.** This is a thought experiment, not a market rule. The price is \$25 and G1 sells 800 MW. The operator removes the overload by redispatch: $x$ = 300 / (1 − 0) = 300 MW. G2 receives its \$60 up-offer, and G1 repays its down-offer for each MWh it does not produce. For simplicity, the down-offer is \$25.

| Item, \$ | Single price + redispatch | Nodal |
|---|--:|--:|
| Generation | G1 500, G2 300 | G1 500, G2 300 |
| Production cost | 30,500 | 30,500 |
| G1 net revenue | 800 × 25 − 300 × 25 = 12,500 | 500 × 25 = 12,500 |
| G2 net revenue | 300 × 60 = 18,000 | 300 × 60 = 18,000 |
| Energy bill | 800 × 25 = 20,000 | 800 × 60 = 48,000 |
| Redispatch cost | 300 × 35 = 10,500 | 0 |
| Congestion rent | 0 | 17,500 |
| Load's net cost | 30,500 | 30,500 |

The last row depends on two assumptions. In the left column, load pays all redispatch costs. In the right column, all rent returns to load through FTRs.

The physical dispatch and total cost are the same. The price signal changes. Under nodal pricing, everyone at B sees \$60, the actual cost of serving 1 MW of additional load there (Step 4). A single-price screen shows \$25 in the same hour, although the next MW at B cannot be produced for \$25. Nodal pricing puts the network into the price, rather than treating it as a later correction.

**Step 8. Where the price jumps.** Hold offers and the limit fixed and change load at B:

| Load, MW | G1 | G2 | $LMP_A$ | $LMP_B$ | $\mu$ |
|--:|--:|--:|--:|--:|--:|
| 300 | 300 | 0 | 25 | 25 | 0 |
| 499 | 499 | 0 | 25 | 25 | 0 |
| 501 | 500 | 1 | 25 | 60 | 35 |
| 800 | 500 | 300 | 25 | 60 | 35 |

A 2 MW increase in load causes a \$35 price jump. At exactly 500 MW, the dual is not unique. Cost has a left-hand slope of \$25 and a right-hand slope of \$60; any value in that range is valid. The solver reported \$60.

**Extension: the penalty factor.** Limit G2's capacity to 200 MW and set the penalty at \$2,000/MWh. At most 200 MW can be produced at B, so the remaining 600 MW must cross the line. Flow exceeds the limit by 100 MW. $\mu$ = \$2,000, $LMP_A$ = \$25, and $LMP_B$ = \$2,025. With a penalty of \$30,000, $LMP_B$ would be \$30,025. A parameter sets these prices; no unit offered them.
:::

::: dikkat
**Rent is not the cost of congestion.** The example contains two different amounts. The line limit increases production cost by 30,500 − 20,000 = \$10,500, or 35 × 300. Rent is \$17,500, or 35 × 500. Raising the limit to 600 MW reduces the cost difference to \$7,000 but raises rent to \$21,000. Check which amount a published dollar figure for "congestion" refers to.

**FTRs do not automatically return load's money.** The \$30,500 equality in Steps 5 and 7 assumes that load holds all the FTRs. In PJM, ARRs and self-scheduled FTRs offset 55.7% of congestion in the 2025/26 planning period and 72.8% in the first four months of 2026/27. An ARR (auction revenue right) passes FTR auction revenue to load. According to the monitor's 2025 report, financial participants hold 89.1% of PJM FTRs (PJM IMM, Q2 2026 §1 PDF p. 84; Q3 2026 §1 PDF p. 83; 2025 §13 PDF p. 5). PJM's monitor considers this level of offset inadequate.

**A down-offer is not production cost.** Step 7 assumes G1's down-offer is \$25. At \$20, redispatch would cost 300 × (60 − 20) = \$12,000. Physical production cost would remain \$30,500. G1 would pocket the \$1,500 difference, and load's net cost would be \$32,000. A correction outside the price gives the generator a margin absent from the price itself.

**The energy component is not a single US price.** $\lambda$ depends on the reference; Step 6 gave it four values between 25 and 60. An individual MCC also says little on its own. PJM's market monitor calls the components an "artificial deconstruction." The difference between nodes is what matters.

**A cheap unit reaching capacity does not separate prices.** If G1's capacity were 450 MW, flow would stay at 450 MW and the line would not bind. Both buses would be priced at \$60, with rent of 0. G1 would still earn a margin of 450 × 35 = \$15,750. That margin is different from congestion rent.
:::

## Where to find it in the data

::: veri
| System | Report or feed | Fields |
|---|---|---|
| PJM Data Miner 2 | `da_hrl_lmps`, for each `pnode_id` | `total_lmp_da`, `system_energy_price_da`, `congestion_price_da`, `marginal_loss_price_da` |
| PJM Data Miner 2 | `da_marginal_value`, `da_transconstraints` | Constraint data; field names were not read |
| ISO-NE | `WW_DALMP_ISO_YYYYMMDD.csv` | `Locational Marginal Price`, `Energy Component`, `Congestion Component`, `Marginal Loss Component` |
| MISO | `YYYYMMDD_da_expost_lmp.csv` | `Value` column: `LMP`, `MCC`, `MLC`. There is no MEC row: LMP − MCC − MLC |
| MISO | `YYYYMMDD_da_bc.xls` | Day-ahead binding constraints |
| SPP | `DA-LMP-SL-*.csv` | `LMP`, `MLC`, `MCC`, `MEC` |
| NYISO | `damlbmp` | `LBMP ($/MWHr)`, `Marginal Cost Losses ($/MWHr)`, `Marginal Cost Congestion ($/MWHr)` |
| ERCOT | `NP4-183-CD` DAM hourly LMP, `NP6-86-CD` SCED shadow price | `LMP`, `shadowPrice`, `constraintName` |
| CAISO | OASIS `PRC_LMP` | `MCE`, `MCC`, `MCL`, `MGHG` |

**Source note:** PJM, SPP, NYISO and CAISO field names come from gridstatus code, a secondary source. NYISO's reversed congestion sign was tested on EIA's copy of its zone prices. Day-ahead, congestion differed between zones by at least 5 cents in 9,312 hours from January 2024 to June 2025, and in all of them only the reversed sign gave every zone the same energy price. The same holds in 37,327 five-minute real-time intervals of 2025. The PJM API was not called because it requires a key. The ISO-NE and MISO files for 2026-11-01 were read again on 2026-12-28. ERCOT fields come from its own API schema.

**An actual reading: MISO day-ahead, 2026-11-01, HE1 (hour ending 1):**

| Hub | LMP | MCC | MLC | Derived MEC |
|---|--:|--:|--:|--:|
| INDIANA.HUB | 33.41 | 4.72 | 1.51 | 27.18 |
| ILLINOIS.HUB | 28.77 | 1.70 | −0.11 | 27.18 |
| MINN.HUB | 19.65 | −5.70 | −1.83 | 27.18 |
| ARKANSAS.HUB | 14.85 | −11.53 | −0.80 | 27.18 |

MEC was 27.18 at all 2,628 nodes. Like $\lambda$ in the example, it is common to every node in the actual file. Indiana minus Arkansas is 18.56: 16.25 from congestion and 2.31 from losses. This is the real-data counterpart of the last column in Step 6; the difference says more than the individual MCC values.

**Try it:** For the same hour, subtract `total_lmp_da` at one PJM node from the value at another. Compare this with the difference in `congestion_price_da`. The remainder is the difference in loss components.
:::
