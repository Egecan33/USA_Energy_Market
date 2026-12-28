---
type: concept
title: Uplift
aliases:
- operating reserve credit
- energy uplift
- Uplift Payment
- make-whole payment
- uplift credit
- make-whole uplift
- make-whole
- make whole payment
pillars:
- grid-fundamentals
- regional-markets
- wholesale-design
tags:
- pillar/grid-fundamentals
- pillar/regional-markets
- pillar/wholesale-design
status: draft
created: '2026-11-02'
updated: '2026-12-28'
as_of: '2026-11-04'
sources:
- https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf
- https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec4.pdf
- https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf
- https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip
- https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_f.pdf
- https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf
- https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip
- https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
---

> A payment outside the market price that keeps a resource whole for following operator instructions, recovered from other participants.

Uplift exists because one marginal price cannot pay a unit whose costs are lumpy. A [[Peaking Power Plant|peaker]] with a [[Start-Up Cost|start-up cost]] and a no-load cost can be committed by the operator, run exactly as told, and still earn less from the [[Locational Marginal Pricing|LMP]] than its offer. The operator pays the gap as a make-whole credit and charges it to someone else. It matters for three reasons: it is a real cost that load and traders pay but cannot see in prices or hedge in advance, it shows where prices fail to capture what the system needed, and its allocation rules turn a trader's real-time deviation into a charge. [[Midcontinent Independent System Operator|MISO]]'s monitor says uplift is hard to forecast and hedge and generally marks where prices miss system requirements ([MISO IMM 2025 SOM, p.13](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)).

## How It Works

Every US [[Organized Wholesale Market|organized market]] computes the same quantity: as-offered cost minus market revenue, floored at zero, over a netting window. They differ in three ways ([[Wholesale Power Market Design Field Guide]]; `data/research_notes/EPTR benzeri ABD veri sistemleri/11-calc-settlement-uplift.md`, Q4):

1. **The netting window.** A loss in one window cannot be offset by a profit in another. PJM nets by operating segment within the day ([PJM Manual 28 §5.2.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf)). [[Midcontinent Independent System Operator|MISO]] nets across the whole day in day-ahead and by Commitment Period in real time ([MISO BPM-005, MS-OP-029 r61](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip)). NYISO's day-ahead guarantee nets across the whole day ([NYISO MST Attachment C §18.2.2](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf)).
2. **Who pays.** Day-ahead credits generally fall on day-ahead withdrawals. Real-time credits fall either on the participants whose deviations made the commitment necessary, or on all real-time load and exports when the commitment was for reliability. In PJM the Balancing [[Operating Reserve]] Cost Analysis (BORCA) decides which ([M28 §5.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf)).
3. **Which deviations count.** PJM computes withdrawal deviations separately for each zone, hub and interface, so a long and a short position in the same zone offset ([M28 §5.3.2.4-5](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf)). SPP counts eight types of deviation MWh, including a resource's change of operating limits ([SPP Settlements Guide 3.1 §2.7.10](https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip)).

The name changes by market:

| Market | Name | Netting | Who pays |
|---|---|---|---|
| [[PJM Interconnection\|PJM]] | Operating reserve credits, [[Lost Opportunity Cost\|lost opportunity cost]] credits | Operating segment | DA demand, [[Decrement Bid\|DECs]], [[Up-to Congestion Transaction\|UTCs]], exports; balancing to deviations or RT load plus exports |
| MISO | [[Revenue Sufficiency Guarantee]] (RSG) | Day (DA), Commitment Period (RT) | DA withdrawals; RT to constraint, deviation/[[System Headroom\|headroom]] and local reliability buckets, residue to [[Revenue Neutrality Uplift]] |
| [[ISO New England\|ISO-NE]] | [[Net Commitment Period Compensation]] (NCPC) | Commitment period, split at minimum run time | DA load obligation incl. decrement bids; RT by category, the rest to absolute deviations |
| [[New York Independent System Operator\|NYISO]] | [[Bid Production Cost Guarantee]] (BPCG), [[Day-Ahead Margin Assurance Payment]] (DAMAP) | Day | Residual funding via withdrawal billing units |
| [[Southwest Power Pool\|SPP]] | Make Whole Payment | Each RUC commitment within the day | DA load obligation; RUC to RTBM deviations |
| [[Electric Reliability Council of Texas\|ERCOT]] | [[Reliability Unit Commitment\|RUC]] make-whole, with clawback | Protocol formula not verified | Capacity-short QSEs first, then [[Load-Ratio Share\|load ratio share]] |
| [[California Independent System Operator\|CAISO]] | [[Bid Cost Recovery]] | Tariff not read | In [[Energy Imbalance Market\|WEIM]], each entity allocates, typically to metered demand plus exports |

Sources for the table are the tariffs and manuals listed under the next heading, plus [BPA's EIM 101 deck, 2018, p.77](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf) for CAISO and the [ERCOT IMM 2025 SOM, p.101](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) for ERCOT.

ERCOT is the outlier. When a RUC-committed unit earns more than its costs, "ERCOT will claw back the excess revenues", and NPRR 1172 "imposed a full rather than partial claw-back for resources that opted out of RUC settlement" ([ERCOT IMM 2025 SOM, pp.101-102](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). No clawback was found in the PJM, MISO, SPP, NYISO or ISO-NE sections read for note 11: there a committed unit keeps any profit outside its netting window.

## How It Is Calculated

The bare idea, for one commitment:

$$
U=\max\Bigl(0,\; C^{\mathrm{start}}+\sum_{t}\bigl(C^{\mathrm{noload}}_t+o_t\,q_t\bigr)-\sum_t \mathrm{[[Locational Marginal Pricing|LMP]]}_t\,q_t\Bigr)
$$

- $U$: make-whole credit, \$.
- $C^{\mathrm{start}}$: [[Start-Up Cost|start-up cost]] offer, \$ per start.
- $C^{\mathrm{noload}}_t$: no-load cost in interval $t$, \$.
- $o_t$: incremental energy offer, \$/MWh.
- $q_t$: energy produced, MWh.
- $\mathrm{LMP}_t$: price at the unit's node, \$/MWh.

[[PJM Interconnection|PJM]]'s real-time version, the Balancing [[Operating Reserve]] (BOR) credit, nets every other revenue stream the unit received in the segment ([M28 §5.2.1, PDF pp.52-53](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf), Rev. 105, effective 2026-12-01, same terms as Rev. 104, which `17-verification-calc-a.md` confirmed term by term):

$$
\mathrm{BOR}_{u,seg}=\max\Bigl(\sum_{i\in seg}\mathrm{Offer}^{RT}_{u,i}-V^{DA}-V^{Bal}-C^{DA\,OR}-R^{SR}-R^{[[Non-Synchronized Reserve|NSR]]}-R^{Sec}+\mathrm{MRNO}-C^{React},\ 0\Bigr)
$$

- $\mathrm{Offer}^{RT}$: start-up, no-load and energy offer for interval $i$, \$.
- $V^{DA}$, $V^{Bal}$: day-ahead and [[Real-Time Market|balancing market]] value, \$.
- $C^{DA\,OR}$: day-ahead operating reserve credit already paid, \$.
- $R^{SR}, R^{NSR}, R^{Sec}$: synchronized, non-synchronized and [[Secondary Reserve|secondary reserve]] revenue above cost, \$.
- $\mathrm{MRNO}$: Market Revenue Neutrality Offset, \$. $C^{React}$: reactive make-whole, \$.

Charged to deviations, the credit becomes a rate:

$$
\mathrm{Rate}^{dev}_{r,d}=\frac{\mathrm{Credits}^{dev}_{r,d}}{\sum_p \mathrm{Dev}_{p,r,d}},\qquad \mathrm{Charge}_{p,r,d}=\mathrm{Rate}^{dev}_{r,d}\times \mathrm{Dev}_{p,r,d}
$$

with $r$ a region ([[Regional Transmission Organization|RTO]], East or West), $d$ a day, $p$ a participant, $\mathrm{Dev}$ in MWh and the rate in \$/MWh ([M28 §5.3.1-5.3.2.5, PDF pp.66-71](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf)). PJM runs ten separate rates with an RTO, East and West split ([PJM IMM Q2 2026 §4, Table 4-13, p.16](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf)).

The other markets use the same structure under their own names: [[Midcontinent Independent System Operator|MISO]]'s `DA_ASOF_MWP` and `RT_ASOF_MWP` (MS-OP-029 B.11-B.12, D.14-D.15), [[ISO New England|ISO-NE]]'s DA and RT [[Net Commitment Period Compensation|NCPC]] ([Appendix F §III.F.2](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_f.pdf)), NYISO's [[Bid Production Cost Guarantee|BPCG]], which also subtracts net [[Ancillary Service|ancillary services]] revenue ([MST §18.2.2.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf)), and [[Southwest Power Pool|SPP]]'s `RtMwpBaaDistRate` ([Guide 3.1 §2.6.12-13](https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip)).

## Why It Matters

Uplift is not small. [[PJM Interconnection|PJM]]'s monitor puts energy uplift credits at \$764.8 million in 2025, up 183.4% on 2024 ([PJM IMM 2025 §4, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec4.pdf)), and \$1,132.5 million in H1 2026 alone ([PJM IMM Q2 2026 §4, Table 4-1, p.7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf)). Elsewhere in 2025, on monitors' figures as collected in note 11: [[Midcontinent Independent System Operator|MISO]] day-ahead [[Revenue Sufficiency Guarantee|RSG]] \$47.8 million (+55%), NYISO guarantee payments \$81 million (+102%), [[Southwest Power Pool|SPP]] make-whole payments \$257 million (54% from [[Reliability Unit Commitment|RUC]]) and [[Revenue Neutrality Uplift|revenue neutrality uplift]] \$290 million, [[Electric Reliability Council of Texas|ERCOT]] RUC make-whole over \$21 million with \$4.5 million clawed back. [[California Independent System Operator|CAISO]]'s [[Bid Cost Recovery|bid cost recovery]] total was not found.

It is also a trading cost. A virtual bid pays uplift on its deviation, so the expected rate belongs in any [[Virtual Bidding|virtual]] P&L. PJM's H1 2026 mean [[Regional Transmission Organization|RTO]] [[Uplift Deviation Rate|deviation rate]] was \$1.288/MWh against \$0.545 a year earlier, and the East deviation rate rose from \$0.158 to \$0.958 (Table 4-13). Those rates jump after cold snaps, so a strategy tested on calm months understates them.

And it sits behind the offer cap. The \$2,000/MWh [[Hard Offer Cap|hard offer cap]] limits what can set the [[Locational Marginal Pricing|LMP]], not what can be recovered: a dispatched resource with verified costs above it can still be made whole, and [[Federal Energy Regulatory Commission|FERC]] declined [[Potomac Economics]]' request to bar that ([Order 831](https://www.govinfo.gov/content/pkg/FR-2016-12-05/html/2016-28320.htm), via [[Wholesale Power Market Design Field Guide]]).

## Worked Example

Illustrative inputs from note 11, Calculation 4.1, re-run in Python with HiGHS (SciPy `milp` and `linprog`) for this note. Three units serve four hours. A: 0 to 60 MW at \$20. B: 0 to 40 MW at \$35. C: 20 to 50 MW at \$50, no-load \$200/h, start \$1,000.

1. [[Day-Ahead Market|Day-ahead]] demand 70, 90, 98, 80 MW. The commitment MILP leaves C off. Cost \$8,230, [[Locational Marginal Pricing|LMP]] \$35 in every hour.
2. Real-time demand 72, 92, 112, 82 MW. The MILP commits C in hour 3 only, at its 20 MW minimum. Dispatch A 60, B 32, C 20. Cost \$10,430.
3. With C fixed on, B is still marginal, so the hour-3 LMP stays **\$35**. C earns $20\times35=\$700$ and costs $1{,}000+200+20\times50=\$2{,}200$.
4. Make-whole: $\max(0,\,2{,}200-700)=$ **\$1,500**.
5. Allocated to deviations: [[Load-Serving Entity|LSE]]-1 14 MWh, LSE-2 6, a virtual INC 6, an off-dispatch generator 4, total 30 MWh. Rate $1{,}500/30=$ **\$50.00/MWh**. LSE-1 pays \$700, LSE-2 \$300, the INC \$300, the generator \$200.
6. Classed as reliability instead, the same \$1,500 falls on 358 MWh of real-time load at **\$4.19/MWh**.

Two variations from the same script:

- **[[Fast-Start Pricing|Fast-start pricing]].** If C is an eligible fast-start unit, [[PJM Interconnection|PJM]] prices it at a composite offer, incremental plus amortized start and no-load, $50+1{,}000/(50\times1)+200/50=\$74$ ([M11 §2.7](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)). The [[Pricing Run|pricing run]] sets LMP at \$74, C's make-whole falls to \$720, B gets \$312 of dispatch differential LOC, and the out-of-market total drops from \$1,500 to \$1,032. Every MWh in the hour now pays \$74, not \$35.
- **Netting window.** One unit loses \$1,500 in the morning (cost \$2,200, revenue \$700) and earns \$1,000 in the evening (cost \$1,800, revenue \$2,800). Netting by commitment pays **\$1,500**; netting across the day, as in NYISO and [[Midcontinent Independent System Operator|MISO]] day-ahead, pays **\$500**.

The \$50/MWh rate comes from a toy market with little volume. Real rates are a dollar or two (see above).

## What Practitioners Say

- **Higher uplift can be the price of prudence.** [[PJM Interconnection|PJM]]'s monitor reads the [[Winter Storm Fern]] uplift as the result of [[Conservative Operations|conservative commitment]] that "vindicated PJM's strategy" compared with relying on performance incentives ([PJM IMM Q2 2026 §4, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf)). [[Midcontinent Independent System Operator|MISO]]'s monitor reads part of similar uplift the other way, estimating \$41 million avoidable from manually raised uncertainty factors ([MISO IMM Winter 2026, p.8](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)). Both are monitors, not neutral observers of their own markets' operators.
- **Fast-start pricing trades uplift for energy prices, and the sign is disputed.** PJM's monitor says it creates "a greater reliance on uplift rather than price signals as an incentive to follow PJM's instructions" and cost an estimated \$2.2 billion in H1 2026 ([Q2 2026 §4, p.1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf); [§3, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)). MISO's monitor credits [[Extended Locational Marginal Pricing|ELMP]] with "a key role in achieving efficient [[Price Formation|price formation]]" ([MISO IMM 2025 SOM, p.13](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). See [[Fast-Start Pricing]].
- **Out-of-market dispatch also moves the price.** [[Paul Joskow|Joskow]] and Tirole reproduce a 2004 New England monitor illustration: a \$100/MWh unit dispatched out of merit is entered as a zero offer, and if it displaces the \$65 marginal unit the price falls to \$60, while the [[Independent System Operator|ISO]] pays the unit separately ([[Reliability and competitive electricity markets|Joskow 2007 p. 29]]). Their model shows that funding procurement through a uniform energy uplift $t$ separates producer prices $p_i$ from consumer prices $p_i+t$ ([[Reliability and competitive electricity markets|Joskow 2007 p. 35]]). These are model results, not current settlement rules, and the page numbers follow the working-paper text held in the library.
- **The monitor's reform agenda.** PJM's monitor argues uplift should net daily rather than by segment and that day-ahead [[Operating Reserve|operating reserve]] credits should go. That is a party's proposal, not a rule (as summarized in the dashboard lesson `uplift-mantigi`, from the Q2 2026 §4 report).

No mined podcast episode yet discusses wholesale make-whole payments; `kb evidence query "uplift"` returns only other senses of the word (line ratings, gas [[Natural Gas Liquid|NGL]] uplift, [[Carbon Capture and Storage|CCS]] cost uplift) as of 2026-11-04.

## Where It Shows Up

- **[[PJM Interconnection|PJM]] bills.** "[[Operating Reserve]] (Day-ahead)" and "Operating Reserve (Balancing)" charges and credits ([Manual 29](https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf)). Unit-specific credits are posted under [[FERC Order 844|Order 844]] ([PJM IMM 2025 §4, fn. 7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec4.pdf)); PJM's Data Miner feed `gen_specific_uplift_credit` carries a `generator` field (live check, `07-verification.md` row 35).
- **Rates.** PJM's ten operating reserve rates in the monitor's quarterly Table 4-13.
- **[[ISO New England|ISO-NE]].** Tariff-required Zonal [[Net Commitment Period Compensation|NCPC]] Report within 20 days of month-end and Resource-Specific NCPC Report within 90 days ([Appendix F §III.F.4](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_f.pdf)). The `monthlyassetncpc` feed lists credits by named asset (live check, `07-verification.md` row 35).
- **[[Midcontinent Independent System Operator|MISO]].** Charge types `DA_RSG_MWP`, `RT_RSG_MWP`, `DA_RSG_DIST`, `RT_RSG_DIST1` with determinant `MISO_DDC_RATE` (MS-OP-029); a daily `Total_Uplift_by_Resource.xlsx` file returned 200 on 2026-11-01 (`07-verification.md` row 35).
- **[[Southwest Power Pool|SPP]] and [[Electric Reliability Council of Texas|ERCOT]].** Settlement charge types are private (`RtMwpDistHrlyAmt`, `DaMwpMpAmt`); public totals come from the monitors' annual reports.

## Common Misconceptions

- **"Uplift is a penalty."** It is a cost-recovery payment. The deviation allocation is what makes it act like a penalty on whoever caused the commitment, which note 11 calls the US substitute for a deviation penalty in [[PJM Interconnection|PJM]] and [[ISO New England|ISO-NE]].
- **"Uplift is the hidden cost to watch."** It matters, but PJM's [[Transmission Constraint Penalty Factor|transmission penalty factor]] contribution, \$6.0 billion in H1 2026, was more than five times energy uplift ([PJM IMM Q2 2026 §1, p.38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)).
- **"Units must follow dispatch to get uplift."** The tariff says so; according to PJM's monitor, current practice pays units for energy produced even when they did not follow dispatch. PJM filed a dispatch-following screen on 2025-10-07, [[Federal Energy Regulatory Commission|FERC]] approved it on 2025-12-05, and PJM expects to implement it in H1 2027 ([Q2 2026 §4, p.6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf)). Check status after that date.

## Source Conflicts and Limits

- **[[PJM Interconnection|PJM]] balancing generator credits, 2025.** Note 11 gives \$397.7 million. That is the change column of the monitor's Table 4-1; the 2025 value is \$518.1 million. Only \$518.1 million makes the categories (200.9 + 518.1 + 43.0 + 2.1 + 0.6 = 764.7) match the \$764.8 million total to rounding; with \$397.7 million they sum to \$644.3 million. This note uses \$518.1 million, as the dashboard lesson does.
- **A broken cell in Table 4-13.** The H1 2026 [[Regional Transmission Organization|RTO]] deviation maximum is printed as \$0.017/MWh, below its own mean of \$1.288 and equal to the canceled-resources maximum. It is printed that way in the source for both years (`17-verification-calc-a.md`). Do not use it.
- **[[Electric Reliability Council of Texas|ERCOT]] clawback scope.** The monitor describes the full clawback as applying to resources that opted out of [[Reliability Unit Commitment|RUC]] settlement; ERCOT's market notice M-C110525-01, seen only through a search summary, describes `RUCCBAMT` as clawing back 100% of excess revenue generally. Neither note 11 nor its audit reconciled them, and ERCOT's Protocols were unreadable from the research machine.
- **[[California Independent System Operator|CAISO]] [[Bid Cost Recovery|bid cost recovery]]** formula and totals were not read; caiso.com did not resolve.
- **[[ISO New England|ISO-NE]]'s 2025 [[Net Commitment Period Compensation|NCPC]]** of about \$0.04 billion rests on a secondary citation.

## Related

[[Scarcity Pricing]] · [[Lost Opportunity Cost]] · [[Fast-Start Pricing]] · [[Extended Locational Marginal Pricing]] · [[Revenue Sufficiency Guarantee]] · [[Net Commitment Period Compensation]] · [[Bid Production Cost Guarantee]] · [[Day-Ahead Margin Assurance Payment]] · [[Revenue Neutrality Uplift]] · [[Bid Cost Recovery]] · [[Reliability Unit Commitment]] · [[Security-Constrained Unit Commitment]] · [[Day-Ahead Market]] · [[Two-Settlement System]] · [[Virtual Bidding]] · [[Conservative Operations]] · [[Start-Up Cost]] · [[Hard Offer Cap]] · [[Price Formation]] · [[Winter Storm Fern]] · [[Wholesale Power Market Design Field Guide]]
