---
type: guide
title: Trading and Risk Management Field Guide
aliases: []
pillars: [trading-risk]
tags: [pillar/trading-risk]
status: draft
created: 2026-11-01
updated: 2026-12-28
as_of: 2026-11-01
sources: []
---

## The Short Version

- Every desk runs the same stack. Forwards fix the average price, the [[Day-Ahead Market|day-ahead market]] fixes the hour, and real time settles the error. [[Financial Transmission Right|Financial transmission rights]], basis swaps and options then move the location, shape and [[Volume Risk|volume risk]] that a flat hub hedge leaves behind. Only a small share of [[Electric Reliability Council of Texas|ERCOT]] power settles in real time, yet real-time prices shape what every forward layer will pay ([ERCOT IMM 2025 SOM, p.23](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).
- A US [[Futures Contract|power future]] is a cash claim on an average. It pays the mean of published hourly [[Locational Marginal Pricing|LMPs]] at one hub over one block of hours, and "1 MW" means 1 MW times the block's hours. A [[PJM Interconnection|PJM]] on-peak lot is 320 MWh in November 2026 and 352 MWh in December (my count, using [ICE's block definition](https://www.ice.com/products/6590369)). Gas works differently: [[New York Mercantile Exchange|NYMEX]] [[Henry Hub]] is physically delivered at 10,000 [[Million British Thermal Units|MMBtu]] ([CME, Sept. 2, 2026](https://www.prnewswire.com/news-releases/cme-group-sets-new-open-interest-record-in-henry-hub-natural-gas-futures-302868089.html)), and ICE's LD1 is a 2,500 MMBtu [[Look-Alike Contract|cash look-alike]] that settles on the NYMEX price ([ICE](https://www.ice.com/products/6590258/Henry-Hub-Natural-Gas-Futures)).
- The visible screen is a tiny part of the market. [[Nodal Exchange]] alone reported **1.431 billion MWh** of power [[Open Interest|open interest]] on Sept. 30, 2026, and 693.3 million MWh of Q3 volume ([Nodal, Oct. 7, 2026](https://www.nodalexchange.com/nodal-exchange-achieves-growth-in-all-markets-in-september-2026/)). ICE next-day [[PJM Western Hub|PJM West]] peak averaged 25,629 MWh a day and about 21 counterparties in 2026 ([EIA/ICE file](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx)). That is about 0.2% of Nodal's monthly volume (my arithmetic).
- A hedge swaps one risk for several others. Western Hub peaked at $2,459/MWh on July 2, 2026 while BGE and PEPCO passed $3,000, and it hit $4,332 on Sept. 16 while BGE passed $5,000 ([CBRE, Oct. 1, 2026](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)). A load in BGE hedged at the hub held that gap unhedged.
- An FTR pays the day-ahead [[Transmission Congestion|congestion]] spread between two points, and most FTRs can pay negative. In PJM's 2025/26 planning period holders earned **$2.2 billion**, the most since at least 2010/11, and financial entities held 89.2% of the product. The [[Independent Market Monitor|market monitor]] counts a $2.2 billion shortfall in congestion returned to load, the largest ever in one period ([PJM IMM Q2 2026 §13, pp.4-5, 8](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)). Whether that is a fair return or a design flaw is the sharpest fight in this pillar.
- A virtual trade earns the day-ahead minus real-time spread, less [[Uplift|uplift]], and uplift often decides it. A PJM INC in the East region paid about **$3.12/MWh** in average rates in H1 2026 (my sum from [IMM §4, Table 4-13](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf)). Average 2025 gross virtual profit in PJM was $1.01 to $1.24/MWh ([MISO IMM 2025 SOM, Table 2](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)).
- PJM stopped behaving like a gas-priced market in 2026. The median next-day PJM West peak price divided by Henry Hub rose from about 17.5 in March to **26.2 in October**, and from March through October Henry Hub explained about 3% of the daily variation in that price (my regression on [EIA/ICE](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx) and [EIA](https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm) data). Real-time spikes above $1,000 happened on 6 days in 2024, 17 in 2025 and 32 through Sept. 29, 2026, and [[Calendar Strip|Cal-28]] went from about $55 to above $75 ([CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)).
- ERCOT moved the other way. Its [[Implied Heat Rate|implied heat rate]] fell almost 28% in 2025 to a five-year low ([ERCOT IMM, p.26](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)), and summer on-peak Cal-27 and Cal-28 at [[ERCOT North Hub|North Hub]] fell about $25 in six weeks ([CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)). [[Energy Information Administration|EIA]]'s October outlook has PJM West at $84.95 for 2026 and ERCOT North at $33.68 ([STEO Table 7a](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)).
- A correct hedge can still drain cash. A generator short 50 MW of Cal-28 pays about **$8.8 million** of [[Variation Margin|variation margin]] on a $20 rally, for plant value that arrives in 2028 (my arithmetic). [[Vistra]]'s margin deposits were $3.14 billion at end-2022 and $1.44 billion on June 30, 2026 ([XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001692819.json)). On that date [[Constellation Energy|Constellation]] had $2.46 billion of cash collateral posted and $4.16 billion of [[Letter of Credit|letters of credit]] ([XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001868275.json)).
- [[Winter Storm Fern]] showed gas and power gapping together. Henry Hub printed $30.72/MMBtu on Jan. 23, 2026, the highest in EIA's daily series ([EIA](https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm)), and next-day PJM West traded at $1,014.40/MWh for Jan. 27 ([EIA/ICE](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx)). I found no public trading failure from it, though my search was limited.
- Federal oversight thinned while listed positions grew. As of October 2026 the [[Commodity Futures Trading Commission|CFTC]] has one sitting commissioner on a five-seat body ([CFTC](https://www.cftc.gov/About/Commissioners/index.htm)). It ended routine [[Large Trader Reporting|Part 20]] swap reporting on July 17, 2026 ([CFTC](https://www.cftc.gov/PressRoom/PressReleases/9269-26)) and left the 2020 [[Speculative Position Limit|position limits]] alone, which cover four energy contracts in the spot month and no electricity ([CFTC](https://www.cftc.gov/IndustryOversight/MarketSurveillance/SpeculativeLimits/index.htm)). NYMEX Henry Hub open interest set a record of 1,807,497 on Sept. 1 ([CME](https://www.prnewswire.com/news-releases/cme-group-sets-new-open-interest-record-in-henry-hub-natural-gas-futures-302868089.html)).
- The next hard dates are the storage report on Nov. 5, EIA's outlook on Nov. 10, the NYMEX December expiry around Nov. 25, PJM's 2029/30 [[Capacity Market|capacity auction]] on Dec. 9 to 15 with results on Dec. 22, and the CFTC roundtable on 24/7 trading on Dec. 15. Vistra, Constellation, NRG and [[Talen Energy|Talen]] had filed no Q3 results as of Nov. 1 ([SEC submissions data](https://data.sec.gov/submissions/CIK0001692819.json)), so their hedge books below are stale by a quarter.

## How It Actually Works

This section assumes you know what [[Locational Marginal Pricing|LMP]], day-ahead and real-time mean. [[Wholesale Power Market Design Field Guide]] covers those, and [[Natural Gas Markets Field Guide]] covers gas logistics. I ran every example below in Python on 2026-11-01. Inputs marked illustrative are invented. The rules and any named prices are sourced.

### One equation holds the whole job

Take a generator that sells forward, clears day-ahead and then runs:

$$
\Pi = Q\,(F - I) + q^{DA} P^{DA}_{n} + \left(g - q^{DA}\right) P^{RT}_{n} - C
$$

`Π` is margin in USD over the period. `Q` is MWh sold forward, `F` the forward price and `I` the index the contract settles on, both in USD/MWh. `q^DA` is MWh cleared day-ahead at node `n`, `g` is MWh generated, `P^DA` and `P^RT` are the node's day-ahead and real-time LMPs, and `C` is fuel and variable cost in USD.

Set `Q = q^DA = g` and `I = P^DA` at the node, and the power terms collapse to `QF`. The price is locked. Each way those equalities fail has a name:

| Gap | Risk | Instrument that moves it |
|---|---|---|
| `I` is a hub, `P` is a node | Basis | FTR, CRR, TCC, nodal or zonal future, node-settled swap |
| `I` is real time, the plant cleared day-ahead | Day-ahead to real-time | [[Virtual Bidding\|Virtuals]], day-ahead-settled future |
| `g` differs from `Q` | Volume | As-generated swap, [[Proxy Revenue Swap\|proxy revenue swap]] |
| Flat `Q` against a lumpy hourly `g` or load | Shape | Peak, off-peak, shaped, daily and hourly futures, options |
| `C` moves with gas | Fuel | [[Henry Hub]] plus [[Natural Gas Basis\|gas basis]], or a [[Spark Spread\|spark spread]] |
| `F` moves before delivery | Liquidity | Margin lines, [[Letter of Credit\|letters of credit]], bilateral thresholds |

The layers differ in size. [[Electric Reliability Council of Texas|ERCOT]]'s [[Day-Ahead Market|day-ahead market]] is voluntary and financial and cleared 62% of real-time load in 2025, while other US [[Regional Transmission Organization|RTOs]] clear more than 90% day-ahead ([ERCOT IMM, p.72](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). The ICE bilateral screen for next-day delivery sits thinly on top. [[Energy Information Administration|EIA]] republishes seven hubs of it, while ICE electricity products trade at more than two dozen hubs and gas products at more than 120 ([EIA](https://www.eia.gov/electricity/wholesale/)).

### Contract anatomy

A power contract is defined by four choices: hub, day-ahead or real-time index, block of hours, and term.

| Contract | Settles on | Size | Listing and last trade | Source |
|---|---|---|---|---|
| Nodal [[PJM Western Hub]] monthly RT on-peak | Mean RT hourly LMP, [[Hour-Ending Convention\|hour ending]] 0800 to 2300 EPT, weekdays except [[NERC Holiday\|NERC holidays]] | 1 MW × [[On-Peak Block\|on-peak hours]] | Up to 156 months. Last trade is the first business day after the period | [Nodal spec, p.692](https://www.nodalexchange.com/wp-content/uploads/nodal-exchange-contract-specifications-rulebook-appendix-a.pdf) |
| ICE PMI, PJM WH RT Peak | Same block, average of daily averages | 1 MW | Up to 110 months. Last trade is the last business day of the period | [ICE](https://www.ice.com/products/6590369) |
| ICE PJC, PJM WH DA Peak | Day-ahead LMP | 1 MW | Up to 50 months | [ICE](https://www.ice.com/products/6590366) |
| ICE ERN, [[ERCOT North Hub\|ERCOT North]] RT Peak | [[Settlement Point\|Settlement point]] prices, hour ending 0700 to 2200 CPT | 1 MW | Final payment on the sixth clearing business day | [ICE](https://www.ice.com/products/6590337) |
| ICE PDQ, Daily Look Back | Peak hours of one day | 800 MWh | Daily | [ICE](https://www.ice.com/api/productguide/spec/6590473/pdf) |
| ICE ADR, [[American Electric Power\|AEP]] Dayton DA Energy + [[Transmission Congestion\|Congestion]] | Western Hub DA energy plus AEP Dayton DA congestion, so no loss term | 1 MW | Last trade comes before the period starts | [ICE](https://www.ice.com/products/81935217) |
| CME L1, Western Hub peak calendar-month RT | RT LMP | 5 MW, or 80 MWh a peak day | Converts into daily futures before delivery. Seen only as a search summary | [CME](https://cmegroup.com/markets/energy/electricity/pjm-western-hub-peak-calendar-month-real-time-lmp.contractSpecs.html) |
| [[New York Mercantile Exchange\|NYMEX]] Henry Hub | [[Physical Delivery\|Physical delivery]] at Henry Hub | 10,000 [[Million British Thermal Units\|MMBtu]] | Third business day before the delivery month | [CME](https://www.prnewswire.com/news-releases/cme-group-sets-new-open-interest-record-in-henry-hub-natural-gas-futures-302868089.html); [ICE LD1 spec](https://www.ice.com/api/productguide/spec/6590258/pdf) |
| ICE [[ICE Henry LD1 Futures\|Henry LD1]] | Cash, on the NYMEX final price | 2,500 MMBtu | Same last day. Up to 156 months. Clears at ICEU | [ICE](https://www.ice.com/products/6590258/Henry-Hub-Natural-Gas-Futures) |
| ICE gas basis, for example [[Waha Hub\|Waha]] | [[Inside FERC]] [[First-of-Month Index\|monthly index]] minus NYMEX final | 2,500 MMBtu | Last business day before the month | [ICE](https://www.ice.com/api/productguide/spec/6590171/pdf) |

The hour count turns a price into dollars, and it changes every month:

$$
H^{on}_m = 16\,N^{wd}_m, \qquad H^{off}_m = H^{tot}_m - H^{on}_m, \qquad F^{[[Available Transfer Capability|ATC]]}_m = \frac{F^{on}_m H^{on}_m + F^{off}_m H^{off}_m}{H^{tot}_m}
$$

`N^wd` is weekdays that are not NERC holidays, `H^tot` is 24 times the days in the month plus or minus one in a clock-change month, and `F` is in USD/MWh. ATC means [[Around-the-Clock Strip|around the clock]]. A holiday that falls on a Sunday moves to Monday ([MISO BPM-004 §4.10.8.1](https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip)).

| Month | Peak hours | Off-peak hours | Total |
|---|---:|---:|---:|
| Nov 2026 | 320 | 401 | 721 |
| Dec 2026 | 352 | 392 | 744 |
| Jan 2027 | 320 | 424 | 744 |
| Mar 2027 | 368 | 375 | 743 |
| Jul 2027 | 336 | 408 | 744 |

With illustrative December prices of $68 peak and $42 off-peak, the ATC price is (68 × 352 + 42 × 392) / 744 = **$54.30/MWh**, and one peak lot is worth 352 × 68 = $23,936. Hedge in MWh, because a "lot" moves from 320 to 368 MWh across these months.

The [[Final Settlement Price|final settlement price]] is an average, which matters more than it sounds:

$$
FSP^{on}_m = \frac{1}{N^{wd}_m}\sum_{d}\frac{1}{16}\sum_{h=8}^{23} LMP_{d,h}, \qquad \Pi = H^{b}_m\, c\,\left(FSP_m - F_0\right)
$$

`FSP` is the final settlement price and `F_0` the trade price, both in USD/MWh. `c` is contract size in MW, and `H^b` is block hours. A five-minute spike reaches this number only through its hourly average, then gets divided across more than 300 hours. Read the index before anything else. A day-ahead-settled hedge on a real-time physical position keeps exactly the spread that virtuals trade.

Products are getting narrower. ICE lists [[Off-Peak Block|2x16]], 7x8, hour-ending 1000-1700 and 1800-2200 shapes at Western Hub, [[Top-Bottom Spread|TB4]] contracts at ERCOT Houston and ERCOT ancillary futures ([ICE product list](https://www.ice.com/api/productguide/info/codes/all/csv)). Nodal launched 46 daily contracts on Jan. 8, 2026 ([Nodal](https://www.nodalexchange.com/nodal-exchange-announces-launch-of-power-daily-futures-contracts/)) and 168 hourly contracts on Aug. 31, across four ERCOT and three [[PJM Interconnection|PJM]] hubs with five days of expiries listed ([Nodal](https://www.nodalexchange.com/nodal-exchange-announces-launch-of-power-hourly-futures-contracts/)). Nodal's CEO said hourlies let participants hedge within the day, "particularly beneficial to those impacted by increasing battery usage" ([Nodal, July 20, 2026](https://www.nodalexchange.com/wp-content/uploads/Nodal-Exchange-Announces-Plan-to-Launch-Power-Hourly-Futures-Contracts-on-August-31st.pdf)).

Gas settles down a chain. NYMEX expires first. Inside FERC's monthly index forms from [[Bidweek|bidweek]] deals over the last five business days of the month ([FERC policy statement, 87 FR 25237](https://www.govinfo.gov/link/fr/87/25237?link-type=pdf)). ICE basis settles on Inside FERC minus NYMEX. Swing and index futures settle on daily [[Gas Daily]] midpoints ([ICE Waha index spec](https://www.ice.com/api/productguide/spec/6590216/pdf)). An error in NYMEX's closing window travels through all of it. I could not read NYMEX Rule Chapter 220, so the exact final settlement formula is unconfirmed here.

Two rules of thumb: $0.01/MMBtu is $100 on a NYMEX contract and $25 on an LD1 lot, and at a 7.0 [[Heat Rate|heat rate]] $1/MMBtu of gas is $7/MWh of fuel.

### Margin: how a correct hedge drains cash

Exchanges settle gains and losses in cash every day. For a long position:

$$
VM_t = n\,c\,\left(S_t - S_{t-1}\right)
$$

`VM` is [[Variation Margin|variation margin]] in USD, `n` the number of contracts, `c` the contract size in MWh or MMBtu, and `S` the daily settlement price. A short pays when `S` rises.

**Example A, power (illustrative position, cited prices).** A generator sells 50 MW of PJM Western Hub around the clock for calendar 2028. The year has 8,784 hours, so the position is 439,200 MWh. [[CBRE]] puts [[Calendar Strip|Cal-28]] at about $55/MWh in January 2026 and above $75 in early October ([CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)). Notional rose from $24.2 million to $32.9 million. If the short is cleared, the $20 move means about **$8.8 million** of cash paid now, against plant value that shows up in 2028. The hedge worked and still drained liquidity.

**Example B, gas (cited prices).** The February 2026 NYMEX contract rose from $3.120 to $4.875 between Jan. 14 and Jan. 21, 2026 ([EIA](https://www.eia.gov/naturalgas/weekly/)). A trader short 1,000 contracts paid 1.755 × 10,000 × 1,000 = **$17.55 million** in a week, before any rise in [[Initial Margin|initial margin]].

Initial margin sits on top and is usually a value-at-risk number. The parametric form:

$$
\mathrm{VaR}_{\alpha,h} = z_{\alpha}\,\sigma_d\,\sqrt{h}\;S\,n\,c
$$

`σ_d` is daily volatility as a fraction, `h` the holding period in days and `z` the normal quantile, 2.326 at 99%. Take Example B before the storm: an illustrative 60% annual volatility gives a 99% five-day VaR of $6.13 million on that position at $3.12. The actual week lost 2.9 times that. VaR describes ordinary weeks, and a storm is not one. PJM uses the historical-simulation version for [[Financial Transmission Right|FTRs]]: it proposed a 97% confidence level, its monitor wanted 99% moving to 100%, and [[Federal Energy Regulatory Commission|FERC]] directed 99% on Sept. 21, 2023 ([§13, p.77](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)). I could not retrieve current CME or ICE initial margin levels.

Gas and power margin stress differently, in my reading. Gas gaps on a few days of weather and calls for intraday cash. Power forwards reprice structurally, as in the Cal-28 rally, and call for funding that lasts years.

Over-the-counter hedges avoid daily clearing calls, which is a large part of why they survive. A commercial end user that is not a financial entity can elect out of swap clearing if the swap hedges or mitigates commercial risk ([17 CFR 50.50](https://www.law.cornell.edu/cfr/text/17/50.50)). Credit then rests on the [[Master Agreement|master agreement]]. EEI's Master Contract, version 2.1, advertises "real-time credit provisions" and standard product definitions ([EEI](https://www.eei.org/resources-and-media/master-contract)). I could not read the [[International Swaps and Derivatives Association|ISDA]] or [[North American Energy Standards Board|NAESB]] forms or any live threshold terms, so rating triggers in current deals are a gap here.

### Spark spreads, heat rates and plants as options

A spark spread is the margin of a gas plant at a stated heat rate:

$$
SS = P - HR\,\left(G + B_g\right) - V - HR\,e_g\,A, \qquad IHR = \frac{P}{G}, \qquad \eta = \frac{3{,}412}{1{,}000\,HR}
$$

`P` is power in USD/MWh, `HR` the heat rate in MMBtu/MWh, `G` the gas [[Trading Hub|hub price]] and `B_g` gas basis plus transport in USD/MMBtu, `V` variable O&M in USD/MWh, `e_g` emissions in tCO2/MMBtu and `A` the allowance price in USD/t, zero where no carbon program applies. `IHR` is the [[Implied Heat Rate|implied heat rate]]. `η` is efficiency. EIA's version drops `B_g`, `V` and carbon ([EIA, Feb. 8, 2013](https://www.eia.gov/todayinenergy/detail.php?id=9911)).

Conventions differ, so compare spreads only on the same basis. PJM's monitor uses 7,000 Btu/kWh with [[Tetco M3|Texas Eastern M3]] gas for Western Hub ([§7, pp.3-4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)). EIA used 8,365 for a [[Midcontinent Independent System Operator|MISO]] spark spread and 10,579 for its [[Dark Spread|dark spread]] ([EIA, May 20, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67705)).

A quick stack, using the ICE next-day print of $63.91 for Oct. 28 delivery and $2.76 Henry Hub on Oct. 27 ([EIA/ICE](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx); [EIA](https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm)). At 7.0, the EIA-style spark is $44.59/MWh. An illustrative -$0.50 gas basis adds $3.50, and $3 of VOM takes most of that back, for $45.09. The implied heat rate is 23.2, and a 7.0 unit is 48.7% efficient. To lock that spread on 100 MW for December's 352 peak hours, sell 35,200 MWh and buy 246,400 MMBtu, which is 24.64 NYMEX contracts or 98.56 LD1 lots.

**Example C, what the PJM number is telling you (real data).** I divided the ICE next-day PJM West peak price by Henry Hub spot for the delivery date, month by month:

| 2026 | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Median MMBtu/MWh | 16.5 | 17.7 | 17.5 | 22.2 | 17.8 | 18.3 | 24.7 | 23.9 | 25.5 | 26.2 |

October's next-day peak averaged $97.83/MWh on $3.03 Henry Hub through Oct. 27 delivery. Fuel for a 7.0 unit at that gas price is about $21/MWh, so most of the price is something else. A regression says the same thing. From March 1 to Oct. 27 delivery (148 days), Henry Hub explains 3.3% of the variance in that price, and 0.1% of daily log changes. Add January and February and R² rises to 0.22, but that comes almost entirely from Fern: drop Jan. 15 to Feb. 10 and it falls to 0.006. Sources are the [EIA/ICE file](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx) and [EIA's daily series](https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm). Two cautions. Gas sat between $2.52 and $3.34 in that window while power ran from $35.24 to $574.04, so a low R² partly reflects how little gas moved. And western PJM burns local gas at a basis, so Henry Hub is a proxy. Even so, a desk that hedges PJM with Henry Hub alone holds a large unhedged scarcity position.

The monitor's own series agrees on direction. January to June peak spark spreads were $36.73/MWh at Western Hub against $27.63 a year earlier, $57.29 in BGE against $37.01, $16.23 in [[Public Service Enterprise Group|PSEG]] against $12.35 and $12.68 in COMED against $18.51. Standard deviations were far larger than the means: $110.0 at Western Hub and $141.6 in BGE ([§7, p.4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)).

**Example D, why a plant is an option (illustrative).** Take Western Hub's figures as a normal distribution with mean $36.73 and standard deviation $110. A plant that runs only when the spread is positive earns

$$
E\left[\max(S,0)\right] = \mu\,\Phi\!\left(\frac{\mu}{\sigma}\right) + \sigma\,\phi\!\left(\frac{\mu}{\sigma}\right) = \$64.67/\mathrm{MWh}
$$

against $36.73 for a must-run obligation. The $27.94 gap is [[Extrinsic Value|extrinsic value]] in this toy case. Real hourly spreads have fat tails, and plants have start costs and minimum run times, so this shows the shape of the argument and is not a valuation.

Dealers price that right as a [[Spread Option|spread option]]. [[Kirk Approximation|Kirk's approximation]] treats power `F_1` against gas-plus-cost:

$$
C = e^{-rT}\left[F_1 N(d_1) - (F_2 + K) N(d_2)\right], \qquad d_{1,2} = \frac{\ln\left(F_1/(F_2+K)\right) \pm \tfrac12\sigma^2 T}{\sigma\sqrt{T}}
$$

$$
\sigma = \sqrt{\sigma_1^2 - 2\rho\,\sigma_1\sigma_2\,a + (\sigma_2 a)^2}, \qquad a = \frac{F_2}{F_2 + K}
$$

`F_2` is heat rate times the gas forward, `K` is variable cost, `σ_1` and `σ_2` are annualized volatilities, `ρ` is their correlation, `T` is years and `r` the discount rate. With `K = 0` this is Margrabe's exchange option ([Margrabe, 1978](https://doi.org/10.1111/j.1540-6261.1978.tb03397.x)). Illustrative shoulder-month peak block: power $34, gas $3.90, heat rate 7.0, `K` $3, volatilities 60% and 50%, correlation 0.60, six months, 4% rate. `σ` is 0.4885 and `C` is **$6.37/MWh**, against $3.70 of [[Intrinsic Value|intrinsic value]]. On 500 MW and 352 hours, that is $1.12 million, or $2.24/kW-month. A million-path Monte Carlo in this repo's calculation note on FTRs, virtuals and hedging gives $6.36. Deep in-the-money months carry almost no extrinsic value, so a toll's option value sits in the shoulder months.

Friction takes much of this back. I solved a [[Security-Constrained Unit Commitment|unit commitment]] for a real day: [[Indiana Hub|MISO Indiana Hub]] day-ahead LMPs for Oct. 30, 2026 ([MISO file](https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv)), with an illustrative 500 MW unit at a $38.70 marginal cost, 200 MW minimum, $450/h no-load cost, $18,000 start and four-hour minimum run. With no frictions the day is worth **$59,105**. The optimal commitment earns **$25,303**, by holding [[Minimum Stable Generation|minimum load]] through the unprofitable midday to catch both peaks. Friction removed 57%. That size is specific to my inputs. The direction is general, and it is why a market spark spread overstates plant value.

### Tolling

Under a toll, the owner sells dispatch rights for fixed or structured payments. In a [[Physical Toll|physical toll]] the offtaker schedules and bids the asset. In a [[Virtual Toll|virtual toll]] the owner operates and the offtaker takes the market risk through a swap. Floors with upside sharing and pure revenue shares sit further along the spectrum ([Modo, part one](https://modoenergy.com/research/en/battery-bess-offtake-tolling-agreements-route-market-contracts-ercot-explainer-part-one)). For a gas plant the block intrinsic value is:

$$
V^{I}_m = K_c \sum_{b \in \{on,\,off\}} H_{b,m}\,\max\left(F_{b,m} - HR\,F^{g}_{m} - V,\ 0\right), \qquad \Pi_m = V^{I}_m - 1{,}000\,K_c\,f
$$

`K_c` is capacity in MW, `H` block hours, `F` the power forward in USD/MWh, `F^g` the delivered gas forward in USD/MMBtu and `f` the fee in USD/kW-month. This structure is standard practice. I found no operator document that defines it.

**Example E (illustrative).** A 500 MW unit in December 2026, forwards $68 and $42, gas $3.55, heat rate 7.0, VOM $3. Spreads are $40.15 peak and $14.15 off-peak, so intrinsic value is **$9.84 million**, or $19.68/kW-month. At a $9 fee the toller pays $4.5 million and keeps $5.34 million. A battery shows the opposite risk. A 100 MW battery tolled at an assumed $9/kW-month pays the owner $10.8 million a year regardless of dispatch. If merchant revenue is $70/kW-year, the toller collects $7 million and loses $3.8 million.

Public toll prices remain unavailable. Ten ERCOT battery tolls covering 1.6 GW had been announced by September 2025 with terms "largely unknown," and weaker merchant revenue pushed developers toward them ([Modo, part two](https://modoenergy.com/research/en/pricing-tolling-agreements-guide-ercot-part-two-futures-revenue-forecast-irr)).

### FTRs and their cousins

Load pays the high local price for all its energy, generation at the low node receives its low LMP, and the difference is [[Congestion Revenue|congestion revenue]]. FTRs are the mechanism for returning that money ([§13, p.1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)). The payoff in PJM:

$$
TA_h = q\left(C^{DA}_{sink,h} - C^{DA}_{source,h}\right), \qquad \Pi = \sum_{h \in T} \rho_h\, TA_h - q\,P
$$

`TA` is the hourly [[Target Allocation|target allocation]] in USD, `q` the FTR size in MW, `C^DA` the day-ahead [[Marginal Congestion Component|congestion price]] at each end in USD/MWh, `ρ` the [[FTR Payout Ratio|payout ratio]], 1 when fully funded, and `P` the auction price in USD/MW for the term. An option pays `max(TA, 0)`. PJM's manual writes it as "Target Allocation = FTR*(DALMPDelivery − DALMPReceipt)", using congestion LMPs, and adds that "FTRs do not hedge the FTR owner against payment for losses" ([M06 §8.3, §6.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf)). The target is a maximum, and if target allocations exceed congestion revenue over the planning period, positive FTRs are prorated ([§13, pp.3, 7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)).

The sequence: annual ARR allocation in March, the [[FTR Auction|Annual FTR Auction]] from April to May, monthly balance-of-planning-period auctions, and a three-year Long Term auction. An ARR holder either takes auction revenue or self-schedules into the FTR, and 26.5% of eligible [[Auction Revenue Right|ARRs]] were self-scheduled for 2026/27 ([§13, pp.2, 6, 8](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)).

Supply comes from the network and nobody chooses it. A set of rights is sold only if it passes the [[Simultaneous Feasibility Test|simultaneous feasibility test]] on a DC power flow:

$$
\sum_{k} q_k\,D_{l,k} \le F_l - U_l \qquad \forall\ l, \qquad P_k = \sum_{l} \mu_l\,D_{l,k}
$$

`q_k` is right `k` in MW, `D_{l,k}` its [[Power Transfer Distribution Factor|distribution factor]] on limit `l`, `F_l` the rating in MW and `U_l` assumed uncompensated flow. The auction maximizes bid value subject to those limits, a pure linear program, and `μ_l`, the dual on each limit, prices every path ([M06 §9.1, §6](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf); [BPM-004 §10.1.3, §4.10.7](https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip); [Hogan, 2002](https://belfercenter.org/sites/default/files/pantheon_files/files/publication/Financial%20Transmission%20Right%20Forumulations.pdf)). A counterflow obligation creates room. An option does not, because the test ignores option counterflow. That is why PJM limits option paths.

If the day-ahead market uses the same network as the auction, congestion revenue covers the rights. When an outage cuts a limit after the auction, the shortfall is the [[Shadow Price|shadow price]] times the lost MW. NYISO bills that product to the owner of the outage in Formula N-5 ([NYISO OATT 20.2.4.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf)). PJM spreads it across holders. So a trader should price a path's expected payout from the outage schedule. PJM's hourly formula:

$$
\rho_h = \min\left(1,\ \frac{\max\left(CR^{DA}_h + JOA_h - \sum_{p:\,TA<0} TA_{p,h},\ 0\right)}{\sum_{p:\,TA>0} TA_{p,h}}\right)
$$

`CR^DA` is day-ahead congestion revenue, `JOA` [[Market-to-Market Coordination|market-to-market]] value with neighbors, and negative targets are paid in full ([M28 §8.4.2 to §8.4.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf)). With $24,000 of revenue, targets of +$24,000 and +$10,000 and one of -$4,000, the pool is $28,000 and `ρ` is 82.35%, so the positive holders are short $6,000 until month-end and year-end excess flows arrive.

**Example F (illustrative volume, cited price).** Buy a 100 MW, 24-hour FTR for a 720-hour month at $0.44/MWh, the average monthly auction price in PJM's 2025/26 period ([§13](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)). Cost is 72,000 × 0.44 = $31,680. If day-ahead congestion from source to sink averages +$2.00, the holder receives $144,000 and nets $112,320, or $95,040 at an 88% payout. If it averages -$1.00, the holder pays $72,000 and is down **$103,680**. The buyer's loss is not capped at the premium. That difference from an option is what made [[GreenHat Energy|GreenHat]]'s portfolio dangerous.

Now the real prices. In PJM's 2026/27 Annual Auction, Round 4, Western Hub to DOM cleared at $101,775.77/MW-year for a 24-hour obligation, or $11.62/MWh over 8,760 hours, and $15.56/MWh on-peak ([PJM auction files](https://www.pjm.com/markets-and-operations/ftr), read in a companion note). The market paid more than $11/MWh to own that spread for a year.

The names and the money differ by market:

| Market | Right | Pays on | Auction revenue goes to | Shortfall falls on | Latest result |
|---|---|---|---|---|---|
| PJM | FTR, ARR | DA congestion price difference | ARR holders | FTR holders | 2025/26 fully paid, $762.0M surplus to ARR holders ([§13, p.65](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)) |
| MISO | FTR, ARR, obligations only | DA congestion component difference | ARR holders | FTR holders | 2025 fully funded ([IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)) |
| [[Southwest Power Pool\|SPP]] | TCR, ARR | Not read in the protocols | ARR holders | TCR holders | 2025 TCR funding 85%, a $358M shortfall, ARR funding 128% ([MMU, pp.15, 164-165](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)) |
| NYISO | TCC | Congestion price difference, Formula N-4 | Transmission owners | Transmission owners | 2025: $62M surpluses, $31M shortfalls ([NYISO SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)) |
| ERCOT | CRR, [[Point-to-Point Obligation\|PTP obligation]] | Whole settlement point price spread | [[Load-Serving Entity\|LSEs]] through CARD | Targeted CRRs, then pro rata, with the fund capped at $10M | 2025 surplus about $293M, derations cost $33M ([IMM, pp.88-91](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)) |
| [[ISO New England\|ISO-NE]] | FTR | DA congestion component difference | Entities that paid congestion | FTR holders | Not read ([Market Rule 1](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf)) |
| [[California Independent System Operator\|CAISO]] | CRR | Not read | Not read | Not read | caiso.com did not resolve from here |

ERCOT offers only 90% of forecast transmission capability in CRR auctions and sells less in long-term auctions ([IMM, pp.87, 90](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). Its PTP obligations, a day-ahead purchase that pays the real-time spread, paid 10.9% more in real time than their day-ahead cost in 2025 against 7.5% in 2024, and bid volume has grown 258% in a decade ([IMM, pp.77-78](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

PJM also has a [[FTR Forfeiture Rule|forfeiture rule]] for the obvious trick of using virtuals to inflate an FTR. If a holder's cleared virtuals load a binding constraint by more than the greater of 0.1 MW or 10% of its limit, and the FTR's day-ahead spread exceeds its real-time spread, the holder forfeits the attributable credit ([OA Schedule 1 §5.2.1](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf)). Forfeitures were $6.7 million in 2025/26, up 67.2% ([§13, Table 13-56](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)).

### Virtuals

A virtual is a day-ahead position the market closes automatically at real time. An INC sells day-ahead and buys back, and a DEC does the reverse. An [[Up-to Congestion Transaction|up-to-congestion transaction]] (UTC) pairs an INC at the source with a DEC at the sink:

$$
\Pi^{INC} = q\left(P^{DA} - \overline{P}^{RT}\right) - q\,u, \qquad \Pi^{UTC} = q\left[\left(\overline{P}^{RT}_{k} - \overline{P}^{RT}_{s}\right) - \left(P^{DA}_{k} - P^{DA}_{s}\right)\right] - q\,u
$$

`q` is cleared MW for the hour, `P^DA` the day-ahead LMP, the barred `P^RT` the mean of twelve five-minute LMPs because PJM flat-profiles the hourly MW ([M28 §3.8](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf)), `u` the [[Uplift|uplift]] rate in USD/MWh, and `s` and `k` the source and sink. PJM UTC bids must fall within plus or minus $50/MWh, and since a February 2018 FERC order UTCs are limited to hubs, residual metered load and interfaces, now 46 aggregates ([OA Schedule 1 §1.10.1A](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf); [§3, pp.44, 51](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)).

Uplift is the virtual trader's bid-ask spread. Each rate is a pool of make-whole payments divided by a volume, computed after the fact. A PJM INC pays the RTO [[Uplift Deviation Rate|deviation rate]], the regional deviation rate, the [[Lost Opportunity Cost|lost opportunity cost]] rate and the canceled resources rate. UTCs have paid uplift since Nov. 1, 2020 and are treated like [[Decrement Bid|DECs]] at the sink ([§4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf); [§3, pp.51, 70](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)).

**Example G (illustrative prices, real uplift rates).** A 50 MW INC in PJM East sells at $62.40. The twelve real-time intervals average $55.09. Gross is $365.42. At H1 2026 average rates, uplift is 1.288 + 0.958 + 0.875 = $3.121/MWh, or $156.05, and net is **$209.37**. A DEC at the same prices nets -$521.47. The band where neither side wins is about $6.24 wide. In H1 2025 the same East INC paid $0.817/MWh ([Table 4-13](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf)), so the hurdle rose 3.8 times.

**Example H, a UTC (illustrative).** 100 MW. Day-ahead source $31.20 and sink $44.70, real-time $30.10 and $50.90. Gross is 100 × (20.80 - 13.50) = $730, uplift $224.60 and net **$505.40**. If a line trips and the real-time spread is $200 against $3 day-ahead, that 100 MW makes $19,700 in the hour. This happened at scale. PJM's [[Dominion Hub]] to DOM_RESID_AGG path made $25.6 million in H1 2026, most of it on May 26, when emergency outages hit the Greenway-Roundtable lines in [[Data Center]] Alley ([§3, p.50](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)). ICE next-day PJM West for that date had traded at $57.83 ([EIA/ICE](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx)).

Virtuals are also credit-screened before they clear. PJM's exposure uses a [[Nodal Reference Price]], the 97th percentile of the day-ahead minus real-time differential at that node, and UTCs use a percentile of the historical spread ([OATT Attachment Q §VI.A.2](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf)). MISO has no spread product, so its traders build one from offsetting virtual supply and demand, which the monitor calls [[Matched Virtual Transaction|matched transactions]]. They avoid [[Revenue Sufficiency Guarantee|RSG]] deviation charges, carry no energy price risk and averaged 1,694 MW in 2025 ([MISO IMM, p.62](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)).

### Basis, shape and volume

[[Hub-to-Node Basis|Hub-to-node basis]] is congestion plus losses, with energy cancelling:

$$
B_{n,h} = LMP_{n,h} - LMP_{H,h} = \left(C_{n,h} - C_{H,h}\right) + \left(L_{n,h} - L_{H,h}\right)
$$

Two real day-ahead hours for Oct. 30, 2026, hour ending 18, show why an FTR is only half a hedge. At ISO-NE's `UN.ALTRESCO13.8ALTR` node the basis to the Internal Hub was -$1.90, and all of it was losses, so an FTR would pay nothing ([ISO-NE file](https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261030.csv)). At MISO's `EAI.WSTMMP.ARR` the basis to Indiana Hub was +$32.14: +$35.93 congestion and -$3.79 losses ([MISO file](https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv)).

Gas has its own basis market. ICE [[Open Interest|open interest]] on Oct. 27, 2026, in 2,500 MMBtu lots, was 926,082 at [[AECO Hub|AECO]], 896,663 at [[Houston Ship Channel]], 741,417 at Waha and 736,824 at [[Eastern Gas South|Dominion South]] ([CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json)). Waha is still live: NGI reported El Paso force majeures cutting capacity at one point to 180 MMcf/d from 616.8, restored to about 552 on Oct. 29 ([NGI, Oct. 30, 2026](https://naturalgasintel.com/news/epng-outages-jolt-san-juan-gas-prices-keep-waha-basis-risk-elevated/)).

Renewable hedges show how the same fixed price can put risk in different places. A fixed-volume "[[Fixed-Shape Hedge|bank hedge]]" is the most tested merchant wind structure and is especially common in ERCOT. The project is paid at the node but settles at the hub, owes a fixed hourly volume whether or not it generates, and may have the wrong hourly profile. Volume is typically set at the P99 hourly profile. A [[Virtual Power Purchase Agreement|synthetic PPA]] pays on a percentage of actual output, which removes volume, shape and curtailment risk and can settle at the node. A proxy revenue swap also hedges wind speed ([Bartlett, RFF WP 19-06, pp.11-13](https://www.rff.org/documents/2008/WP_19-06_Bartlett.pdf)).

A companion note ran six illustrative solar hours at a $28 contract, 270 MWh in total, $5,800 of hub-weighted revenue and $2,480 of node-weighted revenue:

| Structure | Developer USD | USD/MWh | Basis | Shape | Volume |
|---|---:|---:|---|---|---|
| Busbar physical or node-settled virtual PPA | 7,560 | 28.00 | Buyer | Buyer | Buyer |
| Hub-settled, as-generated virtual PPA | 4,240 | 15.70 | Developer | Buyer | Buyer |
| Hub-settled, flat block | 770 | 2.85 | Developer | Developer | Developer |

The same headline price paid $28.00, $15.70 or $2.85 depending only on settlement terms. Hub capture in that example was $21.48 against a $34.33 around-the-clock average, a 62.6% [[Value Factor|capture rate]].

**Example I, a fixed-shape wind hedge in Uri (illustrative volume, cited price).** A wind farm owes 40 MW in an hour at a $25 fixed price. Blades ice and it makes 5 MW. The hub prints $9,000/MWh, the level ERCOT held through mid-morning Feb. 19, 2021 ([ERCOT IMM 2021, p.11](https://www.potomaceconomics.com/wp-content/uploads/2022/05/2021-State-of-the-Market-Report.pdf)). The swap costs (9,000 - 25) × 40 = $359,000. Generation earns $45,000. The hour loses **$314,000**. A [[P99 Generation Profile|P99 volume]] limits how often this happens and cannot cap the loss when it does.

**Example J, a block hedge against load shape (illustrative).** A retailer buys 100 MW on-peak at $65 and its load is 130 MW in one spike hour at $1,000. The 30 MW overage costs $30,000 for that hour, the same money as about 460 MWh at the hedge price. In 2026, PJM Western Hub passed $1,000 in at least one five-minute interval on 32 days through Sept. 29 ([CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)). That is the demand behind dailies and hourlies.

Shape has moved. ERCOT's peak prices shifted from the 4 to 5 p.m. [[Gross Load|gross load]] peak to 7 to 9 p.m., the [[Net Load|net load]] peak ([ERCOT IMM, p.27](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). In California a Cal-27 [[North Path 15 Trading Hub|NP15]] strip spreads higher gas costs across all 8,760 hours even as gas sets the price in fewer of them, so a flat strip overpays daytime load, says CBRE, which advises buyers ([CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)).

### Options

Black's 1976 model prices a European option on a forward ([Black, 1976](https://doi.org/10.1016/0304-405x(76)90024-6)):

$$
c = e^{-rT}\left[F N(d_1) - K N(d_2)\right], \qquad d_{1,2} = \frac{\ln(F/K) \pm \tfrac12\sigma^2 T}{\sigma\sqrt{T}}
$$

`F` is the future and `K` the strike in USD/MWh, `σ` [[Implied Volatility|implied volatility]], `T` years and `r` the discount rate. With $68 forward, $75 strike, 45% volatility, six months and 4%, the call is $5.84/MWh, or $2,056 on a 352 MWh December lot (illustrative). Listed power options come in two types that carry different risks. ICE's monthly option on PMI is American and exercises into the future two business days before the month. Its [[Average Price Option|average-price option]] is European and settles on the month's realized average ([ICE](https://www.ice.com/products/6590526); [ICE](https://www.ice.com/products/65898926)). The average-price option therefore carries delivery-month volatility that the monthly option never sees: a companion note priced it at $8.92/MWh on the same inputs with 60% daily-fixing volatility.

Gas options are deep. NYMEX European-style natural gas options held 829,379 contracts of open interest and [[Calendar Spread Option|calendar spread options]] 86,615 on Oct. 27, 2026 ([CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json)), and Henry Hub options traded a record 811,662 contracts on Jan. 20, 2026 ([CME](https://www.prnewswire.com/news-releases/cme-group-sets-new-record-in-natural-gas-futures-and-options-302667199.html)). Power options exist but are not broken out as separate markets in the [[Commitments of Traders Report|COT]] electricity list. Nodal lists monthly options at eight locations and calendar-year options on Western Hub, AEP-Dayton and NYISO West ([Nodal](https://www.nodalexchange.com/products/power/)). Implied volatilities are commercial data, and I found no public source.

Market design now writes options of its own. ISO-NE's day-ahead ancillary schedules, introduced in March 2025, settle as call options on energy at real-time prices ([ISO-NE EMM 2025, pp.28, 52](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)). Since [[Real-Time Co-Optimization|real-time co-optimization]], ERCOT's day-ahead energy and ancillary positions are strictly financial, and new [[Virtual Ancillary Position|virtual ancillary]] positions hedge the real-time reserve price ([ERCOT IMM, p.14](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

### Credit at the RTO

[[FERC Order 741]], effective Nov. 26, 2010, requires RTOs to shorten billing and settlement to no more than seven days each, cap [[Unsecured Credit Limit|unsecured credit]] at $50 million per participant, eliminate unsecured credit in FTR markets, protect their netting in a bankruptcy, and set minimum participation criteria. For the netting, the final rule gives four options: become the [[Central Counterparty|central counterparty]], take a security interest, propose an equivalent, or set credit on gross obligations ([75 FR 65942, P 116-117](https://www.govinfo.gov/content/pkg/FR-2010-10-27/html/2010-27129.htm)). PJM's FTR requirement under [[PJM Attachment Q|Attachment Q]]:

$$
CR^{FTR} = \max\left\{\max\left(IM - ARR - MTA,\ 0.10\,MWh\right) - RG,\ 0\right\}
$$

`CR^FTR` is required credit in USD, `IM` initial margin from historical simulation at 99%, `ARR` prorated ARR credits held, `MTA` mark-to-auction, `MWh` portfolio volume and `RG` realized gains not yet paid ([OATT Attachment Q §VI.C, stamped 2026-03-10](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf)). With $1.3 million of initial margin, $200,000 of ARR credits, -$150,000 of mark-to-auction, 2 million MWh and $50,000 of realized gains, the requirement is **$1.2 million** (illustrative). The $200,000 volume floor does not bind.

ERCOT sizes collateral on [[Total Potential Exposure]], with TPEA tied to wholesale price variation and TPES tied to CRR positional risk. Collateral held was $6.86 billion in 2025, nearly flat, and participants post well above the minimum to avoid sudden exclusion ([ERCOT IMM, p.76](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). I could not read ERCOT's protocols, so the formula is unconfirmed here.

### Who polices what

| Question | Answer | Source |
|---|---|---|
| Manipulation in jurisdictional power and transmission | FERC, under [[Federal Power Act Section 222\|FPA section 222]] and [[FERC Anti-Manipulation Rule\|18 CFR 1c.2]] | [16 USC 824v](https://www.law.cornell.edu/uscode/text/16/824v); [18 CFR 1c.2](https://www.law.cornell.edu/cfr/text/18/1c.2) |
| Manipulation of natural gas futures | [[Commodity Futures Trading Commission\|CFTC]], exclusively | [*Hunter v. FERC*](https://static.case.law/f3d/711/html/0155-01.html) |
| RTO products | FERC tariffs. CFTC exempted FTRs, energy, capacity and reserve transactions in 2013 and kept anti-fraud and [[Anti-Manipulation Rule\|anti-manipulation authority]]. Each FTR must link to physical transmission capability | [78 FR 19880](https://www.govinfo.gov/content/pkg/FR-2013-04-02/html/2013-07634.htm) |
| [[Speculative Position Limit\|Federal position limits]] | 25 core contracts. Four are energy (NG, CL, HO, RB), limited only in the spot month. No electricity | [CFTC](https://www.cftc.gov/IndustryOversight/MarketSurveillance/SpeculativeLimits/index.htm) |
| Who must register as a swap dealer | Dealing above $8 billion gross notional over 12 months, or $25 million with special entities, with utility operations-related swaps excludable from the second test | [17 CFR 1.3](https://www.law.cornell.edu/cfr/text/17/1.3) |

The NG spot-month federal limit is 2,000 contracts. For cash-settled NG contracts that 2,000 applies per exchange, with another 2,000 across economically equivalent swaps. A trader with no physically settled position may use the [[Conditional Spot-Month Exemption|conditional exemption]], up to 10,000 cash-settled contracts per exchange plus 10,000 OTC ([CFTC](https://www.cftc.gov/IndustryOversight/MarketSurveillance/SpeculativeLimits/index.htm)). Nodal's own limits apply to spot-month power positions from the close of the trading day before the first of the month, and [[Bona Fide Hedge|bona fide hedge]] exemptions go through its compliance department ([Nodal rulebook, pp.80, 119](https://www.nodalexchange.com/wp-content/uploads/nodal-exchange-rulebook.pdf)).

Two cases define the line on manipulation. In *[[Barclays Bank|Barclays]]*, FERC assessed $435 million against the bank, $18 million against four traders and $34.9 million of disgorgement for Western power trading from November 2006 to December 2008. The allegation was loss-making physical trades in ICE dailies, averaging $117,404 a month in losses, placed to move the [[Daily Gas Index|daily index]] that settled larger financial swaps. FERC Enforcement estimated $34.9 million of unjust profit and $139.3 million of losses to others. The Eastern District of California denied the motion to dismiss in 2015 ([*FERC v. Barclays*](https://static.case.law/f-supp-3d/105/html/1121-01.html)). A physical trade that loses money on purpose to help a financial position is the template. In *[[Powhatan Energy Fund|Powhatan]]*, FERC sought over $29 million in penalties and $4 million in disgorgement for UTC trades allegedly placed to collect transmission credits, and the [[US Court of Appeals for the Fourth Circuit|Fourth Circuit]] held on Feb. 11, 2020 that the five-year clock on suing in district court starts only 60 days after an assessed penalty goes unpaid ([*FERC v. Powhatan*](https://www.ca4.uscourts.gov/opinions/182326.P.pdf)). [[Federal Power Act|FPA]] penalties run up to $1 million a day before inflation adjustment ([16 USC 825o-1](https://www.law.cornell.edu/uscode/text/16/825o-1)).

### What a risk report measures

I found no operator document on desk risk practice, so this paragraph is my understanding of normal method. A book is reported as MWh and MMBtu deltas by hub, block and month, because that is how the contracts settle. Basis and shape appear as separate ladders. VaR sits on top, and a stress run shocks load up, generation down, gas up and basis wider all at once. Uri, Fern and PJM's July and September events all moved those four together. The liquidity question comes last and matters most: how much cash does the book need if the curve moves `X`, and how many days does it take to exit? The question for any hedge is what it does in the 20 worst hours of the year, because that answer usually differs from the annual average.

### Mapping to the Turkish market

The Turkish column rests on [[Energy Exchange Istanbul|EPİAŞ]], Borsa İstanbul and DUY documents read in a companion note, and the mapping is my own. The [[VİOP Electricity Futures|VİOP]] document is from May 2018 and the VEP contract summaries are 2022 uploads, so recheck current sizes and limits.

| US term | Turkish analog | The difference that matters |
|---|---|---|
| Monthly hub future (ICE PMI, Nodal) | VİOP base-load electricity future | Both cash settle on a spot average. A VİOP contract is hours × 0.1 MWh, settles on the simple mean of KPTF, and has no peak block or location ([Borsa İstanbul](https://www.borsaistanbul.com/files/VIOP_Enerji_Emtia_Sozlesmeleri.pdf)) |
| Physical bilateral forward | VEP | Physically delivered in 0.1 MW lots, with the single offer zone "Türkiye", and the position enters the imbalance calculation ([EPİAŞ](https://www.epias.com.tr/wp-content/uploads/2022/05/Aylik-Baz-Yuk-Elektrik-Kontrat-Ozet-Bilgiler.docx); [EPİAŞ settlement](https://www.epias.com.tr/uzlastirma/vadeli-elektrik-piyasasi-uzlastirmasi/)). I found no US exchange [[Futures Contract\|power future]] that delivers into operator settlement |
| Settlement curve | `vep-ggf` on EPTR | Turkey publishes the daily forward index through [eptr2](https://github.com/Tideseed/eptr2). US settlement curves are commercial data at ICE and Nodal, and the public gets open interest from the CFTC |
| INC, DEC, UTC, PTP | None. GÖP against GİP is the working substitute | A position against SMF loses by construction. See below |
| FTR, CRR, TCC | None needed | One PTF means `C_d - C_r = 0`. Turkish congestion cost has no tradable price. It goes through tag-1 instructions and the zero balance account |
| Peak, shaped, daily and hourly futures | None listed | VEP and VİOP are base load only, so solar shape stays open or goes bilateral |
| Options | None found | The VİOP document lists futures only |
| Hub-settled virtual PPA | YEKDEM | The same payoff with PTF as both hub and node, and the system as counterparty. That is my reading of the YEKDEM formula in this repo's EPTR baseline note |
| Toll capacity fee plus spread option | [[Capacity Mechanism\|Capacity mechanism]] eq. (3) | That payment is a long put at TMB and a short put at DMB, so with market margin it floors at the fixed cost. The option reading is mine |
| Uplift as an ex post hurdle | `k` and `l` | Turkey's wedge is known in advance. PJM's rate is computed afterward |

The cleanest contrast is the imbalance formula. While prices are positive:

$$
\Pi^{long} = \left[\min(\pi,\sigma)(1-l) - \pi\right]q < 0, \qquad \Pi^{short} = \left[\pi - \max(\pi,\sigma)(1+k)\right]q < 0
$$

`π` is PTF and `σ` is SMF in TL/MWh, and `q` is MWh. An INC's return has either sign. Here both signs are ruled out, because `min` cannot exceed PTF, `max` cannot fall below it, and the wedge finishes the job.

| Case | Positive price | [[Negative Pricing\|Negative price]] | Bought in GÖP, sat long | Sold in GÖP, sat short |
|---|---:|---:|---:|---:|
| Deficit, PTF 3,000, SMF 3,400, `k` 0.06, `l` 0.03 | 2,910 | 3,604 | -90 | -604 |
| Surplus, PTF 3,000, SMF 2,500, `k` 0.03, `l` 0.06 | 2,350 | 3,090 | -650 | -90 |

Even correctly guessing the direction, the side with the system loses 90 TL/MWh. So the imbalance rule blocks speculation against SMF by design, which protects the balance and leaves GÖP without the convergence trade the US relies on. The Oct. 21, 2026 DUY amendment, Art. 132/E, also bars a participant short of collateral from continuing in bilaterals, VEP, day-ahead or intraday trading (secondary source, [Alomaliye](https://www.alomaliye.com/2026/10/21/elektrik-piyasasinda-teminat-ve-temerrut-kurali-degisti/)). That is the Turkish cousin of an RTO credit stop.

## Who Matters

Physical players are structurally opposed. Generators are long power and short gas, load-servers are short power, and producers are long gas. Financial players earn the risk premium for bridging them, and in [[Financial Transmission Right|FTRs]] they now own almost all of the product.

| Player | Natural position | Earns | Pays | Evidence |
|---|---|---|---|---|
| Producers | Long gas, sell forward | [[Trading Hub\|Hub price]] less basis, plus hedge gains | Gathering, transport, margin | Producer/merchant on [[New York Mercantile Exchange\|NYMEX]]: 240,261 long, 243,890 short ([CFTC COT, Oct. 27](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json)) |
| Independent power producers | Long [[Spark Spread\|spark spread]] | Spreads and capacity | Fuel, margin, [[Letter of Credit\|letters of credit]] | [[Vistra]] about 100%, 94% and 72% hedged for 2026, 2027 and 2028 as of Aug. 3 ([8-K, seen as a search summary](https://www.sec.gov/Archives/edgar/data/0001692819/000169281926000017/vistra-20260630xearningsre.htm); [Pulse 2.0](https://pulse2.com/vistra-94-of-2027-generation-hedged-as-it-targets-7-4-billion-7-8-billion-ebitda-opportunity-and-fleet-availability-tops-97/)) |
| Utilities, co-ops, munis | Short power beyond owned supply, hold [[Auction Revenue Right\|ARRs]] for load | Regulated return | Hub, zone and [[Transmission Congestion\|congestion cost]] | 1,626 ARR participants in 131 parents for 2026/27 ([§13, p.6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)) |
| Retailers | Short fixed-price sales | [[Retail Fuel Margin\|Retail margin]] | Blocks, shape and the tail | Several Texas retailers exited after Uri ([ERCOT IMM 2021, p.13](https://www.potomaceconomics.com/wp-content/uploads/2022/05/2021-State-of-the-Market-Report.pdf)) |
| Hyperscalers | Very large, long-dated load | Cost certainty | PPAs, tolls, capacity | [[Google]], [[Amazon]] and [[Microsoft]] entities hold or file for wholesale authority, see below |
| Banks and swap dealers | Intermediate end-user swaps, hedge in futures | Spread and fees | Capital | NYMEX swap dealers 261,910 long, 21,754 short ([CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json)) |
| Trading houses, multi-strategy funds | Physical plus financial, pipeline capacity as optionality | Basis and spreads | [[Firm Transportation\|Firm transport]], plant tolls | [[Citadel Energy Marketing]] and [[Trafigura Trading]] on Iroquois negotiated rates, see below |
| Funds and prop firms | Risk premium, congestion models, convergence | Auction and spread profits | Auction prices, [[Uplift\|uplift]] | 89.2% of [[PJM Interconnection\|PJM]] FTRs held by financial entities in 2025/26 ([§13, p.5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)) |
| Exchanges and clearing houses | Flat | Volume and [[Open Interest\|open interest]] fees | Default waterfalls | Nodal, ICE and CME, see State of Play |
| [[Regional Transmission Organization\|RTOs]] | Not-for-profit counterparty | Nothing | Defaults socialized to members under current rules | [§13, pp.77-78](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| Monitors and regulators | Watch conduct | Nothing | Nothing | [[Federal Energy Regulatory Commission\|FERC]] on power and transmission, [[Commodity Futures Trading Commission\|CFTC]] on derivatives |

PJM's monitor defines financial entities as accounts taking financial positions, typically banks and trading firms, including foreign utilities trading financially. They were 96.6% of cleared INC and DEC MWh in H1 2026 ([§3, pp.47-48](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)) and bought 96.6% of FTRs in monthly auctions in 2025/26 ([§13, p.7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)).

[[NYMEX Henry Hub Natural Gas Futures|NYMEX natural gas]] on Oct. 27, 2026, in contracts, futures and options combined on a delta basis:

| Category | Long | Short | Spreading |
|---|---:|---:|---:|
| Producer/merchant | 240,261 | 243,890 | n/a |
| Swap dealers | 261,910 | 21,754 | 118,572 |
| [[Managed Money Position\|Managed money]] | 199,745 | 405,209 | 526,738 |
| Other reportables | 70,260 | 120,535 | 222,105 |

Source: [CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json). Open interest was 1,698,133. [[Natural Gas Markets Field Guide]] shows the futures-only table, which is why its numbers differ slightly. Managed money's net short of 205,464 is the widest in the 247 weekly reports under this market name, which start Feb. 8, 2022. The previous low was -158,673 on Feb. 20, 2024, and the position widened by 48,616 in the latest week (my arithmetic).

**Generators.** Vistra is the one hedge book I could date twice. It went from about 98%, 89% and 65% hedged for 2026, 2027 and 2028 on May 1 ([8-K, seen as a search summary](https://www.sec.gov/Archives/edgar/data/0001692819/000169281926000011/vistra-20260331xearningsre.htm)) to about 100%, 94% and 72% on Aug. 3. Consolidation is changing who holds those hedges. [[Constellation Energy|Constellation]] closed [[Calpine]] on Jan. 7, 2026 ($26.6 billion, 27,000 MW, $985/kW), NRG closed [[LS Power]] assets on Jan. 30 ($12 billion, 13,000 MW, $923/kW), [[Talen Energy|Talen]] closed Energy Capital assets on June 15 ($3.45 billion, 2,600 MW, $1,327/kW), and LS Power agreed on Mar. 18 to buy 4,400 MW from Constellation for $5 billion ($1,142/kW) ([§7, Table 7-19](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)). Those $/kW figures capitalize the forward spark spread.

**Hyperscalers.** [[Atem Energy|Atem Energy LLC]] filed for [[Market-Based Rate Authority|market-based rate authority]] on Sept. 16, 2025, effective Nov. 16, 2025, in docket ER25-3440 ([FR, Sept. 19, 2025](https://www.govinfo.gov/content/pkg/FR-2025-09-19/html/2025-18173.htm)). I recall press reports linking Atem to [[Meta Platforms|Meta]], but I could not confirm that from a primary source. Google Energy LLC files triennial market power analyses, including for the Northeast on Aug. 17, 2026 ([FR, Aug. 21, 2026](https://www.govinfo.gov/content/pkg/FR-2026-08-21/html/2026-17089.htm)). [[Amazon Energy|Amazon Energy LLC]]'s Northeast triennial was filed June 30, 2026 under AZ721 LLC ([FR, July 9, 2026](https://www.govinfo.gov/content/pkg/FR-2026-07-09/html/2026-13885.htm)). [[Microsoft Energy|Microsoft Energy LLC]] revised its tariff effective July 31, 2025 ([FR, Aug. 4, 2025](https://www.govinfo.gov/content/pkg/FR-2025-08-04/html/2025-14699.htm)). This authority gives them the option to manage their own hedges, resell and schedule. My read is that this matters more for competitive retail and sleeved PPAs than for hub liquidity so far, but I found no volume data.

**Trading houses and funds.** The public record shows the footprint without the profit. Citadel Energy Marketing LLC appears on an Iroquois negotiated rate effective Nov. 1, 2026 ([FR, Oct. 13, 2026](https://www.govinfo.gov/content/pkg/FR-2026-10-13/html/2026-20853.htm)), as does Trafigura Trading LLC ([FR, Oct. 2, 2026](https://www.govinfo.gov/content/pkg/FR-2026-10-02/html/2026-20217.htm)). Taking firm pipeline capacity is buying basis optionality, the gas equivalent of holding an FTR. [[Hartree Partners|Hartree Partners LP]] filed a change in status alongside Newark Energy Center entities on July 31, 2026 ([FR, Aug. 14, 2026](https://www.govinfo.gov/content/pkg/FR-2026-08-14/html/2026-16632.htm)). [[Merrill Lynch Commodities]] files triennials ([FR, Jan. 6, 2025](https://www.govinfo.gov/content/pkg/FR-2025-01-06/html/2024-31653.htm)), and [[DC Energy]] commented on an [[Southwest Power Pool|SPP]] tariff filing in 2025 ([FR, June 27, 2025](https://www.govinfo.gov/content/pkg/FR-2025-06-27/html/2025-11947.htm)).

**Who pays whom in PJM's 2025/26 FTR market**, a closed planning period:

| Flow | Amount | Source |
|---|---:|---|
| Day-ahead hourly [[Congestion Revenue\|congestion revenue]] collected | $5,652.3M | [Table 13-47, p.65](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| FTR target allocations, net | $5,130.3M | same |
| [[FTR Auction\|FTR auction]] revenue paid by buyers, all auctions | $2,158.1M | same |
| ARR target allocations of ARR holders (load), all residual ARRs included | $1,918.1M | [Table 13-10, p.23](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf), read 2026-12-28; Table 13-47 prints $1,885.5M, which leaves part of the residual ARRs out |
| Remaining surplus distributed to ARR holders | $762.0M | [pp.8, 65](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| FTR profits, all participants | $2.2B, up from $897.3M | [p.8](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| of which financial entities | $1,578.4M | [Table 13-33, p.47](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| of which physical plus physical ARR | $595.3M | same |
| Share of congestion offset for load | 55.7%, and 65.7% cumulative since 2011/12 | [p.4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| Monitor's "underpayment" of load | $2.2B, largest in a single period, and $7.1B since 2011/12 | same |

So in PJM, load is the short seller of a right it mostly does not price, and financial firms hold the long side. The monitor's framing is one-sided, but the arithmetic of who holds what is not in dispute. January 2026 alone produced FTR revenue of $1,359.7 million against $996.0 million of target allocations ([Table 13-48, p.65](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)). One storm can decide a planning period, which makes an FTR portfolio long the tail and leaves load, as ARR-based seller, short it.

**Elsewhere.** In [[Electric Reliability Council of Texas|ERCOT]], buyers pay CRR auction prices, ERCOT passes the revenue to [[Load-Serving Entity|LSEs]] through CARD, and day-ahead congestion rent funds CRR payments. In aggregate CRRs have been profitable every year except 2024, a 1.5% loss, and profitability rose almost 21% in 2025 while auction revenue grew almost 6% ([ERCOT IMM, pp.88-90](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). In [[Midcontinent Independent System Operator|MISO]], day-ahead congestion was $1.6 billion in 2025, up 27%, about 72% of real-time congestion value, and FTRs were fully funded. Prompt-month forward-flow FTRs sold $26 million below day-ahead value and counter-flow buybacks cost $48.6 million over value, up 82% ([MISO IMM, pp.83-84](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). In SPP, LSEs in aggregate were over-hedged at 158% of total congestion cost ([SPP MMU, pp.164-165](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)).

## Where the Money Is

| Pool | Size | Who keeps it | What moves it |
|---|---|---|---|
| Forward risk premium | [[Electric Reliability Council of Texas\|ERCOT]] day-ahead premium $1.17/MWh in 2025, with a $12/MWh average absolute difference ([IMM, p.72](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)) | Whoever sells the hedge | Demand and price volatility |
| Winter gas premium in New England | Average premium over [[Tetco M3]] forwards rose from $31/MWh (2016-2021) to $70/MWh (2022-2026) ([ISO-NE EMM, p.35](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)) | Sellers of winter hedges | Pipeline constraints |
| [[Transmission Congestion\|Congestion]] modelling | [[PJM Interconnection\|PJM]] [[Financial Transmission Right\|FTRs]] $2.2B in 2025/26. Top 5 financial firms took $640M at $0.55/MWh on 18.1% of financial MWh ([Table 13-34, p.48](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)) | Financial entities, 73% of profit (my arithmetic) | Outages, storms, new load |
| Day-ahead to real-time | PJM H1 2026 profits $58.1M INC, $26.7M DEC, $77.2M UTC, against $29.8M, $39.9M and $49.1M of [[Uplift\|uplift]] paid ([§3, p.75](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)). [[Southwest Power Pool\|SPP]] $261M gross and $123.3M net in 2025 ([MMU, p.79](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)) | Financial entities | Forecast errors, uplift rates |
| Market design rents | [[Fast-Start Pricing\|Fast-start pricing]] moved cumulative PJM virtual profits by -$504.3M for [[Increment Offer\|INCs]], +$615.7M for [[Decrement Bid\|DECs]] and +$22.1M for [[Up-to Congestion Transaction\|UTCs]] from Sept. 1, 2021 through June 30, 2026 ([§3, p.76](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)) | Whoever models the rule change | Tariff changes |
| Asset optionality | New CC theoretical [[Inframarginal Rent\|energy margin]] for H1 2026: $101,831/MW in [[American Electric Power\|AEP]], $166,823/MW in [[Arizona Public Service\|APS]] ([§7, Table 7-6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)). Deals at $727 to $1,991/kW ([Table 7-19](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)) | Owners and tollers | Forward [[Spark Spread\|spark spread]], capacity |
| Exchange fees | CME energy ADV 3.1M in September, up 37% ([CME](https://www.prnewswire.com/news-releases/cme-group-reports-record-average-daily-volume-for-september-and-q3-driven-by-growth-across-asset-classes-302897134.html)). Nodal [[Open Interest\|open interest]] notional $173B on both sides on July 31 ([Nodal](https://www.nodalexchange.com/nodal-exchange-achieves-new-records-in-power-and-environmental-markets-in-july/)) | Exchanges | Volatility, new products |
| Trading house profit | Not public in anything I could reach | [[Vitol]], Mercuria, [[Trafigura]], [[Citadel]] and peers | Basis, storage, tolls |

The money goes to whoever prices the tail better. Financial entities earned $1.58 billion on PJM FTRs in 2025/26. All holders together earned about what they paid at auction, $2.2 billion on $2.16 billion, or roughly a 100% return in one year (my arithmetic, and a rough one because the two figures come from different tables). Profits are lumpy, though. Financial entities lost money in 2019/20 once [[GreenHat Energy|GreenHat]] is counted, and made $227 million in 2023/24 ([Table 13-33](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)). 2024 was the least profitable year ever for PJM UTCs ([§3, p.72](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)), and 90.2% of FTR participants, weighted by MW, were profitable in 2025/26 ([§13, p.48](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)). A single year says little. A storm year says even less.

The virtual pool is smaller and thinner than it looks. [[Midcontinent Independent System Operator|MISO]]'s 2025 virtual profit averaged $0.59/MWh gross: $0.66 for financial participants and $0.06 for physical ([MISO IMM, p.62](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). In PJM, uplift took $49.1 million against $77.2 million of UTC profit in H1 2026, and one day, May 26, supplied $24.5 million ([§3, p.12](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)). Monitors separate convergence from rent. MISO's labels $103.1 million of 2025 virtual profit "rent seeking" from unmodeled constraints or loss factors, against $22.5 million of net convergent profit (sum mine, [Table 3, p.63](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)).

Asset-backed optionality is the largest pool that nobody reports. A 500 MW [[Combined-Cycle Gas Turbine|combined cycle]] in AEP at the monitor's theoretical H1 2026 figure would have made about $50.9 million of energy margin in six months, before capacity revenue (my arithmetic). The monitor labels these figures theoretical, and real plants have outages and fuel limits ([§7, pp.1-2, 5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)). Tolls split that value between owner and offtaker on terms nobody publishes.

## State of Play

Three shifts define 2024 to November 2026. [[PJM Interconnection|PJM]] moved from a gas-priced market to a scarcity-priced one, and forwards followed. [[Winter Storm Fern]] set the highest [[Henry Hub]] spot print in [[Energy Information Administration|EIA]]'s daily series. And the [[Commodity Futures Trading Commission|CFTC]] turned deregulatory with a single sitting member, cutting reporting and taking new products case by case, while [[Speculative Position Limit|position limits]] stayed as written in 2020.

### Latest figures

| Metric | Latest | As of | Source |
|---|---|---|---|
| Henry Hub spot | $2.76/[[Million British Thermal Units\|MMBtu]]. $2.52 on Oct. 26, and an October high of $3.30 on Oct. 15 | Oct. 27, 2026 | [EIA](https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm) |
| [[New York Mercantile Exchange\|NYMEX]] December gas | Slid below $2.850 intraday | Oct. 30, 2026 | [NGI](https://naturalgasintel.com/news/winter-on-the-ropes-natural-gas-bulls-feel-the-punch/) |
| [[Working Gas\|Working gas]] | 3,724 Bcf, +38 against the five-year average, -147 against last year | Oct. 23, 2026 | [EIA](https://ir.eia.gov/ngs/ngs.html) |
| EIA Henry Hub forecast | $3.16 for 2027. January 2026 averaged $7.72 | Oct. 2026 [[Short-Term Energy Outlook\|STEO]] | [EIA](https://www.eia.gov/outlooks/steo/archives/oct26.pdf) |
| [[NYMEX Henry Hub Natural Gas Futures\|NYMEX NG]] [[Managed Money Position\|managed money]] | Net short 205,464, with 526,738 spreading | Oct. 27, 2026 | [CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json) |
| NYMEX and ICE gas scale | NYMEX NG 17.0B MMBtu of [[Open Interest\|open interest]], [[ICE Henry LD1 Futures\|ICE LD1]] 19.7B MMBtu | Oct. 27, 2026 | [CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json), my arithmetic |
| PJM load-weighted RT [[Locational Marginal Pricing\|LMP]] | $75.03/MWh year to date. September $82, against $44 and $32 in the prior two Septembers. 93 shortage intervals in September | Oct. 28, 2026 deck | [PJM](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf) |
| [[PJM Western Hub]], EIA | $60.09 in 2025, $84.95 2026F, $79.03 2027F | Oct. 2026 STEO | [Table 7a, p.45](https://www.eia.gov/outlooks/steo/archives/oct26.pdf) |
| [[ERCOT North Hub\|ERCOT North]], EIA | $37.33, $33.68, $34.58 | same | same |
| [[ISO-NE Internal Hub]], EIA | $75.58, $74.02, $69.54 | same | same |
| Western Hub forwards | [[Calendar Strip\|Cal-28]] above $75, from about $55 in January. Cal-30 about $70. Day-ahead 2026 average $72.87 | About Oct. 1, 2026 | [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review) |
| ERCOT North forwards | Summer on-peak Cal-27 and Cal-28 down about $25 in six weeks | Late Sept. 2026 | [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review) |
| [[North Path 15 Trading Hub\|NP15]] Cal-27 | About $16/MWh, or 52%, above the 2026 year-to-date index | Early Oct. 2026 | [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review) |
| PJM [[FTR Auction\|Annual FTR Auction]] | 2026/27 [[Generator Net Revenue\|net revenue]] $3,755.8M, up 98.2% from $1,895.3M | 2026 auction | [§13 Table 13-47, p.65](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf), read 2026-12-28; the overview on p.8 prints $1,875.3M, which does not give 98.2% |
| PJM [[Revenue Adequacy\|FTR funding]] | September payout 88% (-$57.4M). 2026/27 planning period 100% (+$279.1M) | Oct. 28, 2026 deck | [PJM, slide 48](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf) |
| Nodal power | Open interest 1.431B MWh and "~55%" share, Q3 volume 693.3M MWh. 1.506B in June, 1.475B in July, 1.451B in August | Sept. 30, 2026 | [Sept.](https://www.nodalexchange.com/nodal-exchange-achieves-growth-in-all-markets-in-september-2026/); [Aug.](https://www.nodalexchange.com/nodal-achieved-growth-in-power-gas-and-environmental-markets-in-august-2026/); [July](https://www.nodalexchange.com/nodal-exchange-achieves-new-records-in-power-and-environmental-markets-in-july/); [H1](https://www.nodalexchange.com/nodal-exchange-achieves-strong-performance-in-power-gas-and-environmental-futures-in-the-first-half-of-2026/) |
| Nodal gas | Q3 297.2M MMBtu, +63%. Open interest 40M MMBtu, +338% | Sept. 30, 2026 | [Nodal](https://www.nodalexchange.com/nodal-exchange-achieves-growth-in-all-markets-in-september-2026/) |
| ICE energy | Q3 energy ADV +18%, North American gas ADV +9%. In September, energy ADV +26%, OI +4%, North American gas OI +7% | Oct. 5, 2026 | [ICE](https://s2.q4cdn.com/154085107/files/doc_news/Intercontinental-Exchange-Reports-September-and-Third-Quarter-2026-Statistics-2026.pdf) |
| CME energy | September ADV 3.1M, +37%. Henry Hub futures 602,000, +20%. Q3 energy 2.7M, +16% | Oct. 2, 2026 | [CME](https://www.prnewswire.com/news-releases/cme-group-reports-record-average-daily-volume-for-september-and-q3-driven-by-growth-across-asset-classes-302897134.html) |
| [[Electric Reliability Council of Texas\|ERCOT]] collateral | $6.86B | 2025 | [IMM, p.76](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| CFTC | Chairman [[Michael Selig\|Selig]] is the only commissioner listed on a five-seat body | Oct. 2026 | [CFTC](https://www.cftc.gov/About/Commissioners/index.htm) |

Venues split by region. On Oct. 27, 2026 Nodal led PJM with 2.58 million lots to ICE's 1.90 million, while ICE led ERCOT with 1.07 million lots to Nodal's 0.31 million ([CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json), my sums, and lots are not equal in MWh).

Nodal's open interest and notional imply an average price of about $55.0/MWh at end-2025, $53.7 in March, $55.2 in May and $58.6 in July 2026 (my arithmetic: notional ÷ (2 × MWh), from [year-end](https://www.nodalexchange.com/nodal-exchange-achieves-year-end-records-in-power-and-environmental-markets-in-2025/) and [monthly](https://www.nodalexchange.com/press-releases/) releases). That mixes hubs and tenors, so read the direction and ignore the level.

### What changed, in date order

| Date | Event | Source |
|---|---|---|
| Oct. 30, 2024 | Henry Hub futures open interest hits 1.73M, with a record 25% of trading from outside the US. Nov. 8: 1,801,183 | [CME](https://www.prnewswire.com/news-releases/henry-hub-futures-reach-record-open-interest-as-international-demand-soars-302293257.html); [CME](https://www.prnewswire.com/news-releases/cme-group-sets-new-open-interest-record-in-henry-hub-natural-gas-futures-302868089.html) |
| 2024 | Least profitable year ever for PJM [[Up-to Congestion Transaction\|UTCs]]. ERCOT [[Financial Transmission Right\|CRRs]] lose about 1.5% | [§3, p.72](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf); [ERCOT IMM, p.89](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| Mar. 2025 | [[ISO New England\|ISO-NE]] [[Day-Ahead Ancillary Service\|day-ahead ancillary services]] begin | [ISO-NE EMM, pp.28, 52](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf) |
| July 2025 | PJM ARR funding deficient for the first time, made whole by period end | [§13, p.6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| Sept. 30, 2025 | CFTC no-action [[CFTC Staff Letter 25-35\|letter 25-35]] for [[Electron Exchange]]'s cash-settled electricity binary options | [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9135-25) |
| Dec. 5, 2025 | ERCOT [[Real-Time Co-Optimization\|RTC+B]] goes live and day-ahead positions become strictly financial. [[Calpine]] had dropped its [[Voluntary Mitigation Plan]] during its merger, leaving only [[Luminant]]'s | [Yes Energy](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb); [ERCOT IMM, pp.14, 142](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| Dec. 19, 2025 | [[CFTC Staff Letter 25-51\|CFTC staff letter 25-51]]: pilot excludes certain Energy Commodity End User Swaps from the [[Swap Dealer De Minimis Threshold\|swap dealer de minimis]] calculation, with monthly reporting | [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9161-25) |
| Dec. 22, 2025 | Michael Selig sworn in as CFTC chairman | [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9164-25) |
| Jan. 8, 2026 | Nodal launches its first [[Daily Power Future\|power dailies]] | [Nodal](https://www.nodalexchange.com/nodal-exchange-announces-launch-of-power-daily-futures-contracts/) |
| Jan. 20 | CME natural gas complex volume record, 2,576,346 contracts | [CME](https://www.prnewswire.com/news-releases/cme-group-sets-new-record-in-natural-gas-futures-and-options-302667199.html) |
| Jan. 22 | PJM Members Committee approves minimum credit reform: FTR participants' tangible net worth minimum doubles from $1M to $2M, others' from $500,000 to $1M, with later escalators, starting the first Dec. 31 after [[Federal Energy Regulatory Commission\|FERC]] approval | [§13, p.77](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| Jan. 23 and 26 | Henry Hub spot $30.72, then $25.01, the two highest values in EIA's daily series, above Uri's $23.86 | [EIA](https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm) |
| Jan. 26 to 30 | ICE next-day PJM West, by delivery date: $412.84, $1,014.40, $569.86, $482.08, $370.26. Mass Hub for Jan. 28: $626.71. [[Midcontinent Independent System Operator\|MISO]] gas cost reaches $549/MWh-equivalent on Jan. 27 from $25 on Jan. 20 | [EIA/ICE](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx); [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67705) |
| January | PJM [[Increment Offer\|INCs]] make $83.1M and [[Decrement Bid\|DECs]] lose $55.2M, so day-ahead cleared above real-time in aggregate | [§3, p.75](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf) |
| Mar. 3 and 6 | CME energy volume records, 8.3M contracts on Mar. 6, on "geopolitical shifts" | [CME](https://www.prnewswire.com/news-releases/cme-group-energy-complex-reaches-all-time-daily-volume-record-of-8-3-million-contracts-302708145.html) |
| Mar. 24 | [[FERC Order 917]] on [[Electric Quarterly Report]] filing | [FR](https://www.federalregister.gov/documents/2026/03/24/2026-05709/order-no-917-filing-process-and-data-collection-for-the-electric-quarterly-report) |
| Apr. to May | PJM [[2026 27 PJM Annual FTR Auction\|2026/27 Annual FTR Auction]] doubles revenue while buy and self-scheduled bids fall 34.1% in MW | [§13, pp.7-8](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| May 26 | Emergency outages in [[Data Center]] Alley give UTCs $24.5M in a day | [§3, pp.12, 72](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf) |
| June 22 | CFTC asks for comment on 24/7 energy futures and [[Perpetual Futures\|perpetuals]] | [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9259-26) |
| July 2 | PJM load 162.7 GW, Western Hub $2,459/MWh, BGE and PEPCO above $3,000 | [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review) |
| July 9 | CFTC stays CME's self-certified 24/7 crude contract | [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9265-26) |
| July 13 | CFTC final rule eases uncleared margin for seeded funds and widens eligible collateral | [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9266-26) |
| July 17 | CFTC ends routine [[Large Trader Reporting\|Part 20]] large trader reporting for physical commodity swaps, keeping recordkeeping and special calls | [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9269-26); [FR](https://www.govinfo.gov/content/pkg/FR-2026-07-21/html/2026-14710.htm) |
| July 22 | ERCOT demand record of 91.3 GW, met without stress | [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review) |
| Aug. 3 | Texas governor's letter pausing data center connection studies knocks ERCOT forwards | [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review) |
| Aug. 11 to Sept. 3 | [[Compute Futures\|Compute derivatives]] arrive. CME and [[Silicon Data]] plan two GPU rental futures for Oct. 5. The CFTC asks for comment by Oct. 20, doubting commodity characteristics such as fungibility. Nodal and [[Compute Desk]] announce their own plan | [CME](https://www.prnewswire.com/news-releases/cme-group-and-silicon-data-to-launch-compute-futures-on-october-5-to-unlock-new-way-to-hedge-ai-risks-302848593.html); [FR](https://www.govinfo.gov/content/pkg/FR-2026-08-21/html/2026-17163.htm); [Nodal](https://www.nodalexchange.com/nodal-exchange-and-compute-desk-to-launch-compute-futures-contracts/) |
| Aug. 26 | CME plans cash-settled wind power futures and options for Q4, pending review | [CME](https://www.prnewswire.com/news-releases/cme-group-enters-wind-market-with-contracts-designed-for-renewable-energy-hedging-302860083.html) |
| Aug. 31 | Nodal launches 168 [[Hourly Power Future\|hourly power futures]] | [Nodal](https://www.nodalexchange.com/nodal-exchange-announces-launch-of-power-hourly-futures-contracts/) |
| Sept. 1 | NYMEX Henry Hub futures open interest record, 1,807,497. Futures and options combined peak at 1,853,483 on Sept. 22 | [CME](https://www.prnewswire.com/news-releases/cme-group-sets-new-open-interest-record-in-henry-hub-natural-gas-futures-302868089.html); [CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json) |
| Sept. 16 | With more than 20 GW on [[Refinery Turnaround\|planned maintenance]], Western Hub hits $4,332/MWh and BGE passes $5,000. ICE next-day for that date had traded at $117.40 | [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review); [EIA/ICE](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx) |
| Oct. 2 | CME suspends its 24/7 10-barrel crude plan after key constituents worried about unintended consequences | [CME](https://www.prnewswire.com/news-releases/cme-group-suspends-plans-to-launch-247-10-barrel-crude-oil-contract-302897449.html) |
| Oct. 13 | Western Hub hourly LMP passes $1,500/MWh at 108 GW [[Peak Demand\|peak load]] with 46 GW planned and 60 GW total outages. ICE next-day had traded at $160.26 | [Yes Energy](https://www.yesenergy.com/blog/planned-outage-pjm-oct-13-price-spike); [EIA/ICE](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx) |
| Oct. 15 | Nodal says [[Paul Cusenza]] retires as CEO on Mar. 15, 2027, with [[Demetri Karousos]] succeeding | [Nodal](https://www.nodalexchange.com/nodal-exchange-announces-executive-leadership-transition/) |
| Oct. 27 | CFTC says [[Commitments of Traders Report\|COT]] moves to twice weekly by end-2026, Monday data on Wednesday and Wednesday data on Friday | [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9316-26) |

The next-day column is worth a second look. Sept. 16 and Oct. 13 were real-time events that the prior day's block barely saw. Hedges struck the day before would not have priced the tail.

### Balance sheets

| Company | Cash posted or margin, June 30, 2026 | History and other | Source |
|---|---|---|---|
| [[Vistra]] | Margin deposits $1,436M | $3,137M at end-2022, $406M at end-2024, $1,133M at end-2025 | [XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001692819.json) |
| [[Constellation Energy\|Constellation]] | Cash collateral posted $2,456M, [[Letter of Credit\|letters of credit]] $4,161M | Cash $635M at end-2024, $1,399M at end-2025. Letters of credit rose from $2,085M to $4,544M in Q1 2026, the quarter it closed Calpine | [XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001868275.json) |
| NRG | Cash collateral posted $441M, cash held $167M | | [XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001013871.json) |
| [[Talen Energy\|Talen]] | Cash collateral posted $121M, cash held $42M | | [XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001622536.json) |

Collateral rose with power forwards in 2026 even though gas ended lower, which fits generators being short forwards. Constellation's figures also absorb Calpine, and balance sheet tags do not separate exchange margin from other collateral, so read this as suggestive. The tags also differ by company, so do not rank the four.

PJM recorded four payment and two collateral defaults in H1 2026, and payment defaults were promptly cured ([§13, p.77](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)). MISO's monitor found a $74 million valuation change between June 2024 and December 2025 from redefining aggregate nodes, as data center loads shift load distribution after FTR positions are set ([MISO IMM, pp.86-87](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)).

FERC enforcement was active in MISO [[Demand Response|demand response]] in October 2026: [[Voltus]] paid a $10.9 million penalty plus $7.1 million in profits, [[Big River Steel]] nearly $22 million, [[Northern Indiana Public Service Company|NIPSCO]] and [[Linde]] $66.7 million, and FERC ordered [[Ketchup Caddy]] and its owner to pay about $27 million ([Utility Dive, via sibling note](https://www.utilitydive.com/news/ferc-miso-penalties-demand-side-resource-lmr/873006/)).

### What did not change

Federal position limits. The 2020 rule, published Jan. 14, 2021, and its 2,000-contract NG spot limit remain on the CFTC's page ([CFTC](https://www.cftc.gov/IndustryOversight/MarketSurveillance/SpeculativeLimits/index.htm)). I found no position-limit rulemaking in CFTC press releases through Oct. 27, 2026 ([press list](https://www.cftc.gov/PressRoom/PressReleases)) or in Federal Register CFTC entries through Oct. 29 ([FR](https://www.federalregister.gov/agencies/commodity-futures-trading-commission)). Staff extended aggregation no-action relief on July 18, 2025 ([CFTC](https://www.cftc.gov/PressRoom/PressReleases/9095-25)).

FTR design. All of the PJM monitor's major recommendations remain "Not adopted" as of the Q2 2026 report, some dating to 2012 ([§13, pp.9-10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)).

### What I could not confirm

Web search ran out after four queries in this pass, and the research notes hit the same limit, so the items below stayed open:

- Whether CME's Oct. 5 compute futures began trading. CME's press list through Oct. 27 shows no first-trade notice for them, and its releases I read do not mention them ([CME press list](https://www.prnewswire.com/news/cme-group/)). Absence from a list does not prove a delay.
- Whether CME's wind futures have launched.
- Q3 2026 hedge percentages for Vistra, Constellation, NRG and Talen. None had filed Q3 results by Nov. 1. ICE filed its 10-Q on Oct. 29, but sec.gov filing pages returned 403, so I have no Q3 energy revenue line.
- Current CME and ICE [[Initial Margin|initial margin]] levels, and live bilateral threshold terms.
- ERCOT's protocols, CARD documents and absolute CRR revenue. [[California Independent System Operator|CAISO]]'s CRR and [[Virtual Bidding|convergence bidding]] rules.
- The PJM monitor's Q3 report, so PJM figures stop at June 30 except where the Oct. 28 deck updates them.
- [[CBRE]]'s forward prices come from a broker dataset that I could not check against settlement curves, and CBRE advises buyers.
- Public stakeholder positions from PJM, the [[Financial Marketers Coalition]] or large FTR holders on the monitor's FTR framing.
- Any 2024 to 2026 trading firm failure tied to Fern or to PJM's 2026 prices. I found none, on limited search, so treat this as unknown.

## Live Debates

The sharpest fight is whether FTR profits are a fair return for risk or a transfer from load that a flawed design allows. [[Frequency Regulation|Regulation]] is moving from "how much speculation" to "how much reporting, and what counts as a commodity."

### Are FTR profits a design flaw?

The case for flaw comes mainly from [[PJM Interconnection|PJM]]'s monitor. [[Auction Revenue Right|ARRs]] and [[Self-Scheduled FTR|self-scheduled FTRs]] offset only 55.7% of [[Transmission Congestion|congestion]] in 2025/26. The product is path based while congestion is network based: 90.0% of 2025/26 congestion came from constraints outside the load's zone, but only 21.4% of ARR MW source outside it. The monitor calls FTR financial profits persistent, says competition should erode them, and wants rights to actual congestion assigned to load by node ([§13, pp.4, 9, 45, 76](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)). Academic work supports the broad claim. Opgrand, Preckel, Gotham and Liu find that customers' congestion payments on average greatly exceed auction reimbursements across US markets, and they tie that shortfall to how ARR decisions shape FTR supply ([Energy Journal](https://doi.org/10.5547/01956574.43.3.jopg)).

The other side has real evidence too. The same monitor rates market structure competitive and ownership unconcentrated ([§13, p.5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)). A firm-level New York study found no evidence that generators profit by leveraging downstream market power, and found that a small set of experienced financial traders tended to improve information and liquidity ([Leslie, Energy Economics](https://doi.org/10.1016/j.eneco.2020.105025)). Profits are lumpy, as Where the Money Is shows, and [[Electric Reliability Council of Texas|ERCOT]] buyers lost 1.5% in 2024. O'Keefe argues that the standard clearing mechanism's cross-path competition limits demand reduction, and warns that decentralized FTR sales or bidding-path restrictions could weaken it ([Energy Journal, 2025](https://doi.org/10.1177/01956574241303737)). I did not retrieve PJM's or financial marketers' own responses, so this side is built from data and academics.

The neighbors disagree at the edges. PJM's monitor wants the Long Term FTR product eliminated because it sells rights never offered to ARR holders ([§13, p.9](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)), while ERCOT's says long-dated CRR auctions add hedging opportunities and support forward [[Price Formation|price formation]] ([ERCOT IMM, p.87](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). [[Midcontinent Independent System Operator|MISO]]'s monitor wants only about a third of capability sold in the annual auction, down from 90%, even though it concedes monthly liquidity is thin ([MISO IMM, pp.85-86](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). ERCOT's monitor says derating [[Financial Transmission Right|CRRs]] when [[Congestion Revenue|congestion rent]] suffices adds needless risk, and deration cut payments by $33 million in 2025 ([ERCOT IMM, p.91](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

My read: the monitor is right that load does not set a reserve price and that financial firms hold most of the right. The size of 2025/26 owes a great deal to one storm, so multi-year averages are the fair test, and over the monitor's own 2011/12 to 2025/26 window load's shortfall is $7.1 billion, a 65.7% offset. That is material through the cycle. Watch 2026/27, though. Revenue doubled while bid MW fell by a third, which says buyers repriced congestion instead of adding volume. ARR credits for 2026/27 total $3,818.8 million ([PJM file, read in a companion note](https://www.pjm.com/-/media/DotCom/markets-ops/ftr/annual-ftr-auction/2026-2027/2026-2027-nspl-arr-credits-zonal.xlsx)), so next year's offset statistic could improve even if the design does not.

### Do virtuals help?

Yes, in two well-identified studies. California day-ahead prices better reflected real time at all locations after financial trading began, and operating costs and fuel use appear to have fallen on days when nonconvexities matter ([Jha and Wolak, 2023](https://doi.org/10.1257/pol.20200234)). Increased financial trading reduced generators' market power and raised consumer surplus ([Mercadal, 2022](https://doi.org/10.1257/mic.20190276)). MISO's monitor finds 57% of [[Virtual Bidding|virtuals]] enhanced efficiency and calls the benefit understated, because profits fall as prices converge ([MISO IMM, Table 3](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)).

Not always, say others. In MISO, financial speculators had only a weak effect, and some bet opposite the pricing gap and took large losses, which the authors link to manipulation raising the value of related FTRs ([Birge et al., 2018](https://doi.org/10.1016/j.eneco.2018.08.024)). PJM's monitor says model differences let virtuals profit without converging prices, which it calls "[[False Arbitrage|false arbitrage]]," and that [[Fast-Start Pricing|fast-start pricing]] creates a difference traders can harvest ([§13, p.79](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf); [§3, pp.75-76](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)).

| 2025, % of load | Virtual load | Virtual supply |
|---|---:|---:|
| MISO | 15.5 | 15.5 |
| [[Southwest Power Pool\|SPP]] | 11.6 | 16.7 |
| NYISO | 6.1 | 7.7 |
| [[ISO New England\|ISO-NE]] | 4.5 | 8.0 |
| PJM | 5.9 | 6.0 |

Source: [MISO IMM, Table 2, p.62](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf). My read is that both sides can be right. The academic evidence favors virtuals in aggregate, and the monitors identify specific rents. The usual fix is to close the modelling difference and keep the trade.

### Is PJM's forward price durable scarcity?

Durable: spikes above $1,000 rose from 6 days in 2024 to 32 through Sept. 29, 2026, and they now occur in shoulder months ([CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)). The monitor attributes more frequent energy market shortages in 2025 and 2026 largely to new data centers ([§3, p.12](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)). Oct. 13 had 167 GW of effective load, the 12th highest since 2016, because of outages ([Yes Energy](https://www.yesenergy.com/blog/planned-outage-pjm-oct-13-price-spike)).

Partly transitory: [[Energy Information Administration|EIA]] expects PJM hub prices 7% lower in 2027 and attributes this year's rise partly to weather, Fern and July heat, assuming a return to normal winter ([STEO, p.11](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)). [[Calendar Strip|Cal-30]] trades below Cal-28 ([CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)). Some queued data centers may never materialize ([Yes Energy](https://www.yesenergy.com/blog/making-the-right-decisions-in-uncertain-times-how-many-futures-are-enough)).

ERCOT is the mirror. Forwards fell after the July record passed without stress and after the [[Texas Data Center Study Pause|Aug. 3 letter]]. [[CBRE]] argues the sell-off looks justified only near term, given 44 GW of [[Large Load|large loads]] with conditional capacity. ERCOT's monitor reports 40% fewer spikes in 2025 and the lowest [[Implied Heat Rate|implied heat rate]] in five years, and links the fall to added solar and storage ([CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review); [ERCOT IMM, p.23](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

I read Cal-30 below Cal-28 as a liquidity artifact more than a forecast, since CBRE itself calls that strip thin and says flat gas curves set the outer years. The ERCOT and PJM pair works as a rough natural experiment: one adds solar and storage quickly and its implied heat rates fall, the other sees them rise. That suggests the [[Data Center|data center]] premium is as much about supply response as about demand.

### Who should carry default risk?

PJM's current practice socializes default costs across all members. The monitor wants defaulted portfolios cancelled and not liquidated, so that losses stay inside the ARR and FTR market, and argues for 100% confidence or [[Direct Assignment of Costs|direct assignment]] of risk. PJM argued for 97% on cost-benefit grounds, and [[Federal Energy Regulatory Commission|FERC]] chose 99% ([§13, pp.77-78](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)). The monitor also wants bilateral FTR transfers reported or eliminated ([§13, p.9](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)). [[GreenHat Energy|GreenHat]] is the case everyone argues from, and the Jan. 22 net worth reform is small next to a portfolio that size. PJM doubled a $1 million minimum, and GreenHat's accrued default reached $179.3 million.

### Is less federal oversight good for energy liquidity?

For: former Acting Chairman Pham said energy volatility rose over 13 years partly because dealers left over [[Dodd-Frank Act|Dodd-Frank]] costs, and that the end-user swap pilot could save "potentially billions." [[US Department of Energy|DOE]]'s deputy secretary backed it ([CFTC](https://www.cftc.gov/PressRoom/PressReleases/9161-25)). [[Michael Selig|Selig]] called [[Large Trader Reporting|Part 20]] costly and duplicative ([CFTC](https://www.cftc.gov/PressRoom/PressReleases/9269-26)).

Against, or at least unproven: exchange [[Open Interest|open interest]] was at records before any of this took effect, so a liquidity shortage is not obvious in listed gas ([CME](https://www.prnewswire.com/news-releases/cme-group-sets-new-open-interest-record-in-henry-hub-natural-gas-futures-302868089.html)). The "billions" is an advocacy figure with no published method in the release. [[Amaranth Advisors|Amaranth]] shows that concentrated gas positions can carry risk beyond what standard measures suggest ([Chincarini, 2007](https://doi.org/10.3905/jai.2007.700227)). I read the press releases and not letters 25-51 and 25-35 themselves.

With one commissioner and fewer routine swap reports, surveillance depends more on [[Swap Data Repository|swap data repository]] quality and on the exchanges. In my view that matters most for OTC power and basis, where no federal limits apply.

### Should energy trade 24/7?

CME says 24/7 oil contracts already exist on other venues, including onshore prediction markets and offshore [[Perpetual Futures|perpetuals]], so a regulated alternative is safer, and then it suspended its plan after hearing concerns ([CME, Oct. 2, 2026](https://www.prnewswire.com/news-releases/cme-group-suspends-plans-to-launch-247-10-barrel-crude-oil-contract-302897449.html)). The [[Commodity Futures Trading Commission|CFTC]] asks whether weekend liquidity is sufficient and whether off-hours prices can distort benchmarks ([FR, June 25, 2026](https://www.govinfo.gov/content/pkg/FR-2026-06-25/html/2026-12784.htm)). Selig rejects a one-size-fits-all approach ([CFTC](https://www.cftc.gov/PressRoom/PressReleases/9318-26)). This matters little for power today, since power settles on [[Regional Transmission Organization|RTO]] prices. It could matter for gas if [[Henry Hub]] prices start forming on weekends when physical trading is thin.

### Shortage pricing and the forward curve

PJM's [[Reserve Certainty Senior Task Force]] is weighing higher reserve demand curve prices. The monitor says arbitrary increases would raise costs to all customers and that the May 26 event shows data center strain ([§3, p.12](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)). I did not retrieve PJM's position paper. For traders the point is mechanical: any shift in the demand curve changes option value across the whole [[Forward Curve|forward curve]].

### Is compute a commodity?

CME and Nodal both want to list GPU rental futures, and Nodal pitches power and compute on one venue ([Nodal](https://www.nodalexchange.com/nodal-exchange-and-compute-desk-to-launch-compute-futures-contracts/)). The CFTC's request for comment doubts commodity characteristics such as fungibility ([FR, Aug. 21, 2026](https://www.govinfo.gov/content/pkg/FR-2026-08-21/html/2026-17163.htm)). If compute rental prices trade, a data center's spread between power and compute could become a listed cross-commodity position. That is speculation on my part until one of these contracts shows volume.

### How big is Nodal's share?

This is a data dispute more than a policy one. Nodal reports about 55% of US power futures open interest on Sept. 30, 2026 ([Nodal](https://www.nodalexchange.com/nodal-exchange-achieves-growth-in-all-markets-in-september-2026/)). Converting CFTC lots to MWh on Oct. 27 gives ICE about 1.50 billion MWh and Nodal 1.29 billion on the same method, or 1.43 billion on Nodal's own number. That is a 46% to 49% Nodal share (my arithmetic, with lot sizes approximated from [CFTC unit descriptions](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json)). CME power is absent from that list, which would lower it further if it matters. Nodal's basis may differ, so treat "55%" as self-reported.

## What Practitioners Watch

Daily, desks watch weather, outages, [[Natural Gas Basis|gas basis]] and [[Implied Heat Rate|implied heat rate]]. Weekly, storage and positioning. Monthly, auctions, [[Regional Transmission Organization|RTO]] decks and exchange statistics. Episodic catalysts now matter as much as fundamentals: capacity results, [[Data Center|data center]] policy and [[Commodity Futures Trading Commission|CFTC]] rulemakings can each reprice forward curves within days.

| Indicator | Why it moves books | Latest reading | Source |
|---|---|---|---|
| Implied heat rate by hub | Separates fuel from scarcity | [[PJM Western Hub\|PJM West]] 26.2 in October | My arithmetic, [EIA/ICE](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx) |
| Effective load: load minus wind and solar, plus generation outages | Flagged Oct. 13 at 167 GW when [[Gross Load\|gross load]] was 108 GW | [[PJM Interconnection\|PJM]]'s [[Planned Outage\|planned outage]] forecast fell from 54 GW to 46 GW in the run-up, a useful tell | [Yes Energy](https://www.yesenergy.com/blog/planned-outage-pjm-oct-13-price-spike) |
| Shoulder-season outage totals | Sept. 16 and Oct. 13 both came with planned outages high | More than 20 GW on Sept. 16, 46 GW on Oct. 13 | [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review) |
| Transmission outage notices in load pockets | May 26 was the biggest UTC day of H1 2026 | $24.5M in a day | [§3, pp.12, 50](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf) |
| FTR payout and auction clearing | Reprices paths and expected funding | 88% in September, annual revenue +98.2% | [PJM deck](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf); [§13, p.8](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| Day-ahead versus real-time spread by month | Direction flips by event | January INC +$83.1M, DEC -$55.2M | [§3, p.75](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf) |
| Evening net-[[Load Ramp\|load ramp]] | [[Shape Risk\|Shape risk]] in [[Electric Reliability Council of Texas\|ERCOT]] and [[California Independent System Operator\|CAISO]] | ERCOT's ramp was 30% of price spikes in 2025 | [ERCOT IMM, p.23](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| Gas storage and weather | Weekly surprise for gas | +38 Bcf against the five-year average, and mild late-October forecasts hit winter strips | [EIA](https://ir.eia.gov/ngs/ngs.html); [NGI](https://naturalgasintel.com/news/winter-on-the-ropes-natural-gas-bulls-feel-the-punch/) |
| Regional basis stress | [[Waha Hub\|Waha]] after El Paso outages, [[Algonquin Citygate\|Algonquin]] in cold snaps | El Paso capacity about 552 MMcf/d on Oct. 29 | [NGI](https://naturalgasintel.com/news/epng-outages-jolt-san-juan-gas-prices-keep-waha-basis-risk-elevated/); [Yes Energy](https://www.yesenergy.com/blog/natural-gas-price-trends-2026-outlook-and-key-drivers) |
| Positioning | Crowding and squeeze risk | See below | [CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json) |
| Corporate collateral | Shows stress before headlines | See Balance sheets | [XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001868275.json) |
| Plant deal prices | Capitalize the forward [[Spark Spread\|spark spread]] | About $730/kW to nearly $2,000/kW | [§7, Table 7-19](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf) |
| Monitor recommendation lists | They foreshadow rule changes, and a move off "Not adopted" is rare and tradable | All major PJM FTR items still not adopted | [§13, pp.9-10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |

Power positioning on Oct. 27: [[Managed Money Position|managed money]] was net long about 79 million MWh of PJM and 63 million MWh of ERCOT, and net short about 11 million in [[ISO New England|ISO-NE]], 7 million in NYISO and 7 million in CAISO, with producer/merchant accounts on the other side in PJM and ERCOT (my conversion across ICE and Nodal, lot sizes approximated, [CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json)). In both PJM and ERCOT, funds held more length in off-peak and [[Off-Peak Block|7x8]] contracts than in peak-labelled ones. I read that as a bet on around-the-clock [[Computational Load|data center load]], which lifts overnight prices more than solar-capped daytime prices. That is an inference and not a disclosed strategy, and ERCOT's length may be under pressure after the summer sell-off.

In gas, the widest managed-money short in this data and a thin 38 Bcf storage surplus set up short-covering risk if early-winter weather turns. That is a risk statement and not a forecast. CME cites a "Super El Niño," record [[Liquefied Natural Gas|LNG]] output and Middle East supply risk as drivers of 2026 [[Open Interest|open interest]] ([CME](https://www.prnewswire.com/news-releases/cme-group-sets-new-open-interest-record-in-henry-hub-natural-gas-futures-302868089.html)).

Read [[Commitments of Traders Report|COT]] with care. On [[New York Mercantile Exchange|NYMEX]] gas, 526,738 of managed money's contracts were spreads, more than its outright long or short. ICE lots are a quarter of a NYMEX contract, power lots differ by contract, and producer/merchant includes trading arms. The CFTC framed its twice-weekly plan around agricultural users, and I could not confirm that every energy market gets both reports.

### Dated calendar

| Date | Item | Why it matters | Source |
|---|---|---|---|
| Thursdays, 10:30 a.m. ET | [[Energy Information Administration\|EIA]] storage, next Nov. 5 | Weekly gas surprise | [EIA](https://ir.eia.gov/ngs/ngs.html) |
| Fridays, 3:30 p.m. ET | CFTC COT, twice weekly by end-2026 | Positioning | [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9316-26) |
| Monthly | PJM Members Committee operations deck, exchange statistics | [[Locational Marginal Pricing\|LMP]], shortage, FTR payout, volumes | [PJM](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf) |
| Quarterly | PJM monitor reports. Q3 not yet available | FTR profit, virtual profit, [[Generator Net Revenue\|net revenue]] | [Monitoring Analytics](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| Early Nov., dates not confirmed | Q3 results from [[Vistra]], [[Constellation Energy\|Constellation]], NRG, [[Talen Energy\|Talen]] | Hedge percentages, collateral | [SEC data](https://data.sec.gov/submissions/CIK0001692819.json) |
| Nov. 10 | EIA [[Short-Term Energy Outlook\|STEO]] | Official gas and [[Trading Hub\|hub price]] path | [EIA](https://www.eia.gov/outlooks/steo/archives/oct26.pdf) |
| About mid-Nov. | [[North American Electric Reliability Corporation\|NERC]] Winter Reliability Assessment | Winter risk premium | [NERC 2025-26](https://www.nerc.com/globalassets/our-work/assessments/nerc_wra_2025.pdf) |
| Nov. 23 to 30 | Gas [[Bidweek\|bidweek]], my count of the last five business days around Thanksgiving | Sets [[Inside FERC]] first-of-month indices | [FERC policy statement](https://www.govinfo.gov/link/fr/87/25237?link-type=pdf) |
| About Nov. 25 | NYMEX December last trade, my count, exchange calendar not read | Closing-range conduct and [[Look-Alike Contract\|look-alike]] settlement | [ICE](https://www.ice.com/products/6590258/Henry-Hub-Natural-Gas-Futures) |
| Dec. 5 | [[Real-Time Co-Optimization\|RTC+B]] first anniversary | Full-year ancillary evidence | [Yes Energy](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb) |
| Dec. 9 to 15, results Dec. 22 | PJM 2029/30 [[Base Residual Auction]] | Capacity revenue and generator forward value | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) |
| Dec. 10 | [[ERCOT Data Center Audit\|ERCOT data center audit]] target. The pause is expected to lapse by year-end | ERCOT 2028 curve | [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review) |
| Dec. 15 | CFTC roundtable on 24/7 trading | Trading hours and benchmarks | [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9318-26) |
| Q4 2026 | CME wind power futures, pending review | New hedge for [[Volume Risk\|volume risk]] | [CME](https://www.prnewswire.com/news-releases/cme-group-enters-wind-market-with-contracts-designed-for-renewable-energy-hedging-302860083.html) |
| Mar. 1, 2027 | PJM 2027/2030 [[FTR Auction\|Long Term FTR auction]] closes | Multi-year [[Marginal Congestion Component\|congestion price]] | [§13, p.8](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| Mar. 15, 2027 | Nodal CEO change | Venue strategy | [Nodal](https://www.nodalexchange.com/nodal-exchange-announces-executive-leadership-transition/) |

Autumn is no longer quiet in PJM. The Sept. 16 and Oct. 13 spikes turned shoulder-season outage forecasts into a tradable release. The gaps in my own calendar: I could not retrieve [[Federal Energy Regulatory Commission|FERC]]'s open meeting schedule or ERCOT and CAISO auction calendars, and I did not source [[National Oceanic and Atmospheric Administration|NOAA]] outlook dates or pipeline [[Critical Notice|critical notices]].

## Common Misconceptions

The common mistake is treating a hedge as the absence of risk. Hedges swap outright risk for basis, shape, volume, counterparty and [[Liquidity Risk|liquidity risk]], and each blow-up below came from one of those.

**"A [[PJM Western Hub|Western Hub]] hedge covers my load."** On Sept. 16 Western Hub hit $4,332 while BGE passed $5,000 ([CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)). Across the four zones the monitor reports, the first-half peak [[Spark Spread|spark spread]] ran from $12.68 in COMED to $57.29 in BGE ([§7, p.4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)).

**"An FTR is like an option."** Most are obligations and can pay negative. Even positive [[Financial Transmission Right|FTRs]] are prorated if revenue falls short, so a [[Target Allocation|target allocation]] is not a guarantee of payment ([§13, pp.3, 7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)).

**"An FTR hedges [[Transmission Congestion|congestion]]."** It hedges day-ahead congestion. [[PJM Interconnection|PJM]]'s definition excludes balancing, and the monitor's recommendation to change that stays not adopted ([§13, pp.3, 9](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)). [[Balancing Congestion|Balancing congestion]] was -$389.3 million in H1 2026 ([§1, p.83](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). It does not hedge losses either, as the [[ISO New England|ISO-NE]] hour above shows.

**"Auction paths are stable."** [[Computational Load|Data center load]] can change aggregate node weights after you buy, as [[Midcontinent Independent System Operator|MISO]]'s $74 million valuation change shows ([MISO IMM, p.86](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)).

**"A profitable virtual means you were right on direction."** Only 42.1% of H1 2026 PJM [[Up-to Congestion Transaction|UTCs]] were profitable, and only 9.4% on both legs ([§3, p.70](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)).

**"The forward price equals expected spot."** Forwards embed risk premia. Bessembinder and Lemmon's model has the premium rise with expected demand and demand variance because spot prices are positively skewed ([Journal of Finance, 2002](https://doi.org/10.1111/1540-6261.00463)), and Longstaff and Wang measured significant premia in PJM that vary with demand and price volatility ([Journal of Finance, 2004](https://doi.org/10.1111/j.1540-6261.2004.00682.x)). ISO-NE forwards reflect the expected value of spikes, so a mild winter does not make the hedge a mistake ([ISO-NE EMM, p.35](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)).

**"Gas sets power."** It does in many hours. It does not explain PJM in 2026. Nor does it explain [[Electric Reliability Council of Texas|ERCOT]], where hundreds of hours sit at or below $0 and hundreds more sit above gas cost ([ERCOT IMM, p.26](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

**"Theoretical [[Generator Net Revenue|net revenue]] is what the plant earned."** The monitor's figures rest on stated assumptions about a new unit ([§7, p.5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)). My [[Security-Constrained Unit Commitment|unit commitment]] run above lost 57% of naive value to friction.

**"A five-minute spike is what the contract settles on."** Nodal's PJM contract settles on hourly [[Locational Marginal Pricing|LMP]] averaged over peak hours. [[CBRE]]'s count of $1,000 days is five-minute. ICE next-day PJM peak topped out at $1,014.40 through Oct. 27 ([Nodal spec](https://www.nodalexchange.com/wp-content/uploads/nodal-exchange-contract-specifications-rulebook-appendix-a.pdf); [EIA/ICE](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx)).

**"[[Mark-to-Market|Mark-to-market]] gain equals cash."** The generator short forwards pays margin while the plant's gain stays unrealized. [[Vistra]]'s deposits swung by $2.7 billion between end-2022 and end-2024 (my arithmetic, [XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001692819.json)).

**"[[Speculative Position Limit|Position limits]] stop big positions."** Federal energy limits apply only in the spot month, none cover electricity, and NG has a [[Conditional Spot-Month Exemption|conditional exemption]] of 10,000 cash-settled contracts per exchange ([CFTC](https://www.cftc.gov/IndustryOversight/MarketSurveillance/SpeculativeLimits/index.htm)).

**"[[Federal Energy Regulatory Commission|FERC]] polices it all."** Not gas futures ([*Hunter*](https://static.case.law/f3d/711/html/0155-01.html)). FERC handles the tariffs for [[Regional Transmission Organization|RTO]] products, and the [[Commodity Futures Trading Commission|CFTC]] kept its [[Anti-Manipulation Rule|anti-manipulation authority]] over them ([78 FR 19880](https://www.govinfo.gov/content/pkg/FR-2013-04-02/html/2013-07634.htm)).

**"The RTO stands behind the trade."** It is the counterparty, but losses are socialized to members ([§13, pp.77-78](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)).

**"Peak means high price."** ERCOT's price peak is 7 to 9 p.m. Solar, shape and evening ramps matter more than clock-defined on-peak ([ERCOT IMM, p.27](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

**"[[Look-Alike Contract|Look-alike]] [[Open Interest|open interest]] is deliverable gas."** [[ICE Henry LD1 Futures|ICE LD1]] open interest of 19.7 billion [[Million British Thermal Units|MMBtu]] exceeds [[New York Mercantile Exchange|NYMEX]]'s 17.0 billion, and cash-settled positions cannot make or take delivery. [[Commitments of Traders Report|COT]] combined figures include options on a delta basis, so this compares scale and not net positions ([CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json), my arithmetic).

### Notable blow-ups

These are history, with amounts as reported at the time.

| Event | What happened | Loss | Mechanism and lesson | Source |
|---|---|---|---|---|
| [[California Electricity Crisis\|California crisis]], 2000-01 | CalPX cleared $376.99/MWh in Dec. 2000 against $29.71 a year earlier. [[Pacific Gas and Electric\|PG&E]] filed Chapter 11 on Apr. 6, 2001 | PG&E about $9B of unrecovered power costs, [[Southern California Edison\|SCE]] $2.6B | Utilities were short wholesale with frozen retail rates, an unhedged structural short | [EIA](https://www.eia.gov/electricity/policies/legislation/california/subsequentevents.html) |
| [[Amaranth Advisors\|Amaranth]], Sept. 2006 | Losses on gas futures and options, then liquidation. The CFTC also alleged attempted manipulation at two 2006 expiries | About $4.35B in three weeks, half of assets. $7.5M CFTC penalty in 2009 | Concentration in positions too big to exit | [Chincarini](https://doi.org/10.3905/jai.2007.700227); [CFTC 2007](https://www.cftc.gov/PressRoom/PressReleases/5359-07); [CFTC 2009](https://www.cftc.gov/PressRoom/PressReleases/5692-09) |
| [[GreenHat Energy\|GreenHat]], 2018 | A firm with a large FTR position, accruing through May 2021, defaulted June 21, 2018 on a $1.2M invoice and $2.8M of collateral calls | PJM first estimated $250M to $300M. Accrued default total $179.3M by end-2020, including settlement costs | Thin collateral on multi-year positions, with losses socialized to members. Led to new FTR credit rules | [IMM 2018 §13, pp.4, 40](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2018/2018-som-pjm-sec13.pdf); [IMM 2020 §13, p.37](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2020/2020-som-pjm-sec13.pdf) |
| [[Winter Storm Uri]], Feb. 2021 | ERCOT held $9,000/MWh through mid-morning Feb. 19, after [[Firm Load Shed\|firm load shed]] ended Feb. 17 | $59B value of electricity, short payments over $3B, retail exits, one large co-op sought bankruptcy | Volume and [[Shape Risk\|shape risk]] on fixed-shape hedges. Administrative prices can outlast the event | [ERCOT IMM 2021, pp.8, 11, 13, 148](https://www.potomaceconomics.com/wp-content/uploads/2022/05/2021-State-of-the-Market-Report.pdf) |
| [[2022 Collateral Squeeze\|2022 collateral squeeze]] | No default. Rising forwards forced very large margin postings | Vistra deposits $3.1B at end-2022 | Hedged generators can face a liquidity crisis while solvent | [XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001692819.json) |
| [[Winter Storm Fern]], Jan. 2026 | [[Henry Hub]] $30.72, PJM next-day $1,014.40. PJM [[Decrement Bid\|DECs]] lost $55.2M in January | No public failure found | Gas and power gapped together, and day-ahead overshot real-time in aggregate | [EIA](https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm); [§3, p.75](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf) |

GreenHat and Amaranth differ in size and share a shape: a concentrated bet in a market thinner than the position, which could not be exited at the marks. Uri, Fern and PJM's July and September events show correlation going to one in the tail. Enron and the 2002 merchant collapse are absent because ferc.gov blocked the record here, and that is a gap in the sourcing, not a judgment on their importance.

## Go Deeper

- [PJM IMM Q2 2026 §13](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf). The best public account of who pays whom in any US [[Transmission Congestion|congestion]] market, written by an interested critic.
- [PJM IMM Q2 2026 §3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf). Virtual volumes, profits and [[Uplift|uplift]], by product and by path.
- [PJM Manual 6, Rev. 35](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf). The rule text behind [[Financial Transmission Right|FTRs]] and [[Auction Revenue Right|ARRs]], read alongside [Attachment Q](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf) for credit.
- [ERCOT IMM 2025 SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). The clearest picture of a voluntary [[Day-Ahead Market|day-ahead market]], CRRs, [[Point-to-Point Obligation|PTP obligations]] and post-[[Real-Time Co-Optimization|RTC]] trading.
- [Hogan, Financial Transmission Right Formulations, 2002](https://belfercenter.org/sites/default/files/pantheon_files/files/publication/Financial%20Transmission%20Right%20Forumulations.pdf). The theory of feasibility and [[Revenue Adequacy|revenue adequacy]], and why hubs work. Deng and Oren's [survey](https://doi.org/10.1016/j.energy.2005.02.015) is the companion on derivatives.
- [Bessembinder and Lemmon, 2002](https://doi.org/10.1111/1540-6261.00463). Why power forwards carry a premium that rises with demand risk.
- [Bartlett, RFF WP 19-06](https://www.rff.org/documents/2008/WP_19-06_Bartlett.pdf). The plainest explanation of how wind hedges allocate basis, shape and [[Volume Risk|volume risk]].
- [ERCOT IMM 2021 SOM](https://www.potomaceconomics.com/wp-content/uploads/2022/05/2021-State-of-the-Market-Report.pdf). Uri read as a stress test of every hedge in this guide.
- [CFTC position limits page](https://www.cftc.gov/IndustryOversight/MarketSurveillance/SpeculativeLimits/index.htm) and [78 FR 19880](https://www.govinfo.gov/content/pkg/FR-2013-04-02/html/2013-07634.htm). The federal line on limits and on [[Regional Transmission Organization|RTO]] products.
- [*FERC v. Barclays*](https://static.case.law/f-supp-3d/105/html/1121-01.html). Worth reading for its description of how ICE dailies, swaps and index settlement fit together, whatever you think of the allegations.

## Sources

Research limits shape this guide. Web search ran out after four queries in this pass, so most facts come from direct fetches of primary documents, this repo's research notes and public data services. sec.gov filing pages, ferc.gov, cmegroup.com, ercot.com and businesswire.com returned 403, and caiso.com did not resolve. Where a fact rests on a search summary, the text says so. Page numbers are PDF pages of the linked file. I re-ran the [[Commodity Futures Trading Commission|CFTC]], [[Energy Information Administration|EIA]], ICE, [[Midcontinent Independent System Operator|MISO]] and [[ISO New England|ISO-NE]] calculations from the raw files on 2026-11-01.

1. [[Monitoring Analytics|PJM Independent Market Monitor]], State of the Market Q2 2026, Section 13, [[Financial Transmission Right|FTRs]] and [[Auction Revenue Right|ARRs]]. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf
2. PJM IMM, State of the Market Q2 2026, Section 3, Energy Market. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf
3. PJM IMM, State of the Market Q2 2026, Section 1. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf
4. PJM IMM, State of the Market Q2 2026, Section 4, [[Uplift|Energy Uplift]]. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf
5. PJM IMM, State of the Market Q2 2026, Section 7, [[Generator Net Revenue|Net Revenue]]. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf
6. PJM IMM, 2018 State of the Market, Section 13. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2018/2018-som-pjm-sec13.pdf
7. PJM IMM, 2020 State of the Market, Section 13. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2020/2020-som-pjm-sec13.pdf
8. [[Potomac Economics]], 2025 State of the Market Report for [[Electric Reliability Council of Texas|ERCOT]]. https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
9. Potomac Economics, 2021 State of the Market Report for ERCOT. https://www.potomaceconomics.com/wp-content/uploads/2022/05/2021-State-of-the-Market-Report.pdf
10. Potomac Economics, 2025 State of the Market Report for MISO. https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf
11. Potomac Economics, ISO-NE 2025 [[Independent Market Monitor|External Market Monitor]] Report. https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf
12. Potomac Economics, 2025 State of the Market Report for NYISO. https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf
13. [[Southwest Power Pool|SPP]] Market Monitoring Unit, 2025 Annual State of the Market Report. https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf
14. [[PJM Interconnection|PJM]] Manual 6, Financial Transmission Rights, Rev. 35, effective 2026-09-24. https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf
15. PJM Manual 28, Operating Agreement Accounting, Rev. 105, effective 2026-12-01. https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf
16. PJM [[Open Access Transmission Tariff]], merged, including [[PJM Attachment Q|Attachment Q]]. https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf
17. PJM Operating Agreement, merged, including Schedule 1. https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf
18. PJM, FTR market page and 2026/27 auction files. https://www.pjm.com/markets-and-operations/ftr
19. PJM, 2026/27 ARR credits by zone. https://www.pjm.com/-/media/DotCom/markets-ops/ftr/annual-ftr-auction/2026-2027/2026-2027-nspl-arr-credits-zonal.xlsx
20. PJM, market operations report to the Members Committee, Oct. 28, 2026. https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf
21. PJM, [[Reliability Pricing Model|RPM]] auction schedule. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx
22. MISO, BPM-004 FTR and ARR, r29. https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip
23. MISO, day-ahead ex post [[Locational Marginal Pricing|LMP]] file, Oct. 30, 2026. https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv
24. ISO-NE, day-ahead LMP file, Oct. 30, 2026. https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261030.csv
25. ISO-NE, [[ISO-NE Market Rule 1|Market Rule 1]]. https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf
26. NYISO, Open Access Transmission Tariff. https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf
27. [[Nodal Exchange]], September 2026 results, Oct. 7, 2026. https://www.nodalexchange.com/nodal-exchange-achieves-growth-in-all-markets-in-september-2026/
28. Nodal Exchange, August 2026 results, Sept. 8, 2026. https://www.nodalexchange.com/nodal-achieved-growth-in-power-gas-and-environmental-markets-in-august-2026/
29. Nodal Exchange, July 2026 results, Aug. 6, 2026. https://www.nodalexchange.com/nodal-exchange-achieves-new-records-in-power-and-environmental-markets-in-july/
30. Nodal Exchange, first half 2026 results. https://www.nodalexchange.com/nodal-exchange-achieves-strong-performance-in-power-gas-and-environmental-futures-in-the-first-half-of-2026/
31. Nodal Exchange, 2025 year-end results. https://www.nodalexchange.com/nodal-exchange-achieves-year-end-records-in-power-and-environmental-markets-in-2025/
32. Nodal Exchange, press release list. https://www.nodalexchange.com/press-releases/
33. Nodal Exchange, launch of [[Daily Power Future|power daily]] futures. https://www.nodalexchange.com/nodal-exchange-announces-launch-of-power-daily-futures-contracts/
34. Nodal Exchange, plan for [[Hourly Power Future|power hourly]] futures, July 20, 2026. https://www.nodalexchange.com/wp-content/uploads/Nodal-Exchange-Announces-Plan-to-Launch-Power-Hourly-Futures-Contracts-on-August-31st.pdf
35. Nodal Exchange, launch of power hourly futures, Aug. 31, 2026. https://www.nodalexchange.com/nodal-exchange-announces-launch-of-power-hourly-futures-contracts/
36. Nodal Exchange and [[Compute Desk]], [[Compute Futures|compute futures]] plan. https://www.nodalexchange.com/nodal-exchange-and-compute-desk-to-launch-compute-futures-contracts/
37. Nodal Exchange, executive leadership transition, Oct. 15, 2026. https://www.nodalexchange.com/nodal-exchange-announces-executive-leadership-transition/
38. Nodal Exchange, power products page. https://www.nodalexchange.com/products/power/
39. Nodal Exchange, contract specifications, Rulebook Appendix A. https://www.nodalexchange.com/wp-content/uploads/nodal-exchange-contract-specifications-rulebook-appendix-a.pdf
40. Nodal Exchange, Rulebook. https://www.nodalexchange.com/wp-content/uploads/nodal-exchange-rulebook.pdf
41. ICE, [[PJM Western Hub]] Real-Time Peak Mini Fixed Price Future (PMI). https://www.ice.com/products/6590369
42. ICE, PJM Western Hub Day-Ahead Peak (PJC). https://www.ice.com/products/6590366
43. ICE, [[ERCOT North Hub|ERCOT North]] 345KV Real-Time Peak (ERN). https://www.ice.com/products/6590337
44. ICE, [[American Electric Power|AEP]] Dayton Day-Ahead Energy plus [[Transmission Congestion|Congestion]] (ADR). https://www.ice.com/products/81935217
45. ICE, PJM Western Hub Daily Look Back specification (PDQ). https://www.ice.com/api/productguide/spec/6590473/pdf
46. ICE, option on PMI. https://www.ice.com/products/6590526
47. ICE, PJM [[Average Price Option|average price option]] (PJG). https://www.ice.com/products/65898926
48. ICE, [[Henry Hub]] LD1 product page. https://www.ice.com/products/6590258/Henry-Hub-Natural-Gas-Futures
49. ICE, Henry Hub LD1 specification. https://www.ice.com/api/productguide/spec/6590258/pdf
50. ICE, [[Waha Hub|Waha]] Basis Future specification. https://www.ice.com/api/productguide/spec/6590171/pdf
51. ICE, Waha Index Future specification. https://www.ice.com/api/productguide/spec/6590216/pdf
52. ICE, product list. https://www.ice.com/api/productguide/info/codes/all/csv
53. [[Intercontinental Exchange]], September and Third Quarter 2026 Statistics, Oct. 5, 2026. https://s2.q4cdn.com/154085107/files/doc_news/Intercontinental-Exchange-Reports-September-and-Third-Quarter-2026-Statistics-2026.pdf
54. [[CME Group]], new [[Open Interest|open interest]] record in [[NYMEX Henry Hub Natural Gas Futures|Henry Hub futures]], Sept. 2, 2026. https://www.prnewswire.com/news-releases/cme-group-sets-new-open-interest-record-in-henry-hub-natural-gas-futures-302868089.html
55. CME Group, record in natural gas futures and options, Jan. 21, 2026. https://www.prnewswire.com/news-releases/cme-group-sets-new-record-in-natural-gas-futures-and-options-302667199.html
56. CME Group, energy complex daily volume record of 8.3 million contracts, March 2026. https://www.prnewswire.com/news-releases/cme-group-energy-complex-reaches-all-time-daily-volume-record-of-8-3-million-contracts-302708145.html
57. CME Group, record ADV for September and Q3, Oct. 2, 2026. https://www.prnewswire.com/news-releases/cme-group-reports-record-average-daily-volume-for-september-and-q3-driven-by-growth-across-asset-classes-302897134.html
58. CME Group, suspension of 24/7 10-barrel crude plan, Oct. 2, 2026. https://www.prnewswire.com/news-releases/cme-group-suspends-plans-to-launch-247-10-barrel-crude-oil-contract-302897449.html
59. CME Group and [[Silicon Data]], compute futures on Oct. 5, Aug. 11, 2026. https://www.prnewswire.com/news-releases/cme-group-and-silicon-data-to-launch-compute-futures-on-october-5-to-unlock-new-way-to-hedge-ai-risks-302848593.html
60. CME Group, wind market contracts, Aug. 26, 2026. https://www.prnewswire.com/news-releases/cme-group-enters-wind-market-with-contracts-designed-for-renewable-energy-hedging-302860083.html
61. CME Group, Henry Hub record open interest, Oct. 2024. https://www.prnewswire.com/news-releases/henry-hub-futures-reach-record-open-interest-as-international-demand-soars-302293257.html
62. CME Group, PJM Western Hub Peak Calendar-Month Real-Time LMP specifications, search summary only. https://cmegroup.com/markets/energy/electricity/pjm-western-hub-peak-calendar-month-real-time-lmp.contractSpecs.html
63. CME Group, press release list on PR Newswire. https://www.prnewswire.com/news/cme-group/
64. CFTC, [[Commitments of Traders Report|Commitments of Traders]], disaggregated futures and options combined, public reporting dataset. https://publicreporting.cftc.gov/resource/kh3c-gbw2.json
65. CFTC, [[Speculative Position Limit|speculative limits]] page. https://www.cftc.gov/IndustryOversight/MarketSurveillance/SpeculativeLimits/index.htm
66. CFTC, Commissioners page. https://www.cftc.gov/About/Commissioners/index.htm
67. CFTC, press release list. https://www.cftc.gov/PressRoom/PressReleases
68. CFTC release 9095-25, aggregation no-action extension, July 18, 2025. https://www.cftc.gov/PressRoom/PressReleases/9095-25
69. CFTC release 9135-25, [[Electron Exchange]] no-action letter, Sept. 30, 2025. https://www.cftc.gov/PressRoom/PressReleases/9135-25
70. CFTC release 9161-25, Energy Commodity End User Swaps pilot, Dec. 19, 2025. https://www.cftc.gov/PressRoom/PressReleases/9161-25
71. CFTC release 9164-25, [[Michael Selig|Selig]] sworn in, Dec. 22, 2025. https://www.cftc.gov/PressRoom/PressReleases/9164-25
72. CFTC release 9259-26, request for comment on 24/7 trading, June 22, 2026. https://www.cftc.gov/PressRoom/PressReleases/9259-26
73. CFTC release 9265-26, stay of 24/7 crude contract, July 9, 2026. https://www.cftc.gov/PressRoom/PressReleases/9265-26
74. CFTC release 9266-26, uncleared margin final rule, July 13, 2026. https://www.cftc.gov/PressRoom/PressReleases/9266-26
75. CFTC release 9269-26, [[CFTC Part 20 Order|Part 20 order]], July 17, 2026. https://www.cftc.gov/PressRoom/PressReleases/9269-26
76. CFTC release 9316-26, semiweekly COT, Oct. 27, 2026. https://www.cftc.gov/PressRoom/PressReleases/9316-26
77. CFTC release 9318-26, roundtable on 24/7 trading. https://www.cftc.gov/PressRoom/PressReleases/9318-26
78. CFTC release 5359-07, [[Amaranth Advisors|Amaranth]] complaint. https://www.cftc.gov/PressRoom/PressReleases/5359-07
79. CFTC release 5692-09, Amaranth penalty. https://www.cftc.gov/PressRoom/PressReleases/5692-09
80. [[Federal Power Act Section 222|16 USC 824v]], prohibition of energy market manipulation. https://www.law.cornell.edu/uscode/text/16/824v
81. 16 USC 825o-1, civil penalties. https://www.law.cornell.edu/uscode/text/16/825o-1
82. [[FERC Anti-Manipulation Rule|18 CFR 1c.2]]. https://www.law.cornell.edu/cfr/text/18/1c.2
83. 17 CFR 1.3, definitions including [[Swap Dealer De Minimis Threshold|swap dealer de minimis]]. https://www.law.cornell.edu/cfr/text/17/1.3
84. 17 CFR 50.50, [[End-User Exception|end-user exception]]. https://www.law.cornell.edu/cfr/text/17/50.50
85. [[FERC Order 741]], 75 FR 65942, Oct. 27, 2010. https://www.govinfo.gov/content/pkg/FR-2010-10-27/html/2010-27129.htm
86. [[CFTC RTO Exemption Order|CFTC RTO exemption order]], 78 FR 19880, Apr. 2, 2013. https://www.govinfo.gov/content/pkg/FR-2013-04-02/html/2013-07634.htm
87. [[Federal Energy Regulatory Commission|FERC]] policy statement on price indices, 87 FR 25237. https://www.govinfo.gov/link/fr/87/25237?link-type=pdf
88. [[FERC Order 917]], [[Electric Quarterly Report]], Mar. 24, 2026. https://www.federalregister.gov/documents/2026/03/24/2026-05709/order-no-917-filing-process-and-data-collection-for-the-electric-quarterly-report
89. CFTC Part 20 order, Federal Register, July 21, 2026. https://www.govinfo.gov/content/pkg/FR-2026-07-21/html/2026-14710.htm
90. CFTC request for comment on 24/7 trading, Federal Register, June 25, 2026. https://www.govinfo.gov/content/pkg/FR-2026-06-25/html/2026-12784.htm
91. CFTC request for comment on compute derivatives, Federal Register, Aug. 21, 2026. https://www.govinfo.gov/content/pkg/FR-2026-08-21/html/2026-17163.htm
92. Federal Register, CFTC agency page. https://www.federalregister.gov/agencies/commodity-futures-trading-commission
93. FERC notice including [[Atem Energy]], Sept. 19, 2025. https://www.govinfo.gov/content/pkg/FR-2025-09-19/html/2025-18173.htm
94. FERC notice including [[Google|Google Energy]], Aug. 21, 2026. https://www.govinfo.gov/content/pkg/FR-2026-08-21/html/2026-17089.htm
95. FERC notice including [[Amazon Energy]], July 9, 2026. https://www.govinfo.gov/content/pkg/FR-2026-07-09/html/2026-13885.htm
96. FERC notice including [[Microsoft Energy]], Aug. 4, 2025. https://www.govinfo.gov/content/pkg/FR-2025-08-04/html/2025-14699.htm
97. FERC notice including [[Citadel Energy Marketing]], Oct. 13, 2026. https://www.govinfo.gov/content/pkg/FR-2026-10-13/html/2026-20853.htm
98. FERC notice including [[Trafigura Trading]], Oct. 2, 2026. https://www.govinfo.gov/content/pkg/FR-2026-10-02/html/2026-20217.htm
99. FERC notice including [[Hartree Partners]], Aug. 14, 2026. https://www.govinfo.gov/content/pkg/FR-2026-08-14/html/2026-16632.htm
100. FERC notice including [[Merrill Lynch Commodities]], Jan. 6, 2025. https://www.govinfo.gov/content/pkg/FR-2025-01-06/html/2024-31653.htm
101. FERC notice including [[DC Energy]], June 27, 2025. https://www.govinfo.gov/content/pkg/FR-2025-06-27/html/2025-11947.htm
102. *[[Hunter v. FERC]]*, 711 F.3d 155 (D.C. Cir. 2013). https://static.case.law/f3d/711/html/0155-01.html
103. *[[FERC v. Barclays Bank]] PLC*, 105 F. Supp. 3d 1121 (E.D. Cal. 2015). https://static.case.law/f-supp-3d/105/html/1121-01.html
104. *[[FERC v. Powhatan Energy Fund]]*, No. 18-2326 (4th Cir. Feb. 11, 2020). https://www.ca4.uscourts.gov/opinions/182326.P.pdf
105. EIA, wholesale electricity and natural gas market data. https://www.eia.gov/electricity/wholesale/
106. EIA, ICE electric wholesale file for 2026. https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx
107. EIA, Henry Hub daily spot price. https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm
108. EIA, [[Short-Term Energy Outlook]], Oct. 2026. https://www.eia.gov/outlooks/steo/archives/oct26.pdf
109. EIA, Weekly Natural Gas Storage Report. https://ir.eia.gov/ngs/ngs.html
110. EIA, Natural Gas Weekly Update. https://www.eia.gov/naturalgas/weekly/
111. EIA, Today in Energy, [[Spark Spread|spark spreads]], Feb. 8, 2013. https://www.eia.gov/todayinenergy/detail.php?id=9911
112. EIA, Today in Energy, May 20, 2026. https://www.eia.gov/todayinenergy/detail.php?id=67705
113. EIA, [[California Electricity Crisis|California electricity crisis]], subsequent events. https://www.eia.gov/electricity/policies/legislation/california/subsequentevents.html
114. [[North American Electric Reliability Corporation|NERC]], 2025-26 Winter Reliability Assessment. https://www.nerc.com/globalassets/our-work/assessments/nerc_wra_2025.pdf
115. [[Edison Electric Institute]], [[Master Agreement|Master Contract]]. https://www.eei.org/resources-and-media/master-contract
116. SEC company facts, [[Vistra]]. https://data.sec.gov/api/xbrl/companyfacts/CIK0001692819.json
117. SEC company facts, [[Constellation Energy]]. https://data.sec.gov/api/xbrl/companyfacts/CIK0001868275.json
118. SEC company facts, [[NRG Energy]]. https://data.sec.gov/api/xbrl/companyfacts/CIK0001013871.json
119. SEC company facts, [[Talen Energy]]. https://data.sec.gov/api/xbrl/companyfacts/CIK0001622536.json
120. SEC submissions data, Vistra. https://data.sec.gov/submissions/CIK0001692819.json
121. Vistra, Q2 2026 earnings release, Form 8-K, search summary only. https://www.sec.gov/Archives/edgar/data/0001692819/000169281926000017/vistra-20260630xearningsre.htm
122. Vistra, Q1 2026 earnings release, Form 8-K, search summary only. https://www.sec.gov/Archives/edgar/data/0001692819/000169281926000011/vistra-20260331xearningsre.htm
123. Pulse 2.0, Vistra hedging, Aug. 17, 2026. https://pulse2.com/vistra-94-of-2027-generation-hedged-as-it-targets-7-4-billion-7-8-billion-ebitda-opportunity-and-fleet-availability-tops-97/
124. [[CBRE]], Summer 2026 US Energy Market Review, Oct. 1, 2026. https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review
125. NGI, "Winter on the ropes," Oct. 30, 2026. https://naturalgasintel.com/news/winter-on-the-ropes-natural-gas-bulls-feel-the-punch/
126. NGI, EPNG outages and Waha [[Basis Risk|basis risk]], Oct. 30, 2026. https://naturalgasintel.com/news/epng-outages-jolt-san-juan-gas-prices-keep-waha-basis-risk-elevated/
127. [[Yes Energy]], the Oct. 13 PJM price spike. https://www.yesenergy.com/blog/planned-outage-pjm-oct-13-price-spike
128. Yes Energy, six months of ERCOT [[Real-Time Co-Optimization|RTC+B]]. https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb
129. Yes Energy, how many futures are enough. https://www.yesenergy.com/blog/making-the-right-decisions-in-uncertain-times-how-many-futures-are-enough
130. Yes Energy, natural gas price trends for 2026. https://www.yesenergy.com/blog/natural-gas-price-trends-2026-outlook-and-key-drivers
131. [[Modo Energy]], [[Tolling Agreement|tolling]] agreements explainer, part one. https://modoenergy.com/research/en/battery-bess-offtake-tolling-agreements-route-market-contracts-ercot-explainer-part-one
132. Modo Energy, pricing tolling agreements, part two. https://modoenergy.com/research/en/pricing-tolling-agreements-guide-ercot-part-two-futures-revenue-forecast-irr
133. Utility Dive, FERC MISO penalties, Oct. 2026. https://www.utilitydive.com/news/ferc-miso-penalties-demand-side-resource-lmr/873006/
134. Hogan, Financial Transmission Right Formulations, Mar. 31, 2002. https://belfercenter.org/sites/default/files/pantheon_files/files/publication/Financial%20Transmission%20Right%20Forumulations.pdf
135. Bartlett, [[Resources for the Future|RFF]] Working Paper 19-06. https://www.rff.org/documents/2008/WP_19-06_Bartlett.pdf
136. Black, The pricing of commodity contracts, Journal of Financial Economics, 1976. https://doi.org/10.1016/0304-405x(76)90024-6
137. Margrabe, The value of an option to exchange one asset for another, Journal of Finance, 1978. https://doi.org/10.1111/j.1540-6261.1978.tb03397.x
138. Bessembinder and Lemmon, Equilibrium pricing and optimal hedging in electricity forward markets, Journal of Finance, 2002. https://doi.org/10.1111/1540-6261.00463
139. Longstaff and Wang, Electricity forward prices, Journal of Finance, 2004. https://doi.org/10.1111/j.1540-6261.2004.00682.x
140. Deng and Oren, Electricity derivatives and risk management, Energy, 2006. https://doi.org/10.1016/j.energy.2005.02.015
141. Chincarini, The Amaranth debacle, Journal of Alternative Investments, 2007. https://doi.org/10.3905/jai.2007.700227
142. Birge et al., Energy Economics, 2018. https://doi.org/10.1016/j.eneco.2018.08.024
143. Leslie, Who benefits from ratepayer-funded auctions of transmission congestion contracts?, Energy Economics. https://doi.org/10.1016/j.eneco.2020.105025
144. Opgrand, Preckel, Gotham and Liu, [[Price Formation|Price formation]] in auctions for financial transmission rights, The Energy Journal. https://doi.org/10.5547/01956574.43.3.jopg
145. Mercadal, Dynamic competition and arbitrage in electricity markets, AEJ: Microeconomics, 2022. https://doi.org/10.1257/mic.20190276
146. Jha and [[Frank Wolak|Wolak]], AEJ: Economic Policy, 2023. https://doi.org/10.1257/pol.20200234
147. O'Keefe, Unilateral market power in financial transmission rights auctions, The Energy Journal, 2025. https://doi.org/10.1177/01956574241303737
148. Borsa İstanbul, [[VİOP Electricity Futures|VİOP]] energy and commodity contracts, May 2018. https://www.borsaistanbul.com/files/VIOP_Enerji_Emtia_Sozlesmeleri.pdf
149. [[Energy Exchange Istanbul|EPİAŞ]], VEP monthly base-load contract summary. https://www.epias.com.tr/wp-content/uploads/2022/05/Aylik-Baz-Yuk-Elektrik-Kontrat-Ozet-Bilgiler.docx
150. EPİAŞ, VEP settlement page. https://www.epias.com.tr/uzlastirma/vadeli-elektrik-piyasasi-uzlastirmasi/
151. Tideseed, eptr2. https://github.com/Tideseed/eptr2
152. Alomaliye, DUY amendment on collateral and default, Oct. 21, 2026. https://www.alomaliye.com/2026/10/21/elektrik-piyasasinda-teminat-ve-temerrut-kurali-degisti/
