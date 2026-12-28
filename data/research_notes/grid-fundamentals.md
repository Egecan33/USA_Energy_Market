# Grid Fundamentals in the US Energy Market

*Current as of 2026-11-01. "[snippet]" marks a fact seen only in search-result text because the underlying document could not be opened. Inferences hold my own reasoning and arithmetic on cited inputs.*

## How does this actually work, step by step, including a worked numeric example where one helps?

### Takeaway

The Lower 48 grid is three synchronous machines that must balance supply and demand every instant, inside thermal, voltage and stability limits. Protection against failure works as a ladder of time scales: inertia, primary response, regulation, reserves, then load shedding. Markets are a software layer on that physics: day-ahead unit commitment, five-minute security-constrained dispatch, and nodal prices in which gas usually sets the energy price and transmission limits set the spread between locations.

### Cited Findings

#### Physical structure

- The Lower 48 has three main interconnections (Eastern, Western, ERCOT) that operate "largely independently" with limited transfers. EIA's last detailed count (2016) was 36 balancing authorities (BAs) in the East (31 US, 5 Canada), 37 in the West (34 US, 2 Canada, 1 Mexico) and 1 in ERCOT, which covers most but not all of Texas — [EIA, 2016](https://www.eia.gov/todayinenergy/detail.php?id=27152)
- For frequency purposes NERC counts four interconnections, adding Québec. Summed BA peak demand used for 2026 allocations was 606,718 MW in the East and 189,584 MW in the West (2024 data) — [NERC BAL-003 allocation, corrected Nov. 14, 2025](https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/rs/ba-fro-allocations-for-oy2026.pdf)
- A BA keeps supply and demand balanced in real time. Most BAs are utilities, all RTOs are also BAs, and in ERCOT the BA, interconnection and RTO are one system — [EIA, 2016](https://www.eia.gov/todayinenergy/detail.php?id=27152)
- Balancing is enforced by mandatory standards. BAL-001-2 exists "to control Interconnection frequency within defined limits," and a BA's clock-minute Reporting ACE may not exceed its limit for more than 30 consecutive minutes — [NERC BAL-001-2](https://www.nerc.com/globalassets/standards/reliability-standards/bal/bal-001-2.pdf)
- BAL-002-3 requires ACE recovery within a set period after a reportable contingency — [NERC BAL-002-3](https://www.nerc.com/globalassets/standards/reliability-standards/bal/bal-002-3.pdf). BAL-003-2 requires each BA's annual Frequency Response Measure to be equal to or more negative than its obligation — [NERC BAL-003-2](https://www.nerc.com/globalassets/standards/reliability-standards/bal/bal-003-2.pdf)

#### Frequency, inertia and the response ladder

- Frequency measures the supply-demand balance. When a large plant fails, energy stored in rotating machines temporarily covers the gap for a few seconds, buying time for slower mechanical controls. Inertia resists the frequency fall but does not stop or restore it — [NREL, May 2020](https://docs.nlr.gov/docs/fy20osti/73856.pdf)
- In NREL's example system, primary frequency response takes a little over 0.5 seconds to begin and about 3.0 seconds to arrest the decline, with a nadir just above 59.6 Hz — [NREL, May 2020](https://docs.nlr.gov/docs/fy20osti/73856.pdf)
- If frequency falls below a preset level (59.5 Hz in most of the US, 59.3 Hz in Texas), underfrequency load shedding (UFLS) automatically disconnects customers — [NREL, May 2020](https://docs.nlr.gov/docs/fy20osti/73856.pdf)
- UFLS designs must keep frequency inside underfrequency and overfrequency performance curves for 60 seconds, or until a steady state between 59.3 and 60.7 Hz is reached — [NERC PRC-006-5](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-006-5.pdf)
- Interconnection Frequency Response Obligations for Operating Year 2026 (December 2025 to November 2026) are Eastern -923, Western -1,042, Texas -459 and Québec -211 MW/0.1 Hz — [NERC](https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/rs/ba-fro-allocations-for-oy2026.pdf)
- The obligation is sized so that frequency is arrested above the first UFLS stage for the design loss, which is the two largest potential resource losses in an interconnection or the largest loss from an N-2 remedial action scheme — [NERC M-4.1](https://nerc.com/comm/PC/Performance%20Analysis%20Subcommittee%20PAS%202013/M-4.1_Inertia_and_Rate-of-Change-of-Frequency.pdf); [NERC SOR 2026 Technical Assessment](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)
- ERCOT's design contingency is two units at one plant, 2,805 MW — [NERC LTRA 2025](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)
- A 2024 PUCT filing put ERCOT's critical inertia at 100 GW-s and said grid-forming inverters do not provide inertia but add stability after a trip [snippet] — [PUCT filing](https://interchange.puc.texas.gov/Documents/55845_46_1458008.PDF)
- An Oak Ridge/UTK presentation, as summarized by the National Hydropower Association in July 2026, found the following. ERCOT reaches its critical inertia threshold at 20% IBR penetration without virtual inertia, but was already at 44% in 2024 and compensates with load-responsive reserves, giving an adjusted critical inertia of about 110 GW-s. The Eastern Interconnection and WECC are well within safe margins. CAISO is a high-risk subregion, with regional RoCoF up to six times the rest of WECC and synchronous contributions short of its roughly 66 GW-s need, so it buys frequency response from inertia-rich BAs such as BPA — [NHA Markets Design Committee summary, July 2026](https://hydro.org/wp-content/uploads/2026/07/July-2026-Markets-Design-Committee-Meeting-Summary.pdf)
- 2025 mean frequency response during the arresting period (MW/0.1 Hz) and mean margin above UFLS were: Eastern 2,104 and 0.452 Hz; Texas 786 and 0.608 Hz; Western 979 and 0.416 Hz; Québec 119 and 1.078 Hz. Minimum margins were 0.439, 0.544, 0.334 and 0.649 Hz — [NERC SOR 2026 Technical Assessment](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)

#### Reserves

- PJM's contingency reserves "shall not be less than the largest contingency" and must be at least 50% spinning — [PJM Manual 13, rev. 98](https://www.pjm.com/-/media/DotCom/documents/manuals/m13.pdf)
- PJM clears synchronized, primary and 30-minute reserve requirements jointly with energy. Non-synchronized capability is computed on a 10-minute window and secondary reserve on a 30-minute window — [PJM Manual 11, rev. 138, effective December 1, 2026](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)
- Reserve quality sets a price ladder: the synchronized price is at least the non-synchronized price, which is at least the secondary price. Penalty factors ($850/MWh in PJM's manual example) act as a cap on what the engine will pay for reserves, and price-sensitive demand bids are limited to $3,700/MWh — [PJM Manual 11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)
- ERCOT's products are regulation up and down, responsive reserve (RRS), contingency reserve (ECRS) and non-spin. Since Dec. 5, 2025 they are co-optimized with energy in real time, and Ancillary Service Demand Curves replaced the Operating Reserve Demand Curve — [Yes Energy, July 2026](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb)
- CAISO's Day-Ahead Market Enhancements added imbalance reserve and reliability capacity products, up and down — [Modo Energy, Apr. 2026](https://modoenergy.com/research/caiso-spp-extended-day-ahead-market-launch-edam-western-interconnection-markets-plus)

#### Voltage and reactive power

- Unlike frequency, voltage is managed against local limits. PJM notes high-voltage emergency limits are typically equipment related and low-voltage limits system related, and it tests post-contingency voltage, voltage drop and angular difference after simulated single contingencies — [PJM Manual 03, rev. 72](https://www.pjm.com/-/media/DotCom/documents/manuals/m03.pdf)
- Where simulated post-contingency limits point to voltage collapse risk, PJM's policy allows a Load Shed Directive. Voltage-drop and transfer limits carry a 15-minute correction target, and load shed for simulated violations, if necessary, is implemented in 30 minutes — [PJM Manual 03](https://www.pjm.com/-/media/DotCom/documents/manuals/m03.pdf)
- Sudden load loss pushes frequency and voltage up because less power flows through the system. In the July 10, 2024 event, a 230 kV fault led to about 1,500 MW of data centers moving to backup, and operators had to act to reduce voltage — [NERC incident review](https://www.nerc.com/globalassets/our-work/reports/event-reports/incident_review_large_load_loss.pdf)

#### Power flow and transmission constraints

- PJM operates so that lines stay within normal ratings, and so that after any single failure the remaining facilities stay within emergency ratings. It controls post-contingency loading pre-contingency, using phase-angle regulators, switching, redispatch or transaction curtailment. Ratings come in four tiers: Normal, Long Term Emergency, Short Term Emergency and Load Dump — [PJM Manual 03](https://www.pjm.com/-/media/DotCom/documents/manuals/m03.pdf)
- Planning mirrors this: under TPL-001 the single-contingency category P1 (loss of a generator, circuit, transformer or shunt device) allows no non-consequential load loss, subject to the standard's exceptions and footnotes — [NERC TPL-001-5.1](https://www.nerc.com/globalassets/standards/reliability-standards/tpl/tpl-001-5.1.pdf)
- An Interconnection Reliability Operating Limit (IROL) is a limit whose exceedance could cause instability, uncontrolled separation or cascading, and it may be exceeded for no more than 30 minutes — [NERC SOR 2026 Technical Assessment](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)
- Reactive transfer interfaces such as AP South are a distinct constraint class in PJM, alongside thermal limits — [PJM Manual 11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)
- Dynamic line ratings are in operational use: ERCOT and transmission providers use ratings that account for solar irradiance and ambient temperature in Far West Texas, where two new thermal cascading IROLs took effect in September 2025 — [NERC SRA 2026](https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf)

#### Unit commitment, dispatch and price formation

- PJM's day-ahead offer period closes at 11:00 on the day before the operating day and results post by 13:30. A Reliability Assessment and Commitment (RAC) run follows through the day — [PJM Manual 11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)
- Commitment inputs include notification time, maximum run time and maximum starts per week — [PJM Manual 11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)
- Both PJM markets run in two steps: a security-constrained economic dispatch ("dispatch run") and a separate "pricing run." Prices and reserve clearing prices are calculated every five minutes in real time — [PJM Manual 11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)
- LMP is system energy price plus congestion price plus loss price. A generator's cost of relieving a constraint scales inversely with its distribution factor (Dfax) — [PJM Manual 11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)
- If a constraint cannot be controlled, a penalty factor sets its marginal value: $30,000/MWh in the day-ahead dispatch run, and $2,000/MWh in the day-ahead pricing run and in real time by default — [PJM Manual 11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)

#### Merit order

- Natural gas prices "set the marginal price of electricity during most hours in most regional markets" — [EIA, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67106)
- In PJM's real-time market in H1 2026, gas was 67.3% of marginal resources, wind 17.0% and coal 9.6%, against 74.1%, 13.8% and 7.6% in H1 2025 — [PJM market monitor, Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- 2025 average tested heat rates (Btu/kWh): gas combined cycle 7,535; gas turbine 10,975; gas steam 10,293; coal steam 10,040; nuclear 10,443 — [EIA Table 8.2](https://www.eia.gov/electricity/annual/html/epa_08_02.html)
- Power-sector fuel costs ($/MMBtu): natural gas $6.57 in Q1 2026, $2.92 in Q2, $3.94 for 2026 and $3.34 for 2027; coal about $2.45 — [EIA STEO, Oct. 6, 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)

#### Load shapes

- Electricity generally peaks twice a day, morning and evening. Small-scale solar cuts metered midday demand and steepens the late-afternoon rise, which is visible in New York especially in March and April — [EIA, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67806)
- ERCOT's July 22, 2026 peak came at 6 p.m. CT, met by gas (48%) and solar (32%) — [EIA, Aug. 2026](https://www.eia.gov/todayinenergy/detail.php?id=67906)
- Winter peaks typically occur before sunrise and after sunset — [NERC 2025-26 WRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_wra_2025.pdf)
- PJM's tightest hours in fall 2026 were at "net load" peak after sunset, when solar falls faster than demand — [PJM, Oct. 12, 2026](https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/)
- Data centers flatten the shape upward. PJM describes them as "a rising sea level" that is "every hour of the day" — [PJM, Oct. 22, 2026](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/). PJM's COO said 24/7 load brings the winter peak closer to the summer peak — [POWER, July 2026](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/)

#### Inverter-based resources (IBRs)

- Wind, solar and batteries do not inherently provide inertia, but inverters can detect deviations and respond far faster than mechanical systems, reducing the inertia needed — [NREL, May 2020](https://docs.nlr.gov/docs/fy20osti/73856.pdf)
- NERC's core IBR concern is plants that unexpectedly reduce or cease output during routine disturbances, driven by ride-through limits, controls, protection and poor models. There were 16 such events above 500 MW between 2020 and 2024 — [NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)
- In 2025 the common-mode tripping failures were not repeated at scale, but 1,132 MW was lost to sub-synchronous oscillation protection, a failure mode not previously seen at that scale — [NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)
- Batteries arrest frequency decline and restore frequency faster than conventional generators where dense enough, but their limited energy means they are "not a complete solution for events like major winter storms" — [NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)
- PRC-029-1 sets frequency and voltage ride-through requirements for Bulk Electric System IBRs and non-BES IBRs of at least 20 MVA aggregate — [NERC PRC-029-1](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-029-1.pdf)

### Inferences

**Example A: merit order and the coal-gas flip.** Fuel cost only (heat rate × fuel price), at full-load tested heat rates. It excludes variable O&M, emissions and start costs.

| Unit | Q2 2026 gas $2.92 | Q1 2026 gas $6.57 | Fern-type gas $30 |
|---|---|---|---|
| Coal steam (coal $2.45) | $24.6 | $24.6 | $24.6 |
| Gas combined cycle | $22.0 | $49.5 | $226 |
| Gas steam | $30.1 | $67.6 | $309 |
| Gas turbine | $32.0 | $72.1 | $329 |

- Combined-cycle gas and coal tie at gas of about $3.26/MMBtu (10.040 × $2.45 ÷ 7.535). Below that, gas beats coal. In Q1 2026 coal was far cheaper. This is why EIA found coal's dark spread beating gas's spark spread in MISO, by up to $530/MWh during Fern, using 10,579 and 8,365 Btu/kWh — [EIA, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67705)
- Rule of thumb: $1/MMBtu moves combined-cycle fuel cost by about $7.5/MWh and gas-turbine fuel cost by about $11/MWh.

**Example B: two-bus congestion.** Bus A has a $25/MWh generator (500 MW). Bus B has a $60/MWh generator and 600 MW of load. The A-to-B line limit is 400 MW.

- Dispatch is A 400 MW and B 200 MW. Prices are $25 at A and $60 at B.
- Load pays 600 × $60 = $36,000/h. Generators receive $10,000 + $12,000 = $22,000/h. The difference, $14,000/h, is congestion rent (= $35 × 400 MW), which funds financial transmission rights.
- Real production cost rose only $3,500/h ($22,000 against an unconstrained $18,500). Congestion rent is therefore a transfer several times larger than the true redispatch cost.

**Example C: three-bus loop flow, and why a load can pay more than any generator bids.** Three equal-impedance lines form a triangle. Bus 1 has a $20 generator, bus 2 a $50 generator, and bus 3 has 300 MW of load. Line 1-3 is limited to 150 MW.

- Power from bus 1 to bus 3 splits 2/3 on the direct line and 1/3 through bus 2. Power from bus 2 puts 1/3 on line 1-3.
- All-bus-1 dispatch would put 200 MW on line 1-3, so dispatch must be 150 MW from each generator.
- Serving one more MW at bus 3 without overloading the line needs +2 MW at bus 2 and -1 MW at bus 1, so the LMP at bus 3 is 2 × $50 - $20 = $80. That exceeds every offer.
- Check: load pays $24,000/h, generators get $10,500/h, and rent of $13,500/h equals the $90 shadow price × 150 MW.

**Example D: frequency after a 2,805 MW loss in ERCOT.** Standard swing-equation approximation, ignoring load damping: RoCoF ≈ ΔP × 60 ÷ (2 × stored energy).

- At 100 GW-s: 0.84 Hz/s, reaching 59.3 Hz in about 0.83 seconds. That is faster than the roughly 3 seconds NREL's example needs for mechanical response to arrest a decline, which is why fast load response and batteries matter near critical inertia.
- At 300 GW-s: 0.28 Hz/s and about 2.5 seconds.
- The obligation logic checks out: 2,805 MW ÷ 459 MW/0.1 Hz ≈ 0.61 Hz, giving about 59.39 Hz, just above the 59.3 Hz UFLS stage. This is illustrative. I could not confirm that 2,805 MW is the exact Operating Year 2026 design value. The 100 GW-s input is snippet-level, though Oak Ridge's adjusted figure of about 110 GW-s is close to it.

**Example E: capacity price translation.** $325/MW-day is $118,625/MW-year, or $13.54/MWh at a 100% load factor. A 60% load-factor customer's cost is about $22.57/MWh, which shows why capacity hits peaky loads hardest.

**Step-by-step summary.**

1. Years ahead: planners test N-1 and procure resource adequacy.
2. The day before: offers close, unit commitment runs, and the reliability run adds units.
3. Every five minutes: SCED redispatches and prices.
4. Seconds: regulation tracks ACE.
5. On a failure: inertia, then fast and primary response, then 10- and 30-minute reserves.
6. If all fail: UFLS.
7. Afterward: two-settlement accounting, uplift and FTR payouts.

### Gaps

- **Search limit.** WebSearch hit its session budget partway through. Later verification used direct fetches of primary documents only. I ran no Crossref or Semantic Scholar lookups, so peer-reviewed literature is not represented here beyond the NREL report.
- **Blocked sites.** ferc.gov, ercot.com, interchange.puc.texas.gov and wecc.org returned HTTP 403, and caiso.com failed DNS, so FERC orders and ERCOT and CAISO documents were not read directly.
- The BA count is from 2016. I found no newer EIA count, and the 2026 NERC allocation table could not be parsed cleanly into a reliable count. BA consolidation (for example SPP's western expansion) means the number has moved.
- The length of the BAL-002 recovery period is defined in the NERC Glossary, whose PDF failed to parse. I recall 15 minutes but could not confirm it.
- Real-time ERCOT inertia readings, Eastern-Western tie capacity and ERCOT DC tie capacity were not retrieved. The Oak Ridge figures come from a trade association's meeting summary, not the underlying study.
- PJM's numeric reserve requirements are not captured. Manual 13 tables did not extract. CAISO and MISO reserve definitions were not read from primary sources.

## Who are the players, what are their incentives, and who pays whom?

### Takeaway

Reliability authority (NERC under FERC), market operation (RTOs and BAs), economic regulation (FERC, states) and emergency power (DOE) sit with different bodies whose incentives often collide. Money flows from retail customers through load-serving entities to generators, transmission owners and rights holders. In PJM the bill was $114.50/MWh in H1 2026, up 50.3%, with energy about 64% of it.

### Cited Findings

#### Institutions and incentives

- **NERC** is the Electric Reliability Organization, working with six Regional Entities (MRO, NPCC, ReliabilityFirst, SERC, Texas RE, WECC) and covering nearly 400 million people — [NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf). Its standards become mandatory only once FERC approves them — [Latitude Media](https://www.latitudemedia.com/news/nerc-sounds-the-alarm-that-data-centers-risk-overtaxing-the-grid/). Alerts do not bind; see the Level 3 alert's own text below.
- **FERC** regulates wholesale markets and transmission through Federal Power Act Sections 205 and 206. Its June 2026 show-cause orders reach six RTOs and ISOs, not non-RTO regions — [Foley, June 30, 2026](https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/). Laura Swett is chairman as of Feb. 19, 2026 — [Utility Dive](https://www.utilitydive.com/news/nerc-overstates-reliability-risks-in-long-term-assessment-grid-strategies/814292/)
- **DOE** holds Section 202(c) emergency authority. It has issued more than 40 orders since May 2025 — [POWER log](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log)
- **States and governors** control retail rates, siting and integrated resource plans, and they increasingly intervene. PJM says its backstop follows January 2026 principles from governors of its 13 states and the White House National Energy Dominance Council — [PJM, Oct. 29, 2026](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/). Texas's governor directly ordered a data center audit — [POWER, Aug. 2026](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/)
- **Independent market monitors** police market power and often oppose their RTO. For H1 2026, PJM's monitor found energy market results competitive, and the 2025/26, 2026/27 and 2027/28 capacity market results not competitive. Synchronized, non-synchronized and regulation market results were not competitive, while secondary reserve results were. It also says the ownership of marginal units is concentrated — [Monitoring Analytics, Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- **Generators** earn energy, ancillary and capacity revenue, and benefit from scarcity. In the 2028/29 PJM auction the whole RTO failed the Three-Pivotal Supplier Test, so market power mitigation applied to all existing generation — [PJM BRA report, July 14, 2026](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)
- **Utilities and transmission owners** are growing rate base on load growth. AEP raised its investment plan 30% and FirstEnergy's data center pipeline reached 26 GW (headlines only) — [Utility Dive, Oct. 29, 2026](https://www.utilitydive.com/news/aep-transmission-data-center-earnings/873189/); [Utility Dive, Oct. 29, 2026](https://www.utilitydive.com/news/firstenergy-data-center-pipeline-maidsville/873149/)
- **Data centers** want speed to power. Some appear willing to pay twice for grid costs in exchange for faster permitting — [Latitude Media, Oct. 29, 2026](https://www.latitudemedia.com/news/are-data-centers-ready-to-pay-double-to-unclog-the-grid/). ERCOT's queue was 474.7 GW in June 2026, 90.2% of it data centers — [POWER, Aug. 2026](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/)

#### Who pays whom: PJM as the worked ledger (H1 2026 against H1 2025)

- Total wholesale cost was $114.50/MWh against $76.16 (+50.3%): energy $72.68, capacity $19.61, transmission $19.88 — [MyChesCo on the monitor's report, Aug. 2026](https://www.mychesco.com/a/news/regional/pjm-power-costs-jump-50-as-data-centers-drive-capacity-surge/); [Monitoring Analytics Q2 2026, Table 1-9](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- Energy costs were 63.5%, capacity 17.1% and transmission 17.4%. Capacity rose 207.1% to $7,938 million. Transmission service charges were $6,955 million — [Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- Congestion money is returned in part: ARR credits were -$3.13/MWh ($1,268 million) and self-scheduled FTR credits -$2.85/MWh ($1,153 million) — [Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- Uplift makes whole units whose market revenue falls short of their offers: $2.80/MWh or $1,133 million, up 94.5% — [Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- Total charges through PJM settlement were $59.71 billion against $35.89 billion, and that figure is not the same as cost to load — [Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- The capacity product: the 2028/29 auction's cleared supply × price was $16.4 billion, but PJM warns this "does not equate to a total cost to load" because self-supply and bilateral hedges are not exposed — [PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)
- FTR funding: 88% for September 2026, 100% for the 2026/27 planning year to date — [PJM Members Committee, Oct. 28, 2026](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf)
- Most retail customers pay seasonal average costs and do not see daily price moves — [EIA, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67106)
- US retail averages (¢/kWh, 2025 / 2026 / 2027 forecast): residential 17.30 / 18.21 / 18.68; commercial 13.41 / 14.00 / 14.21; industrial 8.62 / 9.05 / 9.15 — [EIA STEO, Oct. 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- Demand response is paid in advance to reduce use under stress, which is why call counts matter — [PJM, Oct. 15, 2026](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)

### Inferences

- The institutional split creates predictable conflicts. RTOs want reliability tools, monitors want cost discipline, generators want scarcity rents, states want low bills, and DOE wants units kept online. Most 2026 fights below are one of these pairs.
- Energy remains the largest PJM cost, so "capacity prices are the bill problem" is incomplete. In H1 2026 energy rose $23.47/MWh, more than capacity's $13.22/MWh rise ($19.61 less $6.39).
- Congestion and FTR flows are partly transfers. A rise in gross congestion overstates the net customer cost, though ARR and FTR credits return only part of it.

### Gaps

- FERC's primary orders were not read (403). Jurisdiction statements rest on law-firm summaries.
- No comparable who-pays ledger was retrieved for MISO, SPP, NYISO, ISO-NE, CAISO or ERCOT.
- Vertically integrated Southeast and non-RTO West money flows are not covered. I found no primary data on them in this pass.
- Transmission return-on-equity incentives were not researched.

## What changed between 2024 and November 2026? Report the latest figures, rulings, auction results, prices and policy status with exact dates.

### Takeaway

Scarcity moved from forecasts into operations in PJM, while ERCOT and CAISO absorbed record or near-record loads with ample solar and batteries. Data center load became a new contingency class, with a roughly 3,900 MW event in PJM on July 22, 2026. Federal intervention escalated and met its first court defeat on Sept. 11, 2026.

### Cited Findings

#### Current status as of Nov. 1, 2026: demand and records

- Summer 2026 peaks per EIA-930: PJM 162.6 GW (July 2), ERCOT 91.1 GW (July 22) and SPP 58.0 GW (July 27) all set records, during the hottest summer on record nationally — [EIA, Oct. 15, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68305)
- Others came close: CAISO 50.0 GW (Sept. 9; record 51.1), ISO-NE 25.3 GW (July 2; record 25.9), NYISO 31.1 GW (July 2; 31.9 in EIA data, 34.0 GW in 2013 by NYISO's count), MISO 121.5 GW (June 30; 127.1 GW in 2011 by MISO's count) — [EIA, Oct. 15, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68305)
- **Conflict on PJM:** PJM itself reports a preliminary record of "approximately 168,000 MW" on July 2 — [PJM, Oct. 15, 2026](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/). EIA reports 162.6 GW. PJM's pre-summer materials listed the all-time peak as 165.6 GW (2006) [snippet] — [PJM deck via PA PUC](https://www.puc.pa.gov/media/3965/2026_pjm_summer_readiness_report.pdf). I could not explain the gap of about 5.4 GW.
- **Conflict on ERCOT:** 91,089 MW per the governor's letter — [POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/); 91.1 GW per EIA; 91.3 GW per [CBRE, Oct. 1, 2026](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review). EIA dates the prior 85.5 GW record as Aug. 10, 2023 in [one article](https://www.eia.gov/todayinenergy/detail.php?id=67906) and Aug. 20, 2024 in [another](https://www.eia.gov/todayinenergy/detail.php?id=68305).
- ERCOT weekly average load hit a record 74.5 GW in the week ending Aug. 22, 2026, 6% above the prior record of 70.0 GW (2023) — [EIA, Sept. 2026](https://www.eia.gov/todayinenergy/detail.php?id=68084). Demand stayed above 90 GW on eight consecutive August days with no emergency action — [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)
- US sales forecast (BkWh, 2025 / 2026 / 2027): 4,058 / 4,152 / 4,217. Commercial: 1,493 / 1,549 / 1,592. Utility-scale generation: 4,430 / 4,545 / 4,613 — [EIA STEO, Oct. 6, 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- 3Q 2026 consumption rose 4% year over year — [EIA STEO, Oct. 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)

#### Current status: prices

- EIA expects wholesale power to average $52/MWh across 11 hubs in 2026, up 11%, and $49/MWh in 2027. PJM is up 41%, the most of any region. CAISO reached historic lows this year — [EIA STEO, Oct. 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- Hub averages ($/MWh, 2025 / 2026 / 2027 forecast): PJM West 60.09 / 84.95 / 79.03; ISO-NE 75.58 / 74.02 / 69.54; SPP South 37.91 / 36.16 / 34.50; ERCOT North 37.33 / 33.68 / 34.58; Mid-Columbia 45.57 / 35.02 / 35.35; Palo Verde 31.43 / 26.36 / 29.76 — [EIA STEO Table 7a](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- Henry Hub: $3.53 (2025), $3.48 (2026 estimate), $3.16 (2027 forecast) — [EIA STEO, Oct. 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- PJM real-time load-weighted LMP was $75.03/MWh for 2026 to date. September 2026 was $82/MWh, against $44 in 2025 and $32 in 2024, with 93 five-minute shortage-pricing intervals that month — [PJM, Oct. 28, 2026](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf)
- PJM's H1 2026 real-time load-weighted LMP rose $20.79 to $72.54/MWh. Of that, $9.43 (45.3%) was the transmission-constraint penalty-factor component and $7.26 (34.9%) fuel — [Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- PJM Western Hub real-time prices exceeded $1,000/MWh on 32 days through Sept. 29, 2026, against 17 in all of 2025 and 6 in 2024. West Hub 2028 forwards trade above $75/MWh, up from $55 in January — [CBRE, Oct. 1, 2026](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)
- **Conflict on PJM congestion:** the monitor's total congestion was $3,539.7 million in H1 2026, up 179.9% — [Monitoring Analytics](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf). Reuters headlined congestion up "43% to $6 billion," but its text describes "price adjustments for transmission constraints" of $6 billion against $2.1 billion — [Reuters via Kitco, Aug. 21, 2026](https://www.kitco.com/news/off-the-wire/2026-08-21/largest-us-grids-transmission-constraint-costs-surge-6-billion-2026). These are different measures, and $2.1 billion to $6 billion is not +43%. Use the monitor's figure for total congestion.
- Intervals in which PJM 500 kV lines hit or exceeded limits rose to 8,920 from 1,865 in H1, mainly during a winter storm — [Reuters via Kitco](https://www.kitco.com/news/off-the-wire/2026-08-21/largest-us-grids-transmission-constraint-costs-surge-6-billion-2026)

#### Current status: operations and capacity

- PJM's Oct. 12-14, 2026 event: temperatures up to 20 degrees above normal, more than 61,000 MW of generation out (more than two-thirds planned, about 15,000 MW unplanned), leaving PJM with about 66% of fleet capacity even after recalling about 10,000 MW — [PJM, Oct. 15, 2026](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/); [PJM, Oct. 22, 2026](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/)
- PJM issued Maximum Generation and Load Management Alerts and Pre-Emergency Load Management on Oct. 13-14 and recalled non-firm sales to neighbors — [PJM, Oct. 2026](https://insidelines.pjm.com/operations-update-extends-maximum-generation-alert-calls-on-demand-response/)
- September events: Sept. 1 peak about 152,800 MW; Sept. 17 peak just under 127,000 MW with outages of 37,916 MW (20.7%) on Sept. 18 — [PJM, Oct. 12, 2026](https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/)
- PJM activated demand response on nine days in 2026, 15 days across 2025-26 against eight days in 2015-24 — [PJM, Oct. 15, 2026](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)
- PJM's latest capacity auction (2028/29, results July 14, 2026) cleared at the $325.00/MW-day cap for all zones, third straight at the cap. It procured 149,181.6 MW including FRR, 6,831.3 MW below the 156,013 MW requirement, at a 14.7% total reserve margin against a 20% target. New or uprated supply was 524.7 MW — [PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)
- Without the collar PJM simulates $554.72/MW-day, with ComEd at $776.69, adding $13.3 billion — [PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf). The collar also covers 2029/30 — [POWER](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/)
- Reliability Backstop Procurement: FERC largely accepted PJM's proposal on Sept. 29, 2026 but suspended it for five months. PJM announced an amended proposal on Oct. 29 and filed it on Nov. 9 (ER27-454, date corrected 2026-12-28 from [PJM's answer of Dec. 22, 2026](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf)), with launch Mar. 1, 2027, bids closing Mar. 28, results May 10, terms up to 15 years and a MW-weighted maximum of $555/MW-day. Costs are allocated on Large Load growth — [PJM, Oct. 29, 2026](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/)
- PJM accepted its first Expedited Interconnection Track projects on Oct. 8, 2026: two ENGIE batteries (1,660 MW) and a gas upgrade, more than 2,100 MW nameplate in total, for mid-2029 — [PJM, Oct. 8, 2026](https://insidelines.pjm.com/pjm-accepts-first-expedited-interconnection-track-projects/)

#### Current status: reliability record and rules

- 2025 performance: no EEA 3 firm load shed (71 hours in 2021, 56.5 in 2022, 0 in 2023, 0.4 in 2024) — [NERC SOR 2026 Technical Assessment](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)
- Frequency response and inertia metrics are rated "Improving" for Eastern, Texas and Western, with Québec's inertia metric "Actionable" due to low hydro. No Eastern or Texas event in 2021-25 fell below the frequency response obligation — [NERC SOR 2026 Technical Assessment](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)
- Conventional forced outage rate (WEFOR) rose to 9.2% in 2025 from 7.6%. Coal went 11.2% to 14.1% (+39.8 TWh unavailable), combined cycle 4.2% to 5.7% (+19.1 TWh), simple-cycle gas 20.7% to 22.8%. Nuclear improved to 2.2% — [NERC SOR 2026 Overview, June 24, 2026](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)
- IROL exceedances over 10 minutes in Eastern-Québec rose to 19 in 2025 against a five-year average of 11.8. Texas and Western had none — [NERC SOR 2026 Technical Assessment](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)
- Installed conventional capacity reported to GADS fell from 913,103 MW (2021) to 876,982 MW (2025) — [NERC SOR 2026 Technical Assessment](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)
- NERC's LTRA (Jan. 29, 2026) projects 224 GW summer and 245 GW winter peak growth over 10 years, 69% above last year's 132 GW for summer. 13 of 23 areas face adequacy challenges — [NERC LTRA 2025](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf). High risk by 2030 includes MISO, PJM, ERCOT, WECC-Basin and WECC-Northwest — [POWER](https://www.powermag.com/nerc-warns-long-term-grid-reliability-risks-mounting-from-surging-demand-lagging-resources)
- Since May 15, 2026, Category 2 IBR owners and operators are registered and must comply with applicable standards. NERC identified 531 such facilities — [NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)
- **Conflict on registration counts:** NERC cites 531 IBR facilities — [NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf). A third-party summary of NERC's June 2026 update says about 800 newly registered entities — [Zero Emission Grid, June 17, 2026](https://www.zeroemissiongrid.com/iso-rto/ercot-ibrwg-06-15/). The units differ (facilities against entities), and I could not reconcile them.
- FERC Order 901 status per that June 2026 third-party summary: Milestone 2 is approved, except that ride-through revisions continue under Project 2025-05 (PRC-029-2), which narrowly missed ballot approval and targeted an August 2026 filing. Milestone 3 was approved in February 2026 (MOD-026-2, MOD-033-3, MOD-032-2, TOP-003-8, IRO-010-6). Milestone 4 drafting is under way: Project 2025-04 (planning studies) passed, and Project 2025-03 (operational studies) did not — [Zero Emission Grid](https://www.zeroemissiongrid.com/iso-rto/ercot-ibrwg-06-15/)
- ERCOT stakeholders approved NOGRR272 and PGRR121 in November 2025, requiring new batteries with interconnection agreements dated on or after Apr. 1, 2026 to demonstrate grid-forming capability — [NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)
- A voluntary one-time Advanced Grid Support incentive for existing IBRs (NPRR1333) was under stakeholder discussion in June 2026 — [Zero Emission Grid](https://www.zeroemissiongrid.com/iso-rto/ercot-ibrwg-06-15/). Reported terms are a $25 million fund and $1,500/MW payments [snippet] — [Pulse summary of Energy-Storage.news](https://www.pulse.bot/energy/news/ercot-incentivises-grid-forming-bess-with-us25-million-programme-d2a1eb68-29b7-4d90-8432-972c80ca6c89/)

#### Current status: large loads

- NERC's Level 3 Essential Actions alert on computational loads (May 4, 2026) set seven actions, with reporting due Aug. 3. It states it "does not create a mandatory obligation to take the Essential Actions" — [NERC alert](https://www.nerc.com/globalassets/programs/bpsa/alerts/level-3-computational-load-alert.pdf). Standards Project 2026-02 and a new registered-entity category are under way — [NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)
- Load-loss events keep growing: about 1,500 MW (July 10, 2024) — [NERC](https://www.nerc.com/globalassets/our-work/reports/event-reports/incident_review_large_load_loss.pdf); 1,800 MW (February 2025) and 1,300 MW (June 2025) — [NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf); about 3,900 MW in PJM (July 22, 2026), which "caused concerning voltage fluctuations" — [PJM, Oct. 22, 2026](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/)
- FERC chose six tailored Section 206 show-cause orders on June 18, 2026 over a single rule in RM26-4. Reports were due July 20, abeyance requests Aug. 3 (for up to 90 days) and responses Aug. 17. FERC proposes a 50 MW large-load threshold — [Orrick, July 2026](https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies); [Foley](https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/)
- SPP has approved High Impact Large Load processes and Conditional HILL Service, a non-firm service for up to seven years — [Foley](https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/)
- FERC directed PJM co-location rules in December 2025, and PJM adopted three new transmission service options — [Orrick](https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies)
- Texas: Batch Zero was approved June 18, 2026, with about 205 GW preliminarily eligible [snippet] — [ERCOT overview](https://www.ercot.com/files/docs/2026/06/18/Trending-Topics-ERCOT-s-New-Batch-Connection-Process-for-Large-Electricity-Users-v2.pdf). Gov. Abbott ordered a full audit on Aug. 3 — [POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/). Characterizations differ: POWER says audit, [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68084) says moratorium, and [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review) says a pause expiring by year-end, with 44 GW of large loads holding conditional capacity.
- Senate permitting bill BAAJA would make data centers and crypto miners pay both for new lines and for use of the existing grid. It was a bill, not law, as of Oct. 29, 2026 — [Latitude Media](https://www.latitudemedia.com/news/are-data-centers-ready-to-pay-double-to-unclog-the-grid/). Updated 2026-12-28: it is now Public Law 119-155, approved Dec. 3, 2026 — [National Archives](https://www.archives.gov/federal-register/laws/current.html). By Mar. 3, 2027 FERC must revise its 1994 transmission pricing policy and propose a rule, so that these customers pay the embedded cost and a reasonable assessment of the incremental cost — [enrolled text, § 2107(a)(3)](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm)

#### Current status: federal emergency orders

- The D.C. Circuit vacated DOE's initial Campbell order on Sept. 11, 2026 in *People of the State of Michigan v. DOE* (No. 25-1159), treating 202(c) as a last-resort backstop and not a planning tool. Challenges to extension orders were held in abeyance. Campbell had run under orders for about 450 days — [ArentFox Schiff, Sept. 16, 2026](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid); [Earthjustice, Sept. 11, 2026](https://earthjustice.org/press/2026/trump-administration-loses-first-court-case-challenging-doe-orders-for-coal-plants)
- As quoted in a later rehearing request, the court wrote that "DOE has no role whatsoever in the resource-adequacy planning process" — [NRDC et al. filing hosted by DOE](https://www.energy.gov/documents/motion-intervene-and-request-rehearing-natural-resources-defense-council-citizens-5)
- Other retirement-deferral orders cover Eddystone, Centralia, Schahfer, Culley and Craig — [ArentFox Schiff](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid). DOE renewed Eddystone by Order 202-26-40 on Aug. 21, 2026, and public-interest groups are seeking rehearing using the Campbell ruling — [NRDC et al. filing](https://www.energy.gov/documents/motion-intervene-and-request-rehearing-natural-resources-defense-council-citizens-5)
- A new order type: DOE has now, for the ninth time this year as of Oct. 15, let PJM direct data centers onto backup generation. PJM has not used it to date — [PJM, Oct. 15, 2026](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)

#### Current status: resource mix and market design

- Battery capacity reached nearly 52 GW by mid-2026 (43.6 GW at end-2025), with 14 GW more planned for H2 2026, 26 GW in 2027 and 14 GW in 2028 — [EIA, Aug. 2026](https://www.eia.gov/todayinenergy/detail.php?id=67925)
- Developers planned a record 86 GW of additions for 2026 (solar 43.4, batteries 24, wind 11.8, gas 6.3), after 53 GW added in 2025, the most since 2002. These are plans based on the December 2025 inventory, not results — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67205)
- In CAISO, April 2026 capacity was solar 25 GW, batteries 16 GW and gas 29 GW. Solar beat gas on 82% of days in January-May 2026 and gas generation fell 60% from the same period of 2024 — [EIA, June 2026](https://www.eia.gov/todayinenergy/detail.php?id=67784)
- 2026 generation shares forecast: gas 40%, nuclear 18%, coal 16%, wind 11%, solar 8%, hydro 6% — [EIA STEO, Oct. 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- ERCOT RTC+B went live Dec. 5, 2025. Yes Energy finds hub prices down (SCED $30.20 to $26.69, DAM $30.99 to $26.19, table labelled $/MW, Fern excluded) and ancillary costs generally down except non-spin — [Yes Energy](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb). ERCOT's own announcement estimated annual wholesale savings above $1 billion, which is an ex-ante projection and not a measured result — [Engie, Dec. 2025](https://www.engieresources.com/?p=4413)
- CAISO and PacifiCorp launched EDAM on May 1, 2026, a month after SPP's RTO West expansion. Markets+ is due in 2027 — [Modo Energy](https://modoenergy.com/research/caiso-spp-extended-day-ahead-market-launch-edam-western-interconnection-markets-plus); [CAISO release, snippet](https://www.caiso.com/about/news/news-releases/edam-is-live-pacificorp-and-caiso-successfully-launch-new-market-may-1)
- EDAM's first month was mixed, per CAISO's first Western Energy Markets Observations report (June 1, 2026): day-ahead run times ranged from about 100 minutes to over five hours, some days missed the 1 p.m. publication target, and CAISO temporarily extended its price-correction windows for 180 days. Portland General Electric is next, planned for October 2026, with BANC and others in 2027 — [RE Global, secondary](https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/)
- PJM's regulation costs have risen since Regulation Redesign Phase 1 — [PJM, Oct. 28, 2026](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf)

#### History: how we got here (dated)

- 2024/25 to 2027/28 PJM auction prices: $28.92, $269.92, $329.17, $333.44/MW-day — [PJM BRA report, Table 2](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)
- Jan. 2025: the Moss Landing battery fire functionally destroyed a 300 MW facility during routine testing. NERC says it is not a significant system risk — [NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)
- Apr. 28, 2025: Iberian blackout. The final expert report came on Mar. 20, 2026 — [ENTSO-E](https://www.entsoe.eu/publications/blackout/28-april-2025-iberian-blackout/)
- May 20, 2025: NERC's Level 3 alert on IBR performance and modeling — [NERC](https://www.nerc.com/globalassets/programs/bpsa/alerts/2023/level-3-alert-essential-actions-ibr-performance-and-modeling.pdf)
- May 23 and May 30, 2025: first DOE retirement-deferral orders, Campbell and Eddystone — [ArentFox Schiff](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid)
- 2025 full year: US generation hit a record 4.43 thousand TWh, up 2.8% — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67284). Wind and solar reached 17%, or 19% with small-scale solar — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67367)
- Demand growth averaged about 1.7% a year in 2020-25 against 0.1% in 2005-19 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67344)
- Oct. 2025: DOE directed FERC to act on large-load interconnection by Apr. 30, 2026 [snippet] — [Akin](https://www.akingump.com/en/insights/blogs/speaking-energy/doe-directs-ferc-to-initiate-large-load-interconnection-rulemaking)
- Late Jan. 2026, Winter Storm Fern: PJM day-ahead LMP averaged $362/MWh and real-time $290/MWh, northeast gas exceeded $100/MMBtu on Jan. 27, and uplift was $805 million over 10 days, 31% of it to 51 ComEd units — [PJM market monitor, Apr. 8, 2026](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf)
- Fern again: coal generation rose 31% week on week — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67084). Petroleum led New England's mix for parts of Jan. 24-26 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67104). The FERC-NERC review of Sept. 2026 found generator outages comparable to January 2025, with no significant disruptions — [T&D World](https://www.tdworld.com/reliability-and-resiliency/news/55407322/ferc-nerc-review-finds-bulk-power-system-improvements-during-winter-2026-arctic-cold-period)

### Inferences

- The cleanest 2026 regional contrast is PJM against ERCOT and CAISO. PJM's forecast 2026 West Hub price ($84.95) is about 2.5 times ERCOT North ($33.68). CBRE attributes this to PJM having added little solar and storage. That fits the data, but gas basis, transmission and capacity-driven unit behavior also differ, so this is not proof of a single cause.
- The stress window has widened. PJM's October alerts came at temperatures it calls "unseasonably warm, but not extreme." The binding input was 61 GW of outages meeting flat load. Shoulder-season maintenance has become a reliability constraint. If outages keep being recalled, forced outage rates could worsen, though that link is my inference.
- Large-load trips are now in the size range of the largest generator contingencies. A 3,900 MW loss exceeds ERCOT's 2,805 MW design loss, though the PJM event happened in the far larger Eastern Interconnection, where voltage was the reported issue.
- Reliability metrics and market stress are pointing in different directions, and both can be true. Frequency metrics look at seconds, while adequacy stress is about hours and seasons.

### Gaps

- Post-Aug. 17 status of FERC's show-cause dockets (who sought abeyance, what was filed) could not be confirmed. The Oct. 21 FERC Reliability Technical Conference is known only via PJM's summary.
- FERC's Sept. 29, 2026 order on the PJM backstop was not read; only PJM's description was.
- I could not confirm whether Campbell keeps running after vacatur, or whether DOE sought rehearing or issued a new order.
- A complete first-year RTC+B assessment does not exist yet. Yes Energy's window definitions were not captured.
- EDAM's performance and PGE's and BANC's entry dates rest on secondary sources. CAISO's report was not read, and I could not confirm whether PGE actually went live in October 2026.
- FERC Order 901 status rests on a third-party summary dated June 2026, and I could not confirm whether PRC-029-2 was filed in August. NERC's standards pages render through JavaScript and ferc.gov was blocked. Original PRC-028 and PRC-029 approval dates were not confirmed.
- The LTRA's colour-coded Table 1 did not survive text extraction. POWER lists five high-risk areas; other coverage adds SERC-Central. I did not resolve this.
- The FERC-NERC Fern report was not read. The figure of 3,000+ generators and nearly 17,000 outage events is [snippet] only — [Power Engineering](https://www.power-eng.com/business/policy-and-regulation/winter-storms-fern-gianna-tested-the-us-power-grid-2027-could-bring-a-bigger-reliability-challenge/)
- Canary reported a further Moss Landing fire in September 2026 (headline only) — [Canary Media](https://www.canarymedia.com/articles/batteries/vistra-moss-landing-on-fire-again). I did not extract the details.

## What are the live disagreements, and what is the strongest evidence on each side?

### Takeaway

The biggest fights are over forecasts (is NERC too alarmed?), physics (is low inertia a real constraint or a solved one?), firm-resource reliability (which fleet failed?), price formation (signal or wealth transfer?) and data center flexibility. On most of them, the evidence differs by region and time scale, so neither side is simply right.

### Cited Findings

#### 1. Is the adequacy alarm overstated?

- **Alarmed:** NERC's LTRA finds the outlook "worsening," 13 of 23 areas challenged, and the highest peak growth rates since tracking began in 1995 — [NERC LTRA 2025](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf); [POWER](https://www.powermag.com/nerc-warns-long-term-grid-reliability-risks-mounting-from-surging-demand-lagging-resources). PJM's realized shortfalls and 2026 emergencies support this. "Maintaining the status quo guarantees crisis" (FERC Chairman Swett) — [Utility Dive](https://www.utilitydive.com/news/nerc-overstates-reliability-risks-in-long-term-assessment-grid-strategies/814292/)
- **Skeptical:** Grid Strategies, writing for environmental groups, calls the LTRA "too pessimistic" because it counts only projects with interconnection agreements, relies on stale utility data and ignores imports — [Utility Dive](https://www.utilitydive.com/news/nerc-overstates-reliability-risks-in-long-term-assessment-grid-strategies/814292/); [Goggin testimony, Mar. 17, 2026](https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Goggin_9c06568654.pdf)
- Evidence for the skeptics: NERC's own Summer 2026 assessment says multiple areas revised forecasts down for the slower-than-expected pace of large loads, while 58.5 GW of new resources "outpaced demand" — [NERC SRA 2026](https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf)
- NERC's reply: it used published criteria, probabilistic studies, reserve margins and risk scenarios — [Utility Dive](https://www.utilitydive.com/news/nerc-overstates-reliability-risks-in-long-term-assessment-grid-strategies/814292/). NERC also found 2025 peaks approached or exceeded forecasts in several areas — [NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)

#### 2. Is falling inertia a real constraint?

- **Mostly managed:** frequency metrics are "Improving" in the three main interconnections — [NERC SOR 2026 Technical Assessment](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)
- NERC's planning studies found zero critical inertia conditions and low UFLS likelihood at up to 17.9% non-synchronous penetration in the East (nadir 59.93 Hz), 42.9% in the West (59.65 Hz; 54.9% with DERs) and 65.7% in Texas — [NERC LTRA 2025](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)
- NREL judged significant frequency concerns unlikely in the East and West "in the coming decade" (written 2020) — [NREL](https://docs.nlr.gov/docs/fy20osti/73856.pdf)
- **Still a risk:** NERC's Executive Summary names "lower-inertia systems" among correlated system-wide stresses — [NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf). The Eastern UFLS margin trend is declining, though by only 0.003 Hz year over year, which NERC calls de minimis — [NERC SOR 2026 Technical Assessment](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf). MISO lists fewer synchronous resources as a stability concern — [MISO Reliability Imperative, 2026](https://cdn.misoenergy.org/2026%20Reliability%20Imperative%20Report744320.pdf). Oak Ridge/UTK work flags CAISO as a high-risk subregion and shows ERCOT relying on load-responsive reserves — [NHA summary, July 2026](https://hydro.org/wp-content/uploads/2026/07/July-2026-Markets-Design-Committee-Meeting-Summary.pdf)
- **The Iberian lesson is voltage, not inertia.** ENTSO-E's final report blames many interacting factors: oscillations, gaps in voltage and reactive control, differing voltage regulation practices, rapid output reductions and generator disconnections, and uneven stabilisation. These led to fast voltage rises and cascading disconnections — [ENTSO-E, Mar. 2026](https://www.entsoe.eu/publications/blackout/28-april-2025-iberian-blackout/)

#### 3. Mandate grid-forming capability?

- **For:** ERCOT mandates it for new batteries from Apr. 1, 2026 — [NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)
- **Against or cautious:** Plus Power asked ERCOT to limit the rule until location-specific studies are done [snippet] — [ERCOT filing](https://www.ercot.com/files/docs/2025/09/16/272NOGRR-29-Plus-Power-Comments-091625.pdf). Inverters providing "virtual inertia" must incur an opportunity cost by doing less of something else, such as de-loading from energy markets — [NHA summary of Oak Ridge/UTK work](https://hydro.org/wp-content/uploads/2026/07/July-2026-Markets-Design-Committee-Meeting-Summary.pdf)

#### 4. Which fleet is the reliability problem?

- **Thermal-first (Robb, NERC):** coal and gas falls from 62% of summer peak capacity to 48% by 2035, retirements cut on-site fuel, and the mix grows weather dependent — [Robb testimony, Mar. 17, 2026](https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Robb_90d31af898.pdf). Coal rose 31% in Fern's week — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67084)
- **Diversity-first (Goggin):** gas was the majority of generator outages in recent winter events, followed by coal. Wind and solar supplied 20-27% in SPP and about 23% in MISO at Fern peaks — [Goggin testimony](https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Goggin_9c06568654.pdf). NERC's own 2025 data show coal at 14.1% WEFOR and simple-cycle gas at 22.8% — [NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)
- **Emergency orders:** FERC and NERC credited 202(c) orders in part for Fern's performance — [T&D World](https://www.tdworld.com/reliability-and-resiliency/news/55407322/ferc-nerc-review-finds-bulk-power-system-improvements-during-winter-2026-arctic-cold-period). The D.C. Circuit held that a planning horizon is not necessarily an emergency, while leaving room for a future risk that requires action now — [ArentFox Schiff](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid)

#### 5. Are PJM's scarcity prices a true signal?

- **Monitor:** penalty factors drove 45.3% of the H1 LMP rise — [Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf). It says PJM often assumes less line capacity than exists, misapplying penalties about 94% of the time — [Reuters via Kitco](https://www.kitco.com/news/off-the-wire/2026-08-21/largest-us-grids-transmission-constraint-costs-surge-6-billion-2026). It calls ORDCs, fast-start pricing, reserve requirement increases and penalty factors "arbitrary mechanisms for raising prices," and shortage pricing a "massive wealth transfer" — [Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- **PJM:** "The (market monitor) is wrong in saying PJM reduces transmission line ratings," and PJM says it cannot replicate the cost impacts — [Reuters via Kitco](https://www.kitco.com/news/off-the-wire/2026-08-21/largest-us-grids-transmission-constraint-costs-surge-6-billion-2026)
- **Market design:** Aurora Energy's Julia Hoos warns of an "intervention doom loop." Jefferies expects reforms lowering capacity prices — [Utility Dive, July 15, 2026](https://www.utilitydive.com/news/pjm-capacity-auction-price-cap-reserve-shortfall/825282/). Constellation, Vistra, AlphaGen and Earthrise proposed a backstop at 100% of the requirement, $420/MW-day and 15-year terms — [POWER](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/). The monitor attributes $11.11/MWh of H1 cost to data centers in the capacity market — [MyChesCo](https://www.mychesco.com/a/news/regional/pjm-power-costs-jump-50-as-data-centers-drive-capacity-surge/)

#### 6. Can data centers really flex?

- **Yes, with incentives:** FERC's orders cover services for flexible large loads — [Orrick](https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies). SPP has a non-firm product — [Foley](https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/). Google raised a 100 MW PJM virtual power plant plan tenfold — [Canary Media, Oct. 22, 2026](https://www.canarymedia.com/articles/virtual-power-plants/google-plans-big-virtual-power-plant-in-energy-strapped-pjm-grid)
- **Limited:** Ember estimates only about 3% of global data center capacity can shift load by 2030, and that US shifting cuts peak by 0.1-0.6%. Onsite generation offers more: for two Texas sites, 2.7 GW against 0.55 GW from shifting — [Latitude Media, Oct. 29, 2026](https://www.latitudemedia.com/news/report-only-3-of-data-centers-will-shift-power-demand-by-2030/)
- **Operational reality:** DOE authority to direct backup generation exists, and PJM has not used it — [PJM, Oct. 15, 2026](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)

#### 7. Do batteries replace firm capacity?

- **Yes for evening peaks:** batteries covered CAISO's early-evening peak and kept prices low — [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review). NERC says batteries smooth ramps, reducing wear on older generators — [NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)
- **Not for multi-day stress:** gas sets the price once batteries run down — [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review). NERC says batteries are not a complete solution for winter storms — [NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)

#### 8. Interregional transmission as a substitute for capacity

- **For:** Goggin cites 137 GW of capacity need avoided across regions, over $175 billion, driven by diversity in peaks and outages — [Goggin testimony](https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Goggin_9c06568654.pdf)
- **Caution:** NERC says peak-weather conditions can limit regional energy sharing — [Robb testimony](https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Robb_90d31af898.pdf). PJM recalled exports and neighbours were also stressed in fall 2026 — [PJM](https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/)

### Inferences

- Adequacy: both sides are partly right. Near-term forecasts have been cut, yet PJM still operated in emergency procedures on warm October days. The skeptics' strongest point concerns long-term forecast inflation. The alarmists' strongest point is operational and regional, in PJM.
- Inertia: on measured evidence, US frequency performance has improved as batteries spread, though the risk is regional. Oak Ridge's work suggests ERCOT and CAISO depend on compensating services, while the East and wider West do not. The stronger current concerns are voltage, oscillations, ride-through and model quality. Iberia, the 1,132 MW oscillation trip and data center voltage events all point there.
- Penalty factors: this is the most investable dispute. If FERC or PJM changes constraint practice, nearly half of H1's LMP rise is in play. PJM's rejection means neither number should be treated as settled.
- Flexibility: "flexible" covers three different things: shifting compute, backup or onsite generation, and curtailment clauses. Ember's low number applies to the first only.
- Winter: selective statistics abound. Coal's rise in Fern and coal's 14.1% WEFOR are both true. One describes energy when called, the other availability over a year.

### Gaps

- Grid Strategies' report and Ember's report were not read directly, only coverage of them. Goggin's testimony was read in part.
- A flexibility study I intended to cite, Duke's "Rethinking Load Growth," could not be retrieved, so the pro-flexibility case lacks its usual quantitative anchor.
- The monitor's 94% claim appears in Reuters. I did not read the supporting monitor section (only Section 1 was retrieved).
- No independent third-party adjudication of the penalty-factor dispute was found.
- Plus Power's filing is snippet-level, and the Oak Ridge work was read only through NHA's meeting summary. Final NOGRR272 text was not read.

## What do newcomers commonly get wrong?

### Takeaway

Most errors come from mixing up units, institutions and time scales: MW against MWh, capacity against energy, inertia against frequency response, BA against RTO, and headline numbers against settlement reality.

### Cited Findings

- **"Inertia stops frequency falling."** It only slows the fall. Inertia is one of several grid services, and primary response does the arresting — [NREL](https://docs.nlr.gov/docs/fy20osti/73856.pdf)
- **"Grid-forming means inertia."** A 2024 PUCT filing says grid-forming inverters do not provide inertia but add stability [snippet] — [PUCT filing](https://interchange.puc.texas.gov/Documents/55845_46_1458008.PDF)
- **"Blackout risk means low inertia."** Iberia's final report centers on voltage and reactive control, oscillations and generator disconnections — [ENTSO-E](https://www.entsoe.eu/publications/blackout/28-april-2025-iberian-blackout/)
- **"Losing load is safe."** Sudden load loss raises frequency and voltage — [NERC incident review](https://www.nerc.com/globalassets/our-work/reports/event-reports/incident_review_large_load_loss.pdf)
- **"Inertia and reserve margin are the same problem."** They are not directly correlated. Data center load drops typically push frequency up, which is easier to manage than the downward drops that risk load shedding, though both swings wear synchronous generators — [NHA summary, July 2026](https://hydro.org/wp-content/uploads/2026/07/July-2026-Markets-Design-Committee-Meeting-Summary.pdf)
- **"Record peak" is one number.** PJM's July 2 peak is 162.6 GW at [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305) and about 168,000 MW preliminary at [PJM](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/). EIA's series also misses older records such as NYISO's 34.0 GW and MISO's 127.1 GW — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305)
- **"A capacity shortfall means blackouts."** PJM says a shortfall "does not necessarily mean" it cannot serve load, but that it would run with slimmer reserves and more risk — [PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)
- **"Auction price × MW is the customer bill."** It is not, because of self-supply and bilateral hedges — [PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)
- **"Cleared capacity growth means new plants."** PJM's 3,733 MW increase came mainly from higher accreditation factors and less unoffered capacity, with only 524.7 MW new or uprated — [PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)
- **"Nameplate is what shows up at peak."** 30.5 GW of new solar nameplate contributed 16.4 GW at peak — [NERC SRA 2026](https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf)
- **"High LMPs mean expensive fuel or tight supply."** A $2,000/MWh penalty factor can set a constraint's value when dispatch cannot control it — [PJM Manual 11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf). 45.3% of PJM's H1 LMP rise was this component — [Monitoring Analytics](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- **"Congestion cost" is one number.** See the $3.54 billion and $6 billion figures above, which measure different things — [Monitoring Analytics](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf); [Reuters via Kitco](https://www.kitco.com/news/off-the-wire/2026-08-21/largest-us-grids-transmission-constraint-costs-surge-6-billion-2026)
- **"NERC alerts are mandatory."** A Level 3 alert requires acknowledgement and reporting, but "does not create a mandatory obligation to take the Essential Actions" — [NERC alert](https://www.nerc.com/globalassets/programs/bpsa/alerts/level-3-computational-load-alert.pdf). Some summaries overstate this [snippet] — [MRO](https://www.mro.net/nerc-issues-critical-reliability-alert-as-emerging-large-loads-challenge-the-grid/)
- **"FERC set a national large-load rule."** It issued six tailored show-cause orders and no single rule, and they do not change any tariff yet — [Foley](https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/)
- **"Spring and fall are safe."** PJM ran emergency procedures in October with 61 GW out — [PJM](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)
- **"Peak is the hard hour."** PJM's stress concentrates at net-load peak after sunset — [PJM](https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/)
- **"Peak MW equals energy use."** Peak load is a snapshot of maximum load, while sales are energy over time — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67664)
- **"Reserve margin and operating reserves are the same."** Planning reserve margin (PJM's 20% target) is a years-ahead adequacy target — [PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf). Operating reserves are real-time MW tied to the largest contingency — [PJM Manual 13](https://www.pjm.com/-/media/DotCom/documents/manuals/m13.pdf)
- **"Wholesale price is the retail price."** Retail adds transmission, distribution and capacity costs — [EIA STEO, Oct. 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- **"ERCOT still prices scarcity through ORDC."** ORDC retired Dec. 5, 2025, replaced by ASDCs — [Yes Energy](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb)
- **"Winter outages are generation failures."** During Fern, ice and tree damage to distribution reportedly drove most of the more than 1 million customer outages at peak [secondary] — [Energy Central brief, citing EEI and Reuters](https://www.energycentral.com/energy-biz/post/gridwatch-weekly-intelligence-brief-for-the-electric-industry-7VOW7MhXZKDhTKj)

### Inferences

- Ask four questions of any grid number: which time scale, which footprint, which data series, and is it a transfer or a real cost.
- "Electricity follows contracts" fails physically. Example C shows flows split by impedance, so a cheap generator's output can be limited by a line it does not contract with.
- A $/MWh headline without a load factor is incomplete for capacity, as Example E shows.

### Gaps

- I found no survey or authoritative list of common misconceptions. This list is my synthesis from primary documents.
- The Fern distribution claim is secondary only and should be checked before use.

## Which leading indicators, data releases and calendar events do practitioners track?

### Takeaway

The near-term calendar is dominated by PJM's Dec. 9-15 auction and the March 2027 backstop, plus NERC's winter assessment and court and FERC action on large loads and 202(c). The best leading signals are outage levels, net-load margins, gas prices relative to the coal parity point, large-load event sizes, and how many planned megawatts actually arrive.

### Cited Findings

#### Dated calendar

- **Nov. 9, 2026:** PJM FRR capacity plan, DR sell offer plan and final DER plan deadlines — [PJM auction schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.pdf)
- **Nov. 10, 2026:** next EIA STEO — [EIA](https://www.eia.gov/outlooks/steo/)
- **About mid-November 2026:** NERC Winter Reliability Assessment. Last year's was dated November 2025 — [NERC 2025-26 WRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_wra_2025.pdf). The 2026-27 edition was not at the matching URL on Nov. 1.
- **Nov. 24, 2026:** Electric Power Monthly; the latest release (Oct. 23) carries August data — [EIA](https://www.eia.gov/electricity/monthly/)
- **Dec. 1, 2026:** new BAL-003 operating year begins, since the year runs Dec. 1 to Nov. 30 — [NERC](https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/rs/ba-fro-allocations-for-oy2026.pdf)
- **Dec. 5, 2026:** one year of RTC+B — [Yes Energy](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb)
- **Dec. 9-15, 2026:** PJM 2029/30 BRA window, results **Dec. 22** — [PJM auction schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.pdf). Also bounded by the collar — [OPIS](https://www.opis.com/resources/energy-market-news-from-opis/pjms-2028-2029-capacity-auction-clears-at-price-cap-for-third-time/)
- **About December 2026 to January 2027:** NERC LTRA; the 2025 edition arrived Jan. 29, 2026 — [POWER](https://www.powermag.com/nerc-warns-long-term-grid-reliability-risks-mounting-from-surging-demand-lagging-resources)
- **Year-end 2026:** Texas pause reportedly expires — [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)
- **Feb. 24 to Mar. 2, 2027:** PJM 2027/28 third incremental auction, results Mar. 9 — [PJM auction schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.pdf)
- **Mar. 1, 2027:** PJM backstop opens; bids close Mar. 28; target set Apr. 28; results May 10 — [PJM, Oct. 29, 2026](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/). All depend on FERC acting on the amended filing.
- **May 12-18, 2027:** PJM 2030/31 BRA, results May 25, returning to the normal schedule — [PJM auction schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.pdf)
- **May-June annually:** NERC SRA (May 2026 edition) — [NERC](https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf); FERC summer assessment (May 2026) [snippet] — [FERC](https://www.ferc.gov/sites/default/files/2026-05/Summer%20Assessment%202026%20Open%20Meeting_0520_1315.pdf); NERC SOR (June 24, 2026) — [NERC](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)
- **Summer 2027:** ERCOT Batch 1 applications open [snippet] — [ERCOT](https://www.ercot.com/files/docs/2026/06/18/Trending-Topics-ERCOT-s-New-Batch-Connection-Process-for-Large-Electricity-Users-v2.pdf)
- **Open-dated:** FERC action on show-cause dockets; Ninth and D.C. Circuit challenges to other 202(c) orders — [ArentFox Schiff](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid); NERC Project 2026-02 — [NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)

#### Recurring data

- **EIA:** STEO (monthly), Electric Power Monthly, EIA-860M generator inventory and EIA-930 Hourly Grid Monitor — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305); [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67925)
- **PJM Members Committee monthly deck:** LMP, shortage intervals, uplift, FTR funding and most congested facilities. The ten most congested facilities made up 87% of September 2026 congestion — [PJM, Oct. 28, 2026](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf)
- **PJM Inside Lines:** alerts and hot and cold weather reviews — [PJM](https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/)
- **PJM market monitor:** quarterly reports (Q2 posted Aug. 13, 2026) plus a reserve-shortage file and monthly wholesale cost data — [Monitoring Analytics](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026.shtml); [PJM, Oct. 28, 2026](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf)
- **ERCOT Monthly Outlook for Resource Adequacy (MORA)** — [NERC SRA 2026](https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf)
- **CAISO Western Energy Markets Observations** (first issue June 1, 2026) — [RE Global, secondary](https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/)

#### What the numbers mean and where they stand

- **WEFOR:** 9.2% in 2025 against a norm of 7-8%. Three months of 2025 were comparable to Uri and Elliott months — [NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)
- **UFLS margin and M-4/M-4.1 ratings:** a red rating on M-4.1 would come from any statistical decline or any UFLS activation from a sudden generation loss — [NERC M-4.1](https://nerc.com/comm/PC/Performance%20Analysis%20Subcommittee%20PAS%202013/M-4.1_Inertia_and_Rate-of-Change-of-Frequency.pdf)
- **Forward curves:** PJM West 2028 above $75/MWh. ERCOT North summer on-peak Cal-27 and Cal-28 fell about $25/MWh in six weeks. NP15 Cal-27 is $16/MWh above the 2026 average — [CBRE, Oct. 1, 2026](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)
- **Coal stocks:** about 100 million short tons at end-September 2026 against 105 a year earlier — [EIA STEO, Oct. 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- **Gas burn:** 43.7 Bcf/d forecast for summer 2026 and a record 46.1 Bcf/d for summer 2027 — [EIA, May 2026](https://www.eia.gov/todayinenergy/detail.php?id=67725)
- **Reserve-margin signals:** PJM's auction margin against target (14.7% against 20%) — [PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)
- **Large-load pipeline conversion:** ERCOT 474.7 GW requested, about 205 GW preliminarily Batch Zero eligible [snippet], 44 GW holding conditional capacity — [POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/); [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)
- **Storage arrival rate:** 8.3 GW added in H1 2026, 14 GW planned in H2 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67925)

### Inferences

Leading indicators, roughly in order of signal value for the next 12 months:

1. **PJM planned plus forced outages against forecast load in shoulder months.** October's 34% unavailable fleet is the new benchmark.
2. **Five-minute shortage intervals and days above $1,000/MWh.** These are early scarcity signals: 93 intervals in September and 32 days year to date.
3. **Size of large-load trip events relative to design contingencies.** 3,900 MW is the current high-water mark.
4. **Gas against the $3.26/MMBtu coal parity point,** for coal-gas switching and coal stock draw. EIA's 2027 forecast of $3.34 sits close to it.
5. **Whether the December BRA clears at the cap again.** A fourth cap would be unsurprising given $554.72 uncapped. The informative outputs are the shortfall, new-build MW and the uncapped simulation.
6. **Actual against planned MW** in EIA-860M, since plans routinely slip. 2026 battery plans imply a heavy second half.
7. **ERCOT's post-audit queue,** which matters more than the headline 474.7 GW.
8. **FERC's handling of the penalty-factor dispute,** which affects PJM price formation directly.

Timing estimate: the monitor's Q3 report is likely around mid-November, based on the Q2 posting date of Aug. 13.

### Gaps

- FERC's 2026 open-meeting dates could not be retrieved (ferc.gov blocked).
- MISO, SPP, NYISO, ISO-NE and CAISO calendars were not retrieved. This list is PJM-heavy as a result.
- NERC's WRA and LTRA release dates are inferred from prior years and are not announced dates in anything I read.
- PJM's auction schedule may move, and the file is a live workbook. The backstop dates depend on a pending FERC filing.
- I did not obtain ISO-level battery discharge or solar generation records for 2026. ERCOT's fact sheet and monthly reports were blocked.
- Whether FERC issued its 2026-27 winter assessment could not be determined.
