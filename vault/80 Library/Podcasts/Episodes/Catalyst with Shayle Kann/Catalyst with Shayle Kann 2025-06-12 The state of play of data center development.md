---
type: episode
title: Catalyst with Shayle Kann 2025-06-12 The state of play of data center development
show: Catalyst with Shayle Kann
date: '2025-06-12'
duration_min: 36
episode_url: https://traffic.megaphone.fm/PSMI5249436938.mp3?updated=1750887847
transcript: '[[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)]]'
guests:
- Chris Sharp
pillars:
- demand-load-growth
- transmission-interconnection
- reliability-resilience
- project-finance-development
tags:
- pillar/demand-load-growth
- pillar/transmission-interconnection
- pillar/reliability-resilience
- pillar/project-finance-development
signal: 3
sources:
- '[[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)]]'
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

> Digital Realty's Chris Sharp says inference keeps pulling data centers into existing, power-short regions near data and other models, so remote stranded-power sites suit only some simple workloads.

[[Catalyst with Shayle Kann]] · 2025-06-12 · Guests: [[Chris Sharp]] (Chief technology officer, Digital Realty) · [Listen](https://traffic.megaphone.fm/PSMI5249436938.mp3?updated=1750887847) · [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)|Transcript]]

## Summary

Shayle Kann interviews Chris Sharp, chief technology officer of Digital Realty, a listed [[Data Center|data center]] owner and operator. Sharp separates workloads. Training pushed very large sites into new regions, but he sees that levelling out, while inference grows inside the established cloud availability zones. Some text-to-text inference could serve North America from two or three markets, but newer reasoning models pass each token through several models, so compute wants to sit near other compute and near large stores of customer data. That narrows the case for building wherever cheap or stranded power exists. The preferred regions are short of power. Northern Virginia has a 0.5% vacancy rate, and Sharp says the grid's delivery side, not necessarily generation, has been the challenge there. A versatile data center takes about two years to build, but utility connections can take longer, transformers need 50 weeks or more, and gas turbines are backlogged past 2029. His answer is to plan sites over five years or more, buy equipment ahead and show utilities a credible [[Load Ramp|load ramp]]. On scale, he jokes about bragawatts and says inference can come in blocks of about 5 MW, though customers still want those blocks together in halls of around 100 MW. Kann suggests that queue requests may exceed real projects by an order of magnitude; Sharp agrees that neither the power nor the financing exists for the upper projections. He calls [[Bridge Power|bridge power]] an outlier and prefers negotiated arrangements with the utility, since running power plants is not his business. He once hoped for data centers without diesel backup but has never seen one with the right service terms, and liquid cooling raises the need for constant power because a stopped pump can damage the chips.

## Why It Matters

It is an operator's view on two popular grid ideas: moving AI load to stranded power, and running it with less backup. Sharp accepts the first for some simple workloads and says he has never seen the second built with the right service terms. He has a stake in that answer, since Digital Realty owns and builds in the established regions, including a gigawatt-scale site near Dulles Airport. The interview dates from June 2025.

## Episode Map

- [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t000306|3:06]] **Where data centers are being built:** Training spread sites out; inference grows inside existing availability zones.
- [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t000716|7:16]] **Can inference go to stranded power:** Some text workloads can, but multi-model reasoning and data gravity pull compute toward established hubs.
- [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t001153|11:53]] **How full Northern Virginia is:** Vacancy is 0.5%, and early planning with the utility decides who gets power.
- [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t001414|14:14]] **Timelines and bottlenecks:** About 24 months to build, with grid connections, transformers and turbines stretching beyond that.
- [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t001722|17:22]] **Scale and bragawatts:** Inference comes in small blocks, but customers want them gathered in large halls.
- [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t002340|23:40]] **Real demand against queue requests:** Growth is real and the queue is inflated; utilities want proof that the [[Load Ramp|load ramp]] will be used.
- [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t002550|25:50]] **[[Bridge Power|Bridge power]] and utility deals:** Running off-grid until connection is rare; negotiated arrangements with the utility are more common.
- [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t003016|30:16]] **Diesel, reliability and liquid cooling:** Service terms and liquid-cooled chips keep backup in place despite hopes for a leaner design.

## Key Claims

- Sharp says [[AI Training Workload|AI training]] has forced a broader spread of [[Data Center|data center]] regions but that this growth is levelling out, while inference is driving growth inside established cloud availability zones such as Northern Virginia. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t000408|Catalyst with Shayle Kann 4:08]]; opinion, medium confidence)
  > I think training has forced a broader regional deployment
- Some text-to-text inference can be placed in two or three markets and serve all of North America, so part of the AI load does not need to sit in a major hub. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t000827|Catalyst with Shayle Kann 8:27]]; fact, medium confidence)
  > two or three markets throughout North America and service the entire market
- Sharp, whose company owns data centers in the established hubs, says newer reasoning models send a token through several models before it reaches the user, so inference sites want to be close to other AI infrastructure and to the customer's data, which works against remote sites chosen only for cheap power. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t000827|Catalyst with Shayle Kann 8:27]]; mechanism, medium confidence)
  > A token may be generated inside of an AI world and go through multiple models
- Sharp says throughput, the amount of data an inference service must move, is a harder siting constraint than latency, which many workloads tolerate as long as it is consistent. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t000716|Catalyst with Shayle Kann 7:16]]; mechanism, medium confidence)
  > The amount of throughput required is what's challenging
- Operators add inference to training sites because training is a spiky load and the chips are expensive, so a mix raises utilization of the investment. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t001044|Catalyst with Shayle Kann 10:44]]; mechanism, medium confidence)
  > I can embed inference in that capability to get higher utilization out of that investment
- Northern Virginia, a multi-gigawatt data center market, had a vacancy rate of about 0.5% in mid 2025, according to Digital Realty's technology chief. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t001153|Catalyst with Shayle Kann 11:53]]; number, medium confidence)
  > it has 0.5% vacancy rate
- In Northern Virginia the challenge has been delivering power over the grid and not necessarily generating it, Sharp says. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t001256|Catalyst with Shayle Kann 12:56]]; opinion, medium confidence)
  > not necessarily generation, but the distribution of the grid has been challenged
- All else equal, a versatile data center takes about 24 months from concept to delivery, but grid connections in some markets now take longer than the building itself. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t001414|Catalyst with Shayle Kann 14:14]]; number, high confidence)
  > it takes about two years from concept to delivery
- Equipment is its own constraint on data centers, separate from the grid queue: Sharp cites transformer lead times of 50 weeks or more in mid 2025. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t001521|Catalyst with Shayle Kann 15:21]]; number, medium confidence)
  > transformer lead times are 50 plus weeks right now
- Gas turbines are not a quick way around slow grid connections for data centers, since Sharp says orders were already backlogged past 2029 in mid 2025. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t001622|Catalyst with Shayle Kann 16:22]]; number, medium confidence)
  > solutions via gas turbines, and even those are backlogged plus 2029
- Digital Realty buys switchgear and other equipment ahead of need and holds it as vendor-managed inventory so that long lead times delay fewer projects. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t001622|Catalyst with Shayle Kann 16:22]]; fact, high confidence)
  > we're buying that switch gear, buying that infrastructure ahead of time
- Inference can come in blocks of about 5 MW, but hyperscale customers mostly want those blocks gathered in a contiguous hall of around 100 MW, so scattering many small data centers across a region fits only a minority of demand. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t002234|Catalyst with Shayle Kann 22:34]]; mechanism, medium confidence)
  > having a hundred megawatt hall where a bunch of five megawatt deployments could come in and be represented as inference
- Kann argues that rapid growth in compute demand is real while load requests reaching utilities may be about ten times what will be built, and that utilities then struggle to tell real projects from noise. (Shayle Kann, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t002340|Catalyst with Shayle Kann 23:40]]; opinion, low confidence)
  > is like an order of magnitude more than is actually going to happen
- Sharp says neither the power nor the financing needed for the highest data center projections exists. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t002446|Catalyst with Shayle Kann 24:46]]; opinion, medium confidence)
  > the amount of power and even the amount of financing required to meet these upper end projections, it doesn't exist
- Utilities will not overbuild for data centers unless they are confident the customer will take and use the capacity, so a credible [[Load Ramp|load ramp]] backed by creditworthy tenants decides who is served. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t002446|Catalyst with Shayle Kann 24:46]]; mechanism, medium confidence)
  > they won't overbuild unless they have a level of comfort that you'll take and utilize that infrastructure
- Running a data center on its own generators as a bridge until the grid connection arrives was an outlier in mid 2025, according to Sharp, who treats it as one tool among several. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t002656|Catalyst with Shayle Kann 26:56]]; fact, medium confidence)
  > [[Bridge Power|bridge power]] is one tool among many that we're always looking at
- Kann and Sharp agree that it is more common to bring generation or batteries and accept an interruptible rate in a deal with the utility, in return for faster power, than to run off-grid as a bridge. (Shayle Kann, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t002913|Catalyst with Shayle Kann 29:13]]; fact, medium confidence)
  > we'll have an interruptible tariff or something like that. And in so doing, we will get faster [[Speed to Power|time to power]]
- Sharp sees behind-the-meter power as a short-term gap measure that nobody would pursue without the grid constraint, since data center firms would sooner leave power plants to utilities. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t003016|Catalyst with Shayle Kann 30:16]]; opinion, medium confidence)
  > Nobody would be investigating that if we didn't have the constraint
- Digital Realty operates almost 3 GW of diesel generators and uses some of them for peak shaving. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t003119|Catalyst with Shayle Kann 31:19]]; number, high confidence)
  > We operate almost three gigawatt of diesel generators today
- Liquid cooling can raise a data center's need for reliable power, because a stopped pump leaves the chips without coolant and can damage equipment worth billions of dollars. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t003119|Catalyst with Shayle Kann 31:19]]; mechanism, high confidence)
  > if that pump goes down
- Sharp hoped for data centers whose software would fail over so that diesel backup was not needed, but says he has never seen one built with the right service level agreement. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t003016|Catalyst with Shayle Kann 30:16]]; fact, high confidence)
  > I've never seen one built with you know the right type of SLA
- Sharp expects liquid cooling to make data centers more efficient and coming chip generations to produce far more tokens per watt, but he gives no efficiency figure. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t003421|Catalyst with Shayle Kann 34:21]]; opinion, medium confidence)
  > The ability of the token production against the watts associated with that

## Numbers

| Metric | Value | Unit | As of | Region | Speaker | Source |
| --- | --- | --- | --- | --- | --- | --- |
| [[Data Center\|Data center]] vacancy rate in Northern Virginia | 0.5 | percent | 2025-06 | Northern Virginia | Chris Sharp | [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t001153\|Catalyst with Shayle Kann 11:53]] |
| Time from concept to delivery of a versatile data center, all else equal | about 24 | months | 2025-06 | United States | Chris Sharp | [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t001414\|Catalyst with Shayle Kann 14:14]] |
| [[Transformer Lead Time\|Transformer lead time]] | 50 or more | weeks | 2025-06 | United States | Chris Sharp | [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t001521\|Catalyst with Shayle Kann 15:21]] |
| [[Gas Turbine Lead Time\|Gas turbine backlog]] | past 2029 | year | 2025-06 | United States | Chris Sharp | [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t001622\|Catalyst with Shayle Kann 16:22]] |
| Size of a single inference deployment | about 5 | MW | 2025-06 |  | Chris Sharp | [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t001826\|Catalyst with Shayle Kann 18:26]] |
| Diesel generators operated by Digital Realty | almost 3 | GW | 2025-06 |  | Chris Sharp | [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t003119\|Catalyst with Shayle Kann 31:19]] |

## Mental Models

- **Data gravity:** Large stores of data attract the computing that uses them. If AI is only as good as its data and increasingly learns from it in near real time, new load goes where data and other models already are, even when power is scarce there. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t000930|Catalyst with Shayle Kann 9:30]])
- **Look under the gigawatt:** Judge an announced [[Data Center|data center]] by the workload it will run and by how durable the company behind that workload is, not by the headline size. A capacity block without the right density or tenant can end up poorly used. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t001722|Catalyst with Shayle Kann 17:22]])

## Predictions

- [ ] There will probably be public failures of [[Data Center|data center]] projects that secured a large capacity block but could not support dense equipment, or that built for a spike and saw low long-term use. (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t002550|Catalyst with Shayle Kann 25:50]])
  > there's going to be some probably written about very big challenges and failures

## Disagreements

- **Sending inference to remote sites with stranded power:** It works for a limited set of simple text workloads, but models are becoming more complex and need to be near data and each other. Against: People, cited by Kann, who expect latency-tolerant inference to move to cheap or intermittent power (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t000827|Catalyst with Shayle Kann 8:27]])
- **Data centers with lower reliability:** Service agreements and liquid-cooled chips keep the need for backup high, even where the workload could tolerate an interruption. Against: The idea that some workloads can do without diesel backup or several nines of reliability (Chris Sharp, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t003119|Catalyst with Shayle Kann 31:19]])

## Concepts

- [[AI Training Workload]]
- [[AI Inference Workload]]
- [[Data Center]]
- [[Spatial Flexibility]]
- [[Data Center Utilization]]
- [[Large Load Interconnection]]
- [[Transmission Congestion]]
- [[Speed to Power]]
- [[Behind-the-Meter Gas Generation]]
- [[Hyperscale Data Center]]
- [[Speculative Load]]
- [[Load Interconnection Queue]]
- [[Duplicate Load Request]]
- [[Load Realization]]
- [[Load Ramp]]
- [[Off-Grid Data Center]]
- [[Flexible Data Center]]
- [[Non-Firm Load Service]]
- [[Behind-the-Meter Generation]]
- [[Load Flexibility]]
- [[Power Usage Effectiveness]]

## Entities

- Digital Realty (company)
- Chris Sharp (person)
- Shayle Kann (person)
- [[NVIDIA]] (company)
- [[Google]] (company)

## Referenced Sources

- Digital Realty report on data gravity, Digital Realty (report, [[Catalyst with Shayle Kann 2025-06-12 The state of play of data center development (Transcript)#^t000930|Catalyst with Shayle Kann 9:30]])

## Open Questions

- What share of inference demand is simple enough to run from two or three remote markets with cheap power?
- Can a liquid-cooled [[Data Center|data center]] curtail its computing load while keeping its cooling pumps on backup power?
- How can a utility separate funded data center projects from the inflated part of its [[Load Interconnection Queue|load queue]]?
