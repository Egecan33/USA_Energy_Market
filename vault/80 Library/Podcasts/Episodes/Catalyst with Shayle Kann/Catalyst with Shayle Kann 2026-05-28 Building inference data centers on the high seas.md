---
type: episode
title: Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas
show: Catalyst with Shayle Kann
date: '2026-05-28'
duration_min: 48
episode_url: https://traffic.megaphone.fm/PSMI9554989058.mp3
transcript: '[[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)]]'
guests:
- Garth Sheldon-Coulson
pillars:
- generation
- demand-load-growth
tags:
- pillar/generation
- pillar/demand-load-growth
signal: 3
sources:
- '[[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)]]'
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

> Panthalassa's CEO argues that untethered steel nodes riding deep-ocean waves can power sealed AI servers at near-constant output, a case that still rests on models, lab tests and prototypes run at sea for weeks.

[[Catalyst with Shayle Kann]] · 2026-05-28 · Guests: [[Garth Sheldon-Coulson]] (Co-founder and CEO, Panthalassa) · [Listen](https://traffic.megaphone.fm/PSMI9554989058.mp3) · [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)|Transcript]]

## Summary

Shayle Kann asks Garth Sheldon-Coulson, co-founder and CEO of Panthalassa, whether AI compute could run on the open ocean. A node is a steel hull 10 to 30 meters across and 70 to 100 meters deep. As it bobs, the hull shape pushes seawater up into a pressurized reservoir that drives a water turbine, and the lower part pushes the node forward so it can be steered without a cable or mooring. Sheldon-Coulson says older wave energy stayed near the coast because it needed a cable and the seafloor, which kept it out of the best resource. He puts average wave height in his target southern waters at about 4 to 4.5 meters, rarely under three, and says simulations over about ten years of weather data give 99% to 99.8% payload availability with a battery of two to four hours. Without the battery, steel is about half the cost. With compute on board the node is only a fifth to a tenth of the total, so the company now prefers uptime and simple manufacturing over the cheapest power, at a claimed 3.5 to 4 cents per kWh. Kann presses on maintenance, since power electronics and servers fail on land too. The answer is a design with one moving part, long endurance tests, and nodes that sail home for a payload swap in one to two weeks. Sheldon-Coulson concedes that whether the no-maintenance goal is met remains to be seen. He sees the market as long-running inference and reinforcement learning, not large training clusters or services that need very low latency. A pilot series is due in the water from October 2026 and larger systems from early 2028.

## Why It Matters

It adds a fifth type to Kann's list of [[Data Center|data center]] archetypes, one that needs no grid connection and in theory avoids local opposition. The useful test is what is proven: at sea the company has shown prototypes for weeks, while the cost, availability and failure-rate figures are the CEO's own and come from models or lab work. Each node carries about 400 kW, which Kann compares to one hyperscale server rack, and he speaks of deploying thousands or tens of thousands of them.

## Episode Map

- [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t000210|2:10]] **How a node works:** Hull shape pumps seawater into a reservoir and through a turbine, and also moves the node forward, so it needs no cable, mooring or propeller.
- [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t001040|10:40]] **Why leave the coast:** Earlier wave energy stayed near shore for the cable and the seafloor; the open ocean has more energy and fewer competing uses.
- [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t001405|14:05]] **The wave resource:** Waves store wind energy, so output in the southern oceans is steadier than wind or solar, with a small battery covering the dips.
- [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t001936|19:36]] **Unit economics:** Steel, coatings and power train dominate node cost, but servers dominate the full system, which shifts the goal from cheap power to uptime.
- [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t002451|24:51]] **Size and density:** A node carries 200 kW to 1 MW, about one dense server rack, and the guest compares footprint with land-based power.
- [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t002659|26:59]] **Maintenance of nodes and servers:** The design aims for no maintenance at sea; failed units are recovered, and server failures are built into the fleet model.
- [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t003650|36:50]] **Which workloads fit:** Long-running inference and reinforcement learning fit; tightly linked training clusters and very low latency services do not.
- [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t004112|41:12]] **What is built and what comes next:** Prototypes ran in 2021 and 2024, a pilot series starts in October 2026 and larger systems are planned from early 2028.

## Key Claims

- Panthalassa's node makes power like a small hydro plant at sea: its up and down motion on the waves forces seawater into a pressurized reservoir, and that water drives a turbine and returns in a mostly closed loop. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t000316|Catalyst with Shayle Kann 3:16]]; mechanism, high confidence)
  > causes water to be forced up into a pressurized reservoir
- A Panthalassa node propels itself without an engine: the lower hull is shaped so that bobbing pushes water backwards, which keeps the node moving forward, and the operator only has to steer. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t000630|Catalyst with Shayle Kann 6:30]]; mechanism, high confidence)
  > because of the up and down motion pushes water backwards, and that causes the system to move forward
- Marine energy has mostly been built near the coast because developers wanted a power cable to shore and a seafloor connection to moor against or push against, although the energy per area there is much lower than in the open ocean. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t001040|Catalyst with Shayle Kann 10:40]]; mechanism, high confidence)
  > if you're gonna run a cable, you better be close to shore
- Waves act as storage for wind energy: they build up over long distances and travel with little loss, so they keep coming after the wind stops. Panthalassa's CEO calls the southern hemisphere wave resource the world's biggest solar battery. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t001506|Catalyst with Shayle Kann 15:06]]; mechanism, medium confidence)
  > when the wind stops, the waves keep going
- Panthalassa's CEO says an object about 15 meters across in its target southern waters meets about 2.5 MW of wave energy on average, because wave height averages 4 to 4.5 meters and rarely falls below three. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t001617|Catalyst with Shayle Kann 16:17]]; number, medium confidence)
  > two and a half megawatts on average in those areas
- Panthalassa's simulations over 11 years of historical weather data put the best design at 99% to 99.8% availability for the computing payload, with a few summer days when output falls to about half but not to zero. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t001830|Catalyst with Shayle Kann 18:30]]; number, medium confidence)
  > usually optimum is somewhere between like 99 and 99.8% availability on the payload
- Most Panthalassa node designs carry a battery of two to four hours of payload demand, which costs about as much as the steel, or about a third of the cost of a system with a battery. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t001936|Catalyst with Shayle Kann 19:36]]; number, medium confidence)
  > about a third of the cost structure in a system that did have battery
- Without a battery, about half the cost of a Panthalassa node is steel, about a quarter is the power train of turbine, generator and power electronics, and a little less than a quarter is marine coatings. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t002038|Catalyst with Shayle Kann 20:38]]; number, medium confidence)
  > about a quarter is your power train
- When a wave-powered node carries AI servers, the node itself can be only a fifth to a tenth of total cost, counting several server replacements over time, so the value sits in the payload and not the power device. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t002140|Catalyst with Shayle Kann 21:40]]; number, medium confidence)
  > the node is the node itself is like a fifth to a tenth of the cost structure
- High chip costs change what a power developer should optimize: Panthalassa began by chasing one-cent [[Levelized Cost of Energy|LCOE]] and now accepts higher node costs in return for more uptime, more battery and simpler manufacturing. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t002243|Catalyst with Shayle Kann 22:43]]; mechanism, high confidence)
  > optimize in the direction of higher node costs in favor of higher uptime
- Panthalassa's CEO claims designs with power at two cents per kWh, and says the economic optimum for its use is about 3.5 to 4 cents per kWh at a [[Capacity Factor|capacity factor]] above 90%. No commercial unit is operating yet. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t002243|Catalyst with Shayle Kann 22:43]]; number, low confidence)
  > the optimum tends to be in the four cent, three and a half to four cent per kilowatt-hour range
- A single Panthalassa node is rated from 200 kW to 1 MW, with the economic optimum expected around 400 kW. Kann compares that to one server rack in a [[Hyperscale Data Center|hyperscale data center]]. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t002451|Catalyst with Shayle Kann 24:51]]; number, high confidence)
  > will end up being in the 400 kilowatt range
- Panthalassa argues that the right cost comparison is with a power plant and a [[Data Center|data center]] together, because cold seawater cools the servers for free and the sealed node replaces the building. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t002349|Catalyst with Shayle Kann 23:49]]; opinion, medium confidence)
  > our object is actually replacing both power plant and data center
- Panthalassa designs its nodes to run without maintenance at sea, with a rigid hull and one water turbine as the only moving part, but its CEO says it remains to be seen whether that design goal is achieved. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t002759|Catalyst with Shayle Kann 27:59]]; fact, high confidence)
  > it remains to be seen whether we achieve that design goal
- Recovering or redeploying every node over hundreds or thousands of miles would break Panthalassa's cost structure, so the model depends on failures being occasional. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t003120|Catalyst with Shayle Kann 31:20]]; mechanism, high confidence)
  > that would start to break your cost structure
- Panthalassa's fleet model, using failure rates from real GPU deployments, shows servers at sea about one percent less available on average than on land if nodes are deployed and recovered at the right cadence. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t003223|Catalyst with Shayle Kann 32:23]]; number, low confidence)
  > maybe one percent lower availability on average than systems on land
- Panthalassa expects chips in its sealed payloads to fail less than on land, because cooling is colder and there is no oxygen, vibration or dust. It cites earlier data from Iceland and underwater deployments, not its own results. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t003650|Catalyst with Shayle Kann 36:50]]; forecast, low confidence)
  > have actually been shown to produce significantly lower failure rates
- Satellite links add only about 100 milliseconds of delay, which is small beside the time an AI agent takes on a long task, so remote compute suits long-running inference but not search results or self-driving cars. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t003859|Catalyst with Shayle Kann 38:59]]; mechanism, medium confidence)
  > the additional latency that we have is only like 100 milliseconds
- Reinforcement learning suits scattered small clusters because each one can test many paths alone and send results back to a training cluster on land. Traditional training, which needs about 100 MW tightly linked in one place, does not suit them. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t004009|Catalyst with Shayle Kann 40:09]]; mechanism, medium confidence)
  > traditional training where you need 100 megawatt clusters tightly interconnected all in one place
- By May 2026 Panthalassa had put prototypes in the water in 2021 and 2024 that showed computing, hydrogen production and propulsion, with sea time measured in weeks. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t004225|Catalyst with Shayle Kann 42:25]]; fact, high confidence)
  > operating at sea for reasonably long periods of weeks

## Numbers

| Metric | Value | Unit | As of | Region | Speaker | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Node width at the top | 10 to 30 | meters | 2026-05 |  | Garth Sheldon-Coulson | [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t000938\|Catalyst with Shayle Kann 9:38]] |
| Node depth in the water column | 70 to 100 | meters | 2026-05 |  | Garth Sheldon-Coulson | [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t000938\|Catalyst with Shayle Kann 9:38]] |
| Average wave energy crossing a 15 meter wide object, as stated | 2.5 | MW |  | Southern hemisphere oceans | Garth Sheldon-Coulson | [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t001617\|Catalyst with Shayle Kann 16:17]] |
| Average wave height in target regions | around 4 to 4.5 | meters |  | Southern hemisphere oceans | Garth Sheldon-Coulson | [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t001617\|Catalyst with Shayle Kann 16:17]] |
| Simulated payload power availability at the economic optimum | 99 to 99.8 | percent | 2026-05 | Southern hemisphere oceans | Garth Sheldon-Coulson | [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t001830\|Catalyst with Shayle Kann 18:30]] |
| On-board battery size | 2 to 4 | hours of payload demand | 2026-05 |  | Garth Sheldon-Coulson | [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t001725\|Catalyst with Shayle Kann 17:25]] |
| Steel share of node cost, without battery | about 50 | percent | 2026-05 |  | Garth Sheldon-Coulson | [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t002038\|Catalyst with Shayle Kann 20:38]] |
| Claimed cost of power at the economic optimum | 3.5 to 4 | cents/kWh | 2026-05 |  | Garth Sheldon-Coulson | [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t002243\|Catalyst with Shayle Kann 22:43]] |
| Claimed cost of power, lowest-cost designs | 2 | cents/kWh | 2026-05 |  | Garth Sheldon-Coulson | [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t002243\|Catalyst with Shayle Kann 22:43]] |
| Power capacity of one node | 200 to 1,000 | kW | 2026-05 |  | Garth Sheldon-Coulson | [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t002451\|Catalyst with Shayle Kann 24:51]] |
| Node and factory footprint against the weighted average of other energy sources, a mix dominated by solar and hydro | about one one-hundredth |  | 2026-05 |  | Garth Sheldon-Coulson | [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t002554\|Catalyst with Shayle Kann 25:54]] |
| Time for a node to return to shore on command | 1 to 2 | weeks | 2026-05 |  | Garth Sheldon-Coulson | [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t003538\|Catalyst with Shayle Kann 35:38]] |
| Added latency from the satellite link | about 100 | milliseconds | 2026-05 |  | Garth Sheldon-Coulson | [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t003859\|Catalyst with Shayle Kann 38:59]] |

## Mental Models

- **Payload value sets the power design:** When the equipment using the power costs far more than the power plant, the best design stops chasing the lowest cost per kWh and buys uptime instead, because every idle hour wastes the expensive payload. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t002243|Catalyst with Shayle Kann 22:43]])
- **Get the behavior from the shape:** If a rigid shape can do the job of a moving part, prefer the shape: Panthalassa uses hull geometry both to pump water and to propel the node, which leaves one turbine as the only part that moves. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t001304|Catalyst with Shayle Kann 13:04]])

## Predictions

- [ ] Panthalassa will start putting its Ocean 3 pilot series in the water in October 2026. **Deadline:** 2026-10-31. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t004225|Catalyst with Shayle Kann 42:25]])
  > this series we start to put in the water in uh October of this year
- [ ] Panthalassa will have an autonomous fleet of Ocean 3 nodes at sea by spring or summer 2027, showing propulsion, power generation and inference compute. **Deadline:** 2027-09. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t004225|Catalyst with Shayle Kann 42:25]])
  > by spring or summer of next year, we'll have an autonomous fleet out there
- [ ] Panthalassa will begin full-scale systems, built for southern hemisphere oceans, in early 2028. **Deadline:** 2028-06. (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t004337|Catalyst with Shayle Kann 43:37]])
  > when we go to the really full scale systems starting in early 2028

## Disagreements

- **Where wave energy should be built:** Cut the cable and go to the deep ocean, where the energy is stronger and steadier and there are fewer competing uses. Against: The historical marine energy approach of coastal, cabled and moored devices (Garth Sheldon-Coulson, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t001200|Catalyst with Shayle Kann 12:00]])
- **Whether the hardware can go without maintenance:** Generators, inverters and power electronics fail on land, so they would likely fail at sea too, and fetching a node would be costly. Against: Garth Sheldon-Coulson's claim that nothing on the node should need maintenance on relevant time frames (Shayle Kann, [[Catalyst with Shayle Kann 2026-05-28 Building inference data centers on the high seas (Transcript)#^t002759|Catalyst with Shayle Kann 27:59]])

## Concepts

- [[AI Inference Workload]]
- [[Data Center]]
- [[Hyperscale Data Center]]
- [[Off-Grid Data Center]]
- [[Data Center Utilization]]
- [[Computational Load]]
- [[Capacity Factor]]
- [[Levelized Cost of Energy]]
- [[Battery Energy Storage System]]
- [[Storage Duration]]

## Entities

- Panthalassa (company)
- Garth Sheldon-Coulson (person)
- Shayle Kann (person)
- Energy Impact Partners (company)

## Open Questions

- Will the hulls, turbines and power electronics survive years in the southern oceans, when prototypes have run for weeks?
- What does a node cost per kW once recovery, redeployment and decommissioning are counted?
- Which jurisdiction applies to a compute facility hundreds of miles from any coast? Kann raises it in the introduction and it is not answered.
- Can sealed payloads reach lower chip failure rates than land-based data centers in the company's own fleet data?
