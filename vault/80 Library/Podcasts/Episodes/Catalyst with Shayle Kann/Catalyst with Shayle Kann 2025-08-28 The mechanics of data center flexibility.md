---
type: episode
title: Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility
show: Catalyst with Shayle Kann
date: '2025-08-28'
duration_min: 36
episode_url: https://traffic.megaphone.fm/PSMI5144568079.mp3?updated=1756352242
transcript: '[[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)]]'
guests:
- Varun Sivaram
pillars:
- demand-load-growth
- storage-flexibility
- transmission-interconnection
tags:
- pillar/demand-load-growth
- pillar/storage-flexibility
- pillar/transmission-interconnection
signal: 4
sources:
- '[[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)]]'
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

> [[Emerald AI]]'s Varun Sivaram explains how pausing, slowing or moving AI jobs cut a test cluster's load by 25% for three hours, and says the open questions are a new customer contract and the trust of grid operators.

[[Catalyst with Shayle Kann]] · 2025-08-28 · Guests: [[Varun Sivaram]] (Founder and CEO, Emerald AI) · [Listen](https://traffic.megaphone.fm/PSMI5144568079.mp3?updated=1756352242) · [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)|Transcript]]

## Summary

Shayle Kann asks Varun Sivaram, founder of [[Emerald AI]], how a [[Data Center|data center]] can actually become flexible. They begin with why operators assume the worst. An [[Interconnection|interconnection]] study asks whether a 400 MW site could draw its full request on the hottest day with a line out, at any time over seven to ten years. Real use is lower and erratic: training runs ramp by tens or hundreds of megawatts and dip at checkpoints, inference follows daily habits, and a site changes jobs over its life. Because nobody can predict the draw, Sivaram thinks the cautious study is right unless the load is controlled. Backup diesel is limited by air permits, so his firm works on the computing itself. Jobs can be paused, slowed by lowering chip clock speed, given fewer chips, or moved to another site. The difficulty is hitting an exact megawatt limit while keeping each user's performance promise. In a Phoenix test with [[Oracle]], [[NVIDIA]], [[Electric Power Research Institute|EPRI]] and [[Salt River Project]], a GPU cluster cut demand 25% for three hours, and one run reached 40% while still meeting the performance terms. Databricks' chief AI scientist judged that only about 10% of a typical cluster's work cannot be interrupted. The target is 100 to 200 hours a year, which fits the [[System Headroom|headroom]] estimate in [[Tyler Norris]]'s [[Duke Energy|Duke]] study. Sivaram sees two gates. Customers must accept a contract with mild power caps less than 1% of the time, which he expects because computing is scarce. Operators must see larger demonstrations, backed by an accurate simulator and a failsafe. Later the same tools could shift load weekly or daily.

## Why It Matters

It turns the general claim that data centers can be flexible into parts that can be checked: which jobs move, by how much, for how long, and who accepts the interruption. Sivaram sells this software, [[NVIDIA]] is his largest investor, and [[Tyler Norris]], whose [[System Headroom|headroom]] study he relies on, advises his company. The evidence is one cluster test that the partners published themselves, and whole-site operation was still a plan at the time.

## Episode Map

- [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t000348|3:48]] **How AI computing becomes load:** Less power goes to cooling than before, training swings sharply and inference is smoother but still hard to predict.
- [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t000634|6:34]] **How the grid studies a [[Data Center|data center]]:** Planners assume the full request arrives at the worst hour over seven to ten years.
- [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t001054|10:54]] **What is different about AI load:** Power demand more than doubles each year and rack density has risen by orders of magnitude.
- [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t001356|13:56]] **Routes to flexibility:** [[Behind-the-Meter Generation|On-site generation]] runs into air permits, so workloads themselves are paused, slowed or moved.
- [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002000|20:00]] **The two-sided optimization:** The controller must hit a firm megawatt target and protect each user's performance at once.
- [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002309|23:09]] **Who will accept interruption:** Scarce power and scarce computing make customers open to a nearly [[Firm Transportation|firm service]].
- [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002700|27:00]] **The Phoenix demonstration:** A GPU cluster cut demand by 25% for three hours with representative workloads.
- [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t003219|32:19]] **Winning over grid operators:** Larger demonstrations, an accurate simulator and a failsafe are needed before planners rely on it.

## Key Claims

- [[Interconnection]] studies assume a new [[Data Center|data center]] will draw its full requested load at the worst possible hour over a seven to ten year horizon, with a line out on a record hot day, and require upgrades if that case overloads a circuit. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t000634|Catalyst with Shayle Kann 6:34]]; mechanism, high confidence)
  > You're saying in the next seven or 10 years in an absolute worst case scenario
- Data centers often use less than their rated capacity because they ramp up over years and keep a buffer; Sivaram offers 75% use of a data hall during an intensive training run as an illustration, not as a measured figure. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t000756|Catalyst with Shayle Kann 7:56]]; mechanism, medium confidence)
  > you may only be utilizing this data hall 75% let's say
- Planning for a data center's full load is justified even when typical use is lower, because an uncontrolled site may reach its full entitlement at the worst time; only control of the load changes that. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t000756|Catalyst with Shayle Kann 7:56]]; opinion, high confidence)
  > I don't think it's incorrect for system operators to plan for a hyperscaler who comes to town
- [[AI Training Workload|AI training]] load jumps by tens or hundreds of megawatts at the start, dips at synchronized checkpoints and drops at the end, while inference is smoother and follows user habits through the day. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t001154|Catalyst with Shayle Kann 11:54]]; mechanism, high confidence)
  > you'll have dips in the power as checkpoints happen
- A data center's load shape is not fixed: a site built to train a model later switches to research, fine-tuning or inference, so Sivaram would not count on one profile lasting even a year. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t001356|Catalyst with Shayle Kann 13:56]]; mechanism, high confidence)
  > I wouldn't count on any given data center having the same load profile for its lifetime or even more than a year
- The share of data center power lost to cooling and other non-computing uses has fallen from about a third to 10 to 20% in newer AI sites, which is why [[Emerald AI]] targets the computing load itself. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t000502|Catalyst with Shayle Kann 5:02]]; number, high confidence)
  > you can get 80 or 90% of the power being turned directly into AI computations
- Sivaram says power demand from data centers has more than doubled every year for several years, which he presents as an AI trend, because computing demand grows more than fourfold a year and outruns gains in chip efficiency. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t001054|Catalyst with Shayle Kann 10:54]]; number, medium confidence)
  > the reason it's more than doubling is because compute demand is more than quadrupling every year
- AI rack power went from about 5 kW a few years ago to 132 kW for [[NVIDIA]]'s GB200 in 2025, with 1 MW racks expected, which concentrates city-sized loads on very small sites. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t001154|Catalyst with Shayle Kann 11:54]]; number, high confidence)
  > The rack is 132 kW. It's liquid cooled and we're headed toward 1 megawatt rack
- Backup diesel generators are a limited source of [[Flexible Data Center|data center flexibility]] because running them regularly would breach their air permits. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t001356|Catalyst with Shayle Kann 13:56]]; mechanism, high confidence)
  > your diesel generator will violate its air permit if you use it
- Computing load can be cut in four ways: pause a job and resume it later, give it fewer chips, lower the clock frequency of the chips, or move it to another site; each workload tolerates these differently. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002000|Catalyst with Shayle Kann 20:00]]; mechanism, high confidence)
  > you might change what we call the clock frequency of the chip to change the rate at which computations happen
- The hard part of data center flexibility is meeting two constraints at once: staying under the exact megawatt limit promised to the grid and keeping the performance each computing customer was promised. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002202|Catalyst with Shayle Kann 22:02]]; mechanism, high confidence)
  > precisely what the grid needs which is not a megawatt more than this limit that we promised
- Moving work between sites suits hyperscalers with many data centers in one region, while delaying work in time is in theory open to any operator. (Shayle Kann, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t001849|Catalyst with Shayle Kann 18:49]]; opinion, medium confidence)
  > it is more readily available to the hyperscalers who have lots and lots of data centers probably within one region
- In August 2025 [[Google]] announced agreements with two utilities, Michigan Power and the [[Tennessee Valley Authority]], to offer [[Demand Response|demand response]] from its data centers by making workloads flexible. (Shayle Kann, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t000247|Catalyst with Shayle Kann 2:47]]; fact, high confidence)
  > they've partnered with two utilities, Michigan Power and TVA, to introduce demand response via workload flexibility
- Sivaram cites a study by [[Tyler Norris]], an adviser to his company, as finding about 100 GW of spare US grid capacity if data centers cut load by around 25% for about two hours at a time, up to 200 hours a year. The show notes give 98 GW for a 0.5% cut in yearly load. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002309|Catalyst with Shayle Kann 23:09]]; number, medium confidence)
  > If we can just make data centers modestly flexible up to 200 hours a year
- Sivaram puts latent US demand from AI data centers at 50 to 100 GW and says it will not get built unless the sites can be flexible, which is why he expects customers to accept terms they refused before. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002309|Catalyst with Shayle Kann 23:09]]; opinion, low confidence)
  > It's just not going to get built unless you have this capability of flexibility
- In a 2025 Phoenix test at an [[Oracle]] data center, with NVIDIA, [[Electric Power Research Institute|EPRI]] and [[Salt River Project]], a GPU cluster held a 25% power reduction for three hours on representative AI workloads, and one run reached 40% within the performance terms. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002848|Catalyst with Shayle Kann 28:48]]; number, medium confidence)
  > one of our runs which showed a 40% reduction still met all of the performance requirements
- Databricks' chief AI scientist expected only about 10% of the work on a representative cluster to be impossible to pause or delay, which leaves most of the load available for some adjustment. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002848|Catalyst with Shayle Kann 28:48]]; number, medium confidence)
  > just 10% of the workloads on a representative datab bricks cluster were non-premptable
- Computing flexibility can be combined with a limited amount of batteries, so that much of a data center's consumption goes offline for a short time. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002848|Catalyst with Shayle Kann 28:48]]; mechanism, medium confidence)
  > You can get [[Computational Load|computational load]] flexibility alongside let's say some limited deployment of batteries
- Data center flexibility depends on a new service agreement in which customers accept a mild power cap less than 1% of the time, a product between fully guaranteed computing and spot computing. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t003017|Catalyst with Shayle Kann 30:17]]; mechanism, medium confidence)
  > less than 1% of the time the chance that your workloads might get power capped
- Sivaram says the head of one AI company with a very latency-sensitive product, an interactive world model, could accept moving some work within about 500 miles for less than 1% of the year, because the added delay is under 50 milliseconds. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t003017|Catalyst with Shayle Kann 30:17]]; number, medium confidence)
  > it's only going to incur less than a 50 millisecond latency penalty
- Grid operators will rely on data center flexibility only after a series of larger demonstrations gives them performance data, with a simulator that predicts each response and a failsafe for the case where it fails. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t003322|Catalyst with Shayle Kann 33:22]]; opinion, high confidence)
  > that ground truth reliability information is what's needed for grid operators and utilities to believe

## Numbers

| Metric | Value | Unit | As of | Region | Speaker | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Share of power used outside computing in older data centers | 33 | percent |  |  | Varun Sivaram | [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t000502\|Catalyst with Shayle Kann 5:02]] |
| Share of power reaching computation in new AI data centers | 80 to 90 | percent | 2025 |  | Varun Sivaram | [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t000502\|Catalyst with Shayle Kann 5:02]] |
| Power of an [[NVIDIA]] GB200 rack | 132 | kW | 2025 |  | Varun Sivaram | [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t001154\|Catalyst with Shayle Kann 11:54]] |
| Spare US grid capacity with flexible data centers, as cited from [[Tyler Norris]] | 100 | GW | 2025 | United States | Varun Sivaram | [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002309\|Catalyst with Shayle Kann 23:09]] |
| Hours a year in which [[Emerald AI]] expects to cap power | 100 to 200 | hours/year | 2025 | United States | Varun Sivaram | [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002700\|Catalyst with Shayle Kann 27:00]] |
| Demand reduction sustained in the Phoenix demonstration | 25 | percent | 2025 | Arizona | Varun Sivaram | [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002848\|Catalyst with Shayle Kann 28:48]] |
| Length of the Phoenix demand reduction | 3 | hours | 2025 | Arizona | Varun Sivaram | [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002848\|Catalyst with Shayle Kann 28:48]] |
| Data centers' share of US electricity use | about 4 | percent | 2025 | United States | Varun Sivaram | [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002458\|Catalyst with Shayle Kann 24:58]] |
| AI [[Computational Load\|data center load]] | about 5 | GW | 2025 | United States | Varun Sivaram | [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002458\|Catalyst with Shayle Kann 24:58]] |

## Mental Models

- **Studied load and operated load:** A site has two load profiles: the worst case that planners study and the one it actually runs. The gap is [[System Headroom|headroom]], but it cannot be used until someone controls the load and proves it, because planners cannot bank on a [[Pattern Energy|pattern]] they do not control. (Shayle Kann, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t000942|Catalyst with Shayle Kann 9:42]])
- **Nearly [[Firm Transportation|firm service]]:** Between guaranteed and [[Interruptible Transportation|interruptible service]] lies a tier that is left alone about 99% of the time and capped mildly in the rest. If the scarce good, here power or chips, arrives sooner that way, many buyers will take the tier. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002458|Catalyst with Shayle Kann 24:58]])

## Predictions

- [ ] [[Emerald AI]] plans to reach commercial scale, with whole data centers able to flex their power, early in 2026. **Deadline:** 2026. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t003322|Catalyst with Shayle Kann 33:22]])
  > we at Emerald AI plan to hit commercial scale early next year
- [ ] Data centers will grow from about 4% of US electricity use in 2025 to 12% by the end of the decade. **Deadline:** 2030-12-31. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002458|Catalyst with Shayle Kann 24:58]])
  > grow to 12% by the end of the decade
- [ ] AI data centers could reach 50 GW or more and as much as 25% of US electricity load by 2035 and beyond, becoming by far the country's largest user. **Deadline:** 2035-12-31. (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002700|Catalyst with Shayle Kann 27:00]])
  > to 25% of American load by 2035 and beyond

## Disagreements

- **Whether AI customers will accept interruptions:** Scarce power and scarce chips have changed the bargain, and after talking to hundreds of AI companies he expects many to accept rare, mild power caps. Against: The older industry position, described by Shayle Kann, that uptime commitments to customers make [[Computational Load|data center load]] inflexible (Varun Sivaram, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002309|Catalyst with Shayle Kann 23:09]])

## Concepts

- [[Flexible Data Center]]
- [[Load Flexibility]]
- [[Temporal Flexibility]]
- [[Spatial Flexibility]]
- [[Curtailment-Enabled Headroom]]
- [[System Headroom]]
- [[Large Load Interconnection]]
- [[Data Center Utilization]]
- [[AI Training Workload]]
- [[AI Inference Workload]]
- [[Computational Load]]
- [[Power Usage Effectiveness]]
- [[IT Load]]
- [[Load Ramp]]
- [[Demand Response]]
- [[Hyperscale Data Center]]
- [[Load Growth]]
- [[Data Center]]
- [[Behind-the-Meter Generation]]

## Entities

- [[Emerald AI]] (company)
- [[NVIDIA]] (company)
- [[Oracle]] (company)
- [[Google]] (company)
- Databricks (company)
- [[Salt River Project]] (company)
- [[Indiana Michigan Power]] (company)
- [[Tennessee Valley Authority]] (agency)
- [[Electric Power Research Institute]] (organization)
- Varun Sivaram (person)
- Shayle Kann (person)
- [[Tyler Norris]] (person)

## Referenced Sources

- [[Tyler Norris]]'s [[Duke Energy|Duke]] University study of [[System Headroom|grid headroom]] for flexible data centers, Tyler Norris (paper, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002309|Catalyst with Shayle Kann 23:09]])
- Preprint on the Phoenix [[Data Center|data center]] power flexibility demonstration, [[Emerald AI]] and partners (paper, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002848|Catalyst with Shayle Kann 28:48]])
- [[Google]] post on moving video indexing to other hours, Google (other, [[Catalyst with Shayle Kann 2025-08-28 The mechanics of data center flexibility (Transcript)#^t002000|Catalyst with Shayle Kann 20:00]])

## Open Questions

- Has any grid operator connected a [[Data Center|data center]] at less than its full rating because of software-controlled flexibility?
- Does the 25% reduction hold for a whole campus with paying customers, and not only for a test cluster?
- What penalty applies when a [[Flexible Data Center|flexible data center]] misses its megawatt limit in a real emergency?
- How many AI customers have signed contracts that allow power caps, and at what discount?
- How much of a data center's load would need batteries or [[Behind-the-Meter Generation|on-site generation]] to cover the part that cannot be paused?
- Which limit applies to the power caps? Sivaram speaks of less than 1% of the time and also of up to 200 hours a year, which is more than 2% of a year.
