---
type: episode
title: Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center
show: Volts
date: '2026-09-16'
duration_min: 75
episode_url: https://www.volts.wtf/p/how-to-build-a-more-flexible-quieter
transcript: '[[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)]]'
guests:
- Nelson Abramson
pillars:
- demand-load-growth
- storage-flexibility
- reliability-resilience
- transmission-interconnection
tags:
- pillar/demand-load-growth
- pillar/storage-flexibility
- pillar/reliability-resilience
- pillar/transmission-interconnection
signal: 4
sources:
- '[[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)]]'
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

> Verrus argues a [[Data Center|data center]] built around a medium-voltage power plane and a four-hour [[Lithium Iron Phosphate Battery|LFP battery]] gets far more compute from a fixed [[Interconnection|interconnection]], yet engineering answers have not ended local opposition.

[[Volts]] · 2026-09-16 · Guests: [[Nelson Abramson]] (CEO, Verrus) · [Listen](https://www.volts.wtf/p/how-to-build-a-more-flexible-quieter) · [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)|Transcript]]

## Summary

Nelson Abramson, CEO of Verrus and a two-decade [[Google]] veteran, argues that a gigawatt campus is an energy asset that happens to consume real estate, while the core design has only been scaled up for 30 years. His design combines three parts. A medium-voltage power plane keeps power at higher voltage for longer and removes the 500 kW to 2 MW buckets that strand capacity, so idle servers can be pooled statistically. A four-hour [[Lithium Iron Phosphate Battery|LFP battery]] replaces diesel as primary backup, while server-level batteries take over the sub-cycle role of the room-scale lead-acid UPS. Priority-aware capping, run by the tenant, sheds lower-priority compute. Verrus claims this reaches up to 77% of provisioned utility capacity against about 49% for a conventional design, though both are modeled and no commercial site exists. David Roberts presses on duration. Abramson answers that four hours is sized at the worst case and matches the two-to-four-hour strips in [[Demand Response|demand response]] and capacity programs, that grid stress during heat domes is confined to part of each day, and that recharge uses non-firm spare interconnect. He adds that extra battery is cheaper than idle servers. He concedes that Salem plans include diesels because customers want optionality. The second half turns to noise, water and siting: air-cooled chillers with adiabatic misting on the worst days, under 12 million gallons a year in Michigan, and by-right industrial land. Even with a $10 million benefits package and about $300 million in projected property taxes, both projects face fierce opposition, including recall petitions in Lyon Township and moratorium talk in Salem. Roberts suggests opposition has detached from concrete concerns; Abramson declines that framing and calls residents' questions legitimate. He supports mandatory [[Ride-Through|ride-through]] and welcomes losing that moat.

## Why It Matters

Flexible large-load arguments usually stay at the level of grid studies. This episode gives a developer's concrete design: how a battery is sized, what recharge needs from the utility, and how a fixed [[Interconnection|interconnection]] converts into compute. It also shows that flexibility, low water use and by-right zoning do not secure local consent, so siting may bind before power does. Nearly all performance figures come from an interested CEO and are modeled, with no commercial site to verify them.

## Episode Map

- [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0003|¶3]] **From a converted hardware store to the energy asset framing:** Abramson traces data centers from a sub-megawatt converted Hechinger's to racks of a megawatt or more, and argues the design scaled without being rethought. At 500 MW to 1 GW a campus should be treated as an energy asset.
- [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0008|¶8]] **What a Verrus campus looks like:** The proposed Detroit-area campus swaps diesel generators for [[Lithium Iron Phosphate Battery|LFP battery]] arrays and evaporative towers for air-cooled chillers, and uses a site-wide power plane instead of a radial design.
- [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0014|¶14]] **Medium voltage power plane:** Conventional designs step down to rack voltage early, which costs efficiency and copper and splits capacity into small buckets. Holding medium voltage longer lets power be shared across the building and fits about a third more racks.
- [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0022|¶22]] **UPS batteries versus the big LFP battery:** Lead-acid UPS rooms with about five minutes of runtime force early low-voltage conversion. Server-level batteries remove two conversion steps, and the [[Battery Energy Storage System|BESS]] covers sustained outages rather than sub-cycle transfer.
- [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0046|¶46]] **Priority-aware capping and provisioned utility capacity:** Tenants decide which compute gets capped, while Verrus supplies storage management and visibility. Data centers are framed as engines that convert utility capacity to compute capacity, with 77% versus 49% use of provisioned capacity.
- [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0054|¶54]] **Why integrate rather than buy pieces off the shelf:** Abramson argues that existing vendors validate the technology, that integrated systems allow trade-offs and pooling, that operation and telemetry matter, and that one party on the hook for the SLA is worth paying for.
- [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0060|¶60]] **Duration, heat domes and recharge:** Four hours is a worst-case figure tied to two-to-four-hour [[Regional Transmission Organization|RTO]] strips. Even in multi-day heat events the constraint covers only part of the day, and recharge uses non-firm spare interconnect. [[Nuclear Regulatory Commission|NRC]] data is cited to argue longer outages are not a design case.
- [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0074|¶74]] **Diesel backup and what customers ask for:** Michigan plans carry only code-required life-safety generators, while Salem plans include diesels because customers with different risk profiles want optionality.
- [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0084|¶84]] **How flexible compute really is:** Capping is optional for tenants. Batch work is plainly flexible, user-facing requests decompose into many sheddable sub-tasks, and traffic can be redirected to other sites, so most services have knobs.
- [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0095|¶95]] **Noise and sound studies:** Large slow fans, baffles, berms and walls are the mitigation. Sound studies are site specific; Salem has none yet, and updated Lyon Township modeling suggests library-level sound at the property line.
- [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0115|¶115]] **Water use and the 12 million gallon question:** Roberts raises a conflict between 15,000 gallons and under 12 million gallons in Verrus materials. Abramson explains water goes to bathrooms and landscaping on normal days, with adiabatic misting on the hottest days driving the annual total.
- [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0121|¶121]] **Industrial land and by-right zoning:** Verrus prefers land already designated industrial over rezoning farmland, which has always been controversial. The Michigan tract has been industrial since at least 1957, but opponents say a 100,000 square foot threshold requires public review.
- [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0125|¶125]] **Opposition despite community benefits:** A $10 million package, 210 jobs and about $300 million in property taxes have not stopped recall petitions. Roberts asks whether opposition is satisfiable at all; Abramson calls residents' questions legitimate.
- [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0131|¶131]] **Oregon, Salem and the moratorium:** After the governor canceled a public land sale, Verrus moved to private land in an industrial park. Abramson disputes that Salem has passed a moratorium and cites a one-third increase in the city's property tax base.
- [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0133|¶133]] **[[Ride-Through|Ride-through]], [[North American Electric Reliability Corporation|NERC]] and losing the moat:** Abramson backs mandatory ride-through, says Verrus has worked with NERC on standards, and accepts that wider adoption erodes this advantage.
- [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0138|¶138]] **What V2 looks like:** Future work spans storage, transformers, superconductors, DC distribution for megawatt racks, and better information pathways from utility to [[Data Center|data center]] to compute scheduler.

## Key Claims

- Abramson argues data centers grew 50 to 100 times over about 30 years while the core design stayed the same, simply replicating more one- or two-megawatt systems. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0006|Volts ¶6]]; opinion, medium confidence)
  > But the core design, the basics of how we’ve been doing it hasn’t changed that much.
- Abramson frames a 500 MW to 1 GW campus as an energy asset rather than industrial real estate, which widens the design choices available to the developer. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0007|Volts ¶7]]; opinion, medium confidence)
  > It’s really an energy asset that happens to consume real estate.
- Verrus's proposed Detroit-area campus uses large [[Lithium Iron Phosphate Battery|LFP battery]] arrays, the same kind utilities build for the grid, as its primary backup source in place of large diesel generators. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0009|Volts ¶9]]; fact, high confidence)
  > We’re using it as our primary backup source in Detroit.
- Verrus claims air-cooled chillers use 95 to 99% less water than a conventional [[Data Center|data center]] with evaporative cooling towers, a vendor comparison not independently verified in the episode. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0013|Volts ¶13]]; number, medium confidence)
  > we’re actually able to use, you know, 95, 99% less water than a conventional data center
- Conventional data centers step down from utility voltage to rack voltage early and then move large currents through busbars and heavy cable, whereas a medium-voltage plane defers the step-down until close to the rack, where 120, 208 or 240 V conversion is most efficient. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0019|Volts ¶19]]; mechanism, high confidence)
  > So you wanna convert it to 120, 208, 240, very, very close to the rack
- Rack-level capacity in a conventional data center is divided into 500 kW to 2 MW buckets, so planners deploy in those small units rather than in 50 to 100 MW chunks and capacity gets stranded. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0017|Volts ¶17]]; mechanism, high confidence)
  > You end up thinking in, like, 500 kilowatt, two megawatt chunks
- Verrus says its power plane fits about a third more racks into the same underlying capacity because power can be shared across the whole building and a fraction of servers is statistically idle at any moment. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0021|Volts ¶21]]; mechanism, medium confidence)
  > you can have more total servers because you know statistically a decent fraction of them at any one moment
- Traditional UPS systems are usually lead-acid batteries with about five minutes of runtime, sited next to server rooms because they must take load in under one cycle, or 1/60 of a second, which forces early conversion to low voltage. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0027|Volts ¶27]]; mechanism, high confidence)
  > which means sub-cycle, so sub 1/60 of a second
- A room-scale UPS chain converts incoming power to 12 V DC, back to AC at about 240 V, then down to 12 V at the server, losing power as heat at each step; a battery behind the server's 12 V supply removes two steps and saves energy on every kWh despite needing many more batteries. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0039|Volts ¶39]]; mechanism, high confidence)
  > you put it behind the 12 volt power supply in the server, you’ve taken out two whole steps there
- Priority-aware capping is run by the tenant, with Verrus supplying storage management and energy visibility; large servers must mix many uses in statistically multiplexed clusters just to reach reasonable utilization, so priority tiers already exist. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0049|Volts ¶49]]; mechanism, medium confidence)
  > all getting statistically multiplexed together into these huge clusters
- Abramson describes data centers as conversion engines from utility capacity to compute capacity, so getting more compute from a static [[Interconnection|interconnection]] is the first-order optimization because utilities can only build so fast. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0051|Volts ¶51]]; mechanism, medium confidence)
  > they are basically conversion engines from utility capacity to compute capacity
- Verrus advertises use of up to 77% of provisioned utility capacity against about 49% for a conventional design, figures that compare modeled designs because no commercial Verrus data center exists yet. (David Roberts, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0052|Volts ¶52]]; number, medium confidence)
  > you can get up to 77% of that provisioned utility capacity, whereas a conventional design gets about 49%
- Verrus has run a pre-production environment at its Bay Area headquarters and has worked for almost 18 months with the National Lab of the Rockies, [[Midcontinent Independent System Operator|MISO]] and [[Xcel Energy|Xcel]] on a full-scale test bed that models utility interactions and [[Ride-Through|ride-through]] of two [[PJM Interconnection|PJM]] interruptions. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0053|Volts ¶53]]; fact, medium confidence)
  > along with MISO and Xcel, on a full-scale test bed in their lab
- Verrus's four-hour battery rating is calculated at the mechanical design day, the hottest and most humid day in 50 years, with every server at 100% and the facility 100% full, so Abramson says real duration is a fair bit longer. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0063|Volts ¶63]]; mechanism, medium confidence)
  > the hottest day within the last 50 years, hottest, most humid in the last 50 years
- The four-hour battery size follows how utilities negotiate demand-side resources and how [[Regional Transmission Organization|RTOs]] design [[Demand Response|demand response]] and capacity programs, generally in two- and four-hour strips. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0063|Volts ¶63]]; mechanism, medium confidence)
  > So when a utility is negotiating with on-[[Demand Resource|demand resource]], they generally talk about two and four-hour strips.
- In California, surplus solar lasts from about 8 AM to 4 PM, and the peak constraint runs 4 to 8 PM until wind picks up, so Abramson argues grid emergencies, including heat domes elsewhere, bind only part of the day and a daily battery can recharge between them. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0064|Volts ¶64]]; mechanism, medium confidence)
  > So in general, even in the heat dome scenario you’re talking about, the utility actually only has a problem for part of the day.
- Delivering demand response as a firm capacity product needs enough spare non-firm interconnect capacity to recharge the batteries, and that recharge would happen only when the utility is not otherwise constrained. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0065|Volts ¶65]]; mechanism, medium confidence)
  > enough spare utility interconnect that is non-firm
- Abramson argues that using servers as a virtual battery wastes capital: if 12 hours of flexibility were needed, installing 12 hours of battery would cost far less than three times the servers. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0065|Volts ¶65]]; opinion, medium confidence)
  > we can install 12 hours of battery for a lot cheaper than 3X numbers of servers
- Abramson says published [[Nuclear Regulatory Commission]] outage data shows four hours exceeds what is needed for outages at transmission voltage, an interested reading of data not shown in the episode and usable only near reactors. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0067|Volts ¶67]]; opinion, low confidence)
  > Four hours is more than you need from an outage perspective
- Verrus's Michigan plans include only kilowatt-scale to 100-kilowatt-scale generators required by fire code for sprinkler pumps and lighting, while its Salem plans include diesel generators after customer discussions. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0079|Volts ¶79]]; fact, high confidence)
  > For the Salem project that we have submitted, there are diesel generators on the plan.
- Backup choices depend on the customer's risk profile: cloud, training, inference and market trading users differ, so [[Behind-the-Meter Generation|on-site generation]] in these projects is often about optionality rather than need. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0083|Volts ¶83]]; opinion, medium confidence)
  > oftentimes it’s about optionality, not necessarily what we need
- Compute flexibility is a spectrum: batch can wait hours, and user-facing actions split into thousands of sub-tasks that can be shed or moved to another site at a cost of perhaps 10 to 20 milliseconds, so the lower bound of load is above zero but below 100%. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0088|Volts ¶88]]; mechanism, medium confidence)
  > the lower bound is certainly not zero, but the lower bound is not 100%
- Quiet air-cooled operation relies on large slow fans, which cost more, plus sound baffles, berms and walls, and all transformers, batteries and chillers must be included in the sound calculation. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0100|Volts ¶100]]; mechanism, high confidence)
  > barriers that allow in enough air to make use of the cooling while interrupting the transmission of sound
- Adiabatic cooling in the Salem and Lyon Township designs mists air near the chillers on the worst days, reducing chiller work and cutting off the hottest part of the day at a cost of some water. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0104|Volts ¶104]]; mechanism, high confidence)
  > So it literally mists the air near the chillers
- Equipment spec sheets cannot show what a community will hear, because sound studies depend on the specific land, topography and source locations; Salem's study has not been done because equipment selection is incomplete. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0112|Volts ¶112]]; fact, high confidence)
  > There’s no such thing as like a generic sound study.
- Verrus says modeling for Lyon Township, redone to the township consultants' method, puts sound near library level at the property line and well below the ordinance limit; this is the developer's report of modeling, not a measurement. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0114|Volts ¶114]]; number, low confidence)
  > in the neighborhood of a library level sound at the property line
- On an average day the Verrus campus consumes water only for bathrooms and landscaping; adiabatic use on the hottest days, which he puts at fives to tens of days in a worst-case year, drives most of the annual total in the millions of gallons. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0116|Volts ¶116]]; mechanism, medium confidence)
  > we will run the adiabatics, and that’s the bulk of our water usage for the whole year
- Abramson compares 12 million gallons a year to about three Cheesecake Factory restaurants, an unsourced comparison from an interested party offered to give residents intuition. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0118|Volts ¶118]]; number, low confidence)
  > It’s like three Cheesecake Factories.
- Rezoning agricultural land, one of the few ways to assemble 1,000 contiguous acres, has long been controversial, so Abramson prefers land that a community's master plan already allows by right for industrial use. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0124|Volts ¶124]]; opinion, medium confidence)
  > one of the few ways you can find 1,000 contiguous acres is you go buy somebody’s farm
- The Lyon Township approval came from its Planning Commission rather than the elected Board of Trustees, which is central to residents' objection, and recall petitions were filed against Board members, according to a correction Roberts added to the transcript. (David Roberts, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0125|Volts ¶125]]; fact, high confidence)
  > The Lyon Township Planning Commission granted the approval
- Verrus offers Lyon Township a $10 million community benefits package of $5 million for infrastructure and resiliency, $2 million for public safety and $3 million for education and workforce, plus 210 permanent jobs, and fierce opposition continues. (David Roberts, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0125|Volts ¶125]]; number, high confidence)
  > $5 million for infrastructure and resiliency, $2 million for public safety, $3 million for education and workforce, 210 permanent jobs
- Abramson says Salem had passed only a motion to consider a moratorium rather than a moratorium, and that the site has been an official industrial park and enterprise zone for at least 20 years. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0132|Volts ¶132]]; fact, medium confidence)
  > What they passed was a motion to examine a moratorium
- Data centers tripping to backup on grid fluctuations have removed hundreds of megawatts or even a gigawatt of demand in an instant, often at several sites at once, which is what the ride-through push responds to. (David Roberts, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0133|Volts ¶133]]; mechanism, high confidence)
  > the grid would lose, you know, hundreds of megawatts, a gigawatt of demand
- Roberts says Texas made data center ride-through mandatory as of October 1 and that [[Federal Energy Regulatory Commission|FERC]] has [[North American Electric Reliability Corporation|NERC]] drafting standards that could extend it nationally; he states the Texas date as his own belief. (David Roberts, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0134|Volts ¶134]]; fact, medium confidence)
  > Texas, I think, just made ride-through mandatory as of October 1st
- Abramson supports mandatory ride-through and says Verrus has been commenting to NERC, arguing that large data centers must be planned as extensions of the grid because a swing of that size is destructive. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0137|Volts ¶137]]; opinion, medium confidence)
  > large scale data centers have to be planned as though they are extensions of the grid
- Abramson identifies weak communication from utility to data center to compute scheduler as a major industry gap, and calls it an active area of Verrus investment. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0149|Volts ¶149]]; opinion, medium confidence)
  > we don’t have good communication pathways between utility to the data center to the compute user

## Numbers

| Metric | Value | Unit | As of | Region | Speaker | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Size of Abramson's first [[Data Center\|data center]] | <1 | MW |  | United States | Nelson Abramson | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0006\|Volts ¶6]] |
| Next-generation [[NVIDIA]] rack power | 1+ | MW per rack | 2026 |  | Nelson Abramson | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0006\|Volts ¶6]] |
| Growth in data center size over about 30 years | 50 to 100 | times | 2026 |  | Nelson Abramson | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0006\|Volts ¶6]] |
| Campus size at which Abramson's energy-asset framing applies | 500 to 1,000 | MW | 2026 |  | Nelson Abramson | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0007\|Volts ¶7]] |
| Water reduction of air-cooled design versus conventional data center | 95 to 99 | percent | 2026 |  | Nelson Abramson | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0013\|Volts ¶13]] |
| Capacity bucket size at rack level in conventional design | 0.5 to 2 | MW | 2026 |  | Nelson Abramson | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0017\|Volts ¶17]] |
| Additional racks from power plane in the same capacity | about one third | more racks | 2026 |  | Nelson Abramson | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0017\|Volts ¶17]] |
| Traditional UPS battery runtime | about 5 | minutes | 2026 |  | Nelson Abramson | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0023\|Volts ¶23]] |
| UPS load pickup time | <1/60 | seconds | 2026 | United States | Nelson Abramson | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0027\|Volts ¶27]] |
| Provisioned utility capacity used, Verrus modeled design | up to 77 | percent | 2026-09 |  | David Roberts | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0052\|Volts ¶52]] |
| Provisioned utility capacity used, modeled conventional design | about 49 | percent | 2026-09 |  | David Roberts | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0052\|Volts ¶52]] |
| Duration of test bed work with National Lab of the Rockies, [[Midcontinent Independent System Operator\|MISO]] and [[Xcel Energy\|Xcel]] | almost 18 | months | 2026-09 | United States | Nelson Abramson | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0053\|Volts ¶53]] |
| Baseline Verrus [[Storage Duration\|battery duration]] at design-day full load | 4 | hours | 2026-09 |  | Nelson Abramson | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0063\|Volts ¶63]] |
| Typical utility demand-side and capacity product strip | 2 to 4 | hours | 2026 | United States | Nelson Abramson | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0063\|Volts ¶63]] |
| California peak constraint window | 4 PM to 8 PM |  | 2026 | California | Nelson Abramson | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0064\|Volts ¶64]] |
| Michigan life-safety generator scale | kilowatt to 100 kilowatt scale | kW | 2026-09 | Michigan | Nelson Abramson | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0077\|Volts ¶77]] |
| Latency cost of redirecting traffic to another data center | 10 to 20 | milliseconds |  |  | Nelson Abramson | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0088\|Volts ¶88]] |
| Lyon Township water use in December 2025 presentation, as Roberts read it and Abramson did not recognize | 15,000 | gallons per year | 2025-12 | Michigan | David Roberts | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0115\|Volts ¶115]] |
| Lyon Township annual water use in July 2026 materials | under 12 million | gallons per year | 2026-07 | Michigan | David Roberts | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0115\|Volts ¶115]] |
| Days adiabatic cooling runs in a worst-case year | fives to tens | days per year | 2026-09 | Michigan | Nelson Abramson | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0116\|Volts ¶116]] |
| Lyon Township public review threshold cited by opponents | 100,000 | square feet | 2026-09 | Michigan | David Roberts | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0121\|Volts ¶121]] |
| Lyon Township community benefits package | 10 | million USD | 2026-09 | Michigan | David Roberts | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0125\|Volts ¶125]] |
| Permanent jobs at Lyon Township site | 210 | jobs | 2026-09 | Michigan | David Roberts | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0125\|Volts ¶125]] |
| Projected property taxes over 17 years, Lyon Township project | about 300 | million USD | 2026-09 | Michigan | Nelson Abramson | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0126\|Volts ¶126]] |
| Lyon Township population | about 28,000 | people | 2026-09 | Michigan | Nelson Abramson | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0128\|Volts ¶128]] |
| Projected increase in Salem property tax base when built | about one third |  | 2026-09 | Oregon | Nelson Abramson | [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0132\|Volts ¶132]] |

## Mental Models

- **Conversion engine from utility capacity to compute capacity:** Treat a [[Data Center|data center]] as a converter whose scarce input is grid capacity and whose output is compute. The ratio of usable compute to provisioned utility capacity becomes the key metric, so bucket removal, statistical pooling and batteries are all ways of raising it. The same logic explains why grid flexibility and fast access can align. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0051|Volts ¶51]])
- **Statistical multiplexing of server load:** Across tens of thousands of servers, peaks do not coincide, so a shared power domain can carry more servers than the sum of their peak ratings. The size of the sharing domain sets the gain, so small rack-level buckets forfeit it. This is the same logic as oversubscribing a network. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0021|Volts ¶21]])
- **Sizing to the market product, not the outage:** Size storage to the two- and four-hour strips that [[Demand Response|demand response]] and capacity programs actually buy, tested at a worst-case design day, then check multi-day events by asking how long the constraint binds each day and whether non-firm recharge fits between events. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0063|Volts ¶63]])
- **Batteries are cheaper than idled servers:** Compare cost per hour of flexibility. Compute capping is unlimited in time but idles expensive capital, while a battery has finite energy at much lower capital per hour. So curtailment of compute is the backstop and storage is the first resort. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0065|Volts ¶65]])
- **Spectrum of compute firmness:** Sort workloads from batch through mixed services to live user requests, and ask for each which sub-tasks can be delayed, degraded or moved. A user action is not one job but thousands, so firmness is a property of parts rather than of the whole service. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0087|Volts ¶87]])
- **Follow the community's master plan:** In site selection, the basic choice is by-right industrial land versus rezoning agricultural land. By-right land leans on the community's earlier decision, but this episode shows such land does not guarantee consent when opposition focuses on process and on data centers as such. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0124|Volts ¶124]])

## Predictions

- [ ] The Verrus Lyon Township campus will hold sound near library level at the property line, well below what the ordinance allows. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0114|Volts ¶114]])
  > in the neighborhood of a library level sound at the property line
- [ ] Salem could pass an actual [[Data Center Moratorium|data center moratorium]] within about 30 days of the motion to consider it. **Deadline:** 2026-12. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0132|Volts ¶132]])
  > something like another 30 days, they might be able to actually pass a moratorium
- [ ] When built, the Verrus Salem project will raise the city's property tax base by roughly one third. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0132|Volts ¶132]])
  > it’ll be roughly one-third increase in the property tax base for the city of Salem
- [ ] The industry will converge on the Verrus design approach, removing its competitive moat. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0137|Volts ¶137]])
  > I’m looking forward to everybody building data centers the way Verrus is. I think that’s where the world goes.
- [ ] Large batteries will soon be able to handle both long-duration backup and sub-cycle UPS duty as batteries, inverters and control systems improve. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0041|Volts ¶41]])
  > I think we’re close to a world where it could do both.

## Disagreements

- **Compute capping versus batteries as the main flexibility tool:** Batteries should be the first resort, because using servers as a virtual battery wastes [[Data Center|data center]] capital. Against: The view Roberts relays from [[Emerald AI]] that compute can be dialed back more or less indefinitely, unlike a battery. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0065|Volts ¶65]])
- **How firm compute is:** Most compute sits on a spectrum with many knobs, not a binary split, and even live queries have sheddable parts. Against: Roberts's stated understanding that most compute is firm and only [[AI Training Workload|AI training]] is flexible. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0087|Volts ¶87]])
- **Whether four hours of storage is enough:** Four hours exceeds outage needs and meets [[Demand Response|demand response]] products, and heat dome constraints bind only part of each day. Against: Roberts's concern that a week-long heat dome would drain the battery day after day. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0067|Volts ¶67]])
- **Whether the Verrus concept is theoretical:** The design rests on well-understood technology, a working pre-production environment and a national lab test bed. Against: Roberts's point that the performance figures are modeled and no commercial site exists yet. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0053|Volts ¶53]])
- **Verrus's conduct in Oregon:** Salem has no moratorium, and the site is a long-designated industrial park and enterprise zone, so Verrus is not sneaking in. Against: Roberts's reading that Verrus is trying to slip a data center into a place that does not want one. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0132|Volts ¶132]])
- **Whether data center opposition is rational:** Residents' questions on noise, pollution and resource use are legitimate and arise for any development. Against: Roberts's suggestion that opposition has detached from concrete concerns and become a panic that no concession can satisfy. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0130|Volts ¶130]])
- **By-right siting and public review in Lyon Township:** Building on land designated industrial since at least 1957 respects the community's own plan. Against: Opponents, relayed by Roberts, who say facilities over 100,000 square feet need public review and that the elected board never voted. (Nelson Abramson, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0124|Volts ¶124]])

## Concepts

- [[Data Center]]
- [[Flexible Data Center]]
- [[Hyperscale Data Center]]
- [[Large Load]]
- [[Large Load Interconnection]]
- [[Load Flexibility]]
- [[Data Center Utilization]]
- [[Computational Load]]
- [[IT Load]]
- [[Battery Energy Storage System]]
- [[Lithium Iron Phosphate Battery]]
- [[Long-Duration Energy Storage]]
- [[Uninterruptible Power Supply Transfer]]
- [[Demand Response]]
- [[Virtual Power Plant]]
- [[Duck Curve]]
- [[Non-Firm Load Service]]
- [[Load Ride-Through]]
- [[Large Load Loss Event]]
- [[Mandatory Reliability Standard]]
- [[Data Center Moratorium]]

## Entities

- Verrus (company)
- Nelson Abramson (person)
- David Roberts (person)
- [[Emerald AI]] (company)
- [[ON.Energy]] (company)
- [[Google]] (company)
- [[NVIDIA]] (company)
- [[Xcel Energy]] (company)
- National Lab of the Rockies (organization)
- [[Midcontinent Independent System Operator]] (market)
- [[PJM Interconnection]] (market)
- [[North American Electric Reliability Corporation]] (organization)
- [[Federal Energy Regulatory Commission]] (agency)
- [[Nuclear Regulatory Commission]] (agency)
- Lyon Township (organization)
- Salem (organization)
- Nicholas Institute (organization)

## Referenced Sources

- [[Nicholas Institute for Energy, Environment & Sustainability|Duke Nicholas Institute]] paper on [[Flexible Data Center|data center flexibility]], apparently Rethinking [[Load Growth]], Nicholas Institute, [[Duke Energy|Duke]] University (report, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0060|Volts ¶60]])
- 2020 [[Google]] paper on medium voltage [[Data Center|data center]] power distribution, title not given (paper, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0054|Volts ¶54]])
- Volts episode with [[Emerald AI]], David Roberts (podcast, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0046|Volts ¶46]])
- Volts episode on the new [[North American Electric Reliability Corporation|NERC]] data center regulations, David Roberts (podcast, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0133|Volts ¶133]])
- [[Nuclear Regulatory Commission]] published data used for local grid outage history, Nuclear Regulatory Commission (dataset, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0067|Volts ¶67]])
- Verrus December 2025 presentation to Lyon Township and July 2026 water use materials, Verrus (other, [[Volts 2026-09-16 How to build a more flexible, quieter, less obnoxious data center (Transcript)#^p0115|Volts ¶115]])

## Open Questions

- Are 77% versus 49% of provisioned capacity and about a third more racks consistent? The first ratio implies about 57% more usable capacity, and the episode does not reconcile them or define the denominators.
- When the battery serves oversubscription, backup, [[Demand Response|demand response]] and grid services from one energy pool, what state-of-charge reserve is protected for each use? Abramson did not give a dispatch rule when pressed.
- How much non-firm interconnect [[System Headroom|headroom]] does recharging a four-hour battery need during multi-day heat events, and will utilities accept it as firm capacity?
- Which water figure was stated to Lyon Township in December 2025, given the gap between 15,000 and 12 million gallons, and what will metered use show?
- Will measured sound at the property line match the modeled library level, and will third-party monitoring be agreed?
- Do Salem customers' demands for diesel mean tenants will not accept battery-only backup at scale?
- Can any combination of benefits, zoning and engineering overcome [[Data Center Community Opposition|local opposition to data centers]], or is the process itself the objection?
- How much does Verrus's advantage erode if [[Ride-Through|ride-through]] becomes mandatory nationally through [[North American Electric Reliability Corporation|NERC]] standards?
