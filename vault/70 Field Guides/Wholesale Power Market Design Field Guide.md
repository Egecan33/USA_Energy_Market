---
type: guide
title: Wholesale Power Market Design Field Guide
aliases: []
pillars: [wholesale-design]
tags: [pillar/wholesale-design]
status: solid
created: 2026-11-01
updated: 2026-12-28
as_of: 2026-11-01
sources: []
---

## The Short Version

- Every US [[Organized Wholesale Market|organized market]] clears at least twice. A day-ahead run fixes financial positions, a five-minute real-time dispatch moves the machines, and both price each node at the marginal cost of serving one more MW there ([PJM Manual 11, pp.12, 21-22](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)). [[California Independent System Operator|CAISO]] adds a 15-minute market between the two ([Order 825](https://www.govinfo.gov/content/pkg/FR-2016-06-30/html/2016-15196.htm)), and [[Electric Reliability Council of Texas|ERCOT]]'s [[Day-Ahead Market|day-ahead market]] is voluntary, with real-time prices settled in 15-minute intervals ([ERCOT IMM 2025 SOM, pp.27, 142](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).
- An [[Locational Marginal Pricing|LMP]] is a [[Shadow Price|shadow price]] from an optimization, so a line limit or [[Transmission Constraint Penalty Factor|penalty factor]] can set it as surely as a generator's offer. In January through June 2026 (H1 2026), transmission penalty factors **added $14.75/MWh, or $6.0 billion,** to [[PJM Interconnection|PJM]]'s real-time load cost on its monitor's accounting ([PJM IMM Q2 2026 §1, p.38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)).
- Real time settles only the deviation. A cleared day-ahead position is paid at the day-ahead price, and whatever differs from it settles at the real-time price ([ISO-NE IMM Market Primer, pp.35-36](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf)).
- Energy and reserves clear together, so scarcity shows up inside the energy price. Since ERCOT went live on 2025-12-05, its monitor says [[Real-Time Co-Optimization|real-time co-optimization]] "has been implemented by every [[Independent System Operator|ISO]] in North America" ([ERCOT IMM 2025 SOM, p.160](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).
- There is no single price cap. The figures $1,000, $2,000, $3,700, $5,000 and $10,000/MWh cap different things, and quoting one as "the cap" is usually wrong (see the cap table below).
- The rest of the design keeps that core honest and financeable. Virtual bids pull day-ahead prices toward expected real-time prices, [[Financial Transmission Right|financial transmission rights]] hand back [[Transmission Congestion|congestion]] money, [[Uplift|uplift]] covers commitment losses, and mitigation and monitors police offers.
- Load pays nearly all of it. PJM's total wholesale cost **reached $114.50/MWh in H1 2026, up 50.3%,** with energy at 63.5%, transmission 17.4% and capacity 17.1% ([PJM IMM Q2 2026 §1, p.5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)).
- Costs rose unevenly in 2025: about 48% to 67% in PJM, [[ISO New England|ISO-NE]] and [[Midcontinent Independent System Operator|MISO]] against about 14% in ERCOT and [[Southwest Power Pool|SPP]]. Definitions differ, and my reading is that supply surplus and the absence of a capacity price explain ERCOT's result more than design alone.
- Regions pay for reliability differently. ERCOT has no [[Capacity Market|capacity market]] and answers to the [[Public Utility Commission of Texas|Texas PUC]], ISO-NE puts its strongest shortage [[Signal Energy|signal]] in [[Pay-for-Performance]] (a rate [[Federal Energy Regulatory Commission|FERC]] let it cut to $3,500/MWh from 2026-09-01), and the West is splitting between [[Extended Day-Ahead Market|EDAM]] (live 2026-05-01) and [[Markets+]] (target October 2027).
- The policy fight has moved from "is LMP right?" to "who controls the parameters, and who pays for [[Large Load|large loads]]?" FERC's June 2026 [[Large Load Show-Cause Orders|show-cause orders]], its suspended acceptance of PJM's backstop, its rejection of PJM's [[Interim Resource Adequacy Service]] and the [[US Court of Appeals for the D.C. Circuit|D.C. Circuit]]'s *[[Michigan v. Department of Energy|Michigan v. DOE]]* ruling all landed within four months.
- Monitors disagree with each other, so "the monitor says" settles nothing. Name the monitor, the market and the year.
- The next hard dates are PJM's show-cause response on 2026-11-16 ([196 FERC ¶ 61,214](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf)), [[Bonneville Power Administration|BPA]]'s draft day-ahead decision, planned for early December and now due early in the new year ([BPA, read 2026-12-28](https://www.bpa.gov/learn-and-participate/projects/day-ahead-market)) and PJM's 2029/30 capacity auction on December 9 to 15 ([IMM Part A, 2026-10-30](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)).

## How It Actually Works

[[PJM Interconnection|PJM]] is the reference case here because its manual and monitor publish the most detail. Other [[Regional Transmission Organization|RTOs]] differ in clock times and labels more than in logic, but I did not extract their timelines, so the clock below is PJM's alone.

### The daily sequence in PJM

| When | Step | What happens |
|---|---|---|
| Until 11:00, day before | Bid and offer window | Participants submit energy and reserve offers, fixed and price-sensitive demand, [[Increment Offer\|increment offers]], [[Decrement Bid\|decrement bids]], [[Up-to Congestion Transaction\|Up-to Congestion]] transactions, demand reductions and interchange ([Manual 11, pp.12, 156](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)) |
| 11:00 to 13:30 | Day-ahead clearing | The engine sets hourly commitment and [[Locational Marginal Pricing\|LMPs]] that meet fixed demand, cleared price-sensitive demand and day-ahead reserve objectives at least total production cost ([Manual 11, p.23](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)) |
| Results until 14:15 | Rebidding window | Generators can revise offers until the real-time offer period closes. The window reopens at 18:30, typically after the [[Reliability Unit Commitment\|RAC run]], and stays open until 65 minutes before each operating hour ([Manual 11, p.21](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)) |
| After 14:15 | Reliability Assessment and Commitment run | A second commitment focused on reliability and on minimizing the startup and no-load cost of added units ([Manual 11, pp.21-23](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)) |
| Every 5 minutes, operating day | Real-time dispatch [[And Pricing\|and pricing]] | [[Security-Constrained Economic Dispatch\|SCED]] dispatches for a future target time and co-optimizes energy and reserves. A separate program, LPC, calculates LMPs and reserve clearing prices in a [[Pricing Run\|pricing run]] ([Manual 11, pp.21, 59](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)) |

[[FERC Order No. 825|FERC Order 825]] (2016) requires each RTO and [[Independent System Operator|ISO]] under [[Federal Energy Regulatory Commission|FERC]]'s jurisdiction to settle at the interval it dispatches and to trigger [[Scarcity Pricing|shortage pricing]] for any interval that shows a shortage of energy or [[Operating Reserve|operating reserves]] ([Order 825](https://www.govinfo.gov/content/pkg/FR-2016-06-30/html/2016-15196.htm)). [[Electric Reliability Council of Texas|ERCOT]] is outside that order. It dispatches every five minutes and still settles real-time energy in 15-minute intervals ([ERCOT IMM 2025 SOM, p.27](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

### An LMP is a shadow price

PJM defines the LMP at a bus as the sum of a [[System Energy Price|system energy price]], a [[Marginal Congestion Component|congestion price]] and a [[Marginal Loss Component|loss price]] ([Manual 11, pp.13, 22](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)). [[ISO New England|ISO-NE]] uses the same split ([ISO-NE Primer, p.22](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf)).

$$
\mathrm{LMP}_{n,t} = \lambda_t + \mathrm{MCC}_{n,t} + \mathrm{MLC}_{n,t}
$$

`LMP` is the price at node n in interval t. The first term, lambda, is the energy component, the same at every node and measured at a [[Reference Point|reference point]]. `MCC` is the congestion component and `MLC` the marginal loss component. All are in USD/MWh. With no [[Transmission Congestion|binding constraint]], LMPs match apart from losses. When a line reaches its limit, the congestion term separates nodes ([ISO-NE Primer, p.23](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf)).

$$
\mathrm{MCC}_{n,t} = -\sum_{k} \mathrm{[[Power Transfer Distribution Factor|PTDF]]}_{n,k}\,\mu_{k,t}
$$

Mu is the [[Shadow Price|shadow price]] of binding constraint k in USD/MWh. `PTDF` is the dimensionless share of a 1 MW injection at n, withdrawn at the reference point, that flows on k. This form is the textbook result of spot pricing theory ([Bohn, Caramanis and Schweppe 1984](https://doi.org/10.2307/2555444)), not a line from PJM's manual, and sign conventions vary by RTO. Moving the reference point shifts dollars between the energy and congestion components and leaves the LMP unchanged.

Those numbers come out of a clearing problem. A stylized single-interval version:

$$
\min_{g,\,r,\,v,\,s}\ \sum_i c_i\,g_i + \sum_k \mathrm{PF}_k\,v_k + \sum_j \mathrm{RPF}_j\,s_j
$$

$$
\text{s.t.}\quad \sum_i g_i = D\ [\lambda],\qquad F_k(g) \le \bar{F}_k + v_k\ [\mu_k],\qquad \sum_i r_{ij} + s_j \ge R_j\ [\pi_j],\qquad g_i + \sum_j r_{ij} \le G_i
$$

`g` is energy and `r` reserve in MW, `c` the offer in USD/MWh, `D` demand, `F` line flow against its limit, `R` a reserve requirement and `G` unit capacity, all in MW. `v` and `s` are the line overload and reserve shortfall in MW, and `PF` and `RPF` are penalty factors in USD/MWh. Bracketed terms are duals. Real engines add commitment, ramp limits, losses and contingencies. The logic survives: every price is assembled from duals, so any parameter in the problem can set it.

Transmission penalty factors are the sharpest case. They cap what the engine will spend to control a constraint. If it cannot control the flow, the constraint is violated and the [[Transmission Constraint Penalty Factor|penalty factor]] becomes its marginal value. PJM's default is $30,000/MWh in the day-ahead dispatch run and $2,000/MWh in the day-ahead pricing run and in real time ([Manual 11, p.81](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)). PJM's monitor says that split creates inconsistencies between pricing and cleared MW ([PJM IMM Q2 2026 §3, p.58](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)).

[[Fast-Start Pricing|Fast-start pricing]], live in PJM since 2021-09-01, adds a second real-time price. PJM now has a dispatch LMP (DLMP) and a pricing-run LMP (PLMP). In H1 2026 the PLMP averaged $72.54 against a DLMP of $67.22, a gap of $5.32/MWh ([PJM IMM Q2 2026 §1, pp.29, 38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)).

In published data, PJM's real-time feeds carry `total_lmp_rt`, `congestion_price_rt` and `marginal_loss_price_rt`, and where a feed omits energy, `system_energy_price_rt` is the remainder ([gridstatus pjm.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/pjm.py)). [[California Independent System Operator|CAISO]]'s columns are `MCE`, `MCC`, `MCL` and a greenhouse gas term, `MGHG` ([gridstatus caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py)).

### Two settlements

A day-ahead award is a financial position. Real time settles only the deviation from it.

$$
S_{n,t} = q^{\mathrm{DA}}_{n,t}\,\mathrm{LMP}^{\mathrm{DA}}_{n,t} + \left(q^{\mathrm{RT}}_{n,t} - q^{\mathrm{DA}}_{n,t}\right)\mathrm{LMP}^{\mathrm{RT}}_{n,t}
$$

`S` is the settlement in USD, positive for a receipt. `q` is energy in MWh, positive for injections and negative for withdrawals. ISO-NE's primer works it for load: a 100 MWh demand bid cleared at $50 owes $5,000, and delivering 125 MWh against that position adds 25 MWh at the $48 real-time price, a $1,200 charge ([ISO-NE Primer, pp.35-36](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf)).

### Reserves and co-optimization

[[Co-Optimization|Co-optimization]] schedules energy and reserves together and trades one against the other ([ERCOT IMM 2025 SOM, p.160](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). A MW held as reserve cannot also sell energy, so the reserve price carries the [[Inframarginal Rent|energy margin]] forgone. A product is paid for each reserve constraint it helps satisfy, which ISO-NE's monitor calls the [[Participation Payment Principle|participation payment principle]] ([ISO-NE Primer, p.54](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf)).

PJM's ancillary markets are [[Frequency Regulation|regulation]], [[Synchronized Reserve|synchronized reserve]], [[Primary Reserve|primary reserve]] and [[Thirty-Minute Reserve|30-minute reserve]]. Automatic governors supply [[Primary Frequency Response|primary frequency response]], and [[Black Start Service|black start]] is paid on formula or cost-of-service rates ([PJM IMM Q2 2026 §10, p.1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)). PJM has jointly optimized regulation with synchronized reserve and energy since 2025-10-01 ([§10, p.7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)). ISO-NE's [[Day-Ahead Ancillary Service|Day-Ahead Ancillary Services]] market, live since 2025-03-01, co-optimizes four products with energy, and its schedules settle as call options on energy at real-time prices ([ISO-NE EMM 2025, p.52](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)). CAISO's [[Day-Ahead Market]] Enhancements added [[Imbalance Reserve|imbalance reserve]] and [[Reliability Capacity|reliability capacity]] products, up and down, alongside [[Extended Day-Ahead Market|EDAM]] on 2026-05-01 ([Yes Energy, April 2026](https://www.yesenergy.com/blog/caisos-edam-and-dame-what-utilities-must-do-now); [Modo, April 2026](https://modoenergy.com/research/caiso-spp-extended-day-ahead-market-launch-edam-western-interconnection-markets-plus)).

When reserves run short, the reserve shadow price passes into energy.

$$
\mathrm{LMP}^{\mathrm{short}} = c^{\mathrm{marg}} + \sum_{j} \pi_j, \qquad \pi_j \le \mathrm{RPF}_j
$$

The first term is marginal energy cost and pi is the shadow price of reserve product j, both in USD/MWh. An [[Operating Reserve Demand Curve|operating reserve demand curve]] (ORDC) sets those values by reliability worth, so prices climb as reserves thin. Hogan's 2013 paper is the standard case for building the curve from first principles ([Hogan 2013](https://doi.org/10.5547/2160-5890.2.2.4)). PJM's penalty factor does double duty: it values deficient reserves and acts as a price cap above which clearing will not procure them. Step 1 is $850/MWh at the [[Reliability Requirement]], and step 2 is $300/MWh out to the requirement plus 190 MW plus additional reserves ([Manual 11, pp.126-127](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)).

| Market | Shortage mechanism | Level |
|---|---|---|
| PJM | Stepped ORDC plus [[Capacity Performance\|capacity Performance]] Assessment Intervals | $850 and $300 steps, synchronized reserve price capped at $1,700 ([Manual 11, pp.127, 137](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)) |
| [[Midcontinent Independent System Operator\|MISO]] | 10-minute reserve curves and emergency pricing, reformed September 2025 | [[Value of Lost Load\|Value of lost load]] $35,000/MWh, capped at $10,000/MWh for deep shortages ([MISO IMM 2025 SOM, p.10](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)) |
| ERCOT | [[Ancillary Service]] Demand Curves replaced the ORDC adder on 2025-12-05 | System Lambda and reserve prices stop at [[Value of Lost Load\|VOLL]], $5,000/MWh, or $2,000 once [[Peaker Net Margin\|peaker net margin]] passes $315/kW-yr ([ERCOT IMM 2025 SOM, p.125](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf); [Nodal Protocols §6.5.7.3(14)(d)](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), [§4.4.11.1(3)](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx)) |
| ISO-NE | Reserve constraint penalty factors plus [[Pay-for-Performance]] | Penalty factors of $50, $1,500, $1,000 and $250 ([Primer, p.54](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf)). PFP rate $3,500/MWh since 2026-09-01, cut from $9,337 ([196 FERC ¶ 61,172](https://www.iso-ne.com/static-assets/documents/100038/er26-3047-000.pdf)). The external monitor's "highest shortage pricing of any centrally-dispatched wholesale market" describes the old rate and predates the cut ([EMM 2025, p.9](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)) |
| NYISO | Ancillary service demand curves | $750 to $3,000/MWh even in deep shortages, against $4,000 to $12,000 in ISO-NE and PJM during small ones ([NYISO MMU 2025 SOM, p.23](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)). The $12,000 end was ISO-NE's old rate plus energy, so the gap has narrowed since 2026-09-01 |
| [[Southwest Power Pool\|SPP]] | Stepped demand curves | [[Contingency Reserve\|Contingency reserve]] three steps to $1,100/MW, regulation six steps to $600/MW ([SPP MMU 2025 SOM, p.106](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)) |
| CAISO | (unverified) | caiso.com did not resolve from this environment, including on the 2026-11-01 audit, so its rules could not be read |

### Which number caps what

| Figure | What it caps | Source |
|---|---|---|
| $1,000/MWh | [[Soft Offer Cap\|Soft cap]] on a resource's incremental energy offer. The limit is the higher of $1,000 or its verified cost-based offer | [Order 831](https://www.govinfo.gov/content/pkg/FR-2016-12-05/html/2016-28320.htm) |
| $2,000/MWh | [[Hard Offer Cap\|Hard cap]] on verified cost-based offers when calculating LMP. It caps the offer, not the price: FERC notes LMPs "may exceed $2,000/MWh due to losses and congestion" | [Order 831](https://www.govinfo.gov/content/pkg/FR-2016-12-05/html/2016-28320.htm) |
| $3,700/MWh | PJM's administrative cap on the energy component of LMP in a reserve shortage: the $2,000 offer cap plus $1,700 of reserve shadow prices. Congestion and losses sit on top of that, and its monitor says LMP "could exceed $3,700" in a prolonged [[Firm Load Shed\|load shed]] | [Manual 11, p.75](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf); [PJM IMM 2025 SOM, p.28](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf); [Q2 2026 §1, pp.36-37](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf) |
| $5,000/MWh | ERCOT's [[System-Wide Offer Cap\|cap]] on day-ahead offers, and its [[Value of Lost Load\|VOLL]], where System Lambda and reserve prices stop. Real-time offers are capped at $2,000 | [Nodal Protocols §4.4.11, p. 4-78](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx); [§6.5.7.3(14)(d)](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx) |
| $10,000/MWh | The top of MISO's shortage curve | [MISO IMM 2025 SOM, p.10](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf) |

The $2,000 figure caps what can set the LMP, not what can be recovered. A resource dispatched with verified costs above it can still receive a [[Uplift|make-whole payment]]. [[Potomac Economics]] asked FERC to bar that recovery too, and FERC declined ([Order 831](https://www.govinfo.gov/content/pkg/FR-2016-12-05/html/2016-28320.htm)). [[Winter Storm Fern]] made this real, when several MISO generators' marginal costs passed $2,000/MWh ([MISO IMM Winter 2026, p.2](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)).

### Virtual bids

A virtual position buys or sells day-ahead and closes at real time with no physical asset behind it. PJM's forms are increment offers, decrement bids and Up-to Congestion transactions ([PJM IMM 2025 SOM §3, p.3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf)), and UTC bids must fall within plus or minus $50/MWh ([Manual 11, p.26](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)).

$$
\Pi^{\mathrm{DEC}} = q\left(\mathrm{LMP}^{\mathrm{RT}} - \mathrm{LMP}^{\mathrm{DA}}\right) - u, \qquad \Pi^{\mathrm{INC}} = q\left(\mathrm{LMP}^{\mathrm{DA}} - \mathrm{LMP}^{\mathrm{RT}}\right) - u
$$

The result is profit in USD, `q` is cleared MWh, and `u` is fees and uplift charges in USD. Competition for those spreads is what pulls the day-ahead price toward expected real time. An unprofitable virtual can also be a tool. It can move day-ahead prices in favor of a related position such as an FTR, which is [[Cross-Product Manipulation|cross-product manipulation]] ([Lo Prete et al.](https://doi.org/10.1109/TPWRS.2018.2875624)).

### Congestion rights

[[Congestion Revenue|Congestion revenue]] is the gap between what load pays and what generators receive on the congestion component of LMP. Marginal loss surplus is a separate pot. [[Financial Transmission Right|FTRs]] entered PJM's design to offset congestion costs paid by load ([PJM IMM 2025 SOM §13, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec13.pdf)). PJM's monitor defines the product as the difference in day-ahead congestion prices across a contract path, times the FTR MW ([§13, p.3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec13.pdf)).

$$
\mathrm{FTR}_{t} = Q\left(\mathrm{MCC}^{\mathrm{DA}}_{\mathrm{sink},t} - \mathrm{MCC}^{\mathrm{DA}}_{\mathrm{source},t}\right)
$$

`Q` is the position in MW, and the payoff is USD per hour held. ERCOT's equivalent is the congestion revenue right, sold through a series of auctions ([ERCOT IMM 2025 SOM, p.12](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). The idea traces to Hogan's contract networks ([Hogan 1992](https://doi.org/10.1007/BF00133621)).

### Uplift

LMP is a marginal measure, and startup and no-load costs are lumpy, so a committed unit can follow instructions and still lose money. Uplift pays the difference.

$$
U = \max\left(0,\ C^{\mathrm{start}} + \sum_t \left(C^{\mathrm{noload}}_t + o_t\,q_t\right) - \sum_t \mathrm{LMP}_t\,q_t\right)
$$

`U` and the two commitment cost terms are in USD, `o` is the offer in USD/MWh and `q` is MWh. This is the bare idea; real tariffs net across segments and days. PJM's forms include operating reserve credits, [[Lost Opportunity Cost|lost opportunity cost]] credits, reactive services, synchronous condensing and black start ([PJM IMM Q2 2026 §4, p.1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf)). The label changes by region: [[Net Commitment Period Compensation|NCPC]] in ISO-NE, [[Bid Production Cost Guarantee|BPCG]] in NYISO, [[Revenue Sufficiency Guarantee|RSG]] and [[Day-Ahead Margin Assurance Payment|DAMAP]] in MISO, make-whole payments and [[Revenue Neutrality Uplift|revenue neutrality uplift]] in SPP ([ISO-NE EMM 2025, pp.18, 24](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf); [MISO IMM 2025 SOM, p.13](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf); [SPP MMU 2025 SOM, p.19](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)).

MISO's monitor gives the reason to watch it: uplift is hard to forecast and hedge, and it generally shows where market prices fail to capture system requirements ([MISO IMM 2025 SOM, p.13](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). [[FERC Order 844|Order 844]] (2018) requires monthly public reporting of uplift by zone and by resource and puts transmission penalty factors in tariffs ([Order 844](https://www.govinfo.gov/content/pkg/FR-2018-04-25/html/2018-08609.htm)).

### Mitigation and monitors

PJM uses a structural trigger. The [[Three Pivotal Supplier Test|three pivotal supplier test]] finds local market power, and units that fail are capped at competitive offers ([PJM IMM Q2 2026 §1, p.11](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). ISO-NE uses structure, conduct and impact tests. Its general threshold applies to pivotal suppliers, with a conduct threshold of the lower of $100/MWh and 300% and an impact threshold of the lower of $100/MWh and 200% ([ISO-NE Primer, p.80](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf)). ERCOT uses local mitigation plus Voluntary Mitigation Plans, and by the end of 2025 only [[Luminant]]'s remained ([ERCOT IMM 2025 SOM, p.135](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). Monitors prefer pivotal tests to concentration measures because concentration ignores load and reserve obligations ([ERCOT IMM 2025 SOM, p.136](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

[[FERC Order 719|Order 719]] (2008) requires RTOs to give monitors access to data, resources and personnel, and has the monitor, or the external monitor in a hybrid structure, report directly to the board ([Order 719](https://www.govinfo.gov/content/pkg/FR-2008-10-28/html/E8-25246.htm)). Monitors file with FERC at the same time as with the RTO ([ISO-NE IMM 2025 AMR, p.3](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf)).

### Worked example

The numbers are hypothetical, built for this guide from the rules above. I solved parts A to C as linear programs with HiGHS through SciPy on 2026-11-01, so the prices below are solver duals, not assertions.

**A. Day-ahead, two nodes.** G1 at node A offers $25/MWh and G2 at node B offers $60/MWh. Load of 800 MW sits at B, and the A to B line carries at most 500 MW. The solver dispatches G1 at 500 MW and G2 at 300 MW, with LMP at A of $25, LMP at B of $60, and a $35 shadow price on the line. With the reference at A, the price at B reads as energy $25 plus congestion $35.

| Flow | Calculation | USD |
|---|---|---:|
| Load pays | 800 × 60 | 48,000 |
| Generators receive | 500 × 25 + 300 × 60 | 30,500 |
| Congestion rent | 500 × 35 | 17,500 |
| A 500 MW A to B FTR pays | 500 × 35 | 17,500 |

If load holds the FTR, its net cost is $30,500, exactly production cost. That is the promise of the design.

**B. Real time, two settlements, a derate.** Load comes in at 850 MW, the line is derated to 450 MW, and G2 tops out at 350 MW, so G3 at B runs 50 MW at $90/MWh. The real-time LMP is $25 at A and $90 at B.

| Party | Day-ahead, USD | Real-time deviation, USD | Total, USD |
|---|---:|---:|---:|
| Load | -800 × 60 = -48,000 | -50 × 90 = -4,500 | -52,500 |
| G1 | +500 × 25 = +12,500 | -50 × 25 = -1,250 | +11,250 |
| G2 | +300 × 60 = +18,000 | +50 × 90 = +4,500 | +22,500 |
| G3 | 0 | +50 × 90 = +4,500 | +4,500 |

Load's average cost is $61.76/MWh. The RTO is left holding $14,250 against the $17,500 the FTR is owed. The $3,250 gap is [[Balancing Congestion|negative balancing congestion]], and it equals 50 MW of day-ahead flow bought back at the $65/MWh real-time spread. This is how an FTR hedge fails: operators cut a limit after day-ahead, and who absorbs the shortfall depends on the tariff. PJM's balancing congestion had the same sign in H1 2026, negative $389.3 million, though I did not decompose its causes ([PJM IMM Q2 2026 §1, p.83](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). A 50 MW decrement bid at B clearing at $60 and closing at $90 earns $1,500 gross, before uplift charges.

**C. Co-optimization and scarcity.** U1 is 500 MW at $30/MWh with up to 100 MW of reserve. U2 is 200 MW at $50/MWh with up to 50 MW of reserve. The reserve requirement is 100 MW, reserve offers are zero and the shortage penalty is $850/MWh.

| Load, MW | U1 energy / reserve, MW | U2 energy / reserve, MW | Short, MW | LMP, USD/MWh | Reserve price, USD/MWh |
|---:|---:|---:|---:|---:|---:|
| 500 | 450 / 50 | 50 / 50 | 0 | 50 | 20 |
| 590 | 450 / 50 | 140 / 50 | 0 | 50 | 20 |
| 640 | 490 / 10 | 150 / 50 | 40 | 880 | 850 |

At 500 and 590 MW the $20 reserve price is pure opportunity cost: moving 1 MW of reserve onto U1 pushes 1 MW of energy from the $30 unit to the $50 unit. Total capability is 700 MW, so at 600 MW energy plus the requirement exhausts it. Just above that load, the next MW of energy comes out of reserves and the LMP jumps from $50 to $880, which is $30 plus $850. At exactly 600 MW the dual is not unique, and the solver reports $50 and $20. This is why a reserve demand curve moves the energy price, and why ERCOT's fixed reserve hold before co-optimization could not make the trade.

**D. Uplift.** A [[Combustion Turbine|combustion turbine]] with a $10,000 [[Start-Up Cost|start cost]] runs 100 MW for four hours at an $80/MWh offer while the LMP is $70. Revenue is $28,000, as-offered cost is $42,000, and the $14,000 make-whole is recovered from other participants as uplift.

### Mapping to the Turkish market

The Turkish column rests on the DUY and [[Energy Exchange Istanbul|EPİAŞ]] documents. The mapping is my own reading, and the closest analog is rarely an exact one.

| US term | Turkish analog | The difference that matters |
|---|---|---|
| Day-ahead LMP | PTF | PTF maximizes surplus over hourly, block and flexible orders and yields one price unless inter-zone limits force zone prices ([EPİAŞ PTF method](https://www.epias.com.tr/wp-content/uploads/2025/03/Gun-Oncesi-Elektrik-Piyasasi-PTF-Belirleme-Yontemi.pdf); [DUY](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5)). LMP prices every node with the network in the model |
| Real-time LMP | SMF | SMF is a merit-order lookup by [[TEİAŞ]], hourly today and announced within four hours after the period under Art. 68 as amended by RG 33405. A 15-minute balancing settlement period is written into Art. 91 but cannot start before 2027-01-01 under Provisional Art. 40 ([DUY, consolidated](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5)). The US price is a dual from a five-minute dispatch run |
| Deviation settlement | Imbalance prices and KÜPST | US deviations settle at the real-time LMP with no multiplier. Turkish imbalance settles off PTF and SMF with Board-set coefficients k and l between 0 and 1 and unit prices V and B. Art. 110 defines SMF_N and SMF_P as the maximum and minimum of the 15-minute SMFs in the hour, and RG 33405 replaced its two formulas on 2026-10-19 ([DUY, consolidated](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5)). The formulas are images, so how those terms combine today is (unverified) |
| Scarcity pricing | None in the clearing | When supply and demand cannot balance at the price limit, hourly orders are curtailed ([EPİAŞ PTF method](https://www.epias.com.tr/wp-content/uploads/2025/03/Gun-Oncesi-Elektrik-Piyasasi-PTF-Belirleme-Yontemi.pdf)). A US engine instead pays a reserve shadow price |
| Make-whole uplift | Fark Tutarı | The Turkish side payment funds the gap between day-ahead purchase and sale totals caused by rounding and by block and flexible orders, and is charged to day-ahead participants ([Fark Tutarı Prosedürü, 2019](https://www.epias.com.tr/wp-content/uploads/2019/08/Fark-Tutar%C4%B1-Prosed%C3%BCr%C3%BC_v2_09.08.2019.docx)). US uplift covers commitment cost shortfalls |
| Virtual bids and FTRs | No direct analog found | With one price most hours there is no routine nodal spread to hedge or arbitrage |
| Unit-level awards | KGÜP and EAK at D-1, UEVM at M+1 | ERCOT's nearest disclosure carries a 60-day lag ([Yes Energy, 2026-07-23](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb); [EPİAŞ docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html)). Turkish unit data is much faster |

## Who Matters

Load pays almost everything through load-serving entities ([[Load-Serving Entity|LSEs]]). Everyone else fights over the terms.

| Market | Regulator | Monitor | Reliability money beyond energy |
|---|---|---|---|
| [[PJM Interconnection\|PJM]] | [[Federal Energy Regulatory Commission\|FERC]] | [[Monitoring Analytics]] | [[Capacity Market\|Capacity auction]] plus Performance Assessment Intervals |
| [[Midcontinent Independent System Operator\|MISO]] | FERC | [[Potomac Economics]] | Capacity auction with a sloped demand curve |
| [[Electric Reliability Council of Texas\|ERCOT]] | [[Public Utility Commission of Texas\|PUCT]] | Potomac Economics | No capacity market. Energy and ancillary prices, plus out-of-market programs its monitor criticizes: [[Firm Fuel\|Firm Fuel Supply]] Service, [[Emergency Response Service]] and Forward Capacity Procurement, NPRR 1315 ([ERCOT IMM 2025 SOM, p.20](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). The PUCT approved NPRR 1315 on 2026-07-09, and it has been in force since 2026-07-10 ([PUCT Report](https://www.ercot.com/files/docs/2026/07/13/1315NPRR-24-PUCT-Report-070926.docx), read 2026-12-28) |
| [[ISO New England\|ISO-NE]] | FERC | Internal monitor, with Potomac as external monitor | Capacity auction plus [[Pay-for-Performance]] |
| NYISO | FERC | Potomac Economics | Capacity demand curves |
| [[Southwest Power Pool\|SPP]] | FERC | Internal [[Independent Market Monitor\|Market Monitoring Unit]] | [[Resource Adequacy\|Resource adequacy requirement]] and [[Planning Reserve Margin\|planning reserve margin]] |
| [[California Independent System Operator\|CAISO]] | FERC | Internal Department of Market Monitoring | State resource adequacy programs |

Sources for the table: [PJM IMM 2025 SOM, p.3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf), [Potomac ERCOT page](https://www.potomaceconomics.com/markets-monitored/ercot/), [Potomac MISO page](https://www.potomaceconomics.com/markets-monitored/miso/), [EMM comments, p.1](https://www.potomaceconomics.com/wp-content/uploads/2026/08/EMM-Comments-on-DAAS-Reforms_8-06-2026.pdf), [RFF explainer](https://www.rff.org/publications/explainers/us-electricity-markets-101/), [SPP MMU 2025 SOM, p.26](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf) and [Modo, April 2026](https://modoenergy.com/research/caiso-spp-extended-day-ahead-market-launch-edam-western-interconnection-markets-plus). Potomac's reach across four of seven markets gives its comparisons unusual weight and also concentrates oversight in one firm.

| Player | Wants | How it shows up |
|---|---|---|
| LSEs and retail load | Hedgeable, low [[All-In Price\|all-in cost]] | [[Mon Power]]'s Oct. 6 complaint seeks to recoup $145 million the utility lost in Fern. PJM calls it "a fishing expedition without substance" and blames downed lines on Mon Power's own system ([Utility Dive, 2026-10-27](https://www.utilitydive.com/news/pjm-ferc-mon-power-winter-storm-fern-complaint/872855/); [RTO Insider, 2026-10-07](https://www.rtoinsider.com/147656-mon-power-complains-pjm-conservative-operations-cost-145m/)) |
| Generators | High, volatile, uncapped prices | In a single-price auction a supplier can profit on the rest of its portfolio by withholding, and forward prices track spot, so bilateral profits can rise too ([ERCOT IMM 2025 SOM, p.139](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). On capacity, [[Independent Power Producer\|IPPs]] focus on what the collar costs supply ([POWER, July 2026](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/)) |
| Wind suppliers | Less day-ahead exposure | They under-schedule by roughly 1,300 MW in MISO, which may reflect contracts and [[Revenue Sufficiency Guarantee\|RSG]] exposure, and virtual supply partly fills the gap ([MISO IMM 2025 SOM, p.14](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)) |
| Financial traders | Spreads | In MISO they earned $0.66/MWh on [[Virtual Bidding\|virtuals]] in 2025 against $0.06 for physical participants ([MISO IMM 2025 SOM, p.62](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). They hold 89.1% of current PJM [[Financial Transmission Right\|FTRs]] ([PJM IMM 2025 SOM §13, p.5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec13.pdf)) |
| Data centers | [[Speed to Power\|Speed to power]] | PJM's amended backstop would allocate cost to load serving entities based on Large [[Load Growth\|Load growth]] from the 2026 summer peak to the 2028/29 forecast ([PJM Inside Lines, 2026-10-29](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/)). PJM's monitor says they should "pay their own costs and cover their own risks" ([Q2 2026 §1, p.5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)) |
| [[Regional Transmission Organization\|RTOs]] | Reliability first | My inference: [[Firm Load Shed\|load shed]] is catastrophic for an RTO, while over-commitment shows up as socialized [[Uplift\|uplift]]. That asymmetry explains why [[Conservative Operations\|conservative operations]] keep recurring |
| FERC | Regulates every RTO but ERCOT | Five commissioners sat on the September and October 2026 orders: [[Laura Swett]] (Chairman), [[David Rosner]], [[Lindsay See]], [[Judy Chang]] and [[David LaCerte]] ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf); [197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf)) |
| Governors and states | Lower bills | Pennsylvania's governor credits the capacity cap with $18.2 billion saved to date and about $45 billion across four auctions, on his own arithmetic ([POWER, July 2026](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/)) |
| [[US Department of Energy\|DOE]] | Keep plants running | It has used [[Federal Power Act]] [[Federal Power Act Section 202(c)\|202(c)]] orders to do so ([RTO Insider, October 2026](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/)), and the [[US Court of Appeals for the D.C. Circuit\|D.C. Circuit]] has since read that power narrowly ([opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf); [ArentFox Schiff, 2026-09-16](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid)) |

Who pays whom, with the latest dated figure I could source:

| Flow | Payer to payee | Latest figure |
|---|---|---|
| Energy, day-ahead and real-time | LSEs and load to generators, through the RTO | PJM real-time load cost $41.1 billion in 2025 and $29.3 billion in H1 2026 ([IMM 2025, p.37](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf); [Q2 2026 §1, p.38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)) |
| [[Transmission Congestion\|Congestion]] | Load pays more than generators receive, and the gap funds FTR and ARR holders | PJM $3.17 billion in 2025 and $3.54 billion in H1 2026 ([IMM 2025, p.85](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf); [Q2 2026 §1, p.83](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)) |
| Uplift | Participant groups, by credit type, to committed resources | PJM $764.8 million in 2025 and $1,132.5 million in H1 2026 ([IMM 2025, p.39](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf); [Q2 2026 §1, p.40](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)) |
| [[Ancillary Service\|Ancillary services]] | Load to reserve and [[Frequency Regulation\|regulation]] providers | ERCOT $0.39/MWh of load in 2025, down 60% ([ERCOT IMM 2025 SOM, p.25](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)) |
| Capacity | LSEs to capacity sellers | PJM $14.9 billion for 2025/26 and $16.4 billion for 2028/29 ([IMM 2025, p.45](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf); [PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)) |
| Virtuals | Zero-sum against the spread, less fees and uplift | SPP $261 million gross and $123.3 million net in 2025 ([SPP MMU 2025 SOM, p.79](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)) |

## Where the Money Is

[[PJM Interconnection|PJM]] gives the cleanest view. Gross billings were $80.49 billion in 2025, up 55.7% from $51.71 billion in 2024 ([PJM IMM 2025 SOM, p.11](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf)). Total wholesale cost was $82.67/MWh in 2025 against $55.52 in 2024, and of the $27.15 rise, energy added $16.69, capacity $9.48 and transmission $0.80 ([IMM 2025, p.10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf)). The first half of 2026 was sharper still.

| PJM cost, USD/MWh | H1 2025 | H1 2026 | Change | Share of change |
|---|---:|---:|---:|---:|
| Energy | 49.21 | 72.68 | +23.47 | 61.2% |
| Capacity | 6.39 | 19.61 | +13.22 | 34.5% |
| Transmission | 18.82 | 19.88 | +1.06 | 2.8% |
| Ancillary and administration | 1.73 | 2.32 | +0.59 | 1.5% |
| Total | 76.16 | 114.50 | +38.34 | 100% |

Components come from the monitor's figure and sum to within a cent of its totals; the changes and shares are my arithmetic ([PJM IMM Q2 2026 §1, pp.5, 21](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). PJM's monitor says including [[Computational Load|data center load]] in the [[Capacity Market|capacity market]] alone raised H1 2026 total cost by $11.11/MWh, from $103.40 to $114.50, before any energy or transmission effect ([same report, p.5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). It attributes $6.3 billion, or 38%, of 2028/29 auction charges to data centers, and $29.4 billion of $63.6 billion over the last four auctions ([Utility Dive, 2026-07-20](https://www.utilitydive.com/news/pjm-data-centers-capacity-auction-imm-bowring/825626/)). That is one monitor's attribution, not a settled number.

| Pool | Size | Who captures it |
|---|---|---|
| Inframarginal energy rent | Part of PJM's $41.1 billion real-time load cost in 2025 | Generators with costs below the clearing price |
| Capacity | $16.4 billion for PJM 2028/29, about $29.7 billion without the collar ([POWER, July 2026](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/)) | Capacity sellers |
| [[Transmission Constraint Penalty Factor\|Penalty factor]] effect | $6.0 billion of PJM's H1 2026 real-time load cost, more than five times [[Uplift\|energy uplift]] ([Q2 2026 §1, p.38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)) | Whoever is paid the higher [[Locational Marginal Pricing\|LMP]] |
| [[Transmission Congestion\|Congestion]] | PJM $3.54 billion in H1 2026, and a US estimate above $17 billion for 2025, scaled from [[Regional Transmission Organization\|RTO]] data by [[Peak Demand\|peak load]] ([Grid Strategies](https://gridstrategiesllc.com/wp-content/uploads/Transmission-Congestion-for-2025-Final.pdf)) | ARR and FTR holders. [[Auction Revenue Right\|ARRs]] and [[Self-Scheduled FTR\|self-scheduled FTRs]] offset 55.7% in PJM's 2025/26 planning period ([Q2 2026 §1, p.84](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)) |
| Fast-start effect | $2.2 billion in PJM in H1 2026, by the monitor's [[Pricing Run\|PLMP]] minus DLMP method ([Q2 2026 §3, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)) | Sellers at the higher pricing-run LMP |
| Scarcity in [[Electric Reliability Council of Texas\|ERCOT]] | Almost nothing in 2025: the [[Operating Reserve Demand Curve\|ORDC]] added $0.02/MWh, the lowest since 2014 ([ERCOT IMM 2025 SOM, p.13](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)) | Flexible and peaking units, in years when it pays |

The lesson I take from this table is that the fastest-growing pools in 2025 and 2026 sit in places a newcomer tracking only LMP would miss: capacity, congestion and administrative parameters. [[ISO New England|ISO-NE]]'s 2025 stack shows the same [[Pattern Energy|pattern]] at smaller scale: $15.0 billion in wholesale cost, up 47.6%, of which energy was $9.9 billion, Regional Network Load $3.6 billion, capacity $1.2 billion, [[Ancillary Service|ancillary services]] $0.2 billion and [[Net Commitment Period Compensation|NCPC]] $0.04 billion ([ISO-NE IMM 2025 AMR, p.13](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf)).

Wholesale is only part of the bill. Across 2016 to 2025, ISO-NE market prices averaged 30% of the New England residential rate and default-service supply 44%. Default-service rates ran 16% above forward energy and capacity prices over that span and 26% above in 2023 to 2025, likely reflecting supplier risk premiums and tightly prescribed RFPs ([ISO-NE EMM 2025, p.33](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)).

## State of Play

Two freshness warnings. [[PJM Interconnection|PJM]] monitor data ends at June 2026, and the Q3 report was not posted as of 2026-11-01 ([IMM index](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026.shtml)). [[Midcontinent Independent System Operator|MISO]] monitor data ends with spring 2026 ([Potomac MISO page](https://www.potomaceconomics.com/markets-monitored/miso/)), and the [[Electric Reliability Council of Texas|ERCOT]] monitor's first read on [[Co-Optimization|co-optimization]] runs only through February 2026, so it is already more than six months old. Summer and early-fall 2026 price outcomes are thin here.

### Prices and costs

| Market | Period | Energy price | All-in or total | Gas context | Source |
|---|---|---|---|---|---|
| PJM | 2025 | RT load-weighted $50.73 (+50.4%), DA $50.70 (+50.0%) | $82.67/MWh, includes transmission | Fuel drove 58.5% of the RT rise | [IMM vol. 1, pp.10, 28](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf) |
| PJM | H1 2026 | RT $72.54 vs $51.75 (+40.2%), DA $74.25 vs $49.72 | $114.50/MWh | Fuel 34.9% of the RT rise | [IMM §1, pp.5, 29](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf) |
| MISO | 2025 | Energy +43% | About $53/MWh, +67%, includes capacity | [[Henry Hub]] +58% | [IMM, pp.7, 30](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf) |
| ERCOT | 2025 | $36.94 average, West zone $41.59 | $38/MWh, +13.8%, no [[Capacity Market\|capacity market]] | +61% | [IMM, pp.23, 25](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| [[Southwest Power Pool\|SPP]] | 2025 | DA $34.40 (+13%), RT $32.78 (+16%) | $33.85/MWh, +14% | [[Panhandle Eastern\|PEPL]] $2.97 (+50%) | [MMU, pp.14, 157](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf) |
| [[ISO New England\|ISO-NE]] | 2025 | Energy cost $9.9 billion (+76.7%) | $15.0 billion (+47.6%) | $6.27/[[Million British Thermal Units\|MMBtu]] (+105%) | [IMM AMR, pp.12-13](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf) |
| NYISO | 2025 | +66% to +79% by location | Not extracted | +60% to +112% | [MMU, p.9](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf) |
| [[California Independent System Operator\|CAISO]] | 2025 | Not read | Total wholesale cost -6%, or -24% adjusted for gas, per a search summary of the monitor's deck (unverified) | Not read | [DMM deck, 2026-06-30](https://www.caiso.com/documents/presentation-2025-annual-report-on-market-issues-and-performance-jun-30-2026.pdf) |

Do not rank markets from this table. The cost definitions differ: PJM's total includes transmission, MISO's all-in includes capacity, and ERCOT has no capacity price. I could not open the CAISO deck because caiso.com does not resolve from this environment, so treat that row as a pointer.

[[Energy Information Administration|EIA]]'s October 2026 outlook, with inputs finalized 2026-10-01, forecasts wholesale prices averaging $52/MWh across 11 hubs in 2026, 11% above 2025, then $49/MWh in 2027. PJM rises 41% and [[Mid-Columbia]] falls 23%, and EIA expects CAISO prices, at "historic lows" in 2026, to rise 19% to $30/MWh in 2027. Henry Hub averaged $7.72/MMBtu in January 2026, and EIA forecasts $3.16 for 2027 ([EIA STEO, October 2026, pp.4, 10-11](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)).

### PJM in H1 2026: penalty factors outran fuel

| Component of the $20.79/MWh rise in real-time [[Locational Marginal Pricing\|LMP]] | USD/MWh | Share |
|---|---:|---:|
| Transmission constraint penalty factors | 9.43 | 45.3% |
| Fuel | 7.26 | 34.9% |
| Markup and adders | 1.82 | 8.8% |
| Emissions | 1.06 | 5.1% |
| Scarcity | -1.24 | -6.0% |

Other items make up the remainder ([PJM IMM Q2 2026 §1, p.29](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). This is the most important fact in the current data. Penalty factors contributed $14.75/MWh, or $6.0 billion of the $29.3 billion real-time load cost, against $5.65/MWh and $4.58 billion for all of 2025 ([Q2 2026 §1, p.38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf); [IMM 2025, p.37](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf)). The monitor attributes this to PJM reducing line limits in [[Security-Constrained Economic Dispatch|SCED]] below actual limits, which happened in 89% of violated constraint intervals, by 5.2% on average. Restore the limits, hold everything else fixed, and it estimates the $14.75 falls to $0.06 ([§1, p.38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). Most of the cost fell during Fern, and a majority of real-time violations came from PJM reducing the [[Thermal Limit|line rating]], on constraints including Bedington-Black Oak and BC/PEPCO Doubles ([§3, p.13](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)). That is one party's accounting, and I did not find PJM's response.

Total [[Transmission Congestion|congestion]] was $3,539.7 million in H1 2026 against $1,264.7 million a year earlier, ranging from $171.4 million in March to $1,205.7 million in January ([§1, p.83](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). PJM logged 102 shortage-priced intervals on 23 days, 40 of them in the cold weather including Fern, while at least one SCED solution showed a shortage in 2,330 intervals ([§1, p.29](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). For all of 2025 there were 147 intervals on 28 days, 79 of them in the June heat wave ([IMM 2025 §3, p.4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf)). The monitor still rates the energy market competitive for H1 2026 ([§1, p.40](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)).

Stress is no longer confined to peak seasons. PJM needed [[Demand Response|demand response]] and [[US Department of Energy|DOE]] orders in hot weather on Aug. 31 to Sept. 4 and Sept. 15 to 18 ([PJM Inside Lines](https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/)). On Oct. 12 to 14 it ran with more than 61,000 MW of generation out, more than two-thirds of it planned, in temperatures up to 20 degrees above normal, and it issued a [[Maximum Generation Emergency Alert|Maximum Generation Alert]] ([PJM, 2026-10-15](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/); [PJM Inside Lines](https://insidelines.pjm.com/pjm-extends-capacity-advisory-to-oct-14/); [PJM, FERC conference report](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/)).

### Winter Storm Fern, January 2026

In MISO, Midwest gas passed $66/MMBtu, several generators' marginal costs exceeded $2,000/MWh, mitigation ran five times more often than in any month of the past five years, and total [[Uplift|uplift]] was similar to [[Winter Storm Uri]] ([MISO IMM Winter 2026, p.2](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)). Real-time congestion for the winter passed $925 million ([pp.3-4](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)). Emergency pricing raised MISO South prices to nearly $1,200/MWh though the emergency was limited to the Midwest, and only 67% of the 7.7 GW of Load Modifying Resources cleared in the Midwest were available ([pp.8-9](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)).

PJM's monitor says [[Conservative Operations|conservative commitment]] raised uplift but that the results "vindicated PJM's strategy" compared with relying on performance incentives as in [[Winter Storm Elliott|Elliott]] ([PJM IMM Q2 2026 §4, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf)). NYISO's monitor is looking at fuel costs behind about $80 million in uplift (headline level) ([RTO Insider, 2026-08-03](https://www.rtoinsider.com/137920-nyiso-monitor-investigating-potential-market-manipulation-during-fern/)). In ERCOT, 42% of reliability commitments from December 5 through February fell in the storm week ([ERCOT IMM 2025 SOM, p.168](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

### ERCOT after RTC+B

[[Real-Time Co-Optimization|Real-time co-optimization]] went live on 2025-12-05. Day-ahead ancillary awards became financial positions and [[Virtual Ancillary Position|virtual ancillary]] trading began the next day ([ERCOT IMM 2025 SOM, pp.160-162](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). The monitor's early verdict is that it works largely as expected, with problems in demand curve formulation and duration constraints, especially for [[Non-Synchronized Reserve|Non-Spin]] ([p.160](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). [[Reliability Unit Commitment|RUC]] commitments fell 80% from the same period a year earlier ([p.168](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)), and ERCOT procured nearly 1,400 MW of Non-Spin above plan on average ([p.166](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

A vendor comparison of December to June, excluding Fern, shows hub-average SCED prices down 11.6% to $26.69 and day-ahead prices down 15.5% to $26.19 ([Yes Energy, 2026-07-23](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb)). It does not control for gas, load or storage additions, so it does not isolate the effect of the reform. I found no official figure for realized savings. Texas policy has meanwhile moved to [[Large Load|large loads]]. By 2026-08-03 ERCOT was evaluating 326 projects totaling about 205 GW in its [[Batch Zero]] study ([RTO Insider, August](https://www.rtoinsider.com/138215-ercot-begins-batch-zero-process-with-205-gw-of-load/)). That same day [[Greg Abbott|Governor Abbott]] directed an audit of [[Data Center|data center]] projects, and ERCOT said it would miss an August 7 Batch Zero deadline and seek a good-cause exception from the [[Public Utility Commission of Texas|PUCT]] ([Holland & Knight, 2026-08-11](https://www.hklaw.com/en/insights/publications/2026/08/texas-gov-abbott-directs-data-center-audit)). By 2026-09-23 [[RTO Insider]] reported he had "further tightened" what it calls a de facto moratorium on interconnections ([RTO Insider, September](https://www.rtoinsider.com/146155-abbott-puts-halt-more-approvals-large-loads/)). I did not confirm whether Batch Zero has resumed.

### MISO, ISO-NE and NYISO

MISO's shortage reforms took effect in September 2025, and winter 2026 saw two $10,000/MWh intervals. On 2026-02-26 a sharp [[Net Load Ramp|evening ramp]] plus the loss of two coal units produced an energy shortage that its look-ahead commitment did not perceive ([MISO IMM Winter 2026, p.5](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)). In spring 2026 energy prices fell 9% with gas, and MISO recorded 187 intervals of negative system-wide prices, which rarely occurred before ([MISO IMM Spring 2026, pp.2, 7](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2026-IMM-Quarterly-Report-Spring.pdf)). It reported two grid emergencies in September 2026 (summary level) ([RTO Insider, 2026-10-02](https://www.rtoinsider.com/147265-miso-rounds-out-sept-with-2-emergencies-cites-constraints-tlrs/)).

ISO-NE's [[Day-Ahead Ancillary Service|Day-Ahead Ancillary Services]] market cost $974 million in its first year on the internal monitor's estimate, 9% above the prior market ([EMM 2025, p.12](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)). ISO-NE filed reforms on 2026-07-16 in ER26-3176 ([EMM comments, pp.1-2](https://www.potomaceconomics.com/wp-content/uploads/2026/08/EMM-Comments-on-DAAS-Reforms_8-06-2026.pdf)), and [[Federal Energy Regulatory Commission|FERC]] approved changes (headline level) ([RTO Insider, 2026-09-15](https://www.rtoinsider.com/143651-ferc-approves-changes-iso-ne-day-ahead-ancillary-services/)). The bigger New England change is to [[Pay-for-Performance]]. FERC accepted a cut in the Capacity Performance Payment Rate from $9,337 to $3,500/MWh on 2026-08-31, effective 2026-09-01, rejecting FirstLight's argument that it should wait until 2028-06-01 ([196 FERC ¶ 61,172](https://www.iso-ne.com/static-assets/documents/100038/er26-3047-000.pdf)). Separately, FERC ordered the [[Balancing Ratio]] capped at 1.0 in January, and ISO-NE filed that compliance on 2026-07-21 asking for an October 1 effective date; I did not confirm the order on it ([compliance filing](https://www.iso-ne.com/static-assets/documents/100037/el25-106-000_compliance_filing.pdf)). NYISO plans Long Island reserve constraint pricing for 2028 with Dynamic Reserves ([NYISO MMU 2025 SOM, p.192](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)).

### SPP and the West

SPP's Integrated Marketplace expanded into the [[Western Interconnection]] on 2026-04-01, adding a West [[Balancing Authority|balancing area]] separated from the East by DC ties ([SPP MMU 2025 SOM, p.40](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)). Its monitor has since reported on energy emergency alerts in that area on three summer days (summary level) ([RTO Insider, 2026-10-28](https://www.rtoinsider.com/150020-report-examines-spp-energy-alerts-in-western-baa/)).

[[Extended Day-Ahead Market|EDAM]] went live on 2026-05-01 with [[PacifiCorp]] ([Utility Dive, 2026-05-07](https://www.utilitydive.com/news/edam-is-solid-and-stable-so-far-says-caiso/819579/)), and [[Portland General Electric]] joined on 2026-10-01 ([RTO Insider, 2026-10-01](https://www.rtoinsider.com/147173-pge-edam-entry-smooth-huge-opportunities/); [T&D World, 2026-10-02](https://www.tdworld.com/utility-business/news/55409407/pge-begins-operations-in-caiso-extended-day-ahead-market)). [[Los Angeles Department of Water and Power|LADWP]], [[Balancing Authority of Northern California|BANC]], Turlock and PNM are set for 2027 ([Utility Dive, 2026-08-18](https://www.utilitydive.com/news/caiso-load-balancing-edam-cpuc-staff-powerex/828142/)) and [[NV Energy]] for fall 2028 ([Utility Dive, 2026-04-06](https://www.utilitydive.com/news/nevada-puc-nv-energy-caiso-edam-day-ahead-market/816690/)). Six Cities' comments put EDAM's gross benefits at $11.38 million in its first two months ([Utility Dive, 2026-08-18](https://www.utilitydive.com/news/caiso-load-balancing-edam-cpuc-staff-powerex/828142/)), a small early number from one interested group. [[Markets+]] is in Phase Two, targeting October 2027 ([SPP Markets+ page](https://www.spp.org/western-services/marketsplus/)). The [[Regional Organization for Western Energy]] has chosen a board chair and is preparing to take over governance of CAISO's energy markets ([RTO Insider, 2026-10-23](https://www.rtoinsider.com/149235-rowe-elects-board-chair-moves-very-rapidly/)).

### Federal and PJM policy

| Date | Event | Source |
|---|---|---|
| 2026-06-18 | FERC issues [[Large Load Show-Cause Orders\|show-cause orders]] on large and [[Co-Location\|co-located load]] to all six jurisdictional [[Regional Transmission Organization\|RTOs]] and [[Independent System Operator\|ISOs]]. They change no tariff yet, and I found no final rule in [[Large Load Interconnection Rulemaking\|RM26-4]], though ferc.gov was unreachable and the latest record read is the August agenda, so that status is (unverified) | [Foley](https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/); [Unified Agenda](https://www.govinfo.gov/content/pkg/FR-2026-08-14/html/2026-16616.htm) |
| 2026-07-14 | PJM's 2028/29 auction clears at the $325.00/MW-day cap, with total procurement 6,831.3 MW below the [[Reliability Requirement\|reliability requirement]] and a $16.4 billion bill. PJM's no-collar simulation clears at $554.72, and at $776.69 in [[Commonwealth Edison\|ComEd]] | [PJM BRA report, pp.6-7, 20](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf); [POWER](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/) |
| 2026-08-31 | FERC accepts ISO-NE's cut in the Capacity Performance Payment Rate from $9,337 to $3,500/MWh, effective 2026-09-01 | [196 FERC ¶ 61,172](https://www.iso-ne.com/static-assets/documents/100038/er26-3047-000.pdf) |
| 2026-09-11 | [[US Court of Appeals for the D.C. Circuit\|D.C. Circuit]] vacates DOE's first [[J.H. Campbell Emergency Orders\|Campbell order]] in *[[Michigan v. Department of Energy\|Michigan v. DOE]]*, holding that [[Federal Power Act Section 202(c)\|202(c)]] applies to "a risk of substantial harm from inadequate electricity supply that calls for immediate action by DOE in particular, as opposed to by the states." Petitions on the extensions are [[Abeyance\|held in abeyance]], so the ruling did not itself vacate them. The sixth order runs through 2026-11-14 | [Opinion, pp.6-7, 25](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf); [Michigan AG rehearing request](https://www.energy.gov/documents/202-26-39-request-intervention-rehearing-and-stay-michigan-attorney-general-dana-nessel); [ArentFox Schiff](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid) |
| 2026-09-29 | FERC accepts PJM's [[Reliability Backstop Procurement]], a one-time procurement of new capacity, suspends it five months to 2027-02-28 subject to refund, and sets a [[Paper Hearing\|paper hearing]] and a [[Federal Power Act Section 206\|section 206]] proceeding | [196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf) |
| 2026-10-09 | FERC accepts PJM's Large Load definition and registry and rejects the rest of the filing, including the [[Interim Resource Adequacy Service]] and [[Bring Your Own New Capacity]] rules, as either outside its authority or not shown to be [[Just and Reasonable Standard\|just and reasonable]] | [197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf) |
| Reported 2026-10-26 | FERC approves new penalties for MISO demand response that fails to show up, docket ER26-1882 (summary level, order date not read) | [RTO Insider](https://www.rtoinsider.com/149777-ferc-approves-new-rules-penalties-demand-response-miso/) |
| 2026-10-29 | PJM announces amendments on backstop cost allocation, [[Load-Serving Entity\|LSE]] credit and LSE exit, aiming to start 2027-03-01. Filed 2026-11-09 as ER27-454 | [PJM Inside Lines](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/); [PJM answer, 2026-12-22, p.1](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf) |

The backstop aims at the 6,831 MW shortfall, adjusted down for qualifying new capacity ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)). PJM's capacity cap for 2029/30 is $337.83/MW-day and its floor $181.91, against a reliability requirement of 158,712 MW ([PJM planning parameters](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf)). Maryland's [[Consumer Advocate|People's Counsel]] has asked PJM to act against excessive prices, arguing the December target may exceed need once the 2027 [[Long-Term Load Forecast|load forecast]] lands, and cites [[Exelon]]'s cut in "high probability" projects from 18 GW to 11 GW ([Maryland OPC letter, 2026-08-28](https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260828-md-office-of-peoples-counsel-letter-re-base-residual-auction-for-20292030.pdf)).

### What I could not confirm

WebSearch ran out partway through this work and again during the 2026-11-01 audit, and ferc.gov and caiso.com were unreachable, so several items remain open. CAISO's bid caps were read on 2026-12-28: $1,000 soft and $2,000 hard, with a lowest bid of -$150 ([tariff Appendix A, PDF pp. 206 and 102](https://www.caiso.com/documents/appendix-a-master-definition-supplement-as-of-may-29-2026.pdf); [Section 39, PDF p. 5](https://www.caiso.com/documents/section-39-market-power-mitigation-procedures-as-of-may-1-2026.pdf)). Its scarcity curve, convergence bid rules and [[Bid Cost Recovery|bid cost recovery]] are unread. FERC's 2026 State of the Markets report is unread. FERC orders cited above were read from PJM's and ISO-NE's copies, and other FERC actions rest on trade press. RTO Insider items are headline or summary level because the articles are paywalled. ERCOT's staff response to its monitor is unread because ercot.com refused automated reads. Generator-level hedge ratios and spot exposure are not covered.

SPP's two 2025 figures reconcile on a closer read: $290 million is total [[Revenue Neutrality Uplift|revenue neutrality uplift]], and $360 million is its revenue inadequacy components alone ([SPP MMU 2025 SOM, pp.15, 19-20](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)).

## Live Debates

[[PJM Interconnection|PJM]]'s monitor put much of this section in one sentence: PJM "has pursued a range of arbitrary mechanisms for raising prices, from extreme ORDCs, to [[Fast-Start Pricing|fast start pricing]], to unsupported increases in reserve requirements, to transmission constraint penalty factors, to PJM's version of [[Effective Load Carrying Capability|ELCC]], to modified [[Capacity Market|capacity market]] demand curves that artificially reduce the [[Net Energy for Load|net energy]] market revenue offset" ([PJM IMM Q2 2026 §1, p.6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). Other monitors and PJM itself would contest much of that list. The fight has moved from [[Locational Marginal Pricing|LMP]] itself to who controls the parameters.

### How much should shortage pricing pay?

[[Midcontinent Independent System Operator|MISO]]'s monitor makes the case for more: shortage prices give flexible resources essential incentives and revenue and reduce reliance on capacity revenue ([MISO IMM 2025 SOM, pp.10, 13](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). NYISO's monitor says New York's prices are too low to encourage reliability actions and hurt it during regional tightness, with capacity demand curve reductions offsetting the consumer cost ([NYISO MMU 2025 SOM, p.193](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)). Against that, PJM's monitor argues higher administrative prices reward inflexible units too ([PJM IMM 2025 SOM §3, p.12](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf)), and [[ISO New England|ISO-NE]]'s external monitor says [[Pay-for-Performance]] creates outsized risk from modest shortages and should scale with shortage size, capped at a reasonable [[Value of Lost Load|VOLL]] ([EMM 2025, p.9](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)). This argument has already moved the rule: the flat $3,500 rate [[Federal Energy Regulatory Commission|FERC]] accepted for September 2026 is lower, and the monitor says it only partly answers the recommendation because it still does not scale with shortage depth ([EMM 2025, p.15](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)).

The theory is unsettled as well. [[Paul Joskow|Joskow]] doubts current designs give good long-term signals at high renewable shares ([Joskow 2019](https://doi.org/10.1093/oxrep/grz001)), Hogan says zero-marginal-cost supply does not change the fundamentals ([Hogan 2022](https://doi.org/10.1007/s40518-021-00200-9)), and Brown et al. argue much of the "energy-only breakdown" result comes from modeling demand as inelastic ([Brown et al. 2025](https://doi.org/10.1016/j.eneco.2025.108483)). My read: this is partly accounting. Where capacity prices net out energy revenue, moving dollars into scarcity changes who is paid and when more than it changes the total.

### Are control limits prudence or price-raising?

This may be the largest debate in dollars and is the least resolved in what I read. PJM's monitor says discretionary reductions of control limits needlessly trigger penalty factors, added $6.0 billion in H1 2026, and should stop ([PJM IMM Q2 2026 §1, p.38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). MISO's monitor offers a design fix: a 10-step [[Transmission Constraint Demand Curve]] would have managed the September 2025 South emergency at much lower cost ([MISO IMM 2025 SOM, p.9](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). PJM's own defense was not found. Its manual frames penalty factors as limiting what the engine will spend to control a constraint ([Manual 11, p.81](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)), and an operator would say a tighter limit in a storm is reliability margin. My read: a stepped curve beats a single $2,000 cliff either way, and Q3 data will show whether this is a regime or a Fern artifact.

### Does fast-start pricing help?

Against: PJM's monitor says it disconnects pricing from dispatch, cost an estimated $2.2 billion in H1 2026 and creates more reliance on [[Uplift|uplift]], not less ([Q2 2026 §3, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf); [§4, p.1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf)). NYISO's monitor recommends eliminating offline fast-start pricing ([NYISO MMU 2025 SOM, p.23](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)), and ISO-NE's says its logic can overstate prices ([EMM 2025, p.14](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)). For: MISO's monitor says [[Extended Locational Marginal Pricing|ELMP]] plays "a key role in achieving efficient [[Price Formation|price formation]]" by letting online fast-start peakers and emergency supply set prices, a $1.58/MWh effect in 2025, while conceding overstatement when large [[Load Modifying Resource|LMR]] quantities deploy ([MISO IMM 2025 SOM, p.13](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). Most of PJM's gap in H1 2026 came from fuel in fast-start no-load offers during Fern ([Q2 2026 §1, p.38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)), so one storm drives that $2.2 billion.

### Conservative operations: prudence or cost shift?

MISO's monitor estimates $41 million of avoidable uplift from manually raised uncertainty factors ([MISO IMM Winter 2026, p.8](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)), and [[Mon Power]] puts its Fern cost at $145 million ([RTO Insider](https://www.rtoinsider.com/147656-mon-power-complains-pjm-conservative-operations-cost-145m/)), though PJM says downed lines on Mon Power's own system were the main driver of the price differences it faced ([Utility Dive, 2026-10-27](https://www.utilitydive.com/news/pjm-ferc-mon-power-winter-storm-fern-complaint/872855/)). PJM's monitor takes the other side and says the approach beat relying on Performance Assessment Intervals ([Q2 2026 §4, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf)). MISO's monitor also praised raised reserve requirements in [[Winter Storm Enzo]], at just $2.6 million of uplift ([MISO IMM 2025 SOM, p.9](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). So the answer turns on dose, and on who pays. A $41 million overreach on a storm that size is cheap insurance unless you are the one charged for it.

### Is ERCOT's energy-only signal being suppressed?

[[Electric Reliability Council of Texas|ERCOT]]'s monitor says the ancillary methodology raises requirements to more than double what a reasonable [[Mandatory Reliability Standard|reliability standard]] needs, including 2 GW with virtually no reliability value, and that the demand curves make it "virtually impossible" to produce substantial shortage revenue ([ERCOT IMM 2025 SOM, pp.14, 20](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). The same monitor calls low [[Generator Net Revenue|net revenue]] years normal and no threat to adequacy ([p.119](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). [[Peaker Net Margin|Peaker net margin]] was almost $79/kW in 2025, against a $140/kW-yr planning [[Cost of New Entry|CONE]] ([p.119](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). The share of top-quartile [[Net Load|net load]] hours with a [[Pivotal Supplier|pivotal supplier]] fell from over 90% in 2022 to 35% in 2025 ([pp.18, 135](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). ERCOT staff did answer the monitor, with preliminary comments in June and a fuller response at the September board, but ercot.com refused automated reads, so the substance is unread here ([September response](https://www.ercot.com/files/docs/2026/09/07/11.1-ERCOT-Staff-Response-to-IMM-2025-State-of-the-Market-Report.pdf)). The board also approved [[Ancillary Service|ancillary service]] changes in September (headline level) ([RTO Insider, 2026-09-23](https://www.rtoinsider.com/146155-abbott-puts-halt-more-approvals-large-loads/)).

### Are virtuals useful or rent-seeking?

The evidence favors keeping them. After California introduced financial trading, day-ahead prices better reflected real time and operating costs and fuel use fell on days when nonconvexities mattered ([Jha and Wolak](https://doi.org/10.1257/pol.20200234)). More financial trading reduced generators' market power and raised consumer surplus ([Mercadal 2022](https://doi.org/10.1257/mic.20190276)). In MISO in 2025, 57% of transactions enhanced efficiency, and the same table shows profits from unmodeled constraints and loss factors that the monitor labels rent-seeking ([MISO IMM 2025 SOM, p.63](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). PJM's monitor wants to restrict bidding at nodes that allow profit from modeling issues ([Q2 2026 §1, p.36](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). With market power, full arbitrage is not always welfare-enhancing, though that evidence is Iberian ([Ito and Reguant 2016](https://doi.org/10.1257/aer.20141529)). My read: restrict them where the model is wrong, and fix the model.

| 2025 | Virtual load, share / average profit | Virtual supply, share / average profit | Uplift rate, USD/MWh |
|---|---:|---:|---:|
| ISO-NE | 4.5% / -3.19 | 8.0% / 2.67 | 0.63 |
| NYISO | 6.1% / 3.39 | 7.7% / 1.25 | under 0.10 |
| MISO | 15.5% / -0.30 | 15.5% / 1.49 | 0.16 |

Source: [ISO-NE EMM 2025, Table 2, p.24](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf). That report says over-allocating [[Net Commitment Period Compensation|NCPC]] to deviations suppresses virtual activity in New England.

### Is mitigation too weak or too strong?

Three suppliers were jointly pivotal on 95.3% of PJM day-ahead days in 2025, against 49.5% in 2024, with no aggregate mitigation rule ([PJM IMM 2025 SOM §3, pp.1, 4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf)). ERCOT's monitor wants a system-level provision given [[Load Growth|load growth]] ([ERCOT IMM 2025 SOM, p.135](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). Yet realized markups are small: PJM's unadjusted real-time markup was negative $0.16/MWh in 2025 ([IMM 2025, p.30](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf)) and MISO's [[Price-Cost Markup|price-cost markup]] was -1% ([MISO IMM 2025 SOM, p.10](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). ISO-NE's external monitor finds ancillary mitigation firing more often than expected, frequently at low to moderate load ([EMM 2025, p.12](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)). Today's competitive outcomes coexist with rising structural exposure. I would watch the second number, since load growth moves it faster than rules change.

### Did ISO-NE's Day-Ahead Ancillary Services market cost consumers?

The internal monitor says $974 million, 9% above the prior market, with about a quarter from participation and offers ([EMM 2025, p.12](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)). The external monitor says that overstates the consumer effect because the revenue enters the [[Net Cost of New Entry|net CONE]] offset and lowers capacity prices, calls the market "highly beneficial" overall, and still supports the reforms ([EMM comments, p.2](https://www.potomaceconomics.com/wp-content/uploads/2026/08/EMM-Comments-on-DAAS-Reforms_8-06-2026.pdf)). Two monitors of one market, same data, different answers.

### West: one market or two?

Aurora found seams best practices could save up to $840 million a year across the West in one scenario (summary level) ([RTO Insider, 2026-10-08](https://www.rtoinsider.com/147728-new-aurora-report-analyzes-western-seams-impacts/)). [[Southwest Power Pool|SPP]] contends [[Markets+]] is the "proven path" for the West and for [[Bonneville Power Administration|BPA]], in a white paper aimed at heading off a pivot by BPA's own administrator (summary level) ([RTO Insider, 2026-10-14](https://www.rtoinsider.com/148398-markets-is-proven-path-for-west-bpa-spp-contends/)), while [[PacifiCorp]] says [[Extended Day-Ahead Market|EDAM]] is working ([RTO Insider, 2026-10-22](https://www.rtoinsider.com/148953-edam-market-is-working-pacificorp-pge/)). BPA chose Markets+ in 2025, but Administrator [[Travis Kavulla]], who joined on 2026-06-29, wrote on Sept. 3 that he was reviewing the choice ([Utility Dive, 2026-09-08](https://www.utilitydive.com/news/bpa-bonneville-markets-plus-caiso-edam-kavulla/829789/)). A split [[US Court of Appeals for the Ninth Circuit|9th Circuit]] panel then tossed a suit over BPA's decision for lack of standing, reasoning that Markets+ does not yet exist, and experts said that opens the door to EDAM (summary level) ([RTO Insider, 2026-10-23](https://www.rtoinsider.com/149626-9th-circ-denies-enviros-bid-to-reverse-bpas-dam-decision/); [RTO Insider, 2026-10-27](https://www.rtoinsider.com/149907-9th-circuit-decision-opens-door-bpa-join-edam-stakeholders-say/)). An opinion piece argues four of five inaugural [[Regional Organization for Western Energy|ROWE]] nominees have substantial California or [[California Independent System Operator|CAISO]] ties, though only its title is public, so that summary is (unverified) ([RTO Insider opinion, 2026-10-30](https://www.rtoinsider.com/150027-edam-skepticism-is-not-a-scare-its-a-record/)). BPA's December draft decides more of this than any study will.

### Who watches the watcher?

MISO has a third-party best practices review of its monitor under way, and its Advisory Committee wants a role in it ([RTO Insider, 2026-10-22](https://www.rtoinsider.com/149160-miso-advisory-committee-asks-for-role-imm-review/)). That article tags [[EY-Parthenon]], and an opinion piece says preliminary findings produced a disagreement, but only its title is public, so that is (unverified) ([RTO Insider opinion, 2026-09-29](https://www.rtoinsider.com/146949-miso-market-monitor-needs-a-record-the-public-can-trust/)). PJM's monitor writes that calls for another holistic market review are, for many, "merely a euphemism for raising prices" ([Q2 2026 §1, p.6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). FERC has held a technical conference on [[RTO Governance|PJM governance]] in AD26-7 ([IMM filings](https://www.monitoringanalytics.com/filings/2026.shtml)).

### Should new load be rationed by rule or by price?

PJM's monitor recommends a [[Load Interconnection Queue|load queue]], so that large new [[Data Center|data center]] loads are not added until adequate generation capacity exists to serve them, with an expedited path for those that bring their own new generation ([Q2 2026 §1, p.47](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). ERCOT's monitor proposes a [[Resource Adequacy|resource adequacy]] constraint in [[Large Load Interconnection|load interconnection]] that defers infeasible load to a later year ([ERCOT IMM 2025 SOM, p.19](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). PJM prefers to procure and allocate, pairing its backstop with cost allocation to [[Load-Serving Entity|LSEs]] based on Large Load growth ([PJM Inside Lines](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/)). The monitor objects that bilateral capacity contracting for [[Computational Load|data center load]] would restore market power ([Q2 2026 §1, p.5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). ERCOT's monitor warns that curtailable or self-supplied load may limit peak growth but still raises shoulder-hour load and prices, and that the gas system may bind it ([ERCOT IMM 2025 SOM, p.19](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). FERC's 2026-10-09 order limits the first path. It found that provisions of PJM's filing appeared to place obligations directly on retail customers and to "dictate which retail customers taking retail service will be curtailed" ([197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf)). My read: rationing by [[Regional Transmission Organization|RTO]] rule now has a jurisdictional problem that rationing by price does not.

## What Practitioners Watch

Ask five questions of any price or dollar figure: which market, which run, which weight, which period, and whose definition. [[PJM Interconnection|PJM]] alone has [[Pricing Run|PLMP]], DLMP, load-weighted and hub measures.

| Indicator | Latest read | What it signals |
|---|---|---|
| Gas forward strip and basis | Midwest gas above $66/[[Million British Thermal Units\|MMBtu]] in Fern ([MISO IMM Winter 2026, p.2](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)) | Gas units were 77.0% of PJM's real-time marginal units in 2025 ([IMM 2025, p.28](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf)) |
| Reserve tightness | [[Electric Reliability Council of Texas\|ERCOT]]'s PRC was below 6,500 MW for only 102 hours in 2025 ([ERCOT IMM 2025 SOM, p.47](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)) | The monitor says ERCOT could absorb more than 3 GW of new peak before shortage frequency reaches its 2016-2021 norm ([p.12](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)) |
| [[Net Load Ramp\|Evening net load ramp]] | [[Midcontinent Independent System Operator\|MISO]]'s 3-7 pm ramp reached 15 GW in spring 2026, up 45% ([MISO IMM Spring 2026, p.7](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2026-IMM-Quarterly-Report-Spring.pdf)) | Shortages now cluster around sunset |
| [[Negative Pricing\|Negative price]] frequency | [[Southwest Power Pool\|SPP]] had 7.6% of DA and 12.7% of RT intervals negative in 2025 ([SPP MMU 2025 SOM, p.14](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)) | Oversupply the grid cannot move. MISO's 187 negative system-wide intervals in spring 2026 are a new [[Pattern Energy\|pattern]] ([MISO IMM Spring 2026, p.7](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2026-IMM-Quarterly-Report-Spring.pdf)) |
| Pre-shortage signals | 2,330 PJM intervals with a shortage in at least one [[Security-Constrained Economic Dispatch\|SCED]] solution against 102 priced, H1 2026 ([Q2 2026 §1, p.29](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)) | How often the system nears shortage without the price showing it |
| Named constraints and outages | Bedington-Black Oak, BC/PEPCO Doubles ([§3, p.13](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)), [[Permian Basin\|Permian]] import limits ([ERCOT IMM 2025 SOM, p.23](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)) | [[Basis Risk\|Basis risk]] and [[Transmission Constraint Penalty Factor\|penalty factor]] exposure |
| Thunderstorm [[Transmission Congestion\|congestion]] | In New York, 50 of 1,377 high-risk hours made up 99% of alert congestion cost in 2025 ([NYISO MMU 2025 SOM, p.22](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)) | Rare hours carry the cost |
| Interchange | When MISO would price at $10,000/MWh, neighbors can often supply below $40/MWh ([MISO IMM Spring 2026, p.8](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2026-IMM-Quarterly-Report-Spring.pdf)) | Seams waste money; the monitor says optimizing interchange could cut average prices at least $2/MWh in each market |
| Mitigation frequency | SPP under 0.75% in 2025 ([SPP MMU 2025 SOM, p.16](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)). MISO's January 2026 rate was five times any month of the prior five years ([MISO IMM Winter 2026, p.2](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)) | A stress flag |
| ERCOT [[Non-Synchronized Reserve\|Non-Spin]] procurement | Nearly 1,400 MW above plan, December to February ([ERCOT IMM 2025 SOM, p.166](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)) | A fix could shift ancillary and energy prices |

Recurring releases: PJM's monitor publishes quarterly and annual reports, the most detailed public price decomposition I found ([index](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026.shtml)), and its [[Federal Energy Regulatory Commission|FERC]] filings are a free early read on docket positions ([filings](https://www.monitoringanalytics.com/filings/2026.shtml)). Potomac posts ERCOT monthly and quarterly reports and MISO quarterly and annual reports ([ERCOT page](https://www.potomaceconomics.com/markets-monitored/ercot/); [MISO page](https://www.potomaceconomics.com/markets-monitored/miso/)). [[Energy Information Administration|EIA]]'s monthly [[Short-Term Energy Outlook|STEO]] carries the 11-hub forecasts ([EIA STEO](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)). Each [[Regional Transmission Organization|RTO]] publishes [[FERC Order 844|Order 844]] [[Uplift|uplift]] reports monthly ([Order 844](https://www.govinfo.gov/content/pkg/FR-2018-04-25/html/2018-08609.htm)). For raw data, start from [PJM Data Miner 2](https://dataminer2.pjm.com/), [ERCOT data products](https://www.ercot.com/mp/data-products), [ISO-NE ISO Express](https://www.iso-ne.com/markets-operations/iso-express), [EIA-930](https://www.eia.gov/electricity/gridmonitor/) and the open-source [gridstatus](https://github.com/gridstatus/gridstatus) library. One trap: ERCOT's [[60-Day Disclosure Report|60-day disclosure]] omitted [[ERCOT Contingency Reserve Service|ECRS]] and [[Responsive Reserve Service|RRS]] ancillary-only awards until a fix on 2026-10-15, and historical postings will not be revised ([Yes Energy](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb)).

| When | Event | Why it matters | Source |
|---|---|---|---|
| 2026-11-09 | Final planning parameters for PJM's 2029/30 auction | Sets the demand curve for December | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/large-load/large-load-registry-and-byonc-schedule.pdf) |
| 2026-11-10 | EIA STEO | New hub forecasts | [EIA](https://www.eia.gov/outlooks/steo/report/elec_coal_renew.php) |
| 2026-11-14 | [[US Department of Energy\|DOE]]'s sixth [[J.H. Campbell Emergency Orders\|Campbell order]] expires | First test of whether DOE renews after *[[Michigan v. Department of Energy\|Michigan v. DOE]]* | [Michigan AG rehearing request](https://www.energy.gov/documents/202-26-39-request-intervention-rehearing-and-stay-michigan-attorney-general-dana-nessel) |
| 2026-11-16 | PJM and transmission owner show-cause responses, or a [[Federal Power Act Section 205\|section 205]] filing | First concrete PJM large-load terms after the [[Interim Resource Adequacy Service\|IRAS]] rejection | [196 FERC ¶ 61,214](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf) |
| Mid-November, expected | PJM monitor's Q3 report | First read on whether penalty factors persisted after Fern | [IMM index](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026.shtml) |
| November 2026 | [[ISO New England\|ISO-NE]] stakeholder votes on capacity reform | Second phase of [[ISO-NE Capacity Auction Reforms\|capacity auction reform]] | [RTO Insider](https://www.rtoinsider.com/147722-iso-ne-car-stakeholder-proposals-nov-votes/) |
| Early 2027, first planned for early December 2026 | [[Bonneville Power Administration\|BPA]] draft day-ahead decision | Largest open Western commitment | [BPA, read 2026-12-28](https://www.bpa.gov/learn-and-participate/projects/day-ahead-market); [workshop, 2026-11-19, p.19](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/11192026-day-ahead-markets-workshop-bpa-presentation.pdf) |
| 2026-12-05 | First anniversary of [[Real-Time Co-Optimization\|RTC+B]] | Full year of price and ancillary data | [ERCOT IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| 2026-12-09 to 12-15 | PJM 2029/30 [[Capacity Market\|capacity auction]] | Reportedly the last auction under the collar. Does the cap bind again, and how large is the shortfall? | [IMM Part A](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf); [POWER](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/) |
| 2026-12-16 | Answers due in PJM's show-cause docket | Opposing positions on the record | [196 FERC ¶ 61,214](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf) |
| February 2027, as planned on 2026-11-19 | BPA final record of decision. The draft has slipped since, and BPA's page gives no date for the final | Locks in the Western footprint | [Workshop, 2026-11-19, p.19](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/11192026-day-ahead-markets-workshop-bpa-presentation.pdf); [BPA](https://www.bpa.gov/learn-and-participate/projects/day-ahead-market) |
| 2027-02-28 and 03-01 | FERC's suspended effective date for the backstop, then PJM's target start | Whether the shortfall gets filled | [196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf); [PJM Inside Lines](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/) |
| October 2027 | [[Markets+]] go-live target | Second Western [[Day-Ahead Market\|day-ahead market]] | [SPP](https://www.spp.org/western-services/marketsplus/) |
| 2028, planned | NYISO Long Island reserve constraint pricing | Locational reserve pricing | [NYISO MMU 2025 SOM, p.192](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf) |

For winter 2026-27 I would watch [[Natural Gas Basis|gas basis]] into New England and the Midwest, PJM's control-limit practice on Bedington and BC/PEPCO, and whether MISO and NYISO adopt their monitors' post-Fern recommendations before the cold arrives.

## Common Misconceptions

**"The cap is $1,000."** Offers can exceed it when cost-verified, and prices can exceed it through shortage adders. [[Midcontinent Independent System Operator|MISO]] has printed $10,000/MWh ([Order 831](https://www.govinfo.gov/content/pkg/FR-2016-12-05/html/2016-28320.htm); [MISO IMM Winter 2026, p.5](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)).

**"Nobody gets paid above the cap."** Costs above $2,000/MWh cannot set the [[Locational Marginal Pricing|LMP]], but a dispatched resource with verified costs can be made whole through [[Uplift|uplift]] ([Order 831](https://www.govinfo.gov/content/pkg/FR-2016-12-05/html/2016-28320.htm)).

**"[[Scarcity Pricing|Shortage pricing]] shows up in LMP."** In [[ISO New England|ISO-NE]] the aggressive [[Signal Energy|signal]] sits mainly in [[Pay-for-Performance]], not the energy market ([EMM 2025, pp.8-9](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)).

**"[[Electric Reliability Council of Texas|ERCOT]] runs on the [[Operating Reserve Demand Curve|ORDC]] adder."** It was retired on 2025-12-05 and the separate series has ended. Energy prices now carry shortage value through [[Co-Optimization|co-optimization]] ([ERCOT IMM Quarterly Q3 FY2026, p.4](https://www.potomaceconomics.com/wp-content/uploads/2026/07/FY2025-26-Q3-IMM_Quarterly_Market_Report.pdf)).

**"ERCOT's day-ahead ancillary awards are physical."** Since co-optimization they are financial positions settled at real time ([ERCOT IMM 2025 SOM, p.14](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

**"A [[Day-Ahead to Real-Time Spread|day-ahead to real-time spread]] proves a broken market."** [[PJM Interconnection|PJM]]'s monitor says the difference alone does not measure competitiveness or effectiveness ([Q2 2026 §1, p.29](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)).

**"Prices rose 50%, so the market failed."** PJM's energy market was judged competitive in 2025 while its capacity auctions were judged not competitive ([IMM 2025, p.7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf)).

**"An unconcentrated [[Herfindahl-Hirschman Index|HHI]] means no market power."** PJM had aggregate market power even when HHI showed the market unconcentrated ([IMM 2025 §3, p.4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf)).

**"Uplift is the hidden cost to watch."** It matters, but PJM's [[Transmission Constraint Penalty Factor|penalty factor]] contribution was more than five times energy uplift in H1 2026 ([Q2 2026 §1, p.38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)).

**"Higher uplift means worse operations."** PJM's monitor reads higher Fern uplift as the price of better preparation, while MISO's attributes part of similar uplift to over-conservatism ([PJM IMM §4, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf); [MISO IMM Winter 2026, p.8](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)).

**"[[Virtual Bidding|Virtuals]] set 30% of PJM's price."** The monitor's day-ahead attribution, 30.4% [[Decrement Bid|decrement bids]] and 19.9% [[Increment Offer|increment offers]] for April to December 2025, is a marginal price decomposition, not a cost share ([IMM 2025, p.28](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf)).

**"Gas always sets the price."** Gas was 77.0% of PJM's real-time marginal units in 2025 and wind 11.1%, and storage is particularly likely to set price in ERCOT's ramps ([IMM 2025, p.28](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf); [ERCOT IMM 2025 SOM, p.13](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). Gas still moves the level: fuel was 58.5% of PJM's 2025 increase.

**"[[Financial Transmission Right|FTRs]] give load its [[Transmission Congestion|congestion]] back."** PJM's offset was 55.7% for 2025/26, which its monitor says falls short, and financial participants hold most FTRs ([Q2 2026 §1, p.84](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf); [IMM 2025 §13, p.5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec13.pdf)).

**"Hub prices equal what load pays."** ERCOT's West zone averaged $41.59 against $36.94 systemwide, driven by [[Permian Basin|Permian]] import constraints ([ERCOT IMM 2025 SOM, p.23](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). [[Energy Information Administration|EIA]]'s headline figure is an 11-hub average, a different measure from load-weighted LMP or [[All-In Price|all-in cost]] ([EIA STEO, p.11](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)).

**"Tight periods are summer and winter peaks."** PJM issued a [[Maximum Generation Emergency Alert|Maximum Generation Alert]] for mid-October 2026 ([PJM Inside Lines](https://insidelines.pjm.com/pjm-extends-capacity-advisory-to-oct-14/)), and MISO's shortages increasingly come around sunset ([MISO IMM 2025 SOM, p.30](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)).

**"Capacity is separate from energy."** Pay-for-performance and [[Net Cost of New Entry|net CONE]] offsets connect them, so energy reform moves capacity prices ([EMM 2025, p.12](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf); [NYISO MMU 2025 SOM, p.193](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)).

**"Wholesale prices drive retail bills."** In New England non-wholesale costs drove most of the rise in residential rates ([EMM 2025, p.9](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)).

## Go Deeper

- [PJM IMM Q2 2026 State of the Market, Section 1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf). The most detailed public price decomposition, and the monitor at its most combative.
- [PJM Manual 11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf). The rules themselves: timelines, penalty factors, reserve steps.
- [ISO-NE IMM Market Primer](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf). The clearest settlement examples in print, and the right first read.
- [ERCOT IMM 2025 State of the Market](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). The early evidence on [[Co-Optimization|co-optimization]] and the sharpest critique of reserve procurement.
- [MISO IMM Winter 2026 Quarterly](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf). Fern as a stress test, in short slides.
- [ISO-NE EMM 2025 Report](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf). The best cross-market comparison of prices, [[Virtual Bidding|virtuals]] and [[Scarcity Pricing|shortage pricing]].
- [Hogan 2013](https://doi.org/10.5547/2160-5890.2.2.4). The argument for ORDCs from first principles.
- [Bohn, Caramanis and Schweppe 1984](https://doi.org/10.2307/2555444) and [Hogan 1992](https://doi.org/10.1007/BF00133621). Where spot pricing and [[Financial Transmission Right|financial transmission rights]] come from.
- [Borenstein, Bushnell and Wolak 2002](https://doi.org/10.1257/000282802762024557). California's summer 2000 as the reference case: 59% of a $6.94 billion rise in wholesale spending traced to market power.
- [Jha and Wolak](https://doi.org/10.1257/pol.20200234). The best evidence that financial trading improves real operations.

## Sources

[[RTO Insider]] items were read at headline or summary level because the articles are paywalled. Page numbers are PDF page indices. The [[California Independent System Operator|CAISO]] deck is listed from a search summary and was not opened. The PDF of RG 33405 has no usable text layer, so the amended Turkish text was read in the consolidated DUY. A claim-by-claim audit is at `data/research_notes/audits/wholesale-design.md`.

Rules, orders and manuals

1. [[PJM Interconnection|PJM]], Manual 11: Energy and [[Ancillary Service|Ancillary Services]] Market Operations, Rev. 138, effective 2026-12-01. https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf
2. [[FERC Order 719]], Federal Register, 2008-10-28. https://www.govinfo.gov/content/pkg/FR-2008-10-28/html/E8-25246.htm
3. [[FERC Order No. 825|FERC Order 825]], Federal Register, 2016-06-30. https://www.govinfo.gov/content/pkg/FR-2016-06-30/html/2016-15196.htm
4. [[FERC Order 831]], Federal Register, 2016-12-05. https://www.govinfo.gov/content/pkg/FR-2016-12-05/html/2016-28320.htm
5. [[FERC Order 844]], Federal Register, 2018-04-25. https://www.govinfo.gov/content/pkg/FR-2018-04-25/html/2018-08609.htm
6. [[Federal Energy Regulatory Commission|FERC]], [[Reliability Backstop Procurement|196 FERC ¶ 61,245]], order on the Reliability Backstop Procurement, ER26-3380, 2026-09-29. https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf
7. FERC, 196 FERC ¶ 61,214, order in the PJM show-cause docket, [[Large Load Show-Cause Orders|EL26-67]], 2026-09-21. https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf
8. FERC, [[Interim Resource Adequacy Service|197 FERC ¶ 61,019]], order on [[Large Load]] rules and IRAS, ER26-3515, 2026-10-09. https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf
9. Unified Agenda, Federal Register, 2026-08-14. https://www.govinfo.gov/content/pkg/FR-2026-08-14/html/2026-16616.htm

[[Independent Market Monitor|Market monitor]] reports

10. [[Monitoring Analytics]], 2025 State of the Market Report for PJM, Volume 1. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf
11. Monitoring Analytics, 2025 State of the Market Report for PJM, Section 3. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf
12. Monitoring Analytics, 2025 State of the Market Report for PJM, Section 13. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec13.pdf
13. Monitoring Analytics, Q2 2026 State of the Market Report for PJM, Section 1. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf
14. Monitoring Analytics, Q2 2026 State of the Market Report for PJM, Section 3. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf
15. Monitoring Analytics, Q2 2026 State of the Market Report for PJM, Section 4. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf
16. Monitoring Analytics, Q2 2026 State of the Market Report for PJM, Section 10. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf
17. Monitoring Analytics, Analysis of the 2028/2029 [[Reliability Pricing Model|RPM]] [[Base Residual Auction]], Part A, 2026-10-30. https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf
18. Monitoring Analytics, PJM State of the Market 2026 index. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026.shtml
19. Monitoring Analytics, 2026 filings list. https://www.monitoringanalytics.com/filings/2026.shtml
20. [[Potomac Economics]], 2025 State of the Market Report for the [[Electric Reliability Council of Texas|ERCOT]] Electricity Markets. https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
21. Potomac Economics, ERCOT IMM Quarterly Report, Q3 FY2026. https://www.potomaceconomics.com/wp-content/uploads/2026/07/FY2025-26-Q3-IMM_Quarterly_Market_Report.pdf
22. Potomac Economics, ERCOT market page. https://www.potomaceconomics.com/markets-monitored/ercot/
23. Potomac Economics, 2025 State of the Market Report for the [[Midcontinent Independent System Operator|MISO]] Electricity Markets. https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf
24. Potomac Economics, MISO IMM Quarterly Report, Winter 2026. https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf
25. Potomac Economics, MISO IMM Quarterly Report, Spring 2026. https://www.potomaceconomics.com/wp-content/uploads/2026/07/2026-IMM-Quarterly-Report-Spring.pdf
26. Potomac Economics, MISO market page. https://www.potomaceconomics.com/markets-monitored/miso/
27. External Market Monitor for [[ISO New England|ISO-NE]] (Potomac Economics), 2025 Assessment of the ISO New England Electricity Markets, June 2026. https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf (also at https://www.iso-ne.com/static-assets/documents/100037/iso-ne-2025-emm-report-final.pdf)
28. Potomac Economics, EMM comments on [[Day-Ahead Ancillary Service|Day-Ahead Ancillary Services]] reforms, 2026-08-06. https://www.potomaceconomics.com/wp-content/uploads/2026/08/EMM-Comments-on-DAAS-Reforms_8-06-2026.pdf
29. Potomac Economics, 2025 State of the Market Report for the [[New York Independent System Operator|New York ISO]] Markets. https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf
30. ISO-NE Internal Market Monitor, Market Primer. https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf
31. ISO-NE Internal Market Monitor, 2025 Annual Markets Report. https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf
32. [[Southwest Power Pool|SPP]] Market Monitoring Unit, 2025 Annual State of the Market Report. https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf
33. CAISO Department of Market Monitoring, presentation on the 2025 Annual Report, 2026-06-30. https://www.caiso.com/documents/presentation-2025-annual-report-on-market-issues-and-performance-jun-30-2026.pdf

PJM, SPP, [[Energy Information Administration|EIA]] and Maryland documents

34. PJM, 2028/2029 Base Residual Auction Report, July 2026. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf
35. PJM, 2029/2030 Planning Period Parameters report. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf
36. PJM, [[Large Load Registry]] and [[Bring Your Own New Capacity|BYONC]] schedule. https://www.pjm.com/-/media/DotCom/markets-ops/large-load/large-load-registry-and-byonc-schedule.pdf
37. PJM Inside Lines, amended Reliability Backstop proposal, 2026-10-29. https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/
38. PJM Inside Lines, review of September hot weather operations. https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/
39. PJM Inside Lines, capacity advisory extended to Oct. 14. https://insidelines.pjm.com/pjm-extends-capacity-advisory-to-oct-14/
40. PJM Inside Lines, Providing Reliable Electricity in a New Reality, 2026-10-15. https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/
41. [[Maryland Office of People's Counsel]], letter to the [[PJM Board of Managers|PJM Board]], 2026-08-28. https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260828-md-office-of-peoples-counsel-letter-re-base-residual-auction-for-20292030.pdf
42. SPP, [[Markets+]] page, undated. https://www.spp.org/western-services/marketsplus/
43. EIA, [[Short-Term Energy Outlook]], October 2026. https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf
44. EIA, STEO electricity, coal and renewables page. https://www.eia.gov/outlooks/steo/report/elec_coal_renew.php

Academic papers

45. Bohn, Caramanis and Schweppe, Optimal Pricing in Electrical Networks over Space and Time, 1984. https://doi.org/10.2307/2555444
46. Hogan, Contract Networks for Electric Power Transmission, 1992. https://doi.org/10.1007/BF00133621
47. Borenstein, Bushnell and [[Frank Wolak|Wolak]], Measuring Market Inefficiencies in California's Restructured Wholesale Electricity Market, 2002. https://doi.org/10.1257/000282802762024557
48. Hogan, Electricity [[Scarcity Pricing]] Through [[Operating Reserve|Operating Reserves]], 2013. https://doi.org/10.5547/2160-5890.2.2.4
49. Ito and Reguant, Sequential Markets, Market Power, and Arbitrage, 2016. https://doi.org/10.1257/aer.20141529
50. Lo Prete, Guo and Shanbhag, [[Virtual Bidding]] and [[Financial Transmission Right|Financial Transmission Rights]]: An Equilibrium Model for [[Cross-Product Manipulation]] in Electricity Markets, 2019. https://doi.org/10.1109/TPWRS.2018.2875624
51. [[Paul Joskow|Joskow]], Challenges for Wholesale Electricity Markets with Intermittent Renewable Generation at Scale, 2019. https://doi.org/10.1093/oxrep/grz001
52. Hogan, Electricity Market Design and Zero-Marginal Cost Generation, 2022. https://doi.org/10.1007/s40518-021-00200-9
53. Mercadal, Dynamic Competition and Arbitrage in Electricity Markets, 2022. https://doi.org/10.1257/mic.20190276
54. Jha and Wolak, Can Forward Commodity Markets Improve Spot Market Performance? Evidence from Wholesale Electricity. https://doi.org/10.1257/pol.20200234
55. Brown, Neumann and Riepin, [[Price Formation|Price formation]] without fuel costs: The interaction of demand elasticity with storage bidding, 2025. https://doi.org/10.1016/j.eneco.2025.108483

Press, law firm, vendor and advocacy sources

56. POWER, PJM's 2028/2029 [[Capacity Market|capacity auction]] falls short of [[Mandatory Reliability Standard|reliability standard]], July 2026. https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/
57. Utility Dive, PJM monitor on data centers and capacity charges, 2026-07-20. https://www.utilitydive.com/news/pjm-data-centers-capacity-auction-imm-bowring/825626/
58. Utility Dive, [[Extended Day-Ahead Market|EDAM]] early results, 2026-05-07. https://www.utilitydive.com/news/edam-is-solid-and-stable-so-far-says-caiso/819579/
59. Utility Dive, CAISO and EDAM, 2026-08-18. https://www.utilitydive.com/news/caiso-load-balancing-edam-cpuc-staff-powerex/828142/
60. Utility Dive, Nevada [[Public Utility Commission|PUC]] and [[NV Energy]]'s EDAM decision, 2026-04-06. https://www.utilitydive.com/news/nevada-puc-nv-energy-caiso-edam-day-ahead-market/816690/
61. Utility Dive, [[Bonneville Power Administration|BPA]]'s review of Markets+, 2026-09-08. https://www.utilitydive.com/news/bpa-bonneville-markets-plus-caiso-edam-kavulla/829789/
62. T&D World, [[Portland General Electric|PGE]] Begins Operations in CAISO Extended Day-Ahead Market, 2026-10-02. https://www.tdworld.com/utility-business/news/55409407/pge-begins-operations-in-caiso-extended-day-ahead-market
63. Foley, FERC Issues Six Tailored Show Cause Orders, June 2026. https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/
64. ArentFox Schiff, [[US Court of Appeals for the D.C. Circuit|D.C. Circuit]] decision on [[US Department of Energy|DOE]]'s emergency authority, 2026-09-16. https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid
65. [[Yes Energy]], six-month review of ERCOT [[Real-Time Co-Optimization|RTC+B]], 2026-07-23, later updated. https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb
66. Yes Energy, CAISO's EDAM and DAME: What Utilities Must Do Now, 2026-04-27. https://www.yesenergy.com/blog/caisos-edam-and-dame-what-utilities-must-do-now
67. [[Modo Energy]], [[Western Electricity Coordinating Council|WECC]]: What the launch of EDAM means for renewable investments, 2026-04-29. https://modoenergy.com/research/caiso-spp-extended-day-ahead-market-launch-edam-western-interconnection-markets-plus
68. [[Grid Strategies]], [[Transmission Congestion]] for 2025. https://gridstrategiesllc.com/wp-content/uploads/Transmission-Congestion-for-2025-Final.pdf
69. [[Resources for the Future]], US Electricity Markets 101. https://www.rff.org/publications/explainers/us-electricity-markets-101/
70. RTO Insider, [[Mon Power]] complaint, 2026-10-07. https://www.rtoinsider.com/147656-mon-power-complains-pjm-conservative-operations-cost-145m/
71. RTO Insider, DOE emergency coal orders, October 2026. https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/
72. RTO Insider, NYISO monitor on Fern, 2026-08-03. https://www.rtoinsider.com/137920-nyiso-monitor-investigating-potential-market-manipulation-during-fern/
73. RTO Insider, [[Batch Zero|ERCOT Batch Zero]], 2026-08-03. https://www.rtoinsider.com/138215-ercot-begins-batch-zero-process-with-205-gw-of-load/
74. RTO Insider, Abbott on large loads, 2026-09-23. https://www.rtoinsider.com/146155-abbott-puts-halt-more-approvals-large-loads/
75. RTO Insider, MISO September emergencies, 2026-10-02. https://www.rtoinsider.com/147265-miso-rounds-out-sept-with-2-emergencies-cites-constraints-tlrs/
76. RTO Insider, FERC on ISO-NE day-ahead ancillary services, 2026-09-15. https://www.rtoinsider.com/143651-ferc-approves-changes-iso-ne-day-ahead-ancillary-services/
77. RTO Insider, SPP energy alerts in the Western [[Balancing Authority|BAA]], 2026-10-28. https://www.rtoinsider.com/150020-report-examines-spp-energy-alerts-in-western-baa/
78. RTO Insider, PGE's EDAM entry, 2026-10-01. https://www.rtoinsider.com/147173-pge-edam-entry-smooth-huge-opportunities/
79. RTO Insider, [[Regional Organization for Western Energy|ROWE]] board chair, 2026-10-23. https://www.rtoinsider.com/149235-rowe-elects-board-chair-moves-very-rapidly/
80. RTO Insider, FERC on MISO [[Demand Response|demand response]] penalties, 2026-10-26. https://www.rtoinsider.com/149777-ferc-approves-new-rules-penalties-demand-response-miso/
81. RTO Insider, Aurora on Western seams, 2026-10-08. https://www.rtoinsider.com/147728-new-aurora-report-analyzes-western-seams-impacts/
82. RTO Insider, Markets+ as proven path, 2026-10-14. https://www.rtoinsider.com/148398-markets-is-proven-path-for-west-bpa-spp-contends/
83. RTO Insider, EDAM working, [[PacifiCorp]] and PGE, 2026-10-22. https://www.rtoinsider.com/148953-edam-market-is-working-pacificorp-pge/
84. RTO Insider, [[US Court of Appeals for the Ninth Circuit|9th Circuit]] denies bid on BPA decision, 2026-10-23. https://www.rtoinsider.com/149626-9th-circ-denies-enviros-bid-to-reverse-bpas-dam-decision/
85. RTO Insider, 9th Circuit decision and EDAM, 2026-10-27. https://www.rtoinsider.com/149907-9th-circuit-decision-opens-door-bpa-join-edam-stakeholders-say/
86. RTO Insider opinion, EDAM skepticism, 2026-10-30. https://www.rtoinsider.com/150027-edam-skepticism-is-not-a-scare-its-a-record/
87. RTO Insider opinion, MISO market monitor record, 2026-09-29. https://www.rtoinsider.com/146949-miso-market-monitor-needs-a-record-the-public-can-trust/
88. RTO Insider, MISO Advisory Committee and the IMM review, 2026-10-22. https://www.rtoinsider.com/149160-miso-advisory-committee-asks-for-role-imm-review/
89. RTO Insider, BPA draft day-ahead decision timing, 2026-10-30. https://www.rtoinsider.com/150279-bpa-to-issue-draft-day-ahead-market-decision-in-early-december/
90. RTO Insider, ISO-NE capacity reform votes, 2026-10-08. https://www.rtoinsider.com/147722-iso-ne-car-stakeholder-proposals-nov-votes/

Data tools

91. [[Grid Status|gridstatus]], pjm.py at a pinned commit. https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/pjm.py
92. gridstatus, caiso.py at a pinned commit. https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py
93. gridstatus, open-source library. https://github.com/gridstatus/gridstatus
94. PJM Data Miner 2. https://dataminer2.pjm.com/
95. ERCOT data products. https://www.ercot.com/mp/data-products
96. ISO-NE [[Independent System Operator|ISO]] Express. https://www.iso-ne.com/markets-operations/iso-express
97. [[Hourly and Daily Balancing Authority Operations Report|EIA-930]] [[Hourly Electric Grid Monitor|Grid Monitor]]. https://www.eia.gov/electricity/gridmonitor/

Turkish market documents

98. [[Energy Exchange Istanbul|EPİAŞ]], Gün Öncesi Elektrik Piyasası PTF Belirleme Yöntemi, 2025. https://www.epias.com.tr/wp-content/uploads/2025/03/Gun-Oncesi-Elektrik-Piyasasi-PTF-Belirleme-Yontemi.pdf
99. Dengeleme ve Uzlaştırma Yönetmeliği, consolidated. https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5
100. Resmî Gazete 33405, DUY amendment, 2026-10-19. https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-2.pdf
101. Resmî Gazete 33122, DUY amendment, 2025-12-29. https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-1.htm
102. EPİAŞ, Fark Tutarı Prosedürü, 2019. https://www.epias.com.tr/wp-content/uploads/2019/08/Fark-Tutar%C4%B1-Prosed%C3%BCr%C3%BC_v2_09.08.2019.docx
103. EPİAŞ Transparency Platform, electricity service documentation. https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html

Added in the 2026-11-01 audit

104. FERC, 196 FERC ¶ 61,172, order accepting ISO-NE's [[Pay-for-Performance|Capacity Performance Payment]] Rate of $3,500/MWh, ER26-3047, 2026-08-31. https://www.iso-ne.com/static-assets/documents/100038/er26-3047-000.pdf
105. ISO-NE and [[New England Power Pool|NEPOOL]], compliance filing capping the [[Balancing Ratio|Capacity Balancing Ratio]] at 1.0, EL25-106, 2026-07-21. https://www.iso-ne.com/static-assets/documents/100037/el25-106-000_compliance_filing.pdf
106. U.S. Court of Appeals for the D.C. Circuit, *[[Michigan v. Department of Energy]]*, No. 25-1159, 2026-09-11. https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf
107. Michigan Attorney General, request for rehearing and stay of DOE Order 202-26-39, 2026-09-11. https://www.energy.gov/documents/202-26-39-request-intervention-rehearing-and-stay-michigan-attorney-general-dana-nessel
108. Holland & Knight, Texas [[Greg Abbott|Gov. Abbott]] Directs [[Data Center]] Audit; ERCOT Pauses [[Interconnection]] Process in Response, 2026-08-11. https://www.hklaw.com/en/insights/publications/2026/08/texas-gov-abbott-directs-data-center-audit
109. Utility Dive, PJM urges FERC to dismiss Mon Power complaint, 2026-10-27. https://www.utilitydive.com/news/pjm-ferc-mon-power-winter-storm-fern-complaint/872855/
110. PJM Inside Lines, PJM, FERC Focus on Large Load Challenges at Tech Conference, October 2026. https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/
111. ERCOT staff response to the IMM's 2025 report, September 2026 board materials. Listed from a search result and not opened. https://www.ercot.com/files/docs/2026/09/07/11.1-ERCOT-Staff-Response-to-IMM-2025-State-of-the-Market-Report.pdf
