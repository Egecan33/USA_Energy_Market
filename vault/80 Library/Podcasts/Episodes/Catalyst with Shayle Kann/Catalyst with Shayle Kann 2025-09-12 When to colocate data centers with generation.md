---
type: episode
title: Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation
show: Catalyst with Shayle Kann
date: '2025-09-12'
duration_min: 37
episode_url: https://traffic.megaphone.fm/PSMI9482112242.mp3?updated=1757652652
transcript: '[[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)]]'
guests:
- Brian Janous
pillars:
- demand-load-growth
- transmission-interconnection
- storage-flexibility
- generation
tags:
- pillar/demand-load-growth
- pillar/transmission-interconnection
- pillar/storage-flexibility
- pillar/generation
signal: 4
sources:
- '[[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)]]'
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

> [[Data Center|Data center]] developer Brian Janous argues that on-site prime power is usually a costly detour, because connecting a load is a peak-capacity problem that storage, [[Demand Response|demand response]] and grid upgrades can solve faster.

[[Catalyst with Shayle Kann]] · 2025-09-12 · Guests: [[Brian Janous]] (Co-founder and chief commercial officer, Cloverleaf Infrastructure) · [Listen](https://traffic.megaphone.fm/PSMI9482112242.mp3?updated=1757652652) · [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)|Transcript]]

## Summary

Shayle Kann and Brian Janous, co-founder of Cloverleaf Infrastructure and former head of energy at [[Microsoft]], ask when generation belongs on a [[Data Center|data center]] site. The standard design is a grid connection, a battery bridge and backup generators. The new idea is prime power on site, almost all gas, justified by speed when utilities quote five to seven years. Janous finds the case weaker than the hype. Gas networks are congested too, turbines are scarce, and an island must be overbuilt: 100 MW of computing becomes 120 MW with cooling and 150 MW with a spare unit, while actual use may average 40% to 50%. He puts the result at $150 to $200/MWh against about $20 in [[Electric Reliability Council of Texas|ERCOT]], where solar and storage have removed the price spikes that once paid for baseload plants. Kann replies that power cost hardly matters beside data center revenue, and Janous agrees that a site with no other option may still build. The deeper disagreement is about the grid. Janous argues that utilities plan for the hottest day and coldest morning, not for 8,760 hours, so a round-the-clock load does not need round-the-clock generation. Transmission moves power through space and storage through time, and either can stand in for a plant. The catch, he admits, is coordination across thousands of utilities. The two then sketch a middle path, in which a 500 MW site with 300 MW of grid capacity covers the gap with generation, storage or 200 MW of [[Demand Response|demand response]] in the same zone. They end by rejecting on-site nuclear, which solves neither speed nor cost.

## Why It Matters

It gives a compact way to test on-site power claims: count overbuild, utilization and the local grid price, then ask what peak hours the project must cover. It also states the planning logic behind [[Flexible Interconnection|flexible interconnection]], that a new load is judged at [[Peak Demand|system peak]]. Janous develops grid-connected sites and works with utilities, so he has a stake in the grid answer, and his cost range is not fully supported by the inputs he gives.

## Episode Map

- [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t000435|4:35]] **What a [[Data Center|data center]] needs from power:** High availability, few surprises, and a standard design of grid, battery bridge and backup generators.
- [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t000930|9:30]] **The case for on-site prime power:** Long utility waits and the belief that a constant load needs constant generation.
- [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001058|10:58]] **Why the case is weaker than it looks:** Gas [[Transmission Congestion|congestion]], equipment lead times and redundancy make islands costly.
- [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001403|14:03]] **Cost against the [[Electric Reliability Council of Texas|ERCOT]] price:** High capital spread over low utilization against a cheap and calmer energy market.
- [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001550|15:50]] **Speed still wins sometimes:** Data center revenue can justify costly power if it arrives sooner.
- [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001842|18:42]] **A capacity problem, not an energy problem:** Utilities test new load at summer and winter peaks, so flexibility unlocks connections.
- [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t002430|24:30]] **The orchestration problem:** Grid solutions need many parties and rules that differ by utility and [[Regional Transmission Organization|RTO]].
- [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t002631|26:31]] **Closing a 200 MW gap:** [[Behind-the-Meter Generation|On-site generation]], storage or local [[Demand Response|demand response]] can cover load above the [[Interconnection|interconnection]] limit.
- [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t003136|31:36]] **Wind, solar and nuclear on site:** Hybrid campuses fit only where land is cheap, and on-site nuclear is not credible for decades.

## Key Claims

- The case for on-site prime generation at data centers is speed: if a utility quotes five to seven years for the full connection, building a plant may be faster. (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t000930|Catalyst with Shayle Kann 9:30]]; mechanism, high confidence)
  > if I go to a utility and they tell me it's going to be 5 to seven years to get the connection at the scale I want, then maybe it's faster for me to just build my own generation
- On-site gas does not escape [[Transmission Congestion|congestion]], because gas pipelines are congested in many places too, and a [[Data Center|data center]] cannot count on unlimited gas wherever it wants to build. (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001058|Catalyst with Shayle Kann 10:58]]; mechanism, high confidence)
  > it assumes that while there's congestion on the electricity grid, there's not on the gas grid
- An [[Off-Grid Data Center|islanded data center]] must overbuild generation to match grid reliability: 100 MW of computing at a [[Power Usage Effectiveness|power usage effectiveness]] of 1.2 needs 120 MW, and a spare unit of 20 to 30 MW takes it to 140 to 150 MW. (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001203|Catalyst with Shayle Kann 12:03]]; mechanism, high confidence)
  > It's 100 megawatts of it. You've got a PUE of, let's say, 1.2. So now I'm at 120 megawatts of generation
- Off-grid gas in Texas would cost a data center $150 to $200/MWh against about $20 for its grid-connected neighbor before transmission and distribution charges, per Janous. His inputs of $2,700/kW, 150 MW and 90 MW average load give only about $51/MWh of capital at an assumed 10% yearly charge; the range needs his 2x overbuild and 40% to 50% utilization. (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001403|Catalyst with Shayle Kann 14:03]]; number, medium confidence)
  > you're paying somewhere between $150 to $200 a megawatt hour 247 and your neighboring data center connected to the grid is paying $20 for that same power
- One data center operator told Janous that its average load over a year is only about 40% to 50% of [[Installed Capacity Rating|nameplate capacity]]. (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001403|Catalyst with Shayle Kann 14:03]]; number, medium confidence)
  > their average actual utilization relative to name plate capacity is like 40 to 50% over the course of a year
- The merchant case for baseload generation in Texas rested on rare scarcity hours at $5,000 or $9,000/MWh; solar and storage have largely removed those spikes, and with them [[Electric Reliability Council of Texas|ERCOT]]'s stand-in for a capacity payment. (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001403|Catalyst with Shayle Kann 14:03]]; mechanism, medium confidence)
  > with the massive amounts of solar and storage coming on the grid, which you've probably talked about in another show, we're not seeing those spikes anymore
- Electricity cost barely matters next to data center revenue, so paying far more for on-site power can still be rational when it brings the site online sooner. (Shayle Kann, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001550|Catalyst with Shayle Kann 15:50]]; mechanism, high confidence)
  > if it does get you faster [[Speed to Power|time to power]], that probably is a trade you would make
- Connecting a [[Large Load|large load]] is a capacity problem, not an energy problem: a utility checks whether the new load pushes it past what it can supply on the hottest summer day and coldest winter morning, not all 8,760 hours. (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001842|Catalyst with Shayle Kann 18:42]]; mechanism, high confidence)
  > They look at would the incremental addition of this load on the system cause me to exceed what I can supply on the hottest summer day and the coldest winter morning
- Transmission, storage and generation are partial substitutes: lines move power through space and batteries move it through time, so either can reduce the generation needed behind a constraint. (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001950|Catalyst with Shayle Kann 19:50]]; mechanism, high confidence)
  > the transmission line itself is a substitution for base load power
- A mix of [[Grid-Enhancing Technology|grid-enhancing technologies]], storage of varying duration, advanced conductors and [[Virtual Power Plant|virtual power plants]] can replicate round-the-clock supply for data centers faster and more cheaply than new combined-cycle plants. (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t002055|Catalyst with Shayle Kann 20:55]]; opinion, medium confidence)
  > replicate that 24/7 output. I just did it with a dozen different things rather than one thing
- Coordination is the weak point of the grid-first approach: it has to be negotiated across roughly 3,000 US utilities and several [[Regional Transmission Organization|RTOs]] with different [[Capacity Accreditation|capacity accreditation]] rules. (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t002430|Catalyst with Shayle Kann 24:30]]; opinion, high confidence)
  > I have to orchestrate this behind 3,000 different utilities in the United States
- Partial [[Behind-the-Meter Generation|on-site generation]] can enlarge a site rather than replace the grid: a 500 MW data center offered 300 MW of [[Interconnection|interconnection]] can run more than 200 MW on site so that it never draws above its limit. (Shayle Kann, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t002631|Catalyst with Shayle Kann 26:31]]; mechanism, high confidence)
  > operate it such that you never pull more than your maximum interconnect capacity on the grid
- [[Demand Response|Demand response]] could substitute for on-site generation: if a utility can deliver 300 MW to a 500 MW data center, 200 MW of aggregated load reduction inside the same deliverable zone would count as the missing capacity. (Shayle Kann, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t002743|Catalyst with Shayle Kann 27:43]]; mechanism, medium confidence)
  > if you can get 200 megawatts of demand response or whatever the number is
- [[Vertically Integrated Utility|Vertically integrated utilities]] resist virtual power plants because they add no [[Rate Base|rate base]]. Janous's answer is to use them as a bridge: the load connects sooner and the utility builds against it later. (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t002915|Catalyst with Shayle Kann 29:15]]; mechanism, high confidence)
  > if I do a VPP then I'm not building anything right
- Some [[AI Training Workload|AI training]] sites are dropping backup generators, both because training can absorb an outage and because diesel sets at gigawatt scale would be very hard to permit. (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t000706|Catalyst with Shayle Kann 7:06]]; fact, medium confidence)
  > you're not getting diesel generators permitted at that sort of scale anyway
- AI training can in principle run as an interruptible batch load, but owners will not switch a $20 billion facility on and off; one operator would rather lose a planned week than a few hours every afternoon. (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t000435|Catalyst with Shayle Kann 4:35]]; opinion, medium confidence)
  > we'd rather go down for a week than go down for a few hours every afternoon
- Most data centers already have on-site backup generation that could in theory supply demand response, but air permits limit how many hours diesel units may run. (Shayle Kann, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t000830|Catalyst with Shayle Kann 8:30]]; mechanism, high confidence)
  > you have limits to how much you can operate those generators if they're diesel anyway
- Behind-the-meter nuclear at data centers has no credible case for the next couple of decades: it is not faster, a new reactor type needs about ten years of operating record, and the site would have its full grid connection by then. (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t003520|Catalyst with Shayle Kann 35:20]]; opinion, medium confidence)
  > I don't think there's a credible argument for behind the meter nuclear at a data center in the near future

## Numbers

| Metric | Value | Unit | As of | Region | Speaker | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Planned [[Data Center\|data center]] campus in Port Washington, Wisconsin | 1.3 | GW | 2025 | Wisconsin | Brian Janous | [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t000706\|Catalyst with Shayle Kann 7:06]] |
| Planned data center campus in Abilene, Texas | 1.4 | GW | 2025 | [[Electric Reliability Council of Texas\|ERCOT]] | Brian Janous | [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t000706\|Catalyst with Shayle Kann 7:06]] |
| Utility connection wait that motivates [[Behind-the-Meter Generation\|on-site generation]] | 5 to 7 | years | 2025 | United States | Brian Janous | [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t000930\|Catalyst with Shayle Kann 9:30]] |
| [[Power Usage Effectiveness\|Power usage effectiveness]] used in the worked example | 1.2 | ratio | 2025 |  | Brian Janous | [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001203\|Catalyst with Shayle Kann 12:03]] |
| Generation for 100 MW of computing with a spare unit | 140 to 150 | MW | 2025 |  | Brian Janous | [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001203\|Catalyst with Shayle Kann 12:03]] |
| Average running load in the worked example | 90 | MW | 2025 |  | Brian Janous | [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001403\|Catalyst with Shayle Kann 14:03]] |
| Average annual utilization of data center [[Installed Capacity Rating\|nameplate]], one operator | 40 to 50 | percent | 2025 | United States | Brian Janous | [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001403\|Catalyst with Shayle Kann 14:03]] |
| On-site generation capital cost, rough | 2,700 | $/kW | 2025 | United States | Brian Janous | [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001403\|Catalyst with Shayle Kann 14:03]] |
| Cost of off-grid gas power for a data center | 150 to 200 | $/MWh | 2025 | ERCOT | Brian Janous | [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001403\|Catalyst with Shayle Kann 14:03]] |
| Typical real-time energy price, excluding wires charges | about 20 | $/MWh | 2025 | ERCOT | Brian Janous | [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001403\|Catalyst with Shayle Kann 14:03]] |
| Past [[Scarcity Pricing\|scarcity price]] levels | 5,000 or 9,000 | $/MWh | 2025 | ERCOT | Brian Janous | [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001403\|Catalyst with Shayle Kann 14:03]] |
| Duration of multi-day batteries that could replace transmission | 120 or more | hours | 2025 |  | Brian Janous | [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001950\|Catalyst with Shayle Kann 19:50]] |
| Utilities in the United States | 3,000 | utilities | 2025 | United States | Brian Janous | [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t002430\|Catalyst with Shayle Kann 24:30]] |
| Planned data center campus in Amarillo, Texas | 11 | GW | 2025 | Texas | Brian Janous | [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t003136\|Catalyst with Shayle Kann 31:36]] |

## Mental Models

- **Solve for the peak, not for 8,760 hours:** Judge a new load by what it adds on the hottest and coldest days. If flexible resources cover those hours, existing capacity can serve the rest of the year. (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001842|Catalyst with Shayle Kann 18:42]])
- **Power moves through space and time:** Transmission shifts supply in space and storage shifts it in time. Any mix that delivers energy to the constrained place and hour can replace a local plant. (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001950|Catalyst with Shayle Kann 19:50]])
- **The island overbuild multiplier:** Off-grid cost per MWh scales with [[Installed Capacity Rating|installed capacity]] divided by average load. Start from computing load, add cooling overhead, add a spare unit, then divide by real utilization. (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001203|Catalyst with Shayle Kann 12:03]])

## Predictions

- [ ] Data centers will not take up behind-the-meter nuclear at scale, even in the 2030s. **Deadline:** 2039. (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t003520|Catalyst with Shayle Kann 35:20]])
  > it's just hard to imagine that that is going to have any type of uptake even in the 2030s
- [ ] A [[Demand Response|demand response]] portfolio will soon be accepted as capacity to connect a [[Large Load|large load]], which no one had done at real scale by September 2025. (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t002915|Catalyst with Shayle Kann 29:15]])
  > no one's done it at a at any real scale yet. Um, but I think we're going to see it pretty soon

## Disagreements

- **Whether a constant load needs constant generation:** Utilities solve for system peaks, so a mix of flexible resources can serve a [[Data Center|data center]]. Against: The Trump administration's argument that data centers need more baseload generation (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001842|Catalyst with Shayle Kann 18:42]])
- **How much connection capacity the grid has left:** There is more [[System Headroom|headroom]] on a reasonable time frame than most of the industry assumes. Against: Developers who treat [[Behind-the-Meter Generation|on-site generation]] as unavoidable (Brian Janous, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001741|Catalyst with Shayle Kann 17:41]])
- **Whether higher on-site power cost is decisive:** Speed can outweigh cost because electricity is a small part of data center economics. Against: Janous's cost case against off-grid power (Shayle Kann, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001550|Catalyst with Shayle Kann 15:50]])

## Concepts

- [[Speed to Power]]
- [[Behind-the-Meter Generation]]
- [[Large Load Interconnection]]
- [[Behind-the-Meter Gas Generation]]
- [[Natural Gas Basis]]
- [[Off-Grid Data Center]]
- [[Power Usage Effectiveness]]
- [[Data Center Utilization]]
- [[Load Factor]]
- [[Scarcity Pricing]]
- [[Energy-Only Market]]
- [[Merchant Generation]]
- [[Data Center]]
- [[Coincident Peak]]
- [[Load Flexibility]]
- [[Transmission Congestion]]
- [[Long-Duration Energy Storage]]
- [[System Headroom]]
- [[Grid-Enhancing Technology]]
- [[Advanced Conductor]]
- [[Virtual Power Plant]]
- [[Combined-Cycle Gas Turbine]]
- [[Capacity Accreditation]]
- [[Co-Location]]
- [[Demand Response]]
- [[Capacity Deliverability]]
- [[Rate Base]]
- [[Hyperscale Data Center]]
- [[Flexible Data Center]]
- [[Small Modular Reactor]]

## Entities

- Cloverleaf Infrastructure (company)
- [[Microsoft]] (company)
- [[xAI]] (company)
- OpenAI (company)
- [[Oracle]] (company)
- [[Intersect Power]] (company)
- [[Form Energy]] (company)
- [[Voltus]] (company)
- [[Fermi America]] (company)
- [[Oklo]] (company)
- Switch (company)
- Brian Janous (person)
- Shayle Kann (person)
- [[Tyler Norris]] (person)
- Sheldon Kimber (person)
- Rick Perry (person)
- [[Electric Reliability Council of Texas]] (market)

## Referenced Sources

- Rethinking [[Load Growth]] (referred to on air as [[Tyler Norris]]'s paper about flexibility), Tyler Norris (paper, [[Catalyst with Shayle Kann 2025-09-12 When to colocate data centers with generation (Transcript)#^t001842|Catalyst with Shayle Kann 18:42]])

## Open Questions

- What gas price, [[Heat Rate|heat rate]] and financing cost sit behind the $150 to $200/MWh estimate for off-grid power in Texas?
- The $20/MWh comparison leaves out transmission, distribution and any [[Four Coincident Peak|4CP]] charges. What is the full delivered gap?
- Has any utility or [[Regional Transmission Organization|RTO]] since accepted aggregated [[Demand Response|demand response]] as the capacity that lets a [[Large Load|large load]] connect?
- How often can existing backup generators run under current air permits, and how much [[Peak Demand|peak load]] could that cover?
- Does the reported 40% to 50% utilization hold for [[AI Training Workload|AI training]] campuses as well as cloud sites?
