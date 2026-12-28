---
type: concept
title: Transmission Congestion
aliases:
- congestion
- binding constraint
- grid congestion
- congestion cost
pillars:
- grid-fundamentals
- transmission-interconnection
tags:
- pillar/grid-fundamentals
- pillar/transmission-interconnection
status: draft
created: '2026-11-02'
updated: '2026-12-28'
as_of: '2026-11-04'
sources:
- https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf
- https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf
- https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf
- https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf
- https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec11.pdf
- https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf
- https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf
- https://belfercenter.org/sites/default/files/pantheon_files/files/publication/Financial%20Transmission%20Right%20Forumulations.pdf
- https://gridstrategiesllc.com/wp-content/uploads/Transmission-Congestion-for-2025-Final.pdf
- https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf
- https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
- https://www.govinfo.gov/content/pkg/FR-2024-06-11/html/2024-10872.htm
- https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf
---

> The condition in which a binding transmission limit forces costlier dispatch and separates prices across the grid.

Congestion is what happens when the cheapest way to serve load would push more power through some line, transformer or interface than it can safely carry. The operator then runs a dearer plant on the far side of the limit, and in an [[Organized Wholesale Market|organized market]] the price on that side rises. One physical event produces three different numbers, and most arguments about congestion confuse them: the [[Marginal Congestion Component|congestion component]] of each node's [[Locational Marginal Pricing|LMP]], a price; the [[Congestion Revenue|congestion rent]] the market collects because load pays more than generators receive, a transfer; and the extra production cost of running the dearer plant, the real resource cost. It matters for three reasons. It is the money behind [[Financial Transmission Right|financial transmission rights]] and [[Hub-to-Node Basis|basis]] risk. It is the standard argument for building transmission, about \$17.1 billion nationally in 2025 by [[Grid Strategies]]' scaled estimate ([Grid Strategies, Sept. 2026](https://gridstrategiesllc.com/wp-content/uploads/Transmission-Congestion-for-2025-Final.pdf)). And it is growing fast: [[PJM Interconnection|PJM]]'s total congestion was \$3,539.7 million in the first half of 2026 alone, up 179.9% ([PJM IMM Q2 2026 §1, p.83](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)).

## How It Works

A constraint binds when flow on a monitored element reaches its limit in the dispatch solution. The limit is usually a [[Thermal Limit|thermal rating]] checked under the [[N-1 Criterion|N-1 criterion]], so a line can bind on the flow it would carry after a contingency, not on what it carries now. Constraints bind more often when load grows on one side, when a line or generator is out, when ratings are cut, and when the price gap between the cheap and dear side widens, for example when gas rises.

In a nodal market the dispatch software ([[Security-Constrained Economic Dispatch|SCED]] in real time, [[Security-Constrained Unit Commitment|SCUC]] day-ahead) prices each binding constraint with a [[Shadow Price|shadow price]] $\mu$: the cost saved by one more MW of capacity on it. Each node's [[Marginal Congestion Component|congestion component]] is then the sum over binding constraints of $\mu$ times how much an injection there loads the constraint, its [[Power Transfer Distribution Factor|shift factor]]. The full derivation, the reference-bus dependence and a three-bus example are in [[Locational Marginal Pricing]]; this note takes them as given. With no binding constraint and no losses, every node has the same price ([ISO-NE Primer, p.23](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf)).

Three consequences follow.

1. **Congestion creates money.** Load pays its own high LMP on every MWh and generators on the cheap side are paid their low LMP, so the market collects more than it pays out. That surplus is [[Congestion Revenue|congestion revenue]]. In [[PJM Interconnection|PJM]] it is returned to load through [[Auction Revenue Right|auction revenue rights]] (ARRs) and to whoever holds [[Financial Transmission Right|FTRs]]; [[Electric Reliability Council of Texas|ERCOT]] calls the rights CRRs and NYISO calls them TCCs ([ERCOT IMM 2025 SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf); [[Trading and Risk Management Field Guide]]).
2. **Day-ahead and real time differ.** FTRs pay on day-ahead congestion. When real-time limits are lower than day-ahead ones, the [[Real-Time Market|real-time market]] collects less than it owes on day-ahead positions, producing negative [[Balancing Congestion|balancing congestion]]. PJM charges balancing congestion to real-time load plus exports ([M28 §8.4.6](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf)).
3. **When the dispatch cannot relieve a constraint, a penalty sets the price.** PJM sets "the Congestion Price ... to the specified transmission constraint penalty factor in the event a transmission constraint cannot be controlled below the penalty factor value", with defaults of \$30,000/MWh in the day-ahead dispatch run and \$2,000/MWh in the day-ahead [[Pricing Run|pricing run]] and both real-time runs ([M11 Rev. 138, §2.2, §2.17, PDF pp.22, 81](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)). NYISO caps the shadow price at a Transmission Shortage Cost with steps to \$4,000/MWh (note 10). This is how congestion, not offers, can take an LMP above the \$2,000/MWh [[Hard Offer Cap|offer cap]]. See [[Transmission Constraint Penalty Factor]].

Non-market regions see congestion too, but as curtailed transactions and redispatch costs inside a utility's books, not as a published price. [[Grid Strategies]] scales [[Regional Transmission Organization|RTO]] data by [[Peak Demand|peak load]] to estimate them, so the national total is an estimate ([Grid Strategies](https://gridstrategiesllc.com/project/transmission-congestion-in-the-u-s/)).

## How It Is Calculated

### The price: congestion component

For a lossless DC network with reference bus $r$ ([PJM M11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf); [Hogan 2002, p.30](https://belfercenter.org/sites/default/files/pantheon_files/files/publication/Financial%20Transmission%20Right%20Forumulations.pdf); note 14 Calculation 1):

$$
\mathrm{[[Locational Marginal Pricing|LMP]]}_n=\lambda+C_n+L_n,\qquad C_n=-\sum_{l}\mu_l\,H_{l,n}
$$

- $\lambda$: [[System Energy Price|energy component]], \$/MWh, the same at every node.
- $C_n$: [[Marginal Congestion Component|congestion component]] at node $n$, \$/MWh. Posted by [[PJM Interconnection|PJM]] as `congestion_price`, by [[Midcontinent Independent System Operator|MISO]] as `MCC`, by [[ISO New England|ISO-NE]] as `Congestion Component`, and by NYISO as `Marginal Cost Congestion` with the opposite sign.
- $\mu_l\ge0$: [[Shadow Price|shadow price]] of the limit on element $l$, \$/MWh per MW of relief. Zero unless the limit binds.
- $H_{l,n}$: [[Power Transfer Distribution Factor|shift factor]], MW of flow on $l$ per MW injected at $n$ and withdrawn at $r$, dimensionless.
- $L_n$: [[Marginal Loss Component|marginal loss component]], \$/MWh.

Only differences between nodes in the same interval are physical. Moving the reference shifts dollars between $\lambda$ and every $C_n$ ([[Reference Point]]).

### The rent: congestion revenue

$$
\mathrm{CR}=\sum_n \mathrm{LMP}_n\,w_n-\sum_n \mathrm{LMP}_n\,g_n=\sum_l \mu_l F_l
$$

with $w_n$ and $g_n$ cleared withdrawals and injections in MW (MWh over one hour) and $F_l$ the binding limit in MW. The second equality holds without losses because $\sum_n(g_n-w_n)=0$ and $\mu_l$ is non-zero only where flow equals the limit (note 14; confirmed by complementary slackness in `17-verification-calc-a.md`). With losses, the [[Marginal Loss Component|marginal loss]] surplus is a separate pot, so "load pays minus generators receive" equals congestion only on the congestion component (`data/research_notes/audits/wholesale-design.md`).

### The cost: production cost of redispatch

$$
\Delta PC=\min_{g}\Bigl\{\textstyle\sum_i c_i g_i : \text{flows}\le F\Bigr\}-\min_{g}\Bigl\{\textstyle\sum_i c_i g_i\Bigr\}
$$

$c_i$ is unit $i$'s offer in \$/MWh and $g_i$ its output in MW. This is what society loses to the constraint, and it is what [[FERC Order 1920|Order 1920]]'s fifth required benefit, "reduced congestion due to transmission outages", measures: [[Federal Energy Regulatory Commission|FERC]] defines it as reduced production costs (P 788; [89 FR 49280](https://www.govinfo.gov/content/pkg/FR-2024-06-11/html/2024-10872.htm)). [[Paul Joskow|Joskow]] and Tirole draw the same line: the rent $\eta K$, with $\eta=p_S-p_N$ the price wedge and $K$ the line capacity, is not the redispatch cost, which is the triangle of extra production cost under the supply curves; "the [[Congestion Revenue|congestion rent]] and the congestion cost are sometimes confused" ([[Merchant Transmission Investment|Joskow 2005 p. 16]]; page numbers follow the 2003 working-paper text held in the library).

The marginal value of capacity links the two. A small addition $\delta K$ saves about $\eta\,\delta K$ per hour of binding, which equals what an incremental right on it would earn if nodal prices are efficient ([[Merchant Transmission Investment|Joskow 2005 p. 16]]). For a large expansion that overstates the benefit, because $\eta$ falls as capacity rises.

### PJM's accounting: total congestion

PJM's monitor reports total congestion as day-ahead plus balancing:

$$
\mathrm{Cong}^{\mathrm{total}}=\underbrace{\sum_{h}\sum_n C^{DA}_{n,h}\,(w^{DA}_{n,h}-g^{DA}_{n,h})}_{\text{day-ahead}}+\underbrace{\sum_{t}\sum_n C^{RT}_{n,t}\,\frac{(w^{RT}_{n,t}-w^{DA}_{n,t})-(g^{RT}_{n,t}-g^{DA}_{n,t})}{12}}_{\text{balancing}}
$$

Day-ahead positions settle hourly; deviations settle on five-minute real-time prices, hence the division by 12, on the same [[Pattern Energy|pattern]] as PJM's balancing energy charge ([M28 §3, §9.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf); note 10 Calculation 5). Day-ahead congestion includes both the implicit charge inside LMP and explicit charges on bilateral transactions ([M28 §8.4.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf)). For H1 2026: \$3,929.0 million day-ahead plus −\$389.3 million balancing gives \$3,539.7 million ([PJM IMM Q2 2026 §1, p.83](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)).

### Paying the rights: target allocation and shortfall

An FTR of $q$ MW from source $r$ to sink $d$ is owed, each hour, ([PJM M06 §8.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf)):

$$
TA=q\,(C^{DA}_d-C^{DA}_r)
$$

If every right passed the [[Simultaneous Feasibility Test|simultaneous feasibility test]] on the same network the [[Day-Ahead Market|day-ahead market]] uses, congestion revenue covers them ([Hogan 2002, p.28](https://belfercenter.org/sites/default/files/pantheon_files/files/publication/Financial%20Transmission%20Right%20Forumulations.pdf)). When the day-ahead limit falls after the auction, the shortfall is

$$
\sum_k TA_k-\mathrm{CR}=\sum_l \mu_l\bigl(H y^f-F^{DA}\bigr)_l
$$

where $y^f$ are the injections implied by the rights. NYISO writes almost exactly this into its tariff as Formula N-5 and bills it to the owner of the outage; PJM prorates holders by a [[FTR Payout Ratio|payout ratio]] ([NYISO OATT 20.2.4.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf); [M28 §8.4.2-8.4.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf); see [[Revenue Adequacy]]).

## Worked Example

Two nodes, from the constructed example in `data/research_notes/wholesale-design.md`, re-solved for this note as a linear program with HiGHS (SciPy `linprog`), duals read from the solver. Node A has G1 at \$25/MWh. Node B has G2 at \$60/MWh with 350 MW and G3 at \$90/MWh. Load sits at B. The A→B line has a 500 MW day-ahead limit.

**Day-ahead, load 800 MW.**

1. Unconstrained, G1 would serve all 800 MW for \$20,000/h. With the limit, G1 runs 500 MW, G2 300 MW. Cost \$30,500/h.
2. Duals: [[Locational Marginal Pricing|LMP]] A **\$25**, LMP B **\$60**, line [[Shadow Price|shadow price]] $\mu=$ **\$35/MWh**. With the reference at A, the [[Marginal Congestion Component|congestion component]] is \$0 at A and \$35 at B.
3. Load pays $800\times60=\$48{,}000$. Generators receive $500\times25+300\times60=\$30{,}500$. [[Congestion Revenue|Congestion rent]] **\$17,500**, equal to $\mu F=35\times500$.
4. Redispatch cost $30{,}500-20{,}000=$ **\$10,500**. The rent is 1.67 times the real cost. A headline built on rent overstates what the constraint cost society.
5. A 500 MW A→B FTR is owed $500\times(35-0)=$ **\$17,500**, exactly the rent. If load holds it, load's net cost is \$30,500, the production cost.

**Real time, load 850 MW, line derated to 450 MW.**

6. G1 drops to 450, G2 runs its full 350, G3 runs 50. Real-time LMP A \$25, LMP B **\$90**, $\mu=\$65$.
7. [[Two-Settlement System|Two-settlement]] totals: load pays $48{,}000+50\times90=\$52{,}500$; G1 receives $12{,}500-50\times25=\$11{,}250$; G2 $18{,}000+50\times90=\$22{,}500$; G3 $50\times90=\$4{,}500$. The market holds **\$14,250**.
8. [[Balancing Congestion|Balancing congestion]] is $14{,}250-17{,}500=$ **−\$3,250**. Directly: net real-time withdrawal deviation at B is $50-50-50=-50$ MW at \$90, or −\$4,500; at A it is $+50$ MW at \$25, or +\$1,250. The FTR is still owed \$17,500, and [[PJM Interconnection|PJM]] charges the −\$3,250 hole to real-time load plus exports.

A three-node variant from note 14 Calculation 7 shows the funding side: rights sold against a 500 MW limit with $\mu=\$60$, and a day-ahead limit of 400 MW on an outage day, leave a shortfall of $60\times(500-400)=$ **\$6,000** and an 80% payout. The LMP note's three-bus example shows the same rent identity with \$12,000 of surplus.

## Current State

Dated 2026-11-04. Monitors' figures unless noted.

| Market | Latest congestion figure | Source |
|---|---|---|
| United States | About \$17.1 billion in 2025, up from \$12.3 billion in 2024 (Table C2: 17,092 and 12,295), scaled from [[Regional Transmission Organization\|RTO]] data | [Grid Strategies](https://gridstrategiesllc.com/wp-content/uploads/Transmission-Congestion-for-2025-Final.pdf) |
| [[PJM Interconnection\|PJM]] | \$3,539.7 million in H1 2026, up 179.9% from \$1,264.7 million; from \$171.4 million in March to \$1,205.7 million in January. \$3.17 billion in 2025, up 80.9% | [IMM Q2 2026 §1, p.83](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf); [IMM 2025, p.85](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf) |
| [[Midcontinent Independent System Operator\|MISO]] | Real-time \$2.2 billion in 2025, up 23%; day-ahead \$1.6 billion, up 27%. Winter 2026: real-time above \$925 million, day-ahead almost \$700 million | [MISO IMM 2025, p.8](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf); [Winter 2026, pp.3-4](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf) |
| Others, 2025 | [[Electric Reliability Council of Texas\|ERCOT]] \$2,499 million, [[Southwest Power Pool\|SPP]] \$2,192 million, [[California Independent System Operator\|CAISO]] \$923 million, NYISO \$681 million, [[ISO New England\|ISO-NE]] \$60 million. NYISO is day-ahead only and CAISO has no region-specific metric | [Grid Strategies](https://gridstrategiesllc.com/wp-content/uploads/Transmission-Congestion-for-2025-Final.pdf) |

What drove 2026:

- **Winter Storm Fern and PJM's line limits.** Of the \$20.79/MWh rise in PJM's H1 2026 real-time [[Locational Marginal Pricing|LMP]], \$9.43 (45.3%) was the [[Transmission Constraint Penalty Factor|transmission constraint penalty factor]] component. Penalty factors contributed \$14.75/MWh, or \$6.0 billion of the \$29.3 billion real-time load cost ([IMM Q2 2026 §1, pp.29, 38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). The monitor attributes this to PJM reducing line limits in [[Security-Constrained Economic Dispatch|SCED]] below actual limits, mostly during [[Winter Storm Fern]], on constraints including Bedington-Black Oak and BC/PEPCO Doubles ([§3, p.13](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)).
- **Concentration.** Ten facilities made up 87% of PJM's September 2026 congestion ([PJM Market Operations Report, 2026-10-28](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf)). [[Grid Strategies]] finds roughly half of congestion in 5% of hours. In New York, 50 of 1,377 high-risk hours in 2025 carried 99% of thunderstorm-alert congestion costs ([NYISO MMU, p.22](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)).
- **Rights funding.** PJM's 2025/26 planning period collected \$5,652.3 million of day-ahead [[Congestion Revenue|congestion revenue]], paid [[Financial Transmission Right|FTRs]] in full and left \$762.0 million for ARR holders; [[Auction Revenue Right|ARRs]] and [[Self-Scheduled FTR|self-scheduled FTRs]] offset 55.7% of congestion ([IMM Q2 2026 §13, Table 13-47](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)). SPP funded its [[Transmission Congestion Right|TCRs]] at 85% in 2025 against a 90 to 100% target, a \$358 million shortfall ([SPP MMU 2025](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)). MISO's FTRs were fully funded in 2025.
- **Out-of-market fixes.** ERCOT's [[Reliability Unit Commitment|RUC]] rose 176% to 5,129 resource-hours in 2025, about 77% of it for congestion ([ERCOT IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).
- **Policy.** [[US Department of Energy|DOE]]'s draft Needs Study (2026-07-09) puts congestion at \$12 billion in 2024, \$11 billion in 2023 and \$21 billion in 2022, as reported by [Utility Dive](https://www.utilitydive.com/news/transfer-capacity-transmission-needs-study-doe/824925/); the draft itself was not read. DOE selected 31 [[DOE SPARK Selections|SPARK]] projects on 2026-09-24 with \$1.9 billion federal, for [[Reconductoring|reconductoring]] and [[Grid-Enhancing Technology|grid-enhancing technologies]] ([Utility Dive](https://www.utilitydive.com/news/doe-advanced-transmission-projects-spark-funding/831259/)). The [[Dynamic Line Rating|dynamic line rating]] rulemaking RM24-6 remains open ([[Transmission and Interconnection Field Guide]]).

## What Practitioners Say

- **Congestion as fuel cost.** [[Georg Rute]], chief executive of Gridraven, arguing for dynamic line ratings, defines congestion cost as the extra fuel of running a more expensive nearby plant and puts it at \$17 to 20 billion a year in the US and about \$200 per [[PJM Interconnection|PJM]] household, a figure he says has doubled ([[Energy Gang 2026-10-29 The future of the grid Can new technologies deliver more electricity without (Transcript)#^t001336|Energy Gang 13:36]]). He frames line ratings as a bridge that adds 10 to 20% of capacity in days while wires are built ([[Energy Gang 2026-10-29 The future of the grid Can new technologies deliver more electricity without (Transcript)#^t001436|Energy Gang 14:36]]). His \$17 to 20 billion matches [[Grid Strategies]]' \$17.1 billion, but that is a total of [[Regional Transmission Organization|RTO]] congestion measures, not fuel cost; see the conflicts below.
- **Utility evidence on line ratings.** [[Robin Millican]] reports [[PPL Corporation|PPL]]'s [[Dynamic Line Rating|dynamic line rating]] deployment cut congestion 65% and delivered \$50 million in customer savings, the utility's own figures ([[Columbia Energy Exchange 2026-06-30 Doug Arent and Robin Millican on What's Really Driving Electricity (Transcript)#^t000217|Columbia Energy Exchange untimed]]). [[US Department of Energy|DOE]]'s Alex Fitzsimmons says upgraded lines can carry two to three times the capacity in half the time at half the cost ([[Political Climate 2026-06-22 Inside Trump's Energy Affordability Strategy, with DOE's Alex Fitzsimmons (Transcript)#^t003748|Political Climate 37:48]]).
- **Who opposes new lines.** [[David Pomerantz]] says interregional lines lower rates by importing cheaper power, which is why owners of the expensive local generation oppose them ([[Shift Key with Robinson Meyer 2026-10-29 How the Permitting Reform Bill’s Best Stuff Works (Transcript)#^t003848|Shift Key with Robinson Meyer 38:48]]), and points to the [[MISO North and Central|MISO North]]-South bottleneck, blaming [[Entergy]] ([[Shift Key with Robinson Meyer 2026-10-29 How the Permitting Reform Bill’s Best Stuff Works (Transcript)#^t003417|Shift Key with Robinson Meyer 34:17]]). He recalls a Catherine Hausman paper estimating Entergy would lose about \$850 million in [[Generator Net Revenue|net revenue]] ([[Shift Key with Robinson Meyer 2026-10-29 How the Permitting Reform Bill’s Best Stuff Works (Transcript)#^t004201|Shift Key with Robinson Meyer 42:01]]); the paper was not read for this note. Pomerantz runs the Energy and Policy Institute and speaks as an advocate.
- **A payback test.** [[Rafael Anchía]] compares annual bottleneck cost with line cost: at \$3 billion a year, five years of [[Avoided Cost|avoided cost]] is about \$15 billion against a corridor program ([[Energy Capital Podcast 2026-10-21 Texas energy heads into the 2027 session (Transcript)#^p0109|Energy Capital Podcast ¶109]]). Grid Strategies puts [[Electric Reliability Council of Texas|ERCOT]]'s 2025 congestion at \$2.5 billion. The test uses rent, and rent is not the avoided cost (above).
- **Storage goes to the constraint.** [[Pier LaFarge]] says Southern's batteries are utility-scale because the Southeast is constrained by transmission, not distribution ([[Volts 2026-05-20 Sooner than you think, electricity is going to be cheap, abundant, and boring (Transcript)#^p0086|Volts ¶86]]). [[Michael Webber]] frames transmission as closing the location gap and storage the time gap ([[Energy Capital Podcast 2026-09-16 Everything moving on the Texas grid (Transcript)#^p0064|Energy Capital Podcast ¶64]]).
- **Distribution congestion is handled by schedule.** Under California's Limited Generation Profiles, the utility names in advance the hours of expected congestion, such as 3 to 5 pm in August, and the customer's inverter limits exports then in exchange for connecting without paying for an upgrade ([[Volts 2026-01-28 How to make rooftop solar power as cheap in the US as it is in Australia (Transcript)#^p0059|Volts ¶59]]).
- **Congestion blocks new supply, too.** [[Tom Rutigliano]] says half of the projects leaving PJM's queue are told to wait four to seven years for major transmission upgrades ([[Energy Policy Now 2026-02-03 How PJM Is Grappling With Data Center Power Demand (Transcript)#^t003633|Energy Policy Now 36:33]]).
- **US lines live on rent.** [[Jenny Chen]] contrasts British interconnectors, which earn from capacity and ancillary markets as well as congestion rents, with US lines, for which [[Congestion Revenue|congestion rent]] may be a primary revenue stream ([[Energy Gang 2026-10-27 Building America’s new power grid Can the transmission network grow to keep pace (Transcript)#^t003740|Energy Gang 37:40]]). [[Paul Joskow|Joskow]]'s merchant analysis shows why that is fragile: lumpy expansions earn less in rent than they create in value, and price caps can suppress the rents that would finance them ([[Merchant Transmission Investment|Joskow 2005 pp. 21-23]]).

## Open Debates

**Is congestion a cost?** [[PJM Interconnection|PJM]]'s monitor says congestion "is not a cost" but an accounting result that "belongs to load", that it is "not a useful metric" for deciding what to build, and that analyses using it "incorrectly count congestion as a cost to load" ([PJM IMM Q2 2026 §11](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec11.pdf); quotes confirmed in `data/research_notes/audits/transmission-interconnection.md`). It also notes congestion can rise when capacity expands without removing the need for high-cost local generation. [[Grid Strategies]] and line-rating sellers use the totals to argue for building. Both are partly right. The rent is a transfer, but load bears it to the extent rights do not return it, and PJM returned only 55.7% in 2025/26 (65.7% cumulative since 2011/12). The right benefit number is avoided production cost, the measure [[FERC Order 1920|Order 1920]] uses; the rent is useful for finding where constraints bind. In the worked example the rent was 1.67 times the redispatch cost, and in the two-bus case in the [[Grid Fundamentals Field Guide]] it is four times.

**Do rights return congestion to load?** PJM's monitor says no: rights are path-based while congestion is network-based. In 2025/26, 90.0% of congestion came from constraints outside the load's zone, but only 21.4% of ARR MW source outside it, and financial entities held 89.2% of FTRs ([IMM Q2 2026 §13](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)). The other side: the monitor itself rates FTR market structure competitive, and a firm-level New York study found experienced financial traders improve information and liquidity ([Leslie, Energy Economics](https://doi.org/10.1016/j.eneco.2020.105025)). See [[Financial Transmission Right]].

**Should [[Balancing Congestion|balancing congestion]] fall on FTR holders?** PJM excludes it and charges load. The [[US Court of Appeals for the D.C. Circuit|D.C. Circuit]] upheld that on 2018-06-12, finding that including balancing congestion "reduces the efficacy of FTRs as a hedge" ([Case 17-1101](https://media.cadc.uscourts.gov/judgments/docs/2018/06/17-1101-1735492.pdf)). The monitor recommends counting it in FTR value; that has not been adopted.

**Wires, ratings or storage?** Rute and Fitzsimmons pitch line ratings and [[Reconductoring|reconductoring]] as the quick fix. [[ISO New England|New England]]'s external monitor warns the other way: congestion there runs about \$0.39/MWh, transmission cost \$3.4 billion in 2025 against \$1.2 billion for capacity, and "much of the existing transmission is likely uneconomic", though it credits the build-out with lower local reliability costs ([ISO-NE EMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)). New England shows what happens if building continues after the rent is gone.

## Where It Shows Up

| Market | Price data | Constraint and money data |
|---|---|---|
| [[PJM Interconnection\|PJM]] | Data Miner `da_hrl_lmps`, `rt_hrl_lmps`, field `congestion_price_da` / `_rt` | Binding constraints posted after DA clearing (M11 §2.2-2.3); monitor's quarterly §11 (congestion) and §13 ([[Financial Transmission Right\|FTRs]]); monthly Market Operations Report |
| [[Midcontinent Independent System Operator\|MISO]] | `YYYYMMDD_da_expost_lmp.csv`, row `MCC` | `YYYYMMDD_da_bc.xls` binding constraints |
| [[ISO New England\|ISO-NE]] | `WW_DALMP_ISO_YYYYMMDD.csv`, `Congestion Component` | `cong-rev-summary` |
| NYISO | `damlbmp`, `Marginal Cost Congestion` (posted with reversed sign) | Formula N-5 shortfalls in settlement |
| [[Electric Reliability Council of Texas\|ERCOT]] | No [[Locational Marginal Pricing\|LMP]] components; analysts proxy congestion as node price minus hub ([Grid Status](https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md)) | [[Day-Ahead Market\|DAM]] Shadow Prices NP4-191-CD |

Sources: note 10 and note 14 tables, `data/research_notes/EPTR benzeri ABD veri sistemleri/`. Two live checks from those notes: ISO-NE's `.H.INTERNAL_HUB` on 2026-10-30 HE18 had a \$0.01 [[Marginal Congestion Component|congestion component]], and MISO's `EAI.WSTMMP.ARR` had \$35.93 of congestion against [[Indiana Hub]] the same hour ([[Trading and Risk Management Field Guide]]).

## Common Misconceptions

- **"Congestion cost is one number."** [[PJM Interconnection|PJM]]'s H1 2026 total congestion was \$3.54 billion. A Reuters report led with congestion up "43% to \$6 billion", but the \$6.0 billion is the monitor's [[Transmission Constraint Penalty Factor|penalty factor]] contribution, and \$2.1 billion to \$6 billion is +186%, so 43% matches neither ([Reuters via Kitco, 2026-08-21](https://www.kitco.com/news/off-the-wire/2026-08-21/largest-us-grids-transmission-constraint-costs-surge-6-billion-2026); audit in `data/research_notes/audits/grid-fundamentals.md`).
- **"An FTR hedges congestion."** It hedges day-ahead congestion only, and no losses. [[Balancing Congestion|Balancing congestion]] was −\$389.3 million in PJM's H1 2026. At [[ISO New England|ISO-NE]]'s `UN.ALTRESCO13.8ALTR` node on 2026-10-30 HE18, a −\$1.90 basis to the hub was all losses, so an FTR would have paid nothing.
- **"More wires always cut congestion."** PJM's monitor notes it can rise when capacity expands without removing the need for local high-cost generation.
- **"National congestion is measured."** It is [[Regional Transmission Organization|RTO]] data scaled by [[Peak Demand|peak load]].
- **"The [[Marginal Congestion Component|congestion component]] measures congestion at a node."** It measures congestion relative to the [[Reference Point|reference bus]]. See [[Locational Marginal Pricing]].

## Source Conflicts and Limits

- **Rute's arithmetic does not close.** He says [[Grid-Enhancing Technology|grid-enhancing technologies]] could save a quarter to half of congestion cost, which he calls five to ten percent of the overall bill increase, on a claim that congestion was about a tenth of that increase ([[Energy Gang 2026-10-29 The future of the grid Can new technologies deliver more electricity without (Transcript)#^t001538|Energy Gang 15:38]]). A quarter to half of a tenth is 2.5% to 5%, not 5% to 10%. His \$17 to 20 billion also calls a rent-based total a fuel cost.
- **[[Grid Strategies]]' text and table.** The text says congestion was never above \$8 billion before 2021, but its Table C2 shows \$8,776 million in 2018. Its Figure 1 caption calls 2025 "slightly higher" than 2024 while Table C2 shows a 39% rise. This note uses the table (`data/research_notes/audits/transmission-interconnection.md`).
- **[[US Department of Energy|DOE]] versus Grid Strategies for 2024.** DOE's draft gives \$12 billion and Grid Strategies \$12.3 billion; they agree to rounding. DOE's figures come from Utility Dive's report of the draft, not the draft.
- **A typo in [[PJM Interconnection|PJM]]'s Q2 report.** It prints the day-ahead congestion increase as "\$2,3562.8 million"; the endpoints imply \$2,362.7 million (`data/research_notes/wholesale-design.md`).
- **NYISO's sign.** NYISO posts congestion with the opposite sign (its [[Locational Marginal Pricing|LBMP]] training deck, pp. 8 and 32). Tested 2026-12-28 on [[Energy Information Administration|EIA]]'s copies of NYISO's zone prices: only the reversed sign gives every zone the same energy price, in 9,312 of 9,312 congested day-ahead hours (January 2024 to June 2025) and 37,327 of 37,327 real-time intervals of 2025 ([EIA day-ahead file](https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv)).
- **Not read.** [[California Independent System Operator|CAISO]]'s tariff text on congestion components; [[Electric Reliability Council of Texas|ERCOT]]'s protocols on CRR funding; DOE's draft Needs Study itself; the Hausman paper Pomerantz cites. A reported 2026 [[US Court of Appeals for the D.C. Circuit|D.C. Circuit]] ruling on PJM congestion revenues surfaced only as a trade-press headline and is unverified.

## Related

[[Locational Marginal Pricing]] · [[Shadow Price]] · [[Marginal Congestion Component]] · [[Power Transfer Distribution Factor]] · [[Reference Point]] · [[Congestion Revenue]] · [[Balancing Congestion]] · [[Financial Transmission Right]] · [[Auction Revenue Right]] · [[Self-Scheduled FTR]] · [[Target Allocation]] · [[Revenue Adequacy]] · [[FTR Payout Ratio]] · [[Hub-to-Node Basis]] · [[Up-to Congestion Transaction]] · [[Transmission Constraint Penalty Factor]] · [[Thermal Limit]] · [[N-1 Criterion]] · [[Dynamic Line Rating]] · [[Reconductoring]] · [[Grid-Enhancing Technology]] · [[FERC Order 881]] · [[FERC Order 1920]] · [[Market Efficiency Project]] · [[Merchant Transmission Investment]] · [[Grid Strategies]] · [[Transmission and Interconnection Field Guide]] · [[Grid Fundamentals Field Guide]] · [[Trading and Risk Management Field Guide]] · [[Wholesale Power Market Design Field Guide]]
