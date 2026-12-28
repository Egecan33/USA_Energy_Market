---
id: ortak-optimizasyon
track: rezerv
title: "Co-optimization: how reserves enter LMP"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: [rezerv-kitlik]
source_metadata_lang: tr
sources:
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27 (yürürlük 2026-09-30)"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "4.3, 5.2, 5.2.1 ile 5.2.3, 5.2.5.1, 5.2.5.2"
  - title: "PJM Manual 11: Energy and Ancillary Services Market Operations, Rev. 138, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "2.2, 2.8, 2.9, 2.9.1, 3.6, 3.7.6, 4.3.3, 4.4.1, 4.4.5"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf"
    section: "2.5(a), 2.5.1(a)"
  - title: "PJM, Formation of Locational Marginal Pricing and its System Energy Component During Reserve Shortage Events (2023-03-07)"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/energy/real-time/reserve-shortage-pricing-paper.pdf"
    section: "s. 4-6, 3,700 dolarlık tavan"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "4.2, 6, 7, 19"
  - title: "Monitoring Analytics, PJM State of the Market Q3 2026, Section 3"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec3.pdf"
    section: "Kıtlık aralığı sayıları, Ocak-Eylül 2026, 3,700 dolarlık tavan"
  - title: "Monitoring Analytics, PJM State of the Market Q3 2026, Section 10"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec10.pdf"
    section: "Regulation Market, birlikte optimizasyon ve iki faz"
  - title: "ISO-NE Market Rule 1, Sections 1 to 12 (sayfa tarihi 2026-11-01)"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.7A(b), III.2.7A(c)"
  - title: "ISO-NE IMM Markets Primer (2025)"
    url: "https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf"
    section: "6.4.2, s. 54, participation payment principle"
  - title: "ISO-NE 2025 EMM Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf"
    section: "s. 52"
  - title: "NYISO Market Services Tariff, Rate Schedule 3 ve 4 (15.4 yürürlük 2026-09-16, ER25-2382-002)"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "15.3.5.3, 15.4.4.3, 15.4.5.1, 15.4.6.1"
  - title: "SPP Integrated Marketplace Protocols v121 (2026-11-03)"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "4.1.5(2)(a)"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 147, 160-162"
  - title: "ERCOT Nodal Protocols, Section 4 (2026-12-01)"
    url: "https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx"
    section: "4.4.12, s. 4-80 ile 4-84, ASDC ve AORDC"
  - title: "ERCOT Nodal Protocols, Section 6 (2026-12-01)"
    url: "https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx"
    section: "6.5.7.3(14)(d), fiyat tavanı"
  - title: "ERCOT 2026 Biennial Report on ORDC and ASDC (2026-11-04)"
    url: "https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf"
    section: "PDF s. 11, PUCT kararı 2026-08-20"
  - title: "FERC Order 825, 81 FR 42882 (2016-06-30)"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf"
    section: "Kıtlık fiyatı kuralı"
  - title: "18 CFR 35.28(g)(1)(iv)(A)"
    url: "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28"
    section: "(g)(1)(iv)(A)"
  - title: "MISO Market Reports, ASM MCP dosyaları (okuma 2026-12-28)"
    url: "https://docs.misoenergy.org/marketreports/20261030_asm_expost_damcp.csv"
    section: "MCP Type, HE 1 ile HE 24"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "/np4-188-cd/dam_clear_price_for_cap, /np6-332-cd, /np6-331-cd, /np4-212-cd"
  - title: "SPP Markets Public Data Guide and Samples v36 (2026-09-17)"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "DA-MCP ve RTBM-MCP dosyaları"
  - title: "gridstatus istemci kodu, pjm.py (ikincil kaynak, alan adları)"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/pjm.py"
    section: "reserve_market_results, da_reserve_market_results"
  - title: "gridstatus istemci kodu, ercot.py (ikincil kaynak, rapor numaraları)"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/ercot.py"
    section: "24891, 24893, 24898"
quiz:
  - q: "A unit sells both energy and reserve and is inside all of its limits. Its energy offer is $40, its reserve offer $3, and the LMP is $70. What is the reserve price in dollars?"
    choices: ["$3", "$30", "$33", "$70"]
    answer: 2
    why: "The reserve price is the reserve offer plus the energy margin given up: 3 + (70 - 40) = 33. $3 counts only the offer, and $30 forgets it. A unit selling both products must earn the same margin on either sale."
  - q: "The system is short of reserve and the reserve price sits on the $850 step. The next MW of energy comes from a unit with a $28 energy offer and a $1 reserve offer. That unit is not at its reserve limit. What is the LMP in dollars?"
    choices: ["$850", "$877", "$878", "$879"]
    answer: 1
    why: "One more MW of load pushes the unit to $28 of energy, saves $1 of reserve cost and leaves one more MW short at $850: 28 + 850 - 1 = 877. MISO's published $1,117 is the same calculation: 20 + 1,100 - 3."
  - q: "In Example 1 at D = 178, unit B gives 0 + (870 - 50) = 820, yet the reserve price is $850. Why the gap?"
    choices: ["The solver made a rounding error", "B is at its 20 MW reserve limit, so kappa in the formula is 30 dollars", "In a shortage the identity holds for no unit", "B's capacity constraint is not binding"]
    answer: 1
    why: "B is at its reserve limit and cannot sell more reserve. The $30 between the price and B's own margin is the shadow price of that limit: 850 - 0 - 820 = 30. For A, which is inside its limit, the identity closes: 0 + (870 - 20) = 850."
  - q: "In Example 1, D = 150. Unit A writes the $30 opportunity cost into its reserve offer, offering $30 instead of $0. What reserve price does the model clear?"
    choices: ["$30, because the price is already the opportunity cost", "$50, because it equals the LMP", "$60, because A's margin is added on top of the offer", "$0, because there is no shortage"]
    answer: 2
    why: "The optimization adds the forgone margin itself: 30 + (50 - 20) = 60. Opportunity cost written into the offer is counted twice. The right reserve offer is the real cost outside the energy margin."
  - q: "In MISO's published example the shadow prices are OR = 8, RS = 1 and RR = 0. No unit cleared Spinning Reserve. What is the Spinning MCP in dollars?"
    choices: ["$0, because the cleared quantity is zero", "$1", "$8", "$9"]
    answer: 3
    why: "The price comes from the constraints the product counts toward, not from the cleared quantity. Spin counts toward the Regulation plus Spin constraint and the total Operating Reserve constraint: 8 + 1 = 9. The zero quantity means cheap Regulation took Spin's place."
---

Co-optimization clears energy and reserves together in one mathematical problem. A MW of capacity can either produce energy or sit idle as reserve, not both at once, so the prices of the two products are tied. When reserves get scarce, their value enters the LMP and is added to the price of every MWh of energy. In MISO's published example nobody offers energy above $25, yet the LMP comes out at $1,117. Reserve scarcity is the cause, and this lesson traces the amount line by line. In the US this is now the standard design: ERCOT moved to real-time co-optimization on 2025-12-05. ERCOT's market monitor, in its 2025 report, calls the merits of the design incontrovertible and writes that every ISO has implemented it.

## How it works

**Terms.** An ISO or RTO is a regional grid and market operator. LMP (locational marginal price) is the cost of one more MWh of energy at a location. SCED (security-constrained economic dispatch) is the real-time dispatch optimization that runs every five minutes. MCP (market clearing price) is the clearing price of a reserve product; ERCOT calls the same price MCPC. A shadow price is the change in the objective function from relaxing a constraint by one unit.

In each interval the operator solves a single problem. It minimizes total cost, serves load and meets the reserve requirement. Each unit has one shared limit: energy plus reserve cannot exceed its capacity. One solution yields two prices. The shadow price of the load balance is the LMP. The shadow price of the reserve requirement is the MCP.

As load rises, the system passes through three states.

1. **Plenty of reserve.** Reserve comes cheaply from idle capacity. The MCP is the highest accepted reserve offer, often a few dollars.
2. **Opportunity cost.** Idle capacity shrinks. To get one more MW of reserve you have to pull a cheap unit back from energy and run an expensive one in its place. There is no shortage, but the MCP rises by the energy margin given up. Opportunity cost is the profit from the job not taken.
3. **Shortage.** Once load is served, reserve falls short. Here the market sets itself a limit: it states in advance the price up to which it will hold reserve. PJM calls this a **penalty factor**. MISO's curve is the ORDC (operating reserve demand curve), and ERCOT's is the ASDC (ancillary service demand curve). The MCP lands on a step of this curve. Because the next MW of load wipes out a MW of reserve, the same value passes into the LMP.

The result of the third state matters: a shortage is an energy event. Someone who never enters the reserve market still pays or earns the cost of the shortage through the LMP if they hold an energy position. The text of PJM Manual 11 §2.2 says where the shortage lands: the System Energy Price may include a portion of the penalty factors when reserves are short.

The price itself leaves the generator indifferent. A MW sold as energy and a MW held as reserve earn the same margin. MISO says so directly: in the co-optimized solution, offered cost and opportunity cost are recovered through clearing prices, so a separate opportunity cost calculation is unnecessary (BPM-002 §5.2). PJM Operating Agreement Schedule 1 §2.5(a) states the same link from the energy side: when the marginal MW comes from converting reserve into energy, the LMP takes into account the opportunity cost of that exchange.

With several reserve products, the products are nested. Regulation, the product that follows the operator's control signal within seconds, can stand in for Spinning Reserve. Spinning, the reserve that waits synchronized to the grid, can in turn stand in for Supplemental Reserve. ISO-NE's market monitor calls the rule the participation payment principle: a product is paid for every reserve constraint it helps fill.

**Effective dates, as of 2026-12-28:**

| Date | Market | Change |
|---|---|---|
| 2025-03-01 | ISO-NE | Day-Ahead Ancillary Services began. Four products are optimized together with energy, and the schedules settle like a call option on the real-time price |
| 2025-10-01 | PJM | Regulation redesign, phase 1: one signal and one product. Regulation was already optimized together with synchronized reserve and energy |
| 2025-12-05 | ERCOT | RTC+B (Real-Time Co-optimization plus Batteries) went live; the ORDC adder ended and ASDC replaced it. On 2026-08-20 the PUCT decided that the ASDCs need not stay tied to the old aggregate ORDC; ERCOT expects to propose changes in 2027 |
| 2026-12-01 | PJM | Regulation redesign, phase 2: two products, RegUp and RegDn, each with its own requirement and price |

## Calculation

One zone, one reserve product, a stepped shortage curve. Brackets show the shadow price of each constraint.

::: formul
$$
\min_{g,r,s}\ \sum_i c_i g_i+\sum_i \rho_i r_i+\sum_k V_k s_k
$$

$$
\sum_i g_i=D\ [\lambda],\qquad \sum_i r_i+\sum_k s_k\ge R\ [\mu]
$$

$$
g_i+r_i\le\bar P_i\ [\nu_i],\qquad r_i\le\bar r_i\ [\kappa_i],\qquad 0\le s_k\le w_k
$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $g_i$ | Energy output of unit $i$ | MW |
| $r_i$ | Reserve assignment of unit $i$ | MW |
| $s_k$ | Reserve left short on step $k$ of the curve | MW |
| $c_i$ | Energy offer | \$/MWh |
| $\rho_i$ | Reserve offer | \$/MW-hour |
| $V_k$ | Value of step $k$, the penalty factor | \$/MW-hour |
| $w_k$ | Width of step $k$ | MW |
| $D$ | Load | MW |
| $R$ | Reserve requirement | MW |
| $\bar P_i$ | Unit capacity | MW |
| $\bar r_i$ | Reserve limit, usually set by ramp | MW |
| $\lambda$ | Cost of one more MWh of load, here the LMP | \$/MWh |
| $\mu$ | Cost of one more MW of requirement, that is, the MCP | \$/MW-hour |
| $\nu_i$ | Value of one more MW of capacity at the unit | \$/MW-hour |
| $\kappa_i$ | Value of one more MW of reserve limit | \$/MW-hour |

The shadow prices of the constraints are derivatives of the objective. For a unit with $g_i>0$ and $r_i>0$ that is not at an energy bound, the stationarity conditions give:

::: formul
$$
\lambda=c_i+\nu_i,\qquad \mu=\rho_i+\nu_i+\kappa_i
$$

The capacity rent $\nu_i$ appears in both equations. Eliminate it:

$$
\boxed{\ \mu=\rho_i+(\lambda-c_i)+\kappa_i\ }\qquad\Longleftrightarrow\qquad\boxed{\ \lambda=c_i+\mu-\rho_i-\kappa_i\ }
$$

If a shortage step is partly used, that is, $0<s_k<w_k$, stationarity gives $\mu=V_k$. If the unit is not at its reserve limit, that is, $\kappa_i=0$:

$$
\lambda=c_i+V_k-\rho_i
$$
:::

This derivation is standard LP duality. No single tariff provision writes it in this form; the rule texts it rests on are in the table below. The formula says that the reserve price is the reserve offer plus the energy margin given up. In a shortage, the next MW of load adds $c_i$ of energy cost, saves $\rho_i$ of reserve cost and creates $V_k$ of reserve shortfall.

The curve can be written two ways with the same result. The form above charges a penalty on missing reserve. The lab writes the same curve as demand: minimize $\sum_i c_i g_i-\sum_k V_k x_k$, where $x_k$ is the reserve MW that is valued. We solved both forms in code, and at all three loads the LMP and MCP came out the same.

With several products, each product's price is the sum of the shadow prices of the constraints it counts toward. For MISO:

::: formul
$$
\mathrm{MCP}_{REG}=OR+RS+RR+GOR+GRS,\quad \mathrm{MCP}_{SPIN,G}=OR+RS+GOR+GRS,\quad \mathrm{MCP}_{SUPP,G}=OR+GOR
$$
:::

$OR$ is the shadow price of the total Operating Reserve constraint, $RS$ of the Regulating plus Spinning constraint, and $RR$ of the Regulating constraint. $GOR$ and $GRS$ are generation-based minimum constraints. All are in \$/MW-hour.

**How the markets differ:**

| Market | Price rule | Where opportunity cost sits | Rule |
|---|---|---|---|
| MISO | The shadow price sum above | Inside the MCP. A separate calculation is "unnecessary" | BPM-002 r27 §5.2, §5.2.3 |
| PJM | $\mathrm{SecRMCP}=\pi_{30}$, $\mathrm{NSRMCP}=\min(\pi_{30}+\pi_{PR},1{,}275)$, $\mathrm{SRMCP}=\min(\pi_{30}+\pi_{PR}+\pi_{SR},1{,}700)$. Steps of $850 and $300 | The price includes product substitution. The RegUp and RegDn prices account for the forgone profit. LOC (lost opportunity cost) credits also exist | M11 §3.6, §4.3.3, §4.4.5. M28 §4.2, §6, §7, §19 |
| NYISO | $P_{Spin}^{West}=SP_1+SP_2+SP_3$ | $SP$ is the shadow price of the 30-minute, 10-minute and spinning constraint, so it carries the forgone energy margin. Regulation suppliers may also get margin assurance and a bid cost guarantee | MST 15.4.5.1, 15.4.6.1, 15.3.5.3 |
| ISO-NE | $P_{TMNSR}=\pi_{10}+P_{TMOR}$, $P_{TMSR}=\pi_{Spin}+P_{TMNSR}$ | Outside shortage the price is the highest unit-specific opportunity cost: LMP minus the offer of the re-dispatched resource | Market Rule 1 III.2.7A(b) and (c) |
| SPP | The price of the short product carries into the higher products and the LMP. The text's example: a 50 MW Supplemental shortage at $1,100/MW shows up in the Spin and Regulation-Up MCPs and in the energy LMP | Inside the co-optimized solution | Protocols v121 §4.1.5(2)(a) |
| ERCOT | Since 2025-12-05, an MCPC per product in every SCED interval and sloped ASDCs. For a partly loaded unit, $\lambda=c_i+\mathrm{MCPC}_p-\rho_{ip}$ | Inside SCED | The curves and the cap are in Nodal Protocols 4.4.12 and 6.5.7.3(14)(d): system lambda and MCPC stop at VOLL. The formula is the standard form, not ERCOT's own wording, and holds before that cap |

CAISO's site does not open from our network, so CAISO is not in the table.

In PJM the energy component has its own ceiling. The caps of $1,275 and $1,700 in the table limit the price paid for reserve, not the LMP: the LMP takes the full sum of the shadow prices. M11 §2.9 says that during a reserve shortage the energy component can reach at most the $2,000 energy offer cap plus $1,700. The $1,700 is twice the first step:

::: formul
$$
\mathrm{LMP}^{energy}_{\max}=2{,}000+2\times 850=3{,}700\ \ \$/\text{MWh}
$$
:::

The ceiling does not include the congestion and loss components. PJM's 2023 paper calls it an administrative cap on the system energy price, and the IMM notes that it is applied to the result of the pricing run, outside the optimization. The lesson `ceza-faktorleri` works through the numbers.

::: dikkat
**The identity is for a unit inside its limits.** Use it only on a unit with $g_i>0$ and $r_i>0$, and do not drop the $\kappa_i$ term. If $r_i=0$, there is an inequality instead of an equality: $\mu\le\rho_i+\nu_i$. Nor does the $\lambda$ link hold for a unit producing no energy.
:::

::: dikkat
**Unit trap.** US documents often write reserve prices in \$/MWh. This is an hourly fee per MW, not energy produced. In a five-minute interval the payment is divided by 12. Example: a $300 price on 100 MW comes to $2,500 for one interval.
:::

::: dikkat
**What triggers shortage pricing is the pricing run, not conditions on the ground.** 18 CFR 35.28(g)(1)(iv)(A) requires shortage pricing for intervals in which a shortage of energy or reserves "is indicated during the pricing of resources for that interval". From January to September 2026, PJM had 3,342 five-minute intervals in which at least one real-time SCED solution was short. Only 345 intervals, on 36 days, received shortage pricing. That is 10.3% of the intervals with a short solution.
:::

## Example

::: ornek
**Example 1: three loads, two units.** The figures are for teaching, not market data. Only $850 and $300 are PJM's step values; the widths are made up. We solved it with the HiGHS solver and checked every price by re-solving the problem with one more MW.

| Unit | Energy offer | Capacity | Reserve limit | Reserve offer |
|---|---:|---:|---:|---:|
| A | $20 | 100 MW | 30 MW | $0 |
| B | $50 | 100 MW | 20 MW | $0 |

Reserve curve: the first 25 MW are worth $850, the next 10 MW $300. The full requirement is 35 MW.

**D = 150 MW. No shortage.**

1. Idle capacity: 200 - 150 = 50 MW. That is enough for 35 MW.
2. B gives its full 20 MW reserve limit, because B is expensive in energy. The remaining 15 MW come from A.
3. A's energy is 100 - 15 = 85 MW. B's energy is 150 - 85 = 65 MW.
4. The next MW of energy comes from B: LMP = $50.
5. One more MW of reserve has to come from A. A is pulled back from energy and B takes its place: 50 - 20 = **$30**. Every reserve offer is $0, yet the MCP is $30. This is pure opportunity cost.

**D = 170 MW. The 300 dollar step.**

1. Idle capacity: 200 - 170 = 30 MW. Reserve is 35 - 30 = 5 MW short.
2. B gives at most 80 MW of energy, because 20 MW of it stays in reserve. A: 90 MW of energy, 10 MW of reserve.
3. The shortfall lands on the $300 step: MCP = $300.
4. A serves the next MW of load: A's $20 plus the $300 value of the MW of reserve lost. LMP = 20 + 300 = **$320**.
5. Taking the same MW from B would cost 50 + 300 = $350. The solution picks A.

**D = 178 MW. The 850 dollar step.**

1. Idle capacity: 22 MW. Reserve is 13 MW short.
2. Dispatch: A 98 MW of energy, 2 MW of reserve. B 80 MW of energy, 20 MW of reserve.
3. Reserve is below 25 MW, so MCP = $850.
4. LMP = 20 + 850 = **$870**.

In a system where no energy offer exceeds $50, the price came out at $870. The $20 unit set it.

| D | $g_A$ | $g_B$ | $r_A$ | $r_B$ | LMP | MCP | $\nu_A$ | $\nu_B$ | $\kappa_B$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 150 | 85 | 65 | 15 | 20 | 50 | 30 | 30 | 0 | 30 |
| 170 | 90 | 80 | 10 | 20 | 320 | 300 | 300 | 270 | 30 |
| 178 | 98 | 80 | 2 | 20 | 870 | 850 | 850 | 820 | 30 |

**Identity check.** A is inside its limit, $\kappa_A=0$: for D = 170, $0+(320-20)=300$. B is at its reserve limit: $0+(320-50)=270$, which falls 30 short of the price. The shortfall is $\kappa_B=30$.

**Price regions as load is swept:**

| Load range | LMP | MCP | State |
|---|---:|---:|---|
| D ≤ 85 | 20 | 0 | Plenty of reserve, A marginal |
| 85 < D ≤ 165 | 50 | 30 | Opportunity cost |
| 165 < D ≤ 175 | 320 | 300 | Shortage, second step |
| 175 < D ≤ 180 | 870 | 850 | Shortage, first step, A marginal |
| 180 < D ≤ 200 | 900 | 850 | A's reserve is gone, B marginal: 50 + 850 |

Above 200 MW the model has no solution, because energy falls short too. In the real market MISO sets every LMP and MCP equal to VOLL (value of lost load) in that case.

**One hour of money flows.** Real settlement runs on five-minute intervals. Here we assume the interval lasts one hour and that load pays for reserves.

| D | Load's energy bill | Reserve payment | Total | Energy cost of production | Margin on one MW at A: energy, reserve |
|---:|---:|---:|---:|---:|---:|
| 150 | $7,500 | $1,050 | $8,550 | $4,950 | $30, $30 |
| 170 | $54,400 | $9,000 | $63,400 | $5,800 | $300, $300 |
| 178 | $154,860 | $18,700 | $173,560 | $5,960 | $850, $850 |

The last column shows the indifference: A's MW earns the same margin whichever product it is in. At D = 178 the load's energy bill is 26 times the energy cost of production. That gap is not cost; it is the scarcity signal.

**How much does separate clearing cost?** At the same D = 150, suppose reserves are fixed before energy at 30 MW on A and 5 MW on B. A can then produce at most 70 MW of energy, and B produces 80 MW. Energy cost is $5,400, against $4,950 in the co-optimized solution. The difference is **$450** an hour.
:::

::: dikkat
**Do not write opportunity cost into the offer.** The optimization adds the forgone margin itself. At D = 150, if A raises its reserve offer from $0 to $30, dispatch stays the same but the MCP rises from $30 to **$60**: 30 + (50 - 20). A's reserve revenue rises from $450 to $900. The opportunity cost written into the offer has been counted twice. A reserve offer should be the real cost outside the energy margin.
:::

::: ornek
**Example 2: five regimes, three units.** The figures are for teaching. A: 600 MW, energy $20, reserve $1, reserve limit 100 MW. B: 400 MW, $35, $2, 100 MW. C: 200 MW, $80, $3, 60 MW. The requirement is 150 MW. The first 50 MW of shortfall are worth $300, deeper shortfall $1,000. In this single-interval model C can hold reserve even at zero energy.

| Load | Energy A, B, C | Reserve A, B, C | Short | LMP | MCP | Regime |
|---:|---|---|---:|---:|---:|---|
| 700 | 600, 100, 0 | 0, 100, 50 | 0 | 35 | 3 | Plenty, price is C's offer |
| 950 | 600, 310, 40 | 0, 90, 60 | 0 | 80 | 47 | Opportunity cost: 2 + (80 - 35) |
| 1,060 | 600, 320, 140 | 0, 80, 60 | 10 | 333 | 300 | First step: 35 + 300 - 2 |
| 1,120 | 600, 380, 140 | 0, 20, 60 | 70 | 1,033 | 1,000 | Second step: 35 + 1,000 - 2 |
| 1,170 | 600, 400, 170 | 0, 0, 30 | 120 | 1,077 | 1,000 | Marginal unit now C: 80 + 1,000 - 3 |

Every LMP and MCP also came out the same when we re-solved the problem with one more MW and took the difference.

The 950 row is the heart of the lesson. There is no shortage and no unit offered reserve above $3, yet the MCP is $47. For the marginal reserve MW, B is pulled back from energy and the $80 unit C runs in its place. 95.7% of the $47 is energy margin given up. In a tight hour the reserve offer matters little; the energy offers decide the price.

**Boundary regimes.**

- Load 950, unit C: at its 60 MW reserve limit. $3+(80-80)=3$, against a price of 47. The difference is the shadow price of the limit: $\kappa_C=44$.
- Load 1,170, unit B: at its 400 MW capacity, with zero reserve. Its rent is $\nu_B=1{,}077-35=1{,}042$. The equality does not apply, because $r_B=0$. The inequality applies instead: $2+1{,}042=1{,}044\ge 1{,}000$. B does not want to sell reserve.
- Load 1,170, unit C: inside its limits. $3+(1{,}077-80)=1{,}000$, equal to the price.
:::

::: ornek
**Example 3: MISO's two published examples.** The inputs and the "published" results come from BPM-002 r27 §5.2.5.1 and §5.2.5.2. These are manual examples, not market data. We solved the same inputs with our own LP, and every price matched. In the second example G1 offers Spin and Supplemental at the same $3, so the split between the two is a tie; the table shows MISO's split, which costs the same.

*§5.2.5.1, no shortage.* G1 800 MW: energy $20, Regulation $4, Spin $5, Supplemental $6. G2 800 MW: $25, $11, $10, $9. G3 offline, 200 MW, Supplemental $8. Load 1,300 MW. Requirements: Regulation 50 MW, Regulation plus Spin 100 MW, Operating Reserve 150 MW.

| Quantity | Published | Solver |
|---|---:|---:|
| G1, G2 energy | 700, 600 | 700, 600 |
| G1 Regulation | 100 | 100 |
| G3 Supplemental | 50 | 50 |
| LMP | 25 | 25.00 |
| Regulation MCP | 9 | 9.00 |
| Spinning MCP | 9 | 9.00 |
| Supplemental MCP | 8 | 8.00 |

1. Shadow prices: $OR=8$, $RS=1$, $RR=0$.
2. Prices are sums of constraints: Regulation 8 + 1 + 0 = 9, Spin 8 + 1 = 9, Supplemental 8.
3. Identity: Regulation MCP $=4+(25-20)=9$.
4. G1's Regulation offer ($4) is cheaper than its Spin offer ($5). Regulation takes Spin's place and 100 MW clears. Cleared Spin is zero, but its price is still $9.

*§5.2.5.2, a 1,100 dollar shortage.* G1: $20, $4, $3, $3. G2: $25, $10, $9, no Supplemental offer. Load 1,475 MW, the same three requirements.

| Quantity | Published | Solver |
|---|---:|---:|
| G1, G2 energy | 675, 800 | 675, 800 |
| G1 Regulation, Spin, Supplemental | 50, 50, 25 | 50, 50, 25 |
| LMP | 1,117 | 1,117.00 |
| Regulation MCP | 1,101 | 1,101.00 |
| Spinning and Supplemental MCP | 1,100 | 1,100.00 |

1. Capacity is 1,600 MW and load 1,475 MW, leaving 125 MW idle. The requirement is 150 MW. The shortfall is 25 MW.
2. Shadow prices: $OR=1{,}100$, $RS=0$, $RR=1$.
3. One more MW of load: G1 energy +$20. G1 Supplemental drops by one MW, -$3. The shortfall grows by one MW, +$1,100.
4. Total: 20 - 3 + 1,100 = **$1,117**. This is exactly the formula $\lambda=c_i+V_k-\rho_i$.
5. Regulation: $4+(1{,}117-20)=1{,}101$. Spin: $3+(1{,}117-20)=1{,}100$. Every identity closes on G1.
6. G2 produces energy at full capacity; its rent is $1{,}117-25=1{,}092$.
:::

## Lab

Raise load from 150 MW to 178 MW and watch the LMP jump at the 165 and 175 MW thresholds.

{{lab:rezerv-kitlik}}

## Where to find it in the data

::: veri
**MISO.** CSV files with no login: `docs.misoenergy.org/marketreports/YYYYMMDD_asm_expost_damcp.csv` for day-ahead, `_asm_rtmcp_prelim.csv` and `_asm_rtmcp_final.csv` for real time. Each row has the node or zone, `MCP Type`, then `HE 1` through `HE 24` (hours in EST). Types: `GENREGMCP`, `GENSPINMCP`, `GENSUPPMCP`, `DEMREGMCP`, `DEMSPINMCP`, `DEMSUPPMCP`, `REGMILEAGEMCP` (real time only). Both real-time files carry the note "Not settlement quality data". The prelim file is removed after some weeks. The LMPs are in the same place: `_da_expost_lmp.csv`, `_rt_lmp_final.csv`.

Real data, 2026-10-30, MISO-wide, \$/MW-hour:

| Type | Day-ahead mean, min, max | Real-time final mean, min, max |
|---|---:|---:|
| `GENREGMCP` | 20.08, 17.16, 28.03 | 17.07, 12.57, 24.86 |
| `GENSPINMCP` | 2.82, 0.50, 7.00 | 1.16, 0.18, 3.85 |
| `GENSUPPMCP` | 0.26, 0.18, 1.35 | 0.16, 0.15, 0.17 |

The order of Regulation, Spin and Supplemental shows the nesting: a higher product never prices below a lower one.

**PJM.** Data Miner 2 feeds `reserve_market_results` and `da_reserve_market_results`. Fields `service`, `mcp`, `mcp_capped`, `as_req_mw`, `total_mw`, `as_mw`. The field names come from the gridstatus code, so they are a secondary source. For regulation, M11 §3.7.6 names the `ancillary_services_fivemin_hrl` feed. `api.pjm.com` requires an API key. On the LMP side, `rt_fivemin_hrl_lmps` and `da_hrl_lmps`, with energy, congestion and loss columns.

**ERCOT.** Day-ahead: NP4-188-CD, `/np4-188-cd/dam_clear_price_for_cap`, with the `ancillaryType` and `MCPC` fields. Real time: NP6-332-CD (report 24891) gives MCPC per SCED interval, NP6-331-CD (24898) the fifteen-minute version. Curves: NP4-212-CD (24893), columns `ASType`, `DemandCurvePoint`, `Quantity`, `Price`. LMP: NP6-788-CD. The five-digit report numbers and the curve columns come from the gridstatus code, a secondary source.

**ISO-NE.** `iso-ne.com/transform/csv/daasreservedata` for day-ahead clearing prices, `finalhourlyreserveprice` for the final real-time hourly price. No login is needed in a browser. A plain scripted download is refused (403 on 2026-12-28).

**NYISO.** The `damasp` and `rtasp` datasets (names from the gridstatus code, a secondary source; NYISO's site does not open from our network).

**SPP.** Portal pages `da-mcp` and `rtbm-mcp`, hourly and five-minute by reserve zone, columns `RegUP`, `RegDN`, `Spin`, `Supp`, `RampUP`, `RampDN`, `UncUP`. The columns come from the sample files in SPP's Public Data Guide; the portal itself does not open from our network.

**Shortage has no separate column in the LMP.** It lands in the energy component; in PJM it sits inside the System Energy Price. To see where it comes from, put the LMP next to the MCP for the same interval. No market publishes the capacity rent $\nu_i$. It can be recovered as $\lambda-c_i$ from unit offers, which are published with a lag.
:::
