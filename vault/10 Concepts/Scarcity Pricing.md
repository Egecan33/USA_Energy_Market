---
type: concept
title: Scarcity Pricing
aliases:
- shortage pricing
- scarcity price
- shortage price
pillars:
- capacity-adequacy
- grid-fundamentals
- regional-markets
- wholesale-design
tags:
- pillar/capacity-adequacy
- pillar/grid-fundamentals
- pillar/regional-markets
- pillar/wholesale-design
status: draft
created: '2026-11-02'
updated: '2026-12-28'
as_of: '2026-11-04'
sources:
- https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28
- https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf
- https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip
- https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
- https://lmpmarketdesign.com/papers/Back_Cast_of_Interim_Solution_B_Improve_Real_Time_Scarcity_Pricing_Whitepaper.pdf
- https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf
- https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx
- https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx
- https://www.ercot.com/files/docs/2025/09/22/Aggregate-Operating-Reserve-Demand-Curve-AORDC-Regression-Fit-Parameters-for-RTC-B-Go-Live.xlsx
- https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf
---

> The raising of energy and reserve prices when [[Operating Reserve|operating reserves]] run short so that prices reflect reliability value.

When the system cannot hold all the reserves the operator wants, the dispatch engine stops buying reserve at a set value and lets that value flow into the [[Locational Marginal Pricing|LMP]]. Energy prices then rise far above any generator's cost, toward an administrative estimate of what a MW of reserve is worth to reliability. This matters for two reasons. In the short run it tells every flexible resource and price-responsive load to produce or cut back now. In the long run, in an [[Energy-Only Market|energy-only market]] like [[Electric Reliability Council of Texas|ERCOT]], these few hours are meant to recover the fixed cost of the plants that sit idle the rest of the year; where prices are capped below that level, the gap is the [[Missing Money|missing money]] that a [[Capacity Market|capacity market]] is then built to fill.

[[Federal Energy Regulatory Commission|FERC]] requires it: "Each Commission-approved [[Independent System Operator|independent system operator]] and [[Regional Transmission Organization|regional transmission organization]] must trigger shortage pricing for any interval in which a shortage of energy or operating reserves is indicated during the pricing of resources for that interval" ([18 CFR 35.28(g)(1)(iv)(A)](https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28); [[FERC Order No. 825|Order 825]]). The trigger is the [[Pricing Run|pricing run]], not metered reality. Note 10 misquoted it with "occurs"; `17-verification-calc-a.md` (C7) corrected the wording.

## How It Works

A reserve requirement sits inside the dispatch as a soft constraint. Reserves short of the requirement are bought from a slack variable at a penalty price, the [[Operating Reserve Demand Curve|reserve demand curve]]. Because energy and reserves are [[Co-Optimization|co-optimized]], the last MW of energy has to come out of reserves once the system is short, so the reserve [[Shadow Price|shadow price]] enters the energy price ([[Wholesale Power Market Design Field Guide]]):

$$
\mathrm{[[Locational Marginal Pricing|LMP]]}^{\mathrm{short}}=c^{\mathrm{marg}}+\sum_j \pi_j,\qquad \pi_j\le \mathrm{RPF}_j
$$

- $c^{\mathrm{marg}}$: offer of the marginal energy unit, \$/MWh.
- $\pi_j$: shadow price of reserve requirement $j$, \$/MWh (reserve prices are \$/MW per hour, the same unit).
- $\mathrm{RPF}_j$: the [[Transmission Constraint Penalty Factor|penalty factor]] or demand-curve value at the shortage depth, \$/MWh.

For a partly loaded unit selling both products, co-optimization gives $\lambda=c_i+\mathrm{MCPC}_p-o_{ip}$: LMP equals energy offer plus reserve price minus reserve offer ([MISO BPM-002-r27 §5.2](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip); derived and tested in note 12, Q3). MISO says this makes a separate opportunity-cost payment "unnecessary".

The markets differ mainly in the shape and height of the curve, as of 2026-11-01:

| Market | Curve | Top value in the rule | Source |
|---|---|---|---|
| [[PJM Interconnection\|PJM]] | Two steps per service, \$850 to the [[Reliability Requirement\|reliability requirement]], \$300 for the next 190 MW plus extra reserves | Sync price capped at \$1,700; [[System Energy Price\|energy component]] capped at \$2,000 + \$1,700 = \$3,700 | [Manual 11 Rev. 138 §2.9, §4.3.3, §4.4.5](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf) |
| [[Midcontinent Independent System Operator\|MISO]] | Flat \$600 from the requirement down to the [[Most Severe Single Contingency\|MSSC]]; below it $\$35{,}000\times$[[Loss of Load Probability\|LOLP]], held between \$1,100 and \$6,000. Corrected 2026-12-28 | \$6,000 ORDC; Pricing [[Value of Lost Load\|VOLL]] \$10,000 | [Tariff Schedule 28 §III (46.0.0)](https://docs.misoenergy.org/miso12-legalcontent/Schedule_28_-_Demand_Curves_for_Operating_Reserve_and_Regulating_Reserve.pdf), effective 2026-08-04 |
| [[Electric Reliability Council of Texas\|ERCOT]] | [[Ancillary Service Demand Curve\|ASDCs]] per product, together equal to a fixed aggregate ORDC above 3,000 MW. The curve ends at 10,702 MW; a \$15 floor covers the part that serves the AS Plan. Corrected 2026-12-28 | System Lambda and reserve prices stop at [[Value of Lost Load\|VOLL]], \$5,000. The [[System-Wide Offer Cap\|offer cap]] is \$5,000 day-ahead and \$2,000 in real time | [ERCOT IMM 2025 SOM, pp.49, 125, A-7](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf); [Nodal Protocols §4.4.11, p. 4-78, and §4.4.12, pp. 4-80 to 4-84](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx); [§6.5.7.3(14)(d)](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx) |
| [[New York Independent System Operator\|NYISO]] | Steps by location | \$750 [[New York Control Area\|NYCA]] 30-min and 10-min, \$775 spin | [MST §15.3.7, §15.4.7](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| [[ISO New England\|ISO-NE]] | Reserve constraint penalty factors \$50, \$1,500, \$1,000, \$250, plus [[Pay-for-Performance]] | PFP rate \$3,500/MWh since 2026-09-01, cut from \$9,337 | [ISO-NE Primer, p.54](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf); [196 FERC ¶ 61,172](https://www.iso-ne.com/static-assets/documents/100038/er26-3047-000.pdf) |
| [[Southwest Power Pool\|SPP]] | Stepped curves via scarcity factors | [[Contingency Reserve\|Contingency reserve]] to \$1,100/MW, [[Frequency Regulation\|regulation]] to \$600/MW | [SPP MMU 2025 SOM, p.106](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf) |
| [[California Independent System Operator\|CAISO]] | Not confirmed | Not confirmed | caiso.com did not resolve from the research machine |

Before 2025-12-05 ERCOT did it differently: reserves were held fixed in dispatch and an ORDC price adder was added afterward. Since [[Real-Time Co-Optimization|real-time co-optimization]] (RTC+B) went live, "there is no longer an explicit shortage price adder calculated or produced by the market software" ([ERCOT IMM FY2025-26 Q3 report](https://www.potomaceconomics.com/wp-content/uploads/2026/07/FY2025-26-Q3-IMM_Quarterly_Market_Report.pdf)). The separate [[Reliability Deployment Price Adder]] survives.

## How It Is Calculated

**[[PJM Interconnection|PJM]].** The [[Pricing Run|pricing run]] produces a [[Shadow Price|shadow price]] for each nested requirement: synchronized ($\pi_{SR}$), primary ($\pi_{PR}$) and 30-minute ($\pi_{30}$). A synchronized MW counts toward all three, so the clearing prices cascade and are then capped ([M11 §2.8-2.9, §4.4.5](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)):

$$
\mathrm{SecRMCP}=\pi_{30},\quad \mathrm{NSRMCP}=\min(\pi_{30}+\pi_{PR},\,1{,}275),\quad \mathrm{SRMCP}=\min(\pi_{30}+\pi_{PR}+\pi_{SR},\,1{,}700)
$$

$$
\mathrm{SR}^{rel}=k_t\cdot LSC,\qquad \mathrm{PR}^{rel}=1.5\,\mathrm{SR}^{rel},\qquad \mathrm{M30}^{rel}=\max(\mathrm{PR}^{rel},\,3{,}000,\ \text{largest gas contingency})
$$

- All prices in \$/MWh. $LSC$: largest single contingency, MW. $k_t$: multiplier, 1.30 from 2023-05-19 to 2026-01-08 and 1.20 from 2026-01-09, per the monitor ([PJM IMM Q2 2026 §10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)); M11 itself does not state it. 3,000: the 30-minute floor, MW.
- M11 §4.3.3: the [[Transmission Constraint Penalty Factor|penalty factor]] is "the price at which reserves will be valued if the desired reserve MW cannot be met ... and also acts as a price cap beyond which reserves will not be procured through market clearing."

**[[Midcontinent Independent System Operator|MISO]]** ([Tariff Schedule 28 §III, version 46.0.0](https://docs.misoenergy.org/miso12-legalcontent/Schedule_28_-_Demand_Curves_for_Operating_Reserve_and_Regulating_Reserve.pdf), effective 2026-08-04; the tariff states the curve in words, the cases form is ours):

$$
\mathrm{[[Operating Reserve Demand Curve|ORDC]]}(R)=\begin{cases}0 & R\ge Req\\ 600 & [[Most Severe Single Contingency|MSSC]]\le R<Req\\ \min\bigl\{6{,}000,\ \max[1{,}100,\ 35{,}000\cdot \mathrm{[[Loss of Load Probability|LOLP]]}(R)]\bigr\} & R<MSSC\end{cases}
$$

$R$, $Req$ and $MSSC$ in MW, prices in \$/MWh. Between the MSSC and the requirement the price is a flat \$600; LOLP enters only below the MSSC. Corrected 2026-12-28: the earlier formula applied LOLP over the whole shortage range. MISO separates the [[Value of Lost Load|VOLL]] that scales the curve (System VOLL, \$35,000) from the VOLL that caps the price (Pricing VOLL, \$10,000).

**[[Electric Reliability Council of Texas|ERCOT]] before [[Real-Time Co-Optimization|RTC]] (2014 to 2025-12-05).** From the 2013 back-cast by ERCOT staff and Hogan ([pp.8, 17](https://lmpmarketdesign.com/papers/Back_Cast_of_Interim_Solution_B_Improve_Real_Time_Scarcity_Pricing_Whitepaper.pdf)):

$$
P_{NS}=v\,(1-0.5)\,\pi_{NS}(R_{SNS}),\qquad P_S=v\cdot0.5\cdot\pi_S(R_S)+P_{NS},\qquad v=\mathrm{VOLL}-\lambda
$$

$$
\pi(R)=\begin{cases}1-\Phi\!\left(\dfrac{R-X-\mu}{\sigma}\right) & R\ge X\\ 1 & R<X\end{cases}
$$

- $R_S$: online reserves, MW. $R_{SNS}$: online plus offline reserves available within 30 minutes, MW.
- $X$: minimum contingency level, MW. $\mu,\sigma$: mean and standard deviation of the hourly reserve forecast error, MW; for the online term $\mu'=0.5\mu$ and $\sigma'=0.707\sigma$.
- $\lambda$: system lambda, \$/MWh. $\Phi$: standard normal CDF. 0.5: the half-hour split.
- Subtracting $\lambda$ makes the price land exactly on VOLL when both reserves fall below $X$.

**ERCOT since RTC (2025-12-05).** The aggregate curve behind the [[Ancillary Service Demand Curve|ASDCs]], from [Nodal Protocols 4.4.12(6), pp.4-80 to 4-81](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx) with the parameters of [ERCOT's file of 2025-09-22](https://www.ercot.com/files/docs/2025/09/22/Aggregate-Operating-Reserve-Demand-Curve-AORDC-Regression-Fit-Parameters-for-RTC-B-Go-Live.xlsx). ERCOT's texts were read on 2026-12-28:

$$
\mathrm{AORDC}(R)=\begin{cases}\mathrm{VOLL} & R<3{,}000\\ \Bigl[1-\Phi\Bigl(\dfrac{R-3{,}000-675}{1{,}524}\Bigr)\Bigr]\mathrm{VOLL} & R\ge 3{,}000\end{cases}\qquad \mathrm{VOLL}=5{,}000
$$

| Up-reserves $R$, MW | 3,000 | 4,000 | 5,000 | 6,000 | 7,000 | 8,000 | 9,000 | 10,000 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Price, \$/MW per hour | 3,355.43 | 2,077.82 | 961.54 | 317.78 | 72.82 | 11.35 | 1.19 | 0.08 |

- The four up-reserve curves together equal this curve only above 3,000 MW. Inside the first 3,000 MW they start at or above VOLL.
- Every MW step left after the AS Plan goes to [[Non-Spinning Reserve Service|Non-Spin]], until the price falls to \$0.01 at 10,702 MW.
- System Lambda and the reserve prices are capped at VOLL ([6.5.7.3(14)(d)](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx)), so a \$300 offer plus a \$5,000 shortage value gives \$5,000, not \$5,300. Only [[Transmission Congestion|congestion]] can leave one bus above VOLL.
- VOLL falls to \$2,000, and with it the curve ($\mu^*=532$, $\sigma^*=1{,}634$), under the Emergency Pricing Program and after the [[Peaker Net Margin|peaker net margin]] threshold (4.4.11(1)(a)(i), pp.4-76 to 4-77; 4.4.11.1(3), p.4-79).

## Why It Matters

- **It is the [[Energy-Only Market|energy-only market]]'s capacity payment.** In [[Paul Joskow|Joskow]] and Tirole's two-state model, free entry requires the peak price $p_2=c_2+I_2/f_2$: operating cost plus investment cost divided by how often the peak occurs, so scarcity rents alone recover investment ([[Reliability and competitive electricity markets|Joskow 2007 p. 18]]). A price cap below that level needs a compensating capacity payment $p_K=f_2(p_2^*-p^{\max})$ ([[Reliability and competitive electricity markets|Joskow 2007 p. 21]]).
- **It is rare and lumpy.** The [[Electric Reliability Council of Texas|ERCOT]] [[Operating Reserve Demand Curve|ORDC]] was active for 57 hours in 2025 and added under \$0.02/MWh to the annual average real-time price, its lowest since 2014 ([ERCOT IMM 2025 SOM, pp.7-8](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). From 2025-12-05 through February 2026, [[Non-Spinning Reserve Service|NSRS]] was short 25.9 hours (average \$22.5 in shortage), [[ERCOT Contingency Reserve Service|ECRS]] 4.0 hours and [[Responsive Reserve Service|RRS]] 1.6 hours (Tables A1-A3, same report). In [[PJM Interconnection|PJM]], 2,330 five-minute intervals in H1 2026 had a short real-time [[Security-Constrained Economic Dispatch|SCED]] solution but only 102 were priced as shortage ([PJM IMM Q2 2026 §1, p.29](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). [[Midcontinent Independent System Operator|MISO]] printed two \$10,000/MWh intervals in winter 2026 ([MISO IMM Winter 2026, p.5](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)).
- **The level at which reserves stop being bought matters more than the shape.** NYISO's monitor: resources in [[ISO New England|ISO-NE]] and PJM "can receive \$4,000 to \$12,000 per MWh during relatively small shortages, compared to \$750 to \$3,000 per MWh in NYISO even during deep shortages" ([NYISO MMU 2025 SOM, p.23](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)). The upper figure includes ISO-NE's old \$9,337 performance rate, so the gap has narrowed since 2026-09-01.

## Worked Example

Re-run in Python for this note (SciPy `linprog` with HiGHS, `scipy.stats.norm`). All inputs are illustrative.

**A. [[Co-Optimization|Co-optimization]] with one reserve product** (the field guide's example C). U1 is 500 MW at \$30/MWh with up to 100 MW of reserve. U2 is 200 MW at \$50/MWh with up to 50 MW of reserve. Requirement 100 MW, reserve offers zero, shortage penalty \$850/MWh.

| Load, MW | U1 energy / reserve | U2 energy / reserve | Short, MW | [[Locational Marginal Pricing\|LMP]] | Reserve price |
|---:|---:|---:|---:|---:|---:|
| 500 | 450 / 50 | 50 / 50 | 0 | \$50 | \$20 |
| 590 | 450 / 50 | 140 / 50 | 0 | \$50 | \$20 |
| 640 | 490 / 10 | 150 / 50 | 40 | **\$880** | **\$850** |

At 500 and 590 MW the \$20 reserve price is pure opportunity cost, $50-30$. At 640 MW the system is 40 MW short and $\mathrm{LMP}=30+850=\$880$: the marginal unit's offer plus the penalty.

**B. [[PJM Interconnection|PJM]]'s cap.** With all three requirements short at the first step, $\pi_{SR}=850$, $\pi_{PR}=850$, $\pi_{30}=300$ and a \$35 marginal offer (note 12, case E5): the raw SRMCP is \$2,000, capped to **\$1,700**; NSRMCP $=\min(1{,}150,1{,}275)=\$1{,}150$; SecRMCP \$300. LMP is $35+2{,}000=$ **\$2,035**: the caps limit what reserve is paid, not LMP, and only the [[System Energy Price|energy component]]'s own \$3,700 ceiling can cut it ([PJM, 2023-03-07, pp.4-6](https://www.pjm.com/-/media/DotCom/markets-ops/energy/real-time/reserve-shortage-pricing-paper.pdf); [PJM IMM Q3 2026 §3, PDF p.130](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec3.pdf)). Corrected 2026-12-28 from \$1,735. 100 MW of [[Synchronized Reserve|synchronized reserve]] paid at the cap for one five-minute interval earns $100\times1{,}700/12=\$14{,}166.67$.

**C. [[Electric Reliability Council of Texas|ERCOT]]'s retired adder.** $\mu=-270.54$, $\sigma=1{,}284.96$ (2013 summer hours 15-18), [[Value of Lost Load|VOLL]] \$5,000, $X=2{,}000$ MW, $\lambda=\$60$. These parameters never applied together (see below).

| $R_S$, MW | $R_{SNS}$, MW | $\pi_S$ | $\pi_{NS}$ | $P_S$, \$/MWh | Energy price, \$/MWh |
|---:|---:|---:|---:|---:|---:|
| 4,000 | 4,800 | 0.00938 | 0.00843 | 43.99 | 103.99 |
| 2,800 | 3,300 | 0.15162 | 0.11081 | 648.20 | 708.20 |
| 1,500 | 1,800 | 1 | 1 | 4,940.00 | 5,000.00 |

The last row lands exactly on VOLL. Raising $X$ by 1,000 MW at the first row's reserves multiplies the adder by about nine (note 12).

## What Practitioners Say

- **A warning light before it is a bill.** Colin Meehan reads sustained scarcity prices during stress as an early [[Signal Energy|signal]] of an inadequate grid, coming before physical reliability problems ([[Energy Gang 2026-10-27 Building America’s new power grid Can the transmission network grow to keep pace (Transcript)#^t011215|Energy Gang 1:12:15]]).
- **[[Electric Reliability Council of Texas|ERCOT]]'s scarcity pricing is a capacity payment in disguise.** [[Brent Crude Oil|Brent]] Nelson: ERCOT "does it differently with scarcity pricing, but ... you have to fill this revenue gap somehow" ([[Currents 2026-08-27 Ep362 Load Growth and the Future of Capacity Markets (Transcript)#^t000414|Currents 4:14]]), and "It's really a just-in-time capacity incentive, but it's still a capacity incentive that gets paid to the entire available [[Merit Order|supply stack]]" ([[Currents 2026-08-27 Ep362 Load Growth and the Future of Capacity Markets (Transcript)#^t000624|Currents 6:24]]).
- **The energy-only theory.** Barry Smitherman describes temporary high prices informing generators to build, with the ERCOT cap starting at \$1,000 in 2002 and later reaching \$9,000 ([[Energy Capital Podcast 2026-07-08 Texas competes on everything except transmission (Transcript)#^p0022|Energy Capital Podcast ¶22]]).
- **Caps create the [[Missing Money|missing money]].** Bryan Lee argues [[PJM Interconnection|PJM]]'s price caps suppress scarcity pricing and create the missing money capacity markets then supply ([[The Energy Markets Podcast 2026-06-14 S5E1 The EMP epilogue season – Electricity Restructuring 101 (Transcript)#^p0008|The Energy Markets Podcast ¶8]]). Glen Thomas of P3 agrees on the cause but says removing caps would not be better for consumers ([[The Energy Markets Podcast 2026-10-19 S5E11 P3's Glen Thomas sees PJM making progress in responding to (Transcript)#^p0020|The Energy Markets Podcast ¶20]]).
- **Political tolerance is the [[Transmission Congestion|binding constraint]].** Jane Flegal: carbon prices, scarcity pricing and capacity prices work only at levels that anger people, so politicians cap them just as the signal starts to work ([[Volts 2026-09-11 Building a big, abundant, clean grid (Transcript)#^p0158|Volts ¶158]]); David Roberts makes the same point about ERCOT ([[Volts 2026-09-11 Building a big, abundant, clean grid (Transcript)#^p0159|Volts ¶159]]). Flegal also says Texas scarcity pricing showed its frailties in [[Winter Storm Uri]] ([[Shift Key with Robinson Meyer 2026-02-27 The Peril of Talking About Electricity Affordability (Transcript)#^t002437|Shift Key 24:37]]).
- **Batteries and latent demand are eroding it.** Christian Nagel says ERCOT has set load records since summer 2023 without matching price outcomes because wind, solar and batteries suppress volatility ([[Energy Capital Podcast 2026-08-26 The Texas Energy Fund's first co-op loan (Transcript)#^p0024|Energy Capital Podcast ¶24]]). Paul Segal says learning that about 10 GW of latent flexibility responds in extreme conditions lowers the odds of extended peak pricing and shrinks forward hedging margins, batteries' included ([[Catalyst with Shayle Kann 2026-02-12 PJM and ERCOT navigate a capacity rollercoaster (Transcript)#^t003623|Catalyst 36:23]]).

Most of these speakers are describing ERCOT and PJM from a policy or investment stake, and none of these podcast claims is checked against data here.

## Open Debates

- **How high should it go?** [[Midcontinent Independent System Operator|MISO]]'s monitor argues for more: shortage prices give flexible resources incentives and reduce reliance on capacity revenue ([MISO IMM 2025 SOM, pp.10, 13](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). NYISO's monitor says New York's are too low ([NYISO MMU 2025 SOM, p.193](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)). [[PJM Interconnection|PJM]]'s monitor calls PJM's [[Operating Reserve Demand Curve|ORDC]] values "administrative", opposes raising them, and argues higher administrative prices reward inflexible units too ([PJM IMM Q2 2026 §3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf); [2025 SOM §3, p.12](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf)). It lists "extreme ORDCs" among PJM's "arbitrary mechanisms for raising prices" ([Q2 2026 §1, p.6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). [[ISO New England|ISO-NE]]'s external monitor wants [[Pay-for-Performance]] to scale with shortage depth, capped at a reasonable [[Value of Lost Load|VOLL]], and says the flat \$3,500 rate only partly answers that ([EMM 2025, pp.9, 15](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)).
- **Is [[Electric Reliability Council of Texas|ERCOT]]'s [[Signal Energy|signal]] being suppressed?** ERCOT's monitor says ancillary requirements are more than double what a reasonable [[Mandatory Reliability Standard|reliability standard]] needs and the demand curves make it "virtually impossible" to earn substantial shortage revenue ([ERCOT IMM 2025 SOM, pp.14, 20](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). It recommends \$35,000 to \$40,000 for the shallow segments, against a \$5,000 cap for deep shortages (p.xi). The [[Public Utility Commission of Texas|PUCT]] decided on 2026-08-20 that the [[Ancillary Service Demand Curve|ASDCs]] need not stay tied to the aggregate ORDC, and ERCOT expects to propose changes in 2027 ([2026 biennial report, PDF p.11](https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf)). The same monitor calls low net-revenue years normal and no threat to adequacy (p.119). ERCOT staff answered at the September 2026 board, but that response was not readable from the research machine.
- **Can the parameter be set at all?** [[Paul Joskow|Joskow]] and Tirole show that with inelastic load a reserve-ratio mandate leaves price on a knife edge: "a small mistake in the choice of reserve ratio creates wild swings in the market price", so the operator can suppress scarcity rents with almost no change in reliability ([[Reliability and competitive electricity markets|Joskow 2007 p. 45]]). Their alternative, an administered reserve price, still needs substantial discretion.
- **Does the energy-only result hold at high renewable shares?** The field guide records Joskow doubting it, Hogan saying zero-marginal-cost supply does not change the fundamentals, and Brown et al. arguing the breakdown result depends on inelastic demand ([[Wholesale Power Market Design Field Guide]]).

## Where It Shows Up

- **[[Electric Reliability Council of Texas|ERCOT]].** Report 24893, [[Day-Ahead Market|DAM]] and [[Security-Constrained Economic Dispatch|SCED]] [[Ancillary Service]] Demand Curves; 24891, Real-Time Clearing Prices for Capacity by SCED Interval; the retired series is report 13221, "Real-Time [[Operating Reserve Demand Curve|ORDC]] and Reliability Deployment Price Adders and Reserves by SCED Interval", with fields `RTORPA`, `RTOFFPA`, `RTORDPA` (from [gridstatus client code](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/ercot.py) and ERCOT's [CDR schema](https://raw.githubusercontent.com/ercot/api-specs/main/cdr/Current_Day_Reports.xsd)). A [[Backtest|backtest]] crossing 2025-12-05 needs a regime flag.
- **[[PJM Interconnection|PJM]].** Data Miner `ancillary_services_fivemin_hrl` (named in M11) and `reserve_market_results`, with `mcp` and `mcp_capped` fields; the API needs a key.
- **[[Midcontinent Independent System Operator|MISO]].** Daily `asm_expost_damcp.csv` and `asm_rtmcp_prelim.csv` on docs.misoenergy.org, public, with `GENSPINMCP`, `GENSUPPMCP` and others by [[Hour-Ending Convention|hour ending]] (live check 2026-11-01, note 12).
- **Monitors.** Shortage interval counts and price impacts appear in each [[Independent Market Monitor|market monitor]]'s quarterly and annual reports.

## Common Misconceptions

- **"The cap is \$1,000."** Prices can exceed offer caps through shortage values. [[PJM Interconnection|PJM]]'s [[System Energy Price|energy component]] can reach \$3,700 before [[Transmission Congestion|congestion]] and losses, and [[Midcontinent Independent System Operator|MISO]] has printed \$10,000.
- **"Shortage pricing shows up in [[Locational Marginal Pricing|LMP]]."** In [[ISO New England|ISO-NE]] the strongest [[Signal Energy|signal]] sits in [[Pay-for-Performance]], not the energy market ([EMM 2025, pp.8-9](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)).
- **"[[Electric Reliability Council of Texas|ERCOT]] runs on the [[Operating Reserve Demand Curve|ORDC]] adder."** It was retired on 2025-12-05. Shortage value now enters prices through [[Co-Optimization|co-optimization]].
- **"A short dispatch means a shortage price."** Only the [[Pricing Run|pricing run]] triggers it; PJM's 2,330 short solutions produced 102 priced intervals in H1 2026.

## Source Conflicts and Limits

- **[[Electric Reliability Council of Texas|ERCOT]] [[Operating Reserve Demand Curve|ORDC]] parameters.** Note 12's example mixes 2013 $\mu,\sigma$, $X=2{,}000$ MW and [[Value of Lost Load|VOLL]] \$5,000. They never applied together: $X=2{,}000$ MW went with VOLL \$9,000, and from 2022-01-01 $X=3{,}000$ MW went with \$5,000. The [[Loss of Load Probability|LOLP]] mean was shifted by $0.5\sigma$ in two steps, in 2019 and 2020 ([ERCOT 2026 biennial report, PDF p.54](https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf), read 2026-12-28). ERCOT plots the last seasonal $\mu,\sigma$ but prints no numbers. The example above is a formula illustration, not a historical price.
- **[[Midcontinent Independent System Operator|MISO]]'s floor.** BPM-002 §5.2.2.1 gives the Tier II floor as \$1,100 in one sentence; §5.2 gives \$1,000 plus a \$100 reserve offer cap, which yields \$1,100. Attachment D §7.3.7 still says VOLL is \$3,500. Use r27 §5.2.
- **[[PJM Interconnection|PJM]]'s caps.** M11 §4.4.5.1 says each reserve price "will not exceed the greater of the price cap ... or the sum of the [[Transmission Constraint Penalty Factor|penalty factor]] and the prices for the lower quality reserve products". Read literally in the [[Regional Transmission Organization|RTO]] case, that would void the caps. Note 12 applied the caps and flagged the reading.
- **PJM's 120% multiplier** comes from the monitor, not M11.
- **ERCOT's curve length.** The monitor writes that the aggregate curve is defined to 10,000 MW (2025 SOM, p.A-7). In the protocol 10,000 MW is a filter on the historical intervals used for the fit, and the curve runs to 10,702 MW. The protocol governs. **[[California Independent System Operator|CAISO]]** is unconfirmed throughout.

## Related

[[Operating Reserve]] · [[Operating Reserve Demand Curve]] · [[Ancillary Service Demand Curve]] · [[Reliability Deployment Price Adder]] · [[Co-Optimization]] · [[Real-Time Co-Optimization]] · [[Value of Lost Load]] · [[Loss of Load Probability]] · [[Reliability Requirement]] · [[Synchronized Reserve]] · [[Primary Reserve]] · [[Non-Synchronized Reserve]] · [[Pay-for-Performance]] · [[System-Wide Offer Cap]] · [[Peaker Net Margin]] · [[Hard Offer Cap]] · [[Missing Money]] · [[Energy-Only Market]] · [[Capacity Market]] · [[Resource Adequacy]] · [[Uplift]] · [[FERC Order No. 825]] · [[Winter Storm Fern]] · [[Wholesale Power Market Design Field Guide]]
