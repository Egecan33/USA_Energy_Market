---
type: concept
title: Locational Marginal Pricing
aliases:
- LMP
- nodal pricing
- locational marginal price
- LMPs
- location-based marginal price
- LBMP
pillars:
- grid-fundamentals
- regional-markets
- transmission-interconnection
- wholesale-design
tags:
- pillar/grid-fundamentals
- pillar/regional-markets
- pillar/transmission-interconnection
- pillar/wholesale-design
status: draft
created: '2026-11-02'
updated: '2026-12-28'
as_of: '2026-11-04'
sources:
- https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip
- https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf
- https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip
- https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf
- https://www.pjm.com/directory/merged-tariffs/oa.pdf
- https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf
- https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf
- https://www.govinfo.gov/content/pkg/FR-2016-12-05/html/2016-28320.htm
- https://doi.org/10.2307/2555444
---

> A pricing method that sets the price of energy at each network node to the marginal cost of serving the next MWh there, built from energy, [[Transmission Congestion|congestion]] and loss components.

An LMP is the change in total system cost when one more MW is withdrawn at a bus, holding every network limit. That makes it a [[Shadow Price|shadow price]] of the dispatch problem, not anyone's offer. All seven US [[Organized Wholesale Market|organized markets]] settle energy on it: generators are paid the LMP at their node, load pays the LMP at its node or zone, and [[Virtual Bidding|virtual]] and bilateral positions settle on differences of it. It matters for three reasons. It tells a plant or a load where on the grid its MWh is worth more or less. Its congestion term funds [[Financial Transmission Right|FTRs]] and drives [[Hub-to-Node Basis|basis]] risk. And because it is assembled from duals, anything inside the optimization, including penalty factors and reserve shortages, can set it. In H1 2026 [[Transmission Constraint Penalty Factor|transmission penalty factors]] were the largest single driver of the rise in [[PJM Interconnection|PJM]]'s real-time LMP ([PJM IMM Q2 2026 §1, p.29](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)).

## How It Works

The operator runs [[Security-Constrained Unit Commitment|SCUC]] to decide which units are on and [[Security-Constrained Economic Dispatch|SCED]] to set their output. With commitment fixed, SCED is a linear program. Its dual on the power balance is the energy price. Its dual on each binding transmission constraint is that constraint's [[Shadow Price|shadow price]]. The LMP at a node combines the two through shift factors ([[Wholesale Power Market Design Field Guide]]; `data/research_notes/EPTR benzeri ABD veri sistemleri/10-calc-clearing-lmp.md`, Calculation 3).

Three facts follow from that construction.

1. **With no [[Transmission Congestion|binding constraint]] and no losses, every node has the same price.** The congestion term separates nodes only when a line or interface is at its limit ([ISO-NE Primer, p.23](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf)).
2. **A node can price above every offer in the market.** Serving one more MW behind a constraint can mean raising one unit and backing down another, so the marginal cost is a combination of offers. The worked example below prices a bus at \$60 when no offer exceeds \$40.
3. **Only the total is physical.** Moving the [[Reference Point|reference point]] shifts dollars between the energy and congestion components and leaves every LMP unchanged. A [[Marginal Congestion Component|congestion component]] compared across [[Independent System Operator|ISOs]], or across a reference change, is not like for like.

Each market runs this twice. The [[Day-Ahead Market|day-ahead market]] clears hourly LMPs on bids and offers. The [[Real-Time Market|real-time market]] clears 5-minute LMPs on actual conditions (15-minute settlement intervals in [[Electric Reliability Council of Texas|ERCOT]]), and the [[Two-Settlement System|two-settlement system]] pays deviations from day-ahead at the real-time price. Where a [[Pricing Run|pricing run]] differs from the dispatch run, as under [[Fast-Start Pricing|fast-start pricing]] or [[Midcontinent Independent System Operator|MISO]]'s [[Extended Locational Marginal Pricing|ELMP]], the settled LMP is the pricing-run value.

Prices are then averaged for trading and retail. A [[Trading Hub|hub]] price is a fixed-weight average of nodal LMPs, and a load zone price is a load-weighted average:

$$
\mathrm{LMP}_{\mathrm{Hub}}=\sum_i W_i\,\mathrm{LMP}_i,\qquad \sum_i W_i=1
$$

MISO fixes most hub weights in advance ([BPM-002 §5.1.2, eq. 5-12](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip)). [[ISO New England|ISO-NE]]'s hub is an arithmetic average of its nodes ([Market Rule 1 III.2.8(b)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf)). MISO zone weights are each node's share of zone load, from the state estimator seven days before the operating day ([BPM-002 §5.1.3, eq. 5-13](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip)). NYISO settles on 11 load-weighted zones and has no hubs in its tariff ([NYISO MST §17.1.5](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf)).

## How It Is Calculated

Take the lossless [[Independent System Operator|ISO]] form of the dispatch problem. Generator output $g_i$ and load $d_i$ are in MW, offers $c_i$ in \$/MWh, shift factors $S_{i,k}$ are dimensionless (MW on constraint $k$ per MW injected at $i$ and withdrawn at the reference), and limits $F_k$ are in MW:

$$
C^{*}(d)=\min_{g}\ \sum_i c_i g_i\quad\text{s.t.}\quad\sum_i g_i=\sum_i d_i\ \ (\lambda),\qquad\sum_i S_{i,k}(g_i-d_i)\le F_k\ \ (\mu_k\ge 0),\qquad 0\le g_i\le\bar g_i
$$

By the envelope theorem the price at bus $i$ is the derivative of minimum cost with respect to load there:

$$
\mathrm{LMP}_i=\frac{\partial C^{*}}{\partial d_i}=\lambda-\sum_k S_{i,k}\,\mu_k
$$

Adding losses $L(P)$ to the balance gives the full three-part form:

$$
\mathrm{LMP}_i=\underbrace{\lambda}_{\text{energy}}+\underbrace{\lambda\,(DF_i-1)}_{\text{loss}}\;\underbrace{-\sum_k S_{i,k}\,\mu_k}_{\text{[[Transmission Congestion|congestion]]}},\qquad DF_i=1-\frac{\partial L}{\partial P_i}
$$

- $\lambda$: [[System Energy Price|energy component]] at the reference, \$/MWh.
- $\mu_k$: [[Shadow Price|shadow price]] of constraint $k$, \$/MWh, positive when the upper limit binds.
- $S_{i,k}$: [[Power Transfer Distribution Factor|shift factor]] of bus $i$ on constraint $k$, dimensionless. Called PTDF or GF depending on the market.
- $DF_i$: delivery factor, dimensionless. $\partial L/\partial P_i$ is the marginal loss factor for an injection at $i$.

The derivation and signs are re-derived and confirmed against MISO's equations in `17-verification-calc-a.md`. With $n$ binding constraints there are $n+1$ marginal resources, and PJM's solver uses the same counting rule ([PJM Manual 11 §2.5.3.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)).

How each market writes it:

| Market | Published identity | Reference | Source |
|---|---|---|---|
| [[Midcontinent Independent System Operator\|MISO]] | $LMP_i=MEC_r+MLC_i+MCC_i$, with $MLC_i=-MLSF_i\times MEC_r$ | Load-distributed [[Reference Point\|reference bus]]; $MEC_r=\sum_i D_i LMP_i/\sum_i D_i$ (eq. 5-9) | [BPM-002 r27 §5.1.1, eq. 5-1 to 5-11](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) |
| NYISO | $\gamma_i=\lambda_R+\gamma_{Li}+\gamma_{Ci}$, $\gamma_{Ci}=-\sum_k GF_{ik}\mu_k$ | Fixed bus: Marcy 345 kV | [NYISO MST §2.18, §17.1.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| [[Southwest Power Pool\|SPP]] | $LMP_i=MEC_b+MLC_i+MCC_i$, $MCC_i=-\sum_k Sens_{ik}SP_k$ | Distributed load bus by [[Balancing Authority\|balancing area]] | [Marketplace Protocols 121 §4.5.3.1, PDF pp.225-226](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) |
| [[PJM Interconnection\|PJM]] | System energy + congestion + [[Marginal Loss Component\|marginal loss price]] | Load-weighted reference that "varies with the distribution of load" | Words in [OA Sch. 1 §2.5(c)](https://www.pjm.com/directory/merged-tariffs/oa.pdf); split in [Manual 11, pp.13, 22](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf) |
| [[ISO New England\|ISO-NE]] | Energy + congestion + marginal loss | One energy component across all locations each hour (live check) | [Market Rule 1 III.2.5(a)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) |
| [[Electric Reliability Council of Texas\|ERCOT]] | LMP only in the public LMP report; no component fields | Not read | [ERCOT public API spec](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json) |
| [[California Independent System Operator\|CAISO]] | Energy + congestion + loss + greenhouse gas (`MCE`, `MCC`, `MCL`, `MGHG`) | Not read | [gridstatus caiso.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/caiso/caiso.py), secondary |

MISO computes the identity in a different order in each market. Day-ahead, the LMP is the shadow price and [[Marginal Congestion Component|MCC]] is the residual. In real time, MEC is the shadow price and the LMP is the sum (eq. 5-10, 5-11). The published numbers come out the same.

The formula is the textbook result of spot pricing theory ([Bohn, Caramanis and Schweppe 1984](https://doi.org/10.2307/2555444); [Schweppe et al. 1988](https://doi.org/10.1007/978-1-4613-1683-1)), and the congestion-rights side follows Hogan's contract networks ([Hogan 1992](https://doi.org/10.1007/BF00133621)). Note 10 tags those foundations as bibliographic metadata only. The tariff texts above are what the markets actually apply.

**Two consequences of the algebra.**

- **Congestion surplus.** Load pays $\sum_i \mathrm{LMP}_i d_i$ and generators receive $\sum_i \mathrm{LMP}_i g_i$. Their difference is $\sum_k \mu_k F_k$, the [[Congestion Revenue|congestion revenue]] that funds [[Financial Transmission Right|FTRs]].
- **Loss surplus.** With quadratic line losses, $\sum_i LF_i P_i=2L$, so charging every MW at the marginal loss rate collects about twice the actual cost of losses, and the excess is refunded. NYISO calls this over-collection "residual loss payments" ([MST §17.1.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf)). Note 17 confirms the factor of two for quadratic losses with no binding constraint.

**Hourly and 5-minute prices.** Real-time LMPs are computed every 5 minutes. MISO's hourly LMP is the time-weighted average of the 5-minute ex-post prices, with a missing interval's weight moved to the last or next successful interval, or split between both when one interval inside the hour is missing (BPM-002 r27 §9.1.5.1, PDF p.321), and MISO load settles on that hourly value ([MS-OP-029 r61, PDF pp.190, 193](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip)). PJM load submits hourly MWh, so it effectively pays the simple hourly mean of 5-minute prices ([PJM Manual 28 §1A.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf); `17-verification-calc-a.md`, C1 and C2).

## Why It Matters

- **It is the price of energy in every [[Organized Wholesale Market|organized market]].** [[PJM Interconnection|PJM]]'s real-time load-weighted LMP averaged \$72.54/MWh in H1 2026 against \$51.75 a year earlier ([PJM IMM Q2 2026 §1, pp.5, 29](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)).
- **Penalty factors can set it.** Of the \$20.79/MWh rise in PJM's real-time LMP in H1 2026, transmission constraint penalty factors contributed \$9.43 (45.3%) and fuel \$7.26 (34.9%). Penalty factors added \$14.75/MWh, or \$6.0 billion of \$29.3 billion of real-time load cost. The monitor ties this to PJM reducing line limits in [[Security-Constrained Economic Dispatch|SCED]] below actual ratings, and estimates the effect would fall to \$0.06/MWh with the limits restored ([Q2 2026 §1, pp.29, 38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)).
- **[[Transmission Congestion|Congestion]] is a large, separate pot.** PJM's total congestion was \$3,539.7 million in H1 2026 against \$1,264.7 million a year earlier ([Q2 2026 §1, p.83](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)).
- **Caps apply to offers, not to the price.** The \$2,000/MWh [[Hard Offer Cap|hard offer cap]] limits verified offers used to calculate LMP, but [[Federal Energy Regulatory Commission|FERC]] notes LMPs "may exceed \$2,000/MWh due to losses and congestion" ([Order 831](https://www.govinfo.gov/content/pkg/FR-2016-12-05/html/2016-28320.htm)). PJM's \$3,700/MWh limit caps the [[System Energy Price|energy component]] in a reserve shortage, and congestion and losses sit on top ([Manual 11, p.75](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf); audit in `data/research_notes/audits/wholesale-design.md`).
- **Two real-time prices in PJM.** Since [[Fast-Start Pricing|fast-start pricing]] went live on 2021-09-01, PJM has a [[Pricing Run|dispatch LMP]] and a pricing LMP. In H1 2026 the pricing LMP averaged \$72.54 against a dispatch LMP of \$67.22 ([Q2 2026 §1, pp.29, 38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). See [[Uplift]] for what the gap does to make-whole payments.

## Worked Example

Illustrative inputs from note 10, Calculation 3, re-run in Python with HiGHS (SciPy `linprog`) for this note. A triangle of three lines with equal [[Impedance|reactance]]. Gen A at bus 1 offers 500 MW at \$20. Gen B at bus 2 offers 300 MW at \$40. Load is 100 MW at bus 2 and 300 MW at bus 3. Line 1-3 is limited to 200 MW.

1. With equal reactances, a MW sent from bus 1 to bus 3 flows 2/3 on the direct line and 1/3 around, so $F_{13}=\tfrac23 P_1+\tfrac13 P_2$, with $P_1=g_A$ and $P_2=g_B-100$.
2. Without the limit, A would serve all 400 MW at \$20 for \$8,000, but that puts 300 MW on line 1-3. With $F_{13}=200$ and $g_A+g_B=400$: $\tfrac13 g_A+100=200$, so $g_A=300$ and $g_B=100$. Cost \$10,000. Flows are 100, 200 and 100 MW on lines 1-2, 1-3 and 2-3.
3. Both units are partly loaded, so both are marginal. With the reference at bus 3: $20=\lambda-\tfrac23\mu$ and $40=\lambda-\tfrac13\mu$. Subtracting gives $\mu=60$ and $\lambda=60$.
4. **LMPs are \$20, \$40 and \$60.** Bus 3 pays \$60 although no offer exceeds \$40: one more MW there means 2 MW more from B and 1 MW less from A, or $2\times40-20=60$.
5. Load pays $100\times40+300\times60=\$22{,}000$. Generators receive $300\times20+100\times40=\$10{,}000$. The **\$12,000** [[Congestion Revenue|congestion surplus]] equals $\mu\times F_{13}=60\times200$.

The same LP, solved with three references:

| Reference | [[System Energy Price\|Energy component]] | [[Marginal Congestion Component\|MCC]] bus 1 | MCC bus 2 | MCC bus 3 | LMP |
|---|---:|---:|---:|---:|---|
| Bus 3 | 60 | −40 | −20 | 0 | 20, 40, 60 |
| Bus 1 | 20 | 0 | +20 | +40 | 20, 40, 60 |
| Load-weighted (0.25, 0.75) | 55 | −35 | −15 | +5 | 20, 40, 60 |

The [[Shadow Price|shadow price]] stays at \$60 and the dispatch at 300 and 100 MW in every row. Only the split moves.

A live check of the identity, from note 10's read of [[ISO New England|ISO-NE]]'s day-ahead file for 2026-11-02: at `.H.INTERNAL_HUB` in [[Hour-Ending Convention|hour ending]] 18, energy \$67.85 + [[Transmission Congestion|congestion]] \$0.01 + loss \$0.62 = \$68.48, the posted LMP. Across 1,207 locations the energy component was one number per hour and the parts summed exactly. [[Midcontinent Independent System Operator|MISO]]'s `INDIANA.HUB` for 2026-11-01, HE18, was $60.74+5.72+1.90=\$68.36$, with MEC backed out as LMP − MCC − [[Marginal Loss Component|MLC]] because MISO's file has no MEC row.

## What Practitioners Say

- **Locational prices show scarcity is about places and hours.** [[Michael Webber|Webber]] notes West Texas curtailing wind and solar at negative prices while Houston sees high prices, and treats transmission as the fix for gaps in place ([[Energy Capital Podcast 2026-09-16 Everything moving on the Texas grid (Transcript)#^p0063|Energy Capital Podcast ¶63]]). [[Electric Reliability Council of Texas|ERCOT]]'s monitor gives the 2025 size of that gap: West zone \$41.59 against \$36.94 systemwide ([ERCOT IMM 2025 SOM, p.23](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).
- **[[Transmission Congestion|Congestion cost]] is redispatch, and its size is contested.** Georg Rute, arguing for dynamic line ratings, defines congestion cost as the extra fuel of running a nearby expensive plant and puts it at \$17 to 20 billion a year in the US and about \$200 per [[PJM Interconnection|PJM]] household ([[Energy Gang 2026-10-29 The future of the grid Can new technologies deliver more electricity without (Transcript)#^t001336|Energy Gang 13:36]]). That is an interested party's estimate, and it is not the same quantity as the [[Marginal Congestion Component|congestion component]] of LMP or PJM's \$3.5 billion H1 2026 congestion total above. [[Paul Joskow|Joskow]] warns that "the [[Congestion Revenue|congestion rent]] and the congestion cost are sometimes confused" and separates the rent $\eta K$ from the redispatch cost ([[Merchant Transmission Investment|Joskow 2005 p. 16]]; page numbers follow the 2003 working-paper text held in the library).
- **Price differences explain who fights new lines.** David Pomerantz says interregional lines import cheaper power into a dearer region, which is why owners of the expensive local plants oppose them ([[Shift Key with Robinson Meyer 2026-10-29 How the Permitting Reform Bill’s Best Stuff Works (Transcript)#^t003848|Shift Key with Robinson Meyer 38:48]]).
- **High LMP hours are getting more common in PJM winters.** Peter Balash says that in January 2026 "the amount of time that the locational marginal price exceeded \$400 is far greater now", which he attributes to less cheap dispatchable generation and gas constrained by heating demand ([[USEA Power Sector Podcast 2026-10-14 The Role of Coal Power in Grid Reliability Meeting the Challenges (Transcript)#^t011040|USEA Power Sector Podcast 1:10:40]]). He gives no count of hours, on an episode about the case for coal in reliability.
- **Locational prices could reach the distribution grid.** Bruce Nordman says California pilot tariffs already carry hourly locational prices for areas of several hundred thousand people ([[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0055|Volts ¶55]]). Those are retail pilots, not wholesale LMPs.
- **Penalty factors: operator prudence or price-raising?** PJM's monitor argues the reduced [[Security-Constrained Economic Dispatch|SCED]] limits set prices that real line ratings would not have, and that PJM's \$30,000/MWh day-ahead dispatch-run and \$2,000/MWh pricing-run penalty factors produce inconsistencies between prices and cleared MW ([Q2 2026 §3, p.58](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf); [Manual 11, p.81](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)). The case for PJM's practice is reliability margin on constraints it cannot rate precisely. The field guide's "Live Debates" section keeps both sides.

## Where It Shows Up

| Market | Files or feeds | Fields |
|---|---|---|
| [[PJM Interconnection\|PJM]] | Data Miner 2 `da_hrl_lmps`, `rt_hrl_lmps`, `rt_fivemin_hrl_lmps` | `total_lmp_rt`, `system_energy_price_rt`, `congestion_price_rt`, `marginal_loss_price_rt` and `_da` ([gridstatus pjm.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/pjm.py)). Hub weights in [LMP Hub Definitions](https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-hub-definitions.xlsx) |
| [[Midcontinent Independent System Operator\|MISO]] | `YYYYMMDD_da_expost_lmp.csv`, `..._da_exante_lmp.csv`, `..._rt_lmp_final.csv` | Rows `LMP`, `MCC`, `MLC` by node, `HE 1` to `HE 24`; [[System Energy Price\|MEC]] = LMP − [[Marginal Congestion Component\|MCC]] − [[Marginal Loss Component\|MLC]] |
| [[ISO New England\|ISO-NE]] | `WW_DALMP_ISO_YYYYMMDD.csv`, `lmp_rt_final_YYYYMMDD.csv`, `lmp_5min_YYYYMMDD_HH-HH.csv` | `Locational Marginal Price`, `Energy Component`, `Congestion Component`, `Marginal Loss Component` |
| NYISO | `damlbmp`, `realtime` | `LBMP ($/MWHr)`, `Marginal Cost Losses`, `Marginal Cost Congestion`, with [[Transmission Congestion\|congestion]] posted at the opposite sign |
| [[Southwest Power Pool\|SPP]] | `DA-LMP-SL-*.csv`, `RTBM-LMP-SL-*.csv` | `LMP`, `MLC`, `MCC`, `MEC` |
| [[Electric Reliability Council of Texas\|ERCOT]] | `NP6-788-CD` LMPs by [[Security-Constrained Economic Dispatch\|SCED]] interval, `NP6-905-CD` [[Settlement Point\|settlement point]] prices, `NP6-86-CD` shadow prices | `LMP`, `SCEDTimestamp`, `settlementPointPrice`, `shadowPrice` |
| [[California Independent System Operator\|CAISO]] | [[Open Access Same-Time Information System\|OASIS]] `PRC_LMP`, `PRC_INTVL_LMP` | `MCE`, `MCC`, `MCL`, `MGHG` |

The PJM, NYISO, SPP and CAISO field names come from open-source client code and are secondary. MISO, ISO-NE and ERCOT were read from the files or API specification (note 10, Calculation 3, item 6). The monitors' annual and quarterly reports carry the decompositions of price changes used above.

## Common Misconceptions

- **"The LMP is the marginal unit's offer."** Only with no [[Transmission Congestion|binding constraint]]. Behind a constraint it is a combination of offers and can exceed all of them, as bus 3 does at \$60.
- **"The [[Marginal Congestion Component|congestion component]] measures congestion at a node."** It measures congestion relative to the chosen reference. Move the reference and a node's congestion component changes sign while its LMP does not.
- **"NYISO congestion has the same sign as everyone else's."** The tariff writes $\gamma_{Ci}=-\sum GF_{ik}\mu_k$, but NYISO posts congestion with the opposite sign: LBMP = energy + loss − posted congestion. NYISO's LBMP training deck says so (pp. 8 and 32). Tested 2026-12-28 on [[Energy Information Administration|EIA]]'s copies of NYISO's zone prices: only the reversed sign gives every zone the same energy price, in 9,312 of 9,312 congested day-ahead hours (January 2024 to June 2025) and 37,327 of 37,327 real-time intervals of 2025 ([EIA day-ahead file](https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv)).
- **"Hub prices are what load pays."** Hubs are trading references. Load pays zone or nodal prices, and in [[Electric Reliability Council of Texas|ERCOT]]'s West zone in 2025 that was \$4.65 above the system average.
- **"The hourly real-time price is only for reference."** [[Midcontinent Independent System Operator|MISO]] load settles on it, and [[PJM Interconnection|PJM]] load effectively does (note 17, C2).
- **"The \$2,000 cap caps the LMP."** It caps offers. Congestion, losses and [[Scarcity Pricing|shortage pricing]] can take the LMP higher.

## Source Conflicts and Limits

- **[[PJM Interconnection|PJM]]'s formula.** PJM's Operating Agreement defines the components in words, and the split is in Manual 11, but note 10 found PJM's equation in neither M11 nor the OA. The [[Reference Point|reference bus]] description rests on the monitor's report ([2025 SOM §11](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec11.pdf)).
- **[[Southwest Power Pool|SPP]] version.** Note 10 first cited Protocols v120a, which carries pending changes. Since 2026-12-28 it cites 121, the version in force since 2026-11-03, linked above. Its LMP section reads the same as in v120.
- **[[Electric Reliability Council of Texas|ERCOT]] and [[California Independent System Operator|CAISO]].** ERCOT's Nodal Protocols and CAISO's tariff could not be opened from the research machine on 2026-11-01. ERCOT's 15-minute [[Settlement Point|settlement point]] price formula is unconfirmed beyond its structure: after [[Real-Time Co-Optimization|real-time co-optimization]] went live on 2025-12-05 the [[Operating Reserve Demand Curve|ORDC]] adder was replaced by [[Ancillary Service|ancillary service]] demand curves and the shortage value sits inside the LMP, with the [[Reliability Deployment Price Adder]] kept (note 10, Calculation 9).
- **The foundations are cited from metadata.** Note 10 did not read Schweppe et al. or Hogan; the wholesale-design audit checked the sign conventions against Bohn, Caramanis and Schweppe 1984 and found no error.
- **Podcast figures.** No mined episode yet explains how an LMP is computed; the podcast items above are claims about price outcomes, and two come from speakers arguing for a remedy or a fuel. `kb evidence query "locational marginal price"` returned seven items as of 2026-11-04.

## Related

[[Shadow Price]] · [[Marginal Congestion Component]] · [[Marginal Loss Component]] · [[System Energy Price]] · [[Reference Point]] · [[Power Transfer Distribution Factor]] · [[Transmission Congestion]] · [[Congestion Revenue]] · [[Financial Transmission Right]] · [[Trading Hub]] · [[Hub-to-Node Basis]] · [[Zonal Model]] · [[Security-Constrained Economic Dispatch]] · [[Security-Constrained Unit Commitment]] · [[Two-Settlement System]] · [[Day-Ahead Market]] · [[Real-Time Market]] · [[Pricing Run]] · [[Fast-Start Pricing]] · [[Extended Locational Marginal Pricing]] · [[Transmission Constraint Penalty Factor]] · [[Hard Offer Cap]] · [[Scarcity Pricing]] · [[Uplift]] · [[Virtual Bidding]] · [[Price Formation]] · [[Merchant Transmission Investment]] · [[Wholesale Power Market Design Field Guide]]
