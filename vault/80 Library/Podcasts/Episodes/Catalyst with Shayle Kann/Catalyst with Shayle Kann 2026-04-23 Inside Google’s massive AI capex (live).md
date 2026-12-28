---
type: episode
title: Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live)
show: Catalyst with Shayle Kann
date: '2026-04-23'
duration_min: 36
episode_url: https://traffic.megaphone.fm/PSMI8020037435.mp3?updated=1776874625
transcript: '[[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)]]'
guests:
- Amin Vahdat
pillars:
- demand-load-growth
- storage-flexibility
- reliability-resilience
- project-finance-development
tags:
- pillar/demand-load-growth
- pillar/storage-flexibility
- pillar/reliability-resilience
- pillar/project-finance-development
signal: 4
sources:
- '[[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)]]'
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

> [[Google]]'s AI infrastructure chief Amin Vahdat says very high [[Data Center|data center]] reliability is not intrinsic but a cost choice, and points to a gigawatt of [[Demand Response|demand response]] agreed with utilities.

[[Catalyst with Shayle Kann]] · 2026-04-23 · Guests: [[Amin Vahdat]] (Chief technologist for AI infrastructure, Google) · [Listen](https://traffic.megaphone.fm/PSMI8020037435.mp3?updated=1776874625) · [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)|Transcript]]

## Summary

Shayle Kann interviews Amin Vahdat, [[Google]]'s chief technologist for AI infrastructure, live at Transition-AI in San Francisco, after Google said it would spend $175 to $185 billion on capital projects in 2026. They begin with scale. Training wants the newest and largest cluster about every year, so gigawatt sites that lose that role will probably serve inference. Inference does not strictly need a gigawatt, or even 100 MW, and as models get faster users will want it closer. Vahdat still expects a medium number of medium-sized data centers plus a few large ones, because very many small sites carry management overhead. He then argues that high reliability is not intrinsic. It made sense when compute was a small share of service cost and could be over-provisioned. Now that compute is scarce, he says internal customers would very often take two nines and twice the capacity over four nines and half. The same willingness underlies agreements with utilities for a gigawatt of [[Demand Response|demand response]], in which Google reduces load in the peak week so the utility need not build for it. Google would rather be grid connected and uses on-site power mainly to start sooner, perhaps with mobile equipment. Kann presses on over-provisioning and stranded generation; Vahdat says he would love to have the problem of excess energy and does not expect it in the next few years. He calls [[Microgrid|microgrid]] software underinvested. He refuses to rank power, chips and labor as limits, since all are at their maximum. He closes on cost: buildings designed for one type of rack save money but give up flexibility, and that trade now pays because accelerators may draw about 100 times the power of storage racks.

## Why It Matters

If a large buyer of power says two nines can be acceptable for some computing, the assumption that every [[Data Center|data center]] needs the highest reliability weakens. Vahdat draws the consequence for utilities himself: with [[Demand Response|demand response]] they need not provision for their worst week. The evidence is one company's account of itself. Vahdat gives no detail on which workloads run at lower reliability, which utilities signed, or how often [[Google]] would be called to reduce load.

## Episode Map

- [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t000002|0:02]] **How big the spending is:** Kann compares [[Google]]'s planned 2026 capital spending with US transmission investment, the Vogtle nuclear plant and NASA's budget.
- [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t000209|2:09]] **Scale for training and for inference:** Training clusters turn over about yearly and pass to serving; inference can run at much smaller sites.
- [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t000721|7:21]] **Locality and the size of future sites:** Faster models make distance matter; Vahdat expects a medium number of medium-sized sites plus a few large ones.
- [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t000937|9:37]] **Why reliability is so high, and why it can fall:** Over-provisioning made sense when compute was cheap relative to the service; scarcity changes the choice.
- [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t001156|11:56]] **Behind-the-meter power and [[Demand Response|demand response]]:** Google prefers grid power, uses on-site supply to start sooner and has agreed a gigawatt of demand response.
- [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t001608|16:08]] **Stranded generation and [[Microgrid|microgrids]]:** Vahdat does not foresee excess energy soon and calls the control software underinvested.
- [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t001915|19:15]] **[[Vertically Integrated Utility|Vertical integration]]:** Designing chips, racks, buildings, power and models together adds small gains that multiply.
- [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t002117|21:17]] **What limits growth:** Vahdat will not choose between labor, power and chips.
- [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t002327|23:27]] **Physical AI and the edge:** Safety-critical computing is likely to sit on the device, though shared factory deployments remain possible.
- [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t002744|27:44]] **Lowering the cost per megawatt:** Purpose-built buildings cut wasted space but limit reuse.

## Key Claims

- [[Google]] said with its fourth quarter 2025 earnings that it intended to spend $175 to $185 billion on capital projects in 2026, not all of it for AI infrastructure. (Shayle Kann, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t000002|Catalyst with Shayle Kann 0:02]]; number, high confidence)
  > somewhere between 175 and 185 billion dollars in CapEx this year
- Google's planned 2026 capital spending is five to seven times what the United States spends on electricity transmission in a year, which Kann puts at roughly $25 to $35 billion. (Shayle Kann, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t000106|Catalyst with Shayle Kann 1:06]]; number, medium confidence)
  > We spend about 25 or 35 billion dollars a year in CapEx on transmission
- Whoever trains leading AI models wants the newest cluster essentially every year, so a gigawatt site used for training will probably move to serving inference after about one or two years. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t000410|Catalyst with Shayle Kann 4:10]]; mechanism, high confidence)
  > Now you got a gigawatt of capacity that used to be used for training. What are you gonna do with it? Probably gonna serve on it.
- [[AI Inference Workload|AI inference]] does not strictly need a gigawatt [[Data Center|data center]] and probably not even 100 MW, although the largest models run on many chips at once and need compute, storage and networking located together. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t000410|Catalyst with Shayle Kann 4:10]]; fact, high confidence)
  > You probably don't even need 100 megawatts of capacity
- As AI models become more efficient and interactive, network distance will become noticeable to users, so inference will want geographic locality; Vahdat says that point has not been reached. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t000721|Catalyst with Shayle Kann 7:21]]; forecast, medium confidence)
  > You're going to want to have geographic locality
- Google has generally found a smaller number of larger data centers easier to build than many small ones, because a thousand sites each with 0.1% of capacity bring management overhead, although too much concentration hurts fault tolerance and locality. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t000827|Catalyst with Shayle Kann 8:27]]; mechanism, high confidence)
  > it's easier to build a smaller number of larger sites
- Vahdat expects the future AI fleet to be a medium number of medium-sized data centers plus a small number of large ones, and he apologizes for the lack of precision. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t000827|Catalyst with Shayle Kann 8:27]]; forecast, medium confidence)
  > medium number of medium-sized data centers augmented with a small number of large data centers
- The very high power reliability of data centers is not intrinsic to computing, and the industry should be thinking about lower reliability power delivery overall. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t001040|Catalyst with Shayle Kann 10:40]]; opinion, medium confidence)
  > no, it is not intrinsic, and we should be thinking about lower reliability
- Data centers were built for very high availability because compute was a small share of the cost of a software service, so over-provisioning was cheap; once compute is scarce and a much larger share, that logic reverses. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t001040|Catalyst with Shayle Kann 10:40]]; mechanism, high confidence)
  > a much larger fraction of your overall service cost is in the compute
- Asked to choose between four nines of availability with half the capacity and two nines with twice the capacity, Google's internal customers very often, though not always, would take the extra capacity. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t001156|Catalyst with Shayle Kann 11:56]]; fact, medium confidence)
  > Very often, not always, very often they'll say, Oh my gosh, give me two extra capacity
- Vahdat says trading reliability for capacity is already happening at Google, but he declines to give details. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t001156|Catalyst with Shayle Kann 11:56]]; fact, medium confidence)
  > Without saying too much, it's happening
- Google prefers grid-connected capacity to behind-the-meter power, because a site that supplies itself has to provision for its whole reliability level alone. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t001257|Catalyst with Shayle Kann 12:57]]; opinion, high confidence)
  > If you're behind the meter, you're gonna have to do all that provisioning uh yourself
- Google reached agreements with utilities for one gigawatt of [[Demand Response|demand response]] across its fleet in March 2026. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t001257|Catalyst with Shayle Kann 12:57]]; fact, high confidence)
  > agreements with utilities for a gigawatt of demand response across our fleet
- When a data center agrees to reduce load in the utility's peak week, the utility no longer has to provision for its worst week of the year, which Vahdat says means more available power and less cost for Google and for ratepayers in the region. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t001401|Catalyst with Shayle Kann 14:01]]; mechanism, medium confidence)
  > that allows them to provision not for their worst, coldest, hottest, whatever it is, uh, week of the year
- Google accepts [[Behind-the-Meter Generation|behind-the-meter generation]] when it brings capacity up fastest, as [[Bridge Power|bridge power]] that could be mobile, while it invests with utilities in transmission that may arrive a year or two later. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t001401|Catalyst with Shayle Kann 14:01]]; fact, high confidence)
  > we like behind the meter if it means that we get the capacity up most quickly
- Bridge power that must meet even two nines of reliability without the grid needs heavy over-provisioning on site, which raises the question of what happens to that equipment once the grid connection arrives. (Shayle Kann, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t001506|Catalyst with Shayle Kann 15:06]]; mechanism, medium confidence)
  > You end up over provisioning really heavily, and then eventually you get the grid connection, and now what do you do with all this stuff?
- The software that controls data center [[Microgrid|microgrids]] is underinvested: in a demand response event a site may give up 20 to 40% of its load, and software must decide which workloads move, slow down or stop. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t001814|Catalyst with Shayle Kann 18:14]]; opinion, medium confidence)
  > maybe we need to give up 20%, 30%, 40% of our capacity
- Vahdat will not rank power, chips and labor as limits on AI growth, and he widens labor to data center construction and its supply chain; he says all of them are at the edge of what Google can do and none is easier to scale. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t002223|Catalyst with Shayle Kann 22:23]]; opinion, high confidence)
  > every single one of those is at the limit of what we can do for the envelope that we have
- Buildings designed for one kind of equipment, such as GPUs, TPUs or disks, cut cost but lose fungibility: a disk building later filled with accelerators would leave a lot of empty space. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t002953|Catalyst with Shayle Kann 29:53]]; mechanism, high confidence)
  > this building is gonna be a GPU building, that building is gonna be a TPU building, and that building is gonna be a disk building
- The power gap between storage and compute used to be at most tenfold, while the gap between storage and accelerators is approaching a hundredfold and widening because accelerators draw more power each generation. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t003054|Catalyst with Shayle Kann 30:54]]; number, medium confidence)
  > The difference between storage and accelerators are approaching 100x
- The same accelerator can draw up to about twice as much power from the utility or batteries for one workload as for another, with training and serving showing very different profiles. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t003154|Catalyst with Shayle Kann 31:54]]; number, medium confidence)
  > for one workload versus another, could be a factor of two

## Numbers

| Metric | Value | Unit | As of | Region | Speaker | Source |
| --- | --- | --- | --- | --- | --- | --- |
| [[Google]] planned capital spending | 175 to 185 | billion $ | 2026 | Global | Shayle Kann | [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t000002\|Catalyst with Shayle Kann 0:02]] |
| US annual electricity transmission investment, as stated by Kann | about 25 to 35 | billion $/year | 2026 | United States | Shayle Kann | [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t000106\|Catalyst with Shayle Kann 1:06]] |
| Cost of the Vogtle nuclear plant, as stated by Kann | about 30 | billion $ |  | Georgia | Shayle Kann | [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t000106\|Catalyst with Shayle Kann 1:06]] |
| Size of Google's first [[Data Center\|data center]] in The Dalles, Oregon | 10 | MW |  | Oregon | Amin Vahdat | [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t000309\|Catalyst with Shayle Kann 3:09]] |
| Google [[Demand Response\|demand response]] agreements with utilities | 1 | GW | 2026-03 |  | Amin Vahdat | [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t001257\|Catalyst with Shayle Kann 12:57]] |
| Downtime a year at 99% availability | 3.65 | days |  |  | Amin Vahdat | [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t001156\|Catalyst with Shayle Kann 11:56]] |
| Share of site load that might be given up in a demand response event, illustrative | 20 to 40 | percent | 2026 |  | Amin Vahdat | [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t001814\|Catalyst with Shayle Kann 18:14]] |
| Power density ratio of accelerator racks to disk racks | approaching 100 | times | 2026 |  | Amin Vahdat | [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t003054\|Catalyst with Shayle Kann 30:54]] |

## Mental Models

- **Reliability follows the cost share of compute:** How many nines to buy depends on what an idle or failed unit costs. When compute is a small part of service cost, over-provision and demand high availability. When compute is scarce and dominant, accept more downtime for more capacity. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t001040|Catalyst with Shayle Kann 10:40]])
- **Training sites age into serving sites:** Because training chases the newest chips about every year, the large sites built for it become the supply for inference. Judge a gigawatt campus by its second use as well as its first, much as search capacity shifted from building the index to serving it. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t000410|Catalyst with Shayle Kann 4:10]])
- **Optimization costs fungibility:** A building matched to one power density wastes less but cannot be repurposed cheaply. The more unequal the equipment types become and the larger compute's share of cost, the more specialization pays. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t003054|Catalyst with Shayle Kann 30:54]])

## Predictions

- [ ] There will not be too much energy or excess generating capacity in the next few years. (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t001712|Catalyst with Shayle Kann 17:12]])
  > I don't think it's the next few years where we have too much

## Disagreements

- **[[Data Center|Data center]] reliability requirements:** Four or five nines is not intrinsic; many workloads would trade availability for capacity. Against: The long-held industry view, described by Kann as gospel, that data centers require the highest reliability (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t001040|Catalyst with Shayle Kann 10:40]])
- **The single limit on AI growth:** Labor, power and chips all bind at once and none can be singled out. Against: Public arguments that name either chips or power as the rate limiter (Amin Vahdat, [[Catalyst with Shayle Kann 2026-04-23 Inside Google’s massive AI capex (live) (Transcript)#^t002223|Catalyst with Shayle Kann 22:23]])

## Concepts

- [[Data Center]]
- [[Hyperscale Data Center]]
- [[Flexible Data Center]]
- [[AI Training Workload]]
- [[AI Inference Workload]]
- [[Demand Response]]
- [[Load Flexibility]]
- [[Spatial Flexibility]]
- [[Behind-the-Meter Generation]]
- [[Speed to Power]]
- [[Microgrid]]
- [[Stranded Cost]]
- [[Computational Load]]
- [[Data Center Utilization]]
- [[Large Load Interconnection]]
- [[Energy Affordability]]

## Entities

- [[Google]] (company)
- [[NVIDIA]] (company)
- Waymo (company)
- [[xAI]] (company)
- Amin Vahdat (person)
- Shayle Kann (person)

## Open Questions

- Which [[Google]] workloads already run at lower reliability, and how much backup equipment does that avoid?
- How often and for how long can utilities call on Google's gigawatt of [[Demand Response|demand response]], and at which sites?
- What happens to bridge generation once the grid connection arrives, given that it must be over-provisioned to work alone?
- Can operators without Google's control of chips, models and buildings offer the same flexibility?
- Will it be easier in three to five years to connect one gigawatt site or fifty sites of 20 MW?
