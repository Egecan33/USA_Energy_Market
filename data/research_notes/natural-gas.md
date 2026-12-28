# Natural Gas Markets in the US Energy Market

*Current as of 2026-11-01. Figures that can go stale are dated. Tags: "[lede only]" = paywalled article, only the public headline and first sentence were read. "[computed]" = my arithmetic on the cited figures. "[via sibling notes]" = taken from another file in this folder, source not re-opened.*

*Research limits that shape these notes: the session's WebSearch budget ran out after one query, so nearly everything here comes from direct fetches of primary documents and publisher index pages. ferc.gov, cmegroup.com, sec.gov/Archives and rbnenergy.com refused access (403). FERC actions were read through the Federal Register and govinfo; CME contract terms through CFTC and ICE documents. EIA and NGI began returning 403 late in the run, so a few EIA pages were only partly read. No 2026 Waha price series could be obtained. Each Gaps section says what this cost.*

## How does this actually work, step by step, including a worked numeric example where one helps?

### Takeaway
Shippers nominate daily volumes for a 24-hour Gas Day that starts at 9:00 a.m. Central, on pipelines whose fixed costs are paid through reservation charges whether or not gas flows. Henry Hub and the futures curve set the national price level; basis (local price minus Henry Hub) is the market's price for pipeline scarcity, which is how Waha averaged $0.64/MMBtu in 2025 while Northeast hubs passed $100/MMBtu on Jan. 27, 2026.

### Cited Findings

#### The physical balance (EIA forecast for 2026, Bcf/d, issued Oct. 6, 2026)
- Supply side: dry production 112.2; net imports -19.5 (LNG exports 17.6, pipeline exports 10.0, pipeline imports 8.1, LNG imports 0.1); net storage withdrawal 0.2; supplemental gas 0.3; total supply 93.1 — [EIA STEO Table 5a, Oct. 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- Demand side: electric power 37.0, industrial 23.8, residential 12.5, commercial 9.5, lease and plant fuel 5.8, pipeline and distribution 3.6, vehicles 0.2, total 92.4. EIA carries a balancing item of -0.8 — [EIA STEO Table 5a](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- Seasonality: total consumption 107.6 in Q1, 79.0 in Q2, 87.6 in Q3 and 95.4 in Q4 2026; power burn peaks at 47.4 in Q3 — [EIA STEO Table 5a](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- EIA publishes three production measures. Gross withdrawals hit a record 137 Bcf/d in July 2026; marketed and dry production also set records that month — [EIA, Oct. 2, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68225). For Q3 2026 EIA estimates marketed 125.1 and dry 113.6 — [EIA STEO Table 5a](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- Supply is a treadmill. Output from wells online by end-2023 fell from 115.4 to 88.4 Bcf/d between Dec. 2023 and Dec. 2024, a 27.0 Bcf/d decline; new wells supplied 28.0 Bcf/d — [EIA, Nov. 5, 2025](https://www.eia.gov/todayinenergy/detail.php?id=66564)

#### Transportation rules (FERC Part 284)
- Interstate pipelines cross state or national borders and sit under FERC. Intrastate pipelines stay within a state and are regulated by state agencies — [EIA, Mar. 20, 2024](https://www.eia.gov/todayinenergy/detail.php?id=61623). In 2025, 65% of capacity built was intrastate, outside FERC jurisdiction — [EIA, Feb. 25, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67225)
- Firm service carries a reservation charge. If one is charged it "must recover all fixed costs attributable to the firm transportation service" unless FERC permits otherwise; it may not recover variable costs. A pipeline need not provide service for which capacity is not available or that would require new facilities — [18 CFR 284.7(e)-(f)](https://www.law.cornell.edu/cfr/text/18/284.7)
- Firm shippers may release capacity, whole or part, permanently or short-term. Replacement rates are capped at the maximum rate, except there is no rate limit on releases of one year or less that take effect within a year of notice. Asset-manager releases, releases over one year at max rate, and releases of 31 days or less are exempt from bidding — [18 CFR 284.8](https://www.law.cornell.edu/cfr/text/18/284.8)
- Interstate pipelines must follow NAESB business standards, now WGQ Version 4.0, and must offer operational balancing agreements at interconnects, imbalance netting and trading, and parking and lending or similar imbalance services where they have imbalance penalties — [18 CFR 284.12](https://www.law.cornell.edu/cfr/text/18/284.12)
- Transparency is a rule, not a courtesy: pipelines must post available capacity at receipt points, on the mainline, at delivery points and in storage, plus design and scheduled quantities, and file a quarterly index of firm customers — [18 CFR 284.13](https://www.law.cornell.edu/cfr/text/18/284.13)

#### Gas day and nomination cycles
- The Gas Day runs 9:00 a.m. to 9:00 a.m. Central Clock Time. Nominations are for a daily quantity; the hourly flow rate depends on each pipeline's tariff and its ability to allow non-ratable flows — [FERC Order 809, 80 FR, Apr. 24, 2015](https://www.govinfo.gov/content/pkg/FR-2015-04-24/pdf/2015-09275.pdf)
- Order 809 moved the Timely deadline from 11:30 a.m. to 1:00 p.m. CCT, added a third intraday cycle, and declined to move the Gas Day start — [FERC Order 809](https://www.govinfo.gov/content/pkg/FR-2015-04-24/pdf/2015-09275.pdf)

| Cycle (all CCT) | Nomination deadline | Schedule issued | Flow starts | Bumps interruptible? |
|---|---|---|---|---|
| Timely | 1:00 p.m. | 5:00 p.m. | 9:00 a.m. next day | n/a |
| Evening | 6:00 p.m. | 9:00 p.m. | 9:00 a.m. next day | n/a |
| Intraday 1 | 10:00 a.m. | 1:00 p.m. | 2:00 p.m. | Yes |
| Intraday 2 | 2:30 p.m. | 5:30 p.m. | 6:00 p.m. | Yes |
| Intraday 3 | 7:00 p.m. | 10:00 p.m. | 10:00 p.m. | No |

Source for table: [FERC Order 809, Tables 7 and 8](https://www.govinfo.gov/content/pkg/FR-2015-04-24/pdf/2015-09275.pdf)

- Eastern-time operators describe the same day differently: NYISO's gas day starts at 10 a.m. on each calendar day — [NYISO 2025 SOM, p. 219](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf). ISO-NE's runs from hour ending 11 on D+1 through hour ending 10 on D+2, with next-day trades struck on D — [ISO-NE IMM 2025 AMR](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf)

#### Contracts and price formation
- NYMEX Henry Hub futures are sized at 10,000 MMBtu — [CFTC COT, Oct. 27, 2026](https://www.cftc.gov/dea/futures/nat_gas_lf.htm). Trading began in 1990, contracts expire about 3-5 business days before the delivery month, and under 2% are physically delivered — [EIA, July 29, 2024](https://www.eia.gov/todayinenergy/detail.php?id=62605)
- ICE Henry LD1 is a cash-settled look-alike: 2,500 MMBtu, $0.001 tick, up to 156 consecutive months, last trade three business days before the first calendar day of the contract period, final settlement equal to the NYMEX settlement on its last trading day — [ICE product spec](https://www.ice.com/products/6590258/Henry-Hub-Natural-Gas-Futures)
- Open interest on Oct. 27, 2026: NYMEX natural gas 1,681,043 contracts; ICE LD1 7,877,583 contracts — [CFTC COT](https://www.cftc.gov/dea/futures/nat_gas_lf.htm). That is 16.8 billion MMBtu against 19.7 billion MMBtu, so the cash-settled ICE contract is larger than the physically deliverable one [computed]
- Largest ICE basis contracts by open interest (Oct. 27, 2026, 2,500 MMBtu lots): AECO 926,082; Houston Ship Channel 896,663; Waha 741,417; Dominion South Point (Eastern Gas South) 736,824; NGPL TexOk 641,124; Tetco M2 573,365; CIG Rockies 462,723; NWP Rockies 428,055; Chicago 380,136; Transco Zone 6 261,979; TCO 228,399; Tetco M3 169,905 — [CFTC COT](https://www.cftc.gov/dea/futures/nat_gas_lf.htm)
- Spot and futures can split hard. On Jan. 21, 2026, Henry Hub spot was $4.98, the February contract $4.875, and the 12-month strip $3.97, with EIA noting the longer-dated curve barely moved — [EIA NGWU, Jan. 22, 2026](https://www.eia.gov/naturalgas/weekly/)
- Volatility is high by commodity standards: historical front-month volatility averaged 81% in Q4 2024 and 69% by mid-2025, with 30-day volatility at 102% on Feb. 3, 2025 — [EIA, July 24, 2025](https://www.eia.gov/todayinenergy/detail.php?id=65784)

#### Storage
- The weekly report (Form EIA-912) estimates working gas by region. Oct. 23, 2026 total: 3,724 Bcf, up 80 Bcf on the week, 147 Bcf below last year and 38 Bcf above the 2021-25 average. Standard error on the total weekly change: 1.1 Bcf — [EIA WNGSR, Oct. 29, 2026](https://ir.eia.gov/ngs/ngs.html)
- Design capacity in the Lower 48 was 4,683 Bcf as of Nov. 2025, up 26 Bcf. Demonstrated peak rose 6 Bcf in 2025 and is usually lower than design because it reflects actual use — [EIA, June 3, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67745)
- The report splits South Central into salt and nonsalt. On Oct. 23, 2026 salt stocks were 274 Bcf, 11.6% below the five-year average and 18.0% below last year; nonsalt was 894 Bcf, 0.9% above average — [EIA WNGSR](https://ir.eia.gov/ngs/ngs.html)

#### LNG export authorization and pricing
- Two federal gates. DOE must authorize the export of the commodity under NGA section 3 — [DOE HGEO](https://www.energy.gov/hgeo/how-obtain-authorization-import-andor-export-natural-gas-and-lng). FERC has "exclusive authority to approve or deny an application for the siting, construction, expansion, or operation of an LNG terminal" — [15 USC 717b(e)](https://www.law.cornell.edu/uscode/text/15/717b). Offshore projects go through MARAD instead — [EIA Liquefaction File, Q3 2026](https://www.eia.gov/naturalgas/importsexports/liquefactioncapacity/U.S.liquefactioncapacity_2026_Q3.xlsx)
- The statute presumes approval: the order "shall" issue unless it "will not be consistent with the public interest" — [15 USC 717b(a)](https://www.law.cornell.edu/uscode/text/15/717b). The D.C. Circuit said on Aug. 25, 2026 that FERC starts from a presumption it must approve — [E&E News](https://www.eenews.net/articles/dc-circuit-upholds-ferc-approval-of-louisiana-lng-terminal/)
- Mexican terminals fed by US gas also need DOE approval: Energia Costa Azul holds 0.44 Bcf/d non-FTA — [EIA, July 24, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67884)
- LNG plants quote nominal and peak capacity. Golden Pass is 2.0 nominal, 2.4 peak; plants often run above nominal but below peak — [EIA, Apr. 23, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67564)
- SPAs set volumes, length, price and liquefaction fees and are essential to FID, along with DOE and FERC approvals. In 2025 over 90% of volumes were FOB, about 95% ran 20 years, and 56% were confirmed Henry Hub indexed (67% in 2024) — [EIA, Mar. 3, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67264). A current example: QatarEnergy buys from Cheniere FOB at Henry Hub plus a fixed fee — [Cheniere, Oct. 2026](https://lngir.cheniere.com/news-events/press-releases/detail/348/cheniere-signs-long-term-sale-and-purchase-agreements-to)
- US LNG export prices averaged $7.63/MMBtu FOB in Aug. 2026, including commodity and liquefaction fees: Plaquemines $10.64, Corpus Christi $8.05, Cameron $7.70, Cove Point $6.87, Freeport $6.50, Sabine Pass $6.44, Elba $6.35, Golden Pass $5.30, Calcasieu Pass $4.84 — [DOE Imports and Exports Monthly, Aug. 2026](https://www.energy.gov/sites/default/files/2026-10/Natural%20Gas%20Imports%20and%20Exports%20Monthly%20August%202026.pdf)

#### Gas-power coordination
- Pipeline companies delivered 75% (27.1 Bcf/d) of power-sector gas in 2023; LDCs delivered 94% of residential and commercial gas — [EIA, Feb. 26, 2025](https://www.eia.gov/todayinenergy/detail.php?id=64624)
- "A significant percentage of natural-gas-fired power plants continue to rely on interruptible, or non-firm, supply and transportation arrangements" — [NERC 2025 LTRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf). Generators without firm delivery "are frequently unable to access fully subscribed pipelines" in peak cold — [NERC 2025-26 WRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_wra_2025.pdf)
- Timing mismatches persist, especially over winter holiday weekends when gas purchase close dates precede the weekend — [NERC 2025-26 WRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_wra_2025.pdf)
- In New England, interstate pipelines run full in winter on firm utility contracts — [NERC 2025 LTRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)

#### Worked examples
Inputs marked "hypothetical" are round numbers for teaching. The rules and the anchor prices are sourced above or below.

**A. Hedging price and basis.** A generator on Tetco M3 fixes December gas. December NYMEX traded near $2.85-$3.00 in late October — [NGI, Oct. 30, 2026, lede only](https://naturalgasintel.com/news/winter-on-the-ropes-natural-gas-bulls-feel-the-punch/). Take $2.90, and a hypothetical M3 basis of -$0.50, which locks $2.40.
- One NYMEX contract = 10,000 MMBtu = four ICE LD1 lots. One cent = $100 per NYMEX contract.
- Suppose final NYMEX settles $3.40 and the M3 index prints $3.10 (basis -$0.30).
- Physical cost $3.10; futures gain $0.50; basis gain $0.20. Net $2.40. The hedge worked because both legs were covered. Hedging NYMEX alone would have left $2.60 and an open basis bet.

**B. Why firm transport is a sunk cost.** Hypothetical: 100,000 Dth/d of FT at a $0.50/Dth/day reservation rate.
- Annual fixed bill: 100,000 × $0.50 × 365 = $18.25 million, owed whether or not gas flows.
- On a cold day the shipper compares the delivered-minus-receipt spread with only variable costs (commodity charge and fuel).
- If it does not need the capacity, it can release it, and short-term releases of a year or less are uncapped — [18 CFR 284.8](https://www.law.cornell.edu/cfr/text/18/284.8). That is how scarcity value reaches the capacity holder rather than the pipeline.

**C. A scheduling miss.** A gas plant is called at 3:00 p.m. CCT on Tuesday for the evening peak. Intraday 2 closed at 2:30 p.m.
- Its options are Intraday 3 (7:00 p.m. deadline, flow at 10:00 p.m., no bumping) or Evening for Wednesday's gas day (flow at 9:00 a.m. Wednesday).
- On a full pipeline, a non-firm shipper has no standard-cycle way to get gas for that evening's peak. Individual pipelines may offer extra scheduling opportunities, so the tariff matters — [FERC Order 809](https://www.govinfo.gov/content/pkg/FR-2015-04-24/pdf/2015-09275.pdf)

**D. Storage spread.** EIA forecasts Henry Hub at $2.60 in April-May 2027 and $3.90 in December 2027, a $1.30 seasonal spread — [EIA STEO, Oct. 2026](https://www.eia.gov/outlooks/steo/report/natgas.php). Those are forecasts, not forwards. With hypothetical all-in variable and carrying costs of $0.30/MMBtu, the intrinsic margin is $1.00/MMBtu, or about $1 million per Bcf at roughly 1.04 MMBtu/Mcf, before capacity rent.

**E. Spark spread.** At the 2025 average combined-cycle heat rate of 7,535 Btu/kWh — [EIA Table 8.2, via sibling notes](https://www.eia.gov/electricity/annual/html/epa_08_02.html):
- $3.00 gas = $22.6/MWh fuel cost. Each $1/MMBtu = about $7.5/MWh [computed].
- $100 gas = $753.5/MWh [computed], against a PJM day-ahead average of $362/MWh over Fern. Gas exceeded oil prices for most of that event — [PJM IMM, Apr. 8, 2026](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf) — and many generators switched to oil to save on fuel — [Niskanen/Grid Strategies](https://www.niskanencenter.org/wp-content/uploads/2026/03/Niskanen-Grid-Strategies-Fern-Report.pdf)

**F. Why negative Waha does not stop oil drilling.** Permian GOR averaged nearly 4,200 cf/b in 2025 — [EIA, June 18, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67785). That is about 4.4 MMBtu per barrel at about 1.04 MMBtu/Mcf [computed].
- At the 2025 Waha average of +$0.64: +$2.8/b [computed].
- At a hypothetical -$2.00: -$8.7/b [computed].
- WTI averaged $84/b through July 2026, against Dallas Fed respondent breakevens of $69/b (Midland) and $63/b (Delaware) — [EIA, Aug. 12, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67944). A few dollars per barrel of gas drag does not turn off a well earning $15-$21/b above breakeven.

**G. LNG stack, October 2026 (read 2026-12-28).** Henry Hub averaged $2.99 — [EIA](https://www.eia.gov/dnav/ng/hist_xls/RNGWHHDm.xls). 115% × Henry Hub + an illustrative $2.50 fee gives $5.94/MMBtu FOB [computed]. Cheniere Partners says its variable fee is generally 115% of Henry Hub and its fixed fee is owed even if a cargo is cancelled — [2025 Form 10-K, PDF pp. 45 and 77](https://cqpir.cheniere.com/_assets/_3ad5ef491dbe28b1be7de1623f6db899/chenierepartners/db/899/7870/annual_report/CQP+2025+Form+10K+%28AR+-+no+hyperlinks%29.pdf). DOE's average FOB price was $9.30, from $5.00 at Golden Pass to $16.84 at Plaquemines. DOE marks 64% of Plaquemines volume as spot, and 14% of the total — [DOE, Oct. 2026](https://www.energy.gov/sites/default/files/2026-12/Natural%20Gas%20Imports%20and%20Exports%20Monthly%20October%202026.pdf). For history, August 2026: Henry Hub $2.78, $5.70 on the same formula, DOE average $7.63, from $4.84 at Calcasieu Pass to $10.64 at Plaquemines — [DOE, Aug. 2026](https://www.energy.gov/sites/default/files/2026-10/Natural%20Gas%20Imports%20and%20Exports%20Monthly%20August%202026.pdf). TTF averaged $14.74 in 1H26 — [EIA, Sept. 1, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68064). Rule of thumb from EIA's own figures: 40 mtpa = 5.2 Bcf/d, so 1 mtpa is about 0.13 Bcf/d — [EIA, Mar. 3, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67264)

### Inferences
- The reservation structure splits gas economics in two: pipelines are paid for capacity, while capacity holders earn the volatile location spread. Almost every regional price story reduces to who holds firm rights on the constrained path.
- Intraday 3 being no-bump, combined with non-firm procurement, is a built-in late-day reliability gap for gas generators. It matters most when electric load or renewables move after 2:30 p.m. CCT.
- ICE LD1 open interest above NYMEX means a large cash-settled book prices off the final NYMEX settlement of a contract in which under 2% of positions go to delivery. Expiry-day liquidity matters more than the headline contract size suggests.
- The largest basis contracts (AECO, HSC, Waha, Eastern Gas South) map to the places where supply outruns takeaway or where LNG demand concentrates, so basis open interest is a rough heat map of hedging need.
- Plaquemines' $10.64 FOB against Calcasieu Pass's $4.84 in the same month probably reflects contract mix and commissioning-stage market sales, since EIA still lists Plaquemines as Commissioning. DOE does not state the cause.
- South Central salt is the number to watch because salt caverns can cycle quickly. That point is background knowledge and is not sourced in this run.

### Gaps
- CME's contract page and Rule Chapter 220 returned 403. Contract size comes from CFTC, timing from ICE's look-alike and EIA. Delivery at Sabine's Henry Hub in Erath, Louisiana, is from memory and not confirmed in this run. So are NYMEX option details.
- Bidweek timing, IFERC and Gas Daily index construction, and FERC Form 552 mechanics are from memory only, so they are left out of the findings. NGI's educational pages were not reachable.
- Order 636, 637 and 712 history could not be re-sourced because ferc.gov returned 403. The Part 284 text was read in its current form only.
- No actual pipeline tariff rates, storage fees, gathering fees or SPA fee levels were sourced. Examples B, D and G use hypothetical inputs.

## Who are the players, what are their incentives, and who pays whom?

### Takeaway
Upstream earns the commodity, midstream earns reservation fees, firm capacity holders earn the basis, and LNG developers earn fixed liquefaction fees backed by 20-year contracts. Consumers pay for all of it, but Henry Hub was only about a quarter of the average 2025 residential price.

### Cited Findings

#### Producers
- Three regions were 67% of 2025 marketed production: Appalachia 36.6 Bcf/d (31%), Permian 27.7 (23%), Haynesville 14.9 — [EIA, Mar. 13, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67345)
- Incentives differ by basin. Haynesville drilling follows Henry Hub. Permian gas follows oil, with WTI and GOR doing the work. Haynesville is 10,500-13,500 feet deep but close to LNG and Gulf Coast industry — [EIA, Aug. 12, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67944)
- Rig response (EIA): Haynesville rigs doubled from 31 in Q1 2025 to 62 in Q3 2026; new wells rose from 90 to 168 a quarter. Permian rigs fell from 302 to 264 while gas output rose from 26.3 to 30.2 Bcf/d. Appalachia held at 35-39 — [EIA STEO Tables 5a and 10a](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- Consolidation: Range Resources' merger with EQT is expected to close early next year and create the largest US gas company — [NGI, Oct. 28, 2026, lede only](https://naturalgasintel.com/news/ranges-record-ngl-output-bolsters-eqts-global-natural-gas-ambitions/). Expand Energy is described as the current largest producer and is cutting activity into year-end as production outpaces demand — [NGI, Oct. 29, 2026, lede only](https://naturalgasintel.com/news/expand-energy-cuts-rigs-as-natural-gas-supply-for-now-outpaces-demand-growth/)
- Producers also withhold supply: DT Midstream expects Appalachian producers to hold back gas through Q4 2026 — [NGI, Oct. 30, 2026, lede only](https://naturalgasintel.com/news/curtailments-dent-dtm-volumes-as-natural-gas-demand-wave-builds/)
- Vertical integration: EQT's Equitrans purchase tied production to MVP, whose full 2.0 Bcf/d was contracted for at least 20 years — [EIA, June 14, 2024](https://www.eia.gov/todayinenergy/detail.php?id=62323)

#### Midstream
- Current builders in EIA's tracker include Williams/Transco (Southeast Supply Enhancement), Kinder Morgan (Mississippi Crossing, South System Expansion 4, Trident, Gulf Coast Express expansion), Energy Transfer (Hugh Brinson, Desert Southwest), WhiteWater (Blackcomb, Eiger, Traverse, Pelican, Blackfin), Boardwalk (Texas Gateway, Kosciusko Junction), DT Midstream, TC Energy and MVP — [EIA Pipeline Tracker, Aug. 2026](https://www.eia.gov/naturalgas/pipelines/EIA-NaturalGasPipelineProjectsAug2026.xlsx)
- New demand is often contracted up front through open seasons: Kinder Morgan awarded 1.12 million Dth/d to 20 bidders for its 2.6 Bcf/d Southeast Connector, sanctioned the prior week — [NGI, Oct. 28, 2026, lede only](https://naturalgasintel.com/news/natural-gas-shippers-pile-into-southeast-connector-leaving-room-for-35-bcfd-build/)
- Some pipelines now serve a single load: Energy Transfer has 0.9 Bcf/d of Oracle data center laterals in the tracker, and EQT's proposed Clarington Connector (0.4 Bcf/d) targets Ohio data center and power demand — [EIA Pipeline Tracker](https://www.eia.gov/naturalgas/pipelines/EIA-NaturalGasPipelineProjectsAug2026.xlsx)

#### LNG developers and offtakers
- 2025 SPAs totaled 40 mtpa (5.2 Bcf/d), the most since 7.0 Bcf/d in 2022, led by Port Arthur Phase 2 (1.4), Rio Grande Phase 2 (1.2), CP2 (1.1) and Commonwealth (0.7). Offtakers are utilities, national oil companies and portfolio players, split mainly between Europe and Asia — [EIA, Mar. 3, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67264)
- Cheniere's Q3 2026: revenue $6.17 billion, Adjusted EBITDA $1.90 billion, 188 cargoes, 684 TBtu exported. Full-year EBITDA guidance rose from $7.90-$8.40 billion to $8.75-$9.25 billion — [Cheniere, Oct. 29, 2026](https://lngir.cheniere.com/news-events/press-releases/detail/349/cheniere-reports-third-quarter-2026-results-raises-full)
- The former top seller is now a buyer: QatarEnergy agreed 4 mtpa from Cheniere through 2054 — [Cheniere, Oct. 2026](https://lngir.cheniere.com/news-events/press-releases/detail/348/cheniere-signs-long-term-sale-and-purchase-agreements-to) — and has signed 7 Mt/y of American LNG in a week, with its CEO expecting more, as a hedge against future Hormuz disruption — [NGI, Oct. 30, 2026, lede only](https://naturalgasintel.com/news/st-lng-project-offshore-texas-clears-key-regulatory-hurdle/)
- SPA flexibility means buyers can deliver anywhere that complies with DOE authorization and US law — [EIA, Mar. 3, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67264). Actual flows show it: Asia and Europe were nearly tied in July 2026 at 201.5 and 200.5 Bcf — [DOE](https://www.energy.gov/hgeo/articles/us-natural-gas-supplying-energy-world-july-2026-summary) — then Europe took 269.3 Bcf and Asia 158.7 Bcf in August — [DOE](https://www.energy.gov/sites/default/files/2026-10/Natural%20Gas%20Imports%20and%20Exports%20Monthly%20August%202026.pdf)

#### Utilities, generators, consumers
- Retail vs wholesale, 2025 ($/Mcf): Henry Hub 3.66; US industrial 5.23; commercial 10.96; residential 15.30. Regional residential ranged from 11.48 in the Mountain states to 22.25 in New England — [EIA STEO Table 5b](https://www.eia.gov/outlooks/steo/archives/oct26.pdf). Henry Hub was about 24% of the residential average [computed]
- Residential unit prices are highest when volumes are lowest: $25.45/Mcf in Q3 2025 against $13.11 in Q1 — [EIA STEO Table 5b](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- Gas price risk flows into power bills. PJM wholesale prices are set to rise 41% in 2026 — [EIA STEO, Oct. 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf). Fern uplift in PJM alone was $805 million over 10 days — [PJM IMM](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf)
- Winter 2026-27 forecast: homes heating with gas spend 9% less than last winter on average, against a 21% rise for heating oil homes — [EIA, Oct. 7, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68264)

#### Financial participants (NYMEX, Oct. 27, 2026, contracts)
- Managed money: long 198,900, short 405,217, spreading 526,012. Swap dealers: long 261,708, short 21,754, spreading 118,426. Producer/merchant: long 240,118, short 243,634 — [CFTC COT](https://www.cftc.gov/dea/futures/nat_gas_lf.htm)
- Managed money net short is 206,317 contracts, about 2.1 billion MMBtu, widened by 48,908 in the week as shorts rose 45,238 [computed from CFTC]

#### Regulators and standard setters
- FERC sits with Chairman Laura Swett and Commissioners Rosner, See, Chang and LaCerte, per a February 2026 order caption — [Federal Register](https://www.federalregister.gov/d/2026-03659)
- DOE's export office is now the Hydrocarbons and Geothermal Energy Office (HGEO), formerly FECM — [Federal Register, Apr. 2026](https://www.federalregister.gov/d/2026-07249)
- Texas intrastate projects run through Railroad Commission T-4 permits and Louisiana projects through LA DNR, per tracker entries — [EIA Pipeline Tracker](https://www.eia.gov/naturalgas/pipelines/EIA-NaturalGasPipelineProjectsAug2026.xlsx)

### Inferences
- The money chain runs: consumer pays LDC or power market; LDC or generator pays marketer and pipeline; pipeline earns a reservation fee; producer gets hub price less basis and gathering. In LNG, an offshore buyer pays Henry Hub plus a fixed fee, so the buyer rather than the terminal carries most commodity risk.
- A fixed-fee SPA makes Henry Hub a pass-through for the developer. Terminal economics are then driven by contracted fees plus whatever uncontracted volumes earn, which is why Cheniere's guidance rose in a year with Henry Hub near $3.
- With Haynesville rigs doubled and Permian gas rising on falling rig counts, the swing producer is now Haynesville and the unresponsive one is Permian. Curtailment behaviour in Appalachia adds a soft floor near pipeline-constrained hubs.
- Managed money was heavily short into winter at the same time as low salt stocks. That setup does not predict direction, but it raises the odds of a sharp squeeze if forecasts turn cold.

### Gaps
- SEC filings were not reachable (403), so EQT, Kinder Morgan, Williams, Energy Transfer and Venture Global Q3 figures are missing. EDGAR's index shows EQT and Range each filed 8-Ks on Oct. 26, 2026 with Item 1.01, but the filings were not read. Merger terms are unconfirmed.
- No sourced share of gas plant capacity holding firm transport. NERC says only "a significant percentage" rely on non-firm.
- State LDC cost-recovery mechanics (purchased gas adjustments, hedging rules) were not researched.
- SPA take-or-pay terms were not read in a primary document. The inference about commodity risk rests on the Henry Hub plus fixed fee structure.

## What changed between 2024 and November 2026? Report the latest figures, rulings, auction results, prices and policy status with exact dates.

### Takeaway
The market went from an inflation-adjusted record-low 2024 ($2.19) to a tighter, LNG-led system with a record 360 Bcf storage draw in January 2026, then to a war-driven global split in which TTF and JKM rose while Henry Hub fell. As of late October 2026, spot is under $3, storage is 1.0% above average, production is at records, and US policy has shifted firmly toward faster gas and LNG approvals. Gas has no capacity-style auction; the nearest things are pipeline open seasons and DOE and FERC approvals.

### Cited Findings

#### Current status (latest available, as of Nov. 1, 2026)

| Metric | Latest | Date | Source |
|---|---|---|---|
| Henry Hub spot | $2.76/MMBtu ($2.52 on Oct. 26) | Oct. 27, 2026 | [EIA daily](https://www.eia.gov/dnav/ng/hist_xls/RNGWHHDd.xls) |
| Henry Hub monthly | $2.95 Sept; $2.78 Aug; $7.72 Jan | 2026 | [EIA monthly](https://www.eia.gov/dnav/ng/hist_xls/RNGWHHDm.xls) |
| December NYMEX | Slid below $2.85, recovered | Oct. 30, 2026 | [NGI, lede only](https://naturalgasintel.com/news/winter-on-the-ropes-natural-gas-bulls-feel-the-punch/) |
| Working gas | 3,724 Bcf; +38 vs 5-yr; -147 y/y | Oct. 23, 2026 | [EIA WNGSR](https://ir.eia.gov/ngs/ngs.html) |
| South Central salt | 274 Bcf; -11.6% vs 5-yr | Oct. 23, 2026 | [EIA WNGSR](https://ir.eia.gov/ngs/ngs.html) |
| EIA Henry Hub forecast | $3.48 (2026), $3.16 (2027) | Oct. 6, 2026 | [EIA STEO](https://www.eia.gov/outlooks/steo/report/natgas.php) |
| Dry production | 112.20 (2026), 116.13 (2027) Bcf/d | Oct. 6, 2026 | [EIA STEO](https://www.eia.gov/outlooks/steo/report/natgas.php) |
| Gross withdrawals | Record 137 Bcf/d | July 2026 | [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68225) |
| LNG exports | 514.6 Bcf (16.6 Bcf/d [computed]) | Aug. 2026 | [DOE](https://www.energy.gov/sites/default/files/2026-10/Natural%20Gas%20Imports%20and%20Exports%20Monthly%20August%202026.pdf) |
| Pipeline exports to Mexico | 239.0 Bcf (7.7 Bcf/d [computed]) | Aug. 2026 | [DOE](https://www.energy.gov/sites/default/files/2026-10/Natural%20Gas%20Imports%20and%20Exports%20Monthly%20August%202026.pdf) |
| Net imports from Canada | 151.8 Bcf, -7.0% y/y | Aug. 2026 | [DOE](https://www.energy.gov/sites/default/files/2026-10/Natural%20Gas%20Imports%20and%20Exports%20Monthly%20August%202026.pdf) |
| Managed money, NYMEX | Net short 206,317 contracts [computed] | Oct. 27, 2026 | [CFTC](https://www.cftc.gov/dea/futures/nat_gas_lf.htm) |
| LNG under construction | About 15.0 Bcf/d nominal, 17.7 peak [computed] | File dated Oct. 1, 2026 | [EIA](https://www.eia.gov/naturalgas/importsexports/liquefactioncapacity/U.S.liquefactioncapacity_2026_Q3.xlsx) |
| Pipelines under construction | 31 rows, about 41.1 Bcf/d raw sum [computed]; some rows overlap, e.g. MVP Southgate appears twice | Aug. 2026 file | [EIA](https://www.eia.gov/naturalgas/pipelines/EIA-NaturalGasPipelineProjectsAug2026.xlsx) |

#### Basin snapshot (marketed production, Bcf/d, EIA Oct. 2026)

| Basin | 2025 | 2026 | 2027 | Main driver | Main constraint or sign | 
|---|---|---|---|---|---|
| Appalachia | 36.6 | 37.1 | 37.6 | Henry Hub and takeaway | Pipe-limited; regional hub average $0.77 under Henry Hub in Apr.-July 2026 |
| Permian | 27.6 | 29.5 | 32.0 | Oil price and rising GOR | Waha takeaway; rigs down, gas up |
| Haynesville | 15.0 | 16.8 | 17.8 | Henry Hub, LNG proximity | Deep, costly wells; rigs doubled since Q1 2025 |

Sources: [EIA STEO Tables 5a and 10a](https://www.eia.gov/outlooks/steo/archives/oct26.pdf); [EIA, Mar. 13, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67345); [EIA, Sept. 9, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68124). Haynesville's outlet grew in 2025 with Louisiana Energy Gateway (1.8 Bcf/d) and New Generation Gas Gathering (1.7 Bcf/d) to Gillis — [EIA, Feb. 25, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67225)

#### History: 2024
- Henry Hub averaged $2.19, the lowest on record in inflation-adjusted terms; the monthly low was $1.49 in March — [EIA STEO](https://www.eia.gov/outlooks/steo/report/natgas.php); [EIA, Jan. 9, 2026](https://www.eia.gov/todayinenergy/detail.php?id=66984); [EIA monthly](https://www.eia.gov/dnav/ng/hist_xls/RNGWHHDm.xls)
- FERC authorized MVP service on June 11, 2024: 303 miles, 2.0 Bcf/d — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=62323). Appalachian growth was only 46 MMcf/d that year, then 1.1 Bcf/d in 2025 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67345)
- Waha traded below zero on 46% of trading days through Sept. 10, 2024, every day since July 26, with a low of -$6.41 on Aug. 29 — [EIA, Sept. 10, 2024](https://www.eia.gov/todayinenergy/detail.php?id=63044). Matterhorn (2.5 Bcf/d) was due that month — [same](https://www.eia.gov/todayinenergy/detail.php?id=63044)
- DOE paused LNG permit reviews in 2024 and later resumed them — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67264). The 2024 LNG Export Study notice ran Dec. 20, 2024 — [Federal Register](https://www.federalregister.gov/documents/2025/05/22/2025-09208/notice-of-availability-of-response-to-comments-for-2024-lng-export-study-energy-economic-and)

#### History: 2025
- Henry Hub averaged $3.53, up about 60% (EIA articles say 56% and 60%); daily range $2.65-$9.86 — [EIA STEO](https://www.eia.gov/outlooks/steo/report/natgas.php); [EIA](https://www.eia.gov/todayinenergy/detail.php?id=66984); [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67345)
- Marketed production rose 5.3 Bcf/d to 118.5 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67345). Consumption set a record 92.0 Bcf/d, and January 2025 a monthly record 126.6 Bcf/d — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67365)
- LNG exports rose 26% to 15.1 Bcf/d, 26% of global trade of 56.3 Bcf/d — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67864). Europe took 68% of volumes, 10.3 Bcf/d; China-bound exports fell to zero — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67484)
- Waha averaged $0.64/MMBtu for the year on a "glut of wet gas" — [SPP MMU 2025 SOM, p. 128](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)
- Four LNG FIDs put 7.2 Bcf/d under construction, in service 2029-31. Energy Transfer suspended Lake Charles on Dec. 18, 2025 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67264)
- New England gas prices averaged $6.27/MMBtu, up 105% — [ISO-NE IMM 2025 AMR](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf)
- Pipeline completions were 6.3 Bcf/d, 85% into South Central — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67225)

#### History: 2026 by date
- **Jan. 22:** EIA published its final Natural Gas Weekly Update and moved to a Weekly Storage Report Supplement on its Beta site from Jan. 29 — [EIA](https://www.eia.gov/naturalgas/weekly/)
- **Jan. 22-30, Winter Storm Fern:** Henry Hub reached nearly $8.15 on Jan. 22 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67046) — and $9.03 on Jan. 28 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67124). Storage fell a record 360 Bcf in the week ended Jan. 30, 89% above the five-year average — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67124). Northeast hubs exceeded $100/MMBtu on Jan. 27 — [PJM IMM](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf). Midwest gas passed $66/MMBtu, which MISO's monitor attributes to "gas liquidity issues" — [MISO IMM Winter 2026](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf). PJM reports a 10 Bcf/d production drop, against about 20 Bcf/d in Uri and Elliott — [Niskanen/Grid Strategies, citing PJM](https://www.niskanencenter.org/wp-content/uploads/2026/03/Niskanen-Grid-Strategies-Fern-Report.pdf)
- **Feb. 28:** Strait of Hormuz closed, affecting over 10 Bcf/d, about 20% of global LNG — [EIA, Apr. 28, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67604)
- **Mar. 18:** attack on Ras Laffan damaged two trains, 17% of Qatar's export capacity; QatarEnergy says repairs could take up to five years — [EIA, Apr. 16, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67484)
- **Mar.-Apr.:** DOE raised Plaquemines by 0.5 Bcf/d and Elba by 0.1 Bcf/d — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67604)
- **Apr. 22:** Golden Pass, the 9th US terminal, shipped its first cargo. It is 70% QatarEnergy, 30% ExxonMobil — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67564)
- **Apr. 24:** TTF $14.80 (+35% since the closure), JKM $16.02 (+51%), Henry Hub -9% — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67604)
- **May 27:** FERC proposed raising blanket cost limits to $86 million (prior notice), $30 million (automatic) and $17 million (storage testing), from $41.1 million, $14.5 million and $7.9 million. The notice also addresses compressor-station cost limits, rate treatment, and automatic mainline work, on which it seeks comment. Comments closed July 27 — [FERC NOPR, RM25-12-001](https://www.federalregister.gov/documents/2026/05/27/2026-10498/revisions-to-the-blanket-certificate-program). A June 18, 2025 order already lifts the prior-notice limit to $61.65 million for projects in service by May 31, 2027 — [same NOPR](https://www.federalregister.gov/documents/2026/05/27/2026-10498/revisions-to-the-blanket-certificate-program)
- **May 28:** Order 587-AB adopted three revised NAESB WGQ v4.0 standards to ease access to gas-electric coordination data in extreme cold, effective July 27 — [Federal Register](https://www.federalregister.gov/documents/2026/05/28/2026-10600/standards-for-business-practices-of-interstate-natural-gas-pipelines)
- **Apr.-July:** Algonquin averaged $0.43 below Henry Hub, the second-largest such discount since 1999, and Appalachia $0.77 below, with record Canadian flows into New England — [EIA, Sept. 9, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68124). California set record monthly lows in early 2026 — [EIA, June 2, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67744)
- **June-Aug.:** Henry Hub averaged $2.93, 6% below last summer, despite the warmest July on record for the Lower 48. Solar added 19.4 BkWh and wind 9.3 BkWh against 7.5 BkWh for gas — [EIA, Sept. 25, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68204)
- **July 8:** Energia Costa Azul, Mexico's first Pacific Coast LNG terminal and fed by US gas, shipped its first cargo, adding 0.4 Bcf/d — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67884)
- **Summer:** Hugh Brinson began interstate flows ahead of schedule — [EIA, Oct. 2, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68225)
- **Aug. 25:** D.C. Circuit denied all petitions against FERC's 2025 approval of CP2 and CP Express. Senior Judge Ginsburg wrote for a unanimous panel — [E&E News](https://www.eenews.net/articles/dc-circuit-upholds-ferc-approval-of-louisiana-lng-terminal/)
- **Aug. 28:** Cheniere took the last Corpus Christi Stage 3 train, making Corpus Christi the second-largest US terminal at 3.1 Bcf/d nominal, 3.9 peak — [EIA, Sept. 15, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68144)
- **Sept.:** FERC and NERC reported no significant gas or electric disruptions in the January storms — [T&D World, Sept. 23, 2026](https://www.tdworld.com/reliability-and-resiliency/news/55407322/ferc-nerc-review-finds-bulk-power-system-improvements-during-winter-2026-arctic-cold-period). FERC issued the final EIS for Sabine Pass expansion and a draft EIS for Corpus Christi expansion — [Cheniere](https://lngir.cheniere.com/news-events/press-releases/detail/349/cheniere-reports-third-quarter-2026-results-raises-full)
- **Oct. 20:** FERC proposed an LNG blanket program under NGA sections 3 and 7: tiered automatic and prior-notice authorization, no cost limits, 90-day prior notice for new facilities such as trains, tanks and berths, and works outside the footprint limited to 25 acres. Comments are due Dec. 21 — [FERC NOPR, RM26-2-001](https://www.federalregister.gov/documents/2026/10/20/2026-21443/authorizations-for-certain-activities-at-liquefied-natural-gas-plants). Same day: a draft policy statement dropping routine air dispersion modeling for compressor stations and LNG, comments due Nov. 16 — [FERC PL26-3-000](https://www.federalregister.gov/documents/2026/10/20/2026-21442/environmental-review-of-natural-gas-act-applications-notice-of-availability-of-draft-policy). RTO Insider calls these "landmark" changes — [RTO Insider, Oct. 15, 2026, headline only](https://www.rtoinsider.com/148542-ferc-proposes-landmark-changes-how-reviews-lng-gas-pipelines/)
- **Oct. 26-27:** Freeport feedgas nearly halted, then stayed sharply curtailed — [NGI, Oct. 27, 2026, lede only](https://naturalgasintel.com/news/freeport-lng-feedgas-cuts-knock-us-demand-from-recent-highs/). Henry Hub spot printed $2.52 on Oct. 26 — [EIA](https://www.eia.gov/dnav/ng/hist_xls/RNGWHHDd.xls)

#### Other policy and legal changes
- FERC removed its rule barring construction while rehearing is pending (the Order 871 rule): final rule Oct. 10, 2025, effective Nov. 10, 2025, confirmed on rehearing Feb. 24, 2026 — [Federal Register](https://www.federalregister.gov/documents/2025/10/10/2025-19533/removal-of-regulations-limiting-authorizations-to-proceed-with-construction-activities-pending); [confirmation](https://www.federalregister.gov/documents/2026/02/24/2026-03658/removal-of-regulations-limiting-authorizations-to-proceed-with-construction-activities-pending)
- DOE rescinded its 2023 policy on export commencement deadlines on Apr. 2, 2025 and now decides extensions case by case — [Federal Register](https://www.federalregister.gov/documents/2025/04/02/2025-05592/rescission-of-policy-statement-on-export-commencement-deadlines-in-authorizations-to-export-natural). Extensions followed, including Woodside Louisiana to Dec. 31, 2029, Cameron to Mar. 16, 2033, Freeport Train 4 to Dec. 1, 2031, Gulf LNG to July 31, 2031, and Delfin to June 1, 2031 — [EIA Liquefaction File](https://www.eia.gov/naturalgas/importsexports/liquefactioncapacity/U.S.liquefactioncapacity_2026_Q3.xlsx)
- DOE's response to comments on the 2024 study ran May 22, 2025, covering pending dockets including CP2, Commonwealth and Port Arthur Phase II — [Federal Register](https://www.federalregister.gov/documents/2025/05/22/2025-09208/notice-of-availability-of-response-to-comments-for-2024-lng-export-study-energy-economic-and)
- DOE application book as of Sept. 30, 2026: total Lower-48 applications 88.00 Bcf/d in the FTA column and 73.40 Bcf/d in the non-FTA column. Non-FTA items under review include Plaquemines Expansion 4.45, Argent 3.54, Corpus Christi Stage IV 3.29, Lake Charles Exports 2.33, CP2 expansion 1.70, ST LNG 1.26, Magnolia 1.23, Rio Grande Train 6 0.85 — [DOE Summary](https://www.energy.gov/sites/default/files/2026-09/Summary%20of%20LNG%20Export%20Applications_9.30.26_1.pdf)
- FERC withdrew its proposed price-index safe harbor rule on Nov. 25, 2025 — [Federal Register](https://www.federalregister.gov/documents/2025/11/25/2025-20897/safe-harbor-policy-for-data-providers-to-price-index-developers)

#### LNG project status (EIA file dated Oct. 1, 2026)
- Commissioning: Plaquemines Phases 1-2, Golden Pass Train 1, and Corpus Christi Stage 3, though EIA separately reports Stage 3 complete on Aug. 28 — [EIA Liquefaction File](https://www.eia.gov/naturalgas/importsexports/liquefactioncapacity/U.S.liquefactioncapacity_2026_Q3.xlsx); [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68144)
- Under construction with EIA's dates: Golden Pass T2 (2H26), T3 (1H27); Port Arthur Phase 1 (2027), Phase 2 (2031); Rio Grande T1-2 (2027), T3 (2028), T4 (2030), T5 (2031); CP2 Phase 1 (2H27), Phase 2 (1H29); Woodside Louisiana Phase 1 (2029); Commonwealth (2030); Delfin T1 (2030); Corpus Christi Midscale 8-9 (2028) — [same](https://www.eia.gov/naturalgas/importsexports/liquefactioncapacity/U.S.liquefactioncapacity_2026_Q3.xlsx)
- Approved without FID: Cameron T4, Lake Charles (suspended), Freeport T4, Texas LNG, Gulf LNG, more Woodside and Delfin capacity, Alaska LNG — [same](https://www.eia.gov/naturalgas/importsexports/liquefactioncapacity/U.S.liquefactioncapacity_2026_Q3.xlsx)
- Rio Grande expects feedgas before year-end and first LNG in Q2 2027 — [NGI, Oct. 29, 2026, lede only](https://naturalgasintel.com/news/rio-grande-lng-nears-feedgas-milestone-as-bay-runner-enters-service/)

#### Pipeline build
- Developers planned 44.9 Bcf/d for 2026-27 as of May, 70% under construction, 66% originating in Texas and 19% in Louisiana — [EIA, May 26, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67707)
- Permian takeaway in the August tracker: Gulf Coast Express expansion 0.57 (completed), Hugh Brinson 2.2 (part completed), Blackcomb 2.5 (construction, Q3 2026 target as of May), Traverse 2.4 bi-directional (2027), Eiger Express 3.7 (2028), Desert Southwest 2.3 (pre-filing, 2029, $5.6 billion) — [EIA Pipeline Tracker](https://www.eia.gov/naturalgas/pipelines/EIA-NaturalGasPipelineProjectsAug2026.xlsx); [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67707)
- Appalachia and Southeast: Southeast Supply Enhancement 1.6 (construction, 2027, $1.53 billion), MVP Boost 0.6 (applied, 2028), MVP Southgate 0.55 (construction, 2028), Mississippi Crossing 2.1 (approved, 2028), South System Expansion 4 1.3 (approved, 2028), Borealis 2.0 (announced, 2030), Transco Power Express 0.95 (announced, 2030) — [EIA Pipeline Tracker](https://www.eia.gov/naturalgas/pipelines/EIA-NaturalGasPipelineProjectsAug2026.xlsx)
- Northeast: Constitution revival 0.65 (pre-applied, 2028), Iroquois' companion interconnect petitioned FERC on Feb. 17, 2026, and Algonquin Project Beacon 0.3 (announced, 2030) — [EIA Pipeline Tracker](https://www.eia.gov/naturalgas/pipelines/EIA-NaturalGasPipelineProjectsAug2026.xlsx)

### Inferences
- The defining 2026 lesson: an oil-price shock lowered US gas prices. EIA's February forecast had WTI at $53 and Henry Hub at $4.31 for 2026. By October it had $3.48 gas, after WTI averaged $84 through July. Higher oil means more associated gas.
- Hormuz exposed that US LNG is capacity-capped in the short run. With terminals full, a global shortage raises margins for exporters, not Henry Hub.
- Regulatory direction is one-way toward speed: Order 871 gone, blanket limits up, LNG blanket proposed, air modeling trimmed, DOE extensions routine. The binding constraints have moved to contractor capacity, equipment and financing.
- Storage entering winter is adequate nationally but not uniformly so: East, Midwest, Mountain and Pacific sit above average while South Central salt is well below, in the region that feeds LNG.

### Gaps
- **Waha 2026:** no source for negative-price day counts, 2026 averages, or whether Blackcomb actually entered service. EIA's Aug. 2026 tracker still showed Construction. RBN and NGI, the natural sources, were blocked or paywalled. NGI's October headlines point to continuing basis risk.
- No confirmed Nov. 2026 contract final settlement, or the current forward strip. CME was blocked and EIA stopped carrying NYMEX series on Apr. 5, 2024 — [EIA RNGC1 file](https://www.eia.gov/dnav/ng/hist_xls/RNGC1d.xls)
- FERC certificate orders (SESE, NESE, Constitution reinstatement, Mississippi Crossing), the FERC-NERC Fern report itself and FERC's 2026-27 winter assessment could not be read. NESE's status is unconfirmed. The Fern report is known here only through T&D World.
- DOE's specific non-FTA final orders for 2025-26 and the headline numbers of the 2024 LNG study were not read. Only Federal Register notices and the DOE application summary were available.
- EPA methane rules, PHMSA rules and the EU methane regulation were not researched. Whether the blanket rule has been finalized beyond the Federal Register's listing through Oct. 2026 is unconfirmed.
- Senate permitting legislation mentioned in trade press was not checked for gas pipeline provisions.

## What are the live disagreements, and what is the strongest evidence on each side?

### Takeaway
The biggest fights are whether LNG raises domestic prices, whether supply or demand wins through 2028, whether Fern was a pass or a warning, and who pays for firm fuel. Evidence is strongest where natural experiments exist, as Hormuz does for short-run decoupling. It is weakest on long-run price effects, where this run could not read the key DOE numbers.

### Cited Findings

#### 1. Do LNG exports raise US gas prices?
- **Yes:** LNG growth is "tethering the domestic gas price to global prices," exposing ratepayers to geopolitical risk — [Niskanen/Grid Strategies, Mar. 25, 2026](https://www.niskanencenter.org/wp-content/uploads/2026/03/Niskanen-Grid-Strategies-Fern-Report.pdf). AEO2026 sees LNG above 30 Bcf/d by 2050 in most cases, so most production growth serves foreign buyers — [EIA, Apr. 8, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67425)
- **Not in the short run:** after Hormuz closed, TTF rose 35% and JKM 51% while Henry Hub fell 9%, because US terminals already ran near capacity and storage and supply were ample — [EIA, Apr. 28, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67604). LNG exports rose 23% in 1H26 while the summer Henry Hub fell 6% — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68064); [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68204)
- **Forecast view:** EIA has 2027 Henry Hub down 9% with LNG up 1.0 Bcf/d, as dry production grows 3.9 Bcf/d — [EIA STEO](https://www.eia.gov/outlooks/steo/report/natgas.php)

#### 2. Glut or demand wave?
- **Bearish:** record production, inventories above average in most months of EIA's forecast, $2.60 in spring 2027 — [EIA STEO](https://www.eia.gov/outlooks/steo/report/natgas.php). Expand cutting rigs and Appalachian curtailments signal a surplus — [NGI, lede only](https://naturalgasintel.com/news/expand-energy-cuts-rigs-as-natural-gas-supply-for-now-outpaces-demand-growth/); [NGI, lede only](https://naturalgasintel.com/news/curtailments-dent-dtm-volumes-as-natural-gas-demand-wave-builds/)
- **Bullish:** about 15 Bcf/d of LNG under construction [computed from EIA]. Dallas Fed respondents expect $3.29 at year-end 2026, $3.82 in two years and $4.28 in five, though the year-end range is $2.20 to $8.00 — [Dallas Fed, Sept. 2026](https://www.dallasfed.org/research/surveys/des/2026/2603). One respondent warns of a spike if Asian and European LNG storage deficits meet a cold winter — [same](https://www.dallasfed.org/research/surveys/des/2026/2603)
- **Track record:** EIA's forecast for 2026 fell from $4.31 in February to $3.48 in October — [EIA, Feb. 13, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67166); [EIA STEO](https://www.eia.gov/outlooks/steo/report/natgas.php). Any single forecast deserves wide error bars.

#### 3. Is Waha fixed?
- **Yes, for now:** new pipelines are "easing long-standing gas transport bottlenecks in Texas" — [EIA, Oct. 2, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68225)
- **Temporarily:** Waha "could be under pressure again starting late next year as eastbound takeaway capacity faces constraints" — [NGI, Oct. 29, 2026, lede only](https://naturalgasintel.com/news/waha-natural-gas-prices-face-renewed-pressure-as-permian-pipeline-capacity-tightens/). EIA has Permian gas rising from 27.6 Bcf/d in 2025 to 32.0 in 2027 — [EIA STEO Table 5a](https://www.eia.gov/outlooks/steo/archives/oct26.pdf). Midstream developers keep adding capacity into the hub: Double E's Oct. 2 application for a new compressor station cites growing need to link Delaware Basin output to Waha, which it describes as having "expanding takeaway capability" — [Federal Register notice, Oct. 20, 2026](https://www.govinfo.gov/content/pkg/FR-2026-10-20/pdf/2026-21435.pdf)
- A local demand answer is emerging. Waha's low price gave West Texas gas units much higher net revenue than Houston-zone units — [ERCOT IMM 2025 SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)

#### 4. Was Fern a pass or a warning?
- **Pass:** the system "performed well," with moderate production declines and limited, short-duration force majeure, and improvements credited to past recommendations, NERC standards and 202(c) orders — [T&D World on the FERC-NERC review](https://www.tdworld.com/reliability-and-resiliency/news/55407322/ferc-nerc-review-finds-bulk-power-system-improvements-during-winter-2026-arctic-cold-period). NERC also saw improved gas delivery in 2024-25 — [NERC SOR 2026](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)
- **Warning:** northeast gas above $100, gas above oil for most of the event, $805 million of PJM uplift — [PJM IMM](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf). New England's oil generation reached nearly 8.0 GW and led the mix from midday Jan. 24 to early Jan. 26 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67104). Gas-versus-coal economics diverged by up to $530/MWh in MISO — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67705). Freeze protection remains voluntary in most of North America — [NERC WRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_wra_2025.pdf)

#### 5. Who pays for firm fuel?
- **Require it:** PJM's monitor points out a Capacity Performance resource can be one with only interruptible gas — [PJM IMM](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf). Since 2022 it has recommended, without adoption, that gas generators confirm nominations with pipelines through the operating day, tell PJM whether they have gas, and go on forced outage until nominations are accepted. A separate recommendation calls for rules that identify firm gas availability and require generators to procure gas transportation — [PJM SOM Q2 2026, Sec. 1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- **Cost and fit:** NERC says the mechanisms behind pipeline investment at times "do not align with the variable operations" of gas generators — [NERC LTRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)
- **Reform the process:** AGA and a Utility Coalition asked FERC for a pipeline reliability proceeding, with the Coalition seeking an NOI on force majeure and scheduling standardization — [Order 587-AB](https://www.federalregister.gov/documents/2026/05/28/2026-10600/standards-for-business-practices-of-interstate-natural-gas-pipelines). The Oct. 21, 2026 FERC reliability conference is the nearest venue — [Federal Register](https://www.federalregister.gov/documents/2026/10/20/2026-21435/reliability-technical-conference-third-supplemental-notice-of-commissioner-led-technical-conference)

#### 6. How far should FERC deregulate pipeline approvals?
- **Further:** INGAA says costs have run ahead of the limits and sought $100 million prior notice, $36 million automatic and $19.5 million storage testing. FERC staff verified its cost method — [FERC NOPR](https://www.federalregister.gov/documents/2026/05/27/2026-10498/revisions-to-the-blanket-certificate-program)
- **Slower:** EDF found average blanket projects cost $1.4-$3.3 million in 2022-24, so higher limits are unnecessary. PGC warns existing customers could subsidize incremental service through automatic rolled-in rates. AGA opposes automatic authorization for mainline work — [FERC NOPR](https://www.federalregister.gov/documents/2026/05/27/2026-10498/revisions-to-the-blanket-certificate-program)
- **Courts:** the CP2 panel's reasoning favours FERC, rejecting eleven claimed errors — [E&E News](https://www.eenews.net/articles/dc-circuit-upholds-ferc-approval-of-louisiana-lng-terminal/)

#### 7. LNG boom or overbuild?
- **Boom:** Qatar's lost capacity, QatarEnergy's move to buy US LNG, and Cheniere's raised guidance — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67484); [Cheniere](https://lngir.cheniere.com/news-events/press-releases/detail/349/cheniere-reports-third-quarter-2026-results-raises-full)
- **Caution:** Lake Charles was suspended in December 2025 despite strong signings, and a long list of projects needed commencement extensions — [EIA Liquefaction File](https://www.eia.gov/naturalgas/importsexports/liquefactioncapacity/U.S.liquefactioncapacity_2026_Q3.xlsx). Applications on file far exceed what is financed — [DOE Summary](https://www.energy.gov/sites/default/files/2026-09/Summary%20of%20LNG%20Export%20Applications_9.30.26_1.pdf)

#### 8. Will data centers really drive gas burn?
- **Yes:** in May, EIA forecast a record June-September power burn of 46.1 Bcf/d in 2027, driven by commercial and industrial load in Texas and Virginia — [EIA, May 28, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67725). A hot 2026 has since overtaken that framing: the October table puts Q3 2026 at 47.4 Bcf/d, above Q3 2027 at 47.0 — [EIA STEO Table 5a](https://www.eia.gov/outlooks/steo/archives/oct26.pdf). Cleanview counts 110 GW of onsite gas projects underway, up from 20 GW last summer — [Latitude Media, Oct. 28, 2026](https://www.latitudemedia.com/news/cracks-ai-race-for-onsite-gas-power/). About 2 GW is operating and 90 GW is announced or planned behind the meter — [Energy Institute at Haas, Oct. 5, 2026](https://energyathaas.wordpress.com/2026/10/05/buying-time-burning-gas/)
- **Not so fast:** the October STEO has annual power burn flat at 37.0 and 37.1 Bcf/d in 2026-27, with gas's generation share slipping from 40% to 39% — [EIA STEO](https://www.eia.gov/outlooks/steo/report/natgas.php). Summer 2026 renewables growth beat gas growth about four to one — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68204). GE Vernova's turbine contracts rose only 6 GW in Q3 to 122 GW, after double-digit quarterly gains earlier in 2026 — [Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/). Onsite projects report cracked turbines and exposure to fuel price shocks — [Latitude Media](https://www.latitudemedia.com/news/cracks-ai-race-for-onsite-gas-power/). Behind-the-meter gas costs $100-$165/MWh against $90-$95 from the grid per RaboResearch — [Haas](https://energyathaas.wordpress.com/2026/10/05/buying-time-burning-gas/)

### Inferences
- On debate 1, both sides can be right. While terminals are full, global prices do not transmit. Each new tranche of capacity adds structural demand that must draw marginal supply, so the long-run effect runs through Haynesville costs and, oddly, through oil prices.
- On debate 3, Waha looks like a repeating cycle, not a one-time fix: pipeline tranche, relief, oil-led growth, next constraint. EIA's Permian path adds 4.4 Bcf/d from 2025 to 2027, which is about the size of two new pipelines [computed].
- On debate 4, "pass" and "warning" answer different questions. Reliability held; the cost of holding it did not. Gas that is available at $100 is a reliability success and an affordability failure.
- On debate 8, announced onsite capacity is a poor proxy for burn. Watch the gap between tracker GW and actual Bcf/d in EIA's data.

### Gaps
- DOE's 2024 study numbers, and rebuttals from the American Petroleum Institute, IECA and Sierra Club, were not read. The case on long-run LNG price effects is therefore thin here.
- Independent LNG glut analysis (IEA, IEEFA, Haas-style academic work) was not read. Debate 7 rests on US sources only.
- No academic evidence on export pass-through is included. Scholarly search was not run after the web search limit was hit.
- Methane intensity of LNG, and the EU methane rule's effect on US contracts, were not researched.

## What do newcomers commonly get wrong?

### Takeaway
Most errors come from treating Henry Hub as "the" gas price, mixing units and geographic scopes, and assuming the gas market responds to gas signals alone, when oil, pipes and calendars often matter more.

### Cited Findings
1. **Henry Hub is not your price.** In the same winter week NY hit $12.92 while Henry Hub was $3.13 (Jan. 16, 2026) — [EIA NGWU](https://www.eia.gov/naturalgas/weekly/). In summer the Northeast flips to a discount: Algonquin was $0.43 under Henry Hub in April-July 2026 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68124)
2. **$/Mcf vs $/MMBtu.** EIA shows 2025 Henry Hub as $3.53/MMBtu on one page and $3.66/Mcf in Table 5b. They are the same price — [EIA STEO page](https://www.eia.gov/outlooks/steo/report/natgas.php); [Table 5b](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
3. **Bcf vs Bcf/d.** The 80 Bcf weekly build is 11.4 Bcf/d; Fern's 360 Bcf draw is 51.4 Bcf/d [computed from EIA]
4. **Lower 48 vs United States.** The weekly report is Lower 48; STEO's "United States total" includes Alaska (40 Bcf at end-Q3 2026) — [EIA WNGSR](https://ir.eia.gov/ngs/ngs.html); [EIA STEO Table 5a](https://www.eia.gov/outlooks/steo/archives/oct26.pdf). So EIA's 3,850 Bcf end-October forecast should not be compared directly with the 3,724 Bcf weekly figure. Its Lower-48 equivalent is near 3,810 Bcf [computed]
5. **Which production number?** Gross 137, marketed about 125, dry about 114 Bcf/d, all for roughly the same period — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68225); [EIA STEO](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
6. **"Associated gas" is not all Permian gas.** By EIA's definition (oil wells have GOR at or below 6.0 Mcf/b) associated gas was 47% of Permian output in 2024 — [EIA, Nov. 21, 2025](https://www.eia.gov/todayinenergy/detail.php?id=66684)
7. **Oil up does not mean gas up.** Higher WTI lifts Permian drilling and associated gas; EIA's 2026 price forecast fell as oil rose — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67944); [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67166)
8. **Negative Waha does not mean producers lose money overall.** Oil revenue dominates; see example F. And negative is a daily event: Waha still averaged +$0.64 for 2025 — [SPP MMU](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)
9. **FERC does not authorize LNG exports.** DOE authorizes the commodity; FERC sites the terminal — [DOE](https://www.energy.gov/hgeo/how-obtain-authorization-import-andor-export-natural-gas-and-lng); [15 USC 717b(e)](https://www.law.cornell.edu/uscode/text/15/717b)
10. **FTA approval is not the one that counts.** About 86% of August 2026 LNG went to non-FTA countries, so non-FTA authorization is the commercially decisive one — [DOE](https://www.energy.gov/sites/default/files/2026-10/Natural%20Gas%20Imports%20and%20Exports%20Monthly%20August%202026.pdf)
11. **Nominal is not peak, and approved is not built.** Sabine Pass is 3.6 nominal, 4.6 peak — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68144). Lake Charles is fully approved and suspended — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67264). Do not add DOE's application totals to capacity.
12. **Not every pipeline is a FERC pipeline.** Blackcomb, Hugh Brinson, Eiger and Traverse are Texas intrastate projects — [EIA Pipeline Tracker](https://www.eia.gov/naturalgas/pipelines/EIA-NaturalGasPipelineProjectsAug2026.xlsx)
13. **The futures contract is not mostly physical.** Under 2% goes to delivery, and the cash-settled ICE look-alike is larger — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=62605); [CFTC](https://www.cftc.gov/dea/futures/nat_gas_lf.htm)
14. **A capacity resource is not necessarily a firm-fuel resource.** PJM's monitor says it can hold only interruptible gas — [PJM IMM](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf)
15. **Storage "percent full" depends on the denominator.** EIA called Lower-48 storage 92% full at the start of winter 2025-26 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=66644). Yet 3,915 Bcf on Oct. 31, 2025 — [EIA NGWU](https://www.eia.gov/naturalgas/weekly/) — is only about 84% of the 4,683 Bcf design capacity — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67745) [computed]. EIA's 92% must use a smaller base, probably demonstrated peak; the part of the article I read does not say.
16. **Data sources moved.** EIA ended its weekly update in January 2026, and its NYMEX series ends Apr. 5, 2024 — [EIA](https://www.eia.gov/naturalgas/weekly/); [EIA](https://www.eia.gov/dnav/ng/hist_xls/RNGC1d.xls). Old links and guides can be stale.
17. **Published start-of-season figures differ by scope.** EIA gives 1,890 Bcf (interpolated Lower 48) and 1,906 Bcf for the start of the 2026 injection season, in different articles — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67524); [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68204). Alaska alone does not fully reconcile them.
18. **Retail bills do not track Henry Hub one for one.** The commodity was about a quarter of the 2025 residential average — [EIA Table 5b](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)

### Inferences
- A safe habit: before using any gas number, ask four questions. Which unit? Which geography? Which day definition? Spot, futures or forecast?
- Most bad takes on LNG and data centers come from confusing authorized, announced or contracted with flowing. Bcf/d actually scheduled is the only number that moves balances.

### Gaps
- The "implied flow" vs "net change" distinction in the weekly report and EIA's reclassification handling were not read in detail. In the Oct. 23 report the two matched.
- The newcomer list is built from the sources above. No practitioner survey or training text was available.

## Which leading indicators, data releases and calendar events do practitioners track?

### Takeaway
Weather forecasts plus the Thursday storage report drive the front of the curve, feedgas and production drive the balance, and oil, TTF and JKM drive the second-order story. The near-term calendar is Nov. 5 storage, the Nov. 10 STEO, the December contract's expiry, and FERC's comment deadlines.

### Cited Findings

#### Recurring releases

| Indicator | Why it matters | Cadence, next date | Latest reading | Source |
|---|---|---|---|---|
| Weekly storage report | Sets the weekly surprise; compare with the analyst range | Thursday 10:30 a.m.; next Nov. 5, 2026 | +80 Bcf, 3,724 Bcf | [EIA WNGSR](https://ir.eia.gov/ngs/ngs.html) |
| WNGSR Supplement | EIA's replacement for the weekly update | Thursday afternoons, EIA Beta | Contents not read | [EIA](https://www.eia.gov/beta/naturalgas/weekly/supplement/) |
| STEO | Official balance and price path | Monthly; next Nov. 10, 2026 | HH $3.16 for 2027 | [EIA STEO](https://www.eia.gov/outlooks/steo/report/natgas.php) |
| Natural Gas Monthly | Revised production, consumption, exports | Monthly | July 2026 records | [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68225) |
| CFTC Commitments of Traders | Positioning and squeeze risk | Weekly, as of Tuesday | MM net short 206,317 | [CFTC](https://www.cftc.gov/dea/futures/nat_gas_lf.htm) |
| Rig and well counts | Forward supply signal, gas-directed basins above all | Weekly (Baker Hughes), quarterly in STEO | Haynesville 62 in Q3 2026 | [EIA STEO Table 10a](https://www.eia.gov/outlooks/steo/archives/oct26.pdf) |
| DOE Imports and Exports Monthly | Destinations, prices by terminal | Monthly; Aug. data issued Oct. 22 | $7.63 FOB average | [DOE](https://www.energy.gov/hgeo/articles/natural-gas-imports-and-exports-monthly-2026) |
| DOE application summary | LNG pipeline of approvals | Periodic; last Sept. 30, 2026 | 88.00/73.40 Bcf/d filed | [DOE](https://www.energy.gov/sites/default/files/2026-09/Summary%20of%20LNG%20Export%20Applications_9.30.26_1.pdf) |
| EIA Liquefaction File | LNG capacity status | Quarterly; next in 4Q26 | File dated Oct. 1 | [EIA](https://www.eia.gov/naturalgas/importsexports/liquefactioncapacity/U.S.liquefactioncapacity_2026_Q3.xlsx) |
| EIA Pipeline Tracker | Takeaway timing | About quarterly | Aug. 2026 | [EIA data page](https://www.eia.gov/naturalgas/data.php) |
| Dallas Fed Energy Survey | Producer expectations | Quarterly; next Dec. 16, 2026 | HH $3.29 YE26 | [Dallas Fed](https://www.dallasfed.org/research/surveys/des/2026/2603) |

#### Daily and intraday tells
- Pipeline postings: capacity, scheduled quantities, design capacity by point, plus critical notices — [18 CFR 284.13(d)](https://www.law.cornell.edu/cfr/text/18/284.13)
- LNG feedgas: EIA used pipeline receipts of 16.3 Bcf/d in mid-January — [EIA NGWU](https://www.eia.gov/naturalgas/weekly/). Single-plant outages can move Gulf basis, as Freeport did on Oct. 26-27 — [NGI, lede only](https://naturalgasintel.com/news/freeport-lng-feedgas-cuts-knock-us-demand-from-recent-highs/)
- Weather: EIA uses regional heating degree days and NOAA key messages — [EIA NGWU](https://www.eia.gov/naturalgas/weekly/); [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67046). November 2026 forecasts are described as exceptionally mild, and cash prices fell Oct. 30 — [NGI, Oct. 30, 2026, lede only](https://naturalgasintel.com/news/natural-gas-cash-market-haunted-by-weak-demand/)
- Global links: TTF, JKM and EU storage (EIA cites AGSI+) — [EIA NGWU](https://www.eia.gov/naturalgas/weekly/). Hormuz status and Brent: EIA forecasts Brent at $105/b in 4Q26 and $84/b in 2027 — [EIA STEO](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- Coal switch point: combined-cycle gas and coal tie near $3.26/MMBtu on EIA heat rates and coal at about $2.45 — [grid-fundamentals notes, via sibling notes](grid-fundamentals.md). EIA's MISO spark and dark spreads track the same contest — [EIA, May 20, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67705)
- Regional storage: South Central salt, Pacific, East — [EIA WNGSR](https://ir.eia.gov/ngs/ngs.html)

#### Dated calendar, November 2026 onward
- **Nov. 5:** weekly storage for the week ended Oct. 30 — [EIA](https://ir.eia.gov/ngs/ngs.html)
- **Nov. 10:** STEO — [EIA](https://www.eia.gov/outlooks/steo/report/natgas.php)
- **Nov. 16:** comments due on FERC's draft air-modeling policy statement, PL26-3-000 — [Federal Register](https://www.federalregister.gov/documents/2026/10/20/2026-21442/environmental-review-of-natural-gas-act-applications-notice-of-availability-of-draft-policy)
- **About Nov. 25:** December NYMEX last trade, on the three-business-day rule with Thanksgiving on Nov. 26 [computed; confirm against CME's calendar]
- **Nov. 27:** scoping comments due on Longboard LNG in Hawaii — [Federal Register](https://www.federalregister.gov/documents/2026/10/30/2026-22161/longboard-terminalco-llc-notice-of-scoping-period-requesting-comments-on-environmental-issues-for)
- **By year-end:** Rio Grande LNG first feedgas — [NGI, lede only](https://naturalgasintel.com/news/rio-grande-lng-nears-feedgas-milestone-as-bay-runner-enters-service/); Golden Pass Train 2, targeted for 2H26 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67564)
- **Dec. 16:** Dallas Fed Energy Survey — [Dallas Fed](https://www.dallasfed.org/research/surveys/des/2026/2603)
- **Dec. 21:** comments due on FERC's LNG blanket NOPR — [Federal Register](https://www.federalregister.gov/documents/2026/10/20/2026-21443/authorizations-for-certain-activities-at-liquefied-natural-gas-plants)
- **Early 2027:** EQT-Range close — [NGI, lede only](https://naturalgasintel.com/news/ranges-record-ngl-output-bolsters-eqts-global-natural-gas-ambitions/)
- **Q2 2027:** Rio Grande first LNG target — [NGI, lede only](https://naturalgasintel.com/news/rio-grande-lng-nears-feedgas-milestone-as-bay-runner-enters-service/)
- **May 31, 2027:** deadline for projects using the $61.65 million prior-notice waiver — [FERC NOPR](https://www.federalregister.gov/documents/2026/05/27/2026-10498/revisions-to-the-blanket-certificate-program)
- **Pending, undated:** final blanket certificate rule; FERC orders on Sabine Pass and Corpus Christi expansions; DOE decisions on the applications listed above; Sabine Pass Phase 1 FID, with a term loan committed in Sept. 2026 — [Cheniere](https://lngir.cheniere.com/news-events/press-releases/detail/349/cheniere-reports-third-quarter-2026-results-raises-full)

#### Winter 2026-27 scorecard
- EIA's base case: heating degree days about equal to last winter and 1% below the prior five-winter average; end-December stocks 3,240 Bcf and end-March 1,883 Bcf (US total) — [EIA STEO](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- EIA warns that prolonged cold could increase withdrawals beyond its forecast — [EIA STEO](https://www.eia.gov/outlooks/steo/report/natgas.php). For scale, the 2025-26 season withdrew 2,048.4 Bcf — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67524)
- East Coast distillate stocks were 32% below average in September, which matters because New England and other dual-fuel units lean on oil when gas is short — [EIA STEO](https://www.eia.gov/outlooks/steo/archives/oct26.pdf); [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67104)

### Inferences
- The most interesting winter cross-signal is mild forecasts and a large managed-money short against low salt stocks and thin distillate. A cold January would hit a market short on paper and short backup fuel in the Northeast.
- For 2027, the three watch items are LNG start dates (Port Arthur, Rio Grande, CP2, Golden Pass T3), Permian takeaway timing, and how fast Haynesville rigs respond to sub-$3 spot. The first adds demand on a known schedule; the other two determine whether supply beats it.
- Weekly storage matters most at the extremes. Early in the season the weather forecast often outranks the print.

### Gaps
- FERC open-meeting dates, NERC's 2026-27 Winter Reliability Assessment release and FERC's winter assessment were not confirmed.
- Whether the Nov. 26 holiday shifts the WNGSR release that week is unconfirmed; EIA's release schedule page was not read.
- Vendor sources practitioners use for daily flows and feedgas (Wood Mackenzie, Criterion, S&P Global, LSEG, Kpler) were not reviewed. EIA names S&P Global, LSEG and Bloomberg as its own sources.
- Baker Hughes' current rig count was not read. The latest EIA-sourced weekly count seen was 122 gas rigs for Jan. 13, 2026.
- The WNGSR Supplement page is a JavaScript app and returned no readable content.
