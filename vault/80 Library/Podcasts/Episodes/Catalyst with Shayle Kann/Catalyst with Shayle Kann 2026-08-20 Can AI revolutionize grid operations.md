---
type: episode
title: Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations
show: Catalyst with Shayle Kann
date: '2026-08-20'
duration_min: 39
episode_url: https://traffic.megaphone.fm/PSMI2501113408.mp3
transcript: '[[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)]]'
guests:
- Josh Wong
pillars:
- transmission-interconnection
- data-analytics
- demand-load-growth
- reliability-resilience
tags:
- pillar/transmission-interconnection
- pillar/data-analytics
- pillar/demand-load-growth
- pillar/reliability-resilience
signal: 3
sources:
- '[[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)]]'
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

> ThinkLabs AI's Josh Wong says utility studies are slow, siloed and find problems, not fixes, and that AI trained on each grid's physics can cut them to minutes, propose solutions and, one day, link planning with operations.

[[Catalyst with Shayle Kann]] · 2026-08-20 · Guests: [[Josh Wong]] (CEO and founder, ThinkLabs AI) · [Listen](https://traffic.megaphone.fm/PSMI2501113408.mp3) · [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)|Transcript]]

## Summary

Shayle Kann, whose firm Energy Impact Partners is an investor in ThinkLabs, asks its founder Josh Wong how utilities plan and run the grid. Wong, a former planning engineer, starts with silos: transmission, distribution and [[Distributed Energy Resource|DER]] planning are separate, and every study is a separate job on the same underlying model. He says half the time or more, especially in distribution, goes to cleaning data. Studies are still mostly built on worst-case hours, and the tools report violations, not solutions, so the fix rests on the planner's trial and error. That worked when the answer was always an upgrade. With affordability and supply chain limits, planners must now weigh flexibility, batteries, switching and wires. He puts a bulk system [[Interconnection|interconnection]] study at six to nine months and about a quarter million dollars, before restudies. His answer is physics-informed AI: small models trained separately for each utility on power flow. He claims training runs of about 10 minutes and $5, over 99.9% accuracy, studies in minutes and thousands of generated line combinations. These are vendor figures, and nobody tests them on air. On operations, Kann suggests that existing automation leaves less for AI to gain. Wong says the opposite. The field equipment is automated, but the control room is mostly alarm management, records are never reconciled into one history, and planning results rarely reach operators except as spreadsheets. Last, on data centers with their own gas generation, he says islands cost more than sharing and make transients harder to study. He believes the grid already has latent capacity for most, if not all, of today's data centers, and that such sites should be treated as micro utilities.

## Why It Matters

It gives a planner's view of where [[Interconnection|interconnection]] time goes: data cleanup, one-off studies and trial-and-error fixes. Wong's diagnosis is mainly about process, though he agrees that lines must be upgraded too. The performance claims come from the company selling the product, on a show whose host's firm is an investor in it, so they need outside checks before anyone relies on them.

## Episode Map

- [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t000002|0:02]] **The broken grid complaint:** Kann says most people who call the grid broken do not know how utilities work, and discloses that his firm is an investor in ThinkLabs.
- [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t000214|2:14]] **How planning studies are done today:** Siloed departments, data cleanup, worst-case hours and repeated restudies, with tools that show problems but not solutions.
- [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t000836|8:36]] **Transmission versus distribution studies:** Transmission studies cover a whole region, are slow and costly; distribution studies are simpler and parallel, but worse in data and far larger in number.
- [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t001144|11:44]] **Physics-informed AI:** Wong explains training a separate, deterministic model on each utility's own grid, and how it differs from a large language model.
- [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t001710|17:10]] **Speed, cost and generated solutions:** ThinkLabs' own figures on training cost, accuracy and study time, and the claim that AI can propose line combinations.
- [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t002040|20:40]] **What operations looks like:** Field equipment runs itself; people handle switching plans, crews and a flood of alarms.
- [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t002504|25:04]] **Where AI could help operators:** Wong rejects the idea of a lower ceiling in operations and describes continuous analysis and daily closed-loop learning.
- [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t002714|27:14]] **The seam between planning and operations:** Study results rarely inform operators, and planning horizons themselves do not connect.
- [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t003127|31:27]] **[[Data Center|Data center]] [[Microgrid|microgrids]]:** Wong weighs [[Behind-the-Meter Generation|behind-the-meter generation]] against latent grid capacity and proposes treating the sites as micro utilities.

## Key Claims

- Utility planning runs in silos: Wong says one very large East Coast [[Investor-Owned Utility|investor-owned utility]] has about 12 departments doing their own work inside transmission planning alone, and every study is separate even though the underlying grid model is the same. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t000214|Catalyst with Shayle Kann 2:14]]; fact, medium confidence)
  > Even transmission planning, there are like 12 departments doing their own thing
- Wong estimates that half or more of the time in a utility planning study, especially in distribution, goes to cleaning up data that sits in many different places. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t000214|Catalyst with Shayle Kann 2:14]]; number, medium confidence)
  > I would say half, if not more of the time, especially for distribution, is on cleaning up data
- Utility planning is still by and large worst-case planning: engineers take the few worst hours of the year, project them over about 10 years and plan to that standard. Some now study 96, 288 or 576 hours a year, while a full 8,760-hour profile is the gold standard that most have not reached. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t000322|Catalyst with Shayle Kann 3:22]]; mechanism, high confidence)
  > That's gonna be worst case for the next 10 years, and you plan to that level of standard
- Traditional grid planning tools report [[Transmission Congestion|congestion]] and voltage violations but do not propose fixes, so the solution depends on the planner's experience and trial and error. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t000422|Catalyst with Shayle Kann 4:22]]; mechanism, high confidence)
  > all the studies tells you problems, not solutions
- Trial-and-error planning was workable while the answer was always to build more substations, wires and transformers. Affordability and supply chain delays now force planners to compare curtailment, batteries, switching and upgrades, which multiplies the combinations to test. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t000528|Catalyst with Shayle Kann 5:28]]; mechanism, medium confidence)
  > But that's not gonna cut it right now because of affordability and supply chain
- Wong says most utilities quote six to nine months for a [[Cluster Study|cluster study]] or a [[Large Load Interconnection|large load interconnection]] study, at a typical cost of about a quarter million dollars per study, and restudies add to that. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t000937|Catalyst with Shayle Kann 9:37]]; number, medium confidence)
  > I think most utilities are talking about six to nine months to perform one of those studies
- Wong argues that clustering [[Interconnection|interconnection]] requests is a shortcut that does not make the queue more certain, because the queue changes all the time. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t000937|Catalyst with Shayle Kann 9:37]]; opinion, medium confidence)
  > even if you cluster it, I think it doesn't add any more certainty to the queue
- Distribution studies can mostly be run in parallel, one feeder at a time, but they have worse data than transmission studies because distribution data has fewer checks and audit trails and the system has many more nodes. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t001043|Catalyst with Shayle Kann 10:43]]; mechanism, medium confidence)
  > But the good thing is it can be completely parallelized
- Citing a public study ThinkLabs did with [[Southern California Edison]], Wong recalls that the utility projects up to 10,000 energization requests a month, each taking about 30 to 45 days. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t001043|Catalyst with Shayle Kann 10:43]]; number, medium confidence)
  > I think they're projecting like up to 10,000 of these energization requests per month
- Physics-informed AI for the grid means training machine learning models on how power flows, how voltage behaves and how loads respond in contingencies, so that the utility, which authorizes the interconnection, can trust and act on the results. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t001355|Catalyst with Shayle Kann 13:55]]; mechanism, high confidence)
  > to for AI to be trustworthy, we need AI to learn the physics of the grid
- Wong says ThinkLabs' models cannot hallucinate because they are deterministic: the same question always gets the same answer. This is the vendor's own description of its product. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t001603|Catalyst with Shayle Kann 16:03]]; opinion, low confidence)
  > You ask it the same thing, it will give you the same answer all the time
- ThinkLabs trains a separate model for each utility and does not cross-train on another utility's data, because Wong says that would violate the utilities' security. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t001603|Catalyst with Shayle Kann 16:03]]; fact, high confidence)
  > We're not getting one utility's data and trying to cross-train with another utility's data
- ThinkLabs claims that a [[Power Flow Model|power flow model]] of a couple of thousand buses, typically the size of a state, trains in about 10 minutes for maybe $5 of compute and is over 99.9% accurate on voltages and line flows. The figures are the company's own. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t001710|Catalyst with Shayle Kann 17:10]]; number, low confidence)
  > that 10 minute training run costs maybe five bucks of compute
- ThinkLabs claims that interconnection studies that used to take nine months now take it 10 minutes or less. The figure is the vendor's own. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t001710|Catalyst with Shayle Kann 17:10]]; number, low confidence)
  > interconnection studies now takes us only a matter of a couple of minutes, like 10 minutes or less
- Wong says that in a recent example with a large utility, ThinkLabs' model took around 15 minutes to generate over 10,000 line combinations that could serve [[Load Growth|load growth]] across the system operator's region. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t001922|Catalyst with Shayle Kann 19:22]]; number, low confidence)
  > around 15 minutes to generate about over 10,000 line compines
- Congestion is starting to squeeze grid maintenance: under constant worst-case assumptions, utilities are beginning to struggle to find times when a line can be taken out of service for planned work, and without planned work they cannot upgrade the grid. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t002254|Catalyst with Shayle Kann 22:54]]; mechanism, medium confidence)
  > if we overload the grid too much, we we can't work on it
- Field equipment in substations and at generator sites is almost fully autonomous, because balancing is too fast for people. The control room is mostly alarm management, which relies on simple rules and human intuition and still overwhelms operators. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t002402|Catalyst with Shayle Kann 24:02]]; mechanism, high confidence)
  > the control room more or less is mostly alarm management
- Wong thinks AI has even more potential in grid operations than in planning, because one-off studies could become continuous real-time analysis and reliability and workforce efficiency have been the larger sources of value. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t002504|Catalyst with Shayle Kann 25:04]]; opinion, medium confidence)
  > I think it is the complete opposite. I think the potential is even higher
- Utilities have no closed feedback loop from daily operations: learning comes only from post-event investigations, and SCADA, PMU and work order records are not reconciled into one history of events. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t002610|Catalyst with Shayle Kann 26:10]]; fact, medium confidence)
  > Currently, there is no closed loop feedback until you have a post modem
- Planning study assumptions and results very rarely feed into real-time operations. At best the seam is a set of Excel spreadsheets that week-ahead operational planners use as fixed criteria. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t002817|Catalyst with Shayle Kann 28:17]]; fact, medium confidence)
  > that is a very, very rare scenario that they these study assumptions and results actually feed into operations
- Wong believes the grid has enough existing latent capacity to connect the majority, if not all, of today's data centers, if utilities can find where it is and improve planning and operations. He offers no study for this. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t003341|Catalyst with Shayle Kann 33:41]]; opinion, low confidence)
  > I believe the grid has enough existing latent capacity to connect the majority, if not all of the data centers today
- [[Behind-the-Meter Generation|Behind-the-meter generation]] can connect data centers faster where the grid lacks capacity, but it complicates electromagnetic transients and other non-steady states, and the extra studies would bog down utilities further. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t003443|Catalyst with Shayle Kann 34:43]]; mechanism, medium confidence)
  > will get way more complicated with all these behind the meter resources
- Wong argues that data centers built with their own generation are on the scale of new cities and towns and should be planned as micro utilities with a responsibility to reinforce the grid, not as single customers. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t003443|Catalyst with Shayle Kann 34:43]]; opinion, medium confidence)
  > rather than [[Microgrid|microgrids]], I would rather say micro utilities

## Numbers

| Metric | Value | Unit | As of | Region | Speaker | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Departments inside transmission planning at one large East Coast [[Investor-Owned Utility\|investor-owned utility]] | about 12 | departments | 2026 | US East Coast | Josh Wong | [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t000214\|Catalyst with Shayle Kann 2:14]] |
| Share of study time spent cleaning data, especially in distribution (guest's estimate) | half or more |  | 2026 |  | Josh Wong | [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t000214\|Catalyst with Shayle Kann 2:14]] |
| Time for a cluster or [[Large Load Interconnection\|large load interconnection]] study | 6 to 9 | months | 2026 |  | Josh Wong | [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t000937\|Catalyst with Shayle Kann 9:37]] |
| Typical internal cost of a bulk system [[Interconnection\|interconnection]] study | about 250,000 | $ per study | 2026 |  | Josh Wong | [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t000937\|Catalyst with Shayle Kann 9:37]] |
| Projected energization requests at [[Southern California Edison]] | up to 10,000 | requests per month | 2026 | Southern California Edison | Josh Wong | [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t001043\|Catalyst with Shayle Kann 10:43]] |
| Time to process one energization request | 30 to 45 | days | 2026 | Southern California Edison | Josh Wong | [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t001043\|Catalyst with Shayle Kann 10:43]] |
| Training run time for a ThinkLabs [[Power Flow Model\|power flow model]] (vendor claim) | about 10 | minutes | 2026 |  | Josh Wong | [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t001710\|Catalyst with Shayle Kann 17:10]] |
| Compute cost of one ThinkLabs training run (vendor claim) | maybe 5 | $ | 2026 |  | Josh Wong | [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t001710\|Catalyst with Shayle Kann 17:10]] |
| Accuracy of ThinkLabs power flow models across system states (vendor claim) | over 99.9 | percent | 2026 |  | Josh Wong | [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t001710\|Catalyst with Shayle Kann 17:10]] |
| Line combinations generated in around 15 minutes for one large utility (vendor claim) | over 10,000 | combinations | 2026 |  | Josh Wong | [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t001922\|Catalyst with Shayle Kann 19:22]] |
| Residential power price paid by the host in California | over 40 | cents/kWh | 2026 | California | Shayle Kann | [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t000109\|Catalyst with Shayle Kann 1:09]] |

## Mental Models

- **Problems versus solutions:** A simulator that lists violations leaves the search for a fix to a person. When only one kind of fix exists that is fine; when flexibility, storage, switching and wires all compete, the search itself becomes the bottleneck. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t000422|Catalyst with Shayle Kann 4:22]])
- **Processes shaped by the limits of the tools:** Wong says utilities have adapted their people and processes around what their analytics can do. No platform holds long-term, medium-term and short-term planning together, so the organization is split along the same lines. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t003027|Catalyst with Shayle Kann 30:27]])
- **[[Data Center|Data center]] as micro utility:** A site with its own generation and the load of a town is better planned like a small utility, with duties to the grid and neighbors, than like one more customer. (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t003443|Catalyst with Shayle Kann 34:43]])

## Disagreements

- **Where AI helps utilities most:** Operations has even more potential than planning, because studies can become continuous and reliability and workforce gains are large. Against: Shayle Kann's suggestion that operations are already automated, so the ceiling for improvement may be lower than in planning (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t002504|Catalyst with Shayle Kann 25:04]])
- **[[Behind-the-Meter Generation|Behind-the-meter generation]] for data centers:** Separate islands always cost more than sharing resources, and the same money could upgrade the shared grid, though on-site generation can help in the meantime where capacity is truly lacking. Against: Developers planning tens of gigawatts of data centers on their own generation as a bridge to a grid connection (Josh Wong, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t003234|Catalyst with Shayle Kann 32:34]])
- **Whether the grid is broken:** Reliability is wildly impressive, and most people who call the grid broken do not know how utilities work. Against: Commentators who keep referring to a broken grid that needs fixing (Shayle Kann, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t000002|Catalyst with Shayle Kann 0:02]])

## Concepts

- [[Cluster Study]]
- [[Cluster Restudy]]
- [[Interconnection Queue]]
- [[Large Load Interconnection]]
- [[Power Flow Model]]
- [[Data Reconciliation]]
- [[Regional Transmission Planning]]
- [[Network Upgrade]]
- [[Load Flexibility]]
- [[System Headroom]]
- [[Planned Outage]]
- [[Transmission Congestion]]
- [[Operating Reliability]]
- [[Distribution Reliability]]
- [[Data Center]]
- [[Behind-the-Meter Generation]]
- [[Speed to Power]]
- [[Load Growth]]

## Entities

- ThinkLabs AI (company)
- Energy Impact Partners (company)
- [[Southern California Edison]] (company)
- [[NVIDIA]] (company)
- [[Federal Energy Regulatory Commission]] (agency)
- Josh Wong (person)
- Shayle Kann (person)

## Referenced Sources

- ThinkLabs public study with [[Southern California Edison]] on energization requests (title not given), ThinkLabs AI and Southern California Edison (report, [[Catalyst with Shayle Kann 2026-08-20 Can AI revolutionize grid operations (Transcript)#^t001043|Catalyst with Shayle Kann 10:43]])

## Open Questions

- How do ThinkLabs' accuracy and speed claims hold up when a utility or an independent lab tests them on contingencies outside the training scenarios?
- If half of study time goes to data cleanup, how much of the six to nine months can a faster [[Power Flow Model|power flow model]] remove?
- Where is the latent capacity that Wong believes could connect most data centers, and what study would show it?
- Who would regulate a [[Data Center|data center]] campus treated as a micro utility, and what duties to its neighbors would it carry?
