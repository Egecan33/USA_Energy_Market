# Wholesale Power Market Design in the US

*Current as of 2026-11-01. Page references ("p.") are PDF page indices, which can differ from printed page numbers. Capacity market detail is included only as money-flow context.*

*Method note: the session's WebSearch budget was exhausted before this topic started, so these notes rest on direct fetches of known primary documents (market monitor reports, Federal Register orders, PJM Manual 11, EIA) plus publisher feeds. ferc.gov returned HTTP 403, and caiso.com, westerneim.com and nyiso.com did not resolve from this environment. RTO Insider is paywalled, so most items from it are headline or summary-level only and are labelled as such. Gaps follow from these limits and are listed under each question.*

## 1. How does this actually work, step by step, including a worked numeric example?

### Takeaway
US organized markets run a day-ahead financial clearing and a five-minute real-time physical dispatch, both pricing every node at its marginal cost of energy, congestion and losses, with reserves co-optimized against energy so that scarcity flows directly into the energy price. Everything else (virtuals, FTRs, uplift, mitigation, caps, monitors) exists to keep that core honest, hedgeable and financeable. A price is an output of a model, so administrative parameters such as reserve penalty factors and transmission penalty factors can set it as surely as a generator's offer can.

### Cited Findings

#### The daily sequence (PJM used as the reference case; Manual 11 Rev. 137, effective 2026-07-28)
- The day-ahead bid and offer period closes at 11:00 the day before the operating day, and results post by 13:30 "or as soon as practicable" — [PJM Manual 11, p.12](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)
- At 11:00 the clearing engine sets hourly commitment and LMPs to satisfy fixed demand, cleared price-sensitive demand and day-ahead reserve objectives at least total production cost — [PJM Manual 11, p.23](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)
- The day-ahead market clears offers for energy and reserves, fixed and price-sensitive load, increment offers, decrement bids, Up-to Congestion transactions, demand reductions and interchange — [PJM Manual 11, p.154](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)
- A rebidding window runs from results posting until 14:15, when the real-time offer period closes. PJM then runs a second commitment, the Reliability Assessment and Commitment (RAC) run, focused on reliability and on minimizing startup and no-load costs for additional units — [PJM Manual 11, pp.21-23](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)
- Real-time SCED dispatches every five minutes for a future target time, co-optimizing energy and reserves. A separate program (LPC) calculates real-time LMPs and reserve clearing prices every five minutes in a "pricing run" — [PJM Manual 11, pp.21, 59](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)
- FERC Order 825 (2016) requires each RTO/ISO to settle at the interval it dispatches and to trigger shortage pricing for any interval in which a shortage of energy or operating reserves is indicated during pricing — [Order 825, Federal Register](https://www.govinfo.gov/content/pkg/FR-2016-06-30/html/2016-15196.htm)

#### What an LMP is
- LMP has three components: energy, congestion and losses — [ISO-NE IMM Market Primer, p.23](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf); PJM's system energy price can include a portion of reserve penalty factors during a reserve shortage — [PJM Manual 11, p.22](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)
- With no congestion, LMPs are nearly identical apart from losses. When a line hits its limit, the congestion component separates prices relative to the reference point — [ISO-NE IMM Market Primer, p.23](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf)
- Transmission constraint penalty factors set the maximum cost the engine will incur to control a constraint. If flow cannot be controlled, the constraint is violated and the penalty factor sets its marginal value. PJM's default is $30,000/MWh in the day-ahead dispatch run, $2,000/MWh in the day-ahead pricing run and $2,000/MWh in real time — [PJM Manual 11, pp.80-81](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)
- PJM's IMM flags the $30,000 versus $2,000 split as creating inconsistencies between pricing and cleared MW in the day-ahead solution — [PJM IMM Q2 2026 SOM §3, p.58](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)
- Under fast-start pricing, PJM has two real-time prices: the dispatch LMP (DLMP) and the pricing-run LMP (PLMP). In H1 2026 PLMP exceeded DLMP by $5.32/MWh, $72.54 versus $67.22 — [PJM IMM Q2 2026 SOM §1, pp.29, 38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)

#### Two-settlement
- Day-ahead clearing locks in a financial position. A cleared 100 MWh demand bid at $50 owes $5,000 and is hedged against real-time prices — [ISO-NE IMM Market Primer, p.35](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf)
- Real time settles only the deviation from the day-ahead position at the real-time LMP. In the primer's example, 125 MWh delivered against 100 MWh cleared settles 25 MWh at $48, a $1,200 charge — [ISO-NE IMM Market Primer, p.36](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf)

#### Ancillary services and co-optimization
- Co-optimization schedules energy and reserves together and makes trade-offs between them — [ERCOT IMM 2025 SOM, p.160](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- ERCOT's monitor writes that the merits of real-time co-optimization are so incontrovertible that it "has been implemented by every ISO in North America" — [ERCOT IMM 2025 SOM, p.160](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- Reserve prices follow the "participation payment principle": a product is paid for each reserve constraint it helps satisfy — [ISO-NE IMM Market Primer, p.54](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf)
- PJM's ancillary markets are regulation, synchronized reserve, primary reserve and 30-minute reserve; primary frequency response comes from automatic governors, and black start is paid on formula or cost-of-service rates — [PJM IMM Q2 2026 SOM §10, p.1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)
- PJM jointly optimizes regulation with synchronized reserve and energy. It already did so in 2024, before the redesign of 2025-10-01. Corrected 2026-12-28 from "since its redesign on 2025-10-01" — [PJM IMM 2024 SOM §10, p.5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2024/2024-som-pjm-sec10.pdf); [PJM IMM Q2 2026 SOM §10, p.7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)
- ISO-NE's Day-Ahead Ancillary Services (DA A/S) market, launched 2025-03-01, co-optimizes four products with energy: TMSR, TMNSR, TMOR and Energy Imbalance Reserves. Schedules settle as call options on energy at real-time prices — [ISO-NE EMM 2025 report, p.52](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)

#### Scarcity pricing and operating reserve demand curves (ORDCs)
- An ORDC prices reserves according to their reliability value, so that prices rise as reserves thin. Hogan's 2013 paper argues a curve built from first principles improves reliability, supports scarcity pricing and fits within economic dispatch — [Hogan 2013](https://doi.org/10.5547/2160-5890.2.2.4)
- PJM's penalty factor is the value given to deficient reserves and also acts as a price cap above which reserves are not procured through clearing. Step 1 is $850/MWh at the Reliability Requirement; step 2 is $300/MWh out to the requirement plus 190 MW plus additional reserves — [PJM Manual 11, pp.124-125](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)

| Market | Shortage mechanism | Level (date of source) |
|---|---|---|
| PJM | Stepped ORDC plus capacity Performance Assessment Intervals | $850 and $300 steps; synchronized reserve price capped at $1,700 — [M11, pp.125, 135](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf); $3,700/MWh administrative cap on LMP in 2025 — [IMM 2025 SOM, p.28](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf) |
| MISO | 10-minute reserve curves and emergency pricing, reformed September 2025 | Value of lost load $35,000/MWh, capped at $10,000/MWh for deep shortages — [IMM 2025 SOM, p.10](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf); go-live date — [IMM Winter 2026, p.5](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf) |
| ERCOT | Ancillary Service Demand Curves (ASDCs) replaced the ORDC adder on 2025-12-05 | System-wide offer cap $5,000/MWh, reduced to $2,000 if peaker net margin exceeds 3× CONE ($315/kW-yr) — [IMM 2025 SOM, p.125](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| ISO-NE | Reserve constraint penalty factors plus Pay-for-Performance | RCPFs of $50 (10-min spin), $1,500 (10-min), $1,000 (30-min minimum), $250 (zonal) — [2025 primer, p.54](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf); PFP rate $9,337/MWh from June 2025 — [EMM 2025, p.9](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf) |
| NYISO | Operating reserve demand curves | $750 to $3,000/MWh during deep reserve shortages, versus over $10,000/MWh for sales into ISO-NE and over $4,000/MWh into PJM including PFP effects — [NYISO MMU 2025 SOM, p.193](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf) |
| SPP | Scarcity demand curves, ramp and uncertainty products | Ramp is pre-positioned if cheaper than the ramp-scarcity curve price — [SPP MMU 2025 SOM, p.109](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf); curve dollar levels not extracted |
| CAISO | Not confirmed | See Gaps |

#### Offer caps
- FERC Order 831 (2016) caps each resource's incremental energy offer at the higher of $1,000/MWh or its verified cost-based offer, and caps verified cost-based offers at $2,000/MWh when calculating LMPs — [Order 831, Federal Register](https://www.govinfo.gov/content/pkg/FR-2016-12-05/html/2016-28320.htm)
- The two numbers do different jobs. $1,000 is a soft cap on offers. $2,000 is a hard cap on what can set LMP, not on cost recovery: a resource may still submit a higher cost-based offer, and if dispatched with verified costs above $2,000/MWh it is eligible for a make-whole payment. Potomac Economics argued in that rulemaking for barring recovery above $2,000 too; FERC did not adopt that — [Order 831, Federal Register](https://www.govinfo.gov/content/pkg/FR-2016-12-05/html/2016-28320.htm)
- Shortage adders sit on top of the offer cap. PJM's IMM recommends limiting the sum of violated reserve shadow prices in LMP to $1,700/MWh, which with the $2,000 offer cap reproduces the $3,700 ceiling — [PJM IMM Q2 2026 SOM §1, p.36](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)

#### Virtual bidding
- Virtuals are financial positions with no physical generation or load. PJM's forms are increment offers, decrement bids and Up-to Congestion (UTC) transactions — [PJM IMM 2025 SOM §3, p.3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf). UTC bids are limited to between -$50 and $50/MWh — [PJM Manual 11, p.26](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)
- A virtual buys or sells at day-ahead and closes at real-time, so it profits from predictable DA-RT differences. Unprofitable virtuals can be used to move day-ahead prices in favor of related positions such as FTRs, which is cross-product manipulation — [Lo Prete et al.](https://doi.org/10.1109/TPWRS.2018.2875624)

#### Uplift
- Uplift pays resources so that following operator instructions does not produce a loss. PJM's forms include operating reserve credits, lost opportunity cost credits, reactive services, synchronous condensing and black start — [PJM IMM Q2 2026 SOM §4, p.1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf)
- Each RTO has its own label: NCPC in ISO-NE, BPCG in NYISO, RSG and DAMAP in MISO, make-whole payments and revenue neutrality uplift in SPP — [ISO-NE EMM 2025, pp.18, 24](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf); [MISO IMM 2025 SOM, p.13](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf); [SPP MMU 2025 SOM, p.19](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)
- MISO's monitor gives the reason to watch uplift: it is hard to forecast and hedge, and it generally reveals where market prices fail to capture system requirements — [MISO IMM 2025 SOM, p.13](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)
- Order 844 (2018) requires monthly public reporting of uplift by zone and by resource and of operator-initiated commitments, and requires transmission constraint penalty factors to be in tariffs. FERC withdrew its proposal to change real-time uplift allocation — [Order 844, Federal Register](https://www.govinfo.gov/content/pkg/FR-2018-04-25/html/2018-08609.htm)

#### Market power mitigation
- PJM uses a structural trigger. The three pivotal supplier (TPS) test identifies local market power and offer caps failing units to competitive offers — [PJM IMM Q2 2026 SOM §1, p.11](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf). Parameter limits apply to units failing TPS and to all units during hot and cold weather alerts — [PJM IMM 2025 SOM, p.30](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf)
- ISO-NE uses structure, conduct and impact tests. Its general threshold energy mitigation applies to pivotal suppliers, with a conduct threshold of the minimum of $100/MWh and 300% and an impact threshold of the minimum of $100/MWh and 200% — [ISO-NE IMM Market Primer, p.80](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf)
- ERCOT uses local mitigation plus Voluntary Mitigation Plans; at end-2025 only Luminant's plan remained. Its monitor wants a system-level mitigation provision given load growth — [ERCOT IMM 2025 SOM, p.135](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- Monitors prefer pivotal tests to concentration measures because concentration ignores load and reserve obligations — [ERCOT IMM 2025 SOM, p.136](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)

#### Congestion rights
- Congestion revenue is the difference between what load pays and generators receive; FTRs were included in PJM's design to offset congestion costs paid by load — [PJM IMM 2025 SOM §13, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec13.pdf)
- ERCOT's equivalent is the CRR, sold through a series of auctions — [ERCOT IMM 2025 SOM, p.12](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)

#### Independent market monitors
- Order 719 (2008) requires RTOs to give monitors access to data, resources and personnel, requires the monitor (or the external monitor in a hybrid structure) to report directly to the board, and sets functions including identifying ineffective rules and reporting on market performance. It also changed the monitor's role in tariff administration and mitigation — [Order 719, Federal Register](https://www.govinfo.gov/content/pkg/FR-2008-10-28/html/E8-25246.htm)
- Monitors file with FERC at the same time as with the RTO — [ISO-NE IMM 2025 AMR, p.3](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf)
- Structures differ. Monitoring Analytics monitors PJM — [PJM IMM 2025 SOM, p.3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf). Potomac Economics monitors ERCOT, reporting to the PUCT — [Potomac ERCOT page](https://www.potomaceconomics.com/markets-monitored/ercot/) and [ERCOT IMM 2025 SOM, p.11](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). Potomac is also monitor for [MISO](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf) and [NYISO](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf) and is the External Market Monitor for ISO-NE alongside an Internal Market Monitor — [EMM comments, p.1](https://www.potomaceconomics.com/wp-content/uploads/2026/08/EMM-Comments-on-DAAS-Reforms_8-06-2026.pdf)

#### Worked numeric example (constructed for these notes; not market data; arithmetic checked by script)
Rules applied come from the sources above. All figures are hypothetical.

**A. Day-ahead, two nodes.** Generator G1 at node A offers $25/MWh. Generator G2 at node B offers $60/MWh. Load of 800 MW sits at B. The A→B line limit is 500 MW.
- Dispatch: G1 500 MW, G2 300 MW. LMP_A = $25; LMP_B = $60. The next MW at A cannot reach B, and the next MW at B must come from G2.
- Load pays 800 × $60 = $48,000. Generators receive 500 × $25 + 300 × $60 = $30,500.
- The $17,500 difference is congestion rent, equal to the $35 spread × 500 MW flow.
- A 500 MW A→B FTR pays 500 × $35 = $17,500. If load holds it, net cost is $30,500, which is exactly production cost.

**B. Real-time, two-settlement, derate.** Load comes in at 850 MW, the line is derated to 450 MW, and G3 at B ($90/MWh) is needed for 50 MW. RT LMP_B = $90; RT LMP_A = $25; G2 runs at 350 MW.

| Party | Day-ahead | RT deviation | Total |
|---|---|---|---|
| Load | -800 × $60 = -$48,000 | -50 × $90 = -$4,500 | -$52,500 ($61.76/MWh) |
| G1 | +500 × $25 = +$12,500 | -50 × $25 = -$1,250 | +$11,250 |
| G2 | +300 × $60 = +$18,000 | +50 × $90 = +$4,500 | +$22,500 |
| G3 | $0 | +50 × $90 = +$4,500 | +$4,500 |

- The participants' settlements net to -$14,250, so the RTO holds $14,250, not the $17,500 the FTR is owed. The $3,250 gap is negative balancing congestion, created in this example by the post-day-ahead derate. PJM reported real balancing congestion of the same sign, -$389.3 million in H1 2026, though its causes were not decomposed here — [PJM IMM Q2 2026 SOM §1, p.83](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- A 50 MW decrement bid at B clearing at $60 and closing at $90 earns 50 × $30 = $1,500 gross, before uplift charges. Competition among such bids is what pushes the DA price toward expected RT.

**C. Co-optimization and scarcity.** U1: 500 MW, $30/MWh energy, up to 100 MW reserve. U2: 200 MW, $50/MWh energy, up to 50 MW reserve. Reserve requirement 100 MW; shortage penalty $850/MWh.

| Load | U1 energy / reserve | U2 energy / reserve | Short | LMP | Reserve price |
|---|---|---|---|---|---|
| 500 MW | 450 / 50 | 50 / 50 | 0 | $50 | $20 |
| 600 MW | 450 / 50 | 150 / 50 | 0 | $880 | $850 |
| 640 MW | 490 / 10 | 150 / 50 | 40 | $880 | $850 |

- At 500 MW the $20 reserve price is pure opportunity cost: moving 1 MW of reserve onto U1 forces 1 MW of energy from $30 U1 to $50 U2.
- At 600 MW supply is exactly exhausted, so the next MW of energy comes out of reserves. LMP becomes marginal energy cost plus the reserve shadow price, $30 + $850 = $880.
- This is why a reserve demand curve moves the energy price, and why a pre-RTC ERCOT-style fixed reserve hold could not make this trade.

**D. Uplift.** A combustion turbine with a $10,000 start cost runs 100 MW for four hours at an $80/MWh offer while LMP is $70. Revenue is $28,000; as-offered cost is $42,000; make-whole is $14,000, recovered from other participants as uplift.

#### History (context only, not current status)
- Spot pricing over space and time traces to Bohn, Caramanis and Schweppe (1984) — [Bohn et al.](https://doi.org/10.2307/2555444); contract networks and financial transmission rights trace to Hogan (1992) — [Hogan 1992](https://doi.org/10.1007/BF00133621)
- PJM's timeline: day-ahead energy and regulation 2000-06-01; synchronized reserve 2002-12-01; ARR and annual FTR auction 2003-06-01; RPM capacity market 2007-06-01 — [PJM IMM 2025 SOM, p.13](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf)
- FERC's price formation docket dates to 2014 — [FERC notice, Federal Register](https://www.govinfo.gov/content/pkg/FR-2014-06-25/html/2014-14845.htm)
- California 2000 remains the reference case for market power: in summer 2000, 59% of the $6.94 billion increase in wholesale expenditures over summer 1999 was attributed to market power — [Borenstein, Bushnell and Wolak 2002](https://doi.org/10.1257/000282802762024557)
- PJM implemented fast-start pricing on 2021-09-01 — [PJM IMM Q2 2026 SOM §1, p.38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)

### Inferences
- The most useful single mental model is that LMP is a shadow price from an optimization. Anything entering that optimization, whether a fuel cost, a line limit, a reserve requirement or a penalty factor, can move the price. The PJM data in Question 3 shows parameters can now matter as much as fuel.
- Example B shows why FTR "hedges" fail exactly when operators cut limits after day-ahead. Who absorbs the shortfall differs by RTO tariff.
- The $1,000 / $2,000 / $3,700 / $5,000 / $10,000 ladder reflects different things being capped (offers, price-setting offers, price with adders, system-wide offers, and curve maximums). Comparing them as one "price cap" misleads.

### Gaps
- CAISO mechanics (its bid cap implementation, scarcity reserve demand curve, convergence bid rules, local market power test, bid cost recovery) could not be sourced because caiso.com did not resolve and the DMM 2025 annual report was unreachable.
- NYISO tariff-level mechanics were sourced only through its monitor, since nyiso.com did not resolve.
- RTO-by-RTO day-ahead timelines other than PJM's were not extracted.
- SPP's scarcity curve dollar values were not extracted.

## 2. Who are the players, what are their incentives, and who pays whom?

### Takeaway
Load pays almost everything, through LSEs, and most of it is energy; the surprise of 2025-26 is how quickly capacity and congestion grew. Generators want high, volatile, uncapped prices and clear revenue; LSEs and states want hedgeable, low all-in cost; financial traders supply convergence and hold most FTRs; RTOs want reliability first and carry the operator-discretion risk; monitors police all of them and often fight the RTOs in public.

### Cited Findings

#### Scale of the money (dated)
- PJM gross billings were $80.49 billion in 2025, up 55.7% from $51.71 billion in 2024 — [PJM IMM 2025 SOM, p.12](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf)
- PJM's total cost of wholesale power was $82.67/MWh in 2025 versus $55.52 in 2024. Energy added $16.69, capacity $9.48 and transmission $0.80 of the $27.15 increase — [PJM IMM 2025 SOM, p.10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf)
- PJM H1 2026 total cost was $114.50/MWh versus $76.16 in H1 2025 (+50.3%): energy $72.68 (63.5%), capacity $19.61 (17.1%), transmission $19.88 (17.4%) — [PJM IMM Q2 2026 SOM §1, p.5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- ISO-NE wholesale costs for 2025 were $15.0 billion (+47.6%): energy $9.9 billion, Regional Network Load $3.6 billion, capacity $1.2 billion, ancillary services $0.2 billion, NCPC $0.04 billion — [ISO-NE IMM 2025 AMR, p.13](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf)
- US grid congestion costs are estimated at over $17 billion for 2025, up from $12 billion in 2024; RTO data scaled nationally by peak load — [Grid Strategies, p.3](https://gridstrategiesllc.com/wp-content/uploads/Transmission-Congestion-for-2025-Final.pdf)

#### Who pays whom
| Flow | Payer → payee | Latest dated figure |
|---|---|---|
| Energy (DA and RT) | LSEs and load → generators, via the RTO | PJM real-time load cost $41.1B in 2025 — [IMM, p.37](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf); $29.3B in H1 2026 — [IMM, p.38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf) |
| Congestion | Load pays more than generators receive; the difference funds FTR/ARR holders | PJM $3.17B in 2025 (+80.9%) — [IMM, p.85](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf); $3.54B in H1 2026 alone — [IMM, p.83](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf) |
| Uplift | Charged to participant groups by credit type → resources | PJM $764.8M in 2025 (+183.4%) — [IMM, p.39](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf); $1,132.5M in H1 2026 — [IMM, p.40](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf) |
| Ancillary services | Load → reserve and regulation providers | ERCOT $0.39/MWh of load in 2025 (-60%) — [IMM, p.25](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| Capacity | LSEs → capacity sellers | PJM RPM charges $14.9B for 2025/26 — [IMM, p.45](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf); $16.4B for 2028/29 — [Utility Dive, July 2026](https://www.utilitydive.com/news/pjm-capacity-auction-price-cap-reserve-shortfall/825282/) |
| Virtuals | Zero-sum against DA/RT spread, less fees and uplift | SPP gross $261M, net $123.3M in 2025 — [MMU, p.79](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf) |

- ARRs and self-scheduled FTRs offset 55.7% of congestion in the 2025/26 planning period, which PJM's IMM says falls short of returning congestion revenue to load — [PJM IMM Q2 2026 SOM §1, p.84](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- Financial participants hold 89.1% of current PJM FTRs — [PJM IMM 2025 SOM §13, p.5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec13.pdf)
- PJM's IMM says including data center load in the capacity market raised H1 2026 total wholesale cost by $11.11/MWh (9.7%), from $103.40 to $114.50, before any energy or transmission effect — [PJM IMM Q2 2026 SOM §1, p.5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf). It adds that data center growth puts upward pressure on energy prices and that it is difficult to shield customers from that effect — [same report, p.37](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)

#### From wholesale to the retail bill
- Across 2016-2025 ISO-NE market prices averaged 30% of the New England residential rate, and IOU default-service supply 44% — [ISO-NE EMM 2025, p.33](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)
- New England default-service rates were 16% above forward energy and capacity prices in 2016-2025 and 26% above in 2023-2025, after adjustments, likely reflecting supplier risk premiums and tightly prescribed RFPs — [ISO-NE EMM 2025, p.33](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)

#### Incentives by player
- **Generators (IPPs and utilities), on energy:** in a single-price auction a supplier can raise profit on the rest of its portfolio by withholding, and because forward prices track spot prices, higher real-time prices can also lift its bilateral profits — [ERCOT IMM 2025 SOM, p.139](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- **Generators, on capacity:** POWER reports independent power producers and demand-response providers focused on what the collar costs the supply side, while equity research called the outcome "managed" — [POWER, July 2026](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/)
- **Vertically integrated LSEs:** Mon Power complained to FERC that PJM's actions during Winter Storm Fern cost its customers $145 million — [RTO Insider summary, 2026-10-07](https://www.rtoinsider.com/147656-mon-power-complains-pjm-conservative-operations-cost-145m/)
- **Wind suppliers:** they under-schedule day-ahead by roughly 1,300 MW in MISO, which may reflect contracts and RSG exposure; virtual supply partly fills that gap — [MISO IMM 2025 SOM, p.14](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)
- **Financial traders:** MISO's financial participants earned $0.66/MWh on virtuals versus $0.06/MWh for physical participants, who may be hedging — [MISO IMM 2025 SOM, p.62](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)
- **Data centers:** PJM's Reliability Backstop Procurement is designed to allocate new-capacity costs to the Large Loads driving them — [PJM Inside Lines, 2026-10-29](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/). PJM's IMM says data center loads should "pay their own costs and cover their own risks" — [PJM IMM Q2 2026 SOM §1, p.5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- **Governors and states:** Pennsylvania's governor credits the cap with $18.2 billion saved to date and about $45 billion across four auctions, on the governor's own arithmetic — [POWER, July 2026](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/). The January 2026 principles came from PJM's 13-state governors and the White House National Energy Dominance Council — [PJM Inside Lines](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/)
- **Federal government:** FERC issued show-cause orders to all six jurisdictional RTOs/ISOs on large-load integration on 2026-06-18 — [McGuireWoods alert](https://www.mcguirewoods.com/client-resources/alerts/2026/6/ferc-issues-section-206-show-cause-orders-directing-all-six-rtos-isos-to-justify-or-reform-large-load-integration-rules/). DOE has used Federal Power Act 202(c) orders to keep plants running — [RTO Insider, October 2026](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/)
- **Regulators by jurisdiction:** FERC oversees RTOs other than ERCOT — [RFF explainer](https://www.rff.org/publications/explainers/us-electricity-markets-101/); the PUCT regulates ERCOT — [Potomac ERCOT page](https://www.potomaceconomics.com/markets-monitored/ercot/)

### Inferences
- Uplift is the smallest headline flow and congestion and capacity the fastest-moving, so a newcomer tracking only LMP misses the 2025-26 story.
- RTOs face asymmetric incentives: load shed is catastrophic for them, while over-commitment shows up as socialized uplift. That asymmetry explains why conservative operations recur and why the fights over them are about allocation as much as reliability.
- Potomac Economics monitoring four of the seven major markets gives its cross-market comparisons unusual weight and also concentrates a large share of US market oversight in one firm.

### Gaps
- Company filings (Constellation, Vistra, Talen, NRG) were not reviewed, so hedging ratios and spot exposure by generator are not covered here.
- No current share data by participant type for virtual volume was found outside MISO.
- Capacity money flows are left to adjacent notes.

## 3. What changed between 2024 and November 2026? Latest figures, rulings, auction results, prices and policy status

### Takeaway
Three things changed the picture. Gas, capacity prices and load growth pushed 2025 total or all-in costs up about 48-67% in PJM, ISO-NE and MISO (versus about 14% in ERCOT and SPP), and Winter Storm Fern pushed PJM far higher in H1 2026, when transmission penalty factors became the largest single driver of its real-time LMP increase. Design moved materially: ERCOT finally co-optimized in real time on 2025-12-05, MISO raised shortage pricing to $10,000/MWh, ISO-NE launched and then patched DA A/S, and the West split between EDAM and Markets+. Policy attention shifted from price formation toward large loads, backstops and federal emergency orders, and a D.C. Circuit panel vacated DOE's original Campbell order on 2026-09-11.

### Cited Findings

#### Current status: prices and costs (dated)
| Market | Period | Energy price | All-in or total | Gas | Source |
|---|---|---|---|---|---|
| PJM | 2025 | RT load-weighted $50.73 (+50.4%); DA $50.70 (+50.0%) | $82.67/MWh, includes transmission | Fuel components drove 58.5% of RT increase | [IMM vol. 1, pp.10, 28](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf) |
| PJM | H1 2026 | RT $72.54 vs $51.75 (+40.2%); DA $74.25 vs $49.72 | $114.50/MWh | Fuel 34.9% of RT increase | [IMM §1, pp.5, 29](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf) |
| MISO | 2025 | Energy +43% | About $53/MWh, +67% | Henry Hub +58% | [IMM, pp.7, 30](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf) |
| ERCOT | 2025 | $36.94 average; West zone $41.59 | $38/MWh, +13.8% from about $34 | +61% | [IMM, pp.23, 25](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| SPP | 2025 | DA $34.40 (+13%); RT $32.78 (+16%) | $33.85/MWh, +14% | PEPL $2.97 (+50%) | [MMU, pp.14, 157](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf) |
| ISO-NE | 2025 | Energy cost $9.9B (+76.7%) | $15.0B (+47.6%) | $6.27/MMBtu (+105%) | [IMM AMR, pp.12-13](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf) |
| NYISO | 2025 | +66% to +79% by location | Not extracted | +60% to +112% | [MMU, p.9](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf) |

*Definitions differ: PJM's total includes transmission, MISO's all-in includes capacity, and ERCOT has no capacity market. Do not rank markets from this table.*

- EIA's October 2026 STEO forecasts wholesale prices averaging $52/MWh across 11 hubs in 2026, 11% above 2025, then $49/MWh in 2027. PJM rises 41% and Mid-Columbia falls 23%, while most hubs are similar to 2025. CAISO prices are at "historic lows" in 2026 and forecast up 19% to $30/MWh in 2027. Inputs were finalized 2026-10-01 — [EIA STEO, October 2026, pp.4, 11](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)
- Henry Hub averaged $7.72/MMBtu in January 2026, and EIA forecasts $3.16 for 2027 — [EIA STEO, October 2026, p.10](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)

#### Current status: PJM's H1 2026 price anatomy (the key development)
- Of the $20.79/MWh rise in H1 RT LMP, the transmission constraint penalty factor component was $9.43 (45.3%), fuel $7.26 (34.9%), markup and adders $1.82 (8.8%), emissions $1.06 (5.1%), and scarcity -$1.24 (-6.0%) — [PJM IMM Q2 2026 SOM §1, p.29](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- Penalty factors contributed $14.75/MWh, or $6.0 billion of the $29.3 billion real-time load cost, more than five times energy uplift. The prior-year figure for full 2025 was $5.65/MWh, or $4.58 billion of $41.1 billion — [PJM IMM Q2 2026 SOM §1, p.38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf); [PJM IMM 2025 SOM, p.37](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf)
- The IMM attributes this to PJM reducing line limits in SCED below actual limits. Most of the cost occurred during Fern, and a majority of real-time violations resulted from PJM reducing the line rating, on constraints including Bedington-Black Oak and BC/PEPCO Doubles — [PJM IMM Q2 2026 SOM §3, p.13](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)
- Estimated fast-start pricing impact was $2.2 billion in H1 2026, on the IMM's method of PLMP minus DLMP times real-time load — [PJM IMM Q2 2026 SOM §3, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf). Fuel in fast-start CT no-load offers during Fern drove most of the difference — [§1, p.38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- Total congestion was $3,539.7 million in H1 2026 versus $1,264.7 million (+179.9%), ranging from $171.4 million in March to $1,205.7 million in January. Day-ahead was $3,929.0 million and balancing -$389.3 million — [PJM IMM Q2 2026 SOM §1, p.83](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- There were 102 shortage-priced intervals on 23 days in H1 2026, 40 in the cold weather including Fern. In 2,330 intervals at least one SCED solution showed a shortage — [PJM IMM Q2 2026 SOM §1, p.29](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf). In full-year 2025 there were 147 intervals on 28 days, 79 in the June heatwave — [PJM IMM 2025 SOM §3, p.4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf)
- The IMM still rates the energy market competitive in H1 2026 — [PJM IMM Q2 2026 SOM §1, p.40](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- 2025 peak load was 156,256 MW on June 23, when the peak-hour real-time LMP was $273.39 versus $33.90 on the 2024 peak — [PJM IMM 2025 SOM §3, pp.3, 21](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf). The H1 2026 peak was 146,175 MW on June 30 — [PJM IMM Q2 2026 SOM §1, p.28](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)

#### Current status: Winter Storm Fern (January 2026)
- MISO: gas above $66/MMBtu in the Midwest; multiple generators' marginal costs exceeded the $2,000/MWh hard cap and the IMM provided reference adjustments; mitigation was five times more frequent in January than any month of the past five years; winter energy prices rose 48%; total uplift was similar to Winter Storm Uri — [MISO IMM Winter 2026, p.2](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)
- MISO winter guarantee payments: real-time RSG $88.6 million, day-ahead RSG $31.3 million, DAMAP $54.1 million; real-time congestion above $925 million (+62%), day-ahead almost $700 million — [MISO IMM Winter 2026, pp.3-4](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)
- MISO conservative operations contributed to $130 million in uplift, with $41 million estimated avoidable. Emergency pricing raised MISO South prices to nearly $1,200/MWh though the emergency was limited to the Midwest, causing over $16 million of DAMAP on January 24 — [MISO IMM Winter 2026, p.8](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)
- Only 67% of the 7.7 GW of Load Modifying Resources cleared in MISO's Midwest for winter were available — [MISO IMM Winter 2026, p.9](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)
- PJM: IMM says conservative commitment ahead of the day-ahead market raised uplift but that the results "vindicated PJM's strategy" compared with relying on PAI incentives as in Elliott — [PJM IMM Q2 2026 SOM §4, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf)
- NYISO: its MMU is investigating fuel costs during the cold snap that led to about $80 million in uplift (headline-level) — [RTO Insider summary, 2026-08-03](https://www.rtoinsider.com/137920-nyiso-monitor-investigating-potential-market-manipulation-during-fern/)
- ERCOT: Fern ran January 21-27 in the IMM's dating; 42% of all RUC commitments from December 5 through February fell in that week — [ERCOT IMM 2025 SOM, p.168](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- National gas production fell about 10 Bcf/d during Fern, per PJM as cited by a Niskanen Center and Grid Strategies review, which also found fossil units accounted for most generator outages. The review advocates for transmission and resource diversification, so treat its framing accordingly — [Niskanen and Grid Strategies, March 2026, pp.2, 5](https://www.niskanencenter.org/wp-content/uploads/2026/03/Niskanen-Grid-Strategies-Fern-Report.pdf)

#### Current status: ERCOT after RTC+B
- RTC went live 2025-12-05. Day-ahead AS awards became financial positions, and virtual AS trading began 2025-12-06 — [ERCOT IMM 2025 SOM, pp.160-162](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- Monitor's early verdict (data through February 2026): operating largely as expected without major dysfunctions, but with issues in ASDC formulation and duration constraints, particularly for Non-Spin — [ERCOT IMM 2025 SOM, p.160](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- RUC commitments fell 80% versus the same period a year earlier — [ERCOT IMM 2025 SOM, p.168](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). More than 10% of total AS awards commonly shift across resources within a single SCED interval — [p.164](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- ERCOT procured nearly 1,400 MW of Non-Spin above plan on average from December 5 to February — [ERCOT IMM 2025 SOM, p.166](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- The ORDC adder series has ended: energy prices now natively include shortage value via co-optimization, and no explicit adder is produced — [ERCOT IMM Quarterly Report Q3 FY2026, p.4](https://www.potomaceconomics.com/wp-content/uploads/2026/07/FY2025-26-Q3-IMM_Quarterly_Market_Report.pdf)
- Vendor analysis comparing December-June, excluding Fern: hub-average SCED fell from $30.20 to $26.69 (-11.6%) and DAM from $30.99 to $26.19 (-15.5%). DART spreads shrank about 50% but flipped negative, and QSEs in virtual AS grew from about 5 to about 18 — [Yes Energy, 2026-07-23](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb)
- A note on the same post (dated 2026-07-23 and evidently updated later) says ERCOT fixed a 60-day DAM disclosure filter on 2026-10-15 that had excluded ECRS and RRS AS-only awards; historical postings will not be revised — [Yes Energy](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb)
- Pre-RTC 2025 baseline: ORDC added just $0.02/MWh, the lowest since 2014, RDPA $0.41/MWh, and AS cost $0.39/MWh of load — [ERCOT IMM 2025 SOM, pp.13, 23, 25](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- Peaker net margin was almost $79/kW in 2025 (-21%). A Houston CT could expect about $59/kW-yr and a West zone CT up to $177/kW-yr, against a planning CONE of $140/kW-yr approved in 2024 — [ERCOT IMM 2025 SOM, p.119](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- PRC was below 6,500 MW for only 102 hours in 2025 — [ERCOT IMM 2025 SOM, p.47](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- Governor Abbott has imposed what RTO Insider calls a de facto moratorium on data center interconnections (2026-09-23) after ERCOT began Batch Zero with 205 GW of load (2026-08-03) — [RTO Insider, September](https://www.rtoinsider.com/146155-abbott-puts-halt-more-approvals-large-loads/); [RTO Insider, August](https://www.rtoinsider.com/138215-ercot-begins-batch-zero-process-with-205-gw-of-load/)

#### Current status: MISO
- Shortage pricing reforms took effect in September 2025 — [MISO IMM Winter 2026, p.5](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf). Winter 2026 saw two $10,000/MWh shortage intervals. On 2026-02-26 a sharp evening ramp plus a forced outage and derate of two coal units produced an energy shortage that MISO's look-ahead commitment did not perceive — [same report, p.5](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)
- 2025: shortage intervals doubled to 70, shortage pricing rose 67%, uplift component was $0.07/MWh, and the capacity component rose 462% on the sloped demand curve — [MISO IMM 2025 SOM, p.30](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf). Real-time congestion was $2.2 billion (+23%) — [p.8](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)
- Spring 2026: energy prices fell 9% with gas down 17-21%, there were 187 intervals of negative system-wide prices, which rarely occurred before, and 20 shortage intervals versus 11. The evening ramp averaged 15 GW over 3-7 pm — [MISO IMM Spring 2026, pp.2, 7](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2026-IMM-Quarterly-Report-Spring.pdf)
- MISO South had two spring 2025 load-shed events — [MISO IMM 2025 SOM, p.9](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)
- MISO reported two grid emergencies in September 2026, citing TLRs from neighbors and binding constraints (summary-level) — [RTO Insider, 2026-10-02](https://www.rtoinsider.com/147265-miso-rounds-out-sept-with-2-emergencies-cites-constraints-tlrs/)
- FERC approved new penalties to ensure MISO demand response shows up when called — [RTO Insider summary, 2026-10-26](https://www.rtoinsider.com/149777-ferc-approves-new-rules-penalties-demand-response-miso/)

#### Current status: ISO-NE and NYISO
- DA A/S cost $974 million in its first year on the IMM's estimate, 9% above the prior market. About 75% of the increment came from fundamentals and 25% from participation and offers — [ISO-NE EMM 2025, p.12](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)
- ISO-NE filed reforms on 2026-07-16 (ER26-3176), including setting the Forecast Energy Requirement on forecast rather than day-ahead scheduled intermittent output, and the EMM supported them — [EMM comments, 2026-08-06, pp.1-2](https://www.potomaceconomics.com/wp-content/uploads/2026/08/EMM-Comments-on-DAAS-Reforms_8-06-2026.pdf). FERC approved changes (headline-level) — [RTO Insider, 2026-09-15](https://www.rtoinsider.com/143651-ferc-approves-changes-iso-ne-day-ahead-ancillary-services/)
- ISO-NE announced another reduction of its non-performance factor, which lowers operating reserve requirements — [RTO Insider summary, 2026-10-20](https://www.rtoinsider.com/149076-iso-ne-further-reduction-non-performance-factor/)
- NYISO plans Long Island reserve constraint pricing for 2028 with Dynamic Reserves — [NYISO MMU 2025 SOM, p.192](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)

#### Current status: SPP and the West
- SPP's Integrated Marketplace expanded into the Western Interconnection on 2026-04-01, adding the WACM and WAUW balancing authorities as a West BAA separated from the East by DC ties — [SPP MMU 2025 SOM, p.40](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf). Its MMU reported on EEAs issued for that West BAA on three summer days — [RTO Insider summary, 2026-10-28](https://www.rtoinsider.com/150020-report-examines-spp-energy-alerts-in-western-baa/)
- Markets+ is in Phase Two implementation targeting an October 2027 go-live — [SPP Markets+ page, undated](https://www.spp.org/western-services/marketsplus/)
- PacifiCorp said EDAM was working well "six months in", with many operational kinks resolved — [RTO Insider summary, 2026-10-22](https://www.rtoinsider.com/148953-edam-market-is-working-pacificorp-pge/)
- BPA plans to issue its draft day-ahead market decision "early in the new year" — [BPA project page, read 2026-12-28](https://www.bpa.gov/learn-and-participate/projects/day-ahead-market). Corrected 2026-12-28: on 2026-11-19 BPA still planned the draft for early December 2026 and the final decision for the end of February 2027, and no new date for the final was found — [BPA workshop, p.19](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/11192026-day-ahead-markets-workshop-bpa-presentation.pdf). A split 9th Circuit panel rejected a nonprofits' suit over BPA's Markets+ decision — [RTO Insider summary, 2026-10-23](https://www.rtoinsider.com/149626-9th-circ-denies-enviros-bid-to-reverse-bpas-dam-decision/), which observers said opens the door for BPA to join EDAM — [RTO Insider headline, 2026-10-27](https://www.rtoinsider.com/149907-9th-circuit-decision-opens-door-bpa-join-edam-stakeholders-say/)
- The Regional Organization for Western Energy (ROWE) has chosen a board chair and is preparing to assume governance over CAISO's energy markets — [RTO Insider, 2026-10-23](https://www.rtoinsider.com/149235-rowe-elects-board-chair-moves-very-rapidly/)

#### Current status: federal rulings and PJM policy
- 2026-09-11: the D.C. Circuit vacated DOE's initial Campbell order in *Michigan v. DOE*, treating 202(c) as an emergency backstop; related challenges to extensions were held in abeyance — [ArentFox Schiff, 2026-09-16](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid). Indiana plant orders remain in litigation — [RTO Insider, October 2026](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/)
- 2026-06-18: FERC show-cause orders on large and co-located load to all six RTOs/ISOs — [McGuireWoods](https://www.mcguirewoods.com/client-resources/alerts/2026/6/ferc-issues-section-206-show-cause-orders-directing-all-six-rtos-isos-to-justify-or-reform-large-load-integration-rules/)
- 2026-07-14: PJM's 2028/29 BRA cleared at the $325/MW-day cap, about 6.8 GW short of the reliability requirement, for $16.4 billion. Absent the collar it would have cleared at $554.72 and cost about $29.7 billion — [POWER](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/); [Utility Dive](https://www.utilitydive.com/news/pjm-capacity-auction-price-cap-reserve-shortfall/825282/)
- 2026-09-29: FERC largely accepted PJM's Reliability Backstop Procurement (ER26-3380) but suspended execution for five months. On 2026-10-29 PJM announced amendments (filed 2026-11-09, ER27-454) on cost allocation, LSE credit and LSE exit, aiming to start 2027-03-01 — [PJM Inside Lines](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/); [IMM filings list](https://www.monitoringanalytics.com/filings/2026.shtml)
- October 2026: FERC rejected PJM's Interim Resource Adequacy Service (ER26-3515) — [RTO Insider summary, 2026-10-12](https://www.rtoinsider.com/147920-ferc-rejects-pjm-interim-resource-adequacy-service-proposal/); [IMM filings list](https://www.monitoringanalytics.com/filings/2026.shtml)
- 2025-10-01: PJM's regulation redesign took effect. The IMM calls it a significant improvement with implementation issues, and the market failed the TPS test in 91.8% of half-hour intervals in H1 2026 — [PJM IMM 2025 SOM §10, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec10.pdf); [Q2 2026 §10, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)
- PJM stress is now outside peak seasons: hot-weather operations Aug. 31-Sept. 4 and Sept. 15-18 needed Demand Response and DOE orders — [PJM Inside Lines](https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/); PJM issued a Maximum Generation Alert for Oct. 13 — [PJM Inside Lines](https://insidelines.pjm.com/pjm-extends-capacity-advisory-to-oct-14/)
- SPP's price formation revision for load-shed events and emergency imports took effect 2025-04-15 — [SPP MMU 2025 SOM, p.31](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)
- FERC held a technical conference on PJM governance (AD26-7); the IMM filed comments on 2026-07-17 and 2026-08-26 — [IMM filings list](https://www.monitoringanalytics.com/filings/2026.shtml)

#### History within the window (superseded baselines)
- 2024 baselines: PJM RT LMP $33.74 and uplift $269.8 million; ERCOT all-in about $34/MWh; SPP make-whole about $257 million, essentially flat into 2025 — [PJM IMM 2025 SOM, pp.28, 39](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf); [ERCOT IMM, p.25](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf); [SPP MMU, p.19](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)
- January 2025: MISO's Winter Storm Enzo uplift was just $2.6 million, showing how much Fern differed — [MISO IMM 2025 SOM, p.9](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)
- FERC approved the PJM collar in April 2025 for four delivery years, 2026/27 to 2029/30 — [POWER](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/)

### Inferences
- PJM's H1 2026 is the sharpest recent demonstration that administrative inputs can outweigh fuel. The IMM's attribution is one party's accounting and PJM's response was not found, but the size of the component is not in dispute in the documents read.
- Comparing 2025 across markets, ERCOT's muted all-in increase (+13.8% on +61% gas) against MISO's +67% suggests supply surplus and the absence of a capacity price, not market design alone, as the main difference. ERCOT's monitor makes the supply argument itself.
- Yes Energy's price comparisons do not control for gas, load or storage additions, so they do not isolate the RTC effect. ERCOT's IMM attributes low 2025 shortage pricing to surplus supply, which continued into the post-RTC window.
- EIA's +41% for PJM in 2026 is broadly consistent with the IMM's +40.2% for H1, though the two use different windows and price measures.
- EIA's figures imply a 2025 average of about $47/MWh and a 2026 CAISO price of about $25/MWh; those are derived here, not published.

### Gaps
- FERC's 2026 State of the Markets report and FERC orders could not be fetched (ferc.gov returned 403), so FERC actions above rest on RTO, monitor, law-firm and trade-press reports. Order-level reasoning was not read.
- CAISO's DMM 2025 annual report was unreachable, so CAISO all-in cost, bid cost recovery, EDAM price effects and transfer data are absent. EDAM's exact go-live date and PGE's status could not be confirmed; RTO Insider's "six months in" on 2026-10-22 suggests a spring 2026 start.
- PJM's Q3 2026 State of the Market report had not appeared in the listing, so PJM data ends at June 2026. Monitor data for ERCOT and MISO likewise ends with the reports cited (ERCOT July 2026 monthly charts were not machine-readable; MISO through Spring 2026). Summer and early-fall 2026 price outcomes are therefore thin.
- ERCOT report tables and charts extract as garbled characters, so zone-by-zone prices and the DA/RT convergence table (Table A2) could not be read. Quantified post-RTC ancillary cost for 2026 was not found.
- Conflict in source: SPP's MMU gives 2025 revenue neutrality uplift as $290 million, up 78% from $163 million ([pp.15, 19, 156](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)) and also as $360 million, up 40% from $257 million ([p.157](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)). The second may combine other components; not reconciled.
- Likely errors in PJM's Q2 report: it says the 102 shortage intervals were "4.4 percent of all five minute intervals", but 102 of about 52,128 is 0.2%, and 4.4% matches 102 of the 2,330 SCED shortage intervals. It also prints the DA congestion increase as "$2,3562.8 million"; the two endpoints imply $2,362.7 million. Peak load with net exports appears as both 158,889 and 158,789 MW across IMM sections.
- FERC's current membership and chair could not be confirmed from a fetched source; RTO Insider identifies David LaCerte as a sitting Commissioner on 2026-10-26.
- RTO Insider article bodies were paywalled, so Mon Power's complaint arguments and FERC's reasons on IRAS are known only at summary level.

## 4. What are the live disagreements, and what is the strongest evidence on each side?

### Takeaway
The fights have moved from "is LMP right?" to "who controls the parameters?": how much scarcity revenue belongs in energy versus capacity, whether reserve and line-limit choices are prudence or price-raising, whether fast-start repricing is efficient, and whether monitors themselves are sufficiently independent. Potomac and Monitoring Analytics disagree with each other on some of these, so "the monitor says" is not a settled answer.

### Cited Findings

#### 1. How much should shortage pricing pay?
- **For stronger scarcity pricing:** MISO's monitor says shortage pricing provides performance incentives and revenues for flexible resources, reduces reliance on capacity revenues, and that its ORDC reforms are essential — [MISO IMM 2025 SOM, pp.10, 13](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf). NYISO's monitor says its prices are too low to encourage reliability actions and harm NYISO during regional tightness, with capacity demand curve reductions offsetting consumer cost — [NYISO MMU 2025 SOM, p.193](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf). Theory support — [Hogan 2013](https://doi.org/10.5547/2160-5890.2.2.4)
- **Against:** PJM's IMM calls "extreme ORDCs" one of several arbitrary mechanisms for raising prices — [PJM IMM Q2 2026 SOM §1, p.6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf) and argues higher administrative prices reward inflexible units too — [PJM IMM 2025 SOM §3, p.12](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf). ISO-NE's EMM says the PFP framework creates outsized risk from modest shortages and should vary with shortage size, capped at a reasonable VOLL — [ISO-NE EMM 2025, p.9](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)
- **Structural evidence:** Joskow questions whether current designs can give good long-term signals at high renewable shares — [Joskow 2019](https://doi.org/10.1093/oxrep/grz001), while Hogan argues intermittent zero-marginal-cost supply does not change the fundamentals — [Hogan 2022](https://doi.org/10.1007/s40518-021-00200-9), and Brown et al. argue much of the "energy-only breakdown" result is an artefact of modeling inelastic demand — [Brown et al. 2025](https://doi.org/10.1016/j.eneco.2025.108483)

#### 2. Is ERCOT's energy-only signal being suppressed by reserve policy?
- **ERCOT IMM:** the AS Methodology raises requirements to more than double what a reasonable reliability standard needs, including 2 GW with virtually no reliability value, which suppresses investment prices and creates uplift — [ERCOT IMM 2025 SOM, pp.14, 148](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). ASDCs tied to an aggregate ORDC make it "virtually impossible" to produce substantial shortage revenues — [p.20](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- **Counter-evidence on need:** the IMM itself calls low net revenue years normal and says they do not threaten adequacy — [p.119](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf), and pivotal supplier frequency has fallen from over 90% (2022) to 35% (2025) — [p.135](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- ERCOT's own defense of its procurement was not found in the documents read; the monitor credits its move to a probabilistic risk-based 2026 methodology — [p.148](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)

#### 3. Conservative operations: prudence or cost shift?
- **Critics:** MISO's monitor estimates $41 million of avoidable uplift from manually raised uncertainty factors — [MISO IMM Winter 2026, p.8](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf). Mon Power's complaint puts its Fern cost at $145 million — [RTO Insider summary](https://www.rtoinsider.com/147656-mon-power-complains-pjm-conservative-operations-cost-145m/)
- **Defenders:** PJM's IMM says the approach taken for Polar Vortex 2025 and Fern was "better" than relying on PAI and that results vindicated it — [PJM IMM Q2 2026 SOM §4, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf). MISO's monitor also praises raised reserve requirements in Winter Storm Enzo at just $2.6 million uplift — [MISO IMM 2025 SOM, p.9](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)

#### 4. Transmission penalty factors and control limits
- **IMM case:** discretionary reductions of control limits unnecessarily trigger penalty factors. They added $6.0 billion in H1 2026, and the IMM recommends ending the practice — [PJM IMM Q2 2026 SOM §1, p.38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- **Design alternative:** MISO's monitor says a 10-step Transmission Constraint Demand Curve would have managed the September 2025 South emergency at much lower cost — [MISO IMM 2025 SOM, p.9](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)
- **The other side:** PJM's own defense was not found. Manual 11 describes penalty factors as limiting the cost the engine will incur to control a constraint, and permits real-time adjustment for market-to-market constraints — [PJM Manual 11, pp.80-81](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)

#### 5. Fast-start and extended pricing
- **Against:** PJM's IMM says fast-start pricing disconnects pricing from dispatch, cost an estimated $2.2 billion in H1 2026, and creates more reliance on uplift, not less — [PJM IMM Q2 2026 SOM §3, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf); [§4, p.1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf). NYISO's monitor recommends eliminating offline fast-start pricing, because units get schedules they cannot follow — [NYISO MMU 2025 SOM, p.192](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf). ISO-NE's EMM says its logic can overstate prices — [ISO-NE EMM 2025, p.14](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)
- **For:** MISO's monitor says ELMP plays "a key role in achieving efficient price formation" by letting online fast-start peakers and emergency supply set prices; the 2025 effect was $1.58/MWh — [MISO IMM 2025 SOM, p.13](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf). It also recognizes overstatement when large LMR quantities deploy — [same page](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)
- PJM's FERC basis is cited at 173 FERC ¶ 61,244 (2020) — [PJM IMM Q2 2026 SOM §1, p.38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)

#### 6. Are virtuals useful or rent-seeking?
- **Useful:** After California introduced financial trading, day-ahead prices better reflected real-time at all locations, and operating costs and fuel use fell on days when nonconvexities mattered — [Jha and Wolak](https://doi.org/10.1257/pol.20200234). Increased financial trading reduced generators' market power and increased consumer surplus — [Mercadal 2022](https://doi.org/10.1257/mic.20190276). In MISO 2025, 57% of transactions enhanced efficiency — [MISO IMM 2025 SOM, p.63](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)
- **Costly or suspect:** MISO's table also shows profits from unmodeled constraints and loss factors, labeled rent-seeking — [MISO IMM 2025 SOM, p.63](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf). PJM's IMM recommends eliminating UTC bidding at nodes with few physical assets and INC, DEC and UTC bidding at nodes that allow profit from modeling issues — [PJM IMM Q2 2026 SOM §1, p.36](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf). With market power, full arbitrage is not necessarily welfare-enhancing, though this evidence is from the Iberian market — [Ito and Reguant 2016](https://doi.org/10.1257/aer.20141529)
- **Uplift allocation:** ISO-NE's EMM says over-allocating NCPC to deviations suppresses virtual activity (about 11% of load, versus 14-31% elsewhere) and that the 2023-25 charge rate fell from $0.83 to $0.63/MWh — [ISO-NE EMM 2025, p.24](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf). The same table shows MISO at $0.16 and NYISO under $0.10 for 2025

| 2025 | Virtual load % / avg profit | Virtual supply % / avg profit | Uplift rate |
|---|---|---|---|
| ISO-NE | 4.5% / -$3.19 | 8.0% / $2.67 | $0.63 |
| NYISO | 6.1% / $3.39 | 7.7% / $1.25 | < $0.10 |
| MISO | 15.5% / -$0.30 | 15.5% / $1.49 | $0.16 |

Source: [ISO-NE EMM 2025, Table 2, p.24](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)

#### 7. Mitigation: too little or too much?
- **Too little:** three suppliers were jointly pivotal on 95.3% of PJM day-ahead days in 2025, versus 49.5% in 2024, with no aggregate mitigation rule — [PJM IMM 2025 SOM §3, pp.1, 4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf). ISO-NE's pivotal frequencies have risen since 2022 — [EMM 2025, p.12](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf). ERCOT's monitor warns load growth may expose system-level pricing — [ERCOT IMM 2025 SOM, p.135](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- **Too much, or no visible harm:** PJM's unadjusted real-time markup component was -$0.16/MWh in 2025 — [PJM IMM 2025 SOM, p.30](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf). MISO's price-cost markup was -1% — [MISO IMM 2025 SOM, p.10](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf). ISO-NE's EMM finds DA A/S mitigation more frequent than expected, often at low to moderate load — [EMM 2025, p.12](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)
- **Caps under fuel stress:** Fern's marginal costs above $2,000/MWh in MISO tested the Order 831 hard cap — [MISO IMM Winter 2026, p.2](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)

#### 8. Did ISO-NE's DA A/S cost consumers?
- **IMM:** $974 million, a 9% rise, with a quarter from participation and offers — [ISO-NE EMM 2025, p.12](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)
- **EMM:** says the IMM over-states the consumer effect, since DA A/S revenue enters the net CONE offset and lowers capacity prices, and calls the market "highly beneficial" overall while supporting the reforms — [EMM comments, p.2](https://www.potomaceconomics.com/wp-content/uploads/2026/08/EMM-Comments-on-DAAS-Reforms_8-06-2026.pdf); [EMM 2025, p.12](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)

#### 9. West: one market or two?
- Aurora found seams best practices could save up to $840 million per year across the West in one scenario — [RTO Insider summary, 2026-10-08](https://www.rtoinsider.com/147728-new-aurora-report-analyzes-western-seams-impacts/)
- BPA and SPP call Markets+ the "proven path" — [RTO Insider headline, 2026-10-14](https://www.rtoinsider.com/148398-markets-is-proven-path-for-west-bpa-spp-contends/); PacifiCorp reports EDAM working — [RTO Insider summary](https://www.rtoinsider.com/148953-edam-market-is-working-pacificorp-pge/)
- An opinion piece argues four of five inaugural ROWE board nominees have substantial California or CAISO ties, making independence the test — [RTO Insider opinion, 2026-10-30](https://www.rtoinsider.com/150027-edam-skepticism-is-not-a-scare-its-a-record/)

#### 10. Who watches the watcher?
- MISO hired EY-Parthenon to examine its oversight of the IMM; an opinion piece says preliminary findings produced a disagreement — [RTO Insider opinion, 2026-09-29](https://www.rtoinsider.com/146949-miso-market-monitor-needs-a-record-the-public-can-trust/). MISO's Advisory Committee wants a role in the review — [RTO Insider summary, 2026-10-22](https://www.rtoinsider.com/149160-miso-advisory-committee-asks-for-role-imm-review/). Potomac's president appears unfazed — [RTO Insider summary, 2026-10-11](https://www.rtoinsider.com/147839-patton-appears-unfazed-miso-3rd-party-review/)
- PJM's IMM writes that claims of needing another holistic market review are, for many, "merely a euphemism for raising prices" — [PJM IMM Q2 2026 SOM §1, p.6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf). NYISO and its monitor sparred over reliability assumptions — [RTO Insider headline, 2026-10-18](https://www.rtoinsider.com/148689-nyiso-monitor-spar-over-rna-assumptions-final-draft-advances/)

#### 11. Should new load be rationed by administrative rule or by price?
- **Ration:** PJM's IMM recommends capping added load at what actual generation can supply, as a new high-priority recommendation — [PJM IMM Q2 2026 SOM §1, p.19](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf). ERCOT's monitor proposes a resource adequacy constraint in load interconnection, deferring infeasible load to a later year rather than denying it — [ERCOT IMM 2025 SOM, p.19](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- **Procure and allocate:** PJM's Reliability Backstop pairs new procurement with assigning its cost to Large Loads, alongside bilateral contracting — [PJM Inside Lines](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/). The IMM objects that requiring LSEs to meet data center load through bilateral capacity contracts would restore market power — [PJM IMM Q2 2026 SOM §1, p.5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- **Bring your own supply:** ERCOT's monitor cautions that curtailable or self-supplied load may limit peak growth but still raises shoulder-hour load and prices, and that the gas system may limit it — [ERCOT IMM 2025 SOM, p.19](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). FERC said MISO's zero-injection generation plan for large loads was incomplete — [RTO Insider summary, 2026-10-13](https://www.rtoinsider.com/147967-ferc-miso-zero-inject-gen-plan-large-loads-incomplete/)

### Inferences
- Disagreement 1 is partly accounting: if capacity net CONE offsets energy and ancillary revenue, moving dollars between markets changes who gets paid and when, more than the total. Both NYISO's MMU and ISO-NE's EMM rely on that offset, while PJM's IMM objects to demand curve changes that "artificially reduce" the offset, so the offset itself is contested.
- Monitors are not a bloc. On conservative commitment and fast-start logic the two major firms' framing diverges, and Potomac's views vary by market rule design. A report writer should attribute claims to the specific monitor and year.
- The evidence on virtuals favors keeping them but restricting them where the model is wrong, since rent-seeking profits largely arise from modeling gaps.
- Debate 4 may matter most in dollars and is the least resolved in public documents read here.

### Gaps
- PJM's own response on control limits and ERCOT's defense of the AS Methodology were not found.
- An official RTC+B savings estimate could not be confirmed; Yes Energy refers to cost-saving projections without a number.
- Brattle, RMI and Heatmap positions on these debates were not reached, given the search limit. The Energy Institute at Haas feed through 2026-10-26 surfaced no directly relevant wholesale design post.
- The Jha and Wolak publication year differs between the repo registry (2023) and OpenAlex (2020); the DOI is the same.

## 5. What do newcomers commonly get wrong?

### Takeaway
The commonest errors are treating LMP as a cost rather than a shadow price, reading caps as ceilings, confusing competitive outcomes with low prices, and comparing metrics across RTOs that define them differently. Several older rules of thumb, such as ERCOT's ORDC adder, are now simply out of date.

### Cited Findings
- **"The cap is $1,000."** Offers can exceed it when cost-verified, and price can exceed it through shortage adders — [Order 831](https://www.govinfo.gov/content/pkg/FR-2016-12-05/html/2016-28320.htm); [PJM IMM 2025 SOM, p.28](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf). MISO has printed $10,000/MWh — [MISO IMM Winter 2026, p.5](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)
- **"Shortage pricing shows up in LMP."** In ISO-NE the aggressive shortage signal sits mainly in Pay-for-Performance, not the energy market — [ISO-NE EMM 2025, pp.8-9](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)
- **"ERCOT runs on the ORDC adder."** It was retired on 2025-12-05 and the separate series ended; RDPA persists, now also for AS — [ERCOT IMM 2025 SOM, p.168](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf); [IMM Quarterly Q3 FY2026, p.4](https://www.potomaceconomics.com/wp-content/uploads/2026/07/FY2025-26-Q3-IMM_Quarterly_Market_Report.pdf)
- **"ERCOT day-ahead AS awards are physical."** Since RTC they are financial positions settled at real-time — [ERCOT IMM 2025 SOM, p.14](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- **"A DA-RT spread proves market power or a broken market."** PJM's IMM says the difference alone does not measure competitiveness or effectiveness — [PJM IMM Q2 2026 SOM §1, p.29](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- **"Prices rose 50%, so the market failed."** PJM's energy market was judged competitive in 2025, while the capacity auctions were judged not competitive — [PJM IMM 2025 SOM, p.7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf)
- **"HHI says it's unconcentrated, so no market power."** PJM had aggregate market power even when HHI showed the market unconcentrated — [PJM IMM 2025 SOM §3, p.4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf)
- **"Uplift is the hidden cost to watch."** It matters, but PJM's penalty factor contribution was more than five times uplift in H1 2026 — [PJM IMM Q2 2026 SOM §1, p.38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- **"Higher uplift means worse operations."** The direction is not automatic. PJM's IMM reads higher Fern uplift as the price of better preparation, while MISO's monitor attributes part of similar uplift to over-conservatism — [PJM IMM §4, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf); [MISO IMM Winter 2026, p.8](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)
- **"Virtuals set 30% of PJM's price."** The IMM's day-ahead attribution (30.4% DEC, 19.9% INC, April-December 2025) is a marginal price decomposition, not a cost share — [PJM IMM 2025 SOM, p.28](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf)
- **"Gas sets the price, always."** Gas was 77.0% of PJM's real-time marginal units in 2025 and wind 11.1% — [PJM IMM 2025 SOM, p.28](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf); storage is particularly likely to set price in ERCOT's ramps — [ERCOT IMM, p.13](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). Yet gas is what moves the level, and fuel was 58.5% of PJM's 2025 increase — [PJM IMM, p.28](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf)
- **"FTRs give load its congestion back."** PJM's offset was 55.7% for 2025/26, and most FTRs are held by financial participants — [PJM IMM Q2 2026 SOM §1, p.84](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf); [§13, p.5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec13.pdf)
- **"Hub prices equal what load pays."** ERCOT's West zone averaged $41.59 against $36.94 systemwide, driven by Permian import constraints — [ERCOT IMM, p.23](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). EIA's headline wholesale figure is an average across 11 hubs, a different measure from load-weighted LMP or all-in cost — [EIA STEO, October 2026, p.11](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)
- **"Tight periods are summer and winter peaks."** PJM issued a Maximum Generation Alert for mid-October 2026 — [PJM Inside Lines](https://insidelines.pjm.com/pjm-extends-capacity-advisory-to-oct-14/). MISO's shortages increasingly come around sunset — [MISO IMM 2025 SOM, p.30](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)
- **"Capacity is separate from the energy market."** Pay-for-performance and net CONE offsets connect them, so energy reform moves capacity prices — [ISO-NE EMM 2025, p.12](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf); [NYISO MMU, p.193](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)
- **"Wholesale prices drive retail bills."** In New England non-wholesale costs drove most of the rise in residential rates — [ISO-NE EMM 2025, p.9](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)
- **"All of it is FERC's."** ERCOT sits under the PUCT — [Potomac ERCOT page](https://www.potomaceconomics.com/markets-monitored/ercot/)
- **"Nobody gets paid above the cap."** Costs above $2,000/MWh cannot set LMP, but a dispatched resource with verified costs can be made whole through uplift, and Fern showed real marginal costs can exceed that level — [Order 831](https://www.govinfo.gov/content/pkg/FR-2016-12-05/html/2016-28320.htm); [MISO IMM Winter 2026, p.2](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)

### Inferences
- A good habit is to ask of any price or dollar figure: which market, which run, which weight, which period, and which party's definition. PJM alone has PLMP, DLMP, load-weighted and hub measures.
- Attribution statistics from monitors, such as marginal-resource shares, are model-based and should be quoted as such.

### Gaps
- No published survey of practitioner misconceptions exists in what was read; this list is synthesized from primary documents.

## 6. Which leading indicators, data releases and calendar events do practitioners track?

### Takeaway
Veterans track the gas forward strip and basis, net load ramps and reserve margins, outage and derate news, DA-RT spreads, shadow prices on named constraints, and monitor reports, then overlay a regulatory calendar now dominated by PJM's December auction, its March 2027 backstop, BPA's Western decision and the FERC large-load dockets.

### Cited Findings

#### Dated calendar (as of 2026-11-01)
| When | Event | Why it matters | Source |
|---|---|---|---|
| Mid-Nov 2026 (expected; date not confirmed) | PJM IMM Q3 2026 SOM | First read on summer penalty factor, uplift and congestion | [2026 reports index](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026.shtml) |
| November 2026 | ISO-NE stakeholder votes on CAR-SA | Capacity auction reform second phase | [RTO Insider, 2026-10-08](https://www.rtoinsider.com/147722-iso-ne-car-stakeholder-proposals-nov-votes/); [update, 2026-10-29](https://www.rtoinsider.com/150033-iso-ne-updates-car-sa-proposal/) |
| Early 2027 (corrected 2026-12-28 from early December 2026) | BPA draft day-ahead market decision | Largest open Western commitment | [BPA project page](https://www.bpa.gov/learn-and-participate/projects/day-ahead-market) |
| December 2026 | PJM 2029/30 BRA, the last collared auction | Whether cap binds again; shortfall size | [POWER](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/) |
| 2026-12-05 | First anniversary of RTC+B | Full-year price and AS data | [ERCOT IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| End of February 2027, set before the draft slipped | BPA final record of decision | Locks in the Western footprint | [BPA workshop, 2026-11-19, p.19](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/11192026-day-ahead-markets-workshop-bpa-presentation.pdf) |
| 2027-03-01 (target) | PJM Reliability Backstop Procurement starts, subject to FERC | Fills the lesser of the 2028/29 shortfall (6,831.3 MW) and reported Large Load growth. Corrected 2026-12-28 from "about 6,800 MW" | [PJM Inside Lines](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/); [PJM answer, 2026-12-22, p.4](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf) |
| October 2027 | Markets+ go-live target | Second Western day-ahead market | [SPP](https://www.spp.org/western-services/marketsplus/) |
| 2028 (planned) | NYISO Long Island Reserve Constraint Pricing | Locational reserve pricing | [NYISO MMU, p.192](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf) |

#### Recurring releases
- PJM IMM quarterly and annual State of the Market reports, the most detailed public price decomposition found — [IMM index](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026.shtml)
- Potomac's ERCOT monthly and quarterly reports (latest listed: July 2026 monthly, published August; Q3 FY2026 quarterly, published July) — [Potomac ERCOT page](https://www.potomaceconomics.com/markets-monitored/ercot/)
- MISO IMM quarterly reports (Winter and Spring 2026 are posted) and annual report — [Potomac MISO page](https://www.potomaceconomics.com/markets-monitored/miso/)
- EIA's monthly STEO, including 11-hub wholesale forecasts — [EIA STEO](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)
- Monitor filings at FERC are a free early read on docket positions — [IMM 2026 filings](https://www.monitoringanalytics.com/filings/2026.shtml). The IMM's Part A analysis of the 2028/29 BRA posted 2026-10-30 — [IMM reports](https://www.monitoringanalytics.com/reports/Reports/2026.shtml)
- PJM Inside Lines carries operational alerts, hot and cold weather reviews and filing news — [Inside Lines feed](https://insidelines.pjm.com/feed/)
- Order 844 monthly uplift reports by zone and resource are published by each RTO — [Order 844](https://www.govinfo.gov/content/pkg/FR-2018-04-25/html/2018-08609.htm)

#### Data systems (URLs from the repo's vetted registry; not opened in this run)
- [PJM Data Miner 2](https://dataminer2.pjm.com/), [ERCOT data products](https://www.ercot.com/mp/data-products), [CAISO OASIS](http://oasis.caiso.com/mrioasis/logon.do), [MISO market reports](https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/), [NYISO market data](https://www.nyiso.com/en/energy-market-operational-data), [ISO-NE ISO Express](https://www.iso-ne.com/markets-operations/iso-express), [SPP portal](https://portal.spp.org), [EIA-930 Grid Monitor](https://www.eia.gov/electricity/gridmonitor/), [EIA wholesale data](https://www.eia.gov/electricity/wholesale/), and the open-source [gridstatus](https://github.com/gridstatus/gridstatus) library
- ERCOT's 60-day disclosure reports carry DAM and AS-only awards, and historical postings before the 2026-10-15 fix understate ECRS and RRS — [Yes Energy](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb)

#### Leading indicators and what they signal
- **Gas and basis:** gas units were 77% of PJM's marginal units in 2025, and Midwest gas above $66/MMBtu moved everything in Fern — [PJM IMM, p.28](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf); [MISO IMM Winter 2026, p.2](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf). New England's forward gas premium reflects pipeline-constraint risk — [ISO-NE EMM, p.9](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)
- **Reserve margin and PRC:** ERCOT's monitor uses hours of PRC below 6,500 MW and 3,000 MW, and says the market could absorb more than 3 GW of new peak before shortage frequency reaches the 2016-2021 norm — [ERCOT IMM, pp.12, 47](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- **Evening net load ramp:** MISO's cumulative 3-7 pm ramp reached 15 GW in spring 2026, up 45% — [MISO IMM Spring 2026, p.7](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2026-IMM-Quarterly-Report-Spring.pdf)
- **Negative price frequency:** SPP had 7.6% of DA and 12.7% of RT intervals negative in 2025 — [SPP MMU, p.14](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf); MISO's 187 negative system-wide intervals in spring 2026 are a new pattern — [MISO IMM Spring 2026, p.7](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2026-IMM-Quarterly-Report-Spring.pdf)
- **Pre-shortage signals:** PJM's count of intervals with at least one SCED solution showing shortage was 2,330 in H1 2026, against 102 priced — [PJM IMM Q2 2026 SOM §1, p.29](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- **Named constraints and outages:** Bedington-Black Oak and BC/PEPCO Doubles in PJM — [PJM IMM §3, p.13](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf); Permian import limits in ERCOT — [ERCOT IMM, p.23](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf); shoulder-season maintenance tightening in PJM — [PJM Inside Lines](https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/)
- **Thunderstorm congestion:** in New York just 50 of 1,377 high-risk hours in 2025 accounted for 99% of thunderstorm-alert congestion costs — [NYISO MMU, p.22](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)
- **Interchange:** MISO's monitor says when it would price at $10,000/MWh, neighbors can often supply below $40/MWh, and that interchange optimization could lower average energy prices at least $2/MWh in each market — [MISO IMM Spring 2026, p.8](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2026-IMM-Quarterly-Report-Spring.pdf)
- **Virtual profits and uplift rates:** falling uplift rates brought more virtual volume in ISO-NE in 2025 — [ISO-NE EMM, p.24](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)
- **ERCOT Non-Spin and ASDC changes:** a monitored fix to over-procurement could shift AS and energy prices — [ERCOT IMM, p.166](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- **Mitigation frequency:** SPP's was under 0.75% in 2025 — [SPP MMU, p.16](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf), whereas MISO's January 2026 spike was a stress flag — [MISO IMM Winter 2026, p.2](https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf)
- **Pending disputes:** Mon Power's complaint — [RTO Insider](https://www.rtoinsider.com/147656-mon-power-complains-pjm-conservative-operations-cost-145m/); NYISO's Fern fuel cost inquiry — [RTO Insider](https://www.rtoinsider.com/137920-nyiso-monitor-investigating-potential-market-manipulation-during-fern/); the DOE Indiana coal orders — [RTO Insider](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/); MISO's EY-Parthenon review of its IMM — [RTO Insider](https://www.rtoinsider.com/149160-miso-advisory-committee-asks-for-role-imm-review/); responses to FERC's show-cause orders — [RTO Insider, 2026-10-25](https://www.rtoinsider.com/149647-spp-confident-compliance-with-ferc-show-cause/)

### Inferences
- For winter 2026-27, the watch list that follows from these sources is gas basis into New England and the Midwest, PJM control-limit practice on the Bedington and BC/PEPCO constraints, and whether MISO's and NYISO's post-Fern recommendations are adopted before the cold arrives.
- The December BRA will likely draw more attention than any energy market change, but the 2026 data suggests energy and congestion still dominate PJM's cost per MWh.
- Because the penalty factor component was concentrated in Fern, the Q3 report is the better test of whether it is a persistent regime or a storm artifact.

### Gaps
- FERC open meeting dates, NERC's winter assessment and long-term assessment dates, and the November EIA STEO release date were not confirmed.
- The exact December date of PJM's 2029/30 BRA was not captured; the RPM page lists parameters posted 2026-10-29 and POWER says only December.
- The registry-sourced data system URLs were not opened, and CAISO and NYISO links may not resolve from all networks.
