---
type: guide
title: Demand and Load Growth Field Guide
aliases: []
pillars: [demand-load-growth]
tags: [pillar/demand-load-growth]
status: draft
created: 2026-11-01
updated: 2026-12-28
as_of: 2026-11-01
sources: []
---

## The Short Version

- US electricity demand is growing again after about 15 flat years. [[Net Energy for Load|Net energy for load]] rose 0.1% a year in 2005-19 and about 1.7% a year in 2020-25 ([EIA, Mar. 2026](https://www.eia.gov/todayinenergy/detail.php?id=67344)). [[Energy Information Administration|EIA]]'s October forecast has consumption at 4,195 BkWh in 2025, 4,288 in 2026 and 4,356 in 2027, which is 2.2% and then 1.6% growth on my arithmetic ([STEO Table 7a, Oct. 2026](https://www.eia.gov/outlooks/steo/tables/pdf/7atab.pdf)). The 2026 figure is flattered by what EIA calls the hottest summer on record nationally ([EIA, Oct. 15, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68305)), so 2027 is the cleaner read.
- Data centers are the largest new driver. They used 176 TWh in 2023, 4.4% of US electricity ([DOE, Dec. 2024](https://www.energy.gov/articles/doe-releases-new-report-evaluating-increase-electricity-demand-data-centers)). [[Lawrence Berkeley National Laboratory|LBNL]]'s June 2026 update projects 649 TWh and 11.8% of US electricity in 2030 in its reference case, and [[Electric Power Research Institute|EPRI]]'s February 2026 range is 380 to 790 TWh ([LBNL literature review, Sept. 2026, pp. 35, 37](https://eta-publications.lbl.gov/sites/default/files/2026-08/lbnl_lllreview_september_2026.pdf)).
- Most headline numbers measure different things. [[Electric Reliability Council of Texas|ERCOT]]'s 474.7 GW of requests in June 2026 is more than five times its 91.1 GW record ([POWER, Aug. 2026](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/); [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305)). ERCOT had classified 66.4 GW as Base Load by Sept. 14 ([RTO Insider, lead only](https://www.rtoinsider.com/143214-ercot-completes-batch-zero-condition-classification/)), and [[BloombergNEF|BNEF]] forecast 1.2 GW of additions from 2Q26 to 1Q27 ([POWER on BNEF, Aug. 2026](https://www.powermag.com/texas-audit-could-delay-49-8-gw-of-data-center-load-cost-projects-up-to-15-billion-bnef-warns/)). Ask any large-load number for its unit, date, contract status and publisher.
- Load reaches the grid on two tracks. The physical track runs through a utility, a transmission owner and a study. The financial track starts earlier: once a load enters a forecast it raises the capacity target and the transmission plan, so paper demand can move bills before a server is installed.
- [[PJM Interconnection|PJM]] shows how that works. It has no [[Load Interconnection Queue|load queue]] ([PJM, Sept. 2026](https://insidelines.pjm.com/pjm-kicks-off-annual-process-of-vetting-large-load-requests/)), so the forecast is the only filter. Its 2028/29 auction carried 21,470 MW of [[Computational Load|data center load]], cleared at the $325/MW-day cap and came up 6,831 MW short ([PJM BRA report, July 14, 2026](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). The monitor attributes $6.27 billion of that auction and $29.37 billion over four auctions to data center load, and writes: "There would have been no shortfall but for the forecast data center load" ([Monitoring Analytics, Oct. 30, 2026](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)).
- Two numbers moved in opposite directions this fall. [[American Electric Power|AEP]]'s contracted load rose 22% to 84 GW ([Utility Dive, Oct. 29, 2026](https://www.utilitydive.com/news/aep-transmission-data-center-earnings/873189/)). Meanwhile utilities' requests to PJM for 2028 demand fell about 20%, from 32.4 GW in September 2025 to 25.8 GW in September 2026 ([2026 requests](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2025/20250916/20250916-post-meeting---informational-only---large-load-adjustment-requests.xlsx); [2027 requests](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-post-meeting---informational-only-capacity-and-demand-requests.xlsx)), and PJM's independent reviewer puts [[Data Center|data center]] demand at 30 GW in 2030 against 56.5 GW requested ([CRA, for the Nov. 2, 2026 meeting](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20261102/20261102-item-03---charles-river-associates-review-of-data-center-forecast.pdf)). The second set is what reaches an auction.
- Whether a data center raises other people's bills depends on [[System Headroom|headroom]], market structure, forecast error and tariff design. [[Energy Systems Integration Group|ESIG]] and [[The Brattle Group|Brattle]] modeled one 500 MW load in a Southeast utility: with headroom it cut existing rates 0.88¢/kWh, without headroom it raised them 0.44¢, and with every forecast error at once it raised them 1.32¢ ([APPA on ESIG, Oct. 27, 2026](https://www.publicpower.org/node/31558)). The historical record points down ([Watten et al., June 2026](https://arxiv.org/pdf/2606.19777)). PJM since 2025 points up.
- The fight has moved from how much demand to who holds the risk if it fails to show up. LBNL and Brattle reviewed 55 large-load tariffs: the median minimum term rose from 5 years to 12, the median [[Minimum Billing Demand|minimum billing demand]] is 80% of contract, and only 6 carry a price premium ([LBNL and Brattle, Aug. 2026](https://eta-publications.lbl.gov/sites/default/files/2026-08/rate_designs_large_loads_2026.08.10.pdf)). Contract terms are moving, and prices mostly are not.
- [[Federal Energy Regulatory Commission|FERC]]'s reach stops at the retail meter. Its six [[Large Load Show-Cause Orders|show-cause orders]] of June 18, 2026 change no tariff yet ([Foley, June 2026](https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/)), and on Oct. 9 it rejected PJM's curtailment plan because provisions "appear to dictate which retail customers taking retail service will be curtailed" ([197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf)). PJM and [[ISO New England|ISO-NE]] responses are due Nov. 16 ([196 FERC ¶ 61,214](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf); [196 FERC ¶ 61,132](https://www.iso-ne.com/static-assets/documents/100038/el26-72-000_abeyance.pdf)).
- Texas froze its own process. [[Texas Senate Bill 6|SB 6]] set the rules, ERCOT built [[Batch Zero]], and [[Greg Abbott|Gov. Abbott]] ordered an audit on Aug. 3. In August ERCOT stopped approving energization for data centers and crypto sites ([Baker Botts, Aug. 2026](https://www.bakerbotts.com/thought-leadership/publications/2026/august/texas-large-load-interconnection-update---ercot-batch-zero-pause-and-verification-process)), with 17 loads of about 6.6 GW waiting at that point. The audit report is due Dec. 10, and ERCOT says it will miss the April 9, 2027 study date ([Utility Dive, Aug. 21, 2026](https://utilitydive.com/news/ercot-texas-puc-data-center-audit/828472)).
- Speed is worth more than the price of power, and capital is what pays for it. [[Behind-the-Meter Gas Generation|Onsite gas]] costs roughly $45 to $70/MWh more than grid supply ([Energy Institute at Haas, Oct. 5, 2026](https://energyathaas.wordpress.com/2026/10/05/buying-time-burning-gas/)), small against compute revenue. Four companies spent about $203 billion in the third quarter of 2026, and [[Amazon]]'s trailing free cash flow is -$42.4 billion ([Amazon](https://www.sec.gov/Archives/edgar/data/1018724/000101872426000038/amzn-20260930xex991.htm); [Alphabet](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000080/googexhibit991q32026.htm); [Microsoft](https://www.sec.gov/Archives/edgar/data/789019/000119312526436122/msft-ex99_1.htm); [Meta](https://www.sec.gov/Archives/edgar/data/1326801/000162828026066700/meta-09302026xexhibit991.htm)). My read: delivery is the main risk through 2027, and AI revenue is the main risk after that.
- Everything else is smaller for now. EVs use about 0.65% of US electricity on my arithmetic ([EIA, Sept. 30, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68224)), ERCOT crypto demand was about 4,600 MW in 2025 ([ERCOT monitor](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)), and in August 2026 manufacturing construction was down 19.8% over a year while data center construction was up 73.2% ([Census C30](https://www.census.gov/construction/c30/pdf/privsa.pdf)).

## How It Actually Works

### "Demand" is four different numbers

| Measure | What it counts | Latest value | Where to find it |
|---|---|---|---|
| [[Sales to Ultimate Customers\|Sales to ultimate customers]] | Energy billed to retail customers | 4,058 BkWh, 2025 | [STEO Table 7a](https://www.eia.gov/outlooks/steo/tables/pdf/7atab.pdf) |
| Total consumption | Sales plus [[Direct Use of Electricity\|direct use]] by on-site producers | 4,195 BkWh, 2025 (137 BkWh direct use) | [STEO Table 7a](https://www.eia.gov/outlooks/steo/tables/pdf/7atab.pdf) |
| [[Net Energy for Load\|Net energy for load]] | [[Net Generation\|Net generation]] plus receipts minus deliveries, so losses are inside it | [[PJM Interconnection\|PJM]] about 856 TWh, 2026 forecast | [PJM 2026 Load Report, pp. 3, 6](https://www.pjm.com/-/media/DotCom/library/reports-notices/load-forecast/2026-load-report.pdf) |
| [[Peak Demand\|Peak demand]] | Highest hourly MW | [[Electric Reliability Council of Texas\|ERCOT]] 91.1 GW, July 22, 2026 | [EIA-930 via EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305) |

The [[Short-Term Energy Outlook|STEO]] lines reconcile: 4,442 BkWh of utility-scale supply less 247 BkWh of losses is 4,195. [[Behind-the-Meter Solar|Small-scale solar]] (93 BkWh in 2025, 113 forecast for 2027) sits outside that total, so it shows up as lower sales at the meter. [[Lawrence Berkeley National Laboratory|LBNL]] notes that declining retail sales in some states is partly behind-the-meter solar ([LBNL and Brattle, Apr. 2026, slide 44](https://eta-publications.lbl.gov/sites/default/files/2026-03/retail_price_trends_2026_edition.pdf)). Retail sales grew 2.6% in 2024 and 2.1% in 2025, and 70% of the growth from 2019 to 2025 was commercial and industrial (same deck, slide 43).

[[Load Factor|Load factor]] ties energy to peak:

$$
LF = \frac{E}{P_{\max} \times T}
$$

`E` is energy in MWh over the period, `P_max` is the peak in MW, and `T` is hours. PJM's January 2026 forecast has 856,075 GWh and 156,373 MW in 2026, and 1,437,629 GWh and 222,106 MW in 2036 ([2026 Load Report, p. 6](https://www.pjm.com/-/media/DotCom/library/reports-notices/load-forecast/2026-load-report.pdf)), so the implied system load factor rises from 62.5% to 73.9% on my arithmetic. That is why PJM's energy grows 5.3% a year against 3.6% for peak. E3 puts data centers at 80-90% against 30-40% for residential load ([E3, June 2026, p. 4](https://www.ethree.com/wp-content/uploads/2026/06/E3_Large-Load-Economics_June-2026.pdf); funded by CloudHQ). The national version of the same effect is 5.7% a year for energy against 3.7% for peak in utility forecasts ([LBNL and Brattle, slide 45](https://eta-publications.lbl.gov/sites/default/files/2026-03/retail_price_trends_2026_edition.pdf)).

A flatter system has a physical cost. PJM's [[Christopher Pilong]] told [[Federal Energy Regulatory Commission|FERC]] on Oct. 21 that near-constant load "really is like a rising sea level... every hour of the day," which removes the shoulder-season windows for outages ([PJM, Oct. 22, 2026](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/)). [[Dominion Energy|Dominion]]'s latest peaks show it: 19,775 MW on June 30, 2026 and 19,629 MW on Feb. 9, 2026, within 0.8% of each other ([Dominion, Sept. 29, 2026, p. 3](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5ai---dominion_energy.pdf)).

### What a data center actually draws

Three ratios separate a request from a bill:

$$
C_{IT} = \frac{C}{[[Power Usage Effectiveness|PUE]]}
\qquad
\bar{P} = C \times u
\qquad
E = \bar{P} \times 8{,}760
$$

`C` is facility capacity in MW, the number in a request or a service agreement. `C_IT` is [[IT Load|IT capacity]] in MW, the number chip and construction trackers report. `PUE` is power usage effectiveness, total facility electricity divided by IT electricity, dimensionless. `u` is utilization, which PJM defines as "the ratio of demand to capacity" ([Manual 19, Att. B, note 7](https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf)). `P-bar` is average MW and `E` is MWh a year.

LBNL's fleet PUE falls from 1.6 in 2014 to 1.4 in 2023 and to 1.15-1.35 by 2028 ([LBNL, Dec. 2024, §4](https://eta-publications.lbl.gov/sites/default/files/2024-12/lbnl-2024-united-states-data-center-energy-usage-report_1.pdf)). Utilization is the contested term. LBNL assumes 50% ([LBNL review, p. 37](https://eta-publications.lbl.gov/sites/default/files/2026-08/lbnl_lllreview_september_2026.pdf)), Ember 48% ([Latitude on Ember, Oct. 29, 2026](https://www.latitudemedia.com/news/report-only-3-of-data-centers-will-shift-power-demand-by-2030/)), PJM imposed 70% in its last cycle unless otherwise supported ([PJM, Nov. 24, 2025, p. 4](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2025/20251124/20251124-item-03---large-load-adjustment-requests-summary.pdf)), and [[Exelon]] uses 80% in [[Commonwealth Edison|ComEd]] and 70% in [[PECO Energy|PECO]] ([Exelon, Sept. 29, 2026](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5i---exelon.pdf)). The best measured figure I found is Dominion's: 13 years of billing data, a five-year ramp, maturing at 63% ([Dominion, pp. 5, 7](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5ai---dominion_energy.pdf)). These may not be the same statistic. Exelon's demand is a June-August average and LBNL's is annual.

**Example 1: from a national energy number to a campus.** LBNL's 649 TWh in 2030 divided by 8,760 hours is 74.1 GW of average load. Divide by 0.50 and you get 148 GW, which is LBNL's published [[Interconnection|interconnection]] capacity ([LBNL review, p. 37](https://eta-publications.lbl.gov/sites/default/files/2026-08/lbnl_lllreview_september_2026.pdf)). So the 148 GW is derived from energy and an assumption, and nobody counted sites to get it.

Take a 1,000 MW campus with a PUE of 1.25, inside LBNL's 2028 range. It has 800 MW of IT capacity. At 50% utilization it averages 500 MW and uses 4.38 TWh a year. If its metered peak is 625 MW, then its load factor is 80% and its utilization is 50%, both at once. That resolves an apparent conflict: E3's 80-90% is measured against the meter's own peak, and LBNL's 50% against capacity. The utility builds for 1,000 MW and earns on a meter that shows 625 MW. [[Minimum Billing Demand|Minimum billing demand]] exists to close that gap.

Coincidence is the last step. Dominion's data centers billed 4,838 MW in 2026 and contributed 4,559 MW at its system peak, a ratio of 94% ([Dominion, p. 3](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5ai---dominion_energy.pdf)). Data centers sit on the peak in a way that homes do not.

### How a forecast is built

PJM's forecast is a set of multiple regressions on hourly load, one per zone, using calendar, weather, economic and end-use variables. It produces 20 years of monthly unrestricted peaks ([Manual 19 rev. 39, §3.1-3.2, June 30, 2026](https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf)). The 2026 edition simulated 403 weather scenarios from 1994-2024 ([2026 Load Report, p. 4](https://www.pjm.com/-/media/DotCom/library/reports-notices/load-forecast/2026-load-report.pdf)). The median seasonal peak is the [[50 50 Peak Forecast|50/50 forecast]], and the 10th and 90th percentiles are the 90/10 bands. [[Weather Normalization|Weather normalization]] re-runs the same model after each season and takes the median (§4.2).

That model cannot see a 500 MW campus coming. [[American Electric Power|AEP]] told PJM that [[Load Growth|load growth]] "has become disconnected from underlying economics and unpredictable using traditional modeling techniques" ([AEP, Sept. 29, 2026, p. 2](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5f---aep.pdf)). So [[Large Load|large loads]] enter by hand as load adjustments under Manual 19 Attachment B. PJM solicits shifts of 50 MW or more from utilities in July, takes submissions in September and finalizes in November or December. Submitters report owner, [[Site Control|site control]], permitting, capacity and demand over time, configuration, contract stage and financial terms.

Attachment B has one rule that matters more than the others. To count in a year covered by a [[Capacity Market|capacity auction]], load must be Firm, meaning "an [[Electric Service Obligation|ESO]] or CC or long-term supply commitment (with new or existing resources) plus a financial commitment (such as credit/collateral support or infrastructure investment)." An Electric Service Obligation is a binding customer commitment to take and pay for service. A [[Construction Commitment]] is a utility's legal obligation to build, usually with a customer [[Contribution in Aid of Construction|contribution in aid of construction]]. Everything else is Non-Firm and can only touch later years. Submitters must ask customers whether requests are duplicated elsewhere, and non-response counts toward treating the request as duplicative.

**Example 2: [[PPL Corporation|PPL]]'s request, reproduced.** PPL has received over 240 GW of requests since September 2024 and excludes everything without an executed agreement. Its demand request then follows:

$$
D_t = 0.70 \times C^{ESA}_t + p_t \times C^{[[Letter of Authorization|LOA]]}_t
$$

`D_t` is demand requested for year t in MW. `C^ESA_t` is capacity under electric or construction service agreements in MW. `C^LOA_t` is capacity under signed letters of authorization in MW. `p_t` is 0 for the first three forecast years and 0.50 after that, a combined utilization and probability factor. For 2030: 0.70 × 9,871 + 0.50 × 11,709 = 12,764 MW, which is PPL's published figure, and the same formula matches 2029 and 2031-33 within 0.3 MW ([PPL, Sept. 29, 2026, pp. 5-9](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5e---ppl.pdf)). Last year PPL used 80% utilization and 100% probability, which would give 0.80 × 21,580 = 17,264 MW on the same contracts. The change in assumptions alone removes 4,500 MW, or 26%, from 2030. The published request is on PJM's [2027 workbook](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-post-meeting---informational-only-capacity-and-demand-requests.xlsx).

PJM then applies its own screens. In the 2026 cycle it imposed a minimum 36-month ramp and 70% utilization unless supported, set most [[Non-Firm Load Adjustment|Non-Firm load]] to zero before 2030 and applied 50% plus national scaling after, removed industrial requests that overlapped its economic variables, and tested the total against national projections, concluding that with PJM at about 40% of US data centers those "support PJM [[Data Center|data center]] growth of up to ~30 GW between 2025 and 2030" ([PJM, Nov. 24, 2025](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2025/20251124/20251124-item-03---large-load-adjustment-requests-summary.pdf)). The result came in below the prior forecast through 2032 ([2026 Load Report, p. 4](https://www.pjm.com/-/media/DotCom/library/reports-notices/load-forecast/2026-load-report.pdf)).

The 2027 cycle adds a third-party baseline, after PJM's Board ordered it in January. Attachment B now sets the final number by rule, which I write as:

$$
L_F =
\begin{cases}
\frac{1}{3}\left(L_P + L_R + L_B\right) & \text{if } L_P \text{ is inside the third party's uncertainty band}\\[4pt]
\frac{1}{2}\left(L_R + L_B\right) & \text{if it is outside}
\end{cases}
$$

`L_P` is the preliminary total in MW (Firm plus Non-Firm after PJM's screens), `L_R` is the sum incorporating retail regulator feedback, and `L_B` is the third party's baseline. `L_R` drops out if it falls outside the band. If `L_F` exceeds `L_P`, the submitter may keep `L_P`. The formula is my rendering of the prose in [Manual 19, Att. B](https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf), and the manual does not say whether it applies year by year. [[Charles River Associates]] won the role through an RFP ([PJM, Aug. 26, 2026](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260826/20260826-item-03---third-party-review-of-large-load-adjustment-forecast.pdf)).

To see the rule at work: suppose both `L_P` and `L_R` stayed at the 56,472 MW utilities requested for 2030, against CRA's 30 GW, with CRA's scenarios spanning 6.6 GW ([CRA, p. 19](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20261102/20261102-item-03---charles-river-associates-review-of-data-center-forecast.pdf)). `L_P` lands far outside the band, so `L_F` = (56,472 + 30,000) / 2 = 43,236 MW. This is arithmetic on the rule and not a prediction, and the series differ in scope. PJM's own screens will bring `L_P` down first.

A top-down check is available to anyone. LBNL's 74.1 GW national average in 2030 times PJM's share of 39.9% ([CRA, p. 7](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20261102/20261102-item-03---charles-river-associates-review-of-data-center-forecast.pdf)) is 29.6 GW, close to both CRA's 30 GW and PJM's earlier "~30 GW." The 56.5 GW requested would be 76% of LBNL's national average, sitting in one [[Regional Transmission Organization|RTO]]. That comparison mixes annual and summer measures, so treat it as a smell test.

ERCOT has the same structure with different labels. Transmission service providers reported 208 GW for 2030 based on contracts and officer letters, ERCOT's adjusted forecast was 138 GW in April 2026, and [[Ascend Analytics]] estimates 120 GW assuming delays and a 55.4% [[Project Realization|success rate]] ([Utility Dive, Aug. 12, 2026](https://www.utilitydive.com/news/supply-constraints-will-limit-ercot-peak-demand-growth-report/827677/)). ERCOT's monitor said the forecast "could be considered an upper bound" ([POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/)). The audit may delay ERCOT's next long-term forecast and reliability assessment ([Utility Dive, Aug. 21, 2026](https://utilitydive.com/news/ercot-texas-puc-data-center-audit/828472)).

Forecast history is a reason for skepticism. A retrospective on twelve Western utilities in the mid-2000s found that most overestimated both energy and peak growth ([Carvallo et al., 2018](https://doi.org/10.1016/j.enpol.2018.04.060)). PJM's manual now commits it to publishing the accuracy of past submissions each spring ([Manual 19, Att. B](https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf)).

### From request to energized load

1. A utility or [[Load-Serving Entity|load-serving entity]] usually requests interconnection for a specific customer ([RMI, July 6, 2026](https://rmi.org/resources/understanding-fercs-large-load-orders/)). A retail load may not be a direct transmission customer of the RTO, which makes cost and jurisdiction harder than for a generator, who signs a pro forma [[Large Generator Interconnection Agreement|LGIA]] ([Foley](https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/)).
2. The request enters a queue or a forecast. PJM relies on the forecast alone. ERCOT, since June 18, 2026, groups loads of 75 MW and up into a [[Batch Study|batch study]] ([POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/)). [[Southwest Power Pool|SPP]]'s [[High Impact Large Load]] process aims at decisions in 90 days ([Orrick, July 2026](https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies)).
3. Money and disclosure screen the request. [[Texas Senate Bill 6|SB 6]] sets a 75 MW threshold unless the [[Public Utility Commission of Texas|PUCT]] goes lower, requires disclosure of similar requests elsewhere in Texas, and sets a study fee of at least $100,000 ([SB 6](https://capitol.texas.gov/tlodocs/89R/billtext/html/SB00006F.htm)). [[Batch Zero]] required $50,000/MW of security by July 10, 2026 ([POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/)).
4. The load enters the forecast under the rules above, and from there it reaches the capacity target and the transmission plan.
5. Transmission owners take security. Exelon's forecast now requires a signed [[Transmission Security Agreement]] plus a [[Letter of Credit|letter of credit]] where offered ([Exelon, Sept. 29, 2026, p. 3](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5i---exelon.pdf)). FERC's preliminary finding is that RTO tariffs lack a [[Cost Recovery Agreement|pro forma cost recovery agreement]], likely sized on the MW of transmission service requested ([Foley](https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/)). It would have three parties: host LSE, transmission owner and RTO ([RMI](https://rmi.org/resources/understanding-fercs-large-load-orders/)).
6. The customer signs an [[Electric Service Agreement|electric service agreement]], usually under a [[Large Load Tariff|large-load tariff]], which is where most stranded-cost protection sits.
7. The load energizes and ramps. Tariff ramps generally run four to five years ([LBNL and Brattle](https://eta-publications.lbl.gov/sites/default/files/2026-08/rate_designs_large_loads_2026.08.10.pdf)), and Dominion's observed ramp is five.

Texas has more layers than any other state: the statute, PUCT rules, ERCOT protocols ([[NPRR1325]] and [[PGRR145]]) and governors' letters. Curtailment in [[Firm Load Shed|firm load shed]] applies to load interconnected after Dec. 31, 2025. Applicants must disclose onsite backup able to serve at least 50% of demand, and ERCOT may instruct qualifying loads to curtail after market services are exhausted ([SB 6](https://capitol.texas.gov/tlodocs/89R/billtext/html/SB00006F.htm); [POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/)). The [[Large Load Demand Management Service]] will procure reductions from loads of 75 MW and up with at least 24-hour notice, "may become the largest form of [[Demand Response|demand response]] in ERCOT," and disqualifies price-responsive loads ([ERCOT monitor](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

**Example 3: six funnels.**

| Who, when | Top of funnel | Middle | Bottom |
|---|---|---|---|
| ERCOT, June-Sept. 2026 | 474.7 GW requests | 191.8 GW conditionally classified | 66.4 GW Base Load, 14% of the top |
| [[Oncor Electric Delivery\|Oncor]], Aug. 2026 | 298 GW service requests | 127 GW qualifying forecast | 44 GW in Batch Zero, 15% of the top |
| PPL, Sept. 2026 | 240+ GW requests since Sept. 2024 | 32.1 GW capacity requested | 18.2 GW demand requested, 8% of the top |
| Dominion, July 2026 | 53.8 GW under contract | 21.4 GW firm (ESA plus construction letters) | 4.8 GW billed today, 9% of the top |
| Exelon, Sept. 2026 | About 37 GW list | About 12 GW high probability | About 9 GW demand in 2040, 24% of the top |
| [[FirstEnergy]], Oct. 2026 | 144 GW (117 in studies, 27 in pipeline) | 27 GW pipeline plus contracted | 7.9 GW contracted, 5% of the top |

Sources: [POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/) and [RTO Insider, lead only](https://www.rtoinsider.com/143214-ercot-completes-batch-zero-condition-classification/) for ERCOT, [Utility Dive, Aug. 7, 2026](https://www.utilitydive.com/news/fate-of-oncors-nearly-300-gw-load-pipeline-unclear-following-texas-data-ce/827303/) for Oncor, the [PPL](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5e---ppl.pdf), [Dominion](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5ai---dominion_energy.pdf) and [Exelon](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5i---exelon.pdf) decks, and [FirstEnergy Q3 slides](https://www.sec.gov/Archives/edgar/data/1031296/000103129626000142/ex992-3q26festrategicand.htm). FirstEnergy's 117 GW sits outside its pipeline, so I add it to get the top row. Percentages are my arithmetic.

The stages are different units and the rows are different dates. Requests are [[Installed Capacity Rating|nameplate]] asks, forecast rows are peak MW and Dominion's bottom row is load billed today, so these are not conversion rates and you should not multiply them through as probabilities. Still, in every row the bottom is 5% to 24% of the top, across very different utilities.

"Contracted" has no shared definition. Dominion's 53.8 GW includes 32.5 GW of engineering letters, and 59% of those letters are left out of its own forecast. AEP's 84 GW counts executed ESAs or letters of agreement ([AEP Q3 release](https://www.sec.gov/Archives/edgar/data/4904/000000490426000069/a3q20268kpressreleaseex991.htm)). ERCOT's "Base Load" is a classification for load "that has already been sufficiently studied for interconnection," against "Studied Load" needing Batch Zero study and a third group for later rounds ([Gibson Dunn, Aug. 2026](https://www.gibsondunn.com/what-governor-abbotts-data-center-audit-directive-means-for-ercot-and-the-batch-zero-study-process/)). It has nothing to do with baseload generation.

### How a forecast becomes a capacity bill

PJM turns the peak forecast into a procurement target, then turns procured capacity into a charge on each load-serving entity.

$$
[[Forecast Pool Requirement|FPR]] = (1 + [[Planning Reserve Margin|IRM]]) \times F_{pool}
\qquad
RR = L^{fcst} \times FPR
$$

`IRM` is the installed reserve margin, `F_pool` is the [[Pool-Wide Accredited UCAP Factor|pool-wide accredited UCAP factor]], `FPR` is the Forecast Pool Requirement, `L^fcst` is the 50/50 forecast peak in MW, and `RR` is the [[Reliability Requirement|reliability requirement]] in MW of [[Unforced Capacity|unforced capacity]]. For 2028/29: FPR = 1.200 × 0.7834 = 0.9401, and 165,953.5 × 0.9401 = 156,013 MW ([monitor, Table 2](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)). Procurement was 149,182 MW including [[Fixed Resource Requirement|FRR]], the 6,831 MW shortfall ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)).

The charge runs through peak contributions ([Manual 18 rev. 63, §7.5 and §9.2.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)):

$$
UCAP_{LSE,d} = OPL_{LSE} \times SF_z \times FPR
\qquad
LRC_{LSE,d} = UCAP_{LSE,d} \times FZCP_z
$$

`OPL` is [[Peak Load Contribution|Obligation Peak Load]] in MW, the sum of customers' Peak Load Contributions. `SF_z` is the [[Zonal RPM Scaling Factor|Final Zonal RPM Scaling Factor]]. `FZCP_z` is the [[Final Zonal Capacity Price]] in $/MW-day. `LRC` is the daily [[Locational Reliability Charge]] in dollars. Each customer's Peak Load Contribution, or capacity ticket, usually comes from its share of the five highest non-holiday weekday RTO peaks of the prior summer, the [[Five Coincident Peak|5CP]], which PJM typically releases in mid-October ([Manual 19, §4.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf)). Utilities must deliver tickets by Dec. 31 before the June 1 [[Delivery Year|delivery year]] ([Manual 18, §7.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)).

**Example 4: what 1,000 MW of peak costs in PJM capacity.** Set `SF_z` to 1 for simplicity. 1,000 × 0.9401 = 940 MW UCAP. 940.1 × $325 × 365 = $111.5 million a year. Spread over energy, that is $12.73/MWh at a 100% load factor, $14.98 at 85%, $21.22 at 60% and $26.52 at 48%. Capacity is billed on peak, so a flat load pays less per MWh for the same obligation. The price is in the [BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf), and each customer's ticket comes from its utility. For scale, PJM's system-wide capacity cost was $19.61/MWh in H1 2026, up 207.1% ([monitor, Q2 2026 §1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)).

The scaling factor is where forecast growth lands on customers ([Manual 18, §7.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)):

$$
SF_z = \frac{UCAP_z}{FPR \times \left(ZWNSP + [[Load Adjustment Obligation Peak Load|LAOPL]]\right)}
\qquad
LAOPL = ZLA \times \frac{ZWNSP}{ZPLDY - ZLA}
$$

`UCAP_z` is the zone's obligation in MW, allocated pro rata to zonal peak forecasts. `ZWNSP` is the zone's weather-normalized summer peak for the summer before delivery, in MW. `ZPLDY` is the zone's forecast peak for the delivery year. `ZLA` is the zonal [[Load Adjustment|load adjustment]]. `LAOPL` is that adjustment restated to the weather-normalized base, and §7.4 adds it to the zone or area's Obligation Peak Load. The manual says scaling factors account for growth from a prior-year summer to the delivery year and for any excess procured above the requirement.

**Example 5: a zone with a 2,000 MW adjustment.** Illustrative zone: `ZWNSP` 20,000 MW, `ZPLDY` 23,000 MW, of which `ZLA` is 2,000 MW, and PJM procures exactly the requirement. `LAOPL` = 2,000 × 20,000 / 21,000 = 1,905 MW. `UCAP_z` = 23,000 × 0.9401 = 21,622 MW, so `SF_z` = 21,622 / (0.9401 × 21,905) = 1.05. Only the organic 5% growth scales across everyone. Without the `LAOPL` term the factor would be 1.15. A customer with a 100 MW ticket pays $11.71 million with the carve-out and $12.82 million without it, so the term moves $1.12 million a year away from that customer. PJM posts base scaling factors with each auction's results and final factors after the last [[Incremental Auction|incremental auction]].

There is a gap here. The carve-out stops at the zone or area level, and each utility then allocates to customers using methods that "typically employ the customer's shares of RTO actual peaks" ([Manual 19, §4.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf)). A campus that is not yet running has no share of last summer's peaks. I could not confirm how each utility assigns the `LAOPL`, and I think it is the most useful question to ask a utility in this market.

Quantity is the smaller part of the bill. A MW of load at the cap pays $111,500 a year. On the monitor's counterfactual, removing all 21,470 MW of [[Computational Load|data center load]] would have cut 2028/29 revenues from $16.41 billion to $10.14 billion, so each MW added about $292,000, 2.6 times its own charge on my arithmetic. That is why a data center paying its full [[Reservation Charge|capacity charge]] can still raise everyone else's bill: it pays the clearing price on its own MW, and everyone else pays a higher clearing price on theirs. The collar limits this. Uncapped, PJM simulates $554.72/MW-day ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)).

Read the monitor's table carefully.

| Delivery year | Forecast load above embedded | All data center load |
|---|---:|---:|
| 2025/26 | $7,742,960,157 | $9,332,103,858 |
| 2026/27 | $7,271,197,971 | $7,271,197,971 |
| 2027/28 | $6,244,523,827 | $6,497,653,512 |
| 2028/29 | $5,732,465,337 | $6,267,819,123 |
| Printed total | $21,258,681,955 | $29,368,774,465 |

Source: [Monitoring Analytics, Oct. 30, 2026, Table 1](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf). The headline $29.37 billion removes existing data centers too, which are paying customers. The narrower left column is the fairer measure of forecast growth. Its printed total equals the first three rows only. All four rows sum to $26.99 billion on my arithmetic, so I read the total as a stale cell. These are also transfers from load to capacity sellers more than resource costs.

### How transmission follows load

In PJM, each network customer pays a monthly demand charge based on its daily [[Network Service Peak Load]] and its zone's rate ([Manual 27, §5](https://www.pjm.com/-/media/DotCom/documents/manuals/m27.pdf)), and the load shares come from the [[One Coincident Peak|1CP]], the zone's contribution at one peak ([Manual 19, §1](https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf)). The [[Long-Term Load Forecast|load forecast]] also feeds the [[Regional Transmission Expansion Plan]] ([Manual 19, §3.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf)). PJM's Board approved a net $12.24 billion of projects on Feb. 12, 2026 ([PJM white paper](https://www.pjm.com/-/media/DotCom/committees-groups/committees/teac/2026/20260203/20260203-pjm-board-whitepaper-february-2026.pdf)), and PJM's transmission cost was $19.88/MWh in H1 2026, up 5.6% ([monitor](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). Capacity is the fast cost and transmission the slow, compounding one.

ERCOT has no capacity market, so transmission allocation does more of the work. Under [16 TAC §25.192(b)(1)](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-192):

$$
r_{TSP} = \frac{TCOS}{\overline{CP}_{4}}
\qquad
\text{Charge}_{DSP,\,month} = \frac{r_{TSP}}{12} \times \overline{CP}^{\,prev}_{4,DSP}
$$

`TCOS` is the utility's approved transmission [[Revenue Requirement|cost of service]] in dollars a year. `CP-bar_4` is the average of ERCOT's coincident peaks in June, July, August and September, in kW. `r` is the annual rate in $/kW. The last term is the distribution provider's prior-year demand coincident with those four peaks. A customer that is off in four 15-minute intervals largely escapes the charge for a year.

**Example 6: what [[Four Coincident Peak|4CP]] is worth to a 100 MW load (my estimate).** ERCOT's monitor puts transmission cost at $8 to $9/MWh in inflation-adjusted terms ([IMM, p. 31](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf), carried from the storage notes). Average 2025 load was about 55,746 MW, since the monitor reports a 3,205 MW rise that was 6.1%. That is 488 TWh, or $3.9 to $4.4 billion a year. I assume a 4CP average of 80 GW, which is not a sourced figure. The rate is then $49 to $55/kW-year, so a flat 100 MW load that drops out of all four intervals avoids about $4.9 to $5.5 million a year. ERCOT estimates load fell about 1,500 MW in the August 2025 interval, and the monitor says data centers and crypto mines "can operate strategically to game" the method ([same report](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). SB 6 ordered a review, and the PUCT has approved moving a rulemaking toward 12CP ([RTO Insider, lead only, July 12, 2026](https://www.rtoinsider.com/136449-texas-puc-moves-forward-12cp-methodology/)). Update 2026-12-28: [T&D World](https://www.tdworld.com/policy/news/55426106/puct-enacts-new-ercot-large-load-transmission-cost-rules-raising-btm-flexibility-concerns-ahead-2028-demand-surge) reports that the PUCT adopted 12CP on 2026-12-17; no official text was found on ercot.com on 2026-12-28 and the PUCT order was not read. As proposed, load is the average over twelve monthly 30-minute peaks, October to September (§25.192(b)(2)-(4), p. 10), and 12CP begins, with no calendar date, with the order in the next docket that sets the annual transmission charges (§25.192(l), p. 26) ([PUCT Project 58000 proposal, 2026-07-09](https://www.ercot.com/files/docs/2026/07/23/PUCT-Project-58000-pfp_adopted-9-July-2026.pdf)). Dodging twelve monthly peaks is far harder than dodging four.

### What a large-load tariff does

The August 2026 LBNL and [[The Brattle Group|Brattle]] review covers 55 tariffs from [[Halcyon]]'s tracker. All figures below are from [that brief](https://eta-publications.lbl.gov/sites/default/files/2026-08/rate_designs_large_loads_2026.08.10.pdf).

| Element | Tariffs with it | Trend | Typical term |
|---|---:|---|---|
| Minimum demand threshold | 51 | Flat | 75% fall between 5 and 100 MW, median 25 MW |
| [[Minimum Bill\|Minimum bill]] | 47 | Rising | |
| Minimum contract duration | 47 | Flat | Median 5 years before 2025, 12 since |
| Monthly demand charge | 46 | Rising | |
| [[Direct Assignment of Costs\|Direct assignment of costs]] | 45 | Flat overall | 38 interconnection, 28 generation or capacity, 10 network transmission |
| Collateral | 43 | Flat | Usually a multiple of minimum monthly charges |
| Customer-specific resources | 43 | Rising | 28 behind the meter, 27 [[Load Flexibility\|load flexibility]], 25 customer-led procurement |
| Minimum billing demand | 39 | Rising | Median 80% of contract |
| [[Exit Fee\|Exit fee]] | 31 | Rising | AEP Ohio 36 months of minimum charges |
| [[Hold Harmless Provision\|Hold harmless]] | 25 | Rising | Regulators ask for empirical proof |
| [[Load Ramp\|Load ramp]] | 23 | Rising | Four to five years |
| Price premium | 6 | Flat | |

Dominion [[Dominion Rate Schedule GS-5|GS-5]] is the strictest set I read: 14 years, minimums of 85% for distribution and transmission and 60% for generation, a 75% load factor test and $1.5 million per MW of collateral. E3 models it at a net benefit of $37 million in present value for a hypothetical 100 MW site with no [[System Headroom|system headroom]], and estimates that its protections cut the worst-case cost of a departure by 86% ([E3, June 2026, pp. 5, 7](https://www.ethree.com/wp-content/uploads/2026/06/E3_Large-Load-Economics_June-2026.pdf)). E3's study was funded by a data center company. AEP says contractual demand minimums now exceed 80% and that 97% of its projects through 2031 are take-or-pay ESAs ([AEP, Sept. 29, 2026, p. 3](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5f---aep.pdf)). By July 2026, 24 states had approved at least one large-load tariff and 6 more had one pending ([EEI via LBNL review, p. 27](https://eta-publications.lbl.gov/sites/default/files/2026-08/lbnl_lllreview_september_2026.pdf)).

**Example 7: what backs a 500 MW promise.** Use the medians, an 80% minimum billing demand and a 12-year term, and an assumed $10/kW-month demand charge, because the brief gives no actual charges. The floor is 400,000 kW × $10 × 12 = $48 million a year. If the site ramps to only 200 MW it would otherwise pay $24 million, so the floor protects $24 million a year, or up to $288 million over the term. Now compare the security behind the same 500 MW: $25 million at ERCOT's $50,000/MW, $121 to $148 million at Exelon's implied $242 to $296/kW ($1.2 billion over 45% of either 11 GW or ComEd's 9 GW, per its [Q3 slides](https://www.sec.gov/Archives/edgar/data/1109357/000110935726000092/exc-20261030ex992.htm)), and $750 million under GS-5. These are different instruments: entry to a study, a transmission security agreement and retail tariff collateral. Term, exit fee and collateral matter more than the headline rate.

### Why one load can lower or raise rates

For existing customers, the arithmetic is simple:

$$
\Delta r = \frac{\Delta C - \Delta R}{S_0}
$$

`Δr` is the change in rate in $/kWh, `ΔC` is the annual incremental cost of serving the new load, `ΔR` is the annual revenue from it, and `S_0` is sales to existing customers in kWh. This is my simplification of [[Energy Systems Integration Group|ESIG]]'s method, which compares incremental revenue with incremental cost over a contract. When `ΔR` exceeds `ΔC` the load spreads fixed costs and existing rates fall. When new supply and wires cost more than the system's embedded average, the sign flips. ESIG and Brattle ran this for a 500 MW load on a 15-year contract at a 3 GW utility, so the load is 16.7% of peak ([APPA summary, Oct. 27, 2026](https://www.publicpower.org/node/31558); I could not reach ESIG's report).

| Southeast utility case | Average impact on existing rates |
|---|---:|
| Full generation and transmission headroom | -0.88¢/kWh (about -6%) |
| No headroom, load as forecast | +0.44¢ |
| Load arrives four years late | +0.73¢ |
| Load reaches half its contracted size | +0.93¢ |
| Load departs five years early | +0.87¢ |
| All three errors | +1.32¢ |
| Load reaches full size in half the time | 0.07¢ below the no-headroom case |

Under the combined worst case, a termination payment cuts the impact 27%, an 80% minimum billing demand cuts it 52%, direct assignment of generation and transmission costs eliminates it, and "and" pricing, where the load also pays a share of existing system costs, produces the largest reduction. The errors are asymmetric: a late, small or departing load adds 0.29¢ to 0.49¢, four to seven times the 0.07¢ an early one saves.

Geography changes the answer again. Before tariff interventions, the same 500 MW costs 0.44¢ in the Southeast, 0.22¢ in a [[Midcontinent Independent System Operator|MISO]] utility, 0.07¢ in a PJM utility and 0.02¢ in ERCOT, because regional markets spread the cost. Scale growth to 16.7% across each whole market and the order reverses: 0.29¢ in MISO, 0.65¢ in ERCOT, and 1.35 to 2.53¢ in PJM. One load in PJM is cheap for its neighbors. Everyone's load in PJM is expensive for everyone.

**Example 8: those cents in dollars.** ESIG's sales figures were not available to me. If I assume the 3 GW utility runs at a 55% load factor, its sales are 14.5 TWh. Then +0.44¢ is about $64 million a year, -0.88¢ is about -$127 million, and the combined worst case of +1.32¢ is about $191 million. The results are illustrative, and ESIG says so too.

### What speed is worth

**Example 9.** Williams' 10-year onsite deal for [[Meta Platforms|Meta]] in Ohio reportedly costs $140-$160/MWh, against $90-$95 for grid supply, with a grid connection taking four to seven years ([Haas, Oct. 5, 2026](https://energyathaas.wordpress.com/2026/10/05/buying-time-burning-gas/)). A premium of $45 to $70/MWh on 1 GW at an 85% load factor for 8,760 hours is $335 to $521 million a year. [[BloombergNEF|BNEF]] puts revenue at risk at "just over $8 billion" for a three-month slip of at most 1.2 GW at a 60% AI mix ([POWER on BNEF](https://www.powermag.com/texas-audit-could-delay-49-8-gw-of-data-center-load-cost-projects-up-to-15-billion-bnef-warns/)). Taken at face value, that is at least $27 billion per GW-year, about 50 times the premium. That is revenue and not margin, so treat it as an order of magnitude. It still explains why behind-the-meter demand barely responds to the cost gap.

### How large loads behave on the wire

Near-flat in time is only part of it. AI workloads can swing by megawatts within milliseconds ([Latitude Media, Oct. 28, 2026](https://www.latitudemedia.com/news/cracks-ai-race-for-onsite-gas-power/)). In the known events, customer-side protection shed the load. On July 10, 2024, about 1,500 MW dropped after six faults in 82 seconds ([POWER](https://www.powermag.com/nerc-reliability-standards-for-data-centers-and-crypto-loads-pass-final-ballot-advance-to-board-review/)). On July 22, 2026, about 3,900 MW transferred to backup after routine transmission events in PJM ([PJM](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/)), and Dominion points to a line fault in Ashburn ([POWER commentary](https://www.powermag.com/3-gw-off-pjm-again-what-nercs-2024-investigation-already-told-us/)). The [[Grid Fundamentals Field Guide]] covers the frequency and voltage physics. For this pillar the point is that a data center is both a demand forecast and a contingency.

### The rest of the growth

Weather first. Third-quarter 2026 consumption rose 4% over a year, led by residential at 6% and commercial at 5%, on heat, and [[Energy Information Administration|EIA]] expects residential sales to fall 0.5% in 2027 on my arithmetic from its table ([STEO, Oct. 6, 2026](https://www.eia.gov/outlooks/steo/report/elec_coal_renew.php); [Table 7a](https://www.eia.gov/outlooks/steo/tables/pdf/7atab.pdf)). Commercial sales, where most data centers sit, grow about 3.8% in 2026 and 2.8% in 2027.

Industrial load grows 1.2% in 2026 and 2.7% in 2027 in EIA's forecast. Manufacturing construction peaked earlier and is falling: $168.2 billion at an annual rate in August 2026 against $209.8 billion a year before ([Census](https://www.census.gov/construction/c30/pdf/privsa.pdf)). My read is that the [[Reshoring|reshoring]] story has moved from building plants to energizing them. FirstEnergy reports weather-adjusted growth in each of the last four quarters, led by industrial ([FE Q3 slides](https://www.sec.gov/Archives/edgar/data/1031296/000103129626000142/ex992-3q26festrategicand.htm)).

West Texas load rose 12.3% in 2025 on [[Oil and Gas Electrification|oil and gas electrification]] and crypto, against 6.1% for ERCOT as a whole. Crypto demand was about 4,600 MW and is highly price responsive ([ERCOT monitor](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

EVs used nearly 14 BkWh in 1H26, up 8% from 2H25 against 13%-24% in recent half-years, as sales fell after federal credits ended Sept. 30, 2025 ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=68224)). Battery EVs were 6% of new light-duty sales in 3Q26, down from 10% a year earlier ([EIA, Oct. 19, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68325)). PJM's 2026 forecast was cut partly on EV updates ([2026 Load Report](https://www.pjm.com/-/media/DotCom/library/reports-notices/load-forecast/2026-load-report.pdf)). [[Heat Pump|Heat pumps]] matter mostly for winter peaks. [[RMI]] finds about half of states have winter headroom, and that in 24 states plus D.C. adoption could help spread fixed costs ([Canary Media, Oct. 28, 2026](https://www.canarymedia.com/articles/heat-pumps/more-heat-pumps-good-for-grid)).

### Mapping from the Turkish market

The Turkish column rests on the [EPİAŞ transparency docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html), the [eptr2 schema](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/eptr2_api_schema.json) and the [Capacity Mechanism Regulation](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf). The mapping is my reading.

| US term | Turkish analog | The difference that matters |
|---|---|---|
| Hourly load ([[Hourly and Daily Balancing Authority Operations Report\|EIA-930]], PJM metered) | Gerçek Zamanlı Tüketim (`rt-cons`) | Same purpose. Turkey has one national series. US series differ by source: PJM's July 2 peak is 162.6 GW at EIA and about 168,000 MW at PJM |
| Operator short-term forecast | Yük Tahmin Planı (`load-plan`) | PJM and MISO publish forecast vintages, while EPTR keeps one version |
| Long-term load forecast | Talep Tahmini (`long-term-demand-forecast`) | Both are annual planning inputs. PJM's also sets an auction quantity, so a forecast revision moves a price |
| Settled load | UEÇM (`uecm`) | Same role for energy. In PJM, capacity and transmission bills depend on a handful of peak hours, not settled energy |
| Capacity ticket, 5CP | No analog | Turkey's capacity budget enters the transmission tariff (Art. 5(3)), so it reaches users as a regulated grid charge. PJM charges by contribution to peak, which rewards peak reduction |
| Reliability requirement | No analog | [[Energy Market Regulatory Authority of Turkey\|EMRA]] sets a yearly budget. PJM sets MW and lets price follow, Turkey sets TL and lets MW follow |
| Load adjustment, Firm and Non-Firm | Not researched here | The closest question for Turkey is who vets a large consumer's connection request before it enters the demand forecast |

## Who Matters

| Player | What they want | Where they stand |
|---|---|---|
| Hyperscalers | Time. They are short time and long cash | [[Google]] asked Texas senators for commitments that "hold existing ratepayers harmless for stranded costs" and warned against retroactive penalties. [[Amazon\|AWS]] backed exit fees and ramp requirements ([POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/)). A customer alliance says tech companies "are willing to pay more than their own costs" ([Latitude, Oct. 29, 2026](https://www.latitudemedia.com/news/are-data-centers-ready-to-pay-double-to-unclog-the-grid/)) |
| AI labs and neoclouds | Compute first, financing next | [[SpaceX]], which acquired [[xAI]], expects at least 10 GW more compute in 2027, and [[Anthropic]] plans $50 billion of its own data centers ([Latitude](https://www.latitudemedia.com/news/cracks-ai-race-for-onsite-gas-power/)). Anthropic's IPO filing lists energy delays as a risk ([Heatmap, Oct. 26, 2026](https://heatmap.news/energy/anthropic-ipo)) |
| Developers | A seat, then a tenant | [[Compass Datacenters\|Compass]] says ghost loads got allocations while real projects were excluded ([POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/)). The [[Data Center Coalition]] had not endorsed [[Bipartisan American Affordability and Jobs Act\|BAAJA]] as of Oct. 29, before it became law ([Latitude](https://www.latitudemedia.com/news/are-data-centers-ready-to-pay-double-to-unclog-the-grid/)) |
| Utilities and transmission owners | [[Rate Base\|Rate base]]. They earn on contracted load and recover it unless the contract fails | [[American Electric Power\|AEP]]: $100 billion plan for 2027-31 and "up to $21 billion of fixed cost offsets for residential customers" ([AEP Q3](https://www.sec.gov/Archives/edgar/data/4904/000000490426000069/a3q20268kpressreleaseex991.htm)). My read: a pipeline figure is partly investor messaging |
| Independent power producers | Scarcity | [[Jefferies]] reads the [[Interim Resource Adequacy Service\|IRAS]] rejection as positive for [[Constellation Energy\|Constellation]], NRG, [[Talen Energy\|Talen]] and [[Vistra]] because capacity prices may stay higher for longer ([Utility Dive, Oct. 12, 2026](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/)) |
| Turbine makers | Order discipline | [[GE Vernova]] is taking reservations for 2032, with about 80% of demand from traditional customers and 20% from data centers ([Utility Dive, Oct. 29, 2026](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/)) |
| [[Regional Transmission Organization\|RTOs]] | Reliability, without touching retail | [[PJM Interconnection\|PJM]] on operational response from data centers: "There is no other solution" ([PJM](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/)) |
| [[Federal Energy Regulatory Commission\|FERC]] | Transmission service as its hook | [[Laura Swett\|Swett]], [[David Rosner\|Rosner]], See, Chang and [[David LaCerte\|LaCerte]] chose six tailored orders over [[US Department of Energy\|DOE]]'s broad jurisdictional claim ([Foley](https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/); [196 FERC ¶ 61,214](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf)) |
| DOE and White House | Speed | The [[Ratepayer Protection Pledge]] has new loads "build, bring, or buy" generation, with 282 utilities, cooperatives and developers and 23 governors as of July ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)). DOE let PJM direct [[Data Center\|data center]] backup generation for the ninth time this year on Oct. 13-14, and PJM has not used it ([PJM](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)) |
| Governors | Bills, in an election year | [[BloombergNEF\|BNEF]] reads Abbott's pause as election-driven ([POWER on BNEF](https://www.powermag.com/texas-audit-could-delay-49-8-gw-of-data-center-load-cost-projects-up-to-15-billion-bnef-warns/)). Shapiro calls his requirements "legally-binding" ([POWER](https://www.powermag.com/shapiro-sets-binding-grid-requirements-in-pennsylvania-targets-data-center-power-costs/)). [[Abigail Spanberger\|Spanberger]] wants a six-year residential [[Rate Freeze\|base rate freeze]] as a condition of [[NextEra Energy\|NextEra]]-[[Dominion Energy\|Dominion]] ([Utility Dive](https://www.utilitydive.com/news/virginia-governor-seeks-6-year-rate-freeze-if-dominion-nextera-merger-is-ap/833478/)) |
| Market monitors | Clean price signals | PJM's wants a [[Load Interconnection Queue\|load queue]] ([Q2 2026 §1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). FERC denied its complaint seeking PJM authority to reject [[Large Load\|large loads]] ([RTO Insider, lead only, Mar. 24, 2026](https://www.rtoinsider.com/128871-ferc-denies-imm-complaint-establish-pjm-authority-reject-large-loads/)). [[Electric Reliability Council of Texas\|ERCOT]]'s says the system can absorb several GW more while keeping reserves near pre-2022 norms ([IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)) |
| State advocates | Evidence behind the forecast | Maryland's [[Consumer Advocate\|People's Counsel]] calls utility requests marked by a "serious lack of uniformity" and sent 16-plus questions on land, financing and duplicates ([OPC, Sept. 28, 2026](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-post-meeting---informational-only--md-opc-questions.pdf)) |
| Local governments | Land, water, noise | 294 local moratoriums and bans passed from January through July 2026, and Ohio has the most ([CRA, pp. 9-11](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20261102/20261102-item-03---charles-river-associates-review-of-data-center-forecast.pdf)) |

Who pays whom:

| Flow | Payer to payee | Latest figure |
|---|---|---|
| Capacity | [[Load-Serving Entity\|LSEs]] to capacity sellers | $16.41 billion for 2028/29, of which the monitor attributes $5.73-$6.27 billion to [[Computational Load\|data center load]] ([monitor](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)) |
| Energy | Load to generators | PJM $72.68/MWh in H1 2026, up 47.7% ([monitor](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)) |
| Long-term contracts | Large customer to generator | Google's 20-year [[Power Purchase Agreement\|PPA]] for AEP's 702 MW Bloom project in Wyoming ([Utility Dive](https://www.utilitydive.com/news/aep-transmission-data-center-earnings/873189/)). NRG's [[Availability Payment\|availability payment]] on a 1.2 GW plant ([POWER](https://www.powermag.com/more-data-center-operators-commit-to-abbotts-texas-standards-as-power-companies-endorse-ercot-batch-framework/)) |
| Study and security | Developer to utility | Flat $100,000 [[Public Utility Commission of Texas\|PUCT]] study fee ([Utility Dive, Sept. 21, 2026](https://www.utilitydive.com/news/texas-puc-adopts-data-center-interconnection-rules/830899/)). About $1.2 billion of collateral under [[Exelon]]'s TSAs ([Exelon Q3](https://www.sec.gov/Archives/edgar/data/1109357/000110935726000092/exc-20261030ex992.htm)) |
| Tariff charges | Customer to utility | 45 of about 55 tariffs directly assign some costs, and 28 assign generation or capacity costs ([LBNL and Brattle](https://eta-publications.lbl.gov/sites/default/files/2026-08/rate_designs_large_loads_2026.08.10.pdf)) |
| Public money | State to generators | [[Texas Energy Fund]]: $3.65 billion to eight projects, 4,994 MW, at 3% for 20 years, as of June 24, 2026 ([POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/)) |
| Queue positions | Developer to developer | NRG's [[Bill Barnes]] describes a secondary market, and Compass says speculators sought about $790 million to front deposits on 15 GW ([POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/)) |
| Unsettled | Large load or zone | PJM transmission owners' plan secures a minimum payment per large load but leaves local upgrades in the zone's shared rate ([RTO Insider, lead only, Nov. 1, 2026](https://www.rtoinsider.com/150118-pjm-transmission-owners-would-lock-in-what-data-center-pays/)) |

## Where the Money Is

| Pool | Size, with date | Who collects | What breaks it |
|---|---|---|---|
| Hyperscaler capex | $203 billion in Q3 2026. [[Amazon]] guides about $220 billion for 2026, [[Meta Platforms\|Meta]] $135-$145 billion | Chips first, then buildings and power | AI revenue. Gartner sees a nearly $5 trillion shortfall against the $8.5 trillion needed by 2030 ([Latitude](https://www.latitudemedia.com/news/the-ai-stock-selloff-hits-clean-energy/)) |
| [[Rate Base\|Utility rate base]] | [[American Electric Power\|AEP]] $100 billion for 2027-31, [[Xcel Energy\|Xcel]] $70 billion over five years ([Utility Dive, lead only](https://www.utilitydive.com/news/xcel-energy-renewables-wind-earnings/873273/)), [[Oncor Electric Delivery\|Oncor]] $47.5 billion through 2030 with none for [[Batch Zero]] load yet ([Utility Dive](https://www.utilitydive.com/news/fate-of-oncors-nearly-300-gw-load-pipeline-unclear-following-texas-data-ce/827303/)) | Regulated shareholders | Rate fights, load that misses, cost of capital. 10-year Treasuries topped 5% in September ([Latitude](https://www.latitudemedia.com/news/the-ai-stock-selloff-hits-clean-energy/)) |
| [[PJM Interconnection\|PJM]] capacity rent | $16.41 billion for 2028/29, $325/MW-day. The 2029/30 cap is $337.83 ([PJM parameters](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf)) | Existing generators | Forecast cuts, collar extensions, state action |
| Existing plants | [[Constellation Energy\|Constellation]]-[[Calpine]] at $985/kW, Jan. 7, 2026 ([monitor §7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)). Brazos Valley at about $1,420/kW ([POWER](https://www.powermag.com/more-data-center-operators-commit-to-abbotts-texas-standards-as-power-companies-endorse-ercot-batch-framework/)) | Sellers, [[Independent Power Producer\|IPPs]] | New entry at about $2,667/kW sets a ceiling (NRG's $3.2 billion for 1.2 GW, my arithmetic) |
| Contracted new build | NRG targets 12%-15% pretax [[Unlevered Internal Rate of Return\|unlevered IRR]] on an [[Availability Payment\|availability payment]], with an [[Investment Grade\|investment-grade]] [[Parent Guarantee\|parent guarantee]] ([POWER](https://www.powermag.com/more-data-center-operators-commit-to-abbotts-texas-standards-as-power-companies-endorse-ercot-batch-framework/)) | Developers | Counterparty credit. [[Volume Risk\|Volume risk]] moves to the customer |
| Turbines | [[GE Vernova]] backlog plus slots 122 GW, firm backlog 64 GW up from 53 ([GEV Q3](https://www.sec.gov/Archives/edgar/data/1996810/000199681026000162/gevpressrelease3q26.htm)). 20-35 MW units at $1,900-$2,500/kW against $400-$500 not long ago ([Latitude](https://www.latitudemedia.com/news/the-new-landscape-for-gas-turbines/)) | OEMs | Small units and reciprocating engines go first if demand falls, per Dora's [[Tony Brough]] |
| Electrical gear | [[Hubbell]] [[Data Center\|data center]] purchases up 80% since 2025 ([Utility Dive, lead only](https://www.utilitydive.com/news/data-center-purchases-of-electrical-equipment-up-80-since-2025-hubbell/873134/)). GE Vernova buying Trench for $9 billion ([Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/)) | Equipment makers | Capex cycle |
| Gas delivery | [[Kinder Morgan]] backlog a record $14.4 billion ([RBN, lead only](https://rbnenergy.com/daily-posts/analyst-insight/q3-2026-earnings-calls-kinder-morgan-signs-data-centers-and-utilities)) | Midstream | Permits, [[Behind-the-Meter Gas Generation\|onsite gas]] failing |
| Distributed capacity | [[Google]]'s [[Voltus]] goal in PJM rose from 100 MW to 1 GW ([Canary, Oct. 22, 2026](https://www.canarymedia.com/articles/virtual-power-plants/google-plans-big-virtual-power-plant-in-energy-strapped-pjm-grid)). Currence sees up to 285 GWh of battery demand by 2035 ([Latitude](https://www.latitudemedia.com/news/report-only-3-of-data-centers-will-shift-power-demand-by-2030/)) | Aggregators, battery makers | Accreditation. [[Federal Energy Regulatory Commission\|FERC]] rejected a 10-year lock on values and delivery outside constrained zones ([Latitude, Oct. 13, 2026](https://www.latitudemedia.com/news/ferc-rejected-pjms-data-center-curtailment-plan-whats-next-for-byoc/)) |

Three observations of my own. First, the supply response decides where the money lands. [[Energy Information Administration|EIA]] has [[PJM Western Hub|PJM West]] at $84.95/MWh for 2026 and [[ERCOT North Hub|ERCOT North]] at $33.68 ([STEO Table 7a](https://www.eia.gov/outlooks/steo/tables/pdf/7atab.pdf)). The [[Federal Reserve Bank of Dallas|Dallas Fed]] finds data centers added about $5/MWh in the Virginia subregion and under $1 in [[Electric Reliability Council of Texas|ERCOT]], despite ERCOT holding the second-most data centers, and credits ERCOT's supply buildout ([Kay et al., Mar. 2026, p. 16](https://www.dallasfed.org/~/media/documents/research/papers/2026/wp2606.pdf)). Second, a forecast cut hurts capacity sellers and helps residential bills, while a utility with contracts barely notices. Third, the private bring-your-own contract is the market's version of what FERC would not impose through [[Interim Resource Adequacy Service|IRAS]]: volume risk to the customer, credit risk to the parent.

## State of Play

All figures are as of Nov. 1, 2026 unless dated otherwise.

### Measured demand and prices

| Metric | Earlier | Latest | Source |
|---|---|---|---|
| [[PJM Interconnection\|PJM]] peak | 160.6 GW, June 23, 2025 | 162.6 GW at [[Hourly and Daily Balancing Authority Operations Report\|EIA-930]], about 168,000 MW at PJM, July 2, 2026 | [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305); [PJM](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/) |
| [[Electric Reliability Council of Texas\|ERCOT]] peak | 85.5 GW, Aug. 20, 2024 | 91.1 GW, July 22, 2026 | [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305) |
| ERCOT weekly average | 70.0 GW, 2023 | 74.5 GW, week ending Aug. 22, 2026 | [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68084) |
| [[Southwest Power Pool\|SPP]] peak | 56.0 GW, Aug. 21, 2023 | 58.0 GW, July 27, 2026 | [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305) |
| US consumption | 4,195 BkWh, 2025 | 4,288 forecast 2026, 4,356 forecast 2027 | [STEO, Oct. 2026](https://www.eia.gov/outlooks/steo/tables/pdf/7atab.pdf) |
| Commercial sales | 1,493 BkWh, 2025 | 1,549 forecast 2026, 1,592 forecast 2027 | same |
| Industrial sales | 1,042 BkWh, 2025 | 1,055 forecast 2026, 1,083 forecast 2027 | same |
| Residential price | 17.3¢/kWh, 2025 | 18.2¢ forecast 2026, 18.7¢ forecast 2027 | [STEO](https://www.eia.gov/outlooks/steo/report/elec_coal_renew.php) |
| [[PJM Western Hub\|PJM West hub]] | $60.09/MWh, 2025 | $84.95 forecast 2026, $79.03 forecast 2027 | [STEO Table 7a](https://www.eia.gov/outlooks/steo/tables/pdf/7atab.pdf) |
| PJM total wholesale cost | $76.16/MWh, H1 2025 | $114.50, H1 2026, of which the monitor attributes $11.11 to data centers in capacity | [monitor](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf) |
| [[Data Center\|Data center]] construction | $49.05 billion annual rate, Aug. 2025 | $84.95 billion, Aug. 2026, up 37% since April | [Census](https://www.census.gov/construction/c30/pdf/privsa.pdf) |
| Manufacturing construction | $209.8 billion, Aug. 2025 | $168.2 billion, Aug. 2026 | same |
| Electric power construction | $127.4 billion, Aug. 2025 | $141.2 billion, Aug. 2026 | same |

[[Midcontinent Independent System Operator|MISO]], [[California Independent System Operator|CAISO]], NYISO and [[ISO New England|ISO-NE]] did not set records this summer ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305)). All-sector retail prices rose 5.3% in nominal terms and 2.6% in real terms in 2025, and investor-owned utilities requested $18 billion of revenue increases that year, the most since the mid-1980s ([LBNL and Brattle, slide 57](https://eta-publications.lbl.gov/sites/default/files/2026-03/retail_price_trends_2026_edition.pdf)).

### Forecasts

| Source, date | Number | Unit |
|---|---|---|
| [[Grid Strategies]], Nov. 2025 | 166 GW, up from 24 GW in 2022. Data centers about 90 GW, and it thinks that overstates by about 25 GW | Five-year peak growth from [[Federal Energy Regulatory Commission\|FERC]] filings ([report](https://gridstrategiesllc.com/wp-content/uploads/Grid-Strategies-National-Load-Growth-Report-2025.pdf)) |
| [[North American Electric Reliability Corporation\|NERC]] LTRA, Jan. 29, 2026 | 224 GW summer, 245 GW winter | Ten-year peak growth ([POWER](https://www.powermag.com/nerc-warns-long-term-grid-reliability-risks-mounting-from-surging-demand-lagging-resources)) |
| PJM, Jan. 14, 2026 | 222,106 MW in 2036, up 65,733 MW | Summer peak ([Load Report](https://www.pjm.com/-/media/DotCom/library/reports-notices/load-forecast/2026-load-report.pdf)) |
| [[PJM Board of Managers\|PJM Board]], July 2026 | [[Large Load\|Large loads]] could grow 70 GW by 2038 | Footprint-wide estimate ([Utility Dive](https://www.utilitydive.com/news/pjm-board-backstop-capacity-auction-data-center-curtailment/826347/)) |
| [[Energy Information Administration\|EIA]] [[Annual Energy Outlook\|AEO2026]], Apr. 8, 2026 | 0.9% to 1.6% a year through 2050 | [[Load Growth\|Demand growth]] ([EIA](https://www.eia.gov/outlooks/aeo/)) |
| [[Lawrence Berkeley National Laboratory\|LBNL]], June 2026 | 649 TWh in 2030, 11.8%, range 9.5-15.3%, 148 GW at 50% utilization | National data centers ([LBNL review, p. 37](https://eta-publications.lbl.gov/sites/default/files/2026-08/lbnl_lllreview_september_2026.pdf)) |
| [[Electric Power Research Institute\|EPRI]], Feb. 2026 | 380-790 TWh in 2030, 9-17% | National data centers ([same, p. 35](https://eta-publications.lbl.gov/sites/default/files/2026-08/lbnl_lllreview_september_2026.pdf)) |
| ERCOT, Apr. 2026 | 208 GW reported, 138 GW adjusted, [[Ascend Analytics\|Ascend]] 120 GW | 2030 peak ([Utility Dive](https://www.utilitydive.com/news/supply-constraints-will-limit-ercot-peak-demand-growth-report/827677/)) |
| [[BloombergNEF\|BNEF]], Aug. 5, 2026 | 253 GW | US data center pipeline ([POWER on BNEF](https://www.powermag.com/texas-audit-could-delay-49-8-gw-of-data-center-load-cost-projects-up-to-15-billion-bnef-warns/)) |
| EEI, Aug. 2026 | More than $1 trillion, more than 68 GW | Publicly announced projects of 20 MW+ ([LBNL review, p. 27](https://eta-publications.lbl.gov/sites/default/files/2026-08/lbnl_lllreview_september_2026.pdf)) |

NERC's 2026 summer assessment says multiple areas revised forecasts downward for the observed pace of large-load completions ([NERC SRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf)). LBNL's 649 TWh at 11.8% implies a 5,500 TWh US total in 2030, well above any EIA path I read, so check the denominator before comparing shares.

### PJM's 2027 forecast cycle, the freshest evidence

Utilities submitted in September. PJM presents its large-[[Long-Term Load Forecast|load forecast]] to its subcommittee in November and publishes in January.

| Year | Demand asked, Sept. 2025 (MW) | Demand asked, Sept. 2026 (MW) | Change | Capacity asked, Sept. 2025 (MW) | Capacity asked, Sept. 2026 (MW) | Change | Implied utilization, Sept. 2026 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2028 | 32,391 | 25,826 | -20.3% | 52,859 | 41,689 | -21.1% | 61.9% |
| 2029 | 45,796 | 37,502 | -18.1% | 68,552 | 58,514 | -14.6% | 64.1% |
| 2030 | 60,117 | 56,472 | -6.1% | 85,871 | 88,351 | +2.9% | 63.9% |
| 2035 | 98,622 | 96,078 | -2.6% | 128,904 | 144,708 | +12.3% | 66.4% |

Sources: PJM's [2026](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2025/20250916/20250916-post-meeting---informational-only---large-load-adjustment-requests.xlsx) and [2027](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-post-meeting---informational-only-capacity-and-demand-requests.xlsx) request workbooks. PJM's note says these come from utilities and "are not Final Large Load Adjustments." Changes and utilization are my arithmetic.

Near-term asks fell while long-term capacity rose, and implied utilization for 2030 dropped from 70.0% to 63.9%, close to [[Dominion Energy|Dominion]]'s measured 63%. The real near-term drop may be larger, because this year's submissions include in-service customers: [[FirstEnergy]] revised its deck "to include existing large load customers in the totals per PJM's request" ([FirstEnergy](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5h---firstenergy.pdf)), and [[Exelon]]'s table includes them ([Exelon, p. 6](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5i---exelon.pdf)). I could not confirm last year's scope.

Behind the totals: Exelon cut its starting capacity from 19 GW to 12 GW and its 2040 demand by about 5 GW on project drop-outs, and BGE and Pepco requests went to zero. [[American Electric Power|AEP]] moved to signed ESAs or letters only. Dominion left 19 GW of engineering letters out. [[PPL Corporation|PPL]]'s 2030 capacity is 54% letters. For 2030 demand, the Dominion zone asks 15.4 GW, AEP 14.1 GW, PPL 12.8 GW and [[Commonwealth Edison|ComEd]] 4.4 GW.

CRA's independent forecast, in a deck posted for the Nov. 2 subcommittee meeting and open to change there:

| Case | 2030 | 2047 |
|---|---:|---:|
| Utility demand requests | 56.5 GW | |
| CRA soft supply constraint (reconciled top-down and bottom-up) | 30 GW | 82 GW |
| CRA [[Supply-Constrained Load Forecast\|hard supply constraint]] ([[One-Day-in-Ten-Years Criterion\|1-in-10]] reliability binding) | About 18.5 GW, my subtraction of its 11.5 GW gap | |
| Low AI adoption | Similar through 2031 | 62 GW |
| Constrained power | Similar through 2031 | 52.2 GW |

Source: [CRA, pp. 14-15, 19-22, 25](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20261102/20261102-item-03---charles-river-associates-review-of-data-center-forecast.pdf). The headline: "Absent faster supply additions, PJM could face a ~11.5 GW shortfall by 2030." CRA finds power is the single most important factor in long-term growth, and that constraints limit load servable at 1-in-10 through 2033. It removes projects without firm contracts or in active local moratorium areas, and weights its pipeline view heavily at first and its national demand view later. The series are not like for like, since CRA covers data centers only. I could read the deck's text but not its charts.

December's auction will not use any of this. It runs on the January 2026 forecast, with an [[Regional Transmission Organization|RTO]] [[Load Adjustment|load adjustment]] of 22,300 MW for 2029/30 ([PJM parameters](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx), carried from the capacity notes), a forecast peak of 171,916 MW and a [[Reliability Requirement|reliability requirement]] of 158,712 MW ([PJM parameters report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf)). Maryland's [[Consumer Advocate|People's Counsel]] has already argued the target may exceed need once the 2027 forecast lands ([OPC letter, Aug. 28, 2026](https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260828-md-office-of-peoples-counsel-letter-re-base-residual-auction-for-20292030.pdf)).

### FERC and federal

| Item | Status | Source |
|---|---|---|
| [[Large Load Interconnection Rulemaking\|RM26-4]] ([[US Department of Energy\|DOE]]'s Oct. 23, 2025 directive) | No final rule found. Unified Agenda lists next action undetermined | [Unified Agenda, Aug. 14, 2026](https://www.govinfo.gov/content/pkg/FR-2026-08-14/html/2026-16616.htm) |
| [[Large Load Show-Cause Orders\|Show-cause orders]], June 18, 2026 | Six RTOs, 200 million people, change no tariff yet. Five reform categories, with 60-90 day study timelines and three new transmission services | [Foley](https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/); [RMI](https://rmi.org/resources/understanding-fercs-large-load-orders/) |
| Suggested large-load definition | New commercial or industrial customer, single site, 50 MW or more, above 69 kV, not co-located | [196 FERC ¶ 61,214](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf) |
| PJM (EL26-67) | [[Abeyance]] Aug. 14. Responses Nov. 16, answers Dec. 16. A [[Federal Power Act Section 205\|section 205]] filing by Nov. 16 suspends the duty to respond | [196 FERC ¶ 61,214](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf) |
| ISO-NE (EL26-72) | Same dates, by order of Aug. 14 | [196 FERC ¶ 61,132](https://www.iso-ne.com/static-assets/documents/100038/el26-72-000_abeyance.pdf) |
| MISO (EL26-70) | A July states-group slide lists Nov. 17 if abeyance was granted. Not confirmed | [OMS slide via NASUCA](https://www.nasuca.org/wp-content/uploads/2026/03/Item-6_Show-Cause-Discussion-DeBleeckere.pdf) |
| SPP, NYISO, CAISO | SPP says it is 90% compliant. New York's transmission owners will file separately. CAISO's board approved a proposal Oct. 28. Dates not confirmed | [[RTO Insider]], lead only: [SPP](https://www.rtoinsider.com/149647-spp-confident-compliance-with-ferc-show-cause/), [NY](https://www.rtoinsider.com/149238-nytos-separately-file-large-load-proposal-ferc/), [CAISO](https://www.rtoinsider.com/149821-caiso-board-approves-large-loads-proposal/) |
| PJM [[Co-Location\|co-location]] | Dec. 18, 2025 order required three new services: [[Interim Network Integration Transmission Service\|Interim NITS]], [[Non-Firm Transmission Service\|Non-Firm Contract Demand]] and Firm [[Contract Demand]]. Compliance accepted in part Apr. 16, 2026 | [RMI](https://rmi.org/resources/understanding-fercs-large-load-orders/); [FERC ER26-1088](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/8694/20260416-er26-1088-000.pdf) |
| [[Interim Resource Adequacy Service\|IRAS]], Oct. 9, 2026 | Rejected with [[Bring Your Own New Capacity\|BYONC]] and the demand-curve exclusion. Definition and registry accepted effective Oct. 12, compliance filing in 30 days. FERC suggested a voluntary non-firm service for a refiling | [197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf); [Latitude](https://www.latitudemedia.com/news/ferc-rejected-pjms-data-center-curtailment-plan-whats-next-for-byoc/) |
| Non-RTO | FERC approved [[Duke Energy Carolinas]]' measures for loads of 100 MW or more on Oct. 9, 4-1, with security and shortfall payments | [Utility Dive, Oct. 13, 2026](https://www.utilitydive.com/news/ferc-duke-energy-large-load-tariff-nitsa/832847/) |
| NERC standards | Board adopted [[NERC Standard CLO-001-1\|CLO-001-1]], -002-1 and -003-1 on Oct. 26. Filing at FERC is due by Dec. 31. No minimum [[Ride-Through\|ride-through]] requirement | [Utility Dive, Oct. 27, 2026](https://www.utilitydive.com/news/reliability-standards-ai-data-centers-crypto-miners-pass-final-nerc-ba/833094/); [POWER](https://www.powermag.com/nerc-reliability-standards-for-data-centers-and-crypto-loads-pass-final-ballot-advance-to-board-review/) |

Congress produced two different bills. The [[Ratepayer Protection Act]] (H.R. 9340) would make states consider a federal standard that charges large customers for the upgrades needed to serve them. It passed the House 417-3 on Sept. 16 ([NACo](https://www.naco.org/news/us-house-passes-ratepayer-protection-act)) and failed 57-43 on a Senate procedural vote on Sept. 30, with Democrats calling it optional ([AP via KSAT](https://www.ksat.com/news/politics/2026/09/30/data-center-bill-falls-short-in-senate-as-lawmakers-take-final-votes-before-the-midterms/)). The [[Bipartisan American Affordability and Jobs Act]] (BAAJA) became law on Dec. 3, 2026, as Public Law 119-155 ([National Archives](https://www.archives.gov/federal-register/laws/current.html)). By Mar. 3, 2027 FERC must revise its 1994 transmission pricing policy and propose a rule, so that data center customers pay the embedded cost and a reasonable assessment of the incremental cost (§ 2107(a)(3)). The bill was reported at 20 MW and up, but this section has no MW threshold: FERC is to define the [[Eligible Customer|eligible customer]] (§ 2107(a)(2)(F)). States may charge more than the incremental cost and treat data centers less favorably than other large loads, and cost recovery continues after an early exit (§ 2107(b)) ([enrolled text](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm)). [[Corporate Energy Buyers Association|CEBA]] and the [[Electricity Customer Alliance]] had endorsed the bill ([Latitude, Oct. 29, 2026](https://www.latitudemedia.com/news/are-data-centers-ready-to-pay-double-to-unclog-the-grid/)). My read: BAAJA's cost language is, in effect, [[Energy Systems Integration Group|ESIG]]'s "and" pricing.

### PJM

The amended backstop was announced Oct. 29 and filed Nov. 9 as ER27-454 ([PJM answer, p. 1](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf)), aiming to launch Mar. 1, 2027, with costs allocated on Large Load growth from the actual 2026 summer peak to the 2028/29 forecast ([PJM](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/)). FERC had [[Rate Suspension|accepted and suspended]] the first version to Feb. 28, 2027, subject to refund ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)). The [[Expedited Interconnection Track]] accepted its first three projects, more than 2,100 MW for mid-2029 ([PJM, Oct. 8, 2026](https://insidelines.pjm.com/pjm-accepts-first-expedited-interconnection-track-projects/)). [[Demand Response|Demand response]] ran on nine days in 2026, and 15 days across 2025-26 against eight in 2015-24 ([PJM](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)). After the IRAS rejection, PJM said it is reviewing how to meet FERC's requirements, and [[Jefferies]] expects any revival to be state-led, with Ohio and Pennsylvania the states to watch ([Utility Dive](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/)).

### ERCOT and Texas

Abbott's [[Texas Data Center Study Pause|Aug. 3 letter]] requires an audit of data centers advancing through [[Interconnection|interconnection]], and those that fail "must be denied connection" ([POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/)). It asks for data on grid and water use, public money, [[Behind-the-Meter Generation|onsite generation]], community impact and ownership ([Texas Tribune](https://www.texastribune.org/2026/08/03/texas-data-center-project-audit-greg-abbott/)). ERCOT suspended its Aug. 7 classification notices and the [[Public Utility Commission of Texas|PUCT]] granted three good cause exceptions on Aug. 20 ([Global Data Center Hub](https://www.globaldatacenterhub.com/p/ercot-data-center-interconnection-pause-docket-59220)). The audit covers about 300 data centers of 75 MW and up, with a community impact review for sites of 25 MW and up. An April snapshot showed about 157 medium data center and crypto sites at almost 8,800 MW. ERCOT aims to file Dec. 10 and has said, "We will not have the study done by April 9, 2027" ([Utility Dive, Aug. 21, 2026](https://utilitydive.com/news/ercot-texas-puc-data-center-audit/828472)). It conditionally classified 362 requests by Sept. 14. RTO Insider reported on Sept. 23 that Abbott had "further tightened his de facto moratorium" ([lead only](https://www.rtoinsider.com/146155-abbott-puts-halt-more-approvals-large-loads/)), and I could not read what changed.

The PUCT adopted [[Large Load Interconnection|large-load interconnection]] standards on Sept. 18, softer than proposed: a flat $100,000 study fee, no non-refundable $50,000/MW fee, a 24-month rather than six-month slip before non-utilized capacity is reported, and return of security net of amounts owed within 60 days ([Utility Dive, Sept. 21, 2026](https://www.utilitydive.com/news/texas-puc-adopts-data-center-interconnection-rules/830899/)). [[Texas Senate Bill 6|SB 6]] implementation is due Dec. 31. On supply, Lt. Gov. Patrick and several senators urged denial of [[Permian Basin|Permian]] [[765-Kilovolt Transmission|765-kV]] lines after a 15-hour hearing ([Utility Dive](https://www.utilitydive.com/news/fate-of-oncors-nearly-300-gw-load-pipeline-unclear-following-texas-data-ce/827303/)), and RTO Insider reports two of three approved ([lead only](https://www.rtoinsider.com/143214-ercot-completes-batch-zero-condition-classification/)). The Legislature returns in January 2027.

### Other regions and states

SPP's [[High Impact Large Load|HILL]] and HILLGA were accepted in January 2026, and [[Conditional High Impact Large Load Service|CHILLS]], non-firm service for up to seven years, was approved in June ([Orrick](https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies)). FERC found MISO's zero-injection generation plan incomplete ([RTO Insider, lead only, Oct. 13, 2026](https://www.rtoinsider.com/147967-ferc-miso-zero-inject-gen-plan-large-loads-incomplete/)), and MISO seeks a 120-day study for loads above 200 MW plus same-zone generation, asking for a decision by Dec. 2 ([Utility Dive, Oct. 5, 2026](https://www.utilitydive.com/news/miso-large-load-generation-study-lars-ferc/832114/)). [[Ameren Missouri]] expects 30% more load within four years ([RTO Insider, lead only, Nov. 1, 2026](https://www.rtoinsider.com/150272-ameren-mo-exec-advises-responsible-growth/)).

New York's Executive Order 62 of July 14 is the only statewide moratorium, on hyperscale sites of 50 MW or more ([POWER on BNEF](https://www.powermag.com/texas-audit-could-delay-49-8-gw-of-data-center-load-cost-projects-up-to-15-billion-bnef-warns/)). Pennsylvania's [[Pennsylvania Executive Order 2026-05|EO 2026-05]] of Aug. 18 applies above 25 MW and presses the [[Public Utility Commission|PUC]] to curtail data centers first unless they secure incremental capacity ([POWER](https://www.powermag.com/shapiro-sets-binding-grid-requirements-in-pennsylvania-targets-data-center-power-costs/)). Virginia's [[Virginia Executive Order 22|EO 22]] in September removes by-right approval above 25 MW, and Illinois paused new tax agreements ([CRA, p. 9](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20261102/20261102-item-03---charles-river-associates-review-of-data-center-forecast.pdf)). Florida's [[Florida Senate Bill 484|SB 484]] bars shifting costs to small customers for sites of 50 MW or more from July 1 ([POWER on BNEF](https://www.powermag.com/texas-audit-could-delay-49-8-gw-of-data-center-load-cost-projects-up-to-15-billion-bnef-warns/)). Thirteen states had introduced statewide moratorium proposals by June ([CRA, p. 9](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20261102/20261102-item-03---charles-river-associates-review-of-data-center-forecast.pdf)). [[Halcyon]]'s tracker held 264 tariff filings at Aug. 17 ([Utility Dive](https://www.utilitydive.com/news/large-load-tariffs-lbnl-brattle/829796/)).

### Companies

| Company | Q3 2026 capex | Year earlier | Marker |
|---|---:|---:|---|
| [[Amazon]] | $77.26 billion | $35.10 billion | "approximately $220 billion" for 2026, trailing FCF -$42.4 billion |
| [[Google\|Alphabet]] | $51.36 billion | $23.95 billion | Q3 FCF -$9.07 billion |
| [[Microsoft]] | $39.37 billion, fiscal Q1 2027 | $19.39 billion | Excludes finance leases |
| [[Meta Platforms\|Meta]] | $34.91 billion, includes finance-lease principal | Not captured | 2026 guide $135-$145 billion |

Definitions differ. The three with year-ago figures rose 2.1 times. Sources are the releases linked in the Short Version.

| Utility | Latest | Source |
|---|---|---|
| AEP | 84 GW incremental contracted load by 2031, 15 GW new in Q3, led by a 10.4 GW [[SB Energy]] site in Ohio | [Utility Dive](https://www.utilitydive.com/news/aep-transmission-data-center-earnings/873189/) |
| Dominion | 53.8 GW under contract as of July, 4.8 GW billed in August | [Dominion](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5ai---dominion_energy.pdf) |
| Exelon | About 11 GW high probability, about 45% under TSAs with about $1.2 billion of collateral | [Exelon Q3](https://www.sec.gov/Archives/edgar/data/1109357/000110935726000092/exc-20261030ex992.htm) |
| FirstEnergy | About 8 GW contracted, 19 GW pipeline, 117 GW in studies. Utility Dive reports 26 GW where the slide says 27 | [FE Q3](https://www.sec.gov/Archives/edgar/data/1031296/000103129626000142/ex992-3q26festrategicand.htm) |
| [[Oncor Electric Delivery\|Oncor]] | 298 GW requests, 44 GW in [[Batch Zero]] | [Utility Dive](https://www.utilitydive.com/news/fate-of-oncors-nearly-300-gw-load-pipeline-unclear-following-texas-data-ce/827303/) |
| [[NextEra Energy\|NextEra]]-Dominion | Shareholders approved Sept. 3. The merger would hold more than 130 GW of large-load pipeline | [NextEra Q3](https://www.sec.gov/Archives/edgar/data/753308/000075330826000077/neeq32026exhibit99.htm); [Utility Dive](https://www.utilitydive.com/news/nextera-dominion-merger-would-create-worlds-largest-regulated-electric-ut/820457/) |

### What this guide could not confirm

WebSearch ran out during this work, so late checks came from direct fetches. ferc.gov, ercot.com, the PUCT, esig.energy and escholarship.org returned 403, SEC exhibits returned 403 on a recheck after the research pass, and the ERCOT monitor's server refused connections at the end. So FERC orders come from PJM-hosted copies, ERCOT facts rest on law firms and Utility Dive, ESIG's report comes through [[American Public Power Association|APPA]]'s summary, and LBNL's 2025 Update comes through LBNL's own literature review. SEC figures and ERCOT monitor page references are carried from the research notes.

Open items: what Abbott changed in September; the adopted text of [[16 TAC §25.194]]; the PUCT order on [[Four Coincident Peak|12CP]] ([T&D World](https://www.tdworld.com/policy/news/55426106/puct-enacts-new-ercot-large-load-transmission-cost-rules-raising-btm-flexibility-concerns-ahead-2028-demand-surge) reports its adoption on 2026-12-17; no official text was found on ercot.com on 2026-12-28); audit status after Sept. 14; show-cause dates for MISO, SPP, NYISO and CAISO; what PJM will file Nov. 16; how each utility assigns the Load Adjustment [[Peak Load Contribution|OPL]]; whether the 2026 and 2027 request workbooks share a scope; and CRA's chart values, including its comparison with PJM's 2026 forecast. Q3 results from Southern, [[Entergy]], [[Duke Energy|Duke]], [[Vistra]], [[Constellation Energy|Constellation]], NRG and [[Talen Energy|Talen]] were not read. I found no measured national figure for data center consumption after 2024, no measured fleet [[Load Factor|load factor]], and no independent audit of the project databases.

## Live Debates

### Is the load real?

Skeptics have the forecast evidence. Utilities' near-term asks to [[PJM Interconnection|PJM]] fell about 20% in a year. [[Exelon]]'s high-probability capacity fell from 19 GW to 12 GW on project drop-outs and tighter inclusion rules. [[Grid Strategies]] thinks utility forecasts overstate data centers by about 25 GW, with analysts seeing not much more than 65 GW through 2030 ([Grid Strategies, Nov. 2025](https://gridstrategiesllc.com/wp-content/uploads/Grid-Strategies-National-Load-Growth-Report-2025.pdf)). Koomey and [[GridLab]] blame duplicate requests in part ([LBNL review, p. 36](https://eta-publications.lbl.gov/sites/default/files/2026-08/lbnl_lllreview_september_2026.pdf)). [[Pacific Gas and Electric|PG&E]]'s completions lag its applications ([RTO Insider, lead only](https://www.rtoinsider.com/149914-pge-data-center-applications-increase-completed-projects-not-as-substantial/)). Gartner's revenue gap is the macro version, reported secondhand.

Believers have the construction evidence. [[US Census Bureau|Census]] spending is up 73% in a year and 37% in four months. Four companies doubled capex. [[Dominion Energy|Dominion]]'s billed load has compounded about 20% a year since 2013 and [[American Electric Power|AEP]]'s data processing demand is up about 13 times since 2022. [[SemiAnalysis]] tracks 6,000+ sites and forecasts +38 GW of US [[IT Load|IT capacity]] in 2027, 22 GW of it under vertical construction ([SemiAnalysis, Sept. 15, 2026](https://newsletter.semianalysis.com/p/everyone-says-datacenter-moratoriums)). It sells that model, and Grid Strategies' report has a sponsor ([project page](https://gridstrategiesllc.com/project/load-growth-forecast/)).

My read: it is a unit and timing dispute. [[Lawrence Berkeley National Laboratory|LBNL]]'s path adds about 52 GW of average load from 2024 to 2030, assuming 2024 at about 4.5% of consumption. At an 80-90% [[Load Factor|load factor]] that is 58-66 GW of peak, close to the analysts' 65 GW. Then SemiAnalysis's 38 GW of IT × 1.25 [[Power Usage Effectiveness|PUE]] × 50% utilization is about 24 GW of average load, 2.7 times the 8.7 GW a year LBNL needs. So if SemiAnalysis is right about 2027 and the pace holds, LBNL is too low. If energization lags construction, as the utilities' ramps suggest, they can both be right for a while. The evidence favors believers on construction through 2027 and skeptics on any forecast for 2030 and beyond. CRA adds a third position that I find the most useful: the demand may be there and the power may not, with 11.5 GW unservable at [[One-Day-in-Ten-Years Criterion|1-in-10]] by 2030.

### Do data centers raise everyone else's bills?

Yes: PJM's monitor counts $29.37 billion over four auctions and $11.11/MWh of H1 2026 wholesale cost, excluding any energy or transmission effect. The [[Federal Reserve Bank of Dallas|Dallas Fed]]'s dispatch model finds data centers raised wholesale prices 2-6% nationally, more than 10% in the Virginia subregion, and that proposed construction could lift them 20-50% by 2028 ([Kay et al., Mar. 2026](https://www.dallasfed.org/~/media/documents/research/papers/2026/wp2606.pdf)).

No: [[Electric Power Research Institute|EPRI]]'s instrumental-variables study, using the 1947 Interstate plan as its instrument, finds residential rates fell about 0.4% for each 10% more [[Data Center|data center]] capacity, or about 6% for the average customer from 2019 to 2024 ([Watten et al.](https://arxiv.org/pdf/2606.19777)). LBNL and [[The Brattle Group|Brattle]] find the highest-growth states saw real price declines of over 1¢/kWh from 2019 to 2025, and data center presence does not change that ([slides 47-48](https://eta-publications.lbl.gov/sites/default/files/2026-03/retail_price_trends_2026_edition.pdf)). Georgia's [[Public Utility Commission|PSC]] conditioned approval on $8.50 a month of downward pressure on residential bills for 2029-31 (same deck, slide 54), and AEP claims up to $21 billion of offsets.

My read: these do not conflict. The retrospective work covers years with [[System Headroom|headroom]] and cheap incremental supply, and EPRI warns that supply constraints "could reverse the effect." LBNL says past need not be prelude. PJM is the case where headroom ran out. [[Energy Systems Integration Group|ESIG]]'s table gives the rule, and headroom is the state variable. Going forward, I would assume no headroom in PJM and treat utility bill-savings claims as forecasts. EPRI is utility-funded, E3's study was paid for by a data center firm, and PJM's monitor is a party in this fight, so weigh each accordingly. ESIG's task force, which included regulators, utilities and consumer advocates, is the broadest-based source here.

### Who has jurisdiction?

For federal reach: [[US Department of Energy|DOE]]'s ANOPR made a broad claim, and PJM argued it was only directing electric distributors. For state reach: [[Federal Energy Regulatory Commission|FERC]] said [[Interim Resource Adequacy Service|IRAS]] "appear[s] to present an impermissible intrusion on retail rate [[Frequency Regulation|regulation]]," recognized "a shared regulatory challenge," and strongly encouraged states to designate who gets curtailed ([197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf); [Utility Dive](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/)). [[David Rosner|Commissioner Rosner]] warned that excluding IRAS load could produce a market "signaling that PJM has more than enough capacity while the region sheds thousands of megawatts of demand." FERC's October actions suggest a line: [[Collateral Requirement|financial security]] at the transmission level is fine ([[Duke Energy|Duke]]), and telling retail customers who drops is not (IRAS). My read is that this leaves PJM able to count a shortfall but unable to say whose retail load carries it, so state tariffs will decide.

### Queue, curtail, or bring your own?

Queue: PJM's monitor wants new [[Large Load|large loads]] to wait for capacity, with an expedited path for those bringing new local generation ([Q2 2026 §1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). PJM's Board declined in January ([Board letter, Jan. 16, 2026](https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260116-pjm-board-letter-re-results-of-the-cifp-process-large-load-additions.pdf)). [[Electric Reliability Council of Texas|ERCOT]]'s monitor proposes a [[Resource Adequacy|resource adequacy]] constraint on [[Large Load Interconnection|load interconnection]] ([IMM, p. 19](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). Curtail: Pennsylvania wants data centers cut first unless they secure incremental capacity, and CRA's hard case treats curtailable load with backup as off the peak, though it notes the rules are undefined. Texas co-ops warn that one-in-ten planning does not fit loads designed to be curtailed more often ([POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/)). Bring your own: NRG wants a "carrot, not a mandate." Consumer advocates reply that only about 80 of 397 surveyed PJM supply projects claim to reach operation by 2028/29 ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)), so there may be little new capacity to bring. My read: FERC's voluntary non-firm suggestion plus state curtailment tariffs is the path of least legal resistance, and Mary Yang's warning that developers are starting to look at other regions is the risk ([Latitude](https://www.latitudemedia.com/news/ferc-rejected-pjms-data-center-curtailment-plan-whats-next-for-byoc/)).

### Is data center flexibility real?

For: Norris et al. find 76 GW of new load fits at 0.25% annual curtailment, 98 GW at 0.5% ([Duke, Feb. 2025](https://nicholasinstitute.duke.edu/sites/default/files/publications/rethinking-load-growth.pdf)). A 2026 Duke study puts decade savings at $40-$150 billion and finds [[Spatial Flexibility|spatial flexibility]] worth more than temporal ([LBNL review, p. 31](https://eta-publications.lbl.gov/sites/default/files/2026-08/lbnl_lllreview_september_2026.pdf)). PJM is testing compute flexibility with [[Emerald AI]]. Against: Ember estimates about 3% of global capacity can shift load by 2030, with 87% running cloud and inference, and a US peak reduction of 0.1-0.6% ([Latitude on Ember](https://www.latitudemedia.com/news/report-only-3-of-data-centers-will-shift-power-demand-by-2030/)). Dominion calls its market "mainly cloud/[[AI Inference Workload|AI inference]]." My read: "flexibility" mixes compute shifting, [[Behind-the-Meter Generation|onsite generation]], batteries and third-party VPPs. Ember's 3% measures only the first. Norris's result only needs curtailment from any source, and Ember itself finds onsite generation does far more: 2.7 GW against 0.55 GW of relief at two Texas sites.

### Onsite gas: bridge, destination or bubble?

Scale: about 2 GW runs off-grid, with 90 GW announced ([Haas](https://energyathaas.wordpress.com/2026/10/05/buying-time-burning-gas/)). [[Cleanview]] says 110 GW is underway ([Latitude](https://www.latitudemedia.com/news/cracks-ai-race-for-onsite-gas-power/)), and SemiAnalysis counts 75 GW of firm orders and about 3 GW of operating IT capacity by year-end ([SemiAnalysis, Sept. 10, 2026](https://newsletter.semianalysis.com/p/what-is-so-hard-about-behind-the)). Against: [[Intersect Power|Intersect]]'s Sheldon Kimber says the pipeline is crowded "largely with trash," and cracked turbines and long diesel runs are reported at flagship sites ([Latitude](https://www.latitudemedia.com/news/cracks-ai-race-for-onsite-gas-power/)). Fowlie argues the race overvalues speed socially and that small units burn gas all year ([Haas](https://energyathaas.wordpress.com/2026/10/05/buying-time-burning-gas/)). Grid Strategies finds grid connection remains large loads' preferred long-term choice ([LBNL review, p. 11](https://eta-publications.lbl.gov/sites/default/files/2026-08/lbnl_lllreview_september_2026.pdf)). OEMs stay "leery of a potential AI bubble burst" ([Latitude Catalyst](https://www.latitudemedia.com/news/the-new-landscape-for-gas-turbines/)). My read: a bridge for those who can finance it. Equipment sets the ceiling, since GE at about 30 GW a year and Siemens at about 23 GW by 2030 serve the whole world.

### Does money filter speculation?

NRG's [[Bill Barnes]] says of Texas that the assumption was financial requirements would clear free options, "and that is not what has happened." "The people with the most money are the ones that won" ([POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/)). Exelon's experience runs the other way: requiring TSAs and [[Letter of Credit|letters of credit]] took 7 GW off its list. My read: the size of the deposit matters. ERCOT's $50,000/MW is one-thirtieth of [[Dominion Rate Schedule GS-5|GS-5]]'s collateral, and [[Compass Datacenters|Compass]]'s account of $790 million for 15 GW is $52,700/MW, which says that was the going price of a seat. Exelon's roughly $240-$300/kW is about five times that. Screens work when they are large enough to hurt.

### Are moratoria material?

[[BloombergNEF|BNEF]] sees 49.8 GW exposed in ERCOT, almost 20% of the US pipeline ([POWER on BNEF](https://www.powermag.com/texas-audit-could-delay-49-8-gw-of-data-center-load-cost-projects-up-to-15-billion-bnef-warns/)), and [[Heatmap]] counts more than $260 billion of proposed data centers canceled this year after opposition ([Heatmap, Oct. 26, 2026](https://heatmap.news/daily/data-center-polling-october-2026)). SemiAnalysis estimates only about 2.3 GW genuinely delayed ([Sept. 15, 2026](https://newsletter.semianalysis.com/p/everyone-says-datacenter-moratoriums)). These measure different things: exposure in a queue against project-level delay. CRA now strips projects in active local moratorium areas from its PJM pipeline, which turns local politics into a forecast input. Ohio has 80 pipeline projects and 94 local moratoriums and bans since 2022, and Virginia has 196 projects and 5 ([CRA, p. 11](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20261102/20261102-item-03---charles-river-associates-review-of-data-center-forecast.pdf)). Polling: 71% oppose a nearby data center in Heatmap's October wave, down from 75% ([Heatmap](https://heatmap.news/daily/data-center-polling-october-2026)). Politico has half opposing one within three miles, up from 28% in January ([Latitude](https://www.latitudemedia.com/news/are-data-centers-ready-to-pay-double-to-unclog-the-grid/)). The wording differs, so the two series are not comparable.

### Should ERCOT keep 4CP?

ERCOT's monitor has wanted a transition away from [[Four Coincident Peak|4CP]] for a decade and says it weakens [[Scarcity Pricing|scarcity pricing]] and is being gamed ([IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). Abbott wants data centers to pay all their infrastructure costs ([letter, June 10, 2026](https://gov.texas.gov/uploads/files/press/Thomas_Gleeson_Pablo_Vegas_Data_Centers_Directive_Letter_to_PUC_ERCOT_FINAL.pdf)). [T&D World](https://www.tdworld.com/policy/news/55426106/puct-enacts-new-ercot-large-load-transmission-cost-rules-raising-btm-flexibility-concerns-ahead-2028-demand-surge) reports that the [[Public Utility Commission of Texas|PUCT]] adopted 12CP on 2026-12-17; no official text was found on ercot.com on 2026-12-28 and the PUCT order was not read. I did not find the opposing case from industrial 4CP participants, which is a gap in this guide and not evidence that the case is weak.

### Are load trips a load problem or a grid problem?

PJM wants enforceable [[Ride-Through|ride-through]] for new and existing large loads ([PJM](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/)). A data center power designer argues the industry should write the settings itself ([POWER commentary](https://www.powermag.com/3-gw-off-pjm-again-what-nercs-2024-investigation-already-told-us/)). [[North American Electric Reliability Corporation|NERC]]'s first standards cover data, protection coordination and modeling and leave performance requirements for later.

## What Practitioners Watch

The strongest signals measure conversion. If I had to pick five gauges:

1. [[PJM Interconnection|PJM]]'s November large-[[Long-Term Load Forecast|load forecast]] and January report, against the 22,300 MW used for 2029/30 and CRA's 30 GW. A cut is the most market-moving single event in this pillar, since it feeds the demand curve, the backstop target and every political argument above.
2. Contract-backed GW: [[Exelon]]'s [[Transmission Security Agreement|TSA]] and letter-of-credit figure, [[American Electric Power|AEP]]'s share of [[Minimum Billing Demand|take-or-pay]] ESAs, [[Dominion Energy|Dominion]]'s firm split.
3. [[GE Vernova]]'s firm backlog against slot reservations. Firm rose 21% in Q3 while slots fell from 63 to 58 GW, which is what commitment hardening looks like.
4. [[US Census Bureau|Census]]'s monthly [[Data Center|data center]] line.
5. Hyperscaler free cash flow, which shows when the demand [[Signal Energy|signal]] becomes a financing problem.

| Data | Frequency | What to read |
|---|---|---|
| [EIA-930](https://www.eia.gov/todayinenergy/detail.php?id=68305) | Hourly | Load by [[Balancing Authority\|balancing authority]], as-is and subject to revision |
| [STEO Tables 7a-7c](https://www.eia.gov/outlooks/steo/report/elec_coal_renew.php) | Monthly | Commercial and industrial sales, regional prices |
| [Census C30](https://www.census.gov/construction/c30/pdf/privsa.pdf) | Monthly | Data center, manufacturing, power |
| [PJM Load Analysis Subcommittee](https://www.pjm.com/committees-and-groups/subcommittees/las) | Each meeting | Utility decks, request workbooks, CRA. The best free source in this pillar |
| [PJM Load Report](https://www.pjm.com/-/media/DotCom/library/reports-notices/load-forecast/2026-load-report.pdf) | January | Tables B-9 and B-9b for adjustments |
| [[Five Coincident Peak\|5CP]] and capacity tickets | Mid-October, Dec. 31 | Who owes what for the next [[Delivery Year\|delivery year]] |
| Utility earnings | Quarterly | Weather-adjusted sales, contracted against pipeline |
| [Grid Strategies](https://gridstrategiesllc.com/project/load-growth-forecast/) and [NERC assessments](https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf) | Annual, seasonal | National aggregates and revisions by vintage |
| [Halcyon, via LBNL and Brattle](https://www.utilitydive.com/news/large-load-tariffs-lbnl-brattle/829796/) | Periodic | Tariff counts and terms |
| [ERCOT monitor](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) | Annual | Adjusted forecast, [[Four Coincident Peak\|4CP]] response, large-load scenarios |

| Date | Event | Source |
|---|---|---|
| Nov. 2, 2026 | PJM subcommittee hears CRA. Further meetings Nov. 6 and 24 | [CRA](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20261102/20261102-item-03---charles-river-associates-review-of-data-center-forecast.pdf); [LAS minutes](https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-minutes.pdf) |
| Nov. 3 | Midterms, with Abbott and Shapiro on the ballot | [POWER on BNEF](https://www.powermag.com/texas-audit-could-delay-49-8-gw-of-data-center-load-cost-projects-up-to-15-billion-bnef-warns/) |
| Nov. 5 | [[Public Utility Commission of Texas\|PUCT]] open meeting | [ERCOT calendar](https://www.ercot.com/calendar/11052026-PUCT-Meeting) |
| About Nov. 9 | PJM registry compliance filing, 30 days from Oct. 9 (my count) | [197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf) |
| Nov. 9 | Senate vote on [[Bipartisan American Affordability and Jobs Act\|BAAJA]] (scheduled) | [Latitude](https://www.latitudemedia.com/news/are-data-centers-ready-to-pay-double-to-unclog-the-grid/) |
| Nov. 10 | Next [[Short-Term Energy Outlook\|STEO]] | [EIA](https://www.eia.gov/outlooks/steo/report/elec_coal_renew.php) |
| Nov. 16 | PJM and [[ISO New England\|ISO-NE]] show-cause responses or [[Federal Power Act Section 205\|section 205]] filings | [196 FERC ¶ 61,214](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf); [196 FERC ¶ 61,132](https://www.iso-ne.com/static-assets/documents/100038/el26-72-000_abeyance.pdf) |
| Nov.-Dec. | PJM final large-load adjustments for the 2027 forecast | [Manual 19](https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf) |
| Dec. 2 | [[Midcontinent Independent System Operator\|MISO]]'s requested [[Federal Energy Regulatory Commission\|FERC]] decision | [Utility Dive](https://www.utilitydive.com/news/miso-large-load-generation-study-lars-ferc/832114/) |
| Dec. 3 | BAAJA approved as Public Law 119-155 | [National Archives](https://www.archives.gov/federal-register/laws/current.html) |
| Dec. 9-15 | PJM 2029/30 auction | [monitor](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf) |
| Dec. 10 | [[Electric Reliability Council of Texas\|ERCOT]] audit and community impact reports, then the PUCT's December meeting | [Utility Dive](https://utilitydive.com/news/ercot-texas-puc-data-center-audit/828472) |
| Dec. 16 | Answers in the PJM and ISO-NE dockets | [196 FERC ¶ 61,132](https://www.iso-ne.com/static-assets/documents/100038/el26-72-000_abeyance.pdf) |
| Dec. 31 | [[Texas Senate Bill 6\|SB 6]] deadline, [[North American Electric Reliability Corporation\|NERC]] filing at FERC, capacity tickets for 2027/28 | [POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/); [Manual 18](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf) |
| January 2027 | PJM 2027 Load Forecast. Texas Legislature convenes | [Manual 19](https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf); [POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/) |
| Mar. 1-28, 2027 | [[Reliability Backstop Procurement\|PJM backstop]] window, if accepted | [PJM](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/) |
| Mar. 3, 2027 | FERC's revised transmission pricing policy and proposed rule for data centers due | [Enrolled text, § 2107(a)(3)](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm) |
| Spring 2027 | PJM's review of past submission accuracy. [[Bonneville Power Administration\|BPA]] large-load decision | [Manual 19](https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf); [RTO Insider, lead only](https://www.rtoinsider.com/149151-bpa-kickstarts-large-load-initiative-under-aggressive-schedule/) |

## Common Misconceptions

| Claim | What is true |
|---|---|
| The queue is the demand | [[Electric Reliability Council of Texas\|ERCOT]]'s 474.7 GW is more than five times its record peak, and 14% was classified Base Load ([POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/); [RTO Insider, lead only](https://www.rtoinsider.com/143214-ercot-completes-batch-zero-condition-classification/)) |
| Base Load means baseload | In [[Batch Zero]] it means load already sufficiently studied ([Gibson Dunn](https://www.gibsondunn.com/what-governor-abbotts-data-center-audit-directive-means-for-ercot-and-the-batch-zero-study-process/)) |
| Contracted means built | [[Dominion Energy\|Dominion]] has 53.8 GW under contract and bills 4.8 GW. [[American Electric Power\|AEP]]'s 84 GW is "by 2031" and includes letters of agreement |
| Contracted means the same thing everywhere | Each company defines it differently, and I found no glossary that reconciles them |
| Requested MW equals load | [[Energy Systems Integration Group\|ESIG]] separates [[Project Realization\|project realization]], energization date, [[Load Realization\|load realization]], ramping and load shape ([ESIG, 2025](https://gridstrategiesllc.com/wp-content/uploads/ESIG-Large-Loads-Forecasting-report-2025.pdf)) |
| An 85% [[Load Factor\|load factor]] means it uses 85% of its contract | Load factor is measured against the meter's peak. Dominion's sites mature at 63% of contract |
| [[Federal Energy Regulatory Commission\|FERC]] issued a large-load rule | It issued six [[Large Load Show-Cause Orders\|show-cause orders]] that change no tariff yet |
| FERC can tell data centers what to do | Most are retail customers, which is why [[Interim Resource Adequacy Service\|IRAS]] failed |
| [[PJM Interconnection\|PJM]] has a [[Load Interconnection Queue\|load queue]] | It has none. The forecast is the filter |
| IRAS means data centers get cut off first in PJM | It was rejected Oct. 9 and is not in effect |
| The $29.4 billion is the cost of new data centers | That column removes existing data centers too. The forecast-only column is $5.73 billion for 2028/29 |
| Paying its own [[Reservation Charge\|capacity charge]] makes a [[Data Center\|data center]] neutral | The price effect lands on everyone else's MW. On the monitor's scenario, each MW added 2.6 times its own charge |
| Texas has a data center law | It has a statute, [[Public Utility Commission of Texas\|PUCT]] rules, ERCOT protocols and governors' letters, and each moves separately |
| ERCOT's $50,000/MW is the PUCT [[Interconnection\|interconnection]] fee | It is Batch Zero security. The PUCT dropped its proposed $50,000/MW fee and kept a flat $100,000 study fee ([Utility Dive](https://www.utilitydive.com/news/texas-puc-adopts-data-center-interconnection-rules/830899/)) |
| The Senate killed data center cost rules | It blocked the [[Ratepayer Protection Act]]. [[Bipartisan American Affordability and Jobs Act\|BAAJA]] is a different bill, and it became law on Dec. 3, 2026 ([National Archives](https://www.archives.gov/federal-register/laws/current.html)) |
| [[Co-Location\|Co-location]] means off-grid | FERC's definition is about which side of the [[Point of Interconnection]] the load sits on, and such load can take transmission service ([FERC ER26-1088](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/8694/20260416-er26-1088-000.pdf)) |
| Behind-the-meter power is cheap | It costs more, and buyers pay for time ([Haas](https://energyathaas.wordpress.com/2026/10/05/buying-time-burning-gas/)) |
| Flexibility means shifting compute | Ember's 3% says most of that is unavailable. [[Behind-the-Meter Generation\|Onsite generation]] does the heavy lifting |
| 2026's jump is all data centers | [[Energy Information Administration\|EIA]] attributes the third-quarter rise to cooling and expects residential sales to fall in 2027 |
| The PJM record is one number | [[Hourly and Daily Balancing Authority Operations Report\|EIA-930]] says 162.6 GW and PJM about 168 GW, and neither explains the gap |
| PJM's bill problem is only capacity | H1 2026 energy cost rose $23.47/MWh and capacity $13.23. EIA ties the [[PJM Western Hub\|Western hub]]'s rise mainly to weather ([monitor](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf); [STEO](https://www.eia.gov/outlooks/steo/report/elec_coal_renew.php)) |
| EVs are the next data center | Annualized EV use of about 28 BkWh is one-sixth of data centers' 2023 use |
| [[Short-Term Energy Outlook\|STEO]]'s transportation line is EV charging | That line shows about 7 BkWh. EIA models EV use separately, so home charging presumably sits in other sectors (my inference) |
| [[Reshoring]] is booming | Manufacturing construction is down 19.8% in a year, while utilities still report industrial growth from plants already built |
| Data center means AI | Ember has AI-training-only sites at 13% of the market, and Dominion describes its market as mainly cloud and inference |
| Turbine orders slowed, so the boom is over | GE's backlog plus slots still rose to 122 GW, and analysts attribute lower slot reservations to conversions ([Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/)) |
| Security figures are comparable | Batch Zero's $50,000/MW buys a study seat. [[Dominion Rate Schedule GS-5\|GS-5]]'s $1.5 million/MW backs a 14-year payment stream |
| Rising load always raises rates | It can lower them where [[System Headroom\|headroom]] exists. ESIG's range for one load runs from -0.88¢ to +1.32¢ |

## Go Deeper

- [PJM Manual 19, rev. 39](https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf), §3-4 and Attachment B. The operating rules for forecasts, [[Five Coincident Peak|5CP]] and load adjustments.
- [PJM Load Analysis Subcommittee materials](https://www.pjm.com/committees-and-groups/subcommittees/las). Start with the Sept. 29, 2026 utility decks and CRA's Nov. 2 deck. Nothing else shows how a forecast is really assembled.
- [PJM Manual 18, rev. 63](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf), §7 and §9. Scaling factors and how capacity reaches a [[Load-Serving Entity|load-serving entity]].
- [Monitoring Analytics, 2028/29 BRA Part A, Oct. 30, 2026](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf). The counterfactual scenarios, from a party in the fight.
- [LBNL and Brattle, *Electricity Rate Designs for Large Loads*, Aug. 2026](https://eta-publications.lbl.gov/sites/default/files/2026-08/rate_designs_large_loads_2026.08.10.pdf). The reference on tariff terms.
- [LBNL, *Large Load Literature Review*, Sept. 2026](https://eta-publications.lbl.gov/sites/default/files/2026-08/lbnl_lllreview_september_2026.pdf). Short summaries of more than 130 reports, updated as a living document.
- [LBNL and Brattle, *Retail Electricity Price Trends*, Apr. 2026](https://eta-publications.lbl.gov/sites/default/files/2026-03/retail_price_trends_2026_edition.pdf), slides 42-54. The balanced empirical account of [[Load Growth|load growth]] and prices.
- [Watten, Bistline and Blanford, June 2026](https://arxiv.org/pdf/2606.19777) and [Kay, Reaser and Taylor, Mar. 2026](https://www.dallasfed.org/~/media/documents/research/papers/2026/wp2606.pdf). Read them as a pair, retail and wholesale, and notice why they differ.
- [197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf). The order that drew the line at retail.
- [Norris et al., *Rethinking Load Growth*, Feb. 2025](https://nicholasinstitute.duke.edu/sites/default/files/publications/rethinking-load-growth.pdf). The argument that started the flexibility debate. Its numbers predate today's tightness.

## Sources

Items marked "lead only" were read only up to a paywall or as a teaser. [[Federal Energy Regulatory Commission|FERC]] orders are cited from copies hosted by [[PJM Interconnection|PJM]] and [[ISO New England|ISO-NE]] because ferc.gov returned 403. SEC exhibits and the [[Electric Reliability Council of Texas|ERCOT]] monitor report were read in the research pass and could not be reopened for the final check.

1. PJM, *Manual 19: Load Forecasting and Analysis*, rev. 39, June 30, 2026. https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf
2. PJM, *Manual 18: [[Reliability Pricing Model|PJM Capacity Market]]*, rev. 63, Sept. 24, 2026. https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf
3. PJM, *Manual 27: [[Open Access Transmission Tariff]] Accounting*, rev. 103, July 23, 2025. https://www.pjm.com/-/media/DotCom/documents/manuals/m27.pdf
4. PJM, *2026 [[Long-Term Load Forecast|Load Forecast]] Report*, Jan. 14, 2026. https://www.pjm.com/-/media/DotCom/library/reports-notices/load-forecast/2026-load-report.pdf
5. PJM, *[[Load Adjustment]] Requests Summary for 2026 Load Forecast*, Nov. 24, 2025. https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2025/20251124/20251124-item-03---large-load-adjustment-requests-summary.pdf
6. PJM, 2026-cycle [[Large Load|large load]] request workbook, Sept. 16, 2025. https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2025/20250916/20250916-post-meeting---informational-only---large-load-adjustment-requests.xlsx
7. PJM, 2027-cycle capacity and demand request workbook, Sept. 29, 2026. https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-post-meeting---informational-only-capacity-and-demand-requests.xlsx
8. [[Charles River Associates]], *PJM [[Data Center]] Capacity & [[Peak Demand]] Forecast*, for the Nov. 2, 2026 [[PJM Load Analysis Subcommittee|LAS]] meeting. https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20261102/20261102-item-03---charles-river-associates-review-of-data-center-forecast.pdf
9. PJM, *Third-Party Review of Large Load Adjustments*, Aug. 26, 2026. https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260826/20260826-item-03---third-party-review-of-large-load-adjustment-forecast.pdf
10. [[Dominion Energy]], *[[Load-Serving Entity|LSE]] 20-Year Data Center Forecast*, Sept. 29, 2026. https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5ai---dominion_energy.pdf
11. [[American Electric Power|AEP]], *2026 Load Forecast Adjustments*, Sept. 29, 2026. https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5f---aep.pdf
12. [[Exelon]], large load forecast proposal, Sept. 29, 2026. https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5i---exelon.pdf
13. [[PPL Corporation|PPL]], large load forecast, Sept. 29, 2026. https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5e---ppl.pdf
14. [[FirstEnergy]], *Large Load Adjustment Presentation*, revised Oct. 9, 2026. https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5h---firstenergy.pdf
15. PJM, Load Analysis Subcommittee minutes, Sept. 29, 2026. https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-minutes.pdf
16. PJM, Load Analysis Subcommittee page. https://www.pjm.com/committees-and-groups/subcommittees/las
17. [[Maryland Office of People's Counsel]], questions on 2027 load adjustments, Sept. 28, 2026. https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-post-meeting---informational-only--md-opc-questions.pdf
18. Maryland Office of People's Counsel, letter on the 2029/30 auction, Aug. 28, 2026. https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260828-md-office-of-peoples-counsel-letter-re-base-residual-auction-for-20292030.pdf
19. PJM, *[[2028-2029 Base Residual Auction|2028/2029 BRA]] Report*, July 14, 2026. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf
20. PJM, *2029/2030 planning parameters report*. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf
21. PJM, 2029/2030 planning parameters workbook. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx
22. PJM, Board white paper on the [[Regional Transmission Expansion Plan|RTEP]], Feb. 2026. https://www.pjm.com/-/media/DotCom/committees-groups/committees/teac/2026/20260203/20260203-pjm-board-whitepaper-february-2026.pdf
23. PJM Inside Lines, *PJM Kicks Off Annual Process of Vetting Large Load Requests*, Sept. 2026. https://insidelines.pjm.com/pjm-kicks-off-annual-process-of-vetting-large-load-requests/
24. PJM Inside Lines, *Providing Reliable Electricity in a New Reality*, Oct. 15, 2026. https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/
25. PJM Inside Lines, *PJM, FERC Focus on Large Load Challenges at Tech Conference*, Oct. 22, 2026. https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/
26. PJM Inside Lines, *PJM Files Amended Reliability Backstop Proposal*, Oct. 29, 2026. https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/
27. PJM Inside Lines, *PJM Accepts First [[Expedited Interconnection Track]] Projects*, Oct. 8, 2026. https://insidelines.pjm.com/pjm-accepts-first-expedited-interconnection-track-projects/
28. [[Monitoring Analytics]], *Analysis of the 2028/2029 RPM [[Base Residual Auction]], Part A*, Oct. 30, 2026. https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf
29. Monitoring Analytics, *Q2 2026 State of the Market Report for PJM, §1*. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf
30. Monitoring Analytics, *Q2 2026 State of the Market Report for PJM, §7*. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf
31. [[Potomac Economics]], *2025 State of the Market Report for ERCOT*, June 2026. https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
32. FERC, [[Interim Resource Adequacy Service|197 FERC ¶ 61,019]], Oct. 9, 2026. https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf
33. FERC, 196 FERC ¶ 61,214, Sept. 21, 2026. https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf
34. FERC, [[Reliability Backstop Procurement|196 FERC ¶ 61,245]], Sept. 29, 2026. https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf
35. FERC, 196 FERC ¶ 61,132, Aug. 14, 2026. https://www.iso-ne.com/static-assets/documents/100038/el26-72-000_abeyance.pdf
36. FERC, order in [[FERC PJM Co-Location Order|ER26-1088]], Apr. 16, 2026. https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/8694/20260416-er26-1088-000.pdf
37. Unified Agenda, Aug. 14, 2026. https://www.govinfo.gov/content/pkg/FR-2026-08-14/html/2026-16616.htm
38. Foley, *FERC Issues Six Tailored Show Cause Orders*, June 2026. https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/
39. [[RMI]], *Understanding FERC's Large Load Orders*, July 6, 2026. https://rmi.org/resources/understanding-fercs-large-load-orders/
40. Orrick, *FERC Show Cause Orders [[Signal Energy|Signal]] Broad Reform*, July 2026. https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies
41. [[Organization of MISO States]] slide, via NASUCA, 2026. https://www.nasuca.org/wp-content/uploads/2026/03/Item-6_Show-Cause-Discussion-DeBleeckere.pdf
42. Texas Legislature, [[Texas Senate Bill 6|SB 6]] enrolled text. https://capitol.texas.gov/tlodocs/89R/billtext/html/SB00006F.htm
43. 16 Tex. Admin. Code §25.192, via Cornell LII. https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-192
44. [[Greg Abbott|Gov. Abbott]], directive letter, June 10, 2026. https://gov.texas.gov/uploads/files/press/Thomas_Gleeson_Pablo_Vegas_Data_Centers_Directive_Letter_to_PUC_ERCOT_FINAL.pdf
45. POWER, *Abbott Orders Full Audit of Texas Data Center [[Interconnection Queue]]*, Aug. 4, 2026. https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/
46. POWER, *Texas Audit Could Delay 49.8 GW of [[Computational Load|Data Center Load]]*, Aug. 5, 2026. https://www.powermag.com/texas-audit-could-delay-49-8-gw-of-data-center-load-cost-projects-up-to-15-billion-bnef-warns/
47. POWER, *More Data Center Operators Commit to Abbott's Texas Standards*, 2026. https://www.powermag.com/more-data-center-operators-commit-to-abbotts-texas-standards-as-power-companies-endorse-ercot-batch-framework/
48. POWER, *[[North American Electric Reliability Corporation|NERC]] Reliability Standards for Data Centers and Crypto Loads Pass Final Ballot*, Oct. 15, 2026. https://www.powermag.com/nerc-reliability-standards-for-data-centers-and-crypto-loads-pass-final-ballot-advance-to-board-review/
49. POWER, *3 GW Off PJM, Again*, 2026. https://www.powermag.com/3-gw-off-pjm-again-what-nercs-2024-investigation-already-told-us/
50. POWER, *NERC Warns Long-Term Grid Reliability Risks Mounting*, 2026. https://www.powermag.com/nerc-warns-long-term-grid-reliability-risks-mounting-from-surging-demand-lagging-resources
51. POWER, *Shapiro Sets Binding Grid Requirements in Pennsylvania*, 2026. https://www.powermag.com/shapiro-sets-binding-grid-requirements-in-pennsylvania-targets-data-center-power-costs/
52. Utility Dive, *ERCOT aims to complete Texas governor's data center audit by December*, Aug. 21, 2026. https://utilitydive.com/news/ercot-texas-puc-data-center-audit/828472
53. Utility Dive, *[[Public Utility Commission of Texas|Texas PUC]] adopts softened rules on data center [[Interconnection|interconnection]]*, Sept. 21, 2026. https://www.utilitydive.com/news/texas-puc-adopts-data-center-interconnection-rules/830899/
54. Utility Dive, *[[Oncor Electric Delivery|Oncor]] weighs impact of Texas data center freeze*, Aug. 7, 2026. https://www.utilitydive.com/news/fate-of-oncors-nearly-300-gw-load-pipeline-unclear-following-texas-data-ce/827303/
55. Utility Dive, *Texas hits new peak demand record, but supply constraints will limit growth*, Aug. 12, 2026. https://www.utilitydive.com/news/supply-constraints-will-limit-ercot-peak-demand-growth-report/827677/
56. Utility Dive, *FERC rejects most of PJM's [[Large Load Interconnection|large load interconnection]] plan*, Oct. 12, 2026. https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/
57. Utility Dive, *[[PJM Board of Managers|PJM board]] proposes backstop [[Capacity Market|capacity auction]], data center curtailment plans*, July 28, 2026. https://www.utilitydive.com/news/pjm-board-backstop-capacity-auction-data-center-curtailment/826347/
58. Utility Dive, *AEP increases investment plan 30%*, Oct. 29, 2026. https://www.utilitydive.com/news/aep-transmission-data-center-earnings/873189/
59. Utility Dive, *[[GE Vernova]] in $9B deal to buy high-voltage manufacturer*, Oct. 29, 2026. https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/
60. Utility Dive, *Reliability standards for AI data centers, crypto miners move closer to adoption*, updated Oct. 27, 2026. https://www.utilitydive.com/news/reliability-standards-ai-data-centers-crypto-miners-pass-final-nerc-ba/833094/
61. Utility Dive, large-load tariffs and [[Lawrence Berkeley National Laboratory|LBNL]]-[[The Brattle Group|Brattle]], Aug. 2026. https://www.utilitydive.com/news/large-load-tariffs-lbnl-brattle/829796/
62. Utility Dive, [[Duke Energy|Duke]] [[Large Load Tariff|large-load tariff]] at FERC, Oct. 13, 2026. https://www.utilitydive.com/news/ferc-duke-energy-large-load-tariff-nitsa/832847/
63. Utility Dive, [[Midcontinent Independent System Operator|MISO]] large-load generation study, Oct. 5, 2026. https://www.utilitydive.com/news/miso-large-load-generation-study-lars-ferc/832114/
64. Utility Dive, Virginia governor seeks [[Rate Freeze|rate freeze]], 2026. https://www.utilitydive.com/news/virginia-governor-seeks-6-year-rate-freeze-if-dominion-nextera-merger-is-ap/833478/
65. Utility Dive, [[NextEra-Dominion Merger|NextEra-Dominion merger]], May 18, 2026. https://www.utilitydive.com/news/nextera-dominion-merger-would-create-worlds-largest-regulated-electric-ut/820457/
66. Utility Dive, [[Xcel Energy|Xcel]] [[Capital Plan|capital plan]], Oct. 30, 2026 (lead only). https://www.utilitydive.com/news/xcel-energy-renewables-wind-earnings/873273/
67. Utility Dive, [[Hubbell]] data center equipment, Oct. 29, 2026 (lead only). https://www.utilitydive.com/news/data-center-purchases-of-electrical-equipment-up-80-since-2025-hubbell/873134/
68. [[RTO Insider]], *ERCOT Completes [[Batch Zero]] Conditional Classification*, Sept. 14, 2026 (lead only). https://www.rtoinsider.com/143214-ercot-completes-batch-zero-condition-classification/
69. RTO Insider, *Abbott Tightens Pause on ERCOT Data Center Interconnections*, Sept. 23, 2026 (lead only). https://www.rtoinsider.com/146155-abbott-puts-halt-more-approvals-large-loads/
70. RTO Insider, *Texas PUC Moves Forward with [[Four Coincident Peak|12CP]] Methodology*, July 12, 2026 (lead only). https://www.rtoinsider.com/136449-texas-puc-moves-forward-12cp-methodology/
71. RTO Insider, *FERC Denies Monitor Complaint*, Mar. 24, 2026 (lead only). https://www.rtoinsider.com/128871-ferc-denies-imm-complaint-establish-pjm-authority-reject-large-loads/
72. RTO Insider, *PJM's Tx Owners Would Lock In What a Data Center Pays*, Nov. 1, 2026 (lead only). https://www.rtoinsider.com/150118-pjm-transmission-owners-would-lock-in-what-data-center-pays/
73. RTO Insider, [[Ameren Missouri]], Nov. 1, 2026 (lead only). https://www.rtoinsider.com/150272-ameren-mo-exec-advises-responsible-growth/
74. RTO Insider, [[Southwest Power Pool|SPP]] show-cause compliance, Oct. 25, 2026 (lead only). https://www.rtoinsider.com/149647-spp-confident-compliance-with-ferc-show-cause/
75. RTO Insider, New York TOs, Oct. 25, 2026 (lead only). https://www.rtoinsider.com/149238-nytos-separately-file-large-load-proposal-ferc/
76. RTO Insider, [[California Independent System Operator|CAISO]] board, Oct. 28, 2026 (lead only). https://www.rtoinsider.com/149821-caiso-board-approves-large-loads-proposal/
77. RTO Insider, MISO zero-injection plan, Oct. 13, 2026 (lead only). https://www.rtoinsider.com/147967-ferc-miso-zero-inject-gen-plan-large-loads-incomplete/
78. RTO Insider, [[Pacific Gas and Electric|PG&E]] data center applications, 2026 (lead only). https://www.rtoinsider.com/149914-pge-data-center-applications-increase-completed-projects-not-as-substantial/
79. RTO Insider, [[Bonneville Power Administration|BPA]] large-load initiative, 2026 (lead only). https://www.rtoinsider.com/149151-bpa-kickstarts-large-load-initiative-under-aggressive-schedule/
80. Baker Botts, *Texas Large Load Interconnection Update*, Aug. 2026. https://www.bakerbotts.com/thought-leadership/publications/2026/august/texas-large-load-interconnection-update---ercot-batch-zero-pause-and-verification-process
81. Gibson Dunn, *What Governor Abbott's Data Center Audit Directive Means*, Aug. 2026. https://www.gibsondunn.com/what-governor-abbotts-data-center-audit-directive-means-for-ercot-and-the-batch-zero-study-process/
82. Global Data Center Hub, *ERCOT Data Center Interconnection Pause: PUCT Docket 59220*, 2026. https://www.globaldatacenterhub.com/p/ercot-data-center-interconnection-pause-docket-59220
83. Texas Tribune, *New Texas data center projects frozen until state audits them*, Aug. 3, 2026. https://www.texastribune.org/2026/08/03/texas-data-center-project-audit-greg-abbott/
84. LBNL and Brattle, *Electricity Rate Designs for Large Loads: 2026 Update*, Aug. 2026. https://eta-publications.lbl.gov/sites/default/files/2026-08/rate_designs_large_loads_2026.08.10.pdf
85. LBNL, *Large Load Literature Review: September 2026 Update*. https://eta-publications.lbl.gov/sites/default/files/2026-08/lbnl_lllreview_september_2026.pdf
86. LBNL and Brattle, *Retail Electricity Price Trends and Drivers: 2026 Edition*, Apr. 2026. https://eta-publications.lbl.gov/sites/default/files/2026-03/retail_price_trends_2026_edition.pdf
87. LBNL, *2024 United States Data Center Energy Usage Report*, Dec. 2024. https://eta-publications.lbl.gov/sites/default/files/2024-12/lbnl-2024-united-states-data-center-energy-usage-report_1.pdf
88. [[US Department of Energy|DOE]], release on the LBNL report, Dec. 2024. https://www.energy.gov/articles/doe-releases-new-report-evaluating-increase-electricity-demand-data-centers
89. [[American Public Power Association|APPA]], *Report Quantifies How Large Loads Affect Electricity Rates*, Oct. 27, 2026. https://www.publicpower.org/node/31558
90. E3, *Beyond the Headlines*, June 2026 (funded by CloudHQ). https://www.ethree.com/wp-content/uploads/2026/06/E3_Large-Load-Economics_June-2026.pdf
91. Watten, Bistline and Blanford, *Have Data Centers Raised Your Electric Bill?*, June 2026. https://arxiv.org/pdf/2606.19777
92. Kay, Reaser and Taylor, *Processing Power*, [[Federal Reserve Bank of Dallas|Dallas Fed]] Working Paper 2606, Mar. 2026. https://www.dallasfed.org/~/media/documents/research/papers/2026/wp2606.pdf
93. Norris et al., *Rethinking [[Load Growth]]*, Duke, Feb. 2025. https://nicholasinstitute.duke.edu/sites/default/files/publications/rethinking-load-growth.pdf
94. Carvallo et al., *Long term load forecasting accuracy in electric utility [[Integrated Resource Plan|integrated resource planning]]*, Energy Policy, 2018. https://doi.org/10.1016/j.enpol.2018.04.060
95. [[Grid Strategies]], national load growth report, Nov. 2025. https://gridstrategiesllc.com/wp-content/uploads/Grid-Strategies-National-Load-Growth-Report-2025.pdf
96. Grid Strategies, project page. https://gridstrategiesllc.com/project/load-growth-forecast/
97. [[Energy Systems Integration Group|ESIG]], large loads forecasting report, 2025. https://gridstrategiesllc.com/wp-content/uploads/ESIG-Large-Loads-Forecasting-report-2025.pdf
98. NERC, *2026 Summer Reliability Assessment*. https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf
99. [[Energy Information Administration|EIA]], *Fossil generation could rise with faster-than-expected growth in data center power demand*, Mar. 2026. https://www.eia.gov/todayinenergy/detail.php?id=67344
100. EIA, *PJM, ERCOT, and SWPP all set peak load records this summer*, Oct. 15, 2026. https://www.eia.gov/todayinenergy/detail.php?id=68305
101. EIA, *Weekly average load in ERCOT continues near record high*, Sept. 3, 2026. https://www.eia.gov/todayinenergy/detail.php?id=68084
102. EIA, EV electricity use, Sept. 30, 2026. https://www.eia.gov/todayinenergy/detail.php?id=68224
103. EIA, EV sales share, Oct. 19, 2026. https://www.eia.gov/todayinenergy/detail.php?id=68325
104. EIA, *[[Short-Term Energy Outlook|STEO]] Table 7a*, Oct. 2026. https://www.eia.gov/outlooks/steo/tables/pdf/7atab.pdf
105. EIA, *STEO electricity, coal and renewables*, Oct. 6, 2026. https://www.eia.gov/outlooks/steo/report/elec_coal_renew.php
106. EIA, *[[Annual Energy Outlook]] 2026*, Apr. 8, 2026. https://www.eia.gov/outlooks/aeo/
107. [[US Census Bureau]], *Annual Value of Private Construction Put in Place*, August 2026 data. https://www.census.gov/construction/c30/pdf/privsa.pdf
108. [[Amazon]], Q3 2026 release. https://www.sec.gov/Archives/edgar/data/1018724/000101872426000038/amzn-20260930xex991.htm
109. [[Google|Alphabet]], Q3 2026 release. https://www.sec.gov/Archives/edgar/data/1652044/000165204426000080/googexhibit991q32026.htm
110. [[Microsoft]], Q1 FY27 release. https://www.sec.gov/Archives/edgar/data/789019/000119312526436122/msft-ex99_1.htm
111. [[Meta Platforms|Meta]], Q3 2026 release. https://www.sec.gov/Archives/edgar/data/1326801/000162828026066700/meta-09302026xexhibit991.htm
112. AEP, Q3 2026 release. https://www.sec.gov/Archives/edgar/data/4904/000000490426000069/a3q20268kpressreleaseex991.htm
113. Exelon, Q3 2026 slides, Oct. 30, 2026. https://www.sec.gov/Archives/edgar/data/1109357/000110935726000092/exc-20261030ex992.htm
114. FirstEnergy, Q3 2026 slides, Oct. 27, 2026. https://www.sec.gov/Archives/edgar/data/1031296/000103129626000142/ex992-3q26festrategicand.htm
115. [[NextEra Energy]], Q3 2026 release. https://www.sec.gov/Archives/edgar/data/753308/000075330826000077/neeq32026exhibit99.htm
116. GE Vernova, Q3 2026 release. https://www.sec.gov/Archives/edgar/data/1996810/000199681026000162/gevpressrelease3q26.htm
117. NACo, *U.S. House passes the [[Ratepayer Protection Act]]*, Sept. 17, 2026. https://www.naco.org/news/us-house-passes-ratepayer-protection-act
118. AP via KSAT, *Data center bill falls short in Senate*, Sept. 30, 2026. https://www.ksat.com/news/politics/2026/09/30/data-center-bill-falls-short-in-senate-as-lawmakers-take-final-votes-before-the-midterms/
119. Latitude Media, *Are data centers ready to pay double to unclog the grid?*, Oct. 29, 2026. https://www.latitudemedia.com/news/are-data-centers-ready-to-pay-double-to-unclog-the-grid/
120. Latitude Media, *FERC rejected PJM's data center curtailment plan*, Oct. 13, 2026. https://www.latitudemedia.com/news/ferc-rejected-pjms-data-center-curtailment-plan-whats-next-for-byoc/
121. Latitude Media, *Report: Only 3% of data centers will shift power demand by 2030*, Oct. 29, 2026. https://www.latitudemedia.com/news/report-only-3-of-data-centers-will-shift-power-demand-by-2030/
122. Latitude Media, *The cracks in the AI race for [[Behind-the-Meter Gas Generation|onsite gas power]]*, Oct. 28, 2026. https://www.latitudemedia.com/news/cracks-ai-race-for-onsite-gas-power/
123. Latitude Media, *The new landscape for gas turbines*, 2026. https://www.latitudemedia.com/news/the-new-landscape-for-gas-turbines/
124. Latitude Media, *The AI stock selloff hits clean energy*, 2026. https://www.latitudemedia.com/news/the-ai-stock-selloff-hits-clean-energy/
125. [[Energy Institute at Haas]], *Buying Time, Burning Gas*, Oct. 5, 2026. https://energyathaas.wordpress.com/2026/10/05/buying-time-burning-gas/
126. [[SemiAnalysis]], on data center moratoriums, Sept. 15, 2026. https://newsletter.semianalysis.com/p/everyone-says-datacenter-moratoriums
127. SemiAnalysis, on behind-the-meter power, Sept. 10, 2026. https://newsletter.semianalysis.com/p/what-is-so-hard-about-behind-the
128. [[Heatmap]], *[[Anthropic]]'s IPO Filing*, Oct. 26, 2026. https://heatmap.news/energy/anthropic-ipo
129. Heatmap, *Public Support for Data Centers Has Slightly Recovered*, Oct. 26, 2026. https://heatmap.news/daily/data-center-polling-october-2026
130. Canary Media, *Google plans big [[Virtual Power Plant|virtual power plant]] in energy-strapped PJM grid*, Oct. 22, 2026. https://www.canarymedia.com/articles/virtual-power-plants/google-plans-big-virtual-power-plant-in-energy-strapped-pjm-grid
131. Canary Media, [[Heat Pump|heat pumps]] and the grid, Oct. 28, 2026. https://www.canarymedia.com/articles/heat-pumps/more-heat-pumps-good-for-grid
132. [[RBN Energy]], [[Kinder Morgan]] Q3 2026 (lead only). https://rbnenergy.com/daily-posts/analyst-insight/q3-2026-earnings-calls-kinder-morgan-signs-data-centers-and-utilities
133. ERCOT calendar, PUCT meeting, Nov. 5, 2026. https://www.ercot.com/calendar/11052026-PUCT-Meeting
134. [[Energy Exchange Istanbul|EPİAŞ]], transparency platform technical documentation. https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html
135. Tideseed, eptr2 API schema. https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/eptr2_api_schema.json
136. Turkey, [[Capacity Mechanism]] [[Frequency Regulation|Regulation]]. https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf
137. PJM Board, letter on the large load fast-path process, Jan. 16, 2026. https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260116-pjm-board-letter-re-results-of-the-cifp-process-large-load-additions.pdf
138. [[Bipartisan American Affordability and Jobs Act]] of 2026, Public Law 119-155, H.R. 2347, enrolled text. https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm
139. National Archives, Office of the Federal Register, public laws of the current session, read Dec. 28, 2026. https://www.archives.gov/federal-register/laws/current.html
140. PJM, answer in ER27-454, Dec. 22, 2026. https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf
