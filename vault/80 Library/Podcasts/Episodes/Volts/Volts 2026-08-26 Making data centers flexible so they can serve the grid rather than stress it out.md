---
type: episode
title: Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out
show: Volts
date: '2026-08-26'
duration_min: 53
episode_url: https://www.volts.wtf/p/making-data-centers-flexible-so-they
transcript: '[[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)]]'
guests:
- Varun Sivaram
pillars:
- storage-flexibility
- demand-load-growth
- transmission-interconnection
- regional-markets
- retail-affordability
tags:
- pillar/storage-flexibility
- pillar/demand-load-growth
- pillar/transmission-interconnection
- pillar/regional-markets
- pillar/retail-affordability
signal: 4
sources:
- '[[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)]]'
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

> [[Emerald AI]]'s CEO argues software that slows, moves and backs up compute can make AI data centers dispatchable, trading contractually enforced curtailment for faster, larger grid connections at lower cost than batteries alone.

[[Volts]] · 2026-08-26 · Guests: [[Varun Sivaram]] (CEO, Emerald AI) · [Listen](https://www.volts.wtf/p/making-data-centers-flexible-so-they) · [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)|Transcript]]

## Summary

David Roberts questions Varun Sivaram, CEO of [[Emerald AI]], on how its Conductor software works and whether its promises hold. Sivaram splits flexibility into three kinds: temporal (downclock GPUs, reallocate them, or checkpoint and pause), spatial (move jobs between sites within latency limits) and resource (batteries and generators that cut net grid draw). Customers tag jobs by priority and by whether they can be preempted, throttled, paused or moved, and Conductor's normalizer turns those tags into actions. The main value is a larger or faster connection; [[Demand Response|demand response]] payments are far less lucrative. Liability and enforcement sit in the contract, with penalties, strikes or physical breaker control. Asked about failures, Sivaram describes unreachable nodes, telemetry arriving every 15 minutes, and a real curtailment that briefly breached its limit, all treated as engineering problems solved with buffers and a virtualization layer that shows the grid something like a battery. He concedes flexing is not free but says protected jobs finish on time. Against batteries alone he argues cost: sizing for 24-hour events is prohibitive, so a two-hour battery should pair with compute flexibility, and in the long run some jobs sit below the battery on a demand [[Merit Order|merit order]]. Inference is not simply less flexible than training, he says; frontier training runs may be the hardest case. Substation-scale sites could aggregate into one virtual [[Data Center|data center]]. Roberts raises the [[Monitoring Analytics|PJM market monitor]]'s 'regulatory fiction' charge; Sivaram agrees flexibility must be legally enforceable and points to [[Electric Reliability Council of Texas|ERCOT]]'s framework of dispatch at a bid such as $2,000/MWh. He prefers carrots to mandates. He closes on climate and bills: [[Load Flexibility|flexible load]] helps renewables and spreads fixed network costs over more MWh, though Roberts notes hyperscalers are buying gas now.

## Why It Matters

This is the vendor's case for treating large AI load as a dispatchable resource, set against the [[Monitoring Analytics|PJM market monitor]]'s doubt that such flexibility can be planned around. Followers of [[Interconnection|interconnection]] and capacity should watch whether contracts, breaker control and [[Electric Reliability Council of Texas|ERCOT]]-style dispatch make it firm enough to count, and should weigh these performance claims as coming from an interested party whose largest demonstrations were still ahead.

## Episode Map

- [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0003|¶3]] **Temporal, spatial and resource flexibility:** Sivaram defines the three ways a [[Data Center|data center]] can flex and describes Conductor as orchestrating all three, including on-site batteries within their state-of-charge and discharge limits.
- [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0011|¶11]] **What Conductor touches on site:** Conductor works through partners such as Siemens, Eaton and [[GE Vernova]] to reach batteries, [[Microgrid|microgrids]] and UPS systems, combining them with IT flexibility so the site becomes a controllable power user.
- [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0013|¶13]] **Workload tiers and who sets them:** Customers tag jobs with priority and flexibility attributes; a benchmarking run cannot be downclocked, a fine-tuning run can be deferred, and serving inference may need geo-shifting. A normalizer converts tags into actions.
- [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0015|¶15]] **Liability and contract counterparties:** Stakes run across grid reliability, AI quality of service and security. Who pays for a failure is decided by contract, and Emerald's counterparties span utilities, operators, AI companies and clouds.
- [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0026|¶26]] **The value: larger and faster connections:** Connection access is the main value, as with 75 MW instead of 50 MW. Flexibility market and [[Demand Response|demand response]] revenue is secondary, though inference cost pressure may raise the value of power savings.
- [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0032|¶32]] **Enforcing the flexibility promise:** Enforcement comes from the connection contract, through strike policies or physical breaker control.
- [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0034|¶34]] **What broke in the demos:** Moving from demos to commercial deployment exposed bad nodes, 15-minute telemetry and a briefly breached curtailment limit. Conductor handles these through abstraction, buffers and fault tolerance.
- [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0056|¶56]] **What flexing costs the compute:** Sivaram concedes there is no free lunch but says tracked metrics show protected jobs finish on time, citing work with Nebius, [[NVIDIA]], [[National Grid]], [[Electric Power Research Institute|EPRI]] and [[Oracle]].
- [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0060|¶60]] **Why not just batteries, and the demand [[Merit Order|merit order]]:** Batteries alone are expensive for long, rare events. Pairing a short battery with compute flexibility saves CapEx, and over time some jobs should flex before the battery on a merit order of data center actions.
- [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0074|¶74]] **Training, inference and substation-scale data centers:** The training versus inference split is too coarse, and frontier training may be the least flexible case. Distributed sites at substations with 5 to 20 MW could act as one virtual data center.
- [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0086|¶86]] **[[PJM Interconnection|PJM]], [[Electric Reliability Council of Texas|ERCOT]] and legal enforceability:** Against the [[Monitoring Analytics|PJM market monitor]]'s 'regulatory fiction' line, Sivaram backs legal and technical enforceability and cites ERCOT's dispatch framework. He prefers incentives to a mandate.
- [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0096|¶96]] **Renewables, gas and consumer bills:** Sivaram says flexibility favors renewables and disputes a Nature paper; Roberts points to the current gas rush. Bills fall, all else equal, when added MWh pay for a more heavily used network.

## Key Claims

- [[Flexible Data Center|Data center flexibility]] comes in three complementary forms: temporal (change when or how fast work runs), spatial (change where work runs) and resource (batteries and generators that lower net grid withdrawal). (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0004|Volts ¶4]]; mechanism, high confidence)
  > I call them [[Temporal Flexibility|temporal flexibility]], [[Spatial Flexibility|spatial flexibility]], and resource flexibility.
- Temporal flexibility in a [[Data Center|data center]] can be delivered by downclocking individual GPUs or nodes, reallocating the number of GPUs on a task, or forcing a checkpoint and pausing a run. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0006|Volts ¶6]]; mechanism, high confidence)
  > You can force a checkpoint and pause a run.
- Conductor's use of an on-site battery has to respect the battery's [[State of Charge|state of charge]], discharge rate and durability limits while it is coordinated with compute flexibility. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0008|Volts ¶8]]; mechanism, medium confidence)
  > without running into its constraints on state of charge or discharge rate or durability
- Sivaram says the grid runs at about 50% of what it could do because generation and T&D are built for peak, which is the unused capacity that controllable data centers would exploit. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0012|Volts ¶12]]; number, medium confidence)
  > we’re really using the grid at 50% of what it could be doing
- In Emerald's commercial deployments the compute users, not Conductor, tag each job with flexibility parameters: priority tier, preemptibility, throttleability, whether it can be paused and checkpointed, and whether it can move within residency limits. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0014|Volts ¶14]]; mechanism, high confidence)
  > we receive tags from the customers, the users of AI compute
- Flexibility differs by workload: a benchmarking run cannot be downclocked, a fine-tuning run can be deferred or downclocked, and serving inference cannot be slowed or paused because of latency bounds, so it may need geo-shifting. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0014|Volts ¶14]]; mechanism, high confidence)
  > a serving inference job, really can’t be downclocked or paused
- Liability for a failed curtailment or a wrongly slowed job is set by contract; a utility offering a faster connection may impose a financial penalty or a technical one, namely flipping the breaker. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0017|Volts ¶17]]; mechanism, medium confidence)
  > there may be a financial penalty, or there may even be a technical penalty
- Sivaram says a flexibility commitment can give an existing data center a larger connection, for example 75 MW instead of 50 MW, because the utility can grant the added 25 MW without building grid infrastructure, while the data center would otherwise wait about 10 years. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0027|Volts ¶27]]; mechanism, medium confidence)
  > instead of 50 megawatts, you get 75 megawatts from the grid
- Sivaram concedes that flexibility market and utility [[Demand Response|demand response]] payments are far less lucrative for a data center than access to power it could not otherwise get. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0029|Volts ¶29]]; opinion, high confidence)
  > these are far less lucrative than the value of getting access to power
- Sivaram says data centers, clouds and AI companies currently prize connecting GPUs to power at any cost, so optimizing the power bill is not a priority, though he calls power the variable cost of inference and expects its importance to grow. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0031|Volts ¶31]]; opinion, medium confidence)
  > power is the variable cost of inference
- Flexibility after connection can be enforced through the connection contract, for example a two- or three-strike policy that ends the connection, or through physical breaker control. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0033|Volts ¶33]]; mechanism, medium confidence)
  > there’s actual physical breaker control
- Roberts reports that Emerald's Hillsboro report treated unreachable or unmeasurable nodes as running at full power, a buffer that protects the curtailment target, and that sending control messages to all nodes at once caused network [[Transmission Congestion|congestion]]. (David Roberts, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0034|Volts ¶34]]; mechanism, medium confidence)
  > you have to assume that that node is running at full power
- Emerald says it has left the demonstration phase after five demos and is deployed at multi-megawatt scale across a whole data center, and that it flexed at the peak of the [[Duck Curve|duck curve]] about two nights before recording. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0035|Volts ¶35]]; fact, medium confidence)
  > we flexed at the peak of the duck curve
- In Emerald's first utility-called curtailment at its multi-megawatt site, data center power briefly went back above the requested limit midway through the event, a failure the company says it fixed. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0039|Volts ¶39]]; fact, high confidence)
  > briefly breached or went right back above the limit
- Conductor uses a virtualization layer so that, whatever the hardware and telemetry underneath, a grid operator sees the data center as if it were a battery or controllable generator. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0045|Volts ¶45]]; mechanism, medium confidence)
  > as if it were a battery or a controllable generator
- In one Emerald demo the site's power telemetry arrived only every 15 minutes rather than every second or 30 seconds, so control decisions had to be made on delayed data. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0049|Volts ¶49]]; fact, high confidence)
  > only happened every 15 minutes
- Sivaram says published work with Nebius, [[NVIDIA]], [[National Grid]] and [[Electric Power Research Institute|EPRI]] in London showed Emerald meeting over 200 grid events while protecting token throughput and other metrics of critical AI workloads. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0059|Volts ¶59]]; number, medium confidence)
  > you could precisely meet over 200 grid events
- Sivaram concedes compute flexibility is not costless: some jobs lose performance or run late, and the commitment is that jobs designated critical still finish when the customer expects. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0059|Volts ¶59]]; opinion, high confidence)
  > there will be some jobs for which there is a reduction in performance or a delay
- With [[Oracle]], Emerald says it moved serving inference queries from Virginia to Chicago while staying within the latency expected of a chatbot conversation. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0059|Volts ¶59]]; fact, medium confidence)
  > moved queries from Virginia to Chicago
- Sivaram argues batteries alone are poor insurance against grid curtailment because events may last 2 to 16 hours or more, and Emerald ran a 24-hour event to simulate a substation repair, a duration Roberts calls cost-prohibitive to cover by battery. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0061|Volts ¶61]]; mechanism, medium confidence)
  > we actually just did a 24-hour event
- Emerald's sizing argument is that a two-hour battery covering part of a site's consumption, with compute orchestration covering the rest, lowers CapEx compared with batteries alone. No cost figures were given. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0063|Volts ¶63]]; mechanism, low confidence)
  > you’re saving on CapEx
- Roberts observes that orchestrating compute costs no more in hour three or five than in hour one, so it clearly wins on long events, but that most events should be two hours or shorter, which a battery could cover. (David Roberts, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0064|Volts ¶64]]; opinion, medium confidence)
  > the bulk of the events are gonna be two hours and under
- A data center's flexibility options can be stacked like a generation [[Merit Order|merit order]], with the actions cheapest to dispatch first; on this view batch inference or fine-tuning jobs that customers will not mind slowing come before the battery. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0069|Volts ¶69]]; mechanism, medium confidence)
  > show up as very short vertical bars on that merit order dispatch curve
- Sivaram says frontier training runs are probably the workloads least suited to Conductor's flexibility, because they are massive, highly synchronized operations often spanning many data centers, which reverses the common view that training is the deferrable load. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0075|Volts ¶75]]; opinion, medium confidence)
  > those are probably the ones that are least amenable
- Distribution substations often have only about 5 to 20 MW of capacity, so Emerald, EPRI, NVIDIA and Prologis are working on flexible data centers at several substations that shift or slow compute and act as one virtual data center. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0077|Volts ¶77]]; mechanism, medium confidence)
  > act as a virtual aggregated single data center
- Roberts reports that [[PJM Interconnection|PJM]]'s [[Independent Market Monitor|market monitor]] called data center flexibility a 'regulatory fiction', meaning PJM can ask for flexibility but cannot enforce it and so does not plan around it. (David Roberts, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0086|Volts ¶86]]; fact, medium confidence)
  > a regulatory fiction
- Sivaram accepts that demand response has historically performed poorly and says that any flexibility promise exchanged for a faster connection must be both legally and technically enforceable. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0087|Volts ¶87]]; opinion, high confidence)
  > that promise needs to be legally enforceable and technically enforceable
- As Sivaram describes [[Electric Reliability Council of Texas|ERCOT]]'s framework, a flexible data center connects as a provisional [[Controllable Load Resource|controllable load resource]] dispatched through the dispatch system, states its willingness to curtail as a price such as $2,000/MWh, and must comply as a condition of connection, which makes it legally equivalent to a generator or battery. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0087|Volts ¶87]]; mechanism, medium confidence)
  > It’ll actually be dispatched via the dispatch system.
- Sivaram opposes mandating flexibility across all data centers, arguing many legacy sites run heterogeneous cloud tasks that are poor candidates, and favors offering faster power to AI factories as an incentive. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0093|Volts ¶93]]; opinion, medium confidence)
  > the carrot approach, not the stick approach
- Roberts cites a [[Duke Energy|Duke]] study as finding that flexibility favors renewables over gas, with 20% flexible demand avoiding about a fifth of new gas construction and 50% avoiding about half. (David Roberts, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0096|Volts ¶96]]; number, medium confidence)
  > 20% flexible demand avoids a fifth of new gas construction
- Roberts notes that whatever the future holds, hyperscalers are currently herding to gas, with the gas pipeline jammed and on-site gas plants being built, while Sivaram says the shift to renewables comes once flexibility is shown and scaled. (David Roberts, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0100|Volts ¶100]]; opinion, medium confidence)
  > it looks like hyperscalers are herding to gas
- Sivaram argues data centers going fully off grid raises costs implicitly, because the equipment cannot also serve the public grid, and would contribute to a utility death spiral. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0102|Volts ¶102]]; opinion, medium confidence)
  > a death spiral effect for utilities
- Flexible data centers lower rates, all else equal, by adding MWh faster than new network build is needed: each MWh pays part of the existing network's fixed cost, so unit costs fall, although other spending such as wildfire weatherization may still raise bills. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0108|Volts ¶108]]; mechanism, medium confidence)
  > some portion of that goes to pay for the existing network
- Sivaram says a new highly utilized data center probably already supports affordability on the math of its added load alone, with flexibility serving as the guarantee. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0106|Volts ¶106]]; opinion, low confidence)
  > the math probably already works out

## Numbers

| Metric | Value | Unit | As of | Region | Speaker | Source |
| --- | --- | --- | --- | --- | --- | --- |
| [[System Utilization\|Grid utilization]] relative to capability, as stated by Sivaram | 50 | percent | 2026-08 | US | Varun Sivaram | [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0012\|Volts ¶12]] |
| AI [[Data Center\|data center]] capacity that could fit on the existing grid if flexible, attributed to a [[Tyler Norris]] paper | 100 | GW | 2026-08 | US | Varun Sivaram | [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0016\|Volts ¶16]] |
| Connection wait a flexible connection is said to avoid for a new data center | 12 | years | 2026-08 | US | Varun Sivaram | [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0027\|Volts ¶27]] |
| Illustrative existing data center connection with flexibility, compared with 50 MW firm | 75 | MW | 2026-08 | US | Varun Sivaram | [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0027\|Volts ¶27]] |
| Hillsboro GB300 test size, per Roberts; Sivaram says less than a megawatt | 250 | kW | 2026-08 | Hillsboro, Oregon | David Roberts | [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0034\|Volts ¶34]] |
| Vera Rubin Test Center size with [[NVIDIA]] and Digital Realty, due later in 2026 | 96 | MW | 2026-08 | Manassas | Varun Sivaram | [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0037\|Volts ¶37]] |
| Emerald demonstrations completed before commercial deployment | 5 | demonstrations | 2026-08 |  | Varun Sivaram | [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0035\|Volts ¶35]] |
| Telemetry interval in one Emerald demo | 15 | minutes | 2026-08 |  | Varun Sivaram | [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0049\|Volts ¶49]] |
| Grid events met in published London work | over 200 | events | 2026-08 | London | Varun Sivaram | [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0059\|Volts ¶59]] |
| Curtailment duration run at the multi-megawatt deployment | 24 | hours | 2026-08 |  | Varun Sivaram | [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0061\|Volts ¶61]] |
| [[Storage Duration\|Battery duration]] in Emerald's combined design example | 2 | hours | 2026-08 |  | Varun Sivaram | [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0063\|Volts ¶63]] |
| Typical [[Effective Spare Capacity\|spare capacity]] at a distribution substation | 5 to 20 | MW | 2026-08 | US | Varun Sivaram | [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0077\|Volts ¶77]] |
| Example curtailment willingness price under [[Electric Reliability Council of Texas\|ERCOT]]'s provisional [[Controllable Load Resource\|controllable load resource]] framework | 2000 | USD/MWh | 2026-08 | ERCOT | Varun Sivaram | [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0087\|Volts ¶87]] |
| New gas construction avoided at 20% flexible demand, per a [[Duke Energy\|Duke]] study as cited by Roberts; about half at 50% | a fifth |  | 2026-08 | US | David Roberts | [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0096\|Volts ¶96]] |

## Mental Models

- **Temporal, spatial and resource flexibility:** Sort any [[Data Center|data center]]'s grid response into changing when or how fast work runs, changing where it runs, and using adjacent batteries or generators to reduce net withdrawal. The three are complements to orchestrate together, not alternatives. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0004|Volts ¶4]])
- **Demand [[Merit Order|merit order]] for a data center:** Stack the actions available at a site by cost of dispatch, as with a generation supply curve. Jobs customers will not miss, such as batch inference or fine-tuning, are the cheapest bars and go before the battery; critical workloads sit highest. Credited to Shayle Kann. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0069|Volts ¶69]])
- **Better together battery sizing:** Size storage for the common short event and part of consumption, and let compute flexibility cover the rest and the long tail, because compute orchestration's cost does not grow with event hours the way battery energy does. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0063|Volts ¶63]])
- **Data center as a virtualized grid asset:** An abstraction layer hides nodes, telemetry and schedulers so the grid operator sees one controllable resource resembling a battery or generator. The fleet's faults become the software vendor's problem, handled with buffers and fault tolerance. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0045|Volts ¶45]])
- **Workload tags by attribute, not by training versus inference:** Classify compute by priority plus preemptibility, throttleability, checkpointability and location limits. The same broad class can differ widely: latency-sensitive inference, batch inference, fine-tuning and frontier training each flex differently. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0014|Volts ¶14]])
- **Rates fall when load outruns new build:** If load grows faster than the infrastructure needed to serve it, new MWh carry part of the existing network's fixed cost and the [[Per-Unit Voltage|per-unit]] cost falls for everyone, all else equal. Flexibility helps by avoiding the build that peak service would require. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0108|Volts ¶108]])

## Predictions

- [ ] By 2030 a gigawatt of [[Computational Load|data center load]] cannot be added to the US grid without being flexible. **Deadline:** 2030. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0112|Volts ¶112]])
  > In the year 2030, you can’t add a gigawatt of data center load
- [ ] The 96 MW Vera Rubin Test Center with [[NVIDIA]] and Digital Realty comes online in 2026 as the first roughly 100 MW power-flexible facility. **Deadline:** 2026-12. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0037|Volts ¶37]])
  > later this year, the 96-megawatt Vera Rubin Test Center
- [ ] By around 2040 half the grid's work is done by the physical power grid and half by flexible AI compute ramping and moving work across nodes. **Deadline:** 2040. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0071|Volts ¶71]])
  > half the work is done by the AI digital optical grid
- [ ] [[Load Flexibility|Demand flexibility]] providing a large share of grid balancing is how the grid works within 25 years, and Sivaram hopes within 10. **Deadline:** 2051. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0073|Volts ¶73]])
  > It’s the way the grid works in 25 years
- [ ] AI could become a user of 50% or more of US power, more than the grid and generation can be built to serve without flexibility. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0071|Volts ¶71]])
  > we simply won’t be able to build our grid and generation fast enough
- [ ] Cost pressure on [[AI Inference Workload|AI inference]] will grow, making reduced power cost an increasingly important goal for data centers. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0031|Volts ¶31]])
  > I expect that cost pressures on inference will grow

## Disagreements

- **Batteries versus compute orchestration:** A short battery plus compute flexibility is cheaper and works better than stacking batteries and generators around a black-box [[Data Center|data center]]. Against: Roberts's challenge that a battery is simpler, metered and the time-tested way to deliver flexibility, and that most events are under two hours. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0061|Volts ¶61]])
- **Enforceability of flexible data centers:** Flexibility can be made legally and technically binding, as a new resource class unlike past [[Demand Response|demand response]], with [[Electric Reliability Council of Texas|ERCOT]] as a model. Against: The [[Monitoring Analytics|PJM market monitor]]'s view, relayed by Roberts, that [[Flexible Data Center|data center flexibility]] is a regulatory fiction that cannot be enforced or planned around. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0087|Volts ¶87]])
- **Mandatory flexibility:** Use incentives such as faster connection for AI factories rather than a universal requirement, since many legacy data centers are poor candidates. Against: Roberts's suggestion that flexibility may become mandatory for all data centers, including retrofits of existing ones. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0091|Volts ¶91]])
- **Whether training is the [[Load Flexibility|flexible load]]:** Frontier training is probably the least flexible load, and the training versus inference split is an oversimplification. Against: Roberts's premise that training is deferrable, so a shift toward inference shrinks the flexible pool. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0075|Volts ¶75]])
- **Net climate effect of data centers:** The paper has the sign backwards because it does not assume data centers become flexible, which pulls renewables onto the grid. Against: A Nature paper, as described on air, finding that data centers are net bad for climate mainly by improving oil and gas extraction. (Varun Sivaram, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0099|Volts ¶99]])
- **Whether AI is helping renewables now:** Whatever may come later, AI is visibly pulling large amounts of gas onto the grid today. Against: Sivaram's claim that flexible data centers will draw clean energy onto the grid. (David Roberts, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0100|Volts ¶100]])

## Concepts

- [[Flexible Data Center]]
- [[Load Flexibility]]
- [[Temporal Flexibility]]
- [[Spatial Flexibility]]
- [[Non-Firm Load Service]]
- [[Curtailment-Enabled Headroom]]
- [[Large Load Interconnection]]
- [[Large Load Rate Impact]]
- [[AI Inference Workload]]
- [[AI Training Workload]]
- [[Controllable Load Resource]]
- [[Demand Response]]
- [[Merit Order]]
- [[Battery Energy Storage System]]
- [[Independent Market Monitor]]
- [[Duck Curve]]
- [[Grid Utilization Metric]]
- [[Off-Grid Data Center]]
- [[Behind-the-Meter Gas Generation]]

## Entities

- [[Emerald AI]] (company)
- Varun Sivaram (person)
- [[NVIDIA]] (company)
- [[Portland General Electric]] (company)
- Digital Realty (company)
- [[Electric Power Research Institute]] (organization)
- [[National Grid]] (company)
- Nebius (company)
- [[Oracle]] (company)
- Siemens (company)
- Eaton (company)
- [[GE Vernova]] (company)
- Prologis (company)
- Energy Impact Partners (company)
- Shayle Kann (person)
- [[Tyler Norris]] (person)
- Dave McCormick (person)
- [[PJM Interconnection]] (market)
- [[Electric Reliability Council of Texas]] (market)

## Referenced Sources

- [[Tyler Norris]] paper on fitting 100 GW of flexible data centers on the grid (title not stated on air), Tyler Norris (paper, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0016|Volts ¶16]])
- [[Emerald AI]] Hillsboro GB300 demonstration report with [[Portland General Electric]] (title not stated on air), Emerald AI (report, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0034|Volts ¶34]])
- Taming the Sun, Varun Sivaram (book, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0037|Volts ¶37]])
- Emerald AI peer-reviewed paper with code in NPJ Climate Action (title not stated on air), Emerald AI (paper, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0039|Volts ¶39]])
- Emerald AI London paper with Nebius, [[NVIDIA]], [[National Grid]] and [[Electric Power Research Institute|EPRI]] on meeting over 200 grid events (title not stated on air), Emerald AI (paper, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0059|Volts ¶59]])
- [[Duke Energy|Duke]] study on flexible demand and avoided gas construction (title not stated on air) (report, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0096|Volts ¶96]])
- Nature paper on the net climate impact of data centers (title not stated on air) (paper, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0099|Volts ¶99]])
- Senator Dave McCormick's [[Data Center|data center]] community covenant, Dave McCormick (other, [[Volts 2026-08-26 Making data centers flexible so they can serve the grid rather than stress it out (Transcript)#^p0101|Volts ¶101]])

## Open Questions

- Will [[PJM Interconnection|PJM]] or its [[Independent Market Monitor|market monitor]] accept any [[Flexible Data Center|data center flexibility]] as firm enough to plan around, and what proof would they need?
- Do Emerald's control errors, such as unreachable nodes and network [[Transmission Congestion|congestion]], scale harmlessly from sub-megawatt demos to 100 MW and above?
- How often will data centers actually be curtailed, and does the distribution of event durations favor batteries or compute orchestration?
- What is the real cost in throughput, latency and completion time of flexing compute, as measured by a party other than Emerald?
- Can frontier training runs spread across several data centers be flexed at all?
- Will flexibility pull renewables onto the grid at scale while hyperscalers keep contracting for gas?
- How is a [[Data Center|data center]]'s flexibility kept secure when the AI and power networks are linked through one control layer?
