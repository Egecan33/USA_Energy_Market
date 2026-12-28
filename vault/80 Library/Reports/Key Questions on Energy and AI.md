---
type: report
title: Key Questions on Energy and AI
publisher: International Energy Agency
year: 2026
url: https://www.iea.org/reports/key-questions-on-energy-and-ai
importance: core
fulltext: true
pillars:
- demand-load-growth
- generation
- retail-affordability
- natural-gas
- storage-flexibility
tags:
- pillar/demand-load-growth
- pillar/generation
- pillar/retail-affordability
- pillar/natural-gas
- pillar/storage-flexibility
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[International Energy Agency]] (2026). *Key Questions on Energy and AI*.

[Source](https://www.iea.org/reports/key-questions-on-energy-and-ai)

## Summary

This World Energy Outlook special report updates the [[International Energy Agency|IEA]]'s 2025 Energy and AI study through eleven questions on data centre demand, power supply and AI's effect on energy use. Global data centre consumption grew 17% in 2025 to 485 TWh, and consumption at AI-focused sites grew 50%. The Base Case still reaches about 950 TWh in 2030, around 3% of world electricity demand. Investment and project pipelines point higher, but the IEA keeps the case because financial and physical frictions limit near-term growth: memory chips, turbines, transformers and grid connections. After 2030 uncertainty widens, with possible upside.

Energy use per AI task is falling fast, yet reasoning, video and agentic uses need far more energy per task, so total demand still rises.

On supply, some US developers are turning to [[Behind-the-Meter Gas Generation|onsite gas]] because grid connections are slow. Reliable onsite supply needs 30% to 70% more capacity than demand, and its levelised cost sits above typical grid prices for large industrial loads in much of the United States. Three-quarters of the tracked onsite capacity had not started construction in February 2026. The IEA projects 15 to 27 GW of onsite gas for data centres by 2030, mostly in the United States, and 20 to 25 GW of onsite batteries.

On prices, retail price changes from 2019 to 2024 show only a weak relationship with [[Load Growth|demand growth]]. New load can raise prices in tight systems and lower unit costs where there is [[Effective Spare Capacity|spare capacity]]. Data centres run at high load factors but often use a lower share of their [[Installed Capacity Rating|nameplate capacity]], which can lead to oversized networks. The report's levers include better queue management, flexibility, new supply and clear cost allocation.

The last part estimates that an AI-driven GDP gain could raise global energy demand by 0.9% to 2.6% in 2035, and that known AI applications could save about 13.5 EJ if barriers fall. The IEA says these effects cannot simply be combined into one net figure.

## Question

How have the outlook for data centre electricity demand, the ways of powering data centres, their effect on electricity prices and the wider effects of AI on energy demand changed since the [[International Energy Agency|IEA]]'s 2025 Energy and AI report?

## Method

All 138 pages read, including annexes and references. Demand comes from a bottom-up model: shipments of servers, storage and network equipment ([[Interest During Construction|IDC]], Omdia, [[SemiAnalysis]] and others) set the installed stock, which is multiplied by power draw, utilisation and [[Power Usage Effectiveness|power usage effectiveness]] by data centre type and region, in four cases to 2035 (pp.105-106). The report adds satellite tracking of [[Behind-the-Meter Generation|onsite power]] plants and of 21 large US AI data centres, clustering of data centre sites (DBSCAN, 500 MW within 100 km), a reliability and levelised cost model for [[Behind-the-Meter Gas Generation|onsite gas]], a regression of daily share price co-movement between AI and energy companies before and after ChatGPT, and [[International Energy Agency|IEA]] demand models run on OECD estimates of AI-driven GDP gains. The retail price comparison is descriptive, with no causal identification.

## Findings

- The [[International Energy Agency|IEA]]'s Base Case has global data centre electricity use roughly doubling from 485 TWh in 2025 to about 950 TWh in 2030 (945 TWh in Table A.1, p.108). That is around 3% of global electricity demand in 2030 and slightly less than 10% of global [[Load Growth|demand growth]] to 2030 (p.24). Use at AI-focused data centres more than triples to around 465 TWh (p.26). In 2030 the other cases give 833 TWh (Headwinds), 868 TWh (High Efficiency) and 1,008 TWh (Lift-Off). For 2035 the table gives 1,193 TWh in the Base Case and 942 to 1,637 TWh across the cases, and labels the 2035 numbers exploratory. (p. 10)
  > consumption from data centres roughly doubling from 485 TWh in 2025 to 950 TWh in 2030
- For the United States, Table A.4 gives data centre consumption of 183 TWh in 2024 and 224 TWh in 2025, and projects 426 TWh in 2030 in the Base Case. US total installed data centre capacity rises from 52 GW in 2025 to 100 GW in 2030, against 114 GW and 226 GW for the world (Table A.2, p.109). The historical numbers are model estimates built up from IT equipment shipments (p.105). (p. 110)
  > United States 154 183 224 426
- Physical supply limits near-term growth. Analysts cited by the IEA estimate that current high-bandwidth memory production can support at most around 25 GW of AI-ready servers a year through 2027, broadly in line with Base Case additions, and the AI memory shortage could last at least until late 2027. Transformer lead times average two to three years, gas turbine deliveries could take around five years, and grid connections can take five to ten years in many jurisdictions (p.21). Damage to helium supply from Qatar in the 2026 Middle East conflict could add to the strain on chip making. Local opposition also counts: a [[Data Center]] Watch tally cited by the IEA has 20 US projects worth an estimated USD 98 billion blocked or delayed in the second quarter of 2025. Given these limits and local concerns, the high Lift-Off Case now looks closer to the Base Case in the near term, while uncertainty widens after 2030 (p.25). (p. 22)
  > maximum of around 25 GW of AI-ready servers per year through to 2027
- [[Electric Reliability Council of Texas|ERCOT]]'s [[Large Load|large load]] connection queue was around 63 GW in December 2024, about three-quarters of it data centres. It reached 130 GW four months later and over 230 GW by January 2026, against a record [[Peak Demand|peak demand]] of 85 GW. The IEA says pipelines alone are not a reliable indicator of future demand, because only a limited and uncertain share may be built. Another section cites 160 GW of ERCOT requests from data centres alone and says some requests may be speculative (p.36). (p. 27)
  > 2026, it had nearly doubled again to over 230 GW
- Simple AI text queries explain little of the planned build-out. [[Google]] reports 0.24 Wh for the median Gemini text prompt and OpenAI 0.34 Wh for the average ChatGPT query (2025 company disclosures). Even at what the IEA calls a generous 1 Wh average, 10 billion queries a day would use roughly 3.6 TWh a year, less than 1% of the 485 TWh data centres use today. The IEA reasons that most planned capacity must be meant for other work, such as model training, video and image generation, autonomous agents or enterprise use. It adds that none of the companies that published per-query figures has given a comparable breakdown of how its capacity will be used. The executive summary says energy use per AI task has dropped by at least an order of magnitude a year recently, while video, reasoning and agentic tasks can take hundreds or thousands of times more energy than simple text generation (p.9). (p. 33)
  > roughly 3.6 TWh. To put this in perspective, 10 billion queries per day
- The IEA projects that installed [[Behind-the-Meter Gas Generation|onsite gas]]-fired generation for data centres could reach 15 to 27 GW worldwide by 2030. After taking out the overbuild needed for reliability, that serves around 9 to 20 GW of data centre demand. In the United States, where the growth is mostly concentrated, onsite projects could cover 6% to 13% of the growth in data centre capacity to 2030 (p.58). The planned pipeline is much larger, at over 100 GW, and the IEA says it is uncertain how much of it will be built (p.49). (p. 57)
  > expand rapidly to 2030, reaching 15 GW to 27 GW globally
- Satellite tracking of 63 [[Behind-the-Meter Generation|onsite power]] plants for data centres, 50 GW in total, shows that most have not started construction. In February 2026, 75% of the capacity was still at the pre-construction stage (nearly 90% a year earlier), 10% was in site preparation and 11% had visible structures. Completed capacity stayed at its early 2025 level. Projects are concentrated almost entirely in the United States (p.51). (p. 52)
  > capacity had declined to 75%, while capacity under site preparation rose to 10%
- Onsite gas has to be oversized to reach data centre reliability. A gas turbine is generally available 85% to 95% of the year once forced outages and maintenance are counted (p.52), so a 1 GW data centre in an advanced economy needs roughly 1.3 to 1.7 GW of onsite capacity or more. Smaller units reduce the reserve needed. Turbines with 85% instead of 95% availability can raise the required capacity by 25% to 45%, depending on unit size and target. The overbuild mainly protects against independent turbine failures. A single gas pipeline can still take out every unit at once, which may call for [[Dual-Fuel Capability|dual-fuel]] turbines, liquid fuel stored onsite or diesel backup. (p. 53)
  > onsite generation capacity must be oversized to roughly 1.3 GW to 1.7 GW or more
- Even with gas at around USD 4/MBtu and 95% turbine reliability, the IEA puts the levelised cost of onsite gas power above typical grid prices for large industrial loads in much of the United States. Those prices can be as low as USD 60/MWh in some states, including Louisiana and Texas. At 85% availability the cost rises to roughly USD 180 to 220/MWh. In Europe, where gas averaged around USD 12/MBtu in 2025, it approaches USD 190 to 300/MWh at grid-like reliability, against the USD 150/MWh industrial users pay on average in the EU. The modelling assumes a 1 GW data centre with a 70% [[Load Factor|load factor]], 40% turbine efficiency, a 7% cost of capital and turbine costs of USD 1,450 to 2,500/kW depending on unit size (p.53). The IEA adds that onsite gas may not be faster than waiting for a grid connection. (p. 54)
  > USD 180/MWh to USD 220/MWh, significantly above prevailing prices for grid electricity
- Data centres helped drive the 2025 surge in gas turbine orders but were not its main cause worldwide. Buyers outside the United States made up nearly 60% of the market. Of the roughly 54 GW ordered by US buyers, around 10% was tracked as meant to power data centres directly. Another 24 GW was ordered in states with high or fast-growing data centre load. The IEA says that load may be a factor there, but orders also rose sharply in states without significant data centre capacity. Waits now extend to five years or more, and the leading producers can together make around 50 to 60 GW a year (p.55). (p. 54)
  > turbines ordered by stakeholders in the United States in 2025, around 10% were tracked as intended to power data centres directly
- Clusters of AI chips change load together, faster than onsite generators can follow alone. In one documented case an [[AI Training Workload|AI training]] block went from 6 MW to 30 MW in 0.25 seconds, while a typical [[Aeroderivative Gas Turbine|aeroderivative]] turbine needs around 5 minutes to reach full output after start-up and then ramps at around 50% of capacity a minute. Operators increasingly combine UPS units, batteries and capacitors to absorb the swings. The IEA projects longer-duration batteries at data centres growing from around 5 GW today to 20 to 25 GW by 2030, of which 10 to 12 GW in the United States (p.58). Rack power is also rising, from 130 kW in [[NVIDIA|Nvidia]]'s current Blackwell design to 600 kW in the announced Rubin design (p.40). The supply chain is concentrated: China provides 99% of refined gallium for power electronics and controls around 99% of [[Lithium Iron Phosphate Battery|LFP battery]] manufacturing capacity (p.44). (p. 56)
  > experienced a rapid load increase from 6 MW to 30 MW in just 0.25 seconds
- Electricity generation serving data centres is projected to double to over 1,000 TWh by 2030. Natural gas more than doubles to around 340 TWh, about 30% of the mix. Renewables grow by more than 200 TWh to 360 TWh, more than one-third (p.49). Nuclear rises from around 75 TWh to nearly 120 TWh, and coal, mainly in China, supplies about 20%. Data centre emissions double to around 350 million tonnes in 2035, still about 2% of global electricity sector emissions (p.13). Contracts look different from this physical mix: the tech sector signed around 40% of all corporate renewable power purchase agreements in 2025 (p.11). (p. 50)
  > to more than double to around 340 TWh by 2030, pushing its share of the global data centre
- Nuclear deals with AI companies differ in firmness. Power purchase agreements with existing plants came to 7.1 GW from 2024 through the first quarter of 2026, most of them with a positive [[Final Investment Decision|final investment decision]], and buyers are usually bound for up to 25 years (p.64). The 45 GW of [[Small Modular Reactor|small modular reactor]] capacity is largely in less formal off-take arrangements that are not yet backed by firm financing commitments. First commercial SMRs are expected around 2030 (p.48), and the IEA says any pullback by AI companies would be a serious setback for them. (p. 65)
  > the 45 GW of new small modular reactor (SMR) capacity contracted by AI‑focused tech companies has largely taken the form of less formal off‑take arrangements
- Across selected markets, changes in inflation-adjusted retail electricity prices from 2019 to 2024 show only a weak relationship with changes in electricity demand. US states with greater load growth generally did not see higher price increases, which the IEA calls consistent with Wiser et al. (2025). The comparison is descriptive and does not control for fuel prices, taxes, price [[Frequency Regulation|regulation]] or market structure (p.68). National and state averages may also hide local price effects where load growth is concentrated. (p. 69)
  > greater load growth generally did not see higher price increases, consistent with earlier empirical findings
- In recent [[PJM Interconnection|PJM]] capacity auctions, clearing prices reached the regulatory cap in successive rounds. The [[Independent Market Monitor|market monitor]], [[Monitoring Analytics]], named projected large data centre load additions as a key contributing factor. The IEA also lists supply and administrative causes: long [[Interconnection|interconnection]] queues and lower accreditation for parts of the gas fleet. The monitor also found that the new market design was implemented before it had been fully tested and that results were overly sensitive to modelling assumptions. PJM has since adopted interim measures, including stricter price limits. PJM load forecasts may include duplicate or speculative requests, and the 2026 load projection is lower than in the previous year's forecast even as long-term projections keep rising. (p. 69)
  > clearing prices reached the regulatory price cap in successive rounds
- Forward prices for [[ERCOT North Hub]] on-peak power were relatively flat through 2030 as of 5 March 2026, despite large seasonal swings. The IEA reads this as a market expectation that supply will keep pace with demand, not as evidence that data centres will have no effect on prices. Possible reasons it lists are rapid solar, wind and battery additions, doubt about how much queued load will appear, natural gas price assumptions and rules such as [[Texas Senate Bill 6|Senate Bill 6]]. Forwards also carry risk premia and lose liquidity at longer horizons (p.70). (p. 71)
  > forward prices are relatively flat through to 2030
- Data centres typically have high load factors (average load over peak load), in the order of 75% to 90%, which can help spread the fixed cost of plants and grids. They often have lower capacity utilisation (average load over [[Installed Capacity Rating|nameplate capacity]]). The hyperscale sites [[Electric Power Research Institute|EPRI]] examined averaged 75% of their grid-connected capacity over the year, and smaller [[Co-Location|colocation]] sites 57% (p.56). Equipment is installed in stages, future demand is uncertain and capacity is scarce, so operators tend to over-contract. That can oversize networks and reserves and block grid capacity that other loads could use (p.73). A high load factor also does not rule out price pressure, because the load can still add to the system peak. (p. 72)
  > Data centres typically have relatively high load factors, in the order of 75-90%
- Regulators or utilities in 24 US states have approved or proposed some mix of collateral for new data centre connections, stated ramp periods, [[Minimum Billing Demand|minimum billing demand]] for up to 20 years and early exit fees. The IEA expects such measures to move some of the financial burden away from utilities but says it is less clear how far consumers are protected. The rules may miss some fixed costs, including those from connections made before they took effect, few states have legislated full cost recovery from data centres, and [[Cost Shifting|cross-subsidy]] can still run in either direction. Virginia has approved a rate class for loads over 25 MW with load factors over 75%, effective January 2027 (p.76). The federal pledge signed by several large technology companies is voluntary and non-binding (p.77). (p. 64)
  > which consumers will be protected is less clear
- Citing its 2025 report, the IEA says that if data centre demand is flexible for between 0.1% and 1% of the hours in a year, current electricity systems have enough room for all new data centre capacity projected through 2035. Flexibility can come from onsite batteries or turbines, lower cooling load, or moving and deferring computing work. The third is hardest: colocation operators may not see their tenants' workloads, service agreements can carry strict penalties, and electricity is a small share of cost next to IT hardware that owners want to keep busy. Faster grid connection is likely to be a more attractive incentive than [[Demand Response|demand response]] payments (p.76). (p. 75)
  > 0.1-1% of the hours in a year, there is enough room in current electricity systems
- New capacity still gathers near existing hubs: worldwide, over half of the pipeline is in existing clusters. Data centres were 1.5% of global electricity use in 2025 but as much as 20% to 30% of demand in the states, metropolitan clusters or regions that host clusters (p.34). Of 21 very large US AI data centres studied by the IEA (600 MW to 5 GW nameplate), 19 are within 65 km of the centre of a city of at least 100,000 people, and their floor space and estimated capacity tripled within 18 months to more than 6 GW. In Virginia and Ohio nearly all future capacity will expand existing clusters, while most Texas additions fall in new clusters (pp.36-37). Pipeline figures include announced projects, and the IEA notes that not all of them get built. (p. 38)
  > IEA analysis revealed that 19 of these 21 hyperscale AI data centres in the United States
- IEA estimates imply USD 3.9 trillion of data centre investment between 2026 and 2030, of which about 20% is for energy (p.62). That is too large for AI companies' balance sheets alone, so how financial markets see AI returns will be a material factor in growth. Leading hyperscalers and neo-clouds have announced USD 715 billion of capital spending for 2026, up 75%, while market values across most of the AI chain stopped growing between October 2025 and February 2026, chip manufacturers excepted (pp.18-19). Since ChatGPT's launch, AI share prices show no statistically significant change in co-movement with most energy segments, including US utilities. The link strengthened most for makers of gas turbines and grid equipment and for US nuclear companies. The IEA does not attribute their results to data centres alone (p.60). (p. 18)
  > This is too large to be funded solely from the balance sheets of AI
- If AI lifts global GDP by 1.3% to 3.8% above baseline in 2035, as OECD modelling says it could, IEA models put global energy demand 0.9% to 2.6% (6 to 19 EJ) above current trends. The effect is smaller than the GDP gain in most regions because the gains sit largely in services and in richer countries, where energy demand responds less to income (pp.12, 98). The IEA calls these cases exploratory and leaves them out of its World Energy Outlook scenarios (p.101). It adds that energy policies and technology developments affect energy demand much more than this AI growth boost does (p.12). (p. 98)
  > We estimate that global energy demand could rise by 0.9% to 2.6%, or by 6 EJ to 19 EJ
- Scaling up known AI applications in end-use sectors could save about 13.5 EJ of energy by 2035, compared with total energy consumption of around 450 EJ today (p.85). This is a potential that depends on removing barriers, not a forecast. Energy firms surveyed by the IEA name the lack of digital skills as the largest barrier (p.84). Another is regulation: many utilities earn an approved return on capital spending, which favours physical assets over software even where software could bring comparable or lower-cost system benefits (p.83). (p. 79)
  > they could unlock energy savings to the tune of 13.5 EJ by 2035

## Mental Models

- **Two ratios for one data centre:** [[Load Factor|Load factor]] is average load over [[Peak Demand|peak load]]. Capacity utilisation is average load over [[Installed Capacity Rating|nameplate capacity]]. A site can score high on the first and low on the second. The first supports spreading fixed costs over more energy, while a low second ratio means reserved capacity sits idle, so the two can push affordability in opposite directions (pp.72-73).
- **Same [[Load Growth|load growth]], different price effect:** In a tight system new load calls on costlier plants, adds [[Transmission Congestion|congestion]] and brings forward investment, so prices can rise. In a system with [[Effective Spare Capacity|spare capacity]] the same load raises the use of existing assets and spreads fixed costs, so unit costs can fall. The report ties the direction to spare capacity, the pace and location of growth, market design and [[Frequency Regulation|regulation]] (pp.68, 77).
- **Reliability overbuild:** [[Behind-the-Meter Generation|Onsite generation]] without grid backup needs enough spare units to cover outages: roughly 1.3 to 1.7 GW or more of turbines for 1 GW of load. The ratio falls with smaller units and higher availability. It mainly guards against failures that are independent of each other. A shared gas pipeline is a common failure that more turbines do not fix (pp.52-53).
- **Demand from server shipments:** For servers, E = (Pmax - Pidle) x u + Pidle, where Pmax is maximum operating power draw, Pidle is power drawn when idle and u is the utilisation rate. For each region, data centre demand is the sum over data centre types of (servers + storage + network electricity) x [[Power Usage Effectiveness|PUE]] (p.106). Reader's check with the world totals in Table A.1: 352 TWh of IT use x a PUE of 1.38 is about 486 TWh, against 485 TWh reported for 2025.
- **Efficiency, uptake and capability:** AI energy demand is the result of three moving trends: energy per task falls, the number of users and uses grows, and new capabilities open far more energy-intensive uses. Lower cost per task can also feed adoption, which the report calls the [[Jevons Paradox|Jevons paradox]] (pp.9, 28). A falling figure per query therefore says little about total demand.
- **Financial mix and physical mix:** A [[Power Purchase Agreement|power purchase agreement]] fixes what a data centre buys, not what serves it. The contracted plant may be far away or generate at other hours, so the grid often meets the load with other sources such as gas or coal. [[Hourly Matching|Hourly matching]] narrows the gap. [[International Energy Agency|IEA]] analysis finds that matching up to 80% of hours with wind, solar and batteries can be broadly cost-competitive with annual matching, while nearly full matching typically costs more (p.46).
- **Shallow and deep connection charges:** A shallow charge covers only the direct connection to the grid. A deep charge also makes the new user pay for upstream reinforcement that the connection triggers. Together with the tariff level, this decides how much fixed cost is recovered from the new load, so minimum bills and long contracts alone do not settle the question (pp.64, 76).

## Limitations

- Projections are scenarios built on IT industry shipment forecasts, and the 2035 numbers are labelled exploratory. The report notes that data on the sector remain patchy (p.18).
- Key inputs are commercial or third-party datasets (Omdia, [[Interest During Construction|IDC]], [[S&P Global]], [[BloombergNEF|BNEF]], Global Energy Monitor, McCoy). Server lifetimes, power draw, idle ratios and utilisation are based on US estimates and applied more widely (p.105).
- The retail price chart is descriptive, ends in 2024 and uses national or state averages, so it cannot show the effect of data centres on local prices (pp.68-69).
- The [[Behind-the-Meter Gas Generation|onsite gas]] cost results rest on stated assumptions (40% efficiency, 7% cost of capital, 70% [[Load Factor|load factor]], given turbine prices). The report cites tracker and battery market data but does not set out how the 15 to 27 GW projection was derived from the pipeline.
- The load factors in Figure 8.5 come from a dataset of large data centres in the United Kingdom (p.73), and the utilisation figures from sites [[Electric Power Research Institute|EPRI]] examined, so they may not describe US sites in general.
- Some figures disagree inside the report. The energy demand effect of AI-driven growth is 1-4% in the executive summary (p.12) but 0.9-2.6% in the chapter, where 1.3-3.8% is the GDP effect (pp.98, 102). Data centre demand in 2035 is 700 to 1,700 TWh on p.100 but 942 to 1,637 TWh in Table A.1. The 2025 share of global electricity demand is 1.5% on p.34 and around 1.7% on p.66. Industrial robot installations in 2024 are 550,000 on p.91 and 55,000 on p.94.
- The onsite gas pipeline is given as over 100 GW planned (p.49), as 5.6 GW under construction plus more than 70 GW in development plus 21 GW proposed (p.51), and as more than 75 GW (p.52). The sections cite different editions of the Global Energy Monitor tracker.
- Several peer reviewers work for companies with a stake in the topic, including [[Amazon]], [[Google]], [[Microsoft]], [[NVIDIA]], [[GE Vernova]], [[Hitachi Energy]] and [[Emerald AI]] (pp.3-4). The [[International Energy Agency|IEA]] says the report reflects the views of its Secretariat.
- Chart values, such as the regional shares of [[Load Growth|demand growth]] and the cost curves for onsite gas, are not readable in the extracted text and were left out. A line of text is also missing where page 41 runs into page 42.
- Chapter 10 (physical AI and robotics) and the case studies in chapter 9 were read but are covered only briefly here, because they fall outside the document's pillars.
- The effects of the 2026 Middle East conflict on data centre fuel choices and siting are described as still unknown (p.12).

## Implications

- Queue and pipeline totals should not be used as demand forecasts. The [[International Energy Agency|IEA]] backs stricter readiness tests, larger upfront financial requirements, use-it-or-lose-it rules for reserved capacity and better data on load ramps (pp.27, 74).
- The IEA suggests system operators explore non-firm connections and reward [[Demand Response|demand response]] with faster connection (p.14).
- [[Behind-the-Meter Gas Generation|Onsite gas]] should be judged on full cost and time, including overbuild, turbine lead times, permitting and gas pipeline capacity. The report says it may end up no faster than waiting for the grid (p.54).
- [[Co-Location|Co-location]], [[Behind-the-Meter Generation|onsite generation]] and direct supply contracts need checking for cost shifts. Diverting an existing plant's output or reducing network use can raise costs for other consumers (p.75).
- Tariff protections should be tested against all fixed costs of serving the load, because protecting utilities does not by itself protect other ratepayers (p.64).
- [[Small Modular Reactor|Small modular reactor]] and next-generation geothermal developers may depend more on continued AI demand than owners of existing nuclear plants with firm contracts. The IEA sees an important role for public support and public capital in these early-stage projects (pp.64-65).

## Concepts

- [[Data Center]]
- [[Hyperscale Data Center]]
- [[Load Growth]]
- [[Long-Term Load Forecast]]
- [[Supply-Constrained Load Forecast]]
- [[Load Interconnection Queue]]
- [[Speculative Load]]
- [[Large Load Interconnection]]
- [[Behind-the-Meter Gas Generation]]
- [[Behind-the-Meter Generation]]
- [[Levelized Cost of Energy]]
- [[Forced Outage Rate]]
- [[Speed to Power]]
- [[Battery Energy Storage System]]
- [[Load Factor]]
- [[Data Center Utilization]]
- [[Power Usage Effectiveness]]
- [[Large Load Tariff]]
- [[Minimum Billing Demand]]
- [[Cost Shifting]]
- [[Large Load Rate Impact]]
- [[Average Retail Price]]
- [[Flexible Data Center]]
- [[Demand Response]]
- [[Power Purchase Agreement]]
- [[Hourly Matching]]
- [[Small Modular Reactor]]
- [[Co-Location]]
- [[AI Training Workload]]
- [[AI Inference Workload]]
- [[Reliability Pricing Model]]
- [[Forward Curve]]
