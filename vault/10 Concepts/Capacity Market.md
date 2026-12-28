---
type: concept
title: Capacity Market
aliases:
- capacity auction
- capacity construct
pillars:
- capacity-adequacy
- regional-markets
- wholesale-design
tags:
- pillar/capacity-adequacy
- pillar/regional-markets
- pillar/wholesale-design
status: draft
created: '2026-11-02'
updated: '2026-12-28'
as_of: '2026-11-04'
sources:
- https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf
- https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf
- https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx
- https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-bra-results-report.pdf
- https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf
- https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf
- https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf
- https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf
- https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf
- https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip
- https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf
- https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf
- https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf
---

> A mechanism that pays resources to be available to meet a future [[Reliability Requirement|reliability requirement]], separate from energy revenue.

A capacity market buys a quantity of MW that a planner says is needed to meet a [[Mandatory Reliability Standard|reliability standard]], usually one loss-of-load day in ten years, and charges load for it. It exists because energy prices are capped and shortage hours are rare, so a plant's [[Inframarginal Rent|energy margin]] (for a gas unit, its [[Spark Spread|spark spread]]) and [[Ancillary Service|ancillary services]] income can fall short of its fixed cost. That gap is the [[Missing Money|missing money]] ([Joskow 2008](https://doi.org/10.1016/j.jup.2007.10.003), via the [[Capacity Markets and Resource Adequacy Field Guide]]). It matters because it is now one of the largest and most politically exposed costs in US wholesale power. [[PJM Interconnection|PJM]]'s 2028/29 auction was worth \$16.4 billion, cleared at its administrative cap and still ended 6,831.3 MW short of its target ([PJM 2028/29 BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). Capacity was 17.1% of PJM's \$114.50/MWh total wholesale cost in H1 2026 ([PJM IMM Q2 2026 §1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)).

This note is the hub. Each design has its own note: [[Reliability Pricing Model]] (PJM), [[Planning Resource Auction]] ([[Midcontinent Independent System Operator|MISO]]), [[Installed Capacity Spot Auction]] (NYISO), and [[Forward Capacity Market]] and its successor [[Prompt Capacity Auction]] ([[ISO New England|ISO-NE]]). The wider frame is [[Resource Adequacy]], and the market-free alternative is the [[Energy-Only Market]].

## How It Works

Every construct answers five questions ([[Capacity Markets and Resource Adequacy Field Guide]]):

1. **How much?** A probabilistic study finds the reserve that meets the standard, such as [[Loss of Load Expectation]] of 0.1 days a year. That becomes a [[Planning Reserve Margin|reserve margin]] and a MW requirement.
2. **Whose MW count?** Each resource is discounted to what it contributes in risky hours. Installed MW ([[Installed Capacity Rating|ICAP]]) become [[Unforced Capacity|UCAP]] or [[Accredited Unforced Capacity|accredited UCAP]], increasingly through [[Effective Load Carrying Capability|ELCC]] or other [[Marginal Capacity Accreditation|marginal accreditation]].
3. **At what price?** Sellers offer, often under a [[Capacity Must-Offer Requirement|must-offer rule]] and an offer cap, against an administered demand curve. Clearing is single-price by location.
4. **Who pays?** Load-serving entities pay the clearing price on an obligation set by their customers' contribution to peak.
5. **What if the MW do not show up?** A performance regime charges resources that under-deliver in emergencies and pays those that over-deliver: [[Capacity Performance]] in PJM, [[Pay-for-Performance]] in ISO-NE.

The US designs, as of 2026-11-04:

| Market | Design | Demand side | Latest public price | Detail |
|---|---|---|---|---|
| [[PJM Interconnection\|PJM]] | [[Base Residual Auction]] about three years ahead, three incremental auctions; [[Fixed Resource Requirement]] entities self-supply | [[Variable Resource Requirement Curve\|VRR curve]], piecewise linear, under a temporary [[PJM Capacity Price Collar\|collar]] | 2029/30: \$337.83/MW-day UCAP, the cap | [[Reliability Pricing Model]] |
| [[Midcontinent Independent System Operator\|MISO]] | Annual auction with four seasonal products; self-supply and bilateral contracts allowed | [[Reliability-Based Demand Curve]] since the 2025 auction | 2026/27 North and Central: \$424.30/MW-day summer, \$126.19 annual | [[Planning Resource Auction]] |
| NYISO | Monthly spot auctions plus voluntary strip auctions, four locations | Straight-line ICAP demand curves | 2025/26 average spot \$10.98/kW-month NYC, \$4.28 statewide | [[Installed Capacity Spot Auction]] |
| [[ISO New England\|ISO-NE]] | Forward auctions about three years ahead, replaced by a prompt annual auction | Marginal reliability curves | [[Forward Capacity Auction 18\|FCA 18]] for 2027/28: \$3.58/kW-month, the last forward auction | [[Forward Capacity Market]], [[Prompt Capacity Auction]] |
| California | No auction. Bilateral contracts and monthly [[Resource Adequacy Showing\|showings]] under [[Slice of Day]] | 18% system margin for 2026 | No reliable public price | [[Resource Adequacy]] |
| [[Southwest Power Pool\|SPP]] | Bilateral obligation on load. A shortfall pays [[Cost of New Entry\|CONE]] (\$139.85/kW-yr) times 125%, 150% or 200% | Base margins of 16% summer and 36% winter. In accredited capacity, 7.06% for summer 2026 and 15.28% for winter 2026/27 | Battery contracts \$7.98 to \$9.69/kW-month (secondary) | [[Resource Adequacy]] |
| [[Electric Reliability Council of Texas\|ERCOT]] | No capacity product; [[Scarcity Pricing\|scarcity pricing]] carries the [[Signal Energy\|signal]] | Three-part [[Mandatory Reliability Standard\|reliability standard]] | None | [[Energy-Only Market]] |

Sources: PJM [2029/30 BRA report, p.7](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-bra-results-report.pdf); MISO [IMM 2025 SOM, p.105](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf); NYISO [IMM 2025 SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf); ISO-NE [monitor](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf) and [194 FERC ¶ 61,249](https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf); California [AB 2369 analysis](https://autl.assembly.ca.gov/system/files/2026-04/ab-2369-rogers.pdf); SPP [APPA](https://www.publicpower.org/periodical/article/spp-board-approves-new-planning-reserve-margins) and [Modo](https://modoenergy.com/research/en/spp-battery-capacity-contract-price-bess-bilateral-resource-adequacy-hyperscaler-nextera-google), plus its tariff, Attachment AA [§13 (2026-04-26)](https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/17056.pdf) and [§14 (2026-04-01)](https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/17057.pdf), and its [summer](https://www.spp.org/Documents/76932/2026%20SPP%20Summer%20Resource%20Adequacy%20Report.pdf) and [winter (2026-12-15)](https://www.spp.org/Documents/78603/2026%20SPP%20Winter%20Resource%20Adequacy%20Report.pdf) adequacy reports, read 2026-12-28; ERCOT [16 TAC §25.508](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-508). All but the SPP tariff and reports are collected in the field guide's "The other regions".

Units differ. PJM and MISO price \$/MW-day, NYISO and ISO-NE \$/kW-month, each on its own accredited MW. \$1/kW-month is \$32.88/MW-day, so FCA 18 is \$117.70/MW-day and NYC's 2025/26 average \$360.99/MW-day. Those conversions are arithmetic only. The MW being priced are accredited differently, so the field guide's rule is to convert to \$/kW-year of installed capacity for a named technology before comparing.

## How It Is Calculated

[[PJM Interconnection|PJM]]'s chain is the most fully documented, and every step below reproduces PJM's published 2029/30 parameters (note 13, Calculations 1.1 to 1.3, checked in `18-verification-calc-b.md`).

**1. The requirement** ([Manual 18 §2.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf); [2026 ELCC/RRS, Equations 1 to 3](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf)):

$$
FPR=(1+[[Planning Reserve Margin|IRM]])\times f_{pool},\qquad RR_{[[Reliability Pricing Model|RPM]]}=L^{fcst}\times FPR-\textstyle\sum_{[[Fixed Resource Requirement|FRR]]}Oblig
$$

- $IRM$: installed reserve margin from the 0.1 days/year study, dimensionless (20.4% for 2029/30).
- $f_{pool}$: [[Pool-Wide Accredited UCAP Factor|pool-wide accredited UCAP factor]], dimensionless (0.7668).
- $FPR$: [[Forecast Pool Requirement]], dimensionless (0.9232).
- $L^{fcst}$: [[50 50 Peak Forecast|50/50 forecast]] peak, MW (171,915.5).
- $Oblig$: FRR entities' [[Unforced Capacity|UCAP]] obligation, MW (10,932.9). $RR_{RPM}$ is in MW UCAP.

**2. The cost anchor** ([Manual 18 §3.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf); [[Open Access Transmission Tariff|OATT]] Att. DD §5.10(a)):

$$
NetCONE^{[[Installed Capacity Rating|ICAP]]}=\frac{CONE-EAS}{365},\qquad NetCONE^{UCAP}=\frac{NetCONE^{ICAP}}{r}
$$

$CONE$ is the [[Cost of New Entry|Gross CONE]] of a reference [[Combustion Turbine|combustion turbine]] (one GE Frame 7HA), the mean of five CONE areas, in \$/MW-year ICAP. $EAS$ is the [[Energy and Ancillary Services Offset|E&AS offset]], since 2028/29 the 67th percentile of zonal offsets, \$/MW-year. $r$ is the [[Reference Resource|reference resource]]'s [[ELCC Class Rating|ELCC class rating]] (0.76). The result is [[Net Cost of New Entry|Net CONE]] in \$/MW-day.

**3. The demand curve.** For 2028/29 onward ([OATT Att. DD §5.10(a)(i)](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf), effective 2026-04-29, [[PJM Capacity Price Collar Extension|ER26-1556]]; [Manual 18 §3.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)), with CONE and EAS in \$/MW-day ICAP:

$$
P_1=\frac{\max(1.15\,CONE-0.75\,EAS,\;0.2\,CONE)}{r}\ \text{at}\ 0.99\,RR,\qquad P_2=0.5\,P_1\ \text{at}\ 1.015\,RR,\qquad P_3=0\ \text{at}\ 1.06\,RR
$$

$$
\overline P=\min\Bigl(\frac{256.75}{r},\,P_1\Bigr),\qquad \underline P=\frac{138.25}{r}
$$

Prices are \$/MW-day UCAP. The cap and floor are fixed in ICAP terms for the 2026/27 to 2029/30 auctions, and the tariff has no collar from 2030/31. If supply never reaches the curve, PJM extends the supply curve vertically and prices where it meets the demand curve (Manual 18; `18-verification-calc-b.md`).

**4. Accreditation** ([2026 ELCC/RRS, p.16](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf)): a class's rating is its marginal reduction in [[Expected Unserved Energy]] per MW relative to perfect capacity,

$$
ELCC_c=\frac{\Delta EUE_c/\Delta MW_c}{\Delta EUE_{perfect}/\Delta MW_{perfect}}
$$

with EUE in MWh/year. A unit's UCAP is ICAP times its rating, with a performance adjustment on top (p.40).

**5. Settlement** ([Manual 18 §§7.4-7.5, §9.2.1, §9.3.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)):

$$
Credit_u=UCAP^{cleared}_u\times P,\qquad Charge_{[[Load-Serving Entity|LSE]]}=\underbrace{ObligPeakLoad\times ScalingFactor_z\times FPR}_{\text{[[Daily Unforced Capacity Obligation|daily UCAP obligation]], MW}}\times FinalZonalCapacityPrice
$$

both daily, in \$. The obligation is built from each customer's [[Peak Load Contribution]]. Load pays the [[Final Zonal Capacity Price]], posted after the [[Incremental Auction|third incremental auction]], not the [[Base Residual Auction|BRA]] price itself (`18-verification-calc-b.md`, C15b).

**Other demand curves, in one line each.**

- **[[Midcontinent Independent System Operator|MISO]]:** $P_s(q)=SF\times MRI_s(q)/days_s$, where $MRI_s$ is the avoided EUE per MW in season $s$ (MWh/MW-year) and $SF=NetCONE/MRI@0.1\,[[Loss of Load Expectation|LOLE]]$ in \$/MWh. Each season is capped at 1 × CONE and the four together at 4 × CONE ([BPM-011 r35, Appendix G](https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip)).
- **NYISO:** $P(s)=\min[P_{max},\max(0,P_{100}(Z-s)/(Z-1))]$, where $s$ is supply over requirement, $P_{100}$ the [[Reference Price|reference price]] at 100%, $Z$ the zero crossing (112% for statewide) and $P_{max}=1.5\times$ the monthly cost of a new [[Peaking Power Plant|peaker]] ([NYISO MST §5.14.1.2](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf)).

## Why It Matters

- **Size.** [[PJM Interconnection|PJM]]'s last five auctions were worth \$14.7 billion, \$16.1 billion, \$16.4 billion, \$16.4 billion and \$16.2 billion (2025/26 to 2029/30), after \$2.2 billion for 2024/25 ([2029/30 BRA report, p.9](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-bra-results-report.pdf)).
- **It cleared short.** The 2027/28, 2028/29 and 2029/30 auctions all fell short of the [[Reliability Requirement|reliability requirement]], the first time PJM's has. The gap more than doubled, from 6,831.3 MW to 16,313.3 MW. The first two led to a [[Reliability Backstop Procurement]]. The third meets the tariff's three-in-a-row backstop trigger, which PJM has asked [[Federal Energy Regulatory Commission|FERC]] to waive ([2029/30 BRA report, p.6, n.1-2](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-bra-results-report.pdf)).
- **Accreditation moves money between technologies.** At the 2029/30 cap, a 1,000 MW [[Installed Capacity Rating|ICAP]] nuclear unit earns about \$118.4/kW-year and [[Single-Axis Tracking|tracking solar]] \$8.6, on 2029/30 ratings of 96% and 7% (worked example below).
- **It shapes retail bills unevenly.** Because the charge lands on peak contribution, a flat load such as a [[Data Center|data center]] pays less per MWh than ordinary load: \$13.00/MWh at a 100% [[Load Factor|load factor]] against \$21.66 at 60% in the example below.

## Current State

As of 2026-11-04, from the [[Capacity Markets and Resource Adequacy Field Guide]] (as of 2026-11-01) and note 13. The first two items were updated on 2026-12-28:

- **[[PJM Interconnection|PJM]] [[2029-2030 Base Residual Auction|2029/30 BRA]]** cleared 131,466.2 MW at the \$337.83/MW-day [[Unforced Capacity|UCAP]] cap in every area, worth \$16.2 billion. It left PJM 16,313.3 MW short, with a total [[Planning Reserve Margin|reserve margin]] of 8.0% against a 20.4% target ([BRA report, 2026-12-22, pp.6-9](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-bra-results-report.pdf)). The collar has no extension for 2030/31. That auction's window is 2027-05-12 to 2027-05-18 ([PJM auction schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx)).
- **Backstop.** [[Federal Energy Regulatory Commission|FERC]] accepted the [[Reliability Backstop Procurement]] on 2026-09-29 and suspended it to 2027-02-28 subject to refund ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)). PJM announced an amended version on 2026-10-29, filed as ER27-454 on 2026-11-09: bids in March 2027, results 2027-05-10, terms up to 15 years, and a MW-weighted cap of \$555/MW-day ([PJM Inside Lines](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/)). The target is the lesser of the 2028/29 shortfall, 6,831.3 MW, and the Large [[Load Growth|Load growth]] that electric distributors report ([answer, 2026-12-22, p.4](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf)). On 2026-12-22 PJM asked FERC to act by 2027-01-29 ([answer, pp.1-3](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf)).
- **[[Large Load|Large loads]].** FERC rejected [[Interim Resource Adequacy Service]] and [[Bring Your Own New Capacity]] on 2026-10-09 while accepting the Large Load definition and registry ([197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf)).
- **[[ISO New England|ISO-NE]]** has FERC approval (2026-03-30) to replace forward auctions with a prompt annual auction, first run in May 2028, and its [[Pay-for-Performance]] rate fell to \$3,500/MWh for intervals after 2026-08-31 ([196 FERC ¶ 61,172](https://www.iso-ne.com/static-assets/documents/100038/er26-3047-000.pdf)). The seasonal and accreditation half, [[ISO-NE Capacity Auction Reforms|CAR-SA]], is expected at FERC in Q4 2026.
- **[[Midcontinent Independent System Operator|MISO]]** moves to [[Direct Loss of Load Accreditation|Direct Loss of Load]] accreditation from 2028/29.
- **[[Electric Reliability Council of Texas|ERCOT]]**'s [[Performance Credit Mechanism]] is shelved.

## Worked Example

[[PJM Interconnection|PJM]]'s 2029/30 [[Regional Transmission Organization|RTO]] demand curve from the posted parameters, re-run in Python for this note, with the [[Fixed Resource Requirement|FRR]] correction from `18-verification-calc-b.md`, C2.

1. **[[Net Cost of New Entry|Net CONE]].** $[[Cost of New Entry|CONE]]=233{,}111/365=\$638.66$ and $EAS=137{,}559/365=\$376.87$/MW-day [[Installed Capacity Rating|ICAP]]. $NetCONE=\$261.79$ ICAP, or $261.79/0.76=\$344.46$ [[Unforced Capacity|UCAP]]. Both match the posted values.
2. **[[Forecast Pool Requirement|FPR]] and requirement.** $1.204\times0.7668=0.9232$. $171{,}915.5\times0.9232=158{,}712.4$ MW, then minus 10,932.9 MW of FRR obligation gives **147,779.5 MW UCAP** for [[Reliability Pricing Model|RPM]].
3. **Curve.** $P_1=(1.15\times638.66-0.75\times376.87)/0.76=\$594.48$ at 146,302 MW. $P_2=\$297.24$ at 149,996 MW. Zero at 156,646 MW.
4. **Collar.** Cap $256.75/0.76=\$337.83$ meets the line at 149,492 MW; floor $138.25/0.76=\$181.91$ meets it at 152,576 MW.
5. **Price at exactly the requirement.** On the slope, $594.48-(594.48-297.24)\times\frac{147{,}779.5-146{,}302}{149{,}996-146{,}302}=\$475.58$. The collar takes it to **\$337.83**. The cap binds at the target itself, not only in deep shortage.
6. **A short auction.** Hold 2028/29's cleared 176,560.9 MW ICAP flat: at 0.7668 that is 135,387 MW UCAP, **12,393 MW short**. The uncapped curve prices at its ceiling, \$594.48; the collar clears **\$337.83**, about \$16.69 billion for the year. This was the field guide's high case for the December auction, a bracket and not a forecast. The real auction cleared less, 131,466.2 MW, and was 16,313.3 MW short at the same \$337.83.
7. **A seller.** At \$337.83 a 1,000 MW ICAP unit earns $1{,}000\times r\times337.83\times365$: nuclear (0.96) \$118.4 million, [[Dual-Fuel Capability|dual-fuel]] CT (0.76) \$93.7 million, [[Combined-Cycle Gas Turbine|combined cycle]] (0.75) \$92.5 million, 4-hour storage (0.57) \$70.3 million, [[Single-Axis Tracking|tracking solar]] (0.07) \$8.6 million a year.
8. **A buyer.** 1,000 MW of [[Peak Load Contribution|obligation peak load]], with the zonal scaling factor set to 1 as a simplification, owes $1{,}000\times0.9232=923.2$ MW UCAP and pays $923.2\times337.83\times365=\$113.8$ million, or **\$13.00/MWh** at a 100% [[Load Factor|load factor]] and **\$21.66/MWh** at 60%. Real 2028/29 scaling factors were 0.8844 to 0.9316 in the zones note 18 tested, so this overstates a real bill.

Prices are the same on the posted, un-subtracted curve (cap meeting at 160,551 MW) because the collar binds either way. Only the quantities shift, by about 11,060 MW.

## What Practitioners Say

**Is a high price the market working?**
- [[PJM Interconnection|PJM]] says the market is "doing what it was designed to do" ([Powering Reliability, p.6](https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2026/20260506-powering-reliability-through-market-design.pdf)). [[Todd Snitchler]], head of the generators' trade group, says prices have switched from signaling retirement to paying resources to stay and enter ([[POLITICO Energy 2026-10-19 Electricity demand is soaring. Todd Snitchler is trying to get ahead of it (Transcript)#^t000829|POLITICO Energy 8:29]]). [[Glen Thomas]], who speaks for generators that benefit, calls the roughly \$275 clearing price "pro-consumer by most measures" and blames earlier low prices and delayed auctions for the shortfall ([[The Energy Markets Podcast 2026-10-19 S5E11 P3's Glen Thomas sees PJM making progress in responding to (Transcript)#^p0012|The Energy Markets Podcast ¶12]]; [[The Energy Markets Podcast 2026-10-19 S5E11 P3's Glen Thomas sees PJM making progress in responding to (Transcript)#^p0011|¶11]]).
- PJM's monitor disagrees: "it is misleading to assert that the capacity market results are simply just a reflection of supply and demand." It attributes \$6.27 billion (61.8%) of 2028/29 revenue to forecast [[Computational Load|data center load]] ([IMM Part A, pp.4, 6-8](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)). [[Tyson Slocum]] of [[Public Citizen]] relies on that estimate ([[The Energy Markets Podcast 2026-11-01 S5E12 Public Citizen's Tyson Slocum on the risks to electricity (Transcript)#^p0020|The Energy Markets Podcast ¶20]]). [[Brent Nelson]] of [[Ascend Analytics|Ascend]] argues the problem is structural, "any [[Load Growth|load growth]] from any source would have caused the same problem" ([[Currents 2026-08-27 Ep362 Load Growth and the Future of Capacity Markets (Transcript)#^t000519|Currents 5:19]]).

**Can a capacity market finance new entry?**
- Nelson says competitive capacity markets "are just not well suited to incentivize new entry", a weakness hidden for two decades because load did not grow, and that paying new-entry cost to all existing plants is unaffordable ([[Currents 2026-08-27 Ep362 Load Growth and the Future of Capacity Markets (Transcript)#^t000213|Currents 2:13]]; [[Currents 2026-08-27 Ep362 Load Growth and the Future of Capacity Markets (Transcript)#^t000414|Currents 4:14]]). He expects procurement to split between new and existing supply ([[Currents 2026-08-27 Ep362 Load Growth and the Future of Capacity Markets (Transcript)#^t000519|Currents 5:19]]).
- [[Carim Khouzami]] of [[Exelon]] says a one-year price cannot finance a 20- to 30-year asset ([[Energy Gang 2026-08-05 Is the competitive power market model broken Why changing the rules around (Transcript)#^t001934|Energy Gang 19:34]]). PJM's Board agrees in substance that a one-year commitment three years ahead "has not produced a sufficient level of bilateral contracting or price certainty" ([Board letter, 2026-01-16](https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260116-pjm-board-letter-re-results-of-the-cifp-process-large-load-additions.pdf)). The last two auctions drew 774.3 MW and 524.7 MW of new, uprated and reactivated generation, while clearing prices rose more than elevenfold from \$28.92 (field guide).
- Nelson's forecasting rule: ask how new capacity is financed. If it is rate-based or required of new loads outside the auction, the auction clears on existing supply and stays low, which is Ascend's view of [[Midcontinent Independent System Operator|MISO]] ([[Currents 2026-08-27 Ep362 Load Growth and the Future of Capacity Markets (Transcript)#^t001840|Currents 18:40]]).

**Capacity market or energy-only?**
- Nelson describes [[Electric Reliability Council of Texas|ERCOT]]'s [[Scarcity Pricing|scarcity pricing]] as "a just-in-time capacity incentive" paid to the whole [[Merit Order|supply stack]], structurally like PJM's ([[Currents 2026-08-27 Ep362 Load Growth and the Future of Capacity Markets (Transcript)#^t000624|Currents 6:24]]). Thomas and [[Bryan Lee]] both trace the [[Missing Money|missing money]] to energy price caps, but Thomas defends the caps and Lee argues other markets succeed without capacity markets ([[The Energy Markets Podcast 2026-10-19 S5E11 P3's Glen Thomas sees PJM making progress in responding to (Transcript)#^p0020|The Energy Markets Podcast ¶20]]; [[The Energy Markets Podcast 2026-06-14 S5E1 The EMP epilogue season – Electricity Restructuring 101 (Transcript)#^p0008|The Energy Markets Podcast ¶8]]).
- David Roberts argues an [[Energy-Only Market|energy-only design]] attracts investment only if prices can rise as far as needed, and "the minute it gets that expensive, politicians intervene"; the same happens in PJM with calls to cap the capacity price ([[Volts 2026-09-11 Building a big, abundant, clean grid (Transcript)#^p0159|Volts ¶159]]). [[Caroline Golin]] says PJM participants envy ERCOT while some in ERCOT fear plants will leave without a capacity [[Signal Energy|signal]], and that neither design is right ([[Open Circuit 2026-10-27 AI bubble fears are derailing energy IPOs (Transcript)#^t005008|Open Circuit 50:08]]).
- In theory, [[Paul Joskow|Joskow]] and Tirole show that capacity-only contracts can move market power into the capacity market rather than remove it: the [[Reservation Charge|capacity charge]] replaces the suppressed energy markup, $p_K/f_2+p^{max}=p_2^C$ ([[Reliability and competitive electricity markets|Joskow 2007 p. 23]]). Free entry with scarcity rents gives $p_2=c_2+I_2/f_2$ ([[Reliability and competitive electricity markets|Joskow 2007 p. 18]]). These are model results; the page numbers follow the working-paper text held in the library.

**The collar.** [[Federal Energy Regulatory Commission|FERC]] found the circumstances support "a time-limited [[PJM Capacity Price Collar|price collar]]"; PJM's own [[Base Residual Auction|BRA]] report says a cap below the curve "can reduce the amount of investment"; and PJM's monitor says "no economic or logical rationale was presented for the minimum price" (field guide, "The price collar"). PJM calls the bind a [[Credibility Trap|credibility trap]]: high prices needed for investment trigger the intervention that destroys their credibility ([Powering Reliability, p.7](https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2026/20260506-powering-reliability-through-market-design.pdf)).

**Performance penalties.** PJM's monitor says performance assessment "can never approach the effectiveness of the energy market in providing price signals"; [[ISO New England|ISO-NE]]'s says [[Pay-for-Performance]] "creates outsized risks from modest shortages" ([PJM 2025 SOM §5, p.16](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec5.pdf); [ISO-NE monitor, p.9](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)).

## Where It Shows Up

- **[[PJM Interconnection|PJM]].** Planning parameters workbook for each [[Delivery Year|delivery year]], sheets `Planning Parameters` and `Net CONE` ([2029/30](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx)); the [[Base Residual Auction|BRA]] results report and workbook, sheets `BRA Load Pricing Results` and `BRA CTRs`; the [[Effective Load Carrying Capability|ELCC]] class ratings; and the monitor's auction analyses. Watch the posted curve points: the same labels repeat in a [[Price Responsive Demand|PRD]] block, and when the cap sits below $P_2$ the labels shift (note 13, Calculation 1.3).
- **[[Midcontinent Independent System Operator|MISO]].** [[Planning Resource Auction|PRA]] results and the annual [[Loss of Load Expectation|LOLE]] study report, Tables ES-1 and ES-2; the [[Reliability-Based Demand Curve|RBDC]] curves are posted before the auction in the PRA document folder ([BPM-011 Appendix K](https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip)).
- **NYISO.** Monthly spot auction results and demand curve parameters; the monitor's State of the Market report.
- **[[ISO New England|ISO-NE]].** [[Forward Capacity Market|FCM]] results page and the monitor's annual report.
- **Bills.** PJM load sees a capacity line on the [[Load-Serving Entity|LSE]]'s settlement statement as the [[Locational Reliability Charge]]; retail customers see it inside supply rates, with the obligation set by their [[Peak Load Contribution|peak load contribution]].

## Common Misconceptions

- **"The clearing price is what consumers pay."** Hedged load does not pay the clearing price, and [[Load-Serving Entity|LSEs]] pay the [[Final Zonal Capacity Price]] on a scaled obligation ([BRA report, p.7](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf); note 18, C15b).
- **"The \$554.72 no-collar price is the market value of scarcity."** It is the normal demand curve's own ceiling, Point 1, which [[PJM Interconnection|PJM]]'s simulation hit because supply ended left of the curve. It says what the administrative ceiling is, not what scarcity is worth (field guide).
- **"A higher headline price means every seller earns more."** The cap is fixed in [[Installed Capacity Rating|ICAP]] terms, so the reference CT earns \$93.7/kW-year at both the 2028/29 and 2029/30 caps; the [[Unforced Capacity|UCAP]] headline rose only because ratings fell.
- **"[[One-Day-in-Ten-Years Criterion|1-in-10]] means one blackout every ten years."** PJM's standard is 0.1 loss-of-load days a year, and [[Electric Reliability Council of Texas|ERCOT]]'s counts events with duration and depth limits ([16 TAC §25.508](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-508)).
- **"[[ISO New England|ISO-NE]] is the harsh performance market."** Its rate was \$9,337/MWh but is \$3,500/MWh after 2026-08-31, against PJM's \$3,130.45/MWh for 2028/29 (note 18; field guide).

## Source Conflicts and Limits

- **[[PJM Interconnection|PJM]]'s 2029/30 curve was first posted without the [[Fixed Resource Requirement|FRR]] deduction; the 10/27/26 file fixes it.** Notes 13 and 18 read a version whose "adjusted for FRR" row still showed 158,712.4 MW, so note 13 walked those points as the real curve and note 18 warned against stacking [[Reliability Pricing Model|RPM]]-only supply against them. The [parameters workbook](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx), revision "10/27/26 - Added final FRR obligations" (read 2026-11-04), keeps 158,712.4 MW as the unadjusted requirement and posts 147,779.5 MW adjusted for FRR, the basis this note uses. The [[Base Residual Auction|BRA]] ran on that basis: the results workbook of 2026-12-22 also shows 147,779.5 MW. The updated [[Variable Resource Requirement Curve|VRR]] curves that PJM had tied to [[Federal Energy Regulatory Commission|FERC]] action on [[Interim Resource Adequacy Service|IRAS]] (ER26-3515) did not come.
- **[[Planning Reserve Margin|IRM]] for 2026/27.** PJM's 2028/29 report prints 18.6%; the [[2026-2027 Base Residual Auction|2026/27 BRA]] ran on 19.1% ([[Forecast Pool Requirement|FPR]] 0.917), and 18.6% is the later Third Incremental value. The same table prints 17.7% for 2024/25 where the 2024/25 report states 14.7%. Use the auction's own report (note 18, C11; capacity-adequacy audit).
- **Reserve margin, 2028/29.** The monitor's 14.4% is the RPM-only margin; PJM's 14.7% adds FRR on both sides. Both are right for their measures.
- **Podcast numbers against the record.** Thomas's "roughly \$275" is close to the 2025/26 price of \$269.92. Snitchler's "\$28" is 2024/25's \$28.92 ([[POLITICO Energy 2026-10-19 Electricity demand is soaring. Todd Snitchler is trying to get ahead of it (Transcript)#^t000729|POLITICO Energy 7:29]]). Khouzami's \$775 [[Commonwealth Edison|ComEd]] no-cap price ([[Energy Gang 2026-08-05 Is the competitive power market model broken Why changing the rules around (Transcript)#^t001621|Energy Gang 16:21]]) matches PJM's \$776.69 to rounding. [[Exelon]]'s "\$32 billion" for capacity over two years ([[Energy Gang 2026-08-05 Is the competitive power market model broken Why changing the rules around (Transcript)#^t001722|Energy Gang 17:22]]) differs from the \$30.8 billion of the 2025/26 and 2026/27 BRAs combined; the period it covers is not stated, so this note does not reconcile them. One mined episode states the PJM price in \$/MWh, a unit error flagged at extraction ([[NGI's Hub & Flow 2026-10-01 LNG, Oilsands, AI Canada’s Top Natural Gas Producer Assesses What Comes Next (Transcript)#^t001611|NGI's Hub & Flow 16:11]]).
- **Share of the bill.** Snitchler puts capacity at roughly 7 to 10% of an electricity bill ([[POLITICO Energy 2026-10-19 Electricity demand is soaring. Todd Snitchler is trying to get ahead of it (Transcript)#^t000934|POLITICO Energy 9:34]]); the monitor's 17.1% is a share of wholesale cost. Different denominators, and Snitchler speaks for generators.
- **California** rests on search summaries and secondary sources. [[Southwest Power Pool|SPP]]'s margins and deficiency payment were read in its tariff and 2026 reports on 2026-12-28; its battery contract prices are still secondary. [[California Public Utilities Commission|CPUC]] and [[California Independent System Operator|CAISO]] sites did not resolve from the research machine. NYISO's 2026 prices are secondary (Modo).
- **[[ISO New England|ISO-NE]] performance rate.** Note 13 used \$9,337/MWh throughout; note 18 corrects it to \$3,500/MWh after 2026-08-31 and says everything built on the old rate is overstated by 2.67 times.

## Related

[[Resource Adequacy]] · [[Missing Money]] · [[Energy-Only Market]] · [[Capacity Mechanism]] · [[Reliability Pricing Model]] · [[Base Residual Auction]] · [[Variable Resource Requirement Curve]] · [[PJM Capacity Price Collar]] · [[Reliability Backstop Procurement]] · [[Planning Resource Auction]] · [[Reliability-Based Demand Curve]] · [[Installed Capacity Spot Auction]] · [[Forward Capacity Market]] · [[Forward Capacity Auction]] · [[Prompt Capacity Auction]] · [[ISO-NE Capacity Auction Reforms]] · [[Reliability Requirement]] · [[Planning Reserve Margin]] · [[Forecast Pool Requirement]] · [[Loss of Load Expectation]] · [[Net Cost of New Entry]] · [[Cost of New Entry]] · [[Unforced Capacity]] · [[Accredited Unforced Capacity]] · [[Effective Load Carrying Capability]] · [[ELCC Class Rating]] · [[Marginal Capacity Accreditation]] · [[Capacity Performance]] · [[Pay-for-Performance]] · [[Fixed Resource Requirement]] · [[Locational Deliverability Area]] · [[Peak Load Contribution]] · [[Final Zonal Capacity Price]] · [[Scarcity Pricing]] · [[Credibility Trap]] · [[Capacity Markets and Resource Adequacy Field Guide]]
