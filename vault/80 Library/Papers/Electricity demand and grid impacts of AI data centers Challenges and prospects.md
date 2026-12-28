---
type: paper
title: Electricity demand and grid impacts of AI data centers Challenges and prospects
authors:
- Xin Chen
- Xiaoyang Wang
- Ana Colacelli
- Matt Lee
- Le Xie
year: 2026
venue: Nexus
doi: 10.1016/j.ynexs.2026.100162
url: https://doi.org/10.1016/j.ynexs.2026.100162
importance: recent
fulltext: true
pillars:
- demand-load-growth
- grid-fundamentals
- transmission-interconnection
- reliability-resilience
tags:
- pillar/demand-load-growth
- pillar/grid-fundamentals
- pillar/transmission-interconnection
- pillar/reliability-resilience
signal: 3
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

Xin Chen, Xiaoyang Wang, Ana Colacelli, Matt Lee, Le Xie (2026). *Electricity demand and grid impacts of AI data centers: Challenges and prospects*. Nexus.

[doi:10.1016/j.ynexs.2026.100162](https://doi.org/10.1016/j.ynexs.2026.100162)

## Summary

Authors from Texas A&M and Harvard review what is known about AI data centers as electric loads. They first describe the hardware: racks that draw 30 to over 100 kW against 7 to 10 kW in ordinary data centers, uninterruptible power supply (UPS) systems with several operating modes, and cooling. They then compare load patterns. Training runs near peak for days or weeks with fast swings between computing and communication steps, fine-tuning is burstier, and inference is short, irregular and follows user activity.

The core of the paper sorts the grid problems by timescale. Over years, many regional grids need upgrades that often take 5 to 10 years before they can host large sites. Over hours to weeks, bursty load is hard to forecast, may need more reserves, and is expected to push up capacity and energy prices. Over seconds and less, power electronics can disconnect during voltage dips, and multiple sites could trip together. [[Electric Reliability Council of Texas|ERCOT]] work cited here shows a 2,700 MW loss of such load could push frequency to 60.4 Hz. The authors add their own simulations, in which fast swings may be smoothed or amplified on the way to the grid, depending partly on rectifier control settings. Cybersecurity, carbon and water are covered more briefly.

The solutions are grouped by actor. Grid operators can forecast jointly with data centers, build better dynamic models, set [[Ride-Through|ride-through]] and ramp standards, and use contracts rather than prices alone for [[Demand Response|demand response]]. Data centers can shift work, combine storage types and use on-site resources. End users could accept slower answers for a discount, which the authors name AI Demand Response. The authors call cost allocation and risk sharing major barriers, and want rules that charge data centers for the costs they cause and reward verified flexibility.

## Question

What are the electrical characteristics of AI [[Data Center|data center]] loads, what problems do they create for power grids across planning, operating and real-time timescales, and what can grid operators, data centers and AI users do about them?

## Method

Narrative literature review with 184 references; no search or selection method is described. The authors add a frequency analysis of open GPU power data and electromagnetic transient simulations in PSCAD, using one open-source [[Data Center|data center]] model that Texas A&M and [[Electric Reliability Council of Texas|ERCOT]] developed, with one-minute measured GPU profiles as input, two rectifier control settings and no cooling load. The text used is arXiv version 6 of August 4, 2026, not the published Nexus article. All 28 pages were read.

## Findings

- AI racks are far denser than ordinary ones: 30 kW to over 100 kW per rack against a typical 7 to 10 kW, with an average above 60 kW in dedicated AI facilities. [[NVIDIA]]'s GB200 NVL72 server reaches about 120 kW per rack. (p. 3)
  > uses 7-10 kilowatts (kW), an AI-capable rack can demand 30
- IT equipment typically takes 40% to 50% of a [[Data Center|data center]]'s electricity, cooling about 30% to 40% and other facilities the remaining 10% to 30%, according to a 2024 [[Electric Power Research Institute|EPRI]] white paper. In AI data centers the IT share typically exceeds 60%. The split varies substantially with design, climate and use. (p. 6)
  > typically accounts for 40-50% of total load. Cooling systems
- EPRI's 2024 estimate, cited in the paper, gives inference about 60% of the AI energy footprint, training 30%, and model preparation and fine-tuning the remaining 10%. Other cited sources differ, with one putting inference at up to 90% of a model's lifecycle energy. The authors expect inference to take a growing and potentially dominant share. (p. 8)
  > stage represents a dominant share of approximately 60% of
- Large GPU clusters can swing by hundreds of megawatts within seconds. In training, the swings come from many GPUs working in step and alternating between a power-hungry computation phase and a lighter communication phase. (p. 2)
  > can produce power fluctuations of hundreds of megawatts
- Public data on AI power use come mainly from laboratory-scale tests and GPU-level measurements. Full-scale operating data from commercial AI data centers are not publicly available, which the authors name as a research gap. (p. 9)
  > consist of laboratory-scale experiments and GPU-level
- The authors project a sustained rise in demand that many regional grids cannot host without extensive transmission and distribution upgrades. Those upgrades often take 5 to 10 years to plan, permit and build. (p. 10)
  > distribution upgrades, which often require 5-10 years for
- [[Texas Senate Bill 6]] (2025) set new [[Interconnection|interconnection]] terms for [[Large Load|large loads]] such as data centers above 75 MW in [[Electric Reliability Council of Texas|ERCOT]]: disclosure of similar requests, reporting of on-site backup generation, a screening study fee of at least $100,000, proof of [[Site Control|site control]] and a financial commitment to cover transmission infrastructure costs. (p. 10)
  > payment of a minimum $100k transmission screening study
- [[PJM Interconnection|PJM]]'s capacity price for the 2026-2027 [[Delivery Year|delivery year]] was $329.17/MW-day, more than ten times the $28.92/MW-day of 2024-2025. The paper names rapid data center growth as a major contributing factor, citing PJM and an IEEFA article. It gives no estimate of how much of the increase data centers caused. (p. 11)
  > the 2026-2027 delivery year increased to $329.17/MW-day
- Large and fast load changes may mean that grid operators need to hold more spinning and [[Non-Synchronized Reserve|non-spinning reserve]], which increases operating costs. Accurate forecasting remains difficult because AI workloads have complex, non-cyclic patterns, and many predictors, such as job queue status, are visible only inside the data center. (p. 11)
  > may need to maintain elevated spinning and non-spinning
- Voltage sags can affect AI data centers more directly than frequency changes. For a constant computing load, lower grid voltage makes the converter draw more current, which can trip current limits and protection. In one example strategy the UPS stays on direct grid supply at 0.9 to 1.0 [[Per-Unit Voltage|per unit]] voltage, switches to double conversion at 0.7 to 0.9, and moves to battery below 0.7. (p. 12)
  > the rectifier or upstream converter to draw higher current I,
- ERCOT event studies cited in the paper show that losing 2,700 MW of large electronic load at once can push [[Grid Frequency|system frequency]] up to 60.4 Hz. Conventional generators may fail to ride through at that level, potentially leading to cascading events. ERCOT has considered [[Ride-Through|ride-through]] requirements for large data center and crypto-mining loads. (p. 11)
  > 2700 MW of such loads can drive system frequency up to 60.4
- In 2024 a protection system failure in Virginia's Data Center Alley caused 60 of more than 200 data centers to disconnect suddenly and move to on-site generators. The utility had to cut generation quickly to avoid cascading outages, according to the paper, which cites Reuters. It was not a cyberattack. (p. 14)
  > protection system failure caused 60 out of more than 200 data
- In the authors' own simulations, grid-side power closely followed the [[IT Load|IT load]] for slow changes. For fast changes the result depended on the rectifier's control settings: a low-damping controller may amplify swings and overshoot, while a high-damping one tends to smooth them. More damping can also slow the controller's response. (p. 13)
  > may amplify rapid power variations and produce transient
- Price signals alone may not make AI data centers flexible. High sunk capital costs and lucrative workloads mean that delaying work can cost more than [[Energy Arbitrage|energy arbitrage]] saves, and deferred work may all return once prices fall and create a second peak. The authors see contracts, incentives and penalties for predefined flexibility as a promising direction. (p. 17)
  > Moreover, AI data center operators can be relatively insensitive
- The authors argue that tariffs and market rules should follow [[Cost Causation|cost causation]]. Operators and regulators may need to separate firm, inflexible load from load that can be interrupted or shifted, charge the first its share of new costs and pay the second for verified flexibility, without spreading AI infrastructure costs over existing customers who neither cause nor benefit from the growth. They call the detailed design an open problem. (p. 11)
  > should avoid broadly socializing AI infrastructure costs
- The paper proposes 'AI [[Demand Response]]', in which AI users accept bounded delays, smaller models or lower-tier hardware in return for discounts or credits, or face time-varying prices. The authors say it should not be applied uniformly, since many enterprise customers have strict service agreements. No test or size estimate is given. (p. 20)
  > termed “AI Demand Response” (AI-DR), is proposed
- If projected AI demand does not appear, some grid investments may become underused or stranded. If investment is delayed, grid limits may slow data centers and raise reliability risks. The authors call cost allocation and risk sharing major barriers, and suggest phased investment and adaptive planning. (p. 22)
  > investments may become underutilized or stranded
- US data centers used 176 TWh in 2023, or 4.4% of US electricity. The cited [[Lawrence Berkeley National Laboratory|Berkeley Lab]] report projects a range of 325 to 580 TWh by 2028 depending on the growth scenario. Worldwide, the [[International Energy Agency|IEA]] counts about 415 TWh in 2024 and projects around 945 TWh by 2030. (p. 23)
  > 580 TWh by 2028, contingent upon various growth scenarios
- A 100 MW data center in the US uses around 2 million liters of water a day on average, according to the IEA. A Phoenix case study cited in the paper found that cooling choices with better [[Energy Efficiency|energy efficiency]] may use more water, so the two should be judged together. (p. 15)
  > the U.S. consumes around 2 million liters of water per day
- Some flexibility is already contracted or tested. A 2025 press report cited in the paper puts [[Google]]'s utility agreements at about 1 GW of data center demand response during grid stress, and a field trial in Phoenix cut the power of an AI cluster during peak events. Cited research finds that shifting AI work in time can lower operating costs by up to 12% and carbon emissions by about 10%. (p. 21)
  > 1 GW of data-center demand-response capacity during
- Yearly renewable power contracts and certificates can lower a data center's reported emissions, but they may not ensure carbon-free supply in every operating hour. The IEA puts emissions from data center electricity use at 180 million tons in 2024 and projects 300 million tons by 2035, worldwide. (p. 14)
  > ensure that data centers are physically supplied by carbon-free
- Cyber intrusions could turn into physical grid problems. Attackers who manipulate workload scheduling, battery or cooling controls, or demand response signals could create sudden load changes, and repeating load patterns could excite natural oscillations of the grid. The paper presents these as risks and cites no such attack. (p. 14)
  > may translate into large and fast physical power disturbances,
- Data centers can also worsen local power quality. Their switching power electronics inject harmonics that can add up across thousands of racks, and the paper names overheating, faster wear and electrical fires as risks for nearby equipment. It cites a 2024 [[Bloomberg]] analysis of sensors in more than 700,000 homes that found a strong correlation, with effects within 20 miles of major data center clusters. (p. 13)
  > proximity to data centers and declining power
- [[Computational Load|Data center load]] is concentrated. Fifteen states, led by Virginia, Texas and California, held an estimated 80% of US data center load in 2023, according to the cited EPRI paper. The authors say this clustering intensifies local grid stress. (p. 10)
  > an estimated 80% of the national data center load in 2023

## Mental Models

- **Three timescales of one load:** Sort any [[Data Center|data center]] question by timescale: years (planning and [[Interconnection|interconnection]]), hours to weeks (dispatch, reserves and prices), and sub-seconds to minutes ([[Ride-Through|ride-through]] and stability). The paper describes different problems on each, and stresses that the three are interrelated.
- **Self-protection that adds up to a grid event:** A data center may disconnect during a grid disturbance to protect its own equipment. Where many sit in one region, a common disturbance could make several leave almost at once, and the sudden loss of load can cause large frequency and voltage swings. The paper's answers include ride-through requirements and staged [[Service Reconnection|reconnection]].
- **Opportunity cost beats the power price:** When the equipment is a large sunk cost and the work is very profitable, a high power price may not be enough to delay it. Look for contracts that specify curtailable load, duration, ramp limits and recovery, instead of assuming a price response.
- **Match the storage type to the speed of the swing:** The authors sketch a hybrid setup: supercapacitors for milliseconds to seconds at the rack, flywheels for seconds to minutes at the cluster, and batteries for minutes to hours at the facility. It is offered as a potential configuration, without a cost comparison.
- **Build-time mismatch:** Data centers can often be planned and built within a few years, while transmission, substations and new generation may take substantially longer. Developers need power on time and utilities must show that investments are prudent, so uncertainty over real demand sits between them.

## Limitations

- This is a narrative review. The paper does not describe how sources were chosen, and it gives no confidence levels for the figures it repeats.
- The energy figures for training GPT-3 and GPT-4 (1.29 GWh and over 50 GWh) are third-party estimates. A footnote on page 7 says OpenAI does not officially disclose them.
- Several facts rest on news stories, vendor papers or company blogs, for example the UPS [[Ride-Through|ride-through]] proposal from Eaton, the [[Google]] flexibility agreements and the per-rack power of [[NVIDIA]] servers.
- The simulations use one [[Data Center|data center]] model, one-minute GPU profiles, two control settings and no cooling load. They illustrate a mechanism and do not measure a real facility.
- The [[PJM Interconnection|PJM]] comparison is between 2024-2025 and 2026-2027 and leaves out the year between. The paper does not separate data center effects from other causes.
- Interests: Le Xie is a member of PJM's Board of Managers, and a disclaimer says the views are the authors' own and not PJM's. The work was partly funded by Texas A&M's Consortium on AI and Large [[Load Flexibility|Flexible Load]]. Two of the authors helped develop the simulation model with [[Electric Reliability Council of Texas|ERCOT]].
- The registry points to the published article in Nexus. The text read here is the arXiv version, and the two were not compared.

## Implications

- Ask about [[Ride-Through|ride-through]] settings, [[Service Reconnection|reconnection]] delay and ramp limits as separate items when reviewing a large-load connection, because hourly flexibility does not answer them.
- Treat a [[Data Center|data center]]'s [[Demand Response|demand response]] promise as a contract question: which workloads can wait, for how long, and how the recovery is limited.
- Go to the original source ([[Electric Power Research Institute|EPRI]], [[International Energy Agency|IEA]], [[Lawrence Berkeley National Laboratory|Berkeley Lab]], [[Electric Reliability Council of Texas|ERCOT]], [[PJM Interconnection|PJM]]) before citing the figures collected here.
- Facility-level load data would be worth seeking out, since the authors say public data stop at the GPU and laboratory level.

## Concepts

- [[Data Center]]
- [[Hyperscale Data Center]]
- [[Computational Load]]
- [[AI Training Workload]]
- [[AI Inference Workload]]
- [[Power Usage Effectiveness]]
- [[Large Load Interconnection]]
- [[Load Interconnection Queue]]
- [[Batch Study]]
- [[Co-Location]]
- [[Load Ride-Through]]
- [[Large Load Loss Event]]
- [[Uninterruptible Power Supply Transfer]]
- [[Grid Frequency]]
- [[Operating Reserve]]
- [[Short-Term Load Forecast]]
- [[Capacity Market]]
- [[Demand Response]]
- [[Flexible Data Center]]
- [[Temporal Flexibility]]
- [[Spatial Flexibility]]
- [[Four Coincident Peak]]
- [[Cost Causation]]
- [[Large Load Tariff]]
- [[Stranded Cost]]
- [[Hourly Matching]]
- AI Demand Response
- Electromagnetic Transient Model
- Forced Oscillation
- Water Usage Effectiveness
- [[Power Purchase Agreement]]
- [[Resource Adequacy]]
- [[Reliability Pricing Model]]
- [[Load Flexibility]]
