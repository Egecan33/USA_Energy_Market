---
type: concept
title: Demand Response
aliases:
- DR
- load management
- load response
pillars:
- demand-load-growth
- storage-flexibility
tags:
- pillar/demand-load-growth
- pillar/storage-flexibility
status: draft
created: '2026-11-02'
updated: '2026-12-28'
as_of: '2026-11-04'
sources:
- https://www.govinfo.gov/content/pkg/FR-2011-03-24/pdf/2011-6490.pdf
- https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28
- https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf
- https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf
- https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf
- https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf
- https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf
- https://cdn.misoenergy.org/BPM-026%20Demand%20Response49596.zip
- https://www.spp.org/documents/31617/Net%20Benefits%20Test%20Documentation%20and%20History.pdf
- https://www.spp.org/documents/78008/Net%20Benefit%20Test%20Results%20Summary_All_hours_Nov2026.docx
- https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf
- https://www.law.cornell.edu/supremecourt/text/14-840
- https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260729-el26-4-000.pdf
- https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
- https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf
- https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf
---

> A paid reduction in electricity use relative to what a customer would otherwise have consumed.

Demand response is load that the grid can call down. A factory, a school, a fleet of thermostats or a [[Data Center|data center]] agrees to cut its draw when the operator or utility asks, or when prices are high, and is paid for the MW or MWh it did not use. It matters for three reasons. It is the fastest resource to add: [[Paul Segal]], CEO of [[LS Power]], puts a new demand response customer at days, against four to five years for a gas plant and ten or more for a large transmission line ([[Energy Gang 2026-03-17 A power producer’s view of keeping the lights on. What does rising electricity (Transcript)#^t002525|Energy Gang 25:25]]). It is a large share of the capacity that [[PJM Interconnection|PJM]] and [[Midcontinent Independent System Operator|MISO]] count on in a shortage: 7,017.4 MW of [[Unforced Capacity|UCAP]] cleared in PJM's [[2028-2029 Base Residual Auction|2028/29 auction]] ([BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). And it has a measurement problem no generator has. A generator's output is metered; a load reduction is the gap between a meter and an estimate of what the customer would have used. Every dispute about demand response, from how much to pay it to whether it is real capacity, starts with that estimate.

## How It Works

There are four broad forms, and the same customer can sit in several of them.

1. **Capacity demand response.** The resource clears in a [[Capacity Market|capacity market]] and must reduce when the operator declares an emergency. In PJM these are [[Emergency Demand Response|emergency]] and [[Pre-Emergency Load Management Reduction|pre-emergency load management]] resources, measured by [[Firm Service Level]] or [[Guaranteed Load Drop]]; FSL registrations are 99.77% of nominated MW ([PJM IMM Q2 2026 §6, Table 6-14](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)). Almost 95% of MISO's demand response is [[Load Modifying Resource|Load Modifying Resources]], reachable only after an emergency declaration ([MISO IMM 2025 SOM, p.xvi](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)).
2. **[[Economic Demand Response|Economic demand response]].** The resource bids a reduction into the energy market like a generator and is paid the [[Locational Marginal Pricing|LMP]] under [[FERC Order 745|Order 745]], but only when a monthly [[Net Benefits Test|net benefits test]] says paying it saves load money (below).
3. **Reserves and [[Frequency Regulation|regulation]].** Loads can sell [[Ancillary Service|ancillary services]]. In [[Electric Reliability Council of Texas|ERCOT]] at end-2025, 505 non-controllable [[Load Resource|load resources]] held 10,550 MW and provided on average 1,480 MW of [[Responsive Reserve Service|RRS]], tripped by under-frequency relay; controllable load resources averaged only 240 MW, all crypto ([ERCOT IMM 2025 SOM, pp.14, 37](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). PJM demand response earned \$30.0 million of the \$411.7 million regulation market in H1 2026 ([PJM IMM Q2 2026 §10, pp.731, 737](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)).
4. **Retail and utility programs.** A utility or retailer pays customers to cut use on stress days, or prices the bill so they do it on their own: [[Time-of-Use Rate|time-of-use rates]], [[Coincident Peak|coincident-peak]] charges such as ERCOT's [[Four Coincident Peak|4CP]], thermostat and battery programs, and [[Virtual Power Plant|virtual power plants]]. These never touch the wholesale settlement directly, though they change the load the operator sees.

Wholesale demand response reaches the market through a [[Curtailment Service Provider|curtailment service provider]] (CSP) or aggregator, and the market is concentrated. In PJM the top four CSPs hold 89.2% of committed demand response [[Unforced Capacity|UCAP]] for 2026/27, an [[Herfindahl-Hirschman Index|HHI]] of 3131 ([PJM IMM Q2 2026 §6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)). Who the customers are surprises people: PJM's 2026/27 nominated MW is 43.3% industrial, 10.4% schools and 4.9% residential (9,040 locations), and 18.2% relies on [[Behind-the-Meter Generation|onsite generation]], 79.3% of that diesel and limited to 100 hours a year (same source).

The legal basis is federal. The [[US Supreme Court|Supreme Court]] held in *[[FERC v. Electric Power Supply Association|FERC v. EPSA]]* (2016-01-25) that [[Federal Energy Regulatory Commission|FERC]] may regulate wholesale compensation for demand response, because the rule governs practices that directly affect wholesale rates and FERC "has not regulated [[Sales to Ultimate Customers|retail sales]]" ([opinion](https://www.law.cornell.edu/supremecourt/text/14-840)). [[FERC Order 2222|Order 2222]] (2020-09-17) then required [[Regional Transmission Organization|RTOs]] to let [[DER Aggregation|DER aggregations]] provide every service they can technically provide, but it is not yet live in PJM (2028-02-02) or MISO (2030) ([PJM IMM Q2 2026 §6, p.502](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf); [[Storage and Flexibility Field Guide]]).

| Market | Main wholesale forms | Measured against | Energy payment |
|---|---|---|---|
| [[PJM Interconnection\|PJM]] | Capacity (emergency, pre-emergency), economic, reserves, regulation | [[Peak Load Contribution\|PLC]], FSL, [[Customer Baseline\|CBL]] | LMP when DA LMP ≥ net benefits threshold, paid as [[Uplift\|uplift]] |
| [[Midcontinent Independent System Operator\|MISO]] | Load Modifying Resources (about 95%), DRR Type I and II | Not read for this note | Dispatched either way; who pays depends on the threshold |
| [[ISO New England\|ISO-NE]] | Demand response resources | Not read | Offers below the Demand Reduction Threshold Price are treated as equal to it |
| [[Electric Reliability Council of Texas\|ERCOT]] | Load resources in RRS, [[Emergency Response Service]], [[Aggregate Distributed Energy Resource\|ADER]] pilot | Not read | No capacity market; 4CP is a retail transmission charge |

Sources for the table: [M28 §11](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf), [MISO BPM-026-r14](https://cdn.misoenergy.org/BPM-026%20Demand%20Response49596.zip), [ISO-NE Market Rule 1](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) and the ERCOT monitor's report, all as read in `data/research_notes/EPTR benzeri ABD veri sistemleri/12-calc-reserves-scarcity-as.md`, Calculations 5.2 and 5.3.

## How It Is Calculated

### The baseline: PJM's customer baseline load

An economic resource is paid for the gap between its [[Customer Baseline|customer baseline load]] (CBL) and its meter. PJM's default weekday method, "3 Day Type with Symmetric Additive Adjustment", is ([PJM OA Sch. 1 §3.3A.2-3.3A.3](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf), page effective 2026-02-02 under ER26-284-000; confirmed in `17-verification-calc-a.md`, G4):

$$
\mathrm{CBL}_h=\frac14\sum_{d\in D^{4}}L_{d,h},\qquad
\mathrm{[[State Agreement Approach|SAA]]}=\frac13\sum_{h\in W}L^{\mathrm{event}}_{h}-\frac13\sum_{h\in W}\mathrm{CBL}_h,\qquad
\mathrm{Red}_h=\mathrm{CBL}_h+\mathrm{SAA}-L^{\mathrm{meter}}_h
$$

- $L_{d,h}$: the customer's load on day $d$ in hour $h$, kWh.
- $D^4$: the highest four of the five most recent eligible weekdays in the prior 45 days, ranked by usage over the event hours. [[NERC Holiday|NERC holidays]], weekends, event days and days under 25% of the five-day mean are excluded. Weekends and holidays use the highest two of three.
- $W$: the three hours ending one hour before the event starts.
- $\mathrm{SAA}$: the symmetric additive adjustment, kWh, which shifts the baseline up or down to match how the customer was running that morning.
- $\mathrm{Red}_h$: the reduction paid for in hour $h$, kWh.

[[PJM Interconnection|PJM]] Manual 11 §10.2.5 caps the method's relative root mean squared error at 20% ([M11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)). That the ranking uses event-hour usage is note 17's reading of "average daily event period usage", not a quoted rule.

### Paying full LMP: the Order 745 net benefits test

[[FERC Order 745|Order 745]] (76 FR 16658, 2011-03-24) requires an [[Regional Transmission Organization|RTO]] to pay demand response "the market price for energy for these reductions when these demand response resources have the capability to balance supply and demand and when payment of the market price for energy to these resources is cost-effective as determined by a [[Net Benefits Test|net benefits test]]", with costs going "proportionally to all entities that purchase from the relevant energy market in the area(s) where the demand response reduces the market price" ([18 CFR 35.28(g)(1)(v)](https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28); [Order 745, FR PDF](https://www.govinfo.gov/content/pkg/FR-2011-03-24/pdf/2011-6490.pdf)).

The test exists because of the billing unit effect. Let $L$ be load before the reduction in MWh, $d$ the reduction in MWh, $P_0$ the price before and $P_1$ the price after, both \$/MWh. Generators are paid $P_1$ on $L-d$, demand response is paid $P_1$ on $d$, and the remaining load $L-d$ funds both:

$$
\text{Cost per MWh to remaining load}=\frac{L P_1}{L-d},\qquad
\text{Net benefit}\iff \frac{L P_1}{L-d}<P_0\iff (P_0-P_1)(L-d)>P_1 d
$$

For a small $d$ the condition becomes $\Delta P/P>\Delta Q/Q$: the percentage fall in price must exceed the percentage fall in billing units. On a supply curve $P(x)$ the threshold $x^*$ is where supply elasticity equals one, $P(x^*)=x^*P'(x^*)$ (note 12, Calculation 5.1; algebra re-derived in note 17).

Each RTO turns that into one \$/MWh number per month, posted by the 15th of the prior month. PJM takes the same calendar month's offers from the prior year, scales 85% of each offer by forward-over-spot fuel prices ([[Henry Hub]], [[New York Harbor]] No. 2 oil, and a coal mix of 20% Powder River, 50% [[Northern Appalachia]], 30% [[Central Appalachia]]), averages daily supply curves, fits them by non-linear least squares and finds the point where "the price elasticity of supply is equal to 1" ([M11 §10.3.4, PDF pp.193-194](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)). [[Southwest Power Pool|SPP]] fits ([SPP NBT documentation, 2012](https://www.spp.org/documents/31617/Net%20Benefits%20Test%20Documentation%20and%20History.pdf)):

$$
P(x)=A+Bx+Cx^2+Dx^3+e^{Fx+G}
$$

with $x$ in GW and $P$ in \$/MWh, after scaling 90% of each offer by a fuel adjustment factor. [[ISO New England|ISO-NE]]'s Demand Reduction Threshold Price is $P_{th}\times FPI_c/FPI_h$, a base threshold scaled by the ratio of current to historical fuel price indices ([Market Rule 1, PDF p.79](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf); the printed minus sign is a lost fraction bar, per `17-verification-calc-a.md`).

### Settlement and allocation in PJM

$$
\mathrm{Credit}=\begin{cases}Q^{DA}\cdot \mathrm{[[Locational Marginal Pricing|LMP]]}^{DA} & \mathrm{LMP}^{DA}\ge \mathrm{NBT}\\ 0 & \text{otherwise}\end{cases},\qquad
\mathrm{Charge}_p=\text{Total Credits}\times\frac{\mathrm{Load}_p+\mathrm{Exports}_p}{\sum_{z\in Z}(\mathrm{Load}_z+\mathrm{Exports}_z)}
$$

- $Q^{DA}$: cleared day-ahead reduction, MWh. $\mathrm{NBT}$: the month's net benefits threshold, \$/MWh.
- $Z$: zones whose real-time LMP was at or above the threshold. $\mathrm{Load}_p$, $\mathrm{Exports}_p$: participant $p$'s real-time MWh in those zones.

Real-time deviations from the day-ahead reduction settle at real-time LMP ([M28 §11](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf)). PJM's words: a cleared reduction bid "when the applicable zonal or aggregate day-ahead LMP is less than the price determined under the Net Benefits Test for that month, will not be compensated by PJM for the reduction". [[Midcontinent Independent System Operator|MISO]] keeps the resource dispatched below its threshold but charges the [[Load-Serving Entity|LSE]] behind it instead of all buyers ([BPM-026-r14](https://cdn.misoenergy.org/BPM-026%20Demand%20Response49596.zip)). In PJM these energy payments are [[Uplift|uplift]], not covered by LMP revenue ([PJM IMM Q2 2026 §6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)).

### Capacity performance: two metrics that differ in one symbol

$$
\mathrm{Perf}^{\mathrm{PJM}}=\frac{\mathrm{PLC}-L}{\mathrm{PLC}-\mathrm{[[Firm Service Level|FSL]]}},\qquad
\mathrm{Perf}^{\mathrm{[[Independent Market Monitor|IMM]]}}=\frac{\mathrm{CBL}-L}{\mathrm{CBL}-\mathrm{FSL}}
$$

All terms in MW. $\mathrm{PLC}$ is the customer's [[Peak Load Contribution|peak load contribution]], its share of the [[Coincident Peak|coincident peak]]; $L$ is metered load in the event; $\mathrm{FSL}$ is the level it must reduce to; $\mathrm{CBL}$ is the baseline for that day. PJM uses the first and its monitor argues for the second ([PJM IMM Q2 2026 §6, pp.488-489](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)). The gap is largest in winter, when a customer's load sits well below its summer PLC.

## Worked Example

All inputs are illustrative, from note 17 G4, note 12 Calculations 5.1 and 5.3 and the [[Storage and Flexibility Field Guide]], re-run in Python with NumPy for this note.

**1. A [[PJM Interconnection|PJM]] economic event.** Event HE15-HE16 on a weekday, starting 14:00, so $W$ is HE11-HE13. The five candidate days average 1,015, 965, 997.5, 767.5 and 1,010 kWh over the event hours, so the 767.5 day drops.

| Hour | HE11 | HE12 | HE13 | HE14 | HE15 | HE16 |
|---|---:|---:|---:|---:|---:|---:|
| [[Customer Baseline\|CBL]], kWh | 882.5 | 930.0 | 960.0 | 983.75 | 1,001.25 | 992.5 |

Event-day usage in $W$ is 920, 960 and 1,000 kWh, a mean of 960, against a CBL mean of 924.17. So $\mathrm{[[State Agreement Approach|SAA]]}=+35.83$ kWh: the customer was running hot that morning and the baseline moves up. Metered load is 700 and 720 kWh, so the reductions are $1{,}001.25+35.83-700=$ **337.08 kWh** and $992.5+35.83-720=$ **308.33 kWh**. At [[Locational Marginal Pricing|LMPs]] of \$85 and \$92, both above the threshold, the credit is \$28.65 + \$28.37 = **\$57.02**. Without the adjustment the reductions would be 301.25 and 272.5 kWh and the credit \$50.68, so the morning adjustment raises the payment by 12.5% here.

**2. The [[Net Benefits Test|net benefits test]].** [[Southwest Power Pool|SPP]]'s own appendix cases:

| Case | $L$ | $P_0$ | $P_1$ | $d$ | Load cost per MWh | $(P_0-P_1)(L-d)$ | $P_1 d$ | Result |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 90 | 40 | 38 | 5 | 40.24 | 170 | 190 | Net cost |
| 2 | 100 | 50 | 45 | 5 | 47.37 | 475 | 225 | Net benefit |

In case 1 the 5 MWh reduction cuts price by \$2, but remaining load pays \$40.24/MWh against \$40 before: the billing unit effect wins. In case 2 the curve is steeper and load saves \$2.63/MWh.

**3. Who pays.** 10 MWh cleared at \$62 against a \$30 threshold earns **\$620**; at \$25 it earns nothing. A participant with 1,200 of 30,000 MWh of real-time load in the zones above the threshold pays $620\times0.04=$ **\$24.80**.

**4. The capacity metric.** A site with PLC 10 MW, [[Firm Service Level|FSL]] 4 MW, a winter baseline of 6 MW and event load of 4.5 MW scores 91.7% on PJM's metric and 75.0% on the monitor's. PJM credits it with 5.5 MW of reduction, of which only 1.5 MW was load that would otherwise have run that day.

**5. What capacity is worth.** One MW of installed demand response at PJM's 2028/29 price of \$325/MW-day and a 91% [[ELCC Class Rating|class rating]] earns $1\times0.91\times325\times365=$ **\$107,949 a year**. The 7,017.4 MW [[Unforced Capacity|UCAP]] that cleared took about \$832 million ($7{,}017.4\times325\times365$; [[Capacity Markets and Resource Adequacy Field Guide]]).

The real SPP thresholds sit near the illustrative ones: \$29.18/MWh for November 2026, and a range of \$25.19 to \$54.53 over November 2025 to November 2026, a mean of \$36.06 ([SPP results, November 2026](https://www.spp.org/documents/78008/Net%20Benefit%20Test%20Results%20Summary_All_hours_Nov2026.docx)). The threshold tracks gas, so the hours in which demand response is paid full LMP move with fuel prices.

## Current State

Dated 2026-11-04.

- **[[PJM Interconnection|PJM]] is calling it more.** PJM called demand response on nine days in 2026, and on 15 days across 2025-26 against eight in all of 2015-24 ([PJM Inside Lines, 2026-10-15](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)). On 2026-07-02 and 07-03 it deployed pre-emergency and emergency load management across the [[Regional Transmission Organization|RTO]], about 6,113 MW and 5,037 MW, with no [[Performance Assessment Interval|PAI]] declared ([PJM, 2026-08-03, pp.5-7](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/disrs/2026/20260803/20260803-item-05---july-hot-weather-and-load-management-events---presentation.pdf)). From 2028/29, demand resources are also assessed in non-PAI events at 50% of the [[Capacity Performance|non-performance charge rate]] ([Manual 18 §8.4B, pp.184-185](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)).
- **Payments are up sharply.** PJM demand response revenue was \$387.8 million in H1 2026, up 149.3%, 85% of it [[Emergency Demand Response|emergency demand response]] ([PJM IMM Q2 2026 §6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)); Utility Dive puts 2025 at \$523.5 million, up 240% ([Utility Dive](https://www.utilitydive.com/news/google-voltus-vpp-virtual-power-pjm/833717/)). PJM ended [[Energy Efficiency|energy efficiency]] payments on 2026-06-01 ([[Independent Market Monitor|IMM]] §6).
- **But capacity volume is flat.** 7,017.4 MW [[Unforced Capacity|UCAP]] cleared for 2028/29, down about 300 MW, with zero [[Price Responsive Demand]] offers and no [[DER Aggregation|DER aggregation]] offers despite first eligibility ([BRA report, pp.15, 17, 19](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). Pre-registration for the 2029/30 auction closes 2026-11-09 ([PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx)).
- **Measurement access widened.** On 2026-07-29 [[Federal Energy Regulatory Commission|FERC]] granted in part the [[Voltus and Mission data v. PJM|Voltus and Mission:data complaint]] (EL26-4), holding that barring [[Statistical Sampling|statistical sampling]] where interval data is not reasonably available is [[Just and Reasonable Standard|unjust and unreasonable]]. It called sampling "less accurate" than interval data and still valid at PJM's 90% confidence and ±10% standard ([196 FERC ¶ 61,074](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260729-el26-4-000.pdf)). The replacement rate went to a [[Paper Hearing|paper hearing]]; no final order was found.
- **Accountability tightened in [[Midcontinent Independent System Operator|MISO]].** FERC largely accepted tougher penalties on MISO [[Load Modifying Resource|LMRs]], effective 2027-06-01. LMRs cleared 9.1 GW of demand response and 4.3 GW of [[Behind-the-Meter Generation|behind-the-meter generation]], 9.4% of summer planning resources ([Utility Dive, 2026-10-28](https://www.utilitydive.com/news/ferc-miso-penalties-demand-side-resource-lmr/873006/)).
- **[[Frequency Regulation|Regulation]]-only participants.** FERC approved PJM's "[[Economic Demand Response|Economic Load Response]] Regulation Only" participants on 2026-05-05 over the monitor's objection, letting them inject for regulation (ER26-846; IMM §6).
- **Large loads are being folded in.** FERC rejected PJM's [[Interim Resource Adequacy Service|IRAS]] on 2026-10-09, under which New [[Large Load|Large Loads]] without capacity would have reduced before [[Pre-Emergency Load Management Reduction|pre-emergency load management]]; Commissioner [[David Rosner|Rosner]] added that mandatory curtailment before voluntary demand response must be justified ([197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf)). In Texas, [[Texas Senate Bill 6|SB 6]] requires [[Electric Reliability Council of Texas|ERCOT]] to procure demand reductions competitively from loads of at least 75 MW with at least 24 hours' notice ([SB 6](https://capitol.texas.gov/tlodocs/89R/billtext/html/SB00006F.htm)), the [[Large Load Demand Management Service]].

## What Practitioners Say

- **Higher prices have not brought more [[PJM Interconnection|PJM]] demand response.** Segal says participation barely rose although capacity prices went from almost nothing to a meaningful payment ([[Catalyst with Shayle Kann 2026-02-12 PJM and ERCOT navigate a capacity rollercoaster (Transcript)#^t000840|Catalyst with Shayle Kann 8:40]]). His explanation is churn: providers were paid for years but rarely dispatched, and now that PJM calls them more often, some customers will quit as others join ([[Catalyst with Shayle Kann 2026-02-12 PJM and ERCOT navigate a capacity rollercoaster (Transcript)#^t001000|Catalyst with Shayle Kann 10:00]]). He adds that the [[Effective Load Carrying Capability|ELCC]] adjustment means demand response gets meaningfully less than the gross clearing price ([[Catalyst with Shayle Kann 2026-02-12 PJM and ERCOT navigate a capacity rollercoaster (Transcript)#^t001101|Catalyst with Shayle Kann 11:01]]). The [[Base Residual Auction|BRA]] data agree on direction: cleared demand response fell about 300 MW for 2028/29. [[LS Power]] owns generation, which competes with demand response for the same capacity dollars.
- **Participation is the binding input for residential programs.** [[Nick Chaset]] of Uplight says a strong US utility program reaches 5% to 20% participation ([[Volts 2026-10-21 Can distributed energy work around American utilities (Transcript)#^p0008|Volts ¶8]]), and that devices bought for daily load shifting can then be called on 10 to 20 stress days a year at almost no extra acquisition cost ([[Volts 2026-10-21 Can distributed energy work around American utilities (Transcript)#^p0137|Volts ¶137]]). He treats non-response statistically, assuming 2,000 to 5,000 of every 100,000 thermostats fail at any time ([[Volts 2026-10-21 Can distributed energy work around American utilities (Transcript)#^p0155|Volts ¶155]]). Uplight sells these programs.
- **Thermostats and EV chargers deliver less than [[Installed Capacity Rating|nameplate]].** Cole Ashman says thermostat events raise load on both sides of the window, from pre-cooling and recovery ([[Volts 2026-09-23 Do small residential batteries make sense (Transcript)#^p0160|Volts ¶160]]), and cites unnamed studies putting average EV charger reduction near 400 W against 7 to 8 kW in theory ([[Volts 2026-09-23 Do small residential batteries make sense (Transcript)#^p0164|Volts ¶164]]). Ashman runs Pila, and he makes the comparison in favor of the small residential batteries the episode is about.
- **Utilities run it at scale.** [[Duke Energy]] reports over 1 million enrolled customers and about 2,000 MW of winter and 2,500 MW of summer capability ([[USEA Power Sector Podcast 2026-05-19 USEA Power Sector Podcast Episode 243 Duke Energy Director for (Transcript)#^t000732|USEA Power Sector Podcast 7:32]]), and runs 30 to 36 battery events a year ([[USEA Power Sector Podcast 2026-05-19 USEA Power Sector Podcast Episode 243 Duke Energy Director for (Transcript)#^t000224|USEA Power Sector Podcast 2:24]]). These are the utility's own figures.
- **In Texas, the price is the program.** Matt Boms argues [[Four Coincident Peak|4CP]], for all its faults, is still the most effective form of demand response in Texas ([[Energy Capital Podcast 2026-08-26 The Texas Energy Fund's first co-op loan (Transcript)#^p0031|Energy Capital Podcast ¶31]]). [[Public Utility Commission|PUC]] Chairman [[Thomas Gleeson]] says usage falls on expected 4CP days and the forecasting risk sits with the companies chasing the interval ([[Energy Capital Podcast 2026-06-10 Inside the PUC's Cost-Allocation Overhaul with PUC Chairman Gleeson (Transcript)#^p0087|Energy Capital Podcast ¶87]]). [[Electric Reliability Council of Texas|ERCOT]] estimates load fell about 1,500 MW in the August 2025 interval, and its monitor says this can weaken [[Scarcity Pricing|scarcity pricing]] ([ERCOT IMM 2025 SOM, p.31](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).
- **Curtailment order.** [[Todd Snitchler]], CEO of the [[Electric Power Supply Association]], cites [[David Rosner|Rosner]]'s concurrence to argue that mandatory curtailment should not come before voluntary demand response ([[POLITICO Energy 2026-10-19 Electricity demand is soaring. Todd Snitchler is trying to get ahead of it (Transcript)#^t001251|POLITICO Energy 12:51]]).
- **[[Flexible Data Center|Data center flexibility]] has to be enforceable.** [[Varun Sivaram]] accepts that demand response has historically performed poorly and says any flexibility promise traded for a faster connection must be legally and technically enforceable ([[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0087|Volts ¶87]]). Tom Falcone reports that many large data centers say no price would make them accept interruption, though some might for faster [[Interconnection|interconnection]] ([[Interchange Recharged 2026-03-10 The grid nobody planned for public power, hyperscalers and the race to (Transcript)#^t003351|Interchange Recharged 33:51]]).
- **It is not a substitute for building.** Jane Flegal argues efficiency, demand response and VPPs cannot deliver a grid roughly twice as large within about fifteen years ([[Shift Key with Robinson Meyer 2026-02-27 The Peril of Talking About Electricity Affordability (Transcript)#^t000641|Shift Key with Robinson Meyer 6:41]]).

## Open Debates

**Is demand response real capacity?** [[PJM Interconnection|PJM]]'s monitor says no. On [[Winter Storm Fern]] (2026-01-25) resources delivered 1,538 of 2,649 expected MWh, or 58.1%, on its [[Customer Baseline|CBL]] metric, with no penalty because no [[Performance Assessment Interval|PAI]] was declared. It calls the demand response rating "significantly overstated" and notes PJM raised the derating factor from 76% to 94% ([PJM IMM Q2 2026 §6, pp.30-31](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf); confirmed in `data/research_notes/audits/capacity-adequacy.md`). [[Midcontinent Independent System Operator|MISO]] enforcement included [[Voltus]]'s \$10.9 million penalty plus \$7.1 million disgorgement ([Utility Dive](https://www.utilitydive.com/news/ferc-miso-penalties-demand-side-resource-lmr/873006/)). On the other side, [[Federal Energy Regulatory Commission|FERC]] found sampling valid in [[Voltus and Mission data v. PJM|EL26-4]], and New York's demand response shaved nearly 1 GW off the 2025-06-24 peak ([NYISO SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)). The Fern figure deserves weight, but it is one event in three zones (BGE, DOM, PEPCO), using pre-emergency resources only, on the monitor's chosen metric and with no penalty behind it. With nine calls in 2026, measured performance is now accumulating and should settle this better than argument.

**Should it be paid full [[Locational Marginal Pricing|LMP]]?** [[FERC Order 745|Order 745]] says yes, inside the [[Net Benefits Test|net benefits test]], and *EPSA* upheld the rule. PJM's monitor would pay $(\mathrm{LMP}_t-G)\,Q_t$, where $G$ is the generation component of the retail rate in \$/MWh, and argues the net benefits test exists only because paying full LMP is illogical ([PJM IMM Q2 2026 §6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)). The [[US Supreme Court|Supreme Court]] upheld the rule, including payment of LMP rather than LMP minus the retail rate, as summarized by [Hogan, 2016-02-15](https://lmpmarketdesign.com/papers/Hogan_DR_pricing_021516.pdf), a secondary source not checked against the opinion's compensation passage. The rule in force is the Commission's; the monitor's formula is a proposal.

**Inside the market or outside it?** [[Electric Reliability Council of Texas|ERCOT]]'s monitor opposes [[NPRR 1296]], residential demand response outside the market, because it would suppress \$1.5 billion a year in generator revenue while paying residents \$30 to \$50 a year for 50 to 80 hours of curtailment. It accepts ADERs because they are dispatched in the market ([ERCOT IMM 2025 SOM, pp.14, 33-35](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). Texas state representative [[Rafael Anchía]] takes the opposite view, arguing that industrials arbitrage the energy market and push costs onto average consumers, and that the answer is to open it to consumer demand response ([[Energy Capital Podcast 2026-10-21 Texas energy heads into the 2027 session (Transcript)#^p0143|Energy Capital Podcast ¶143]]).

**Prices or programs?** Bruce Nordman argues prices should coordinate most distributed load, with VPPs kept for services like emergency reduction within one to two seconds of a plant or line failure ([[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0076|Volts ¶76]]). Pier LaFarge warns that real-time price-responsive devices favor richer customers with time and money to engage ([[Volts 2026-05-20 Sooner than you think, electricity is going to be cheap, abundant, and boring (Transcript)#^p0138|Volts ¶138]]).

## Where It Shows Up

- **[[PJM Interconnection|PJM]].** Monthly net benefits thresholds on pjm.com. Demand response revenue, nominations, Fern performance (Table 6-26) and CSP concentration in the monitor's quarterly §6. Settlement statements are private.
- **[[Southwest Power Pool|SPP]].** Monthly threshold results on the [net benefits test page](https://www.spp.org/markets-operations/net-benefits-test/), fetched 2026-11-01 with results through November 2026.
- **[[Midcontinent Independent System Operator|MISO]] and [[ISO New England|ISO-NE]].** MISO posts its Net Benefits Price Threshold under market settlements; ISO-NE posts its threshold by the 15th of the prior month.
- **Capacity.** Cleared [[Demand Resource|demand resource]] MW in each [[Base Residual Auction]] report; class ratings in PJM's [ELCC class ratings](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-bra-elcc-class-ratings.pdf).
- **Peak data.** PJM's preliminary [[Unrestricted Peak Load|unrestricted peak]] of 168,158 MW on 2026-07-02 adds back about 6,113 MW of demand response; the metered peak was lower ([[Capacity Markets and Resource Adequacy Field Guide]]). Comparing a PJM peak with [[Hourly and Daily Balancing Authority Operations Report|EIA-930]] without that add-back produces a false gap.

## Common Misconceptions

- **"Demand response means a factory turning off."** Industrial is 43.3% of [[PJM Interconnection|PJM]]'s 2026/27 nominated MW; schools are 10.4%, and 18.2% is [[Behind-the-Meter Generation|onsite generation]], mostly diesel.
- **"[[FERC Order 745|Order 745]] means demand response always gets [[Locational Marginal Pricing|LMP]]."** Only above the month's threshold. Below it PJM pays nothing and [[Midcontinent Independent System Operator|MISO]] shifts the charge to the [[Load-Serving Entity|LSE]] behind the resource.
- **"A MW of demand response is a MW of generation."** Its rating is 90% to 92% in PJM's class ratings for 2027/28 to 2029/30 ([[Capacity Markets and Resource Adequacy Field Guide]]), its performance is measured against an estimate, and much of it is reachable only in emergencies.
- **"[[FERC Order 2222|Order 2222]] is done."** Issued in 2020, it takes effect in PJM on 2028-02-02 and in MISO in 2030, and PJM's first eligible auction drew no [[DER Aggregation|DER aggregation]] offers. In NYISO only one demand response resource had moved to the [[Distributed Energy Resource|DER]] model by June 2025.
- **"VPP GW equals firm capacity."** A 16.8 GW offer from three home-energy firms counts about 9 GW of HVAC on a one-hour peak-shift basis ([Utility Dive](https://www.utilitydive.com/news/3-home-energy-providers-offer-168-gw-of-distributed-capacity-to-utilities/823676/)). See [[Virtual Power Plant]].

## Source Conflicts and Limits

- **[[Electric Reliability Council of Texas|ERCOT]] has demand response.** Segal says ERCOT "doesn't really have a demand response mechanism" ([[Catalyst with Shayle Kann 2026-02-12 PJM and ERCOT navigate a capacity rollercoaster (Transcript)#^t002721|Catalyst with Shayle Kann 27:21]]). ERCOT runs load resources in [[Responsive Reserve Service|RRS]], [[Emergency Response Service]] and the [[Aggregate Distributed Energy Resource|ADER pilot]], and crypto miners are 64% of ERS volume ([ERCOT IMM, pp.14, 37](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). Read his claim as "no capacity-paid demand response", which is true.
- **The [[Voltus and Mission data v. PJM|EL26-4]] 4.9 GW figure.** Press accounts said [[Federal Energy Regulatory Commission|FERC]] accepted that [[PJM Interconnection|PJM]] loses at least 4.9 GW of capacity ([Canary](https://www.canarymedia.com/articles/virtual-power-plants/federal-ruling-virtual-power-plants-pjm)). In the order the number appears only as the complainants' contention, which PJM disputed and the monitor called speculative, and the Commission's determination does not rest on it ([[Storage and Flexibility Field Guide]]). This note follows the order.
- **[[Midcontinent Independent System Operator|MISO]] [[Load Modifying Resource|LMR]] penalty order date.** The Storage field guide dates FERC's acceptance 2026-10-23 from Utility Dive's 2026-10-28 report; the Wholesale field guide carries [[RTO Insider]]'s 2026-10-26 article date for docket ER26-1882 and says the order date was not read (`data/research_notes/audits/wholesale-design.md`). Neither source is the order. Treat the date as late October 2026.
- **PJM's entry threshold.** Bryan Lee says PJM demand response has a 1 MW entry point ([[The Energy Markets Podcast 2026-09-15 S5E8 Microgrid Maven Elisa Wood discusses state of play for (Transcript)#^p0024|The Energy Markets Podcast ¶24]]). He gives no source and no PJM manual read for this note confirms it.
- **The 50 MW large-load threshold.** Kevin Berkemeyer says PJM's board approved a construct in January under which loads above 50 MW bring their own capacity to avoid curtailment in pre-emergency events ([[Currents 2026-10-22 Ep370 Bring Your Own Capacity Powering Data Centers With Distributed Energy (Transcript)#^t000633|Currents 6:33]]). The 2026-01-16 board letter is recorded in the [[Demand and Load Growth Field Guide]] without that threshold, and FERC rejected the [[Interim Resource Adequacy Service|IRAS]] filing on 2026-10-09. Treat the threshold as unverified and the construct as not in effect.
- **Not read.** [[Customer Baseline|CBL]] methods for MISO, NYISO, [[ISO New England|ISO-NE]] and [[Southwest Power Pool|SPP]]; PJM's, MISO's, NYISO's and ISO-NE's threshold values for November 2026; what SPP does below its threshold. [[FERC Order 745|Order 745]]'s survival unchanged in every tariff was checked for PJM, ISO-NE, NYISO and MISO current text and an SPP 2012 method plus 2026 results.

## Related

[[FERC Order 745]] · [[Net Benefits Test]] · [[Customer Baseline]] · [[Peak Load Contribution]] · [[Firm Service Level]] · [[Guaranteed Load Drop]] · [[Emergency Demand Response]] · [[Economic Demand Response]] · [[Pre-Emergency Load Management Reduction]] · [[Load Modifying Resource]] · [[Load Resource]] · [[Emergency Response Service]] · [[Four Coincident Peak]] · [[Coincident Peak]] · [[Price Responsive Demand]] · [[Curtailment Service Provider]] · [[Virtual Power Plant]] · [[DER Aggregation]] · [[FERC Order 2222]] · [[Load Flexibility]] · [[Large Load]] · [[Capacity Performance]] · [[Effective Load Carrying Capability]] · [[Uplift]] · [[Scarcity Pricing]] · [[Locational Marginal Pricing]] · [[Storage and Flexibility Field Guide]] · [[Capacity Markets and Resource Adequacy Field Guide]] · [[Demand and Load Growth Field Guide]]
