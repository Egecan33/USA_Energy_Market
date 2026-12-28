---
type: episode
title: Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage
show: Catalyst with Shayle Kann
date: '2026-10-08'
duration_min: 44
episode_url: https://traffic.megaphone.fm/PSMI5477944427.mp3
transcript: '[[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)]]'
guests:
- Tim Shedd
pillars:
- demand-load-growth
- project-finance-development
tags:
- pillar/demand-load-growth
- pillar/project-finance-development
signal: 4
sources:
- '[[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)]]'
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

> [[Data Center|Data center]] water use is mostly a design choice: liquid cooling collects heat hot enough to reject it without evaporation, so old per-site water figures say little about new builds.

[[Catalyst with Shayle Kann]] · 2026-10-08 · Guests: [[Tim Shedd]] (Founder, Ebullient Insights) · [Listen](https://traffic.megaphone.fm/PSMI5477944427.mp3) · [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)|Transcript]]

## Summary

Shayle Kann opens by arguing that the two sides of the [[Data Center|data center]] water fight talk past each other. He sets a 300 MW evaporatively cooled site at about 150 million gallons a year against a same-size [[Combined-Cycle Gas Turbine|combined-cycle plant]] at roughly three times that, or 550 acres of irrigated soybeans. Tim Shedd then explains why water reached the rack at all. GPUs are packed tightly so they can network, and chips now run as hard as cooling permits. Air served at the old nine-kilowatt rack, in-row coolers and rear-door heat exchangers stretched to about 80 kW, and today's racks are rated at 220 kW with 400 to 500 kW mapped out. That forces direct liquid cooling, and single-phase direct-to-chip with 25% propylene glycol dominates because its supply chain can scale, while two-phase and immersion each have limits. Shedd's central move is to separate this in-server loop from site water use. The technology cooling system collects heat and hands it across a plate heat exchanger to the facility water system, which rejects it through whatever suits the climate. Consumption is set at that rejection step. Hyperscalers once evaporated water because it was the most energy-efficient way to cool air-cooled halls. Liquid cooling instead delivers 45 C supply and 55 C return water, which can move heat downhill to outside air nearly everywhere, so towers or adiabatic coolers run only as trim on the hottest hours. Shedd adds that fill, flush and construction water are real but mostly one-time, and sometimes trucked from elsewhere. He grants that communities with falling water tables may be seeing something real, while doubting that cooling is the sole cause. [[Microsoft]]'s open messaging in Wisconsin still drew a backlash, which leads him to call transparency table stakes and the dispute more human than technical.

## Why It Matters

Water has become one of the main arguments in siting fights over data centers, and those fights now shape where load can connect. The episode gives a way to test a site's water claim: ask for the rejection design, the climate and the hours of evaporative trim instead of quoting legacy gallons. It also marks the trade-off that matters to the grid, since dropping evaporation can raise electricity use wherever the site still has to run chillers. The guest is an industry thermal engineer and former two-phase cooling founder, so his closed-loop claims are evidence of the engineering case, not an audit of actual site water use.

## Episode Map

- [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000002|0:02]] **Why the water debate talks past itself:** Kann frames the fight as a problem of context and design, comparing a 300 MW evaporative site with a [[Combined-Cycle Gas Turbine|combined-cycle plant]] and with irrigated soybeans.
- [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000212|2:12]] **What needs cooling and why density keeps rising:** Shedd says every component needs cooling, that the push to water is only about three years old, and that density is driven by GPU networking needs and by chips limited only by heat removal.
- [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000634|6:34]] **From air to rear-door heat exchangers:** Historic nine-kilowatt racks used room air handlers; in-row coolers and rear-door heat exchangers moved cooling closer to the heat and reached about 80 kW before airflow became the limit.
- [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000954|9:54]] **Today's rack density:** Vera Rubin NVL72 racks are rated at 220 kW, denser systems already ship, and Shedd says 400 to 500 kW racks have been mapped out.
- [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001156|11:56]] **How direct liquid cooling works inside a server:** Water is plumbed through manifolds, quick connects and hoses to copper cold plates with skived fins, which can cool an 1,800 W processor with 45 C water.
- [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001604|16:04]] **Single-phase, two-phase and immersion:** Shedd sorts liquid cooling by architecture and explains why single-phase direct-to-chip leads: it works now and has a supply chain, while two-phase is not yet at scale and immersion has fluid and pressure limits.
- [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002156|21:56]] **Chip cooling is separate from site water use:** Heat moves from the technology cooling system across a plate heat exchanger to the facility water system and then to a climate-specific rejection device; the goal is to move heat downhill the whole way.
- [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002619|26:19]] **What actually sets water consumption:** Hyperscalers chose evaporation for [[Energy Efficiency|energy efficiency]] in air-cooled halls. New sites are mostly closed loop or use evaporation only as trim, and hotter water widens the options.
- [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t003040|30:40]] **Why direct liquid cooling drove the decline:** Shedd credits most of the fall to liquid cooling, since air cooling needs cold water and therefore chillers, often backed by cooling towers, while 55 C return water can be rejected almost anywhere.
- [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t003301|33:01]] **Fill, flush and construction water:** Pipe filling and flushing uses water, increasingly reused and sometimes trucked in, so where water is drawn from may not match where the site is. Falling water tables may have many causes.
- [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t003615|36:15]] **Community trust and messaging:** [[Microsoft]]'s Wisconsin outreach still met a backlash. Shedd calls transparency table stakes, criticizes NDAs and suggests the fight reflects broader unease about AI.

## Key Claims

- Shayle Kann puts a 300 MW [[Data Center|data center]] with evaporative cooling at about 150 million gallons of water per year, which implies roughly 0.5 million gallons per MW-year. (Shayle Kann, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000002|Catalyst with Shayle Kann 0:02]]; number, medium confidence)
  > a 300 megawatt data center with evaporative cooling uses like 150 million gallons of water per year
- A combined-cycle gas plant of 300 MW would use roughly three times the water of a 300 MW evaporatively cooled data center, according to Shayle Kann, who gives no source. (Shayle Kann, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000002|Catalyst with Shayle Kann 0:02]]; number, medium confidence)
  > a [[Combined-Cycle Gas Turbine|combined cycle]] power plant of the same capacity would use roughly three times as much water
- The 150 million gallons a year used by a 300 MW evaporative data center is about the irrigation water for 550 acres of soybeans, about 270,000 gallons per acre, according to Shayle Kann. (Shayle Kann, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000002|Catalyst with Shayle Kann 0:02]]; number, medium confidence)
  > 150 million gallons per year is about what you would use on 550 acres of irrigated soybeans
- Shayle Kann concludes that how much water a data center consumes is mostly a design choice, now being made at gigawatt scale, so historic consumption figures say little about the direction of travel. (Shayle Kann, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000102|Catalyst with Shayle Kann 1:02]]; opinion, medium confidence)
  > is actually mostly a design choice
- The industry push to cool everything in a data center with water was only about three years old as of late 2026, which Tim Shedd says means many answers on its effects are still unknown. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000212|Catalyst with Shayle Kann 2:12]]; fact, high confidence)
  > this push to cool everything with water is really only about three years old
- Rack density is rising because GPUs must all communicate: networking gear is costly, and keeping GPUs close allows high-speed links such as NVLink within a server or rack, so density is a networking outcome rather than a goal in itself. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000425|Catalyst with Shayle Kann 4:25]]; mechanism, high confidence)
  > we need to uh get all of the GPUs to talk to every other GPU in the data center
- Some chips are now run as hard as they can be, limited by heat removal rather than by electrical speed or, in many cases, power delivery, which makes cooling a [[Transmission Congestion|binding constraint]] on compute. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000528|Catalyst with Shayle Kann 5:28]]; mechanism, high confidence)
  > running them as fast and as hard as they can
- Historically, average rack density was about 9 kW, and the cheapest, fastest way to deploy it was an air-cooled hall with computer room air handlers around the sides and plumbing kept far from the compute. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000634|Catalyst with Shayle Kann 6:34]]; fact, high confidence)
  > the average rack density was like nine kilowatts
- Rear-door heat exchangers and in-row coolers save fan energy by moving the heat exchanger next to the heat source, but Tim Shedd says they run out at about 80 kW per rack, the level he shipped at Dell, because enough air can no longer be pulled through. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000851|Catalyst with Shayle Kann 8:51]]; mechanism, high confidence)
  > we shipped racks regularly at up to 80 kilowatts a rack with rear door heat exchangers
- [[NVIDIA]] Vera Rubin NVL72 racks are rated at 220 kW per rack including power supplies, and Tim Shedd says this is not the densest equipment shipping today. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000954|Catalyst with Shayle Kann 9:54]]; number, high confidence)
  > Those are rated at 220 kilowatts a rack
- Tim Shedd says rack designs of 400 to 500 kW have been mapped out as feasible for cooling and power delivery using ORV3 racks, so 220 kW is not the limit. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001054|Catalyst with Shayle Kann 10:54]]; number, medium confidence)
  > we've mapped out up to 400 plus kilowatts, um, 500 kilowatts in that rack
- In a fully liquid-cooled server such as the NVL72, water must reach every device above about half a watt, while hybrid eight-way designs still air-cool items such as storage and network cards. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001301|Catalyst with Shayle Kann 13:01]]; mechanism, high confidence)
  > somehow touching every device greater than about a half a watt
- A typical data center cold plate is 1 to 2 mm thick copper with skived fins about 100 microns thick, 100 microns apart and about 3 mm tall, with water forced through every channel to pull heat from the chip. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001502|Catalyst with Shayle Kann 15:02]]; mechanism, high confidence)
  > the typical spacing is about a hundred microns thick for the copper and about a hundred micron spacing between
- Current cold plates can cool a 1,400 W to 1,800 W processor using 45 C water, which Tim Shedd says could not be done three years earlier. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001502|Catalyst with Shayle Kann 15:02]]; number, high confidence)
  > cool a you know 1400 watt, 1800 watt processor using 45 degrees C water
- The dominant data center liquid cooling method is single-phase direct-to-chip using water with 25% propylene glycol, in which about 1% to 2% of the fluid is a proprietary inhibitor package that prevents corrosion. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001604|Catalyst with Shayle Kann 16:04]]; fact, high confidence)
  > using water with 25% propylene glycol mixed in
- Two-phase direct-to-chip cooling boils a pumped refrigerant off the fins but performs about the same as single-phase; its benefit is smaller hoses and less server volume, according to Tim Shedd, who once ran a company in this field. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001826|Catalyst with Shayle Kann 18:26]]; mechanism, medium confidence)
  > the performance is very similar to single phase
- Single-phase immersion fluids, often derived from mineral oil, transfer heat poorly and suit low-density heat over large areas, so the immersion community proposes adding cold plates on high-power chips. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001927|Catalyst with Shayle Kann 19:27]]; mechanism, high confidence)
  > oil is actually itself a pretty poor um heat transfer fluid
- Two-phase immersion is limited by vapor pressure in a large tank, since even a third of an atmosphere puts heavy force on the lid, and Tim Shedd says it stays stuck around 1,000 W processors for thermodynamic reasons. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002051|Catalyst with Shayle Kann 20:51]]; mechanism, medium confidence)
  > like a thousand watt processors
- Cold plate output has grown from perhaps 100,000 a year industrywide in 2022 to hundreds of thousands a month in 2026, which Tim Shedd says is why the industry favors single-phase direct-to-chip, the only option with a ready supply chain. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002051|Catalyst with Shayle Kann 20:51]]; number, medium confidence)
  > we might have been talking about 100,000 cold plates a year
- Data center heat travels through three stages: the technology cooling system collects it from servers, the facility water system moves it outdoors, and a heat rejection system such as chillers, cooling towers or dry coolers releases it. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002156|Catalyst with Shayle Kann 21:56]]; mechanism, high confidence)
  > what we call the TCS, the technology cooling system
- A chip-level cooling choice does not itself set site water use, because a plate heat exchanger separates the technology cooling system from the facility water system whether the server uses single-phase, two-phase or immersion cooling. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002313|Catalyst with Shayle Kann 23:13]]; mechanism, high confidence)
  > the FWS doesn't care what was on the other side
- If outside air is hotter than the facility water system, heat must be pushed uphill with a chiller, so designers weigh climate, heat load and uphill hours per year. Tim Shedd equates 100 F with 43 C here; 100 F is actually about 38 C. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002416|Catalyst with Shayle Kann 24:16]]; mechanism, high confidence)
  > that means we have to push heat uphill, and then I need a chiller
- Where uphill hours are few, a site can use an adiabatic cooler, a dry cooler with water-sprayed pads, and spend a little water on hot afternoons; where they cover half the year, it needs refrigerated chillers that use much energy. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002416|Catalyst with Shayle Kann 24:16]]; mechanism, high confidence)
  > it's basically a dry cooler with some pads, and I spray the pads with water
- Hyperscalers adopted evaporation in air-cooled data centers because energy was their largest cost and evaporating water was the most energy-efficient way to cool, spraying a fill material and blowing air through it. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002619|Catalyst with Shayle Kann 26:19]]; mechanism, high confidence)
  > the most energy efficient way for us to cool this data center is evaporating water
- Tim Shedd sizes evaporative cooling as roughly a kilogram of water for every two megawatts; the transcript gives no time unit, and the figure is plausible only as a rate such as kilograms per second. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002726|Catalyst with Shayle Kann 27:26]]; number, low confidence)
  > I'm gonna use a kilogram of water for every two megawatts or something like that
- Tim Shedd says [[Google]], [[Meta Platforms|Meta]] and [[Microsoft]] have been very transparent about water use, but that the evaporative sites behind those disclosures are not what is being built today. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002726|Catalyst with Shayle Kann 27:26]]; opinion, medium confidence)
  > the data centers we're building today aren't like that
- Tim Shedd says most data centers are built fully closed loop with no cooling towers, and that others evaporate for only a few to tens of hours a year or use towers just for trim, though he admits he has no precise number. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002830|Catalyst with Shayle Kann 28:30]]; fact, medium confidence)
  > Most data centers are built completely closed loop with no cooling towers
- Direct liquid cooling lowers site water use indirectly: collecting heat with cold plates sends hotter water to the facility loop, which widens heat rejection options and lets a site use less water, if any. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002830|Catalyst with Shayle Kann 28:30]]; mechanism, high confidence)
  > which gives me more options on the heat rejection
- Tim Shedd attributes a large share of the fall in data center water use to direct liquid cooling rather than to reoptimizing for water, though he offers no percentage. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t003040|Catalyst with Shayle Kann 30:40]]; opinion, medium confidence)
  > I would say that a large percentage is using direct liquid cooling
- Air cooling without site water still needs cold water to make cold air, which means chillers, and the most efficient chiller setup is often backed by a cooling tower, so air cooling tends to trade electricity against water. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t003040|Catalyst with Shayle Kann 30:40]]; mechanism, high confidence)
  > I've got to have cold water going through the heat exchangers to generate the cold air
- With 45 C supply water at the chip and 55 C return, heat can be rejected almost everywhere without much water or energy, except on the worst summer days in places such as central India, according to Tim Shedd. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t003146|Catalyst with Shayle Kann 31:46]]; mechanism, high confidence)
  > my return is 55 degrees C
- Large data centers use water to fill and flush big piping systems at startup; Tim Shedd says much of it was once dumped but most firms now reuse and refilter it on site. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t003301|Catalyst with Shayle Kann 33:01]]; fact, medium confidence)
  > there's a certain amount of water required to fill all those pipes
- Fill water does not always come from the local supply and may be trucked in from another region, so where a data center's water is drawn from may not track where the site is. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t003405|Catalyst with Shayle Kann 34:05]]; fact, medium confidence)
  > that water may be trucked in from you know, Lexington, Kentucky
- Kann says perceived water consumption is one of the two or three biggest issues in the [[Data Center Community Opposition|data center backlash]], and that its nuance makes it hard to counter with simple messaging. (Shayle Kann, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t003505|Catalyst with Shayle Kann 35:05]]; opinion, medium confidence)
  > one of the two or three big issues
- Microsoft's clear messaging on cooling and intended water use for its Wisconsin data center did not stop a backlash in which water was still raised, showing disclosure is necessary but not sufficient. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t003721|Catalyst with Shayle Kann 37:21]]; opinion, medium confidence)
  > I still see a backlash to that data center
- Tim Shedd argues the industry should admit that building a 500 MW campus consumes water for dust control, roads and concrete, a temporary use separate from cooling. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t003829|Catalyst with Shayle Kann 38:29]]; opinion, medium confidence)
  > building a great big building that's going to consume 500 megawatts of power just uses water
- Tim Shedd argues that NDAs around data center projects breed distrust, though he concedes they sometimes have reasons, and that transparency is the first step in winning local acceptance. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t003933|Catalyst with Shayle Kann 39:33]]; opinion, medium confidence)
  > that just breeds distrust
- Tim Shedd, who says this is outside his expertise, suspects water opposition is partly general discomfort with AI directed at big nondescript buildings, making it more a human issue than a technical one. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t004035|Catalyst with Shayle Kann 40:35]]; opinion, low confidence)
  > more of a human uh issue than a technical issue

## Numbers

| Metric | Value | Unit | As of | Region | Speaker | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Annual water use of a 300 MW [[Data Center\|data center]] with evaporative cooling | 150 million | gallons per year | 2026-10 | US | Shayle Kann | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000002\|Catalyst with Shayle Kann 0:02]] |
| Water use of a same-capacity [[Combined-Cycle Gas Turbine\|combined-cycle plant]] relative to an evaporative data center | about 3 | times | 2026-10 | US | Shayle Kann | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000002\|Catalyst with Shayle Kann 0:02]] |
| Irrigated soybean area using 150 million gallons per year | 550 | acres | 2026-10 | US | Shayle Kann | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000002\|Catalyst with Shayle Kann 0:02]] |
| Age of the push to cool everything with water | about 3 | years | 2026-10 | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000212\|Catalyst with Shayle Kann 2:12]] |
| Historic average rack density | about 9 | kW per rack |  | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000634\|Catalyst with Shayle Kann 6:34]] |
| High performance computing rack density before direct liquid cooling | 30 to 40 | kW per rack |  | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000743\|Catalyst with Shayle Kann 7:43]] |
| Practical limit of rear-door heat exchanger racks | about 80 | kW per rack | 2026-10 | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000851\|Catalyst with Shayle Kann 8:51]] |
| Vera Rubin NVL72 rated rack power | 220 | kW per rack | 2026-10 | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000954\|Catalyst with Shayle Kann 9:54]] |
| Rack power of the Doudna supercomputer at [[Lawrence Berkeley National Laboratory]], from memory | about 280 | kW per rack | 2026-10 | US | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001054\|Catalyst with Shayle Kann 10:54]] |
| Rack density mapped out as feasible | 400 to 500 | kW per rack | 2026-10 | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001054\|Catalyst with Shayle Kann 10:54]] |
| Threshold device power requiring liquid contact in a fully liquid-cooled server | about 0.5 | W | 2026-10 | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001301\|Catalyst with Shayle Kann 13:01]] |
| Cold plate copper thickness | 1 to 2 | mm | 2026-10 | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001402\|Catalyst with Shayle Kann 14:02]] |
| Cold plate fin thickness and fin spacing | about 100 | microns | 2026-10 | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001502\|Catalyst with Shayle Kann 15:02]] |
| Cold plate fin height | about 3 | mm | 2026-10 | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001502\|Catalyst with Shayle Kann 15:02]] |
| Processor power coolable with 45 C water | 1,400 to 1,800 | W | 2026-10 | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001502\|Catalyst with Shayle Kann 15:02]] |
| Propylene glycol share of standard single-phase coolant | 25 | percent | 2026-10 | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001604\|Catalyst with Shayle Kann 16:04]] |
| Inhibitor package share of coolant | about 1 to 2 | percent | 2026-10 | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001604\|Catalyst with Shayle Kann 16:04]] |
| Tank pressure rise that creates a lid-force problem in two-phase immersion | about one third | atmosphere | 2026-10 | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001927\|Catalyst with Shayle Kann 19:27]] |
| Processor power limit of two-phase immersion | about 1,000 | W | 2026-10 | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002051\|Catalyst with Shayle Kann 20:51]] |
| Cold plate production, industrywide | hundreds of thousands | cold plates per month | 2026-10 | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002051\|Catalyst with Shayle Kann 20:51]] |
| Cold plate production, industrywide | about 100,000 | cold plates per year | 2022 | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002051\|Catalyst with Shayle Kann 20:51]] |
| Evaporative cooling water rate as stated, with no time unit | 1 per 2 MW | kg of water | 2026-10 | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002726\|Catalyst with Shayle Kann 27:26]] |
| Annual evaporation hours at trim-cooled sites | a few to tens | hours per year | 2026-10 | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002830\|Catalyst with Shayle Kann 28:30]] |
| Direct liquid cooling supply temperature at the chip | 45 | C | 2026-10 | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t003146\|Catalyst with Shayle Kann 31:46]] |
| Direct liquid cooling return temperature | 55 | C | 2026-10 | Global | Tim Shedd | [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t003146\|Catalyst with Shayle Kann 31:46]] |

## Mental Models

- **Three-stage heat journey:** Split the path from chip to outdoors into collection in the technology cooling system, transport in the facility water system, and heat rejection. A plate heat exchanger separates collection from transport, so site water use is a rejection decision, not a chip decision. Ask which stage a water claim refers to. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002156|Catalyst with Shayle Kann 21:56]])
- **Move heat downhill:** The chip is the hottest point in the system. If every stage stays warmer than the next, thermodynamics carries the heat out with only pump energy. Any hour when outside air is hotter than the facility loop forces an uphill step that costs chiller energy or evaporated water. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002416|Catalyst with Shayle Kann 24:16]])
- **Collect hot to reject cheap:** The temperature at which heat is collected sets the options at the far end. Supplying 45 C and returning 55 C means dry rejection works nearly everywhere, while air cooling needs cold water and so chillers. Better collection saves water and energy downstream. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002830|Catalyst with Shayle Kann 28:30]])
- **Water and energy as a balance:** Water and power trade against each other in cooling design. An operator minimizing energy evaporates water, as hyperscalers did, while a low-water design may spend more electricity in hot climates. Climate and uphill hours per year decide the balance. (Shayle Kann, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002940|Catalyst with Shayle Kann 29:40]])
- **Design water versus legacy water:** Published water use reflects sites designed for earlier rack densities and goals. Judge a proposed site by its rejection design, and do not extrapolate from historic gallons per megawatt. (Shayle Kann, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000102|Catalyst with Shayle Kann 1:02]])

## Predictions

- [ ] Industry cold plate production could approach one million a month by 2027. **Deadline:** 2027-12. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002051|Catalyst with Shayle Kann 20:51]])
  > that could climb to maybe close to a million cold plates a month
- [ ] [[Data Center|Data center]] rack density will continue rising beyond 220 kW toward the 400 to 500 kW levels already mapped out. (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001054|Catalyst with Shayle Kann 10:54]])
  > we should expect to see that type of density uh continuing on

## Disagreements

- **Whether data centers threaten local water supplies:** On the whole, [[Data Center|data center]] water use is small next to other uses and falling, most sites use little, and a falling water table may have many causes other than cooling. Against: Opponents who say data centers are draining aquifers and competing with towns for drinking water (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t003405|Catalyst with Shayle Kann 34:05]])
- **Whether data center water use is a nothing burger:** Dismissal is also too simple, since evaporative sites do consume meaningful volumes and the answer depends on design, so the numbers need context. Against: Proponents who call data center water use a rounding error (Shayle Kann, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t000002|Catalyst with Shayle Kann 0:02]])
- **Liquid cooling as a water problem:** Bringing water to the chip does not raise site consumption, because the server loop is sealed and hotter return water reduces the need for evaporation. Against: The surface reading that shifting to liquid cooling must mean data centers consume more water (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002156|Catalyst with Shayle Kann 21:56]])
- **Two-phase and immersion cooling performance:** Single-phase direct-to-chip is what can scale now, since two-phase offers similar performance and immersion has fluid and pressure limits. Against: Advocates of two-phase and immersion cooling as the superior route (Tim Shedd, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t001826|Catalyst with Shayle Kann 18:26]])

## Concepts

- [[Data Center]]
- [[Hyperscale Data Center]]
- [[Combined-Cycle Gas Turbine]]
- [[Closed-Loop Data Center Cooling]]
- Direct Liquid Cooling
- Data Center Water Consumption
- Evaporative Data Center Cooling
- Adiabatic Cooling
- Trim Cooling
- Technology Cooling System
- Facility Water System
- Cold Plate
- Immersion Cooling
- Two-Phase Liquid Cooling
- Rack Power Density
- [[Data Center Community Opposition]]

## Entities

- Tim Shedd (person)
- Shayle Kann (person)
- Ebullient Insights (company)
- [[NVIDIA]] (company)
- Dell (company)
- [[Microsoft]] (company)
- [[Google]] (company)
- [[Meta Platforms]] (company)
- [[Lawrence Berkeley National Laboratory]] (organization)

## Referenced Sources

- Paper on the limitations of two-phase immersion cooling, title not stated on air, Tim Shedd and colleagues (paper, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t002051|Catalyst with Shayle Kann 20:51]])
- Jensen Huang keynotes on liquid cooling and the AI buildout, Jensen Huang (other, [[Catalyst with Shayle Kann 2026-10-08 The truth about data center water usage (Transcript)#^t003146|Catalyst with Shayle Kann 31:46]])

## Open Questions

- How much water do data centers built since 2024 actually consume in operation, given that Shedd says he has no precise number and every site differs?
- How much extra electricity do closed-loop designs use in hot climates compared with evaporative designs, and what water does that electricity use upstream at power plants?
- How much of the fall in [[Data Center|data center]] water use comes from direct liquid cooling and how much from reoptimizing away from evaporation?
- Can the industry demonstrate near-zero net water use in a way that local communities trust, given that [[Microsoft]]'s Wisconsin disclosure still met a backlash?
- How much do fill, flush and construction water contribute to local water stress, and where is that water drawn from?
- Will two-phase cooling displace single-phase as racks approach 500 kW?
