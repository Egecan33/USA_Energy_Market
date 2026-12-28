---
type: episode
title: Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power
show: Occam Edge
date: '2026-10-06'
duration_min: 22
episode_url: https://www.buzzsprout.com/2633191/episodes/19922715-structuring-gigawatts-flexibility-for-speed-to-power.mp3
transcript: '[[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)]]'
pillars:
- demand-load-growth
- transmission-interconnection
- storage-flexibility
- project-finance-development
tags:
- pillar/demand-load-growth
- pillar/transmission-interconnection
- pillar/storage-flexibility
- pillar/project-finance-development
signal: 3
sources:
- '[[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)]]'
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

> A report from the show's own brand proposes that AI data centers split their load into firm and flexible tranches and trade the flexible part for an earlier grid connection, which pays off fastest for low-value workloads.

[[Occam Edge]] · 2026-10-06 · [Listen](https://www.buzzsprout.com/2633191/episodes/19922715-structuring-gigawatts-flexibility-for-speed-to-power.mp3) · [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)|Transcript]]

## Summary

Two unnamed hosts walk through an October 2026 report by Royal Powers Energy and Occam Edge. They open with a July 2026 [[PJM Interconnection|PJM]] emergency in which, they say, 6.1 GW of commercial and industrial load was paid to shut down while no AI [[Data Center|data center]] did, because electricity is worth over a hundred times more to an AI campus than to a factory. Developers in PJM face three to five years for a connection. Building private generation instead costs about $2.2 billion per GW, saves perhaps 14 months, and brings its own gas pipeline, air permit and reliability problems, with [[Oracle]]'s Project Jupiter and [[SpaceX]]'s campuses as examples. The report's answer is a trade. A 500 MW request becomes a 400 MW firm senior tranche and a 100 MW subordinated tranche that the owner agrees to curtail for up to 30 hours a year for ten years, in return for an earlier service date. The price of that promise depends on the workload. The report calls the power price at which stopping beats computing the dispatch compute [[Heat Rate|heat rate]]: $18,378/MWh for frontier inference but $1,227/MWh for internal inference, so the ten-year cost is about $377 million or $15 million. Break-even is about nine months or under two weeks if only the flexible tranche connects early, and much less if it unlocks the whole campus. The hosts say hardware and software can deliver the drop, citing a 256-GPU test that cut power 25% for three hours. The missing piece is regulatory. [[Electric Reliability Council of Texas|ERCOT]] approved a controllable load framework and paused it, and PJM filed a rule that requires curtailment without offering speed. In their account the trade would also save developers $1.1 billion of on-site plant and lower rates for other customers. They want one utility to publish an explicit exchange rate of megawatts for months.

## Why It Matters

The useful idea is a way to price flexibility by workload rather than by campus, and to state the deal as megawatts of relief for months of earlier service. The dollar figures come from a report by the show's own brand, read out almost without challenge, and some do not reconcile with each other, so treat them as an advocate's illustration and rebuild the arithmetic before using it.

## Episode Map

- [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000000|0:00]] **The July 2026 [[PJM Interconnection|PJM]] emergency:** Industrial customers were paid to curtail while AI data centers kept running, which the hosts read as proof that ordinary price signals do not reach them.
- [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000231|2:31]] **Why self-build is a poor escape:** Three to five year waits push developers to on-site plants that cost about $2.2 billion per GW and meet pipeline, permit and commissioning trouble.
- [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000515|5:15]] **The cost of a month of delay:** The report turns a reported compute lease price into $933 million of lost value per 30 days for a 500 MW campus.
- [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000659|6:59]] **Firm and subordinated load tranches:** A 500 MW request is split into 400 MW firm and 100 MW curtailable for up to 30 hours a year over ten years.
- [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000914|9:14]] **Compute [[Heat Rate|heat rate]]:** A [[Strike Price|strike price]] for shutting down compute, which differs by a factor of about fifteen between frontier and internal inference.
- [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001202|12:02]] **The campus multiplier:** If 100 MW of flexibility relieves the [[Transmission Congestion|binding constraint]], the whole 500 MW campus may connect early.
- [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001340|13:40]] **Physical and virtual load shedding:** Batteries, home compute nodes, clock-speed control, paused batch jobs and moving work to other regions.
- [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001658|16:58]] **[[Frequency Regulation|Regulation]] as the bottleneck:** [[Electric Reliability Council of Texas|ERCOT]] paused its framework and PJM required curtailment without a faster service date.
- [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t002032|20:32]] **A published exchange rate:** One utility tariff that trades verified megawatts for months would let the structure be copied.

## Key Claims

- In [[PJM Interconnection|PJM]]'s July 2026 emergency, operators paid commercial and industrial customers to take 6.1 GW offline at a peak of about 168 GW, and according to the hosts no AI [[Data Center|data center]] shut down. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000027|Occam Edge 0:27]]; fact, medium confidence)
  > forcibly taking uh 6.1 gigawatts of power offline
- During the July 2026 PJM emergency AI data centers kept drawing power although, the hosts say, the [[US Department of Energy|Department of Energy]] had authorized PJM to order them onto their backup generators. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000054|Occam Edge 0:54]]; fact, medium confidence)
  > the Department of Energy specifically authorized PJM to order those data centers onto their backup generators
- Electricity is worth over a hundred times more to an AI data center than to an average manufacturing plant, so AI operators will pay grid penalties rather than turn off voluntarily. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000114|Occam Edge 1:14]]; opinion, low confidence)
  > currently worth over a hundred times what it's worth to an average manufacturing plant
- A utility in the PJM region would quote a new data center three to five years for a grid connection as of October 2026. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000231|Occam Edge 2:31]]; fact, medium confidence)
  > hands them a timeline of three to five years just to get a grid connection
- Building private [[Behind-the-Meter Generation|on-site generation]] for a data center costs about $2.2 billion per GW and might shorten the wait for power by only 14 months, even with flawless execution. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000304|Occam Edge 3:04]]; number, medium confidence)
  > capital expenditures of like $2.2 billion per gigawatt to build private generation
- On-site generation swaps electric grid delay for fossil fuel delay: [[Oracle]]'s Project Jupiter in New Mexico sent its developer a force majeure notice after a gas pipeline slipped by nearly six months over [[Right-of-Way|right-of-way]] disputes, with fuel cell air permits also pending. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000359|Occam Edge 3:59]]; fact, medium confidence)
  > got delayed by nearly six months, just right-of-way disputes
- An ungraceful power loss in a training cluster destroys checkpoint data, and resynchronizing tens of thousands of GPUs takes days of engineering time, so unreliable on-site power degrades the core product. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000501|Occam Edge 5:01]]; mechanism, medium confidence)
  > resynchronizing tens of thousands of GPUs after an ungraceful shutdown takes days of engineering time
- The report values delay with a compute lease price: it reads May 2026 public filings as [[Anthropic]] paying [[SpaceX]] $50 billion per GW-year, then applies a 60.8% realization rate for ramp-up to reach $933 million of lost value per 30 days on a 500 MW campus. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000558|Occam Edge 5:58]]; mechanism, low confidence)
  > The developer is still bleeding $933 million of lost value for every 30 days that campus sits idle
- The report proposes to split a 500 MW data center request like debt: a 400 MW senior tranche of firm power and a 100 MW subordinated tranche that the owner is contractually bound to curtail for up to 30 hours a year for ten years. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000752|Occam Edge 7:52]]; mechanism, high confidence)
  > agreeing to completely curtail or shut off that specific 100 megawatts for up to 30 hours a year
- In exchange for a guaranteed curtailable tranche, the proposal has the utility let a data center bypass long-lead transmission upgrades and energize the whole campus months or years earlier. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000806|Occam Edge 8:06]]; mechanism, medium confidence)
  > the utility lets them bypass the long lead transmission upgrades
- Dispatch compute [[Heat Rate|heat rate]] is the electricity price at which a data center operator does better by stopping work than by paying for power, just as a gas heat rate ties fuel cost to wholesale electricity value. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000920|Occam Edge 9:20]]; mechanism, high confidence)
  > the compute heat rate measures the economics of converting electricity into AI compute tokens
- The report puts the dispatch compute heat rate of frontier inference at $18,378/MWh, so committing 100 MW of it to 30 hours of curtailment a year for ten years costs an estimated $377 million in lost value. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001010|Occam Edge 10:10]]; number, low confidence)
  > The CHRD for Frontier Inference is a staggering $18,378 per megawatt hour
- Internal or self-hosted inference has a dispatch compute heat rate of only $1,227/MWh, so giving up 100 MW of it for ten years costs about $15 million and pays back in under two weeks of earlier service. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001112|Occam Edge 11:12]]; number, low confidence)
  > giving up 100 megawatts of that lower-tier compute over a decade only costs the developer about $15 million in lost value
- If 100 MW of verifiable flexibility relieves the exact transformer constraint that holds up a project, the utility may let the full 500 MW campus connect early, which cuts the frontier inference break-even from about nine months to about two. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001226|Occam Edge 12:26]]; mechanism, medium confidence)
  > relieves the exact transformer constraint holding up the project
- [[Computational Load|Data center load]] can also be moved off the stressed grid with distributed assets: the hosts cite [[Crusoe]] running modular units in Reno on used vehicle batteries and solar, and a [[Sunrun]] pilot that places small AI compute nodes in homes with solar and batteries. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001427|Occam Edge 14:27]]; fact, low confidence)
  > They are literally installing small, decentralized AI compute nodes directly into residential homes
- A live test, whose operator the episode does not name, cut the power use of a 256-GPU cluster by 25% for three consecutive hours without breaching its quality of service guarantees, by changing clock speeds and pausing delay-tolerant batch jobs. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001457|Occam Edge 14:57]]; fact, medium confidence)
  > They took a live cluster of 256 GPUs and successfully forced its power consumption down by 25% for three consecutive hours
- Software can shift AI work between regions by feeding wholesale power prices into the Kubernetes scheduler, so a price spike in PJM moves jobs to a region with cheap wind and leaves the original servers near idle. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001556|Occam Edge 15:56]]; mechanism, medium confidence)
  > integrate real-time wholesale electricity pricing APIs directly into the data center's Kubernetes clusters
- [[Electric Reliability Council of Texas|ERCOT]] approved a controllable load framework in June 2026 that resembled the flexibility-for-speed trade, then paused it by August after state directives to verify the data center loads behind the requests. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001736|Occam Edge 17:36]]; fact, medium confidence)
  > But by August, they had paused the entire program
- PJM filed a rule in August 2026 requiring new loads above 50 MW to accept curtailment in emergencies but offered no earlier service date in return, which the hosts say removes the developer's reason to be flexible. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001817|Occam Edge 18:17]]; fact, medium confidence)
  > they aren't offering an earlier service date in return for that mandated flexibility
- The hosts argue that each megawatt of load placed in a flexible tranche is a megawatt of peaking generation and high-voltage transmission a utility does not have to build for a few dozen hours of summer stress. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001934|Occam Edge 19:34]]; mechanism, medium confidence)
  > Every megawatt categorized in that flexible tranche is a megawatt of expensive peaking generation and high voltage transmission that they do not have to build
- A large data center that connects without new dedicated transmission spreads the network's fixed costs over more consumption, which the hosts say lowers rates for other customers. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001957|Occam Edge 19:57]]; mechanism, medium confidence)
  > their massive consumption helps spread out the fixed operational costs of the entire regional network

## Numbers

| Metric | Value | Unit | As of | Region | Speaker | Source |
| --- | --- | --- | --- | --- | --- | --- |
| [[PJM Interconnection\|PJM]] [[Peak Demand\|peak demand]] in the July 2026 emergency | 168 | GW | 2026-07 | PJM | Unclear speaker | [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000010\|Occam Edge 0:10]] |
| Commercial and industrial load curtailed in the July 2026 emergency | 6.1 | GW | 2026-07 | PJM | Unclear speaker | [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000027\|Occam Edge 0:27]] |
| Quoted wait for a new [[Data Center\|data center]] grid connection | 3 to 5 | years | 2026-10 | PJM | Unclear speaker | [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000231\|Occam Edge 2:31]] |
| Capital cost of private [[Behind-the-Meter Generation\|on-site generation]] | 2.2 | $ billion per GW | 2026-10 |  | Unclear speaker | [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000304\|Occam Edge 3:04]] |
| Time saved by on-site generation versus the grid | maybe 14 | months | 2026-10 |  | Unclear speaker | [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000319\|Occam Edge 3:19]] |
| Compute lease price reported between [[Anthropic]] and [[SpaceX]] | 50 | $ billion per GW-year | 2026-05 |  | Unclear speaker | [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000515\|Occam Edge 5:15]] |
| Gross deferred revenue per month of delay, 500 MW campus | 1.5 | $ billion per month | 2026-10 |  | Unclear speaker | [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000541\|Occam Edge 5:41]] |
| Lost value per 30 days of delay after a 60.8% realization rate, 500 MW campus | 933 | $ million | 2026-10 |  | Unclear speaker | [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000558\|Occam Edge 5:58]] |
| Dispatch compute [[Heat Rate\|heat rate]], frontier inference | 18,378 | $/MWh | 2026-10 |  | Unclear speaker | [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001010\|Occam Edge 10:10]] |
| Ten-year cost of curtailing 100 MW of frontier inference 30 hours a year | 377 | $ million | 2026-10 |  | Unclear speaker | [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001018\|Occam Edge 10:18]] |
| Dispatch compute heat rate, internal or self-hosted inference | 1,227 | $/MWh | 2026-10 |  | Unclear speaker | [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001058\|Occam Edge 10:58]] |
| Ten-year cost of curtailing 100 MW of internal inference 30 hours a year | about 15 | $ million | 2026-10 |  | Unclear speaker | [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001112\|Occam Edge 11:12]] |
| Power cut achieved on a live 256-GPU cluster for three hours | 25 | percent |  |  | Unclear speaker | [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001457\|Occam Edge 14:57]] |
| Load size above which PJM's August 2026 filing requires curtailment | 50 | MW | 2026-08 | PJM | Unclear speaker | [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001751\|Occam Edge 17:51]] |
| On-site plant spending a 500 MW developer would avoid under the trade | 1.1 | $ billion | 2026-10 |  | Unclear speaker | [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001856\|Occam Edge 18:56]] |

## Mental Models

- **Load as a debt stack:** Treat an [[Interconnection|interconnection]] request like a [[Regulatory Capital Structure|capital structure]]: a senior tranche that must always be served and a subordinated tranche that absorbs the stress first. The subordinated part is what buys better terms for the whole request. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000733|Occam Edge 7:33]])
- **[[Strike Price|Strike price]] by workload:** To the meter every megawatt is the same, but inside the building each workload has its own shutdown price. Sort jobs by that price, and offer the grid only the cheapest ones, as a hospital drops the lobby lights before the operating rooms. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000850|Occam Edge 8:50]])
- **Megawatts-for-months exchange rate:** Flexibility becomes a tradable product once a tariff states how many months of earlier service a given amount of verified relief earns. Without that rate a curtailment duty is only a cost. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t002045|Occam Edge 20:45]])

## Predictions

- [ ] Once a major utility publishes a tariff that trades verified megawatts of relief for months of faster [[Interconnection|interconnection]], structured flexibility will spread across the US grid almost at once. (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t002103|Occam Edge 21:03]])
  > this structured flexibility will scale across the [[National Grid|national grid]] practically overnight

## Disagreements

- **[[Behind-the-Meter Generation|On-site generation]] as the way around the queue:** Self-built power is slow, costly and hard to run, so trading flexibility for a grid connection is the better route. Against: Developers that build captive plants to bypass the utility (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000251|Occam Edge 2:51]])
- **Whether curtailment should be mandatory for new [[Large Load|large loads]]:** A curtailment duty without an earlier service date destroys the incentive to be flexible; the duty and the speed have to be exchanged for each other. Against: [[PJM Interconnection|PJM]]'s August 2026 filing that requires loads above 50 MW to accept emergency curtailment (Unclear speaker, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t001825|Occam Edge 18:25]])

## Concepts

- [[Speed to Power]]
- [[Load Flexibility]]
- [[Flexible Data Center]]
- [[Large Load Interconnection]]
- [[Data Center]]
- [[Behind-the-Meter Generation]]
- [[Off-Grid Data Center]]
- [[AI Inference Workload]]
- [[AI Training Workload]]
- [[Spatial Flexibility]]
- [[Temporal Flexibility]]
- [[Controllable Load Resource]]
- [[Emergency Demand Response]]
- [[Large Load Rate Impact]]
- [[Curtailment-Enabled Headroom]]
- [[Heat Rate]]
- [[Strike Price]]

## Entities

- [[PJM Interconnection]] (market)
- [[Electric Reliability Council of Texas]] (market)
- Occam Edge (company)
- Royal Powers Energy (company)
- [[Oracle]] (company)
- Blue Owl (company)
- [[SpaceX]] (company)
- [[Anthropic]] (company)
- [[Crusoe]] (company)
- [[Sunrun]] (company)

## Referenced Sources

- Structuring Gigawatts: Flexibility for [[Speed to Power]], Royal Powers Energy and Occam Edge (report, [[Occam Edge 2026-10-06 Structuring Gigawatts Flexibility for Speed to Power (Transcript)#^t000141|Occam Edge 1:41]])

## Open Questions

- The report's $50 billion per GW-year implies about $2 billion a month for a 500 MW campus, not $1.5 billion. What adjustment is missing from the episode?
- Which utility would first publish a rate of megawatts of relief for months of earlier service, and how would it verify the relief?
- What portion of a real AI campus is low-value internal inference that can be curtailed at about $1,227/MWh?
- Would 100 MW of flexibility really relieve the constraint for a full 500 MW campus, or only in special locations?
- At 100 MW for 30 hours a year over ten years, $18,378/MWh gives about $551 million and $1,227/MWh about $37 million, not the $377 million and $15 million quoted. What discounting or other adjustment does the report apply?
