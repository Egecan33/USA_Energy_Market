# Trading and Risk Management in the US Energy Market

*Current as of 2026-11-01. Method note: the session's shared WebSearch budget ran out after two queries, so these notes rest on direct fetches of primary documents and public data services: the CFTC Commitments of Traders API, CFTC press releases, Federal Register and govinfo texts, EIA series, SEC XBRL company facts (data.sec.gov), market monitor reports, PJM committee decks, exchange rulebooks, and press releases on Nodal's site and PR Newswire. No search engine was queried by any other route. Blocked or unavailable: www.sec.gov filing pages (403, so no 10-Q narrative), ferc.gov (403), cmegroup.com (403), ir.theice.com (429 or JavaScript challenge), ercot.com (403), caiso.com (did not resolve), businesswire.com (403), law.justia.com (403). Tags: [computed] means my arithmetic on cited inputs. [illustrative] means assumed inputs. [via sibling] means a fact taken from another note in this directory and not re-fetched here. Page references are PDF pages of the linked file, not printed page numbers.*

## How does this actually work, step by step, including a worked numeric example where one helps?

### Takeaway

Every desk runs the same stack. Forwards fix the average price, day-ahead fixes the hour, real-time settles the error, and FTRs, basis swaps and options move the location, shape and volume risk that a flat hub hedge leaves behind. The commercial question is rarely the outright price. It is which residual risk you keep and whether you can fund the margin until it converges.

### Cited Findings

#### The settlement stack

- Only a small share of ERCOT power settles in real time, but real-time prices shape day-ahead and bilateral forward expectations, which is where most transactions occur — [ERCOT IMM 2025 SOM, PDF p.23](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- ERCOT's day-ahead market is voluntary and financial and cleared 62% of real-time load in 2025. Other US RTOs clear more than 90% day-ahead — [ERCOT IMM 2025 SOM, PDF p.72](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- The ICE bilateral screen for next-day delivery is a thin top layer. EIA republishes ICE data for seven major electricity hubs, while electricity products trade at more than two dozen hubs and gas products at more than 120 — [EIA wholesale data](https://www.eia.gov/electricity/wholesale/)
- PJM WH Real Time Peak next-day trades averaged 25,629 MWh a day, 30.5 trades and about 21 counterparties on the 192 delivery days in EIA's 2026 file through Oct. 27 [computed] — [EIA/ICE 2026 file](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx). Nodal alone traded 693.3 million MWh of power futures in Q3 2026, about 231 million MWh a month — [Nodal, Oct. 7, 2026](https://www.nodalexchange.com/nodal-exchange-achieves-growth-in-all-markets-in-september-2026/). The next-day screen at the benchmark hub is about 0.2% of that on a monthly basis [computed].

#### Contract anatomy

- A Nodal PJM Western Hub monthly real-time on-peak contract is 1 MW times the on-peak hours in the month, for example 332 MWh in a 332-hour month. On-peak is hour ending 0800 to 2300, Monday to Friday EPT, excluding NERC holidays. It settles financially against the average real-time hourly LMP for those hours, lists up to 156 months and last trades on the first business day after the contract period — [Nodal contract specifications, PDF p.692](https://www.nodalexchange.com/wp-content/uploads/nodal-exchange-contract-specifications-rulebook-appendix-a.pdf)
- All Nodal power contracts are 1 MW lots, and the exchange lists over 1,000 futures and options contracts on hundreds of RTO locations — [Nodal](https://www.nodalexchange.com/products-services/why-nodal-exchange/)
- ICE power lots are reported by the CFTC in several sizes: 1 MW per peak hour, about 352 MWh, about 400 MWh and 800 MWh. ERCOT North trades separately as RT peak, 7x8 and 2x16 — [CFTC COT, Oct. 27, 2026](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json)
- NYMEX Henry Hub futures are physically delivered, at 10,000 MMBtu — [CME, Sept. 2, 2026](https://www.prnewswire.com/news-releases/cme-group-sets-new-open-interest-record-in-henry-hub-natural-gas-futures-302868089.html); [CFTC COT units](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json). ICE Henry LD1 is a cash-settled look-alike of 2,500 MMBtu that settles on the NYMEX final price, stops trading three business days before the contract month and lists up to 156 months. Its page shows clearing venue "ICEU" — [ICE](https://www.ice.com/products/6590258/Henry-Hub-Natural-Gas-Futures)
- Rules of thumb [computed]: $0.01/MMBtu on a NYMEX contract is $100 and on an ICE LD1 lot is $25. At a 7,000 Btu/kWh heat rate, $1/MMBtu of gas is $7/MWh of fuel.

**Worked example A: a block hedge and its margin [illustrative, on cited prices].** A generator sells 50 MW of PJM Western Hub around-the-clock Cal-28. 2028 has 8,784 hours, so the position is 439,200 MWh. CBRE reports Cal-28 at about $55/MWh in January 2026 and above $75/MWh in early October — [CBRE, Oct. 1, 2026](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review). Notional rose from about $24.2M to about $32.9M. If the short is cleared, the $20/MWh move means about $8.8M of variation margin paid now, against plant value that shows up in 2028. The hedge worked and still drained liquidity.

#### Heat rate and spark spread

- PJM's market monitor computes spark spreads at a 7,000 Btu/kWh combined-cycle heat rate using zonal LMPs and daily gas, with Texas Eastern M3 for Western Hub — [PJM IMM Q2 2026 §7, PDF p.3-4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf). EIA uses 8,365 Btu/kWh for its MISO spark spread and 10,579 for its dark spread — [EIA, May 20, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67705). Conventions differ, so compare spreads only on the same basis.
- January to June average peak-hour spark spreads ($/MWh): Western Hub $36.73 in 2026 against $27.63 in 2025, BGE $57.29 against $37.01, PSEG $16.23 against $12.35, COMED $12.68 against $18.51. Standard deviations were much larger than the means: Western Hub $110.0, BGE $141.6 — [PJM IMM Q2 2026 §7, PDF p.4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)
- New entrant energy net revenues in the first half of 2026 rose 108% for a CT and 76% for a CC against the first half of 2025, as real-time load-weighted LMP rose 40.2% to $72.54/MWh. The IMM labels these theoretical — [PJM IMM Q2 2026 §7, PDF p.1-2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf). A new CC's half-year figure was $101,831/MW in AEP and $166,823/MW in APS — [same, Table 7-6, PDF p.9](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)
- ERCOT's average implied heat rate fell almost 28% in 2025 to a five-year low. Zero-marginal-cost hours pull it down and shortage hours push it up — [ERCOT IMM 2025 SOM, PDF p.26](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)

**Worked example B: what the PJM number is telling you [computed].** I divided the ICE next-day PJM West peak price by same-day Henry Hub spot, month by month, for 2026. The median implied heat rate (MMBtu/MWh) was Jan 16.5, Feb 17.7, Mar 17.5, Apr 22.2, May 17.8, Jun 18.3, Jul 24.7, Aug 23.9, Sep 25.5 and Oct 26.2 (through Oct. 27) — [EIA/ICE file](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx); [EIA Henry Hub daily](https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm). Mean October next-day peak was $97.83/MWh on mean Henry Hub of $3.03/MMBtu. Fuel for a 7.0 heat rate unit at Henry Hub is about $21/MWh, so most of the price is not fuel. Henry Hub is a rough proxy, because western PJM burns local gas at a basis.

**Worked example C: why a plant is an option, not a spread [illustrative].** Take the Western Hub figures above as a normal distribution: mean $36.73, standard deviation $110. A plant that runs only when the spread is positive earns E[max(S,0)] = $64.67/MWh against $36.73 for a fixed-run obligation. The $27.94 gap is extrinsic value in this toy case. Real hourly spreads are fat-tailed and plants have start costs and minimum run times, so the number shows the shape of the argument and is not a valuation.

#### Options and optionality

- NYMEX European-style natural gas options held 829,379 contracts of open interest and calendar spread options 86,615 on Oct. 27, 2026 — [CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json). Henry Hub options traded a record 811,662 contracts on Jan. 20, 2026 — [CME, Jan. 21, 2026](https://www.prnewswire.com/news-releases/cme-group-sets-new-record-in-natural-gas-futures-and-options-302667199.html)
- Power options exist but are not broken out as separate markets in the COT electricity list on Oct. 27, 2026 [computed from the dataset]. Nodal publishes calendar-year power option materials — [Nodal rulebook page](https://www.nodalexchange.com/regulation/nodal-exchange-regulation/participant-agreement-and-rulebook/)
- Market design is creating option-like products. ISO-NE's day-ahead ancillary schedules, introduced in March 2025, settle as call options on energy at real-time prices — [ISO-NE EMM 2025, PDF p.52 and p.28](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf). Since RTC, ERCOT day-ahead energy and ancillary positions are strictly financial and new virtual ancillary positions hedge the real-time reserve price — [ERCOT IMM 2025 SOM, PDF p.14](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)

#### Tolling

- Under a toll, the owner sells dispatch rights for fixed or structured payments. In a physical toll the offtaker schedules and bids the asset. In a virtual toll the owner operates and the offtaker takes the market risk through a swap. Floors with upside sharing and pure revenue shares sit further along the spectrum — [Modo, part one](https://modoenergy.com/research/en/battery-bess-offtake-tolling-agreements-route-market-contracts-ercot-explainer-part-one)
- Ten ERCOT battery tolls covering 1.6 GW had been announced by September 2025 and terms were "largely unknown." Weaker merchant revenue pushed developers toward them — [Modo, part two](https://modoenergy.com/research/en/pricing-tolling-agreements-guide-ercot-part-two-futures-revenue-forecast-irr)

**Worked example D: a toll [illustrative].** A 100 MW battery tolled at an assumed $9/kW-month earns the owner $10.8M a year regardless of dispatch. The toller pays that and keeps all arbitrage and ancillary revenue. If merchant revenue is $70/kW-year, the toller collects $7M, pays $10.8M and loses $3.8M. For a gas plant, the same structure is a strip of spark-spread calls: the toller supplies gas and takes the power. A 500 MW CC in AEP with the IMM's theoretical first-half 2026 revenue of $101,831/MW would have made about $50.9M of energy margin in six months, before capacity revenue [computed].

#### FTRs and CRRs

- Why they exist: load pays the high local price for all generation, generation at the low node is paid its low LMP, and the difference is congestion revenue. FTRs are the mechanism for returning it — [PJM IMM Q2 2026 §13, PDF p.1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)
- PJM sequence: annual ARR allocation in March, Annual FTR Auction from April to May, monthly balance-of-planning-period auctions, and a three-year Long Term auction with a window of about nine months. An ARR holder either takes auction revenue or self-schedules into the FTR. 26.5% of eligible ARRs were self-scheduled for 2026/27 — [PJM IMM Q2 2026 §13, PDF p.2, p.6, p.8](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)
- An FTR's target allocation is the day-ahead congestion price difference between source and sink times MW. That is its maximum value. If target allocations exceed congestion revenue over the planning period, all FTRs are prorated — [PJM IMM Q2 2026 §13, PDF p.3, p.7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)
- Names and allocation differ by market. MISO has FTRs and ARRs, and allocates ARRs once, before the annual auction — [MISO IMM 2025 SOM, PDF p.85-86](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf). New York has TCCs — [Leslie, Energy Economics](https://doi.org/10.1016/j.eneco.2020.105025). SPP has TCRs — [SPP MMU 2025 SOM, PDF p.15](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf). ERCOT sells CRRs at auction and pays the revenue to LSEs through CARD — [ERCOT IMM 2025 SOM, PDF p.88](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- ERCOT offers only 90% of forecast transmission capability in CRR auctions, sells less in long-term auctions and tops up in later ones. Its balancing fund is capped at $10M — [ERCOT IMM 2025 SOM, PDF p.87, p.90](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- ERCOT also has PTP obligations, a day-ahead product that pays the real-time spread. They paid 10.9% more in real time than their day-ahead cost in 2025, against 7.5% in 2024, and bid volume has grown 258% in a decade — [ERCOT IMM 2025 SOM, PDF p.77-78](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)

**Worked example E: an FTR obligation [illustrative, price cited].** Buy a 100 MW, 24-hour FTR for a 720-hour month at $0.44/MWh, the average monthly auction price in PJM's 2025/26 planning period — [PJM IMM Q2 2026 §13](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf). Cost is 72,000 MWh × $0.44 = $31,680. If day-ahead congestion from source to sink averages +$2.00/MWh, the holder receives $144,000 and nets $112,320. If it averages -$1.00/MWh, the holder pays $72,000 and is down $103,680. The buyer's loss is not capped at the premium. That is the difference between an obligation and an option, and it is what made GreenHat's portfolio dangerous.

#### Virtuals

- A PJM INC sells day-ahead and buys back in real time. A DEC does the reverse and profits if day-ahead is below real-time, after uplift and fees. An up-to-congestion transaction (UTC) is a paired INC at the source and DEC at the sink, so it nets the two legs — [PJM IMM Q2 2026 §3, PDF p.70](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)
- UTCs are restricted to 46 aggregates, after a February 2018 FERC order limited them to hubs, residual metered load and interfaces — [PJM IMM Q2 2026 §3, PDF p.44, p.51](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf). They have paid uplift since Nov. 1, 2020 — [same, PDF p.51, p.70](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)
- MISO participants build the same trade from offsetting virtual supply and demand, which the IMM calls "matched" transactions. They avoid RSG deviation charges, carry no energy price risk and averaged 1,694 MW in 2025 — [MISO IMM 2025 SOM, PDF p.62](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)

**Worked example F: virtuals [illustrative].** A 100 MW DEC buys at $40 day-ahead and sells at $55 real-time: +$1,500 for the hour before uplift. At $32 real-time it loses $800. A UTC from A to B earns (real-time B minus A) minus (day-ahead B minus A). If a line trips and the real-time spread is $200 against $3 day-ahead, a 100 MW UTC makes $19,700 for the hour. PJM's Dominion Hub to DOM_RESID_AGG path made $25.6M in the first half of 2026, most of it on May 26 when emergency outages hit the Greenway-Roundtable lines in Data Center Alley — [PJM IMM Q2 2026 §3, PDF p.50](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)

#### Basis, shape and volume

- A fixed-volume "bank hedge" is the most tested merchant wind structure and is particularly common in ERCOT. The project is paid at the node but settles the swap at the hub (basis risk), owes a fixed hourly volume whether or not it generates (volume risk), and the hourly profile can mismatch output (shape risk). Fixed volume is typically set at the P99 hourly profile. A synthetic PPA pays on a percentage of actual output, which removes volume, shape and curtailment risk, and can settle at the node. A proxy revenue swap also hedges wind speed — [Bartlett, RFF WP 19-06, PDF p.11-13](https://www.rff.org/documents/2008/WP_19-06_Bartlett.pdf)
- Peak ERCOT prices have moved from the 4 to 5 p.m. gross load peak to 7 to 9 p.m., the net load peak — [ERCOT IMM 2025 SOM, PDF p.27](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- A Cal-27 NP15 around-the-clock strip spreads higher gas costs across all 8,760 hours even as gas concentrates in evening hours, so a flat strip overpays daytime load — [CBRE, Oct. 1, 2026](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review) (CBRE advises buyers, so read the advice as advice)
- Gas basis is its own liquid market. ICE open interest on Oct. 27, 2026 in 2,500 MMBtu lots: AECO 926,082, Houston Ship Channel 896,663, Waha 741,417, Dominion South 736,824 — [CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json). Waha is still a live risk: on Oct. 30, 2026 NGI reported El Paso force majeures cutting capacity at one point to 180 MMcf/d from 616.8 MMcf/d, restored to about 552 MMcf/d on Oct. 29 — [NGI](https://naturalgasintel.com/news/epng-outages-jolt-san-juan-gas-prices-keep-waha-basis-risk-elevated/)

**Worked example G: a fixed-shape wind hedge in Uri [illustrative, price cited].** A wind farm owes 40 MW in an hour at a $25/MWh fixed price. Blades ice and it makes 5 MW. The hub prints $9,000/MWh, the level ERCOT held through mid-morning Feb. 19, 2021 — [ERCOT IMM 2021 SOM, PDF p.11](https://www.potomaceconomics.com/wp-content/uploads/2022/05/2021-State-of-the-Market-Report.pdf). The swap costs (9,000 - 25) × 40 = $359,000. Generation earns $45,000. The hour loses $314,000. A P99 volume limits how often this happens but cannot cap the loss when it does.

**Worked example H: a block hedge against load shape [illustrative].** A retailer buys 100 MW on-peak at $65 and its load is 130 MW in one spike hour at $1,000/MWh. The 30 MW overage costs $30,000 for that one hour, the same money as about 460 MWh at the $65 hedge price. In 2026 PJM Western Hub real-time exceeded $1,000/MWh in at least one five-minute interval on 32 days through Sept. 29, against 17 in 2025 and 6 in 2024 — [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review). Product response: Nodal's first daily futures (46 contracts, Jan. 8, 2026) and a planned Aug. 31 launch of 168 hourly contracts across 7 ERCOT and PJM hubs — [Nodal dailies](https://www.nodalexchange.com/nodal-exchange-announces-launch-of-power-daily-futures-contracts/); [Nodal press list](https://www.nodalexchange.com/press-releases/).

#### Venues and clearing

| Venue | Role | Latest evidence |
|---|---|---|
| Nodal Exchange / Nodal Clear | Largest self-reported power futures open interest; locational and 1 MW lots | 1.431 billion MWh OI, "~55%" share, Sept. 30, 2026; 280.6M MWh September volume — [Nodal](https://www.nodalexchange.com/nodal-exchange-achieves-growth-in-all-markets-in-september-2026/) |
| ICE Futures U.S. (Energy Div.) | Hub power lots, gas look-alikes and basis | LD1 OI 7,878,184 lots; PJM WH RT Peak Mini 949,628 lots, Oct. 27, 2026 — [CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json) |
| NYMEX (CME Group) | Physical Henry Hub benchmark and options | Futures OI record 1,807,497 on Sept. 1, 2026 — [CME](https://www.prnewswire.com/news-releases/cme-group-sets-new-open-interest-record-in-henry-hub-natural-gas-futures-302868089.html) |
| Electron Exchange DCM/DCO | New entrant, cash-settled binary options on electricity | CFTC staff no-action letter 25-35, Sept. 30, 2025 — [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9135-25) |

- ICE LD1 open interest was 19.7 billion MMBtu against 17.0 billion MMBtu for the NYMEX physical contract on Oct. 27, 2026 [computed from CFTC lots]. Cash-settled look-alike positions exceed the deliverable contract they reference. COT combined figures include options on a delta basis and spreads, so this compares scale, not net positions — [CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json)
- Venues split by region. On Oct. 27, 2026 Nodal led PJM with 2.58M lots to ICE's 1.90M, while ICE led ERCOT with 1.07M lots to Nodal's 0.31M [computed; lots are not equal in MWh] — [CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json)

#### CFTC oversight and position limits

- The CFTC's 2020 rule, published Jan. 14, 2021, sets federal limits on 25 core referenced futures and linked instruments. Energy contracts are limited only in the spot month. The four energy contracts are NYMEX NG, CL, HO and RB. Electricity is not on the list. Non-spot months are left to exchange-set limits or accountability — [CFTC position limits page](https://www.cftc.gov/IndustryOversight/MarketSurveillance/SpeculativeLimits/index.htm)
- NG spot-month federal limit: 2,000 contracts. For cash-settled NG referenced contracts the 2,000 applies per exchange, with another 2,000 across economically equivalent OTC swaps. A trader with no physically settled position may use the conditional exemption: up to 10,000 cash-settled contracts per exchange plus 10,000 OTC. Spread exemptions cannot be used to exceed it — [CFTC position limits page](https://www.cftc.gov/IndustryOversight/MarketSurveillance/SpeculativeLimits/index.htm)
- A bona fide hedge must substitute for a physical-channel position, be economically appropriate to reducing risk, and arise from a change in value of assets, liabilities or services. Enumerated hedges need no federal application but still need an exchange exemption — [CFTC position limits page](https://www.cftc.gov/IndustryOversight/MarketSurveillance/SpeculativeLimits/index.htm)
- Nodal's limits apply to spot-month power positions from the close of the trading day before the first day of the calendar month, and bona fide hedge exemptions are applied for through the compliance department — [Nodal rulebook, PDF p.80, p.119](https://www.nodalexchange.com/wp-content/uploads/nodal-exchange-rulebook.pdf)
- Four RTO product groups sit under a 2013 CFTC exemption: Financial Transmission Rights, Energy Transactions, Forward Capacity Transactions, and Reserve or Regulation Transactions. Each FTR must be linked to physical transmission capability, and the CFTC keeps its anti-fraud and anti-manipulation authority — [78 FR 19880](https://www.govinfo.gov/content/pkg/FR-2013-04-02/html/2013-07634.htm)
- FERC's anti-manipulation rule bars fraud "in connection with" jurisdictional electric energy or transmission — [18 CFR 1c.2](https://www.law.cornell.edu/cfr/text/18/1c.2). Manipulation of natural gas futures themselves falls within the CFTC's exclusive jurisdiction — [Hunter v. FERC, 711 F.3d 155 (D.C. Cir. 2013)](https://static.case.law/f3d/711/html/0155-01.html)

#### Credit and collateral

- FERC Order 741 (effective Nov. 26, 2010) requires RTOs to shorten billing and settlement to no more than seven days each, cap unsecured credit at $50M per participant, eliminate unsecured credit in FTR markets, protect their netting in a bankruptcy, and set minimum participation criteria — [75 FR 65942](https://www.govinfo.gov/content/pkg/FR-2010-10-27/html/2010-27129.htm). Corrected 2026-12-28: making the RTO a party to each transaction was the proposal. The final rule gives four options (P 116-117): become the central counterparty, take a security interest, propose an equivalent, or set credit on gross obligations
- PJM FTR initial margin now uses Historical Simulation. PJM proposed a 97% confidence level, the IMM wanted 99% moving to 100%, and FERC directed 99% on Sept. 21, 2023 — [PJM IMM Q2 2026 §13, PDF p.77](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)
- ERCOT sizes collateral on Total Potential Exposure, with TPEA tied to wholesale price variation and TPES tied to CRR positional risk. Collateral held was $6.86B in 2025, nearly flat, and participants post well above the minimum to avoid sudden exclusion — [ERCOT IMM 2025 SOM, PDF p.76](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)

**Worked example I: a gas margin call [computed, prices cited].** The February 2026 NYMEX contract rose from $3.120 to $4.875 between Jan. 14 and Jan. 21, 2026 — [EIA](https://www.eia.gov/naturalgas/weekly/). A trader short 1,000 contracts lost $1.755 × 10,000 × 1,000 = $17.55M of variation margin in a week, before any rise in initial margin.

#### How desks and prop shops make money

Each channel below comes with evidence of its size. None of this is a claim about any single firm.

- **Risk transfer.** Hedgers pay for certainty. PJM forward premia are significant and vary with demand and price volatility — [Longstaff and Wang, Journal of Finance, 2004](https://doi.org/10.1111/j.1540-6261.2004.00682.x). ERCOT's day-ahead premium was $1.17/MWh in 2025, with a $12/MWh average absolute difference — [ERCOT IMM 2025 SOM, PDF p.72](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- **Transmission and congestion modelling.** Financial entities earned $1.58B on PJM FTRs in 2025/26 — [PJM IMM Q2 2026 §13, PDF p.45-47](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf). The top 5 financial firms took $640M at $0.55/MWh, on 18.1% of financial MWh — [same, Table 13-34, PDF p.48](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)
- **Day-ahead versus real-time arbitrage.** First-half 2026 PJM profits were $58.1M on INCs, $26.7M on DECs and $77.2M on UTCs, against $29.8M, $39.9M and $49.1M of uplift paid — [PJM IMM Q2 2026 §3, PDF p.75](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf). In MISO, 2025 virtual profit averaged $0.59/MWh gross: $0.66 for financial participants and $0.06 for physical — [MISO IMM 2025 SOM, PDF p.62](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)
- **Market design rents.** Fast-start pricing moved cumulative virtual profits by -$504.3M for INCs, +$615.7M for DECs and +$22.1M for UTCs from Sept. 1, 2021 through June 30, 2026 — [PJM IMM Q2 2026 §3, PDF p.76](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf). MISO's IMM labels $103.1M of 2025 virtual profit "rent seeking" from unmodeled constraints or loss factors, against $22.5M of net convergent profit [sum computed] — [MISO IMM 2025 SOM, Table 3, PDF p.63](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)
- **Asset-backed optionality.** Tollers and owners keep the extrinsic value in examples C and D. Buyers paid $727 to $1,991/kW for gas plants in deals from 2025 to early 2026 — [PJM IMM Q2 2026 §7, Table 7-19, PDF p.18](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)

### Inferences

- A flat hub hedge removes less risk each year. Scarcity is concentrating in few hours and locations, so the risk that matters is the tail spread between hub, zone and hour. The new products (dailies, hourlies, DA A/S call options, virtual ancillary positions) point the same way.
- PJM's implied heat rate against Henry Hub rising to about 26 while gas stayed near $3 says the marginal PJM MWh is pricing scarcity and congestion, not fuel. A desk that hedges PJM with Henry Hub alone holds a large unhedged scarcity position.
- Gas and power margin behave differently. Gas can gap on a few days of weather. Power forwards move on structural repricing like the Cal-28 rally. The first needs intraday liquidity and the second needs multi-year funding capacity.
- Tolling and FTRs are both ways of buying a distribution rather than a price. A trader's real edge is usually a better estimate of the tail, which is why model quality on outages and shift factors matters more than a view on the outright.

### Gaps

- ICE and CME power contract specifications could not be read directly (cmegroup.com blocked; no ICE power product page fetched). Peak-hour definitions outside PJM are therefore not stated here.
- Bilateral documentation (EEI, ISDA, NAESB master agreements), threshold terms and rating triggers could not be sourced.
- Current CME and ICE initial margin levels for Henry Hub and power could not be retrieved.
- ERCOT's own CRR and CARD documents were blocked (403). Absolute 2025 CRR auction revenue is in a figure whose text is garbled in the PDF, so only growth rates are given.
- CAISO CRR and convergence bidding data could not be retrieved because caiso.com did not resolve.
- Public toll prices remain unavailable. Example D uses an assumed $9/kW-month.

## Who are the players, what are their incentives, and who pays whom?

### Takeaway

Physical players are structurally opposed: generators are long power and short gas, load-servers are short power, producers are long gas. Financial players earn the risk premium for bridging them, and in FTRs they now own almost all of the product. In PJM's 2025/26 planning period, FTR holders earned $2.2B, the highest on record since at least 2010/11, and the market monitor counts a $2.2B shortfall in congestion returned to load.

### Cited Findings

#### Players and incentives

| Player | Natural position and incentive | Evidence |
|---|---|---|
| Producers | Long gas, sell forward | Producer/merchant positions on NYMEX NG: 240,261 long and 243,890 short on Oct. 27, 2026 — [CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json) |
| IPPs | Long spark spread; sell power, buy gas; want forward lock but carry collateral | Vistra margin deposits $1.44B, June 30, 2026 — [XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001692819.json) |
| Utilities, co-ops, munis | Short power when load exceeds owned supply; hold ARRs for load | 1,626 ARR participants in 131 parents for 2026/27 — [PJM IMM §13, PDF p.6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| Retailers | Short fixed-price sales; buy blocks and shape; exposed to load and tail | Several Texas REPs exited after Uri — [ERCOT IMM 2021 SOM, PDF p.13](https://www.potomaceconomics.com/wp-content/uploads/2022/05/2021-State-of-the-Market-Report.pdf) |
| Hyperscalers | Very large long-dated load; increasingly hold wholesale authority | Google Energy LLC, Amazon Energy LLC, Microsoft Energy LLC filings; see below |
| Banks and swap dealers | Intermediate end-user swaps; hedge in futures | Swap dealers 261,910 long and 21,754 short on NYMEX NG, Oct. 27, 2026 — [CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json) |
| Trading houses and multi-strategy funds | Physical plus financial, pipeline capacity as optionality | Citadel Energy Marketing and Trafigura Trading on Iroquois negotiated rates; see below |
| Funds and prop firms | Risk premium, congestion models, day-ahead convergence | 89.2% of PJM FTRs held by financial entities in 2025/26 — [PJM IMM §13, PDF p.5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| Exchanges and clearing houses | Volume and open interest fees; default waterfalls | Nodal, ICE, CME above |
| RTOs | Not-for-profit counterparty; defaults are socialized under current rules | [PJM IMM §13, PDF p.77-78](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| Market monitors and regulators | Monitor conduct; FERC on power and transmission, CFTC on derivatives | See Q3 and Q4 |

- PJM's IMM defines financial entities as accounts taking financial positions, typically banks and trading firms, including foreign utilities trading financially — [PJM IMM Q2 2026 §3, PDF p.47](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf). They were 96.6% of cleared INC and DEC MWh in the first half of 2026 — [same, PDF p.47-48](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf). They bought 96.6% of FTRs in monthly auctions in 2025/26 — [PJM IMM §13, PDF p.7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)

#### Hyperscalers and trading houses in the public record

- Atem Energy LLC filed for market-based rate authority on Sept. 16, 2025, effective Nov. 16, 2025, in docket ER25-3440 — [FR, Sept. 19, 2025](https://www.govinfo.gov/content/pkg/FR-2025-09-19/html/2025-18173.htm)
- Google Energy LLC files triennial market power analyses, including for the Northeast on Aug. 17, 2026 — [FR, Aug. 21, 2026](https://www.govinfo.gov/content/pkg/FR-2026-08-21/html/2026-17089.htm). Amazon Energy LLC's triennial for the Northeast was filed June 30, 2026 under AZ721 LLC — [FR, July 9, 2026](https://www.govinfo.gov/content/pkg/FR-2026-07-09/html/2026-13885.htm). Microsoft Energy LLC revised its market-based rate tariff effective July 31, 2025 — [FR, Aug. 4, 2025](https://www.govinfo.gov/content/pkg/FR-2025-08-04/html/2025-14699.htm)
- Citadel Energy Marketing LLC appears on an Iroquois negotiated rate effective Nov. 1, 2026 — [FR, Oct. 13, 2026](https://www.govinfo.gov/content/pkg/FR-2026-10-13/html/2026-20853.htm), as does Trafigura Trading LLC — [FR, Oct. 2, 2026](https://www.govinfo.gov/content/pkg/FR-2026-10-02/html/2026-20217.htm)
- Hartree Partners LP filed a change in status alongside Newark Energy Center entities on July 31, 2026 — [FR, Aug. 14, 2026](https://www.govinfo.gov/content/pkg/FR-2026-08-14/html/2026-16632.htm). Merrill Lynch Commodities files triennials — [FR, Jan. 6, 2025](https://www.govinfo.gov/content/pkg/FR-2025-01-06/html/2024-31653.htm). DC Energy commented on an SPP tariff filing in 2025 — [FR, June 27, 2025](https://www.govinfo.gov/content/pkg/FR-2025-06-27/html/2025-11947.htm)
- Consolidation changes who holds hedges. Constellation closed Calpine on Jan. 7, 2026 ($26.6B, 27,000 MW, $985/kW). NRG closed LS Power assets on Jan. 30, 2026 ($12B, 13,000 MW, $923/kW). Talen closed Energy Capital assets on June 15, 2026 ($3.45B, 2,600 MW, $1,327/kW). LS Power agreed on Mar. 18, 2026 to buy 4,400 MW from Constellation for $5B ($1,142/kW) — [PJM IMM Q2 2026 §7, Table 7-19, PDF p.18](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)

#### Who pays whom: PJM FTRs, 2025/26 planning period (history, final)

| Flow | Amount | Source |
|---|---|---|
| Day-ahead hourly congestion revenue collected | $5,652.3M | [§13 Table 13-47, PDF p.65](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| FTR target allocations, net | $5,130.3M | same |
| FTR auction revenue paid by buyers, all auctions | $2,158.1M | same |
| ARR target allocations of ARR holders (load), all residual ARRs included | $1,918.1M | [§13 Table 13-10, PDF p.23](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf), corrected 2026-12-28. Table 13-47 prints $1,885.5M, which leaves part of the residual ARRs out and does not rebuild the $239.9M below |
| Remaining surplus distributed to ARR holders | $762.0M, of which $522.1M congestion and $239.9M auction revenue | [§13, PDF p.8, p.65](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| FTR profits, all participants | $2.2B, up from $897.3M | [§13, PDF p.8](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| of which financial | $1,578.4M | [§13 Table 13-33, PDF p.47](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| of which physical plus physical ARR | $595.3M | same |
| Share of congestion offset for load | 55.7%; 65.7% cumulative since 2011/12 | [§13, PDF p.4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| IMM's "underpayment" of load | $2.2B, largest in a single period; $7.1B since 2011/12 | same |

- January 2026 alone produced FTR revenue of $1,359.7M against $996.0M of target allocations — [§13 Table 13-48, PDF p.65](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)
- 90.2% of participants, weighted by MW, were profitable in 2025/26 — [§13, Table 13-35 discussion, PDF p.48](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)

#### Elsewhere

- **ERCOT.** Buyers pay CRR auction prices, ERCOT passes the revenue to LSEs through CARD, and day-ahead congestion rent funds CRR payments. In aggregate CRRs have been profitable every year except 2024 (a 1.5% loss), and profitability rose almost 21% in 2025. Auction revenue grew almost 6%. The day-ahead surplus of about $293M went to LSEs above the $10M fund cap — [ERCOT IMM 2025 SOM, PDF p.88-90](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- **MISO.** Day-ahead congestion was $1.6B in 2025, up 27%, about 72% of the value of real-time congestion, and FTRs were fully funded — [MISO IMM 2025 SOM, Figure 28 discussion](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf). Prompt-month MPMA forward-flow FTRs sold $26M below day-ahead value, and counter-flow buybacks cost $48.6M over value, up 82% — [same, PDF p.83-84](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)
- **SPP.** TCR funding was 85% in 2025, below the 90 to 100% target, a $358M shortfall. ARR funding was 128%. LSEs in aggregate were over-hedged at 158% of total congestion cost — [SPP MMU 2025 SOM, PDF p.15, p.164-165](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)

### Inferences

- In PJM, load is the short seller of a right it mostly does not price. Financial firms hold the long side. The IMM's framing is one-sided, but the arithmetic of who holds what is not in dispute.
- Large profit years cluster with extreme events. January 2026's FTR revenue shows that a single storm can decide a planning period. FTR portfolios are therefore short-volatility for the seller and long-tail for the holder. Load, as ARR-based seller, is short that tail.
- Hyperscalers holding market-based rate authority gain the option to manage their own hedges, resell and schedule. That is more important for competitive retail and for sleeved PPAs than for day-to-day hub liquidity, at least so far. I found no volume data.
- Trading houses taking firm pipeline capacity are buying basis optionality. This is the gas equivalent of holding an FTR.

### Gaps

- Trading house and prop-firm profits for US power and gas are not public in anything I could retrieve. Vitol, Mercuria, Trafigura and Citadel annual reports were not accessible. This is a material gap.
- I recall 2025 press reports linking Atem Energy to Meta, but could not confirm that from a primary source here, so the filing is reported without attribution.
- Jane Street returned no FERC notice hits in a Federal Register query since 2024. That does not establish absence, because participants can trade through other entities or exchanges only.
- Retail hedging ratios and data center contract terms are not public.
- PJM's own response to the IMM's FTR framing was not retrieved.

## What changed between 2024 and November 2026? Report the latest figures, rulings, auction results, prices and policy status with exact dates.

### Takeaway

Three shifts define the period. PJM moved from a gas-priced market to a scarcity-priced one, with forwards following. Winter Storm Fern set the highest Henry Hub spot print in EIA's daily series. The CFTC turned deregulatory with a single sitting member, cutting reporting and taking new products case by case, while position limits stayed as written in 2020.

### Cited Findings

#### Current status, latest dated figures

| Metric | Latest | As of | Source |
|---|---|---|---|
| Henry Hub spot | $2.76/MMBtu; $2.52 on Oct. 26; October high $3.30 on Oct. 15 | Oct. 27, 2026 | [EIA daily](https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm) |
| NYMEX December gas | Slid below $2.850 intraday | Oct. 30, 2026 | [NGI](https://naturalgasintel.com/news/winter-on-the-ropes-natural-gas-bulls-feel-the-punch/) |
| Working gas | 3,724 Bcf; +38 vs 5-year; -147 vs last year | Oct. 23, 2026 | [EIA WNGSR](https://ir.eia.gov/ngs/ngs.html) |
| EIA Henry Hub forecast | $3.16 for 2027; January 2026 averaged $7.72 | Oct. 2026 STEO | [EIA](https://www.eia.gov/outlooks/steo/archives/oct26.pdf) |
| NYMEX NG managed money | Net short 205,464, widest since this market name's data begins in Feb. 2022; 526,738 spreading | Oct. 27, 2026 | [CFTC COT, computed](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json) |
| PJM load-weighted RT LMP | $75.03/MWh year to date; September $82, against $44 and $32 in the prior two Septembers | Oct. 28, 2026 deck | [PJM](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf) |
| PJM Western Hub, EIA | $60.09 in 2025, $84.95 2026F, $79.03 2027F | Oct. 2026 STEO | [Table 7a, PDF p.45](https://www.eia.gov/outlooks/steo/archives/oct26.pdf) |
| ERCOT North, EIA | $37.33, $33.68, $34.58 | same | same |
| ISO-NE Internal Hub, EIA | $75.58, $74.02, $69.54 | same | same |
| Western Hub forwards | Cal-28 above $75 (from about $55 in January), Cal-30 near $70, day-ahead 2026 average $72.87 | About Oct. 1-5, 2026 | [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review) |
| ERCOT North forwards | Summer on-peak Cal-27 and Cal-28 down about $25 in six weeks; Cal-28 down about $15 just after Aug. 3 | Sept. 23, 2026 | [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review) |
| NP15 Cal-27 | About $16/MWh or 52% above 2026 year-to-date index | Oct. 5, 2026 | [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review) |
| PJM Annual FTR Auction | 2026/27 net revenue $3,755.8M, up 98.2% from $1,895.3M | 2026 auction | [§13 Table 13-47, PDF p.65, and text, PDF p.53](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf), corrected 2026-12-28. The report's overview (PDF p.8) prints $1,875.3M, which does not give 98.2% |
| PJM FTR funding | September payout 88% (-$57.4M); 2026/27 planning period 100% (+$279.1M) | Oct. 28, 2026 deck | [PJM, slide 48](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf) |
| Nodal power | OI 1.431B MWh, "~55%" share; Q3 volume 693.3M MWh | Sept. 30, 2026 | [Nodal](https://www.nodalexchange.com/nodal-exchange-achieves-growth-in-all-markets-in-september-2026/) |
| Nodal gas | Q3 297.2M MMBtu, +63%; OI 40M MMBtu, +338% | Sept. 30, 2026 | same |
| CME energy | September ADV 3.1M, +37%; Henry Hub futures 602,000, +20%; Q3 energy 2.7M, +16% | Oct. 2, 2026 | [CME](https://www.prnewswire.com/news-releases/cme-group-reports-record-average-daily-volume-for-september-and-q3-driven-by-growth-across-asset-classes-302897134.html) |
| ERCOT collateral | $6.86B | 2025 | [ERCOT IMM, PDF p.76](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| CFTC | Chairman Selig is the only commissioner listed on a five-seat body | Oct. 2026 page | [CFTC](https://www.cftc.gov/About/Commissioners/index.htm) |

#### Changes in date order

**2024 (history)**

- Oct. 30, 2024: Henry Hub futures open interest hit 1.73M, with a record 25% of trading from outside the US — [CME](https://www.prnewswire.com/news-releases/henry-hub-futures-reach-record-open-interest-as-international-demand-soars-302293257.html). Nov. 8, 2024: new record of 1,801,183 — [CME](https://www.prnewswire.com/news-releases/cme-group-sets-new-open-interest-record-in-henry-hub-natural-gas-futures-302868089.html)
- 2024 was the least profitable year ever for PJM UTCs — [PJM IMM §3, PDF p.72](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf). ERCOT CRRs lost about 1.5% that year — [ERCOT IMM, PDF p.89](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)

**2025 (history)**

- March 2025: ISO-NE day-ahead ancillary services began, adding a call-option-style product — [ISO-NE EMM 2025, PDF p.28, p.52](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)
- July 2025: PJM ARR funding was deficient for the first time since ARRs were introduced, because monthly auction revenue could not cover high residual ARR target allocations. It was made whole by the end of the planning period — [§13, PDF p.6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)
- 2025 prices: on-peak day-ahead at PJM Western Hub averaged $59, up from $39 in 2024 and 2023 — [SPP MMU 2025 SOM, p.134, via sibling index](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)
- Sept. 30, 2025: CFTC staff no-action relief for Electron Exchange's planned electricity binary options — [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9135-25)
- Dec. 5, 2025: ERCOT RTC+B went live [via sibling] — [Yes Energy](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb). Day-ahead positions became strictly financial — [ERCOT IMM, PDF p.14](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). Calpine dropped its Voluntary Mitigation Plan during its merger, leaving only Luminant's — [same, PDF p.142](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- Dec. 19, 2025: CFTC staff letter 25-51 set a pilot excluding certain Energy Commodity End User Swaps from the swap dealer de minimis calculation, with monthly reporting. Then-Acting Chairman Pham blamed "punitive Dodd-Frank costs" for dealer exits. DOE's deputy secretary endorsed it — [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9161-25)
- Dec. 22, 2025: Michael Selig sworn in as CFTC chairman — [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9164-25)

**2026 (current cycle)**

- Jan. 7 and Jan. 30: Constellation-Calpine and NRG-LS Power closed — [PJM IMM §7, Table 7-19](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)
- Jan. 8: Nodal launched its first power dailies — [Nodal](https://www.nodalexchange.com/nodal-exchange-announces-launch-of-power-daily-futures-contracts/)
- Jan. 20: CME natural gas complex volume record of 2,576,346 contracts, up 15% from the Nov. 14, 2018 record — [CME](https://www.prnewswire.com/news-releases/cme-group-sets-new-record-in-natural-gas-futures-and-options-302667199.html)
- Jan. 23: Henry Hub spot $30.72/MMBtu, then $25.01 on Jan. 26. These are the two highest values in EIA's daily series, above Uri's $23.86 on Feb. 17, 2021 — [EIA, series checked to 1997](https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm)
- Jan. 26 to 30: ICE next-day PJM West peak traded $412.84, $1,014.40, $569.86, $482.08, $370.26. Mass Hub next-day for Jan. 28 traded $626.71 — [EIA/ICE file](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx). MISO gas cost reached $549/MWh-equivalent on Jan. 27 from $25 on Jan. 20 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67705)
- January PJM virtuals: INCs made $83.1M and DECs lost $55.2M, so day-ahead cleared above real-time in aggregate that month — [PJM IMM §3, Table 3-49, PDF p.75](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)
- Mar. 3 and 6: CME energy records, 8.3M contracts on Mar. 6, with crude at 5.73M, on "geopolitical shifts" — [CME](https://www.prnewswire.com/news-releases/cme-group-energy-complex-reaches-all-time-daily-volume-record-of-8-3-million-contracts-302708145.html)
- Mar. 24: FERC Order 917 on Electric Quarterly Report filing — [Federal Register](https://www.federalregister.gov/documents/2026/03/24/2026-05709/order-no-917-filing-process-and-data-collection-for-the-electric-quarterly-report)
- April to May: PJM 2026/27 Annual FTR Auction doubled revenue even as buy and self-scheduled bids fell 34.1% in MW — [§13, PDF p.7-8](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)
- May 26: emergency outages on Greenway-Roundtable lines in Data Center Alley gave UTCs $24.5M in a day. May was the most profitable UTC month since December 2022 — [PJM IMM §3, PDF p.12, p.72](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)
- June 22: CFTC request for comment on 24/7 energy futures and perpetuals — [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9259-26). July 9: CFTC stayed CME's self-certified 24/7 crude contract — [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9265-26). Oct. 2: CME suspended its 24/7 10-barrel crude plan, saying key constituents worried about unintended consequences — [CME](https://www.prnewswire.com/news-releases/cme-group-suspends-plans-to-launch-247-10-barrel-crude-oil-contract-302897449.html). Dec. 15: CFTC roundtable — [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9318-26)
- July 2: PJM load 162.7 GW, Western Hub $2,459/MWh, BGE and PEPCO above $3,000 — [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)
- July 13: CFTC final rule easing uncleared margin for seeded funds and widening eligible collateral — [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9266-26)
- July 17: CFTC ended routine Part 20 large trader reporting for physical commodity swaps, keeping recordkeeping and special calls. Daily visibility now rests on swap data repositories — [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9269-26); [order](https://www.govinfo.gov/content/pkg/FR-2026-07-21/html/2026-14710.htm)
- July 22: ERCOT demand record of 91.3 GW, then above 90 GW on eight straight August days — [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)
- Aug. 3: Texas governor's letter pausing data center connection studies knocked ERCOT forwards — [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)
- Aug. 11 to Sept. 3: compute derivatives arrive. CME and Silicon Data planned two GPU rental futures for Oct. 5 — [CME](https://www.prnewswire.com/news-releases/cme-group-and-silicon-data-to-launch-compute-futures-on-october-5-to-unlock-new-way-to-hedge-ai-risks-302848593.html). The CFTC asked for comment, due Oct. 20, doubting compute's commodity characteristics such as fungibility — [FR, Aug. 21, 2026](https://www.govinfo.gov/content/pkg/FR-2026-08-21/html/2026-17163.htm). Nodal and Compute Desk announced their own plan and pitched pairing power and compute on one venue — [Nodal](https://www.nodalexchange.com/nodal-exchange-and-compute-desk-to-launch-compute-futures-contracts/)
- Aug. 26: CME plans cash-settled wind power futures and options for Q4, pending review, including an ERCOT index — [CME](https://www.prnewswire.com/news-releases/cme-group-enters-wind-market-with-contracts-designed-for-renewable-energy-hedging-302860083.html)
- Sept. 1: Henry Hub futures open interest record of 1,807,497 — [CME](https://www.prnewswire.com/news-releases/cme-group-sets-new-open-interest-record-in-henry-hub-natural-gas-futures-302868089.html). COT futures-and-options combined peaked at 1,853,483 on Sept. 22 — [CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json)
- Sept. 16: with more than 20 GW on planned maintenance, Western Hub hit $4,332/MWh and BGE passed $5,000 — [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)
- Oct. 13: Western Hub hourly LMP passed $1,500/MWh at 108 GW peak load with 46 GW of planned and 60 GW of total outages — [Yes Energy](https://www.yesenergy.com/blog/planned-outage-pjm-oct-13-price-spike)
- Oct. 15: Nodal said Paul Cusenza will retire as CEO on Mar. 15, 2027, with Demetri Karousos succeeding — [Nodal](https://www.nodalexchange.com/nodal-exchange-announces-executive-leadership-transition/)
- Oct. 27: CFTC said COT will move to twice weekly by end-2026, with Monday data on Wednesday and Wednesday data on Friday — [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9316-26)

#### What did not change

- Federal position limits: the 2020 rule and its 2,000-contract NG spot limit remain on the CFTC's page. I found no position-limit rulemaking in CFTC press releases for 2025 to Oct. 2026 or in Federal Register queries — [CFTC](https://www.cftc.gov/IndustryOversight/MarketSurveillance/SpeculativeLimits/index.htm); [press list](https://www.cftc.gov/PressRoom/PressReleases). A staff no-action extension on aggregation was issued July 18, 2025 — [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9095-25)
- FTR design: all the IMM's major recommendations remain "Not adopted" as of the Q2 2026 report, some dating to 2012 — [§13, PDF p.9-10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)

#### Credit and balance sheets

- Vistra margin deposits: $3,137M (Dec. 31, 2022), $406M (Dec. 31, 2024), $1,133M (Dec. 31, 2025), $1,436M (June 30, 2026) — [XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001692819.json)
- Constellation cash collateral posted: $635M (Dec. 31, 2024), $1,399M (Dec. 31, 2025), $2,456M (June 30, 2026). Letters of credit outstanding went from $2,085M to $4,544M in Q1 2026, the quarter it closed Calpine, and were $4,161M at June 30 — [XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001868275.json)
- PJM's minimum credit reform: FTR participants' minimum tangible net worth doubles from $1M to $2M and others' from $500,000 to $1M, with a $200,000 yearly rise for five years for others and 3% a year afterwards. Members Committee approved it Jan. 22, 2026. It starts on the first Dec. 31 after FERC approval — [§13, PDF p.77](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)
- PJM recorded four payment and two collateral defaults in the first half of 2026. Payment defaults were promptly cured — [§13, PDF p.77](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)
- MISO's IMM found a $74M valuation change between June 2024 and December 2025 from redefining aggregate nodes, as large data center loads shift load distribution after FTR positions are set — [MISO IMM 2025 SOM, PDF p.86-87](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)

### Inferences

- The doubling of PJM annual FTR revenue while bid MW fell by a third says buyers repriced congestion rather than added volume. Load, via ARRs, captures more of this as auction revenue in 2026/27, so next year's "offset" statistic could improve even if the design does not.
- Nodal's reported open interest and notional imply an average price of about $55.0/MWh at end-2025, $53.7 in March, $55.2 in May and $58.6 in July 2026 [computed: notional ÷ (2 × MWh)] — [Nodal year-end](https://www.nodalexchange.com/nodal-exchange-achieves-year-end-records-in-power-and-environmental-markets-in-2025/); [Nodal press list](https://www.nodalexchange.com/press-releases/); [Nodal July release](https://www.businesswire.com/news/home/20260806105898/en/Nodal-Exchange-Achieves-New-Records-in-Power-and-Environmental-Markets-in-July). That is a rough market-wide forward price gauge. It mixes hubs and tenors, so read direction, not level.
- The fall in the PJM Cal-30 price below Cal-28 is unusual for a market that expects tightening to deepen, and it reflects thin trading and flat gas curves, as CBRE notes. It is more likely a liquidity artifact than a forecast.
- Collateral rose with power forwards in 2026 even though gas ended lower. That is consistent with generators being short forwards. Constellation's figures also absorb Calpine, and balance-sheet tags do not separate exchange margin from other collateral, so this is suggestive only.
- With a single CFTC commissioner and fewer routine swap reports, surveillance depends more on SDR data quality and on exchanges. That matters most for OTC power and basis, where no federal limits apply.

### Gaps

- ICE's own Q3 2026 figures could not be read (IR site blocked, SEC page 403). ICE data here is CFTC open interest only.
- Whether CME's Oct. 5 compute futures and Nodal's Aug. 31 hourly contracts actually began trading, and at what volume, was not confirmed.
- Q3 2026 results for Vistra, Constellation, NRG and Talen were not in the feed I could reach. Their hedge percentages and realized prices are therefore missing.
- The PJM Q3 market monitor report was not available; PJM figures stop at June 30, 2026 except where the Oct. 28 deck updates them.
- CBRE's forward prices come from a broker dataset. I could not cross-check them against settlement curves. EIA's Natural Gas Weekly Update page still displayed the Jan. 21, 2026 edition on Nov. 1. A sibling note reports EIA replaced it with a supplement.
- §13 states two values for the 2026/27 annual weighted average price: $0.40/MW in the overview and $6.76/MW in Table 13-28. They may use different bases. I use revenue instead.
- §13 prints "$9523.3 million" of excess target allocations. That looks like a typo and is not used.

## What are the live disagreements, and what is the strongest evidence on each side?

### Takeaway

The sharpest fight is whether FTR profits are a fair return for risk or a transfer from load enabled by a flawed design. Close behind are whether virtuals improve or merely mine markets, and whether PJM's forward curve is pricing durable scarcity or a tail that supply and policy will fix. Regulation is moving from "how much speculation" to "how much reporting and what counts as a commodity."

### Cited Findings

#### 1. Are FTR profits a design flaw?

- **Flaw (PJM IMM).** ARRs and self-scheduled FTRs offset only 55.7% of congestion in 2025/26. The product is path based while congestion is network based. In 2025/26, 90.0% of congestion came from constraints outside the load's zone, but only 21.4% of ARR MW source outside it. The IMM calls FTR financial profits persistent and says competition should erode them. It wants rights to actual congestion assigned to load by node — [§13, PDF p.4, p.9, p.45, p.76](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)
- **Evidence the other way.** The IMM itself rates market structure competitive and ownership unconcentrated — [§13, PDF p.5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf). A firm-level New York TCC study found no evidence generators profit by leveraging downstream market power. Instead a small set of experienced financial traders tended to improve information and liquidity — [Leslie, Energy Economics](https://doi.org/10.1016/j.eneco.2020.105025). Profits are lumpy: financial entities lost money in 2019/20 once GreenHat is counted, made $227M in 2023/24 and $1.58B in 2025/26 — [§13 Table 13-33](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf). ERCOT buyers lost 1.5% in 2024 — [ERCOT IMM, PDF p.89](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- **Related, ERCOT and MISO.** ERCOT's IMM says derating CRRs when congestion rent suffices adds needless risk; deration cut payments by $33M in 2025 — [ERCOT IMM, PDF p.91](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). MISO's IMM wants only about a third of capability sold in the annual auction, down from 90%, because monthly auctions lack liquidity — [MISO IMM, PDF p.85-86](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)
- **Long-term rights.** PJM's IMM wants the Long Term FTR product eliminated because it sells rights never offered to ARR holders — [§13, PDF p.9](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf). ERCOT's IMM says long-dated CRR auctions add hedging opportunities and support forward price formation — [ERCOT IMM, PDF p.87](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)

#### 2. Do virtuals help?

- **Yes.** California day-ahead prices better reflected real-time at all locations after financial trading began, and operating costs and fuel use appear to have fallen on days when nonconvexities matter — [Jha and Wolak, AEJ: Policy, 2023](https://doi.org/10.1257/pol.20200234). Increased financial trading reduced generators' market power and raised consumer surplus — [Mercadal, AEJ: Micro, 2022](https://doi.org/10.1257/mic.20190276). MISO's IMM finds 57% of virtuals enhanced efficiency and calls the benefit understated because profits fall as prices converge — [MISO IMM 2025 SOM, Table 3, PDF p.63](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)
- **Not always.** In MISO, financial speculators had only a weak effect. Some bet opposite the pricing gap and took large losses, which the authors link to manipulation raising the value of related FTRs — [Birge et al., Energy Economics, 2018](https://doi.org/10.1016/j.eneco.2018.08.024). PJM's IMM says model differences let virtuals profit without converging prices, "false arbitrage," and that fast start pricing creates a difference traders can harvest — [§13, PDF p.79](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf); [§3, PDF p.75-76](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf). PJM's forfeiture rule targets this cross-product link. Forfeitures were $6.7M in 2025/26 — [§13, PDF p.7, p.78-79](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)
- **Scale.** 2025 virtuals as a share of load (load side, supply side): MISO 15.5%, 15.5%; SPP 11.6%, 16.7%; NYISO 6.1%, 7.7%; ISO-NE 4.5%, 8.0%; PJM 5.9%, 6.0% — [MISO IMM 2025 SOM, Table 2, PDF p.62](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)

#### 3. Is PJM's forward price durable scarcity?

- **Durable.** Real-time spikes above $1,000 rose from 6 days in 2024 to 32 through Sept. 29, 2026, and now occur in shoulder months — [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review). The IMM attributes more frequent energy market shortages in 2025 and 2026 largely to new data centers — [§3, PDF p.12](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf). The Oct. 13 event had 167 GW effective load, the 12th highest since 2016, because of outages — [Yes Energy](https://www.yesenergy.com/blog/planned-outage-pjm-oct-13-price-spike)
- **Partly transitory.** EIA expects PJM hub prices 7% lower in 2027 and attributes this year's rise partly to weather, Fern and July heat, assuming a return to normal winter — [STEO, Oct. 2026, PDF p.11](https://www.eia.gov/outlooks/steo/archives/oct26.pdf). Cal-30 trades below Cal-28 — [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review). Some queued data centers may never materialize — [Yes Energy](https://www.yesenergy.com/blog/making-the-right-decisions-in-uncertain-times-how-many-futures-are-enough)
- **Parallel in ISO-NE.** Forward markets price gas spike risk, so pipeline constraints raise cost even in mild winters. The average winter premium over Tetco M3 forwards rose from $31/MWh (2016-2021) to $70/MWh (2022-2026) — [ISO-NE EMM 2025, PDF p.35](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)
- **ERCOT's mirror image.** Forwards fell after the July record was met without stress and after the Aug. 3 letter. CBRE argues the sell-off looks justified only near term given 44 GW of large loads with conditional capacity. ERCOT's IMM reports 40% fewer spikes in 2025 and the lowest implied heat rate in five years, and links the fall to added solar and storage — [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review); [ERCOT IMM, PDF p.23](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)

#### 4. Who should carry default risk?

- PJM's current practice socializes default costs across all members. The IMM wants defaulted portfolios cancelled rather than liquidated, so losses stay within the ARR/FTR market, and argues for 100% confidence or direct assignment of risk — [§13, PDF p.77-78](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf). PJM argued for 97% on cost-benefit grounds, and FERC chose 99% — [same, PDF p.77](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)
- PJM's bilateral FTR transfers are a separate target. The IMM wants them reported, or eliminated so all FTR transactions occur in the PJM market — [§13, PDF p.9](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)

#### 5. Is less federal oversight good for energy liquidity?

- **For.** Former Acting Chairman Pham said energy volatility rose over 13 years partly because dealers left over Dodd-Frank costs, and that the pilot could save "potentially billions." DOE backed it — [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9161-25). Selig called Part 20 costly and duplicative — [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9269-26)
- **Against, or at least unproven.** Exchange open interest was at records before any of this took effect, so a liquidity shortage is not obvious in listed gas — [CME](https://www.prnewswire.com/news-releases/cme-group-sets-new-open-interest-record-in-henry-hub-natural-gas-futures-302868089.html). The pilot's "billions" is an advocacy figure with no published method in the release. Amaranth shows concentrated gas positions can carry market and liquidity risk beyond what standard measures suggest — [Chincarini, 2007](https://doi.org/10.3905/jai.2007.700227)

#### 6. Should energy trade 24/7?

- CME says 24/7 oil contracts already exist on other venues, including onshore prediction markets and offshore perpetuals, so a regulated alternative is safer. It then suspended its plan after hearing concerns — [CME, Oct. 2, 2026](https://www.prnewswire.com/news-releases/cme-group-suspends-plans-to-launch-247-10-barrel-crude-oil-contract-302897449.html). The CFTC asks whether weekend liquidity is sufficient and whether off-hours prices can distort benchmarks — [FR, June 25, 2026](https://www.govinfo.gov/content/pkg/FR-2026-06-25/html/2026-12784.htm). Selig rejects a one-size-fits-all approach — [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9318-26)

#### 7. Shortage pricing

- PJM's Reserve Certainty Senior Task Force is weighing higher reserve demand curve prices. The IMM says arbitrary increases would raise costs to all customers and that the May 26 event shows data center strain — [§3, PDF p.12](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf). PJM's position paper was not retrieved. For traders, any shift in the demand curve changes option value across the whole forward curve.

#### 8. A data dispute: how big is Nodal's share?

- Nodal reports about 55% of US power futures open interest on Sept. 30, 2026 — [Nodal](https://www.nodalexchange.com/nodal-exchange-achieves-growth-in-all-markets-in-september-2026/). Converting CFTC lots to MWh on Oct. 27, 2026 gives ICE about 1.50B MWh and Nodal 1.27B on the same method, or 1.43B on Nodal's own number. That is a 46 to 49% Nodal share [computed; lot sizes approximated from CFTC unit descriptions] — [CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json). CME power is absent from that list, which would lower it further if it matters. Nodal's basis may differ, so treat "55%" as self-reported.

### Inferences

- My read on FTRs: the IMM is right that load does not set a reserve price and that financial firms hold most of the right. The size of profit in 2025/26 owes a great deal to one extreme event, though, so multi-year averages are the fair test. Over the IMM's own 2011/12-2025/26 period, load's shortfall is $7.1B, or 65.7% offset. That is material even on a through-cycle basis.
- Academic evidence favours virtuals in aggregate and the monitors' evidence identifies specific rents. Both can be true. The policy answer is usually to fix the modelling difference, not ban the trade.
- ERCOT and PJM offer a natural experiment: one adds solar and storage quickly and sees implied heat rates fall, the other sees them rise. It suggests the data center premium is as much about supply response as demand.
- The 24/7 debate matters little for power today, since power settles on RTO prices, but it could matter for gas if Henry Hub prices form on weekends when physical trading is thin.

### Gaps

- FERC orders on PJM FTR and HSIM were read only through the IMM's description, because ferc.gov returned 403.
- Stakeholder positions (PJM, Financial Marketers Coalition, large FTR holders) were not retrieved. The "evidence the other way" comes from the IMM's own data and academic work.
- The CFTC letters 25-51 and 25-35 themselves were not read, only their press releases.

## What do newcomers commonly get wrong?

### Takeaway

The common mistake is treating a hedge as the absence of risk. Hedges swap outright risk for basis, shape, volume, counterparty and liquidity risk, and the blow-ups below each came from one of those.

### Cited Findings

#### Common errors

1. **"A Western Hub hedge covers my load."** On July 2, 2026 Western Hub peaked at $2,459/MWh while BGE and PEPCO passed $3,000. On Sept. 16 it hit $4,332 while BGE passed $5,000 — [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review). Across the four zones the IMM reports, the first-half 2026 peak spark spread ran from $12.68 in COMED to $57.29 in BGE — [§7, PDF p.4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)
2. **"An FTR is like an option."** Most are obligations and can pay negative. Even positive FTRs are prorated if revenue falls short, and a path-specific target allocation is not a guarantee of payment — [§13, PDF p.3, p.7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)
3. **"An FTR hedges congestion."** It hedges day-ahead congestion. PJM's FTR definition excludes balancing, the IMM recommends changing that, and it remains not adopted — [§13, PDF p.3, p.9](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf). A sibling note found balancing congestion of -$389.3M in the first half of 2026 [via sibling].
4. **"Auction paths are stable."** Data center load can change aggregate node weights after you buy, as MISO's $74M valuation change shows — [MISO IMM, PDF p.86](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)
5. **"Virtual profit means you were right on direction."** 42.1% of first-half 2026 PJM UTCs were profitable. Only 9.4% were profitable on both legs — [§3, PDF p.70](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf). Uplift took $49.1M against $77.2M of UTC profit — [§3, PDF p.75](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)
6. **"Forward price equals expected spot."** Forwards embed risk premia — [Longstaff and Wang](https://doi.org/10.1111/j.1540-6261.2004.00682.x). ISO-NE forwards reflect the expected value of spikes, so a mild winter does not make the hedge a mistake — [ISO-NE EMM 2025, PDF p.35](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)
7. **"Gas sets power."** It does in many hours. It does not explain PJM in 2026 (example B). Nor does it explain ERCOT, where hundreds of hours sit at or below $0 and hundreds more above gas cost — [ERCOT IMM, PDF p.26](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
8. **"Theoretical net revenue is what the plant earned."** The IMM's figures are theoretical, built on stated assumptions about a new unit — [§7, PDF p.5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf). Real plants have outages and fuel constraints.
9. **"A five-minute spike is what the contract settles on."** Nodal's PJM contract settles on hourly LMP averaged over peak hours, so a brief interval spike is diluted. CBRE's count of $1,000 days is five-minute. ICE next-day PJM peak topped out at $1,014.40 through Oct. 27, 2026 — [Nodal spec](https://www.nodalexchange.com/wp-content/uploads/nodal-exchange-contract-specifications-rulebook-appendix-a.pdf); [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review); [EIA/ICE](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx)
10. **"Mark-to-market gain equals cash."** The generator short forwards pays margin while the plant's gain is unrealized. Vistra's deposits swung by $2.7B between end-2022 and end-2024 [computed] — [XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001692819.json)
11. **"Position limits stop big positions."** Federal energy limits apply only in the spot month, there are none for electricity, and NG has a conditional exemption of 10,000 cash-settled contracts per exchange — [CFTC](https://www.cftc.gov/IndustryOversight/MarketSurveillance/SpeculativeLimits/index.htm)
12. **"FERC polices it all."** Not gas futures — [Hunter](https://static.case.law/f3d/711/html/0155-01.html). The CFTC retained anti-manipulation authority over RTO products but FERC handles the tariffs — [78 FR 19880](https://www.govinfo.gov/content/pkg/FR-2013-04-02/html/2013-07634.htm)
13. **"The RTO stands behind the trade."** It is the counterparty, but losses are socialized to members — [§13, PDF p.77-78](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)
14. **"COT managed money is the speculator signal."** On NYMEX NG, 526,738 of managed money's contracts were spreads, more than its long or short outright. ICE lots are a quarter of a NYMEX contract. Power lots differ by contract. Producer/merchant includes trading arms — [CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json)
15. **"Peak means high price."** ERCOT's price peak is 7 to 9 p.m. Solar, shape and evening ramps matter more than clock-defined on-peak — [ERCOT IMM, PDF p.27](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)

#### Notable blow-ups (history, not current status)

| Event | What happened | Loss | Mechanism and lesson | Source |
|---|---|---|---|---|
| California crisis, 2000-01 | CalPX cleared $376.99/MWh in Dec. 2000 against $29.71 a year earlier. PG&E filed Chapter 11 on Apr. 6, 2001 | PG&E about $9B unrecovered power costs; SCE $2.6B | Utilities were short wholesale with frozen retail rates, an unhedged structural short | [EIA](https://www.eia.gov/electricity/policies/legislation/california/subsequentevents.html) |
| Amaranth, Sept. 2006 | Losses on natural gas futures and options, then liquidation. The CFTC also alleged attempted manipulation on Feb. 24 and Apr. 26, 2006 expiries using more than 3,000 contracts into the 2:00 to 2:30 closing range | About $4.35B in three weeks, half of assets. $7.5M CFTC penalty in 2009 | Liquidity and concentration risk in positions too big to exit. Jurisdiction later split by Hunter | [Chincarini](https://doi.org/10.3905/jai.2007.700227); [CFTC 2007](https://www.cftc.gov/PressRoom/PressReleases/5359-07); [CFTC 2009](https://www.cftc.gov/PressRoom/PressReleases/5692-09) |
| GreenHat, 2018 | A firm with a large FTR position, accruing through May 2021, defaulted June 21, 2018 on a $1.2M invoice and $2.8M of collateral calls | PJM first estimated $250M to $300M. Accrued default total $179.3M by end-2020, including settlement costs | Thin collateral on multi-year positions. Losses socialized to members. Led to new FTR credit rules | [IMM 2018 §13, PDF p.4, p.40](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2018/2018-som-pjm-sec13.pdf); [IMM 2020 §13, PDF p.37](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2020/2020-som-pjm-sec13.pdf) |
| Winter Storm Uri, Feb. 2021 | ERCOT held $9,000/MWh through mid-morning Feb. 19, after firm load shed ended Feb. 17 | $59B value of electricity; short payments over $3B; retail exits; a large co-op sought bankruptcy; securitization law | Volume and shape risk on fixed-shape hedges, and retail exposure. Administrative prices can outlast the event | [ERCOT IMM 2021, PDF p.8, p.11, p.13, p.148](https://www.potomaceconomics.com/wp-content/uploads/2022/05/2021-State-of-the-Market-Report.pdf) |
| 2022 collateral squeeze | Not a default. Rising forwards forced very large margin postings | Vistra deposits $3.1B at end-2022 | Hedged generators can face a liquidity crisis while solvent | [XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001692819.json) |
| Winter Storm Fern, Jan. 2026 | Henry Hub $30.72, PJM next-day $1,014.40. In January PJM DECs lost $55.2M | No public failure found | Gas and power gapped together. Day-ahead overshot real-time in aggregate | [EIA](https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm); [§3, PDF p.75](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf) |

### Inferences

- GreenHat and Amaranth differ in size but share a shape: a concentrated bet in a market thinner than the position, which could not be exited at the marks.
- Uri, Fern and PJM's July and September events show that correlation goes to one in the tail. Load rises, generation falls, gas spikes and basis blows out at the same time. A desk's stress test must shock these together.
- Newcomers should ask of any hedge what happens in the 20 worst hours of the year. The answer usually differs from the annual average, and it is the reason hourly and daily products are appearing.

### Gaps

- FERC's Western Markets staff report, Enron strategy memos, and the 2002 merchant energy collapse could not be retrieved (ferc.gov blocked). Enron is therefore absent from the table, not unimportant.
- Brazos, Griddy and Just Energy amounts could not be confirmed. ERCOT's IMM notes only "one large electric cooperative." I recall Brazos's figure at about $1.8B, but it is unverified.
- Any 2024-2026 trading firm failure tied to Fern or PJM 2026 prices: none found, with a limited search. Treat this as unknown.
- The OptionSellers (2018) natural gas blow-up could not be sourced.
- A sibling note reports FERC penalties in MISO demand response in Oct. 2026 ($10.9M Voltus, nearly $22M Big River, $66.7M NIPSCO and Linde, about $27M Ketchup Caddy) from Utility Dive [via sibling]; the article returned 403 here. FERC's 2025 enforcement report was also blocked.

## Which leading indicators, data releases and calendar events do practitioners track?

### Takeaway

Daily, desks watch weather, outages, gas basis and implied heat rate. Weekly, storage and positioning. Monthly, auctions, RTO decks and exchange statistics. Episodic catalysts now matter as much as fundamentals: capacity results, data center policy and CFTC rulemakings can each reprice forward curves in days.

### Cited Findings

#### Scheduled releases and near-term calendar (as of Nov. 1, 2026)

| Item | Cadence | Why it moves books | Next or latest | Source |
|---|---|---|---|---|
| EIA Weekly Natural Gas Storage Report | Thursdays 10:30 a.m. ET | Weekly surprise for gas | Latest 3,724 Bcf; next Nov. 5 [via sibling] | [EIA](https://ir.eia.gov/ngs/ngs.html) |
| EIA STEO | Monthly | Official gas and hub price path | Next Nov. 10 [via sibling] | [EIA](https://www.eia.gov/outlooks/steo/archives/oct26.pdf) |
| CFTC COT | Weekly now; twice weekly by end-2026, 3:30 p.m. ET | Positioning, crowding | Latest Oct. 27 data | [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9316-26) |
| PJM ARR and FTR auctions | Monthly; ARR in March; Annual in April-May | Congestion expectations | 2027/2030 Long Term closes Mar. 1, 2027 | [§13, PDF p.8](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| PJM Members Committee market operations deck | Monthly | LMP, shortage intervals, FTR payout, virtual volumes | Oct. 28: 93 shortage intervals in September | [PJM](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf) |
| PJM IMM quarterly reports | Quarterly | FTR profit, virtual profit, net revenue | Latest fetched: Jan-June 2026 | [Monitoring Analytics](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf) |
| PJM 2029/30 Base Residual Auction | Auction | Capacity revenue, generator forward value | Window Dec. 9-15; results Dec. 22 [via sibling] | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) |
| ERCOT data center audits and pause | Event | ERCOT 2028 curve | Audit target Dec. 10 [via sibling]; pause expected to lapse by year-end | [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review) |
| RTC+B first anniversary | Dec. 5 | Full-year ancillary evidence | [via sibling] | [Yes Energy](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb) |
| NERC Winter Reliability Assessment | Annual | Winter risk premium | About mid-November [via sibling] | [NERC 2025-26](https://www.nerc.com/globalassets/our-work/assessments/nerc_wra_2025.pdf) |
| CFTC 24/7 roundtable | One-off | Trading hours, benchmarks | Dec. 15 | [CFTC](https://www.cftc.gov/PressRoom/PressReleases/9318-26) |
| Exchange monthly statistics | Monthly | Liquidity, new products | CME reported Oct. 2; Nodal Oct. 7 | [CME](https://www.prnewswire.com/news-releases/cme-group-reports-record-average-daily-volume-for-september-and-q3-driven-by-growth-across-asset-classes-302897134.html); [Nodal](https://www.nodalexchange.com/nodal-exchange-achieves-growth-in-all-markets-in-september-2026/) |
| Henry Hub expiry | Monthly | Closing-range conduct, look-alike settlement | Three business days before contract month | [ICE](https://www.ice.com/products/6590258/Henry-Hub-Natural-Gas-Futures) |
| CME wind futures; Nodal compute | Pending | New hedges and possible cross-commodity trades | Q4 2026 and undated | [CME](https://www.prnewswire.com/news-releases/cme-group-enters-wind-market-with-contracts-designed-for-renewable-energy-hedging-302860083.html); [Nodal](https://www.nodalexchange.com/nodal-exchange-and-compute-desk-to-launch-compute-futures-contracts/) |

#### Leading indicators desks build or buy

- **Implied heat rate and spark spread by hub, compared with history.** See example B. PJM's January to June spread and standard deviation are benchmarks — [§7, PDF p.4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)
- **Effective load: load minus wind and solar, plus generation outages.** It flagged Oct. 13 at 167 GW when gross load was only 108 GW. PJM's planned outage forecast fell from 54 GW to 46 GW over the run-up, a useful tell — [Yes Energy](https://www.yesenergy.com/blog/planned-outage-pjm-oct-13-price-spike)
- **Shoulder season outage totals.** Sept. 16 and Oct. 13 both happened with planned outages high — [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review); [Yes Energy](https://www.yesenergy.com/blog/planned-outage-pjm-oct-13-price-spike)
- **Transmission outage notices in load pockets.** The May 26 event produced the year's biggest UTC day — [§3, PDF p.12, p.50](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)
- **FTR payout and auction clearing.** September's 88% payout and the 98.2% jump in annual revenue both matter — [PJM deck](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf); [§13, PDF p.8](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)
- **Day-ahead versus real-time spread by month.** January 2026's INC gain and DEC loss show how direction can flip by event — [§3, PDF p.75](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)
- **Evening net-load ramp in ERCOT and CAISO.** ERCOT's evening ramp was 30% of price spikes in 2025 — [ERCOT IMM, PDF p.23](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- **Positioning.** On Oct. 27, 2026, managed money was net long PJM by about 79M MWh and ERCOT by about 63M MWh, and net short ISO-NE by about 11M, NYISO by about 7M and CAISO by about 5M, with producer/merchant accounts on the other side in PJM and ERCOT. In both PJM and ERCOT, funds held more length in off-peak and 7x8 contracts than in peak-labelled ones [computed, ICE and Nodal, lot sizes approximated] — [CFTC COT](https://publicreporting.cftc.gov/resource/kh3c-gbw2.json)
- **Gas storage and weather.** Winter gas moved sharply on late-October mild forecasts and a bigger-than-usual injection — [NGI, Oct. 30, 2026](https://naturalgasintel.com/news/winter-on-the-ropes-natural-gas-bulls-feel-the-punch/). CME cites a "Super El Niño," record LNG output and Middle East supply risk as drivers of 2026 open interest — [CME](https://www.prnewswire.com/news-releases/cme-group-sets-new-open-interest-record-in-henry-hub-natural-gas-futures-302868089.html)
- **Regional basis stress.** Waha after El Paso outages, Algonquin in cold snaps — [NGI](https://naturalgasintel.com/news/epng-outages-jolt-san-juan-gas-prices-keep-waha-basis-risk-elevated/); [Yes Energy](https://www.yesenergy.com/blog/natural-gas-price-trends-2026-outlook-and-key-drivers)
- **Corporate collateral.** Quarterly margin deposits and letters of credit show stress before headlines — [Vistra XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001692819.json); [Constellation XBRL](https://data.sec.gov/api/xbrl/companyfacts/CIK0001868275.json)
- **Asset prices.** $/kW in plant deals capitalize the forward spark spread. Deals listed by PJM's IMM ranged from about $730/kW to nearly $2,000/kW — [§7, Table 7-19](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)
- **Market monitor recommendation lists.** They foreshadow rule changes and new trades. Status changes from "Not adopted" are rare and tradable — [§13, PDF p.9-10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)

### Inferences

- The fund length in PJM and ERCOT off-peak contracts looks like a bet on around-the-clock data center load, which lifts overnight prices more than solar-capped daytime prices. That is my reading of the positioning, not a disclosed strategy, and PJM and ERCOT have opposite 2026 price trends, so ERCOT's length may be under pressure after the summer sell-off.
- Managed money's net short in gas on Oct. 27, the widest in the data I pulled, and a thin storage surplus (38 Bcf above the five-year average) set up a short-covering risk if early-winter weather turns. That is a risk statement, not a forecast.
- Practitioners should treat PJM's shoulder-season outage forecasts as a tradable release now. The Sept. 16 and Oct. 13 spikes show that the old seasonal pattern of quiet autumns no longer holds.
- The next few weeks hold a dense cluster: STEO on Nov. 10, NERC's assessment, the BRA on Dec. 9-15, ERCOT's audit target, and the CFTC roundtable.

### Gaps

- I could not retrieve FERC's open meeting calendar (ferc.gov blocked) or ERCOT and CAISO auction calendars.
- Bidweek timing, NOAA outlook releases and pipeline critical notices are standard inputs, but I did not source them here.
- LevelTen's PPA index was not available. A sibling note reports the same limit.
- CFTC's semiweekly plan was framed around agricultural users. Whether every energy market gets both reports was not confirmed.
