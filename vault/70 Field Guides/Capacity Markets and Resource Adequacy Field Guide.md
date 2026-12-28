---
type: guide
title: Capacity Markets and Resource Adequacy Field Guide
aliases: []
pillars: [capacity-adequacy]
tags: [pillar/capacity-adequacy]
status: solid
created: 2026-11-01
updated: 2026-12-28
as_of: 2026-11-01
sources: []
---

## The Short Version

- A [[Capacity Market|capacity construct]] turns a [[Mandatory Reliability Standard|reliability standard]] into a quantity of MW, discounts each resource to what it contributes in risky hours, and makes load pay for that quantity. The usual standard is one loss-of-load day in ten years, or 0.1 days a year ([PJM 2026 ELCC/RRS, p.13](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf); [BRA report, p.8](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). It sets a frequency and says nothing about depth or duration.
- Four models coexist. [[PJM Interconnection|PJM]], [[Midcontinent Independent System Operator|MISO]], NYISO and [[ISO New England|ISO-NE]] run central auctions. California requires bilateral contracts and monthly showings ([Analysis Group, 2025-10-29](https://www.pjm.com/-/media/DotCom/committees-groups/task-forces/sacmstf/2025/20251029/20251029-item-02---analysis-group-education-on-caiso-resource-adequacy-construct---presentation.pdf)). [[Electric Reliability Council of Texas|ERCOT]] has a standard and no capacity product ([ERCOT IMM 2025 SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). [[Southwest Power Pool|SPP]] sets mandatory seasonal reserve margins and leaves procurement to bilateral deals ([APPA, 2024-08-06](https://www.publicpower.org/periodical/article/spp-board-approves-new-planning-reserve-margins); [Modo, 2026-04-08](https://modoenergy.com/research/en/spp-battery-capacity-contract-price-bess-bilateral-resource-adequacy-hyperscaler-nextera-google)), and its West footprint has no adequacy requirement in effect until 2027-06-01 ([Utility Dive, 2026-09-28](https://www.utilitydive.com/news/spp-resource-adequacy-western-balancing-area-baa-ferc/831482/)).
- PJM is where the fight is. Its 2028/29 auction, posted 2026-07-14, cleared at the **$325.00/MW-day cap**, procured 149,181.6 MW [[Unforced Capacity|UCAP]] against a 156,013 MW requirement, and finished **6,831.3 MW short** with a 14.7% [[Planning Reserve Margin|reserve margin]] against a 20% target ([PJM BRA report, pp.6-8](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)).
- Both famous PJM prices are administrative. The $325 is the collar. The $554.72 "no-collar" price is the normal demand curve's own ceiling ([IMM Part A, 2026-10-30, p.2](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)), so nobody has observed where this market would clear on its own.
- Accreditation moves more money than the headline price. PJM's 2029/30 ratings are 96% nuclear, 75% [[Combined-Cycle Gas Turbine|combined cycle]], 59% gas CT and 7% [[Single-Axis Tracking|tracking solar]] ([2026 ELCC/RRS, p.10](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf)). The cap is a fixed $256.75/MW-day in [[Installed Capacity Rating|ICAP]] terms, so the rise from $325.00 to $337.83 leaves the reference [[Dual-Fuel Capability|dual-fuel]] CT at $93.7/kW-yr either way. A combined cycle also holds at about $92.5/kW-yr, but only because its rating fell nearly in step, and a gas-only CT loses about $6.7/kW-yr (my arithmetic, below).
- Price alone has not drawn new firm supply in PJM. Clearing prices rose more than 11-fold from $28.92, yet the last two auctions drew only 774.3 MW and 524.7 MW of new, uprated and reactivated generation ([PJM BRA report, p.10](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)), after 2,669 MW in 2026/27 ([2026/27 report, p.6](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2026-2027/2026-2027-bra-report.pdf)). The test is soft, since both ran about 23 months ahead while PJM now puts development schedules at 44 months ([Shortfall Report, p.13](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2027-2028/2027-2028-bra-reserve-target-shortfall-report.pdf)). MISO shows the fast kind of response: its annual average in North and Central fell about 41% to $126.19 for 2026/27 as solar, imports and delayed retirements arrived ([MISO IMM 2025 SOM, pp.20, 105](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)).
- The dispute is on the demand side. PJM's monitor says "there would have been no shortfall but for the forecast [[Computational Load|data center load]]" ([IMM Part A, p.4](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)). PJM says the market is "doing what it was designed to do" ([PJM, Powering Reliability, p.6](https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2026/20260506-powering-reliability-through-market-design.pdf)). All 5,962 MW of forecast peak growth between the last two auctions comes from large-load adjustments, which rose 6,048 MW to 22,300 MW while the rest of the forecast fell 86 MW (my subtraction on the [2028/29](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-planning-period-parameters-for-base-residual-auction.xlsx) and [2029/30](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx) workbooks).
- Three rulings in four weeks drew the jurisdictional map. The [[US Court of Appeals for the D.C. Circuit|D.C. Circuit]] vacated [[US Department of Energy|DOE]]'s first [[J.H. Campbell Emergency Orders|Campbell order]] on 2026-09-11, leaving the later renewals in place for now ([Utility Dive](https://www.utilitydive.com/news/appeals-court-vacates-doe-emergency-order-michigan-power-plant/830189/); [ArentFox Schiff](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid)). [[Federal Energy Regulatory Commission|FERC]] accepted PJM's backstop and suspended it on 2026-09-29 ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)). FERC rejected PJM's curtail-first service on 2026-10-09, largely because it reached retail customers ([197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf)). States now hold the retail lever.
- Other regions moved in other directions. ISO-NE replaced forward auctions with a [[Prompt Capacity Auction|prompt auction]] ([194 FERC ¶ 61,249, 2026-03-30](https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf)) and cut its performance rate to $3,500/MWh ([196 FERC ¶ 61,172, 2026-08-31](https://www.iso-ne.com/static-assets/documents/100038/er26-3047-000.pdf)). MISO kept its sloped curve and moves to [[Marginal Capacity Accreditation|marginal accreditation]] in 2028/29. Texas shelved its [[Performance Credit Mechanism]] on 2024-12-19 ([Texas Tribune via KSAT](https://www.ksat.com/news/texas/2024/12/19/texas-regulators-shelve-an-electricity-market-reform-proposal-they-say-does-too-little-to-shore-up-grid/)). California's [[California Assembly Bill 2369|AB 2369]] on energy-only resources was vetoed on 2026-09-27 ([CalMatters](https://digitaldemocracy.calmatters.org/bills/ca_202520260ab2369)).
- The $16.4 billion is not the consumer bill, because hedged load does not pay the clearing price ([PJM BRA report, p.7](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). Capacity was 17.1% of PJM's $114.50/MWh wholesale cost in H1 2026 ([IMM Q2 2026 §1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). It is charged on peak MW, so a flat [[Data Center|data center]] pays about $12.7/MWh and a 60% [[Load Factor|load factor]] customer about $21.2/MWh for the same MW (my arithmetic).
- The next hard dates are PJM's 2029/30 auction on December 9 to 15, with results December 22, then a proposed backstop window in March 2027, then a 2030/31 auction opening 2027-05-12 with no collar on the books. My bracket for the December shortfall is roughly 8 to 12 GW. A third short auction would also reach the old tariff backstop trigger.
- A rule that avoids most errors: convert every capacity price to $/kW-yr of installed capacity for a named technology, then ask who is hedged.

## How It Actually Works

Every construct answers five questions: how much capacity, whose MW count, at what price, who pays, and what happens if the MW do not show up. [[PJM Interconnection|PJM]] is the worked case because its documents are the most complete. Formulas trace to [PJM Manual 18](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf), Rev. 63, effective 2026-09-24. I ran every number below in code and tied it to the published figure where one exists.

### Why a capacity product exists

Energy prices are capped and shortage hours are rare, so a plant's market revenue can fall short of its fixed cost ([Joskow 2008](https://doi.org/10.1016/j.jup.2007.10.003)). That gap is the [[Missing Money|missing money]], and a long-run average price at [[Net Cost of New Entry|Net CONE]] is meant to cover it ([PJM Shortfall Report, 2026-02-09](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2027-2028/2027-2028-bra-reserve-target-shortfall-report.pdf)).

$$
\text{Net CONE} = \text{[[Cost of New Entry|Gross CONE]]} - \text{E\&AS offset}
$$

Gross CONE is the annualized [[Revenue Requirement|revenue requirement]] of a reference plant, in $/MW-year of [[Installed Capacity Rating|installed capacity]]. The [[Energy and Ancillary Services Offset|E&AS offset]] is the margin that plant is projected to earn from energy and [[Ancillary Service|ancillary services]]. For PJM's 2028/29 auction the [[Regional Transmission Organization|RTO]] values are $223,800 and $129,887, so Net CONE is $93,913/MW-year, or $257.30/MW-day ICAP. Dividing by the [[Reference Resource|reference resource]]'s 79% accredited factor gives $325.69/MW-day [[Unforced Capacity|UCAP]] ([2028/29 workbook, Net CONE tab](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-planning-period-parameters-for-base-residual-auction.xlsx)). The Reference Resource is a [[Combustion Turbine|combustion turbine]] with one GE Frame 7HA ([Manual 18 §3.3.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)), and its 79% and 76% factors match the [[Dual-Fuel Capability|dual-fuel]] CT [[ELCC Class Rating|class rating]] ([2026 ELCC/RRS, p.10](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf)). From 2028/29 the RTO E&AS value is the 67th percentile of the zonal offsets, not one plant's projection ([Manual 18 §3.3.2, p.34](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)).

PJM sets two expectations for this number. The market "was designed as a residual mechanism to supplement energy revenues, not as a standalone vehicle to fully finance a $2.5 billion capital expenditure over a roughly five-year construction cycle" ([Shortfall Report, p.13](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2027-2028/2027-2028-bra-reserve-target-shortfall-report.pdf)). And when conditions leave equilibrium, the administrative estimate "will systematically understate the market-clearing price needed to attract new investment" ([Powering Reliability, p.20](https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2026/20260506-powering-reliability-through-market-design.pdf)).

### From a standard to a MW target

[[Loss of Load Expectation]] is the expected number of days per year when available capacity falls short of load. In its textbook form ([Calabrese 1947](https://doi.org/10.1109/t-aiee.1947.5059596)):

$$
\text{LOLE} = \sum_{d=1}^{365} \Pr(C_d < L_d)
$$

`C_d` is available capacity on day `d` in MW and `L_d` is that day's [[Peak Demand|peak load]] in MW. PJM's study satisfies standard [[BAL-502-RFC-03]], simulates hourly supply and demand, and ignores internal transmission limits ([2026 ELCC/RRS](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf)). It runs three subprocesses. The first finds the 50/50 "solved" peak a portfolio can serve at the [[One-Day-in-Ten-Years Criterion|1-in-10]] criterion, which yields the [[Planning Reserve Margin|Installed Reserve Margin]]. The second accredits each resource. The third computes the [[Forecast Pool Requirement]] ([2026 ELCC/RRS, p.16](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf)).

$$
\text{FPR} = (1 + \text{IRM}) \times f_{\text{pool}}
\qquad
\text{RR} = P \times \text{FPR}
$$

IRM is the required reserve as a share of forecast peak, in ICAP terms. `f_pool` is the [[Pool-Wide Accredited UCAP Factor|pool-wide accredited UCAP factor]], dimensionless. `P` is the forecast RTO peak in MW. RR is the [[Reliability Requirement]] in MW UCAP ([2029/30 parameters report, p.5](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf)). PJM then subtracts [[Fixed Resource Requirement]] obligations to get the quantity the auction must buy.

| Parameter | [[2028-2029 Base Residual Auction\|2028/29 BRA]] | [[2029-2030 Base Residual Auction\|2029/30 BRA]] |
|---|---|---|
| Forecast peak (MW) | 165,953.5 | 171,915.5 |
| Of which Load Adjustments (MW) | 16,252 | 22,300 |
| Installed Reserve Margin | 20.0% | 20.4% |
| Pool-wide accredited factor | 78.34% | 76.68% |
| Forecast Pool Requirement | 0.9401 | 0.9232 |
| Reliability Requirement (MW UCAP) | 156,013 | 158,712 |
| FRR obligation (MW UCAP) | 10,863.8 | 10,932.9 |
| [[Reliability Pricing Model\|RPM]] target after FRR (MW UCAP) | 145,149.1 | 147,779.5 (my subtraction) |
| Gross CONE ($/MW-day UCAP) | 776.14 | 840.34 |
| E&AS offset ($/MW-day UCAP) | 450.45 | 495.89 |
| Net CONE ($/MW-day UCAP) | 325.69 | 344.46 |
| Normal curve maximum ($/MW-day UCAP) | 554.73 | 594.48 (my formula run) |
| Cap / floor ($/MW-day UCAP) | 325.00 / 175.00 | 337.83 / 181.91 |

Sources: [2028/29 workbook](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-planning-period-parameters-for-base-residual-auction.xlsx), [2029/30 workbook, version of 2026-10-26](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx), [IMM Part A, p.2](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf). One trap: that 2029/30 workbook lists the FRR obligation, yet its row labeled "adjusted for FRR" and its RTO curve points still use the unadjusted 158,712.4 MW. Do not compare its 160,551 MW cap point with 2028/29's 146,703 MW. That version also updated CONE values and the DOM curve for Virginia rejoining [[Regional Greenhouse Gas Initiative|RGGI]].

The table also shows why the UCAP requirement misleads across years. From 2028/29 to 2029/30 the forecast peak rises 5,962 MW and the ICAP requirement rises 7,842 MW, yet the UCAP requirement rises only 2,699 MW, because every MW now counts for less. PJM's own decomposition shows FPR and the accredited factor falling together, so neither reads well alone ([2026 ELCC/RRS, p.9](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf)).

### Accreditation: whose MW count

Installed capacity (ICAP) is nameplate-style MW. Unforced capacity (UCAP) is what the market trades. Through 2024/25 PJM's accredited factor was one minus [[Equivalent Forced Outage Rate Demand|EFORd]]. Since 2025/26 it is the ratio of [[Accredited Unforced Capacity|Accredited UCAP]] to installed capacity, and auction volume is limited to the lesser of Accredited UCAP or [[Capacity Interconnection Right|Capacity Interconnection Rights]] plus transitional MW ([Manual 18 §4.2, p.68](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)).

PJM's rating is marginal. It measures the [[Expected Unserved Energy]] improvement from a small addition of a class, relative to the same addition of perfect capacity, with the system at the 1-in-10 criterion ([2026 ELCC/RRS, p.16](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf)):

$$
\text{[[Effective Load Carrying Capability|ELCC]]}_c = \frac{\Delta \text{EUE}_c / \Delta \text{MW}_c}{\Delta \text{EUE}_{\text{perfect}} / \Delta \text{MW}_{\text{perfect}}}
\approx \sum_h w_h \, a_{c,h}
$$

EUE is in MWh per year. The approximation on the right is mine, and it gives the intuition: `w_h` is hour `h`'s share of system risk and `a_ch` is the class's availability in that hour. A rating is an availability score weighted toward the hours that matter.

| Class | 2027/28 | 2028/29 | 2029/30 | Value at 2029/30 cap ($/kW-yr ICAP) |
|---|---|---|---|---|
| Nuclear | 95% | 96% | 96% | 118.4 |
| [[Demand Resource\|Demand resource]] | 92% | 91% | 90% | 111.0 |
| Coal | 83% | 85% | 84% | 103.6 |
| Gas CT, dual fuel | 77% | 79% | 76% | 93.7 |
| 10-hour storage | 78% | 78% | 76% | 93.7 |
| Gas [[Combined-Cycle Gas Turbine\|combined cycle]] | 74% | 78% | 75% | 92.5 |
| [[Offshore Wind Power\|Offshore wind]] | 67% | 60% | 65% | 80.2 |
| Gas CT | 61% | 67% | 59% | 72.8 |
| 4-hour storage | 58% | 59% | 57% | 70.3 |
| [[Onshore Wind Power\|Onshore wind]] | 41% | 34% | 37% | 45.6 |
| [[Single-Axis Tracking\|Tracking solar]] | 8% | 10% | 7% | 8.6 |

Ratings come from the [2026 ELCC/RRS, p.10](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf). The last column is mine: rating × $337.83 × 365 / 1,000, with $123.31/kW-yr UCAP as the base. Dual-fuel capability alone is worth about $21/kW-yr over a gas-only CT. These are class ratings, and a real unit's factor also carries a Performance Adjustment that shares out the class total by historical performance ([2026 ELCC/RRS, p.40](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf)).

Ratings swing because risk moves between seasons. PJM says 2028/29 ratings rose on a lower [[Winter Risk Share|winter risk share]] and that 2029/30 largely reversed this as winter risk share rose ([2026 ELCC/RRS, pp.10-11](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf)). This toy calculation shows the mechanism. The availabilities are invented for illustration and are not PJM inputs.

| Class | Available, winter risk hours | Available, summer risk hours | Rating at 50% winter risk | At 70% | At 85% |
|---|---|---|---|---|---|
| Gas CT, no [[Firm Fuel\|firm fuel]] | 45% | 90% | 67.5% | 58.5% | 51.8% |
| Dual-fuel CT | 75% | 90% | 82.5% | 79.5% | 77.3% |
| Solar | 0% | 30% | 15.0% | 9.0% | 4.5% |
| Wind | 40% | 12% | 26.0% | 31.6% | 35.8% |

Move risk toward winter and the CT and solar fall while wind rises, which is the direction of PJM's 2029/30 update. PJM's real shares are more winter-heavy than any column here: 77.9% of LOLE, 89.4% of [[Loss of Load Hours|LOLH]] and 96.3% of EUE in the 2029/30 case ([2026 ELCC/RRS, p.82](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf)). PJM's forward projection has the pool-wide factor falling from 78.34% in 2028/29 to 68.43% in 2036/37, with IRM at 26.4% and FPR at 0.8650 ([2026 ELCC/RRS, p.13](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf)). A newcomer should treat a class rating as a forecast with error bars, since gas CT alone went 61%, 67%, 59% across three auctions.

### The demand curve and the collar

The [[Variable Resource Requirement Curve|Variable Resource Requirement curve]] is a downward sloping demand curve built around the target. For 2028/29 onward it runs through three points ([Manual 18 §3.4, p.38](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)):

$$
P_1 = \frac{\max(1.15\,\text{CONE} - 0.75\,\text{EAS},\; 0.2\,\text{CONE})}{r}
\quad\text{at}\quad Q_1 = 0.99\,\text{RR}
$$

$$
P_2 = 0.5\,P_1 \quad\text{at}\quad Q_2 = 1.015\,\text{RR}
\qquad
P_3 = 0 \quad\text{at}\quad Q_3 = 1.06\,\text{RR}
$$

CONE and EAS are in $/MW-day ICAP, `r` is the reference resource's ELCC class rating, prices come out in $/MW-day UCAP, and RR is net of FRR. For the 2026/27 through 2029/30 [[Base Residual Auction|BRAs]], Manual 18 overlays a cap and a floor fixed in ICAP terms ([§3.4, p.38](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)):

$$
P_{\text{cap}} = \frac{\$256.75}{r}
\qquad
P_{\text{floor}} = \frac{\$138.25}{r}
$$

Running the 2028/29 inputs through the formula reproduces PJM's posted curve, and it shows how the collar truncates it.

| Point | Price ($/MW-day UCAP) | Quantity (MW UCAP) | Workbook |
|---|---|---|---|
| Normal point 1 | 1.15 × 776.14 − 0.75 × 450.448 = 554.73 | 0.99 × 145,149.1 = 143,697.6 | Cut off by the cap |
| Cap meets curve, (a) | 325.00 | 146,703.1 | 146,703.0 |
| Normal point 2, (b) | 277.36 | 147,326.3 | 147,326.3 |
| Floor meets curve, (c) | 175.00 | 149,736.9 | 149,736.8 |
| Normal point 3, (d) | 0, held at the 175.00 floor | 153,858.0 | 153,858.0 |

The workbook's $277.36 confirms that point 2 is half of point 1's UCAP price, which is the sensible reading of an awkwardly drafted manual sentence. The collar runs out with the 2029/30 BRA. No extension exists for 2030/31.

### Offers, locations and clearing

RPM is an annual, locational, nominally three-year-forward market with a [[Capacity Must-Offer Requirement|must-offer requirement]] for existing generation. [[Federal Energy Regulatory Commission|FERC]] extended must-offer to intermittent, storage and hybrid resources, though not demand resources, on 2025-02-20 ([IMM 2025 SOM §5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec5.pdf)). The market has failed the [[Three Pivotal Supplier Test|three pivotal supplier test]] in almost all auctions since 2007 ([same, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec5.pdf)), so existing generation was held in 2028/29 to the lesser of its [[Market Seller Offer Cap]] or its offer ([BRA report, p.6](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)).

Clearing is single-price, and summer and winter seasonal offers must be matched to clear. If supply never reaches the curve, PJM draws a vertical line from the end of supply up to the curve and prices there ([Troutman via JD Supra](https://www.jdsupra.com/legalnews/ferc-accepts-pjm-capacity-market-price-1132646/)).

Location enters through Locational Deliverability Areas. An [[Locational Deliverability Area|LDA]] gets its own requirement and curve if its [[Capacity Emergency Transfer Limit]] is under 1.15 times its [[Capacity Emergency Transfer Objective]], if it had a price adder in any of the prior three BRAs, or if it is [[MAAC Locational Deliverability Area|MAAC]], [[EMAAC Locational Deliverability Area|EMAAC]] or [[SWMAAC Locational Deliverability Area|SWMAAC]] ([BRA report, p.4](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). CETO is what an area needs to import in an emergency and CETL is what it can import. Capacity Transfer Rights credit [[Load-Serving Entity|LSEs]] in constrained areas, and with no constrained LDAs in 2028/29 they had no value. Fixed Resource Requirement entities self-supply outside the auction, committing 10,863.8 MW UCAP for 2028/29. Each [[Delivery Year|delivery year]] gets a BRA plus three Incremental Auctions ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)), though some have been cancelled under the compressed schedule ([PJM auction schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx)).

### Worked example: reading the 2028/29 result

The monitor publishes the full chain, so each line can be checked ([IMM Part A, Table 2, p.5](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)).

| Step | Formula | Value |
|---|---|---|
| A. Forecast peak | Published | 165,953.5 MW |
| B. FRR peak | Published | 11,556.0 MW |
| J. RPM peak | A − B | 154,397.5 MW |
| E. Pool-wide factor | Published | 78.34% |
| F. FPR | 1.20 × E | 0.9401 |
| Q. RPM requirement | J × F | 145,149.1 MW UCAP |
| G. Cleared UCAP | Published | 138,317.8 MW |
| H. Cleared ICAP | G / E | 176,560.9 MW |
| L. RPM reserve margin | (H − J) / J | 14.4% |
| M. ICAP gap to IRM | (H − J) − 0.20 × J | −8,716.1 MW |
| S. UCAP gap | G − Q | −6,831.3 MW |
| Revenue | G × $325 × 365 | $16,407,949,025 |

The revenue line matches the monitor's total to the dollar ([IMM Part A, p.3](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)). PJM's 14.7% figure adds FRR on both sides, so 14.4% and 14.7% are different measures of the same auction.

Now put line G on the curve. Supply ended 5,380 MW to the left of point 1 and 8,385 MW to the left of the cap point. The sloped part of the curve was never in play, so a normal auction would have priced at the curve's ceiling. It would have: PJM's no-collar simulation gives $554.72 ([BRA report, p.20](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)), the monitor puts the maximum at $554.73 ([IMM Part A, p.2](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)), and PJM told FERC the BRA would have cleared at that cap ([196 FERC ¶ 61,245, pp.21-22](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)). [[Commonwealth Edison|ComEd]]'s simulated $776.69 is the same formula on ComEd's inputs: 1.15 × $860.07 − 0.75 × $283.19 = $776.69 ([workbook](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-planning-period-parameters-for-base-residual-auction.xlsx)).

So the 71% higher simulated price cleared only 76.8 MW more. That is a weak test of supply response. PJM held offers fixed and says it does not know how they would have changed ([BRA report, p.20](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)), and existing units were offer-capped in both runs. The simulation tells you what the administrative ceiling is. It does not tell you what scarcity is worth.

### Worked example: what a generator earns and what load pays

A cleared seller receives a daily credit equal to MW cleared times the resource clearing price ([Manual 18 §9.3.1, p.206](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)). A 1,000 MW ICAP combined cycle in 2028/29 sells 1,000 × 0.78 = 780 MW UCAP and earns 780 × $325 × 365 = $92.5 million, or $92.5/kW-yr. At the 2029/30 cap it earns 1,000 × 0.75 × $337.83 × 365 = $92.5 million. The headline rises 3.9% and this unit's revenue barely moves, for two separate reasons. The cap is $256.75/MW-day ICAP in both years, which pins the reference dual-fuel CT at $93.7/kW-yr: 256.75 / 0.79 = 325.00 and 256.75 / 0.76 = 337.83. The combined cycle then matches only because its rating fell almost in proportion, 78% to 75% against 79% to 76%. Other classes do move. A gas-only CT falls from $79.5 to $72.8/kW-yr and tracking solar from $11.9 to $8.6, while onshore wind rises from $40.3 to $45.6. The same division by 0.78 and 0.77 reproduces the $329.17 and $333.44 caps of the prior two auctions. The floor works identically: 138.25 / 0.76 = 181.91.

The buyer's charge has three steps ([Manual 18 §§7.4-7.5, pp.169-170; §9.2.1, p.206](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)). The Electric Distribution Company allocates each customer a [[Peak Load Contribution]], the "capacity ticket," which sums to the LSE's Obligation Peak Load. Then:

$$
\text{DailyUCAPOblig} = \text{ObligPeakLoad} \times \text{FinalZonalRPMScalingFactor} \times \text{FPR}
$$

$$
\text{LocationalReliabilityCharge} = \text{DailyUCAPOblig} \times \text{FinalZonalCapacityPrice}
$$

Peak load is in MW, the scaling factor and FPR are dimensionless, and the price is in $/MW-day. Take 1,000 MW of peak load in 2028/29 with the scaling factor set to 1, a simplification since real factors differ by zone. The obligation is 940.1 MW UCAP and the annual charge is 940.1 × $325 × 365 = $111.5 million. Spread over energy, that is $12.73/MWh at a 100% [[Load Factor|load factor]] and $21.22/MWh at 60%. The charge lands on peak MW, so a flat [[Data Center|data center]] pays less per MWh than ordinary load. Each MW taken off a capacity ticket saves about $111,500 a year at this price. The published trace for all of this is the zonal scaling factors and final zonal prices posted with auction results.

### Delivery: Capacity Performance

A commitment is enforced during Performance Assessment Intervals in emergencies ([Manual 18 §8.4A, pp.181-184](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)). For a generator:

$$
B = \min\!\left(1,\ \frac{\sum \text{Actual Performance} + \text{Net Imports} + \text{DR Bonus}}{\sum \text{Committed UCAP}}\right)
$$

$$
\text{Expected}_i = \text{UCAP}_i \times B
\qquad
\text{Shortfall}_i = \text{Expected}_i - \text{Actual}_i
$$

$$
\text{Rate} = \frac{\text{Net CONE}^{\text{ICAP}}_{\text{RTO}} \times \text{Days}/30}{12}
\qquad
\text{Stop-Loss} = 1.5 \times \text{BRA Price} \times \text{Days} \times \text{UCAP}_{\max}
$$

`B` is the [[Balancing Ratio|balancing ratio]]. Performance terms are in MW, and exempt MW reduce a shortfall. The rate is in dollars per MW per five-minute interval, the 12 being real-time settlement intervals per hour. The charge is shortfall times rate. Money collected goes to resources that beat expectation, pro rata to their bonus MW. Demand resources are measured against their full commitment with no balancing adjustment.

For 2028/29 the RTO Net CONE is $257.297/MW-day ICAP ([workbook](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-planning-period-parameters-for-base-residual-auction.xlsx)), so the rate is 257.297 × 365 / 30 = $3,130.45/MWh, or $260.87 per MW-interval. The divisor means 30 hours of full non-performance forfeits a year of Net CONE. Our 780 MW UCAP combined cycle in an hour-long event with `B = 0.80` owes 624 MW. If it trips, it pays 624 × $3,130.45 = $1.95 million, or 2.1% of its $92.5 million capacity revenue. Its stop-loss is 1.5 × $325 × 365 × 780 = $138.8 million, about 71 such hours. If instead it delivers its full 1,000 MW when scheduled, it earns bonus on 376 MW. The two discounts stack: at `B = 0.80`, a unit with an 80% factor owes 64% of ICAP ([IMM 2025 SOM §5, p.12](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec5.pdf)).

From 2028/29, demand resources and [[Price Responsive Demand]] are also assessed in Non-[[Performance Assessment Interval|PAI]] Events, at 50% of the [[Capacity Performance|Non-Performance Charge Rate]] ([Manual 18 §8.4B, pp.184-185](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)). That matters because PJM has been calling DR outside declared performance events. On 2026-07-02 and 07-03 it deployed pre-emergency and emergency [[Demand Response|load management]] across the RTO, about 6,113 MW and 5,037 MW, with no PAI ([PJM, 2026-08-03, pp.5-7](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/disrs/2026/20260803/20260803-item-05---july-hot-weather-and-load-management-events---presentation.pdf)).

### The other regions

| Market | Product and timing | Quantity | Accreditation | Latest public price |
|---|---|---|---|---|
| [[Midcontinent Independent System Operator\|MISO]] | Annual auction with four seasonal products; bilateral contracts or self-supply are allowed under [[MISO Tariff Module E\|Module E]] ([MISO IMM 2025 SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)) | [[Reliability-Based Demand Curve]] since 2025/26. UCAP reserve margins for 2026/27: 7.9% summer, 11.6% fall, 18.9% winter, 23.4% spring ([LOLE study](https://cdn.misoenergy.org/PY%202026-2027%20LOLE%20Study%20Report728909.pdf)) | Direct Loss of Load from 2028/29 ([Utility Dive, 2026-06-04](https://www.utilitydive.com/news/oms-miso-survey-resource-outlook-generation/821973/)) | 2026/27 North and Central: $424.30/MW-day summer, $126.19 annual. South: $384.10 to $412.10 summer, $116.06 to $123.12 annual ([MISO IMM, p.105](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)) |
| NYISO | Monthly spot auctions at four locations within summer and winter capability periods, with a voluntary strip auction alongside, all on one annual requirement ([NYISO IMM 2025 SOM, pp.130, 133](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)) | State Reliability Council sets IRM, NYISO sets Locational Capacity Requirements; curves reference a 2-hour battery | [[Capacity Accreditation]] Factors, for example 65% and 79% for 2-hour and 4-hour storage in NYC, 2025/26 | 2025/26 average spot: $10.98/kW-month NYC, $4.28 [[New York Control Area\|NYCA]]. July 2026 spot: about $12.4 NYC, $4.14 rest of state ([Modo](https://modoenergy.com/research/en/nyiso-bess-july-2026-reference-price-)) |
| [[ISO New England\|ISO-NE]] | [[Prompt Capacity Auction\|Annual Capacity Auction]] four weeks before each June-to-May period, replacing auctions held about three years ahead ([194 FERC ¶ 61,249](https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf)) | Installed Capacity Requirement at one day in ten | [[Marginal Capacity Accreditation\|Marginal accreditation]] planned under [[ISO-NE Capacity Auction Reforms\|CAR-SA]] ([ISO-NE monitor](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)) | [[Forward Capacity Auction 18\|FCA 18]] for 2027/28: $3.58/kW-month, the last forward auction |
| California | Bilateral contracts and showings, with no auction. [[California Public Utilities Commission\|CPUC]]-jurisdictional LSEs were about 90% of 2023 peak ([Analysis Group](https://www.pjm.com/-/media/DotCom/committees-groups/task-forces/sacmstf/2025/20251029/20251029-item-02---analysis-group-education-on-caiso-resource-adequacy-construct---presentation.pdf)) | System (CEC forecast plus 18%), local and flexible, monthly ([AB 2369 analysis](https://autl.assembly.ca.gov/system/files/2026-04/ab-2369-rogers.pdf)) | [[Slice of Day]] since 2025: a portfolio must cover each hour of each month's worst day. A UCAP framework for gas and storage starts in 2028 (unverified: search summary of the [CPUC fact sheet](https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/resource-adequacy-homepage/oga-fact-sheet-on-track-1-final-decision-v2.pdf)) | No reliable public price found |
| [[Electric Reliability Council of Texas\|ERCOT]] | No capacity product. [[Scarcity Pricing\|Shortage pricing]] is the main [[Signal Energy\|signal]], with sloped ancillary curves since [[Real-Time Co-Optimization\|real-time co-optimization]] in December 2025 ([ERCOT IMM 2025 SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)) | Three-part standard tested at least every three years ([16 TAC §25.508](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-508)) | None | 2025 CT [[Generator Net Revenue\|net revenue]] about $59/kW-yr Houston to $177/kW-yr West |
| [[Southwest Power Pool\|SPP]] | Bilateral capacity, with a deficiency payment for entities that fall short: MW short × CONE × 125%, 150% or 200%, for the larger of the two seasons. CONE is \$139.85/kW-yr ([tariff Attachment AA §14, 2026-04-01](https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/17057.pdf); [§13, 2026-04-26](https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/17056.pdf); read 2026-12-28) | 16% summer and 36% winter margins from 2026 and 2026/27 ([APPA](https://www.publicpower.org/periodical/article/spp-board-approves-new-planning-reserve-margins)). In accredited capacity that is 7.06% for [summer 2026](https://www.spp.org/Documents/76932/2026%20SPP%20Summer%20Resource%20Adequacy%20Report.pdf) and 15.28% for [winter 2026/27](https://www.spp.org/Documents/78603/2026%20SPP%20Winter%20Resource%20Adequacy%20Report.pdf). [17% and 38% recommended from 2029](https://www.spp.org/documents/73589/prm%20recommendation%204-4-25.pdf). West footprint: no requirement until 2027-06-01 ([Utility Dive](https://www.utilitydive.com/news/spp-resource-adequacy-western-balancing-area-baa-ferc/831482/)) | New performance-based accreditation ([NERC 2025 LTRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)) | First battery contracts $7.98 to $9.69/kW-month ([Modo](https://modoenergy.com/research/en/spp-battery-capacity-contract-price-bess-bilateral-resource-adequacy-hyperscaler-nextera-google)) |

MISO's annual price is day-weighted: (92 × 424.30 + 91 × 33.92 + 90 × 35.97 + 92 × 7.61) / 365 = $126.19. The sloped curve did real work in this auction, because a vertical curve would have cleared summer at about $1/MW-day ([MISO IMM, p.105](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)).

NYISO's monthly prices are, in its monitor's phrase, "more akin to installment payments towards meeting an annual (summer-driven) requirement" ([NYISO IMM, p.130](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)). They are not a seasonal value signal.

California's showing rules are front-loaded. Each October LSEs show 90% of system RA for May through September of the next year, 100% of local and 90% of flexible, then 100% month by month. Deliverability is a prerequisite, so energy-only resources do not count ([AB 2369 analysis](https://autl.assembly.ca.gov/system/files/2026-04/ab-2369-rogers.pdf)).

ERCOT's standard is the most explicit. It requires at most 0.1 events a year, where PJM counts days, expected duration under 12 hours and peak load shed below what can be safely rotated, the last two with a 1.00% exceedance tolerance ([16 TAC §25.508](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-508)). A quick calculation shows why energy prices alone struggle to reach it:

$$
\text{[[Value of Lost Load|VOLL]]}_{\text{implied}} = \frac{\text{CONE}}{\text{LOLH}}
$$

CONE is in $/MW-year and LOLH in hours a year. If a 1-in-10 event lasts four hours, an assumption of mine, LOLH is 0.4. At ERCOT's $140/kW-yr planning CONE ([ERCOT IMM 2025 SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)), the marginal plant would need $140,000 / 0.4 = $350,000/MWh in those hours. ERCOT's energy price stops at [[Value of Lost Load|VOLL]], $5,000/MWh, before [[Transmission Congestion|congestion]] ([Nodal Protocols §6.5.7.3(14)(d)](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx)), 70 times lower. This overstates the need, since plants earn margins outside shortages. The direction still matches the monitor's own line that the standard "through price signals alone would imply an operational VOLL that is extraordinarily high" ([same, p.128](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

### Mapping to the Turkish market

Turkey has a capacity payment, and it differs from PJM's on almost every axis. The Turkish column rests on the [[Frequency Regulation|regulation]] in force, [Resmî Gazete 31693, 2021-12-18](https://www.resmigazete.gov.tr/eskiler/2021/12/20211218-9.htm), which repealed the 2018 text (Art. 13). I read it through [Lexpera's consolidated version](https://www.lexpera.com.tr/mevzuat/yonetmelikler/elektrik-piyasasi-kapasite-mekanizmasi-yonetmeligi-1) in force since 2026-01-01, which carries amendments of 2023-12-31, 2024-07-25, 2025-01-03 and 2025-12-31. I saw the last of these only through that consolidation, and I did not check current parameters, the 2026 budget or the plant list. The Gazette prints the Article 8 formulas as images, so I describe them from their defined terms. The comparison is my own reading.

| Question | PJM RPM | Turkish [[Turkish Capacity Mechanism Regulation\|Kapasite Mekanizması]] |
|---|---|---|
| What fixes the amount? | A LOLE study sets a MW requirement | No MW target. [[TEİAŞ]] proposes an annual budget by end-December and the [[Energy Market Regulatory Authority of Turkey\|EPDK]] Board approves it in January (Art. 7) |
| How is the price set? | Single clearing price on a demand curve | Two halves per billing period since 2025, after a 25/75 split in 2024. One half is shared by source-type payment ratios and installed MW. The other runs through a plant-level formula built from source-type fixed and total cost components and PTF, with domestic priority (Art. 8) |
| Where is the energy offset? | Ex ante: forecast E&AS revenue inside Net CONE | Ex post, in the formula half only: it counts settlement periods where PTF is at or below variable cost, and periods where it sits between variable and total cost (Art. 8(4)) |
| Who qualifies? | All capacity, discounted by accreditation | Excludes wind, hydro and solar, YEKDEM plants, nuclear, BOT plants and plants over 50% public, with EÜAŞ mobile units excepted. Size floors are 50 MW domestic and 100 MW other. Non-domestic plants under 50% efficiency are out (Art. 6). The 2018 text's 10-year age limit and BOO exclusion are gone |
| What is the reliability discount? | ELCC class rating | No ELCC analog. Units on planned or forced outage count as zero MW (Art. 5(4)), and a source-type capacity [[Data Center Utilization\|utilization rate]] enters the formula (Art. 8). The 2018 text's 10% and 15% minimum utilization test is gone |
| Who pays? | LSEs, on peak load contribution | Through the transmission tariff (Art. 5(3)) |
| What if money is short? | Load pays the clearing price | In the formula half, domestic plants are paid first and the rest share what remains, and the budget cannot be exceeded (Arts. 7, 8) |
| What about non-performance? | Non-Performance Charges and bonus payments | All-or-nothing forfeiture with no bonus pool. A plant that fails, for any reason, to carry out 20% or more of its Balancing Power Market instructions in a billing period gets no capacity payment that month (Art. 5(5), as amended 2025-12-31) |

For someone fluent in PTF and SMF, the mental shift is this: those prices pay for MWh, and a capacity price pays for a MW-day of being counted on. EAK is the nearest Turkish intuition for UCAP, with one difference. A plant declares EAK for tomorrow, while PJM models UCAP years ahead for the hours that carry risk. Performance settlement rhymes with imbalance logic, since expected and actual are compared and the gap pays a rate, yet the rate is an administrative penalty that funds over-performers, unlike the PTF and SMF based imbalance prices. Art. 5(5) is the closest Turkish rule, though it tests dispatch instructions every month, while PJM tests only declared emergencies.

## Who Matters

Money moves in four steps. Retail customers pay their [[Load-Serving Entity|LSE]] through a default-service rate, a competitive contract or a regulated tariff. The LSE pays [[PJM Interconnection|PJM]] the [[Locational Reliability Charge]], calculated daily and billed weekly. PJM pays cleared sellers auction credits. During delivery, under-performers pay Non-Performance Charges that flow to over-performers ([Manual 18 §§8.4A, 9.2, 9.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)). [[Fixed Resource Requirement|FRR]] load sits outside this loop. Revenue from [[Reliability Must-Run]] units offered at $0 is credited to the associated load ([BRA report, p.7](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)).

The exposed party is unhedged load. Much of PJM's load is served by [[Default Service|default service]] providers, often barred or discouraged from long contracts, who buy through short auctions tied to the [[Base Residual Auction|BRA]] cycle. PJM says that was rational in surplus and left retail customers exposed in scarcity ([Powering Reliability](https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2026/20260506-powering-reliability-through-market-design.pdf)). For 2026/27 PJM itself projected bill increases of 1.5% to 5% depending on the state ([Utility Dive, 2025-07-23](https://www.utilitydive.com/news/pjm-interconnection-capacity-auction-prices/753798/)).

The argument is over which load pays. Wires utilities and governors want lower prices, generators want scarcity prices to persist, hyperscalers want to connect fast without being singled out, the monitor wants data centers queued, and [[Federal Energy Regulatory Commission|FERC]] wants costs on the cause while finding that the remedy keeps landing in state jurisdiction.

| Player | What it wants | Evidence |
|---|---|---|
| [[PJM Board of Managers\|PJM Board]] and staff | MW it can count on, and it will override members to get them | The Board chose a target based on the auction shortfall over a [[Data Center Coalition]] and distributor subscription plan that won 75% sector-weighted support. PJM's own plan won 30% ([196 FERC ¶ 61,245, p.5](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)). [[David Mills]] is President and CEO ([letter, 2026-08-28](https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260828-md-office-of-peoples-counsel-letter-re-base-residual-auction-for-20292030.pdf)) |
| [[Monitoring Analytics]], PJM's [[Independent Market Monitor\|market monitor]] | Competitive outcomes and a queue for [[Large Load\|large loads]] | Calls structural market power "endemic" and [[Capacity Performance]] "a failed experiment" ([2025 SOM §5, pp.1-2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec5.pdf)). Wants a maximum price of 1.5 × [[Net Cost of New Entry\|Net CONE]], or $488.54 ([IMM Part A](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)) |
| Governors and the White House | Lower visible prices, new supply, costs on data centers | The January 2026 [[Statement of Principles Regarding PJM\|Statement of Principles]] from the [[National Energy Dominance Council]] and all 13 governors urged 15-year price certainty through a backstop ([Statement](https://www.energy.gov/documents/statement-principles-regarding-pjm); [196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)) |
| FERC | [[Cost Causation\|Cost causation]] in wholesale rates, retail left to states | [[Laura Swett\|Chairman Swett]]: "a deeply flawed, eleventh-hour procurement mechanism." [[David Rosner\|Commissioner Rosner]]: "Market discipline – not ad hoc backstops – must again become the primary safeguard" ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)) |
| States | Retail tariffs and curtailment priority | FERC says states have "a crucial role to play" in designating who is curtailed ([Utility Dive, 2026-10-12](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/)). Regulators are pressing for more say in PJM ([RTO Insider summary, 2026-10-29](https://www.rtoinsider.com/150129-regulators-amplify-call-greater-state-involvement-pjm-policy/)) |
| Wires-only utilities | Lower capacity charges | [[Exelon]] says the collar extension will save customers "tens of billions of dollars" ([Exelon](https://www.exeloncorp.com/newsroom/exelon-commends-ferc-for-order-extending-pjm-price-collar,-continuing-cost-saving-measure-for-customers)) |
| Independent power producers | Scarcity prices that last | [[Jefferies]] read FERC's [[Interim Resource Adequacy Service\|IRAS]] rejection as positive for [[Constellation Energy\|Constellation]], NRG, [[Talen Energy\|Talen]] and [[Vistra]] because it may mean higher capacity prices for longer ([Utility Dive](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/)) |
| Hyperscalers | [[Speed to Power\|Speed to power]], without being singled out | [[Amazon]] protested the backstop's cost allocation as inconsistent with cost causation ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)) |
| Consumer advocates | A smaller, tested demand number | Maryland's [[Consumer Advocate\|People's Counsel]] asked PJM to prevent excessive 2029/30 prices, citing Exelon's cut in high-probability projects from 18 GW to 11 GW ([letter, 2026-08-28](https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260828-md-office-of-peoples-counsel-letter-re-base-residual-auction-for-20292030.pdf)) |
| [[US Department of Energy\|DOE]] | Plants kept running, and no [[Cost Shifting\|cost shift]] to existing customers | Issued repeated [[Federal Power Act Section 202(c)\|202(c)]] orders for PJM, including backup generation at large loads as a last resort ([PJM legal report, 2026-10-28](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05c---pjm-regulatory-report.pdf)). Filed a rare statement of position urging PJM to fix backstop cost allocation ([Utility Dive](https://www.utilitydive.com/news/doe-pjm-ferc-ratepayer-protection-large-load-costs/832479/)) |
| [[Demand Response\|Demand response]] providers | Capacity revenue with light obligations | 7,017.4 MW [[Unforced Capacity\|UCAP]] cleared for 2028/29, down about 300 MW, with zero [[Price Responsive Demand]] and zero [[DER Aggregation\|DER aggregation]] offers ([BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)) |
| [[Midcontinent Independent System Operator\|MISO]]'s regulated utilities | Cost recovery through rates | State-regulated revenue partly replaces price signals, while competitive suppliers rely on them ([MISO IMM 2025 SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)) |
| New York State | Clean entry on a policy timetable | The monitor says state policy led to 3.7 GW of retirements, and that NYISO retained 1.2 GW of retirement notices in the past year for reliability ([NYISO IMM, p.11](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)) |
| Texas regulators | Adequacy without a [[Capacity Market\|capacity market]] | Shelved the [[Performance Credit Mechanism\|PCM]] and subsidize new dispatchable plants through the [[Texas Energy Fund]] ([POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/)) |

## Where the Money Is

[[PJM Interconnection|PJM]]'s auction went from $2.2 billion for 2024/25 to $16.4 billion for each of the last two ([BRA report, p.8](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). Capacity was 15.8% of PJM's $82.67/MWh total wholesale cost in 2025, after rising $9.48/MWh or 262.3% from 2024 ([IMM 2025 SOM Vol. 1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf)). It was 17.1% of $114.50/MWh in H1 2026 ([IMM Q2 2026 §1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). The monitor's 2025 figure is $13.09/MWh, and the H1 2026 share works out to about $19.6/MWh on my multiplication.

Existing plants collect nearly all of it. In a single-price auction the 524.7 MW of new and uprated generation in 2028/29 earned the same price as everything else, and [[Demand Response|demand response]] took about $832 million (7,017.4 MW × $325 × 365, my arithmetic). Accreditation then splits the pot. At the 2029/30 cap, nuclear is worth $118/kW-yr and [[Single-Axis Tracking|tracking solar]] $9. Moving a CT to [[Dual-Fuel Capability|dual fuel]] is worth about $21/kW-yr, and moving from 4-hour to 10-hour storage about $23/kW-yr.

The collar is the largest single transfer in the market. The monitor counts $13.3 billion taken from 2028/29 revenues, 44.8% of the no-collar total, and $26.4 billion over three auctions ([IMM Part A, p.3](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)). The less discussed half is the floor. It pays generators if [[Computational Load|data center load]] fails to appear, while a shortfall holds them at the cap if it does appear. Existing fleets are hedged both ways.

Cap and entry cost sit almost on top of each other. The [[Installed Capacity Rating|ICAP]] cap annualizes to $93.7/kW-yr, against an administrative [[Net Cost of New Entry|Net CONE]] of $93.9/kW-yr for 2028/29 and $95.6/kW-yr for 2029/30 ([workbooks](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx)). If that estimate were right, the cap would be enough to draw new CTs. The auction drew 524.7 MW. So one of three things holds: investors do not believe the [[Energy and Ancillary Services Offset|E&AS offset]] of about $130/kW-yr, true entry cost is above administrative [[Cost of New Entry|CONE]], or one-year prices do not finance plants. PJM argues the last two ([Powering Reliability](https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2026/20260506-powering-reliability-through-market-design.pdf)). The first is my addition.

The backstop is a [[Contract for Differences|contract for difference]]. Cleared resources receive normal [[Reliability Pricing Model|RPM]] credits and then settle the difference against their [[Reliability Backstop Procurement|RBP]] price ([196 FERC ¶ 61,245, pp.8, 14](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)). At the $555 ceiling, 6,831 MW carries about $1.38 billion a year gross, or $20.8 billion over 15 years. Against a $337.83 RPM price, the top-up that allocated load pays is about $541 million a year, and it shrinks if RPM clears higher. Those are my numbers at the ceiling, and pay-as-bid awards should come in lower.

Performance money is smaller in PJM than the rhetoric suggests, and New England has just moved toward it. [[ISO New England|ISO-NE]]'s rate was $9,337/MWh until [[Federal Energy Regulatory Commission|FERC]] accepted a cut to $3,500/MWh effective 2026-09-01, close to PJM's $3,130 ([196 FERC ¶ 61,172](https://www.iso-ne.com/static-assets/documents/100038/er26-3047-000.pdf)). FERC also ordered the [[Balancing Ratio|balancing ratio]] capped at 1.0 in January, with compliance proposed for October ([ISO-NE filing, 2026-07-21](https://www.iso-ne.com/static-assets/documents/100037/el25-106-000_compliance_filing.pdf)). Under the old rates, suppliers there incurred more than $230 million in charges over three years, mostly from available units the [[Day-Ahead Market|day-ahead market]] had not committed, and payments to over-performers reached $12,000/MWh ([ISO-NE monitor, pp.9, 14](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)).

For cross-market comparison, here is a common-unit table on my conversions at 365 days and 12 months. Accreditation bases differ, so read it for orders of magnitude.

| Market | Latest price | About $/MW-day |
|---|---|---|
| PJM 2028/29 | $325/MW-day [[Unforced Capacity\|UCAP]] | 325 |
| NYISO NYC 2025/26 | $10.98/kW-month | 361 |
| NYISO rest of state 2025/26 | $4.28/kW-month | 141 |
| NYISO NYC spot, May 2026 | $32.6/kW-month | 1,072 |
| NYISO NYC spot, July 2026 | $12.4/kW-month | 408 |
| [[Midcontinent Independent System Operator\|MISO]] 2026/27 | $126.19 annual, $424.30 summer | 126 |
| ISO-NE [[Forward Capacity Auction 18\|FCA 18]], 2027/28 | $3.58/kW-month | 118 |
| [[Southwest Power Pool\|SPP]] battery contracts, 2026 | $7.98 to $9.69/kW-month | 262 to 319 |
| [[Electric Reliability Council of Texas\|ERCOT]] planning CONE (a cost, not a price) | $140/kW-yr | 384 |

Texas pays for adequacy in other ways. A 2025 CT earned about $59/kW-yr in Houston and $177/kW-yr in the West, [[Peaker Net Margin|peaker net margin]] was about $79/kW, and the [[Operating Reserve Demand Curve|operating reserve demand curve]] added $0.02/MWh to the annual price ([ERCOT IMM 2025 SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). The [[Texas Energy Fund]] had committed $3.65 billion to eight projects totaling 4,994 MW as of 2026-06-24 ([POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/)).

## State of Play

All figures are as of 2026-11-01 unless dated otherwise.

### PJM auctions

| [[Delivery Year\|Delivery year]] | [[Regional Transmission Organization\|RTO]] price ($/MW-day [[Unforced Capacity\|UCAP]]) | Cleared UCAP (MW) | [[Planning Reserve Margin\|IRM]] | [[Reliability Pricing Model\|RPM]] reserve margin | Total reserve margin | MW × price |
|---|---|---|---|---|---|---|
| 2024/25 | $28.92 | 147,478.9 | 14.7% | 21.7% | 20.4% | $2.2B |
| 2025/26 | $269.92 | 135,684.0 | 17.8% | 18.6% | 18.5% | $14.7B |
| 2026/27 | $329.17 (cap) | 134,205.3 | 19.1% | 18.9% | 18.9% | $16.1B |
| 2027/28 | $333.44 (cap) | 134,478.1 | 20.0% | 14.4% | 14.9% | $16.4B |
| 2028/29 | $325.00 (cap) | 138,317.8 | 20.0% | 14.4% | 14.7% | $16.4B |

Source: [BRA report, p.8](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf), except two IRM cells. That table prints 17.7% for 2024/25 and 18.6% for 2026/27. The [2024/25 report, p.2](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2024-2025/2024-2025-base-residual-auction-report.pdf) states a 14.7% target. The [[2026-2027 Base Residual Auction|2026/27 BRA]] ran on 19.1%, and 18.6% is the later Third Incremental value ([2026/27 report, p.7](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2026-2027/2026-2027-bra-report.pdf); [2026 ELCC/RRS, p.11](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf)). The 2028/29 window ran June 30 to July 7, 2026 ([IMM Part A, p.2](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)). Offered supply rose 3,447 MW to 139,594.6 MW UCAP, and [[PJM Interconnection|PJM]] attributes the rise in cleared MW primarily to higher accredited factors and fewer unoffered MW. In fuel terms, offers including [[Fixed Resource Requirement|FRR]] rose 5,550 MW for gas, largely through accreditation and fuel changes, and fell 3,541 MW for coal. Solar added 635 MW and batteries and hybrids 273 MW. All [[Locational Deliverability Area|LDAs]] cleared at $325 ([BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). PJM's no-collar simulations give $388.57 for 2026/27, $529.80 for 2027/28 with DOM at $542.83, and $554.72 for 2028/29 with [[Commonwealth Edison|ComEd]] at $776.69, or $29.7 billion ([same, p.20](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)).

### The December auction

The [[2029-2030 Base Residual Auction|2029/30 BRA]] runs December 9 to 15, 2026 ([IMM Part A](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)), with results December 22 ([PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx)). Parameters are in the table above. [[Federal Energy Regulatory Commission|FERC]]'s rejection of [[Interim Resource Adequacy Service|IRAS]] removed the route, flagged in the workbook's footnote, for pulling [[Large Load|new large load]] off the curve before this auction. As posted, the auction runs on a forecast carrying 22,300 MW of Load Adjustments. PJM told Maryland's [[Consumer Advocate|People's Counsel]] on 2026-09-01 that it would make no further forecast adjustment, partly because it would take substantial load reduction to clear below the cap ([PJM letter](https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260901-pjm-president-ceo-response-to-md-office-of-peoples-counsel-letter-regarding-base-residual-auction-2029-2030.pdf)). That letter leaned on IRAS, which FERC rejected five weeks later.

Locational stress has grown behind the uniform price. DOM's [[Capacity Emergency Transfer Limit|CETL]]/[[Capacity Emergency Transfer Objective|CETO]] is 0.71 and ComEd's 0.72, meaning neither can import what it needs under emergency conditions. ComEd's CETL fell 68% to 500 MW against a 696 MW CETO, and [[PJM Western Hub|PJM WEST]] is newly modeled. [[SWMAAC Locational Deliverability Area|SWMAAC]]'s CETL rose 37% on the new Peach Bottom to Graceton 500 kV line ([parameters report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf); [workbook](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx)).

My bracket for the shortfall is roughly 8 to 12 GW, a bracket and not a forecast. The high case holds 2028/29 cleared [[Installed Capacity Rating|ICAP]] of 176,560.9 MW flat. At the 76.68% factor that is 135,387 MW UCAP against a 147,780 MW target, or 12.4 GW short. The low case adds the 6,133 MW ICAP portfolio growth PJM models for 2029/30 ([2026 ELCC/RRS, p.11](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf)), which gives 7.7 GW short. A third route lands in the same place. PJM's table shows a 2,693 MW deficit for 2029/30, but it showed only 1,416 MW for 2028/29 against an actual 6,831 MW, and PJM footnotes that its table ignores the [[Capacity Interconnection Right|CIR]] limit on offers ([same, p.13](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf)). Adding that gap gives 8.1 GW. At the cap, revenue would be about $16.7 billion to $17.3 billion. The monitor expects a [[Data Center|data center]] cost impact in this auction "of approximately the same level as the last four [[Base Residual Auction|BRAs]]" ([IMM Part A, p.6](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)).

A third short auction has a tariff consequence that gets little attention. PJM's [[Open Access Transmission Tariff|OATT]] requires a filing for a [[Reliability Backstop Auction]] if three consecutive BRAs clear more than one percentage point below the IRM, or if base load commitments fall below forecast [[Minimum Stable Generation|minimum load]] for three consecutive years ([BRA report, p.6, n.1](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf); [PJM base load check, 2026-10-28](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-reliability-backstop-baseload-generation-check.pdf)). The 2027/28 and 2028/29 auctions both tripped those tests. FERC has preliminarily found that this machinery may be [[Just and Reasonable Standard|unjust and unreasonable]], and noted that it has never been used ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)). I read it as likely to be overtaken by the [[Reliability Backstop Procurement|RBP]]. I have seen nothing that says so.

### Backstop and curtailment

| Item | Status | Source |
|---|---|---|
| Reliability Backstop Procurement | [[Rate Suspension\|Accepted and suspended]] to 2027-02-28 subject to refund. [[Paper Hearing\|Paper hearing]] on cost allocation, Transmission Owner exit and [[Load-Serving Entity\|LSE]] collateral, plus [[Federal Power Act Section 206\|section 206]] docket EL26-108. FERC found the $555/MW-day MW-weighted maximum and pay-as-bid selection just and reasonable | [196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf) |
| Amended RBP, announced 2026-10-29, filed 2026-11-09 (ER27-454) | Not yet ruled on. Window March 1 to 28, final target and supply April 28, results May 10. Announced target "approximately 6,800 MW." Corrected 2026-12-28: the target is the lesser of the 2028/29 shortfall and reported Large Load growth, then reduced for qualifying bilateral contracts ([PJM answer, 2026-12-22, p.4](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf)). Up to 15 years. Costs follow Large [[Load Growth\|Load growth]] from the actual 2026 summer peak to the 2028/29 forecast. Municipal and cooperative opt-out removed | [PJM Inside Lines](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/) |
| RBP terms | New resources only, online by 2032-06-01. Shortfall charge of 20% of the RBP price for up to three years, then rescission. Resources offer as price-takers in RPM. UCAP offers are limited to 120% of the top recent [[ELCC Class Rating\|class rating]] | [PJM](https://insidelines.pjm.com/ferc-accepts-pjm-reliability-backstop-proposal/); [196 FERC ¶ 61,245, pp.12-13, 32](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf) |
| Interim Resource Adequacy Service | Rejected 2026-10-09, along with [[Bring Your Own New Capacity]] rules, the new-capacity designation requirement and exclusion of New Large Load from the curve. Large Load definition and Registry accepted, effective 2026-10-12, with compliance due 2026-11-08 | [197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf); [PJM legal report](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05c---pjm-regulatory-report.pdf) |
| Large-load show cause | FERC issued orders to all six RTOs on 2026-06-18. PJM's docket [[Large Load Show-Cause Orders\|EL26-67]] is in [[Abeyance\|abeyance]] through 2026-11-16 | [McGuireWoods](https://www.mcguirewoods.com/client-resources/alerts/2026/6/ferc-issues-section-206-show-cause-orders-directing-all-six-rtos-isos-to-justify-or-reform-large-load-integration-rules/); [196 FERC ¶ 61,214](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf) |
| [[PJM Capacity Price Collar\|Price collar]] | Extended to the 2028/29 and 2029/30 BRAs on 2026-04-28 (195 FERC ¶ 61,076, [[PJM Capacity Price Collar Extension\|ER26-1556]]). Nothing for 2030/31 | [PJM](https://insidelines.pjm.com/ferc-approves-capacity-auction-price-collar-to-next-two-capacity-auctions/); [Manual 18 §3.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf) |
| Default offer inputs | PJM filed updated [[Cost of New Entry\|Gross CONE]] and [[Avoidable Cost Rate]] defaults for the offer cap and [[Minimum Offer Price Rule\|MOPR]] on 2026-09-30, requesting 2026-11-30 (ER26-3898) | [PJM legal report](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05c---pjm-regulatory-report.pdf) |
| [[Expedited Interconnection Track]] | Accepted 2026-06-09 (195 FERC ¶ 61,197): up to 10 requests a year, minimum 250 MW UCAP. PJM reported its first three accepted projects on 2026-10-08 | [PJM](https://insidelines.pjm.com/ferc-oks-temporary-process-to-fast-track-large-capacity-projects/); [PJM](https://insidelines.pjm.com/pjm-accepts-first-expedited-interconnection-track-projects/) |
| Market reform | PJM's 2026-05-06 paper sets three paths. A: most load covered by long forward commitments. B: differential reliability, with unbacked large loads curtailed first. C: a phased shift of revenue recovery toward E&AS with long forward energy contracts | [Powering Reliability](https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2026/20260506-powering-reliability-through-market-design.pdf) |

### PJM operations

PJM's preliminary [[Unrestricted Peak Load|unrestricted peak]] was 168,158 MW on 2026-07-02, which it labels an all-time peak, against a metered instantaneous peak of 162,713 MW ([PJM, 2026-07-09, p.3](https://www.pjm.com/-/media/DotCom/committees-groups/committees/oc/2026/20260709/20260709-item-04---hot-weather-update---presentation.pdf)). Unrestricted load adds [[Demand Response|demand response]] back. The monitor's measure excluding exports was 158,005 MW that day, the highest in its table back to 2009, 1.04% above the 156,373 MW forecast and 6.1% above 2024 ([IMM Part A](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)). The monitor also says RPM and FRR commitments failed to cover load plus reserves for a second year, so uncommitted capacity was needed ([IMM, 2026-09-09, pp.5, 8](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260909/20260909-item-06---july-4th-heat-wave-review---imm.pdf)). PJM added a Capacity Advisory procedure on 2026-06-24, citing deficits outside extreme periods, and first used it for October 12 and 13 ([PJM](https://insidelines.pjm.com/pjm-adds-emergency-procedures-to-maintain-reliability/)). It deployed targeted DR August 31 to September 4 and September 15 to 18 ([PJM](https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/)), and issued [[Pre-Emergency Load Management Reduction|Pre-Emergency Load Management]] on October 13 and 14 for afternoon and post-sunset [[Net Load|net peak]] ([PJM](https://insidelines.pjm.com/operations-update-extends-maximum-generation-alert-calls-on-demand-response/)). [[US Department of Energy|DOE]] orders 202-26-45 (September 17 to 18) and 202-26-50 (October 13 to 16) authorized backup generation at large loads as a last resort before or during [[Energy Emergency Alert|EEA 3]] ([PJM legal report](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05c---pjm-regulatory-report.pdf)). Shoulder-month calls suggest outage scheduling is now a capacity problem as well as a peak problem. That is my read, and PJM has not stated it in those terms.

### Other regions

**[[Midcontinent Independent System Operator|MISO]].** The 2026/27 auction posted 2026-04-28. Summer procured 142,374 MW with a 3.2% surplus on the monitor's count, and MISO reports 3.5 points above its 7.9% target ([Utility Dive](https://www.utilitydive.com/news/miso-capacity-auction-nerc/818797/)). Summer [[Planning Reserve Margin Requirement|PRMR]] rose 2.7 GW while the summer price fell about $240 ([MISO IMM, p.105](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). Accredited solar cleared at 12.2 GW, up 59% ([Utility Dive](https://www.utilitydive.com/news/miso-capacity-auction-nerc/818797/)). The 2025/26 auction cleared $666.50 in summer, averaged nearly $215 and had a 1.7% summer surplus ([MISO IMM, p.20](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). MISO later adjusted its settlements after a modeling error, and FERC upheld about $280 million of backdated pricing changes ([RTO Insider summary, 2026-08-12](https://www.rtoinsider.com/139001-ferc-rules-miso-correct-280m-capacity-auction-error/)). The June 2026 [[Organization of MISO States|OMS]]-MISO survey flips two years of projected deficits to growing surpluses, 11.5 GW in summer 2028 rising to 39 GW three years later on November load forecasts, with "significantly less" on April forecasts ([Utility Dive, 2026-06-04](https://www.utilitydive.com/news/oms-miso-survey-resource-outlook-generation/821973/)). MISO's 87 GW of signed but unbuilt resources is the soft spot in that number.

**NYISO.** 2025/26 average spot was $4.28/kW-month in [[New York Control Area|NYCA]], up 38%, and $10.98 in NYC, down 2%, with margins of 5.8% and 5.7% ([NYISO IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)). The Q1 2026 spot was $6.25 in NYC and $3.37 elsewhere ([Q1 report](https://www.potomaceconomics.com/wp-content/uploads/2026/07/NYISO-Quarterly-Report_2026Q1_revised_7-20-2026.pdf)). Summer 2026 then set NYC records of about $32.6 in May and $32.5 in June, before a fall to about $12.4 in July, when Champlain Hudson, in [[Commercial Operation Date|commercial operation]] since May 13, could first offer capacity ([Modo, 2026-06-25](https://modoenergy.com/research/en/nyiso-capacity-prices-record-summer-2026); [Modo, 2026-08-11](https://modoenergy.com/research/en/nyiso-bess-july-2026-reference-price-)). These are secondary figures, not NYISO's own reports. For 2026/27 the IRM is 24.5% against a 25.6% base case. The NYC requirement is 86.4% with Champlain Hudson in or 82.6% with it out, up from 78.5%, with Long Island at 110.3% ([NYSRC, 2026-01-15](https://www.nysrc.org/wp-content/uploads/2026/01/Historic-IRMS-and-LCRs-01-15-2026.pdf)). Summer 2026 baseline margin was 417 MW, falling to −1,679 MW at 95°F and −3,370 MW at 98°F, with up to 3,166 MW of emergency procedures ([T&D World](https://www.tdworld.com/reliability-and-resiliency/news/55374030/nyiso-warns-of-declining-summer-reliability-margins-amid-rising-demand)).

**[[ISO New England|ISO-NE]].** FERC accepted the prompt market on 2026-03-30, effective the next day ([194 FERC ¶ 61,249](https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf)). [[Forward Capacity Auction 18|FCA 18]] at $3.58/kW-month was the last forward auction, after $2.61 and $2.59 for 2024/25 and 2025/26 ([ISO-NE monitor](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)). The seasonal and accreditation half, [[ISO-NE Capacity Auction Reforms|CAR-SA]], targets the period starting 2028-06-01 and is expected at FERC in Q4 2026 ([ISO-NE](https://www.iso-ne.com/committees/key-projects/capacity-auction-reforms-key-project)). ISO-NE was still changing the proposal on 2026-10-29, including a longer three-year transition ([RTO Insider summary](https://www.rtoinsider.com/150033-iso-ne-updates-car-sa-proposal/)). Separately, FERC accepted a [[Pay-for-Performance]] rate cut from $9,337 to $3,500/MWh effective 2026-09-01 ([196 FERC ¶ 61,172](https://www.iso-ne.com/static-assets/documents/100038/er26-3047-000.pdf)).

**California.** The system reserve margin is 18% for 2026, up from 17% for 2025 ([AB 2369 analysis, pp.3-4](https://autl.assembly.ca.gov/system/files/2026-04/ab-2369-rogers.pdf)). That analysis's "approximately 17%" for [[Slice of Day]] is the 2025 figure. Decision [[CPUC Decision D.26-07-008|D.26-07-008]] set local requirements of 23,618 MW for 2027, 24,545 MW for 2028 and 25,480 MW for 2029, adopted a UCAP framework for gas and storage from 2028, and moved reserve margin questions for 2028 and 2029 to Track 2 (unverified: search summary of the [CPUC fact sheet](https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/resource-adequacy-homepage/oga-fact-sheet-on-track-1-final-decision-v2.pdf), since [[California Public Utilities Commission|CPUC]] sites could not be reached). [[California Assembly Bill 2369|AB 2369]] changed shape during the session. The enrolled bill made energy-only resources eligible for long-term planning and procurement requirements, and the Governor vetoed it on 2026-09-27 as premature, pending [[California Independent System Operator|CAISO]] study results expected in November 2026 ([CalMatters](https://digitaldemocracy.calmatters.org/bills/ca_202520260ab2369)).

**[[Electric Reliability Council of Texas|ERCOT]].** The [[Performance Credit Mechanism]] is shelved. [[Public Utility Commission|PUC]] [[Thomas Gleeson|Chair Gleeson]] wrote "I don't believe that the PCM, as currently designed, will provide the reliability benefits needed in the ERCOT market," while allowing that reconsideration "may be appropriate in the future." With the $1 billion statutory cap, ERCOT and the monitor estimated 780 MW of added generation against 10,000 MW needed ([Texas Tribune via KSAT](https://www.ksat.com/news/texas/2024/12/19/texas-regulators-shelve-an-electricity-market-reform-proposal-they-say-does-too-little-to-shore-up-grid/)). The first formal [[Reliability Standard Assessment]] tests 2026 and 2029, on a schedule of ERCOT results in August, monitor review in September and PUC decisions October to December ([ERCOT IMM 2025 SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). In August officials said the pause on data center interconnections could affect that assessment and the [[Long-Term Load Forecast|long-term load forecast]]. ERCOT is aiming for a December 10 filing on its large-load audit ([Utility Dive, 2026-08-21](https://www.utilitydive.com/news/ercot-texas-puc-data-center-audit/828472/)). I could not find the assessment's result.

**[[Southwest Power Pool|SPP]] and the West.** The West [[Balancing Authority|balancing area]] issued three energy emergency alerts between April and August. Of 9.2 GW nameplate, only 4.7 GW was made available against an expected 6.5 GW, and a stop-gap penalty proposal drew opposition from SPP's own monitor ([Utility Dive, 2026-09-28](https://www.utilitydive.com/news/spp-resource-adequacy-western-balancing-area-baa-ferc/831482/)). [[Western Resource Adequacy Program|WRAP]] approved a new penalty structure as its first binding season approaches ([RTO Insider summary, 2026-10-08](https://www.rtoinsider.com/147700-wrap-approves-penalty-structure-subregion/)).

**Federal and [[North American Electric Reliability Corporation|NERC]].** In [[Michigan v. Department of Energy|People of the State of Michigan v. DOE]], the [[US Court of Appeals for the D.C. Circuit|D.C. Circuit]] held that a [[Section 202(c) Emergency|202(c) emergency]] means a risk calling for immediate DOE action, and that states "bear the responsibility to plan for and avert reliability risks on an ongoing basis" ([Utility Dive, 2026-09-11](https://www.utilitydive.com/news/appeals-court-vacates-doe-emergency-order-michigan-power-plant/830189/)). The court vacated only the first order, 202-25-3, and challenges to the extensions were held in abeyance ([ArentFox Schiff](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid)). The plant kept running under a sixth order to 2026-11-14 ([mgrid](https://mgrid.org/2026/09/11/mgb642646d3120/)), and I found no rehearing petition. NERC's 2025 long-term assessment puts 13 of 23 areas at adequacy risk and summer peak growth at 224 GW over ten years, 69% above the prior year's figure. PJM and ERCOT are rated Elevated through 2028 and High from 2029, and MISO High from 2028 ([NERC 2025 LTRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)). NERC later said 25 GW of [[Expedited Resource Addition Study|ERAS]] capacity, if it arrives, would put MISO at normal risk for 2028 to 2030 ([Utility Dive, 2026-04-29](https://www.utilitydive.com/news/miso-capacity-auction-nerc/818797/)). Its 2026 summer assessment found all areas adequate at normal peak, and said some areas cut forecasts because large loads are arriving slower than expected ([NERC 2026 SRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf)).

### How the market got here

| Date | Event |
|---|---|
| 2024-07-30 | [[2025-2026 Base Residual Auction\|2025/26 BRA]] clears $269.92, up from $28.92 |
| 2024-12-19 | Texas shelves the Performance Credit Mechanism |
| 2024-12-30 | [[Josh Shapiro\|Gov. Shapiro]]'s complaint on PJM's maximum price (EL25-46) |
| 2025-02-20 | PJM files the collar (ER25-1357), cutting the cap from about $500 to about $325 and adding a $175 floor |
| 2025-07-22 | 2026/27 BRA clears at the $329.17 cap |
| 2025-12-17 | [[2027-2028 Base Residual Auction\|2027/28 BRA]] clears at the $333.44 cap, 6,516.6 MW short |
| 2026-01-16 | [[PJM Board of Managers\|PJM Board]] decision and the White House and governors' [[Statement of Principles Regarding PJM\|Statement of Principles]] |
| 2026-03-30 | FERC accepts ISO-NE's prompt market |
| 2026-04-28 | FERC extends the collar; MISO posts 2026/27 results |
| 2026-06-18 | FERC issues show-cause orders to all six RTOs |
| 2026-07-02 | PJM's preliminary unrestricted peak reaches 168,158 MW, with RTO-wide load management and no [[Performance Assessment Interval\|PAI]] |
| 2026-07-14 | 2028/29 results |
| 2026-07-31 | PJM files the backstop |
| 2026-08-31 | FERC accepts ISO-NE's performance rate cut to $3,500/MWh |
| 2026-09-11 | D.C. Circuit vacates the first [[J.H. Campbell Emergency Orders\|Campbell order]] |
| 2026-09-27 | California's AB 2369 vetoed |
| 2026-09-29 | FERC accepts and suspends the backstop |
| 2026-10-09 | FERC rejects IRAS |
| 2026-10-29 | PJM announces the amended backstop (filed 2026-11-09, ER27-454) |
| 2026-10-30 | Monitor's Part A and PJM's 2026 [[Reserve Requirement Study\|ELCC/RRS]] published |

Dated sources for each row appear in the sections above and in the [IMM Part A](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf) history.

### What I could not confirm

This guide was fact-checked on 2026-11-01 against primary documents where they could be reached. Only the SPP row and the RBP target were corrected later, on 2026-12-28. Still open after that check: the result of ERCOT's assessment, NYISO's own 2026/27 price reports, any reliable California RA price or 2027 benchmark, the California reserve margin for 2028 and 2029, whether [[New England Power Pool|NEPOOL]] has voted CAR-SA, FERC's action on the October 29 filing, whether FERC granted the briefing abeyance PJM sought on October 12, whether DOE seeks further review of the [[J.H. Campbell Section 202(c) Ruling|Campbell ruling]], and whether FERC has acted on ISO-NE's [[Balancing Ratio|balancing ratio]] cap. CPUC sites could not be reached, so items marked unverified rest on search summaries. I did not read FERC's collar order itself. I also could not quantify how much PJM load is hedged, which is the input needed to convert $16.4 billion into actual cost, and I found no reliable company-level capacity revenue.

Sources also conflict. The 2027/28 shortfall is 6,623 MW in the original report and FERC's order, and 6,516.6 MW after PJM's correction of 2026-01-05. PJM's 2028/29 report uses 134,584.6 MW and 134,478.1 MW for the same 2027/28 cleared RPM volume. PJM's parameters report gives the forecast rise as both 5,963 and 5,693 MW, and the true difference is 5,962 MW. Utility Dive's OMS piece prints surpluses as "4.6 MW to 12.7 MW" where GW is presumably meant. On who was first short, the monitor says 2026/27 cleared 208.7 MW below requirement, PJM's 2026/27 report says 139 MW UCAP above requirement yet 309 MW ICAP below the 19.1% target, and PJM now counts the last two auctions. PJM's peak has five measures for 2026-07-02: 168,158 MW unrestricted, 162,713 MW instantaneous, 162,555 MWh hourly [[Automatic Generation Control|AGC]] load, 162,221 MWh settled metered load and 158,005 MW excluding exports. The research notes' $35,000 to $40,000/MWh ERCOT [[Value of Lost Load|VOLL]] range did not appear in the report's extracted text, so I left it out.

## Live Debates

### Is the scarcity a market signal or a data center artifact?

[[PJM Interconnection|PJM]]'s case is that the market is "doing what it was designed to do," clearing high in scarcity as it cleared low in surplus ([Powering Reliability, p.6](https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2026/20260506-powering-reliability-through-market-design.pdf)). It describes a "transition gap": surging demand, 54 GW deactivated from 2011 to 2023, development schedules stretching from 24 to 44 months, and a bottleneck that moved from the queue to construction ([Shortfall Report, pp.4, 13](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2027-2028/2027-2028-bra-reserve-target-shortfall-report.pdf)).

The monitor's case is that "it is misleading to assert that the [[Capacity Market|capacity market]] results are simply just a reflection of supply and demand." [[Computational Load|Data center load]] added $6.27 billion, or 61.8%, to 2028/29 revenue and $29.37 billion over four auctions, on 21,470 MW of forecast load, 16,436 MW of it growth ([IMM Part A, pp.4, 6-8](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)). The $6.27 billion is itself shaped by the collar. On the no-collar curve the effect is $22.38 billion, or 304.6%, and the floor alone shrinks the measured effect by $2.79 billion.

I think both are right about different questions. The monitor is right on causation, and the [[Load Adjustment]] arithmetic supports it. PJM is right that a [[Scarcity Pricing|shortage price]] is the correct response to a shortage. Whether that load is "organic" does not change the physical need once it connects, so the question that matters is who pays.

### The price collar

For: [[Federal Energy Regulatory Commission|FERC]] found the circumstances "support the continued application of a time-limited [[PJM Capacity Price Collar|price collar]]," and all 13 governors, the Dominance Council and [[US Department of Energy|DOE]] backed it in principle ([PJM](https://insidelines.pjm.com/ferc-approves-capacity-auction-price-collar-to-next-two-capacity-auctions/)). It saved $13.3 billion in 2028/29, and the auction-time supply cost was 76.8 MW on PJM's simulation.

Against: PJM's own Shortfall Report says the collar rested on "previous, outdated [[Cost of New Entry|CONE]] values" and arguably shut out valid offers based on current costs ([Shortfall Report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2027-2028/2027-2028-bra-reserve-target-shortfall-report.pdf)). The [[Base Residual Auction|BRA]] report says a cap below the curve "can reduce the amount of investment" ([p.6](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). The monitor attacks the floor: "No economic or logical rationale was presented for the minimum price" ([IMM Part A, p.8](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)).

PJM names the bind a "[[Credibility Trap|credibility trap]]": high prices needed for investment trigger the intervention that destroys their credibility ([Powering Reliability, p.7](https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2026/20260506-powering-reliability-through-market-design.pdf)). That is the strongest idea in this debate. Every extension makes the next high price less believable, whatever the extension saves today. I found no peer-reviewed estimate of the collar's welfare cost.

### Backstop: necessary bridge or new regulated generation?

For: [[David Rosner|Rosner]] wrote that "the downside risk of inaction far outweighs the risk of an imperfect solution," and FERC preliminarily found the existing backstop inadequate ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)).

Against: the same concurrence says market discipline must return as the primary safeguard. PJM concedes reforms now "will primarily serve to secure reliability for the future" ([Shortfall Report, p.15](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2027-2028/2027-2028-bra-reserve-target-shortfall-report.pdf)), and resources may arrive as late as June 2032. Members preferred a voluntary subscription model by 75% to PJM's 30%. [[Constellation Energy|Constellation]] argued that existing resources adding new CIRs should qualify, and FERC disagreed ([196 FERC ¶ 61,245, p.18](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)).

I worry most about timing and selection. With bids due by March 28 and [[Commercial Operation Date|commercial operation]] allowed through 2032, turbine-slot holders have leverage, and a $555 average ceiling on pay-as-bid offers may work as a focal point. It may also lock load into a 15-year commitment after the [[Long-Term Load Forecast|load forecast]] falls. Load could swap a short, visible price spike for a long, less visible contract. The contract-for-difference form softens that, since allocated load gets money back if [[Reliability Pricing Model|RPM]] clears above the strike.

### Who gets curtailed, and who decides?

PJM's [[Interim Resource Adequacy Service|IRAS]] would have had New [[Large Load|Large Loads]] without capacity reduce before [[Pre-Emergency Load Management Reduction|Pre-Emergency Load Management]] ([Board letter, 2026-07-27](https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260727-board-decisional-letter-on-cifp-reliability-backstop-procurement-and-connect-and-manage.pdf)). FERC found that provisions "appear to dictate which retail customers taking retail service will be curtailed" and that compensation "appears to establish a retail rate" ([Utility Dive](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/)). Rosner agreed that non-critical data centers should go before homes and hospitals, but warned that pulling IRAS load off the curve could produce "a capacity market signaling that PJM has more than enough capacity while the region sheds thousands of megawatts" ([same](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/)). The monitor wants a queue, so new large loads wait until generation can support them ([IMM Q2 2026 §1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). The Board declined a dedicated [[Load Interconnection Queue|load queue]] in January ([Board letter, 2026-01-16](https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260116-pjm-board-letter-re-results-of-the-cifp-process-large-load-additions.pdf)).

FERC's two orders define a boundary. It will back [[Cost Causation|cost causation]] in wholesale allocation, and it treats anything naming retail customers as state business. Path B of PJM's paper therefore needs state tariffs before it can operate, which makes state action the [[Transmission Congestion|binding constraint]]. [[Jefferies]] names Ohio and Pennsylvania as the states to watch.

### Forward or prompt?

[[ISO New England|ISO-NE]] went prompt, and its monitor supports the change ([ISO-NE monitor](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)). [[Midcontinent Independent System Operator|MISO]]'s monitor adds that auctions before each season would let participants optimize ([MISO IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). PJM's Board says a one-year commitment three years ahead "has not produced a sufficient level of bilateral contracting or price certainty" ([Board letter, 2026-01-16](https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260116-pjm-board-letter-re-results-of-the-cifp-process-large-load-additions.pdf)). New combined cycles need four or more years and over $2,200/kW ([Powering Reliability, p.5](https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2026/20260506-powering-reliability-through-market-design.pdf)).

These positions fit together more easily than they look. A one-year commitment three years out is too far ahead to know supply and demand, and too short to finance a plant. I expect convergence on prompt residual auctions plus long hedges.

### Marginal accreditation, or something else?

MISO's monitor calls [[Marginal Capacity Accreditation|marginal accreditation]] essential, and says existing solar's 68% non-winter rating is roughly double what [[Direct Loss of Load Accreditation|DLOL]] will give ([MISO IMM, p.105](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). PJM's monitor wants [[Effective Load Carrying Capability|ELCC]] replaced with each unit's actual hourly availability, and says ratings rest on a few nonrepresentative hours from "[[2014 Polar Vortex|PV1]]," which I read as the 2014 Polar Vortex, and [[Winter Storm Elliott|Elliott]] ([2025 SOM §5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec5.pdf)). The two monitors are arguing about different failures, and neither position contradicts the arithmetic of the ELCC formula. New York's monitor adds a warning from the other direction: non-firm factors will cut payments for gas units without firm winter fuel by 42% in NYC and may cause inefficient retirements ([NYISO IMM, p.16](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)). For academic framing, see [Aagaard and Kleit 2023](https://doi.org/10.1016/j.jup.2023.101654).

### Is the load forecast real?

Too high: PJM's 2026 forecast cut 2028 summer by 4,414 MW from 2025 ([2026 Load Report](https://www.pjm.com/-/media/DotCom/library/reports-notices/load-forecast/2026-load-report.pdf)). [[North American Electric Reliability Corporation|NERC]] reports areas revising down on the pace of large loads, and [[Electric Reliability Council of Texas|ERCOT]]'s total internal demand fell 1.9 GW ([NERC 2026 SRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf)). [[Exelon]] cut high-probability projects by nearly 40%, and Maryland's advocate warns PJM may buy against a number the 2027 forecast undoes two months later ([letter](https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260828-md-office-of-peoples-counsel-letter-re-base-residual-auction-for-20292030.pdf)).

Real: the 2026 peak ran 1.04% above forecast and 6.1% above 2024 on the monitor's measure ([IMM Part A](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)). That is weaker evidence than it looks, since July 2 tied for fifth-hottest day since 2009 on the monitor's five-city measure and the forecast is a 50/50 number ([IMM, 2026-09-09, p.3](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260909/20260909-item-06---july-4th-heat-wave-review---imm.pdf)). [[FirstEnergy]]'s long-term [[Data Center|data center]] pipeline grew 4.8% to 26 GW in Q3, with 7.9 GW contracted through 2036 ([Utility Dive](https://www.utilitydive.com/news/firstenergy-data-center-pipeline-maidsville/873149/)).

Timing makes this debate sharper than usual. PJM will clear December on Load Adjustments that its own new vetting process may trim in February. The floor protects sellers if the forecast falls. Load's protection is thinner: PJM can release capacity in later Incremental Auctions when the requirement drops ([Manual 18 §3.5, p.40](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)).

### Can energy-only reach the standard?

Yes, for now: ERCOT's surplus grew, the monitor sees room for over 3 GW of new peak without more shortage than the 2016 to 2021 norm, and it says low-revenue years "are not a threat to [[Resource Adequacy|resource adequacy]]." It also says ancillary procurement sized 140% above a [[One-Day-in-Ten-Years Criterion|1-in-10]] need suppresses price signals ([ERCOT IMM 2025 SOM, pp.12, 59, 69, 119](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

No: the same monitor asks the [[Public Utility Commission|PUC]] to clarify whether the standard is "a binding requirement" or "an aspirational benchmark" ([p.128](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). NERC rates ERCOT High risk from 2029 ([NERC 2025 LTRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)). [[Frank Wolak|Wolak]] argues intermittent systems need a rethink of long-term adequacy ([Wolak 2022](https://doi.org/10.1086/717221)).

The [[Performance Credit Mechanism|PCM]] stalled on its $1 billion cap, which ERCOT called the parameter that "most significantly limits the effectiveness" ([Texas Tribune via KSAT](https://www.ksat.com/news/texas/2024/12/19/texas-regulators-shelve-an-electricity-market-reform-proposal-they-say-does-too-little-to-shore-up-grid/)). Texas has been answering with subsidized loans and [[Interconnection|interconnection]] rules, which is adequacy policy by another name.

### Do performance penalties work?

PJM's monitor says [[Performance Assessment Interval|PAI]] "can never approach the effectiveness of the energy market in providing price signals" ([2025 SOM §5, p.16](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec5.pdf)). ISO-NE's monitor says [[Pay-for-Performance]] "creates outsized risks from modest shortages" and wants rates to vary with shortage size ([ISO-NE monitor, p.9](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)). ISO-NE has since moved to a flat $3,500/MWh, which that monitor says only partly answers its recommendation ([same, p.15](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)). I found no monitor defending the current design with evidence, which says something. The defense is structural: without a performance test, a capacity payment buys a promise. [[Winter Storm Fern]] gave a warning about untested promises. On the monitor's metric, DR delivered 58.1% of expected MWh on 2026-01-25, with no penalties because no PAI was declared ([IMM Q2 2026 §6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf)).

### Can DOE orders stand in for adequacy?

DOE argues that plants are needed for medium-term supply risk, and says its orders "prevented blackouts" ([Utility Dive, 2026-09-11](https://www.utilitydive.com/news/appeals-court-vacates-doe-emergency-order-michigan-power-plant/830189/)). The [[US Court of Appeals for the D.C. Circuit|D.C. Circuit]] said DOE's reading would let it "pick its preferred power sources" and "threaten the stability of the energy market" ([same](https://www.utilitydive.com/news/appeals-court-vacates-doe-emergency-order-michigan-power-plant/830189/)). My read is that the short PJM orders tied to specific operating days sit on firmer ground than year-long retirement delays. If that holds, the federal safety valve is narrower than the market assumed.

## What Practitioners Watch

### Calendar

| Date | Event | Source |
|---|---|---|
| 2026-11-05 | [[Public Utility Commission of Texas\|PUCT]] open meeting listed, with assessment decisions expected October to December (unverified: search summary only for this date) | [ERCOT calendar](https://www.ercot.com/calendar/11052026-PUCT-Meeting) |
| 2026-11-08 | [[PJM Interconnection\|PJM]] compliance filing due on [[Large Load]] definition and Registry | [PJM legal report](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05c---pjm-regulatory-report.pdf) |
| 2026-11-09 | DR pre-registration closes for the [[2029-2030 Base Residual Auction\|2029/30 BRA]] | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) |
| About 2026-11-12 | Monitor's Q3 2026 State of the Market | [IMM Part A](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf) |
| About 2026-11-13 | Initial briefs in EL26-108 fall due (my count) unless [[Abeyance\|held in abeyance]]. PJM asked for that on October 12, and [[Federal Energy Regulatory Commission\|FERC]] signaled it would grant it on a timely refiling | [196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf); [PJM legal report](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05c---pjm-regulatory-report.pdf) |
| 2026-11-14 | [[US Department of Energy\|DOE]]'s sixth [[J.H. Campbell Emergency Orders\|Campbell order]] expires, a first test of whether DOE reissues after the ruling | [mgrid](https://mgrid.org/2026/09/11/mgb642646d3120/) |
| 2026-11-16 | Abeyance ends in PJM's show-cause docket, [[Large Load Show-Cause Orders\|EL26-67]] | [196 FERC ¶ 61,214](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf) |
| November 2026 | [[California Independent System Operator\|CAISO]]'s energy-only study results; [[ISO New England\|ISO-NE]] [[ISO-NE Capacity Auction Reforms\|CAR-SA]] votes (the vote month is headline level) | [CalMatters](https://digitaldemocracy.calmatters.org/bills/ca_202520260ab2369); [RTO Insider](https://www.rtoinsider.com/147722-iso-ne-car-stakeholder-proposals-nov-votes/) |
| Q4 2026 | CAR-SA filing expected | [ISO-NE](https://www.iso-ne.com/committees/key-projects/capacity-auction-reforms-key-project) |
| 2026-12-09 to 12-15 | 2029/30 BRA window; results December 22 | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) |
| 2026-12-10 | [[Electric Reliability Council of Texas\|ERCOT]]'s target filing on the large-load audit | [Utility Dive](https://www.utilitydive.com/news/ercot-texas-puc-data-center-audit/828472/) |
| 2027-01-11 | Preliminary [[Effective Load Carrying Capability\|ELCC]] class ratings for 2030/31 | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) |
| 2027-02-01 | 2030/31 planning parameters | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) |
| February 2027 | PJM usually finalizes its [[Long-Term Load Forecast\|load forecast]] | [Maryland OPC](https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260828-md-office-of-peoples-counsel-letter-re-base-residual-auction-for-20292030.pdf) |
| 2027-02-24 to 03-02 | 2027/28 [[Incremental Auction\|Third Incremental Auction]]; results March 9 | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) |
| 2027-02-28 | Suspended [[Reliability Backstop Procurement\|RBP]] tariff takes effect, subject to refund | [196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf) |
| 2027-03-01 to 03-28 | Proposed RBP window; final target April 28; results May 10 | [PJM](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/) |
| Late March to April 2027 | [[Midcontinent Independent System Operator\|MISO]] 2027/28 auction, by the usual calendar | [MISO](https://www.misoenergy.org/planning/resource-adequacy2/resource-adequacy/) |
| 2027-05-12 to 05-18 | [[2030-2031 Base Residual Auction\|2030/31 BRA]] window; results May 25 | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) |
| 2027-06-01 | 2027/28 [[Delivery Year\|delivery year]] starts, the first with a large cleared shortfall; [[SPP RTO West\|SPP West]] adequacy requirement starts | [197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf); [Utility Dive](https://www.utilitydive.com/news/spp-resource-adequacy-western-balancing-area-baa-ferc/831482/) |
| Spring 2028 | First ISO-NE [[Prompt Capacity Auction\|prompt auction]], four weeks before 2028-06-01. The month is my inference, and ISO-NE puts the next auction in 2028 | [194 FERC ¶ 61,249](https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf); [ISO-NE, April 2026, p.23](https://www.iso-ne.com/static-assets/documents/100034/a04a_mc_04_14-16_pfp_ppr_presentation.pdf) |
| 2028/29 planning year | MISO's [[Direct Loss of Load Accreditation\|DLOL]] accreditation starts | [Utility Dive](https://www.utilitydive.com/news/oms-miso-survey-resource-outlook-generation/821973/) |
| 2032-06-01 | Latest in-service date for RBP resources | [PJM](https://insidelines.pjm.com/ferc-accepts-pjm-reliability-backstop-proposal/) |

The sequencing in spring 2027 is awkward. Backstop results land on May 10, two days before the 2030/31 BRA window opens with no approved collar. On 2029/30 inputs the normal maximum is about $594/MW-day, which on 140 GW of cleared [[Unforced Capacity|UCAP]] is about $30 billion, compared with about $17 billion at the current cap (my arithmetic; 2030/31 parameters are unposted). A filing to extend the collar would need to come early in 2027. The monitor expects impacts to grow if the maximum and minimum prices are not extended ([IMM Part A, pp.6-7](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)). The Board's own language that a collar "may obscure the market's underlying clearing price" ([Board letter, 2026-01-16](https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260116-pjm-board-letter-re-results-of-the-cifp-process-large-load-additions.pdf)) makes a third extension a meaningful policy tell.

### What to read on December 22

Five things: the shortfall against the 8 to 12 GW bracket; whether any [[Locational Deliverability Area|LDA]] separates, given the cap applies to all; [[Commonwealth Edison|ComEd]] and DOM supply; what the 59% rating does to gas CT offers; and whether [[Demand Response|demand response]] falls again.

### Indicators in PJM

Start with the pre-auction documents: planning parameters, ELCC class ratings, the Existing Resource List and [[Minimum Offer Price Rule|MOPR]] defaults, all on the [RPM page](https://www.pjm.com/markets-and-operations/rpm). After the auction, read the monitor's Part A and later parts.

The [[Load Adjustment]] row in the workbook is the most useful single number in PJM. It went from 16,252 MW to 22,300 MW, with DOM at 8,213 MW, [[American Electric Power|AEP]] at 6,311 MW and ComEd at 3,128 MW for 2029/30. PJM began annual vetting of large load requests in September 2026 ([PJM](https://insidelines.pjm.com/pjm-kicks-off-annual-process-of-vetting-large-load-requests/)).

[[Capacity Emergency Transfer Limit|CETL]]/[[Capacity Emergency Transfer Objective|CETO]] ratios are the early warning for price separation, and they matter more than usual while a uniform price hides them. Bilateral matchmaking volume matters because each signed contract lowers the RBP target ([RBP Board decision](https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260727-cifp-reliability-backstop-procurement-pjm-board-decision.pdf)).

Read the [[Interconnection Queue|interconnection queue]] in accredited terms. At end-2025, 22,330 MW of capacity-basis TC2 requests were active, and at 2027/28 ratings solar requests derated to 8.0% and thermal projects to 71.9% ([IMM 2025 SOM Vol. 1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf)). Operationally, watch Capacity Advisories, Maximum Generation Alerts, [[Pre-Emergency Load Management Reduction|Pre-Emergency Load Management]] and [[Federal Power Act Section 202(c)|202(c)]] orders. On equipment, slowing turbine orders would be an early sign the load side is softer than forecast. [[GE Vernova]]'s gas turbines under contract rose 6 GW to 122 GW in Q3 2026, against double-digit quarterly gains earlier in the year ([Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/)).

### Indicators elsewhere

In ERCOT, watch the MORA, [[Carbon Removal|CDR]], Long-Term Load Forecast, [[Peaker Net Margin]], [[Physical Responsive Capability]] lows and the [[The Brattle Group|Brattle]] [[Cost of New Entry|CONE]] update, which could exceed $200/kW-yr. The monitor warns the MORA may overstate shortage likelihood ([ERCOT IMM 2025 SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

In MISO, watch the annual [[Loss of Load Expectation|LOLE]] study, the auction, solar accreditation and the [[Organization of MISO States|OMS]] survey each June. The monitor expects the solar distortion to exceed 3 GW next year ([MISO IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). External-[[Capacity Accreditation|resource accreditation]] is also being rewritten ([RTO Insider summary, 2026-10-25](https://www.rtoinsider.com/149306-miso-plans-external-resource-capacity-accreditation/)).

In NYISO, watch monthly spot prices, [[Planning Reserve Margin|IRM]] and [[Locational Capacity Requirement|LCR]] decisions, reliability assessments, retirement notices, Champlain Hudson status and Capacity Accreditation Factors. In ISO-NE, watch [[New England Power Pool|NEPOOL]] votes, CAR-SA, [[Pay-for-Performance]] events and [[New England Clean Energy Connect|NECEC]] imports. In California, watch the October year-ahead showings, the Track 2 decision on the reserve margin, and CAISO deficiency reviews. Nationally, watch [[North American Electric Reliability Corporation|NERC]]'s assessments, FERC's show-cause dockets and [[Annual Electric Generator Report|EIA-860]].

## Common Misconceptions

- **"$16.4 billion is what consumers pay."** It is cleared MW times price. [[PJM Interconnection|PJM]] says it "does not equate to a total cost to load" because hedged load is not exposed ([BRA report, p.7](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)).
- **"$325 is the market price, and $554.72 is what the market would have paid."** The first is a cap. The second is the normal curve's cap, and a different number from the market's unconstrained value. Any higher willingness to pay stayed invisible.
- **"PJM's price fell 2.5%, then rises to $337.83."** The cap is $256.75 per [[Installed Capacity Rating|ICAP]] MW-day throughout. The [[Unforced Capacity|UCAP]] number moves only because the [[Reference Resource|reference resource]]'s factor moved ([parameters report, p.7](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf)).
- **"Identical prices mean no constraints."** The collar and the systemwide shortfall hide locational stress. [[Commonwealth Edison|ComEd]] and DOM have [[Capacity Emergency Transfer Limit|CETL]]/[[Capacity Emergency Transfer Objective|CETO]] under 1 for 2029/30.
- **"A shortfall means blackouts."** PJM says it "does not necessarily mean that the PJM system will be unable to serve load reliably," only that it operates "with slimmer reserves and greater level of risk" ([BRA report, p.6](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)).
- **"14.7% is a healthy [[Planning Reserve Margin|reserve margin]]."** The target is 20% ICAP. [[North American Electric Reliability Corporation|NERC]]'s 29.7% anticipated margin for PJM in summer 2026 is a different measure for a different year ([NERC 2025 LTRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)).
- **"Reserve margins compare across regions."** PJM is 20.0% ICAP, [[New York Control Area|NYCA]] 24.5% ICAP, [[Midcontinent Independent System Operator|MISO]] 7.9% UCAP or 15.0% ICAP in summer, California 18%. The bases differ.
- **"The [[Reliability Requirement]] is the auction target."** The 156,013 MW includes [[Fixed Resource Requirement|FRR]]. The [[Reliability Pricing Model|RPM]] number is 145,149 MW ([IMM Part A, p.5](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)).
- **"Gas is firm."** PJM's 2029/30 ratings are 75% for a [[Combined-Cycle Gas Turbine|combined cycle]] and 59% for a CT, against 96% for nuclear.
- **"The risk is the summer peak."** NERC puts PJM's greatest shortfall risk in winter early mornings and evenings ([NERC 2025 LTRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)), and PJM's model puts 96.3% of 2029/30 [[Expected Unserved Energy|EUE]] in winter ([2026 ELCC/RRS, p.82](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf)). MISO reports risk moving to colder months and off-peak hours ([LOLE study](https://cdn.misoenergy.org/PY%202026-2027%20LOLE%20Study%20Report728909.pdf)), and winter was 14.8% of NYISO's reliability risk in the 2026/27 study ([NYISO IMM, p.16](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)). PJM's October stress came after sunset in a shoulder month.
- **"[[Effective Load Carrying Capability|ELCC]] ratings are stable enough to underwrite."** [[Onshore Wind Power|Onshore wind]] went 41%, 34%, 37% across three auctions.
- **"MISO capacity costs $424/MW-day."** That is one season. The annual average is $126.
- **"[[ISO New England|ISO-NE]] will hold [[Forward Capacity Auction|FCA]] 19."** It will not. [[Forward Capacity Auction 18|FCA 18]] was the last forward auction ([194 FERC ¶ 61,249](https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf)).
- **"Texas is adopting a [[Performance Credit Mechanism]]."** Regulators shelved it on 2024-12-19.
- **"[[Federal Energy Regulatory Commission|FERC]] approved the backstop."** It [[Rate Suspension|accepted and suspended]] it with three issues unresolved, and PJM then refiled.
- **"[[California Assembly Bill 2369|AB 2369]] is about to change California deliverability."** The April version would have. The enrolled bill was narrower, and it was vetoed.
- **"RPM buys three years ahead."** The last two [[Base Residual Auction|BRAs]] ran about 23 months ahead ([BRA report, p.8](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). PJM labels the [[2030-2031 Base Residual Auction|2030/31 BRA]] as a return to the normal schedule ([PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx)).
- **"PJM's July 2026 peak is one number."** PJM's 168,158 MW is a preliminary unrestricted figure with [[Demand Response|demand response]] added back, and PJM calls it an all-time peak ([PJM, 2026-07-09, p.3](https://www.pjm.com/-/media/DotCom/committees-groups/committees/oc/2026/20260709/20260709-item-04---hot-weather-update---presentation.pdf)). Metered load stayed below the 165,563 MW hourly record from 2006 ([Utility Dive](https://www.utilitydive.com/news/heat-wave-tests-power-grid-pjm-anticipates-new-record/824329/)), at 162,713 MW instantaneous. The monitor still calls 162,221 MWh the highest load PJM has served, with the caveats that this is settled metered load and that later zone integrations are not added back to earlier years ([IMM, 2026-09-09, p.5](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260909/20260909-item-06---july-4th-heat-wave-review---imm.pdf)). The 158,005 MW figure excludes exports.
- **"UCAP means what it always meant."** Volumes before and after 2025/26 are not like for like, because the factor changed from 1 − [[Equivalent Forced Outage Rate Demand|EFORd]] to ELCC-based accreditation.
- **"One day in ten years is a safety guarantee."** It limits frequency only. [[Electric Reliability Council of Texas|ERCOT]]'s three-part rule makes this visible, and a system can pass the frequency test and still carry large tail risk.

## Go Deeper

- [PJM 2028/29 BRA Report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf) with [IMM Part A](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf). Read them together. The first gives the result and the second gives the full arithmetic and the sharpest dissent.
- [PJM Manual 18](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf). The rules themselves: demand curve, obligations, performance, settlements.
- [PJM 2026 ELCC/RRS](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf). The model, the class ratings and the ten-year deficit table.
- [PJM, Powering Reliability Through Market Design](https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2026/20260506-powering-reliability-through-market-design.pdf). The [[Credibility Trap|credibility trap]] and the three paths.
- [196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf). The backstop order, including the vote record and the separate statements.
- [MISO IMM 2025 State of the Market](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf). The best evidence on a sloped curve and solar accreditation.
- [ERCOT IMM 2025 State of the Market](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). How an energy-only monitor thinks about the [[Mandatory Reliability Standard|reliability standard]].
- [Joskow 2008](https://doi.org/10.1016/j.jup.2007.10.003). The standard statement of why capacity payments exist and how to design them.
- [Wolak 2022](https://doi.org/10.1086/717221). The argument that high renewable systems need a different adequacy paradigm.

## Sources

Page numbers are PDF page indices. [[RTO Insider]] items are headline or summary level because the articles are paywalled. The academic papers are listed from the repo library annotations and their DOIs were confirmed on Crossref, but I did not reread them for this guide. Items marked search summary or unverified were not opened at the source.

Rules, orders and tariff documents

1. [[PJM Interconnection|PJM]], Manual 18: [[Reliability Pricing Model|PJM Capacity Market]], Rev. 63, effective 2026-09-24. https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf
2. [[Federal Energy Regulatory Commission|FERC]], [[Reliability Backstop Procurement|196 FERC ¶ 61,245]], order on the Reliability Backstop Procurement, ER26-3380 and EL26-108, 2026-09-29. https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf
3. FERC, [[Interim Resource Adequacy Service|197 FERC ¶ 61,019]], order on [[Large Load]] rules and IRAS, ER26-3515, 2026-10-09. https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf
4. FERC, 196 FERC ¶ 61,214, order in PJM's show-cause docket, [[Large Load Show-Cause Orders|EL26-67]], 2026-09-21. https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf
5. FERC, 194 FERC ¶ 61,249, order accepting [[ISO New England|ISO-NE]]'s prompt market, [[ISO-NE Capacity Auction Reforms|ER26-925]], 2026-03-30. https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf
6. Texas Administrative Code, 16 TAC §25.508, [[Mandatory Reliability Standard|Reliability Standard]] for the [[Electric Reliability Council of Texas|ERCOT]] Region. https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-508
7. [[Turkish Capacity Mechanism Regulation|Elektrik Piyasası Kapasite Mekanizması Yönetmeliği]], Resmî Gazete 31693, 2021-12-18, repealing the 2018 [[Frequency Regulation|regulation]] (RG 30307). https://www.resmigazete.gov.tr/eskiler/2021/12/20211218-9.htm

PJM auction and planning documents

8. PJM, 2028/2029 [[Base Residual Auction]] Report, 2026-07-14. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf
9. PJM, 2029/2030 RPM BRA Planning Period Parameters report, 2026-09-03. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf
10. PJM, 2029/2030 planning parameters workbook, version of 2026-10-26. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx
11. PJM, 2028/2029 planning parameters workbook, version of 2026-07-27. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-planning-period-parameters-for-base-residual-auction.xlsx
12. PJM, 2026 [[Effective Load Carrying Capability|ELCC]] and [[Reserve Requirement Study]], 2026-10-30. https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf
13. PJM, RPM auction schedule. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx
14. PJM, [[Capacity Market]] (RPM) page. https://www.pjm.com/markets-and-operations/rpm
15. PJM, 2027/2028 BRA Reserve Target Shortfall Report, 2026-02-09. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2027-2028/2027-2028-bra-reserve-target-shortfall-report.pdf
16. PJM, [[2028-2029 Base Residual Auction|2028/2029 BRA]] Shortfall Report and Base Load Generation Check, 2026-10-28. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-reliability-backstop-baseload-generation-check.pdf
17. PJM, Powering Reliability Through Market Design, 2026-05-06. https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2026/20260506-powering-reliability-through-market-design.pdf
18. PJM, 2026 Load Report. https://www.pjm.com/-/media/DotCom/library/reports-notices/load-forecast/2026-load-report.pdf
19. [[PJM Board of Managers|PJM Board]] letter on large load additions, 2026-01-16. https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260116-pjm-board-letter-re-results-of-the-cifp-process-large-load-additions.pdf
20. PJM Board decisional letter on the backstop and [[Connect and Manage|connect and manage]], 2026-07-27. https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260727-board-decisional-letter-on-cifp-reliability-backstop-procurement-and-connect-and-manage.pdf
21. PJM Board decision on the backstop procurement, 2026-07-27. https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260727-cifp-reliability-backstop-procurement-pjm-board-decision.pdf
22. PJM, Members Committee legal report, 2026-09-14 to 2026-10-16, posted for 2026-10-28. https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05c---pjm-regulatory-report.pdf
23. [[Maryland Office of People's Counsel]] letter to PJM, 2026-08-28. https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260828-md-office-of-peoples-counsel-letter-re-base-residual-auction-for-20292030.pdf

PJM Inside Lines

24. PJM Files Amended Reliability Backstop Proposal, 2026-10-29. https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/
25. FERC Accepts PJM Reliability Backstop Proposal. https://insidelines.pjm.com/ferc-accepts-pjm-reliability-backstop-proposal/
26. FERC Approves Capacity Auction [[PJM Capacity Price Collar|Price Collar]] to Next Two Capacity Auctions. https://insidelines.pjm.com/ferc-approves-capacity-auction-price-collar-to-next-two-capacity-auctions/
27. FERC OKs Temporary Process to Fast-Track Large Capacity Projects. https://insidelines.pjm.com/ferc-oks-temporary-process-to-fast-track-large-capacity-projects/
28. PJM Adds Emergency Procedures to Maintain Reliability. https://insidelines.pjm.com/pjm-adds-emergency-procedures-to-maintain-reliability/
29. PJM Reviews September Hot Weather Operations. https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/
30. Operations Update Extends [[Maximum Generation Emergency Alert|Maximum Generation Alert]], Calls on [[Demand Response]], 2026-10-14. https://insidelines.pjm.com/operations-update-extends-maximum-generation-alert-calls-on-demand-response/
31. PJM Kicks Off Annual Process of Vetting Large Load Requests. https://insidelines.pjm.com/pjm-kicks-off-annual-process-of-vetting-large-load-requests/
32. Summer Outlook 2026. https://insidelines.pjm.com/summer-outlook-2026-pjm-prepared-to-meet-growing-summer-demand-with-adequate-resources/

[[Independent Market Monitor|Market monitor]] reports

33. [[Monitoring Analytics]], Analysis of the 2028/2029 RPM BRA, Part A, 2026-10-30. https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf
34. Monitoring Analytics, 2025 State of the Market Report for PJM, Section 5. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec5.pdf
35. Monitoring Analytics, 2025 State of the Market Report for PJM, Volume 1. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf
36. Monitoring Analytics, Q2 2026 State of the Market, Section 1. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf
37. Monitoring Analytics, Q2 2026 State of the Market, Section 6. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf
38. [[Potomac Economics]], 2025 State of the Market Report for [[Midcontinent Independent System Operator|MISO]]. https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf
39. Potomac Economics, 2025 State of the Market Report for NYISO, 2026-05-19. https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf
40. Potomac Economics, NYISO Quarterly Report Q1 2026, revised 2026-07-20. https://www.potomaceconomics.com/wp-content/uploads/2026/07/NYISO-Quarterly-Report_2026Q1_revised_7-20-2026.pdf
41. Potomac Economics, 2025 Assessment of the ISO-NE Markets. https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf
42. Potomac Economics, 2025 State of the Market Report for ERCOT. https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf

Other regions and reliability bodies

43. ISO-NE, Capacity Auction Reforms Key Project. https://www.iso-ne.com/committees/key-projects/capacity-auction-reforms-key-project
44. MISO, Planning Year 2026-2027 [[Loss of Load Expectation|LOLE]] Study Report. https://cdn.misoenergy.org/PY%202026-2027%20LOLE%20Study%20Report728909.pdf
45. MISO, [[Resource Adequacy]] page. https://www.misoenergy.org/planning/resource-adequacy2/resource-adequacy/
46. [[New York State Reliability Council|NYSRC]], Historic [[New York Control Area|NYCA]] Capacity Parameters, 2026-01-15. https://www.nysrc.org/wp-content/uploads/2026/01/Historic-IRMS-and-LCRs-01-15-2026.pdf
47. [[Analysis Group]], Education on the [[California Independent System Operator|CAISO]] Resource Adequacy Construct, 2025-10-29. https://www.pjm.com/-/media/DotCom/committees-groups/task-forces/sacmstf/2025/20251029/20251029-item-02---analysis-group-education-on-caiso-resource-adequacy-construct---presentation.pdf
48. California Assembly committee analysis of [[California Assembly Bill 2369|AB 2369]], 2026-04-22. https://autl.assembly.ca.gov/system/files/2026-04/ab-2369-rogers.pdf
49. CalMatters Digital Democracy, AB 2369 status, history and veto message. https://digitaldemocracy.calmatters.org/bills/ca_202520260ab2369
50. [[California Public Utilities Commission|CPUC]] fact sheet on the Track 1 decision (search summary). https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/resource-adequacy-homepage/oga-fact-sheet-on-track-1-final-decision-v2.pdf
51. ERCOT calendar, [[Public Utility Commission of Texas|PUCT]] meeting 2026-11-05 (search summary). https://www.ercot.com/calendar/11052026-PUCT-Meeting
52. [[North American Electric Reliability Corporation|NERC]], 2025 Long-Term Reliability Assessment. https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf
53. NERC, 2026 Summer Reliability Assessment. https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf
54. [[National Energy Dominance Council]] and PJM governors, [[Statement of Principles Regarding PJM|Statement of Principles]]. https://www.energy.gov/documents/statement-principles-regarding-pjm

News, law firm and company sources

55. Utility Dive, FERC largely rejects PJM's large-load plan, 2026-10-12. https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/
56. Utility Dive, [[US Department of Energy|DOE]] presses PJM on ratepayer protections. https://www.utilitydive.com/news/doe-pjm-ferc-ratepayer-protection-large-load-costs/832479/
57. Utility Dive, Appeals court vacates [[Stay-Open Order|DOE emergency order]], 2026-09-11. https://www.utilitydive.com/news/appeals-court-vacates-doe-emergency-order-michigan-power-plant/830189/
58. Utility Dive, [[SPP RTO West|SPP West]] adequacy proposal, 2026-09-28. https://www.utilitydive.com/news/spp-resource-adequacy-western-balancing-area-baa-ferc/831482/
59. Utility Dive, ERCOT audit and [[Batch Zero]], 2026-08-21. https://www.utilitydive.com/news/ercot-texas-puc-data-center-audit/828472/
60. Utility Dive, [[Organization of MISO States|OMS]]-MISO survey, 2026-06-04. https://www.utilitydive.com/news/oms-miso-survey-resource-outlook-generation/821973/
61. Utility Dive, MISO capacity auction. https://www.utilitydive.com/news/miso-capacity-auction-nerc/818797/
62. Utility Dive, PJM capacity prices and bills, 2025-07-23. https://www.utilitydive.com/news/pjm-interconnection-capacity-auction-prices/753798/
63. Utility Dive, [[FirstEnergy]] [[Data Center|data center]] pipeline. https://www.utilitydive.com/news/firstenergy-data-center-pipeline-maidsville/873149/
64. Utility Dive, [[GE Vernova]] deal and turbine orders. https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/
65. RTO Insider, ISO-NE updates CAR-SA proposal, 2026-10-29. https://www.rtoinsider.com/150033-iso-ne-updates-car-sa-proposal/
66. RTO Insider, ISO-NE CAR proposals and November votes, 2026-10-08. https://www.rtoinsider.com/147722-iso-ne-car-stakeholder-proposals-nov-votes/
67. RTO Insider, Regulators call for greater state involvement in PJM, 2026-10-29. https://www.rtoinsider.com/150129-regulators-amplify-call-greater-state-involvement-pjm-policy/
68. RTO Insider, MISO external [[Capacity Accreditation|resource accreditation]], 2026-10-25. https://www.rtoinsider.com/149306-miso-plans-external-resource-capacity-accreditation/
69. RTO Insider, FERC on MISO's capacity auction correction, 2026-08-12. https://www.rtoinsider.com/139001-ferc-rules-miso-correct-280m-capacity-auction-error/
70. RTO Insider, [[Western Resource Adequacy Program|WRAP]] penalty structure, 2026-10-08. https://www.rtoinsider.com/147700-wrap-approves-penalty-structure-subregion/
71. [[Modo Energy]], [[Southwest Power Pool|SPP]] battery capacity contracts, 2026-04-08. https://modoenergy.com/research/en/spp-battery-capacity-contract-price-bess-bilateral-resource-adequacy-hyperscaler-nextera-google
72. POWER, Abbott orders audit of Texas data center queue. https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/
73. T&D World, NYISO summer margins. https://www.tdworld.com/reliability-and-resiliency/news/55374030/nyiso-warns-of-declining-summer-reliability-margins-amid-rising-demand
74. Texas Tribune via KSAT, Texas shelves market reform, 2024-12-19. https://www.ksat.com/news/texas/2024/12/19/texas-regulators-shelve-an-electricity-market-reform-proposal-they-say-does-too-little-to-shore-up-grid/
75. McGuireWoods, FERC show-cause orders, 2026-06. https://www.mcguirewoods.com/client-resources/alerts/2026/6/ferc-issues-section-206-show-cause-orders-directing-all-six-rtos-isos-to-justify-or-reform-large-load-integration-rules/
76. Troutman via JD Supra, FERC accepts PJM capacity market price collar. https://www.jdsupra.com/legalnews/ferc-accepts-pjm-capacity-market-price-1132646/
77. [[Exelon]], statement on the collar extension. https://www.exeloncorp.com/newsroom/exelon-commends-ferc-for-order-extending-pjm-price-collar,-continuing-cost-saving-measure-for-customers

Academic

78. [[Giuseppe Calabrese|Calabrese]] 1947, Generating Reserve Capacity Determined by the Probability Method. https://doi.org/10.1109/t-aiee.1947.5059596
79. [[Paul Joskow|Joskow]] 2008, Capacity payments in imperfect electricity markets: Need and design. https://doi.org/10.1016/j.jup.2007.10.003
80. [[Frank Wolak|Wolak]] 2022, Long-Term Resource Adequacy in Wholesale Electricity Markets with Significant Intermittent Renewables. https://doi.org/10.1086/717221
81. Aagaard and Kleit 2023, Marginal vs. average effective load carrying capability. https://doi.org/10.1016/j.jup.2023.101654

Added in the 2026-11-01 fact check

82. FERC, 196 FERC ¶ 61,172, order accepting ISO-NE's [[Pay-for-Performance|Capacity Performance Payment]] Rate cut, ER26-3047, 2026-08-31. https://www.iso-ne.com/static-assets/documents/100038/er26-3047-000.pdf
83. ISO-NE and [[New England Power Pool|NEPOOL]], [[Balancing Ratio|balancing ratio]] cap compliance filing, EL25-106, 2026-07-21. https://www.iso-ne.com/static-assets/documents/100037/el25-106-000_compliance_filing.pdf
84. ISO-NE, PFP proposed change to the Performance Payment Rate, April 2026. https://www.iso-ne.com/static-assets/documents/100034/a04a_mc_04_14-16_pfp_ppr_presentation.pdf
85. PJM, 2026/2027 Base Residual Auction Report, 2025-07-22. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2026-2027/2026-2027-bra-report.pdf
86. PJM, 2024/2025 Base Residual Auction Report. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2024-2025/2024-2025-base-residual-auction-report.pdf
87. PJM, hot weather update to the Operating Committee, 2026-07-09. https://www.pjm.com/-/media/DotCom/committees-groups/committees/oc/2026/20260709/20260709-item-04---hot-weather-update---presentation.pdf
88. PJM, July hot weather and load management events, 2026-08-03. https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/disrs/2026/20260803/20260803-item-05---july-hot-weather-and-load-management-events---presentation.pdf
89. Monitoring Analytics, July 4th heat wave review, Market Implementation Committee, 2026-09-09. https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260909/20260909-item-06---july-4th-heat-wave-review---imm.pdf
90. PJM President and CEO, reply to the Maryland Office of People's Counsel, 2026-09-01. https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260901-pjm-president-ceo-response-to-md-office-of-peoples-counsel-letter-regarding-base-residual-auction-2029-2030.pdf
91. PJM Inside Lines, PJM Accepts First [[Expedited Interconnection Track]] Projects, 2026-10-08. https://insidelines.pjm.com/pjm-accepts-first-expedited-interconnection-track-projects/
92. ArentFox Schiff, DC Circuit decision on DOE's emergency grid authority. https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid
93. mgrid, [[US Court of Appeals for the D.C. Circuit|D.C. Circuit]] vacates the DOE emergency order on Campbell, 2026-09-11. https://mgrid.org/2026/09/11/mgb642646d3120/
94. Modo Energy, New York City capacity prices hit a record, 2026-06-25. https://modoenergy.com/research/en/nyiso-capacity-prices-record-summer-2026
95. Modo Energy, NYISO in July 2026, 2026-08-11. https://modoenergy.com/research/en/nyiso-bess-july-2026-reference-price-
96. [[American Public Power Association|APPA]], SPP board approves new planning reserve margins, 2024-08-06. https://www.publicpower.org/periodical/article/spp-board-approves-new-planning-reserve-margins
97. SPP, [[Planning Reserve Margin|planning reserve margin]] recommendation, 2025-04-04. https://www.spp.org/documents/73589/prm%20recommendation%204-4-25.pdf
98. SPP tariff, Attachment AA §14, 2026-04-01 (ER26-1144), read 2026-12-28. https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/17057.pdf
99. Lexpera, consolidated text of the Turkish capacity mechanism regulation, version in force 2026-01-01. https://www.lexpera.com.tr/mevzuat/yonetmelikler/elektrik-piyasasi-kapasite-mekanizmasi-yonetmeligi-1
