---
type: episode
title: Open Circuit 2026-09-18 The hidden power systems behind AI partner content
show: Open Circuit
date: '2026-09-18'
duration_min: 27
episode_url: https://traffic.megaphone.fm/PSMI1865059036.mp3
transcript: '[[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)]]'
guests:
- Kishan Ponnadurai
- Cayman Berg
pillars:
- demand-load-growth
- storage-flexibility
tags:
- pillar/demand-load-growth
- pillar/storage-flexibility
signal: 2
sources:
- '[[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)]]'
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

> In a paid episode, two Shoals Technologies staff argue that AI data centers now need large outdoor batteries to absorb volatile load, and that the wiring behind them is moving to higher-voltage DC with no agreed design.

[[Open Circuit]] · 2026-09-18 · Guests: [[Kishan Ponnadurai]] (Product manager for [[Battery Energy Storage System|battery storage]], Shoals Technologies Group), [[Cayman Berg]] (Leads business development for battery storage and data centers, Shoals Technologies Group) · [Listen](https://traffic.megaphone.fm/PSMI1865059036.mp3) · [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)|Transcript]]

## Summary

This is partner content, produced with and for Shoals Technologies Group, which makes DC electrical equipment for solar farms and batteries and now sells to data centers. Stephen Lacey talks with Kishan Ponnadurai, its storage product manager, and Cayman Berg, who leads business development for storage and data centers. Both describe a market with no settled design: every customer is doing something different, and some change their architecture completely within three months. Ponnadurai says a [[Data Center|data center]] battery used to mean a UPS room that covered the gap until diesel generators started. For large AI campuses he calls that room a poor fit, because it takes space that could hold compute and is too small for the swings in power draw. So batteries are moving outdoors, closer to a utility-scale plant. Berg sees two separate teams, one planning grid or generation batteries and one planning the medium-voltage UPS, and thinks they should share an asset, since a two-hour battery does not cost twice as much as a one-hour one. Ponnadurai adds that gigawatt sites could serve the grid as well as themselves. On chemistry, he names iron-air, sodium and vanadium flow, which need different footprints but all put out DC. He then argues for fewer conversions: each inverter or converter loses roughly 1% to 3%, which matters at a gigawatt, and an [[High-Voltage DC Data Center Architecture|800-volt DC]] building could remove some of those steps. Berg expects 800-volt DC to be followed by 1,500-volt DC, already standard in renewables, and expects one-megawatt racks to shrink the space needed. Shoals sells a cable bus system that would replace open busway in such buildings, so the case for DC is also its sales case.

## Why It Matters

It shows how a component supplier sees the [[Data Center|data center]] battery changing from short backup to load smoothing and grid buffering, and why Berg sees the split between UPS teams and power developers as a missed opportunity. Treat it as vendor marketing: no customer, project or cost figure is named, and no one argues the case for staying with AC. Ponnadurai's walk through a traditional site also says a substation transformer turns DC into AC, which is not what a transformer does, so do not use it as a technical reference. Checked 2026-12-28 against [[Energy Information Administration|EIA]]'s page on electricity delivery: substation transformers step voltage up or down.

## Episode Map

- [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t000002|0:02]] **Shoals and an unsettled market:** Two employees of the sponsor describe [[Data Center|data center]] customers whose power designs differ from one another and change within months.
- [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t000423|4:23]] **From the UPS room to outdoor batteries:** Ponnadurai says indoor UPS rooms take space from compute and are too small for the volatility of AI load, so batteries are moving outside.
- [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t000738|7:38]] **Two battery teams that do not talk:** Berg says generation-side batteries and medium-voltage UPS batteries are typically separate applications today and argues for sharing them.
- [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t001154|11:54]] **Who builds the site:** Hyperscalers finance, contractors build, and the work splits into 10 to 20 specialist subcontractors, which risks siloed decisions.
- [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t001355|13:55]] **Chemistries beyond lithium-ion:** Iron-air, sodium and vanadium flow come up most in Shoals's talks; footprint is the main planning difference and all of them put out DC.
- [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t001704|17:04]] **Conversion losses and [[High-Voltage DC Data Center Architecture|800-volt DC]]:** An AC data center converts power several times; a DC building could cut some of those steps and their losses.
- [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t001916|19:16]] **No standard power block:** Solar inverters settled around five megawatts, but DC blocks for newer batteries range widely, and Shoals pitches its cable bus for DC racks.
- [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t002235|22:35]] **The market in 2030:** Berg expects megawatt racks and a later step to 1,500-volt DC; Ponnadurai expects data center demand to grow much faster than utility-scale energy.

## Key Claims

- [[Data Center|Data center]] batteries have traditionally sat in an indoor UPS room and had a narrow job: carry the load through the first moments of an outage until a diesel generator is running. (Kishan Ponnadurai, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t000423|Open Circuit 4:23]]; mechanism, high confidence)
  > it's to take on the initial downtime so that a diesel generator could get back up and running
- Ponnadurai, whose company sells battery wiring, says indoor UPS rooms fail large AI data centers in two ways: they take floor space that could hold compute racks, and they are too small for the volatility of an AI data center's power draw. (Kishan Ponnadurai, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t000530|Open Circuit 5:30]]; opinion, medium confidence)
  > The second problem is they're too small to withstand the volatility
- UPS rooms backed by diesel generators still have a market, but for a narrower set of data centers than the gigawatt-scale AI campuses in the news. (Kishan Ponnadurai, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t000530|Open Circuit 5:30]]; fact, medium confidence)
  > a UPS room and a diesel generator still has presence in the market, just for very specific data centers
- Batteries for AI data centers are being scaled up and placed outside the building, much like a [[Battery Energy Storage System|utility-scale battery]] plant, with diesel generators kept as a possible secondary source. (Kishan Ponnadurai, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t000636|Open Circuit 6:36]]; fact, medium confidence)
  > Diesel generators still can be in play, they can be used as a secondary, but the battery outside is where we're all going
- On-site storage at AI data centers acts as a buffer because, in Ponnadurai's view, neither the grid nor a diesel generator can take on the volatility of AI load. (Kishan Ponnadurai, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t000636|Open Circuit 6:36]]; mechanism, medium confidence)
  > the grid and the diesel generator itself cannot take on the volatility of the AI load
- Berg links the [[Ride-Through|ride-through]] requirements that data centers now face to sudden, very large drops in their power draw, which he says the grid cannot handle. (Cayman Berg, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t000738|Open Circuit 7:38]]; mechanism, medium confidence)
  > that's why we see the ride-through requirements that we have now
- Batteries on the generation side of a data center and batteries on its medium-voltage UPS side are typically two different applications today, which Berg sees as a missed opportunity because the two teams could share one asset. (Cayman Berg, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t000946|Open Circuit 9:46]]; opinion, medium confidence)
  > it seems like a missed opportunity for the power developers to not be talking to the medium voltage UPS folks directly
- A two-hour battery does not cost twice as much as a one-hour battery, so a data center could oversize its UPS battery, let a power developer use part of it and keep a certain amount in reserve for backup. (Cayman Berg, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t000946|Open Circuit 9:46]]; mechanism, medium confidence)
  > I know that a two-hour battery doesn't cost twice as much
- Gigawatt-scale data center sites are larger in power terms than many utility-scale plants, so Ponnadurai asks why they could not help the grid as well as buffer it, serving both sides of the meter. (Kishan Ponnadurai, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t001050|Open Circuit 10:50]]; opinion, low confidence)
  > why aren't we looking at that at that site as a as a means to help the grid more
- Data center construction is split among 10 to 20 specialist subcontractors, so design choices for power, white space and gray space are made by different firms. (Kishan Ponnadurai, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t001154|Open Circuit 11:54]]; fact, medium confidence)
  > that subcontracted out work turns into 10, 15, 16, 20 different subcontractors
- Iron-air and vanadium flow batteries typically need a much larger footprint than lithium-ion for the same capacity, so a data center must set aside land for them early in planning. (Kishan Ponnadurai, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t001455|Open Circuit 14:55]]; mechanism, medium confidence)
  > you're typically talking about a much larger footprint for that battery
- The makers of newer battery chemistries that Shoals has been talking to all build batteries with DC output, so he considers them ready for 800-volt or 1,500-volt DC systems. (Kishan Ponnadurai, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t001556|Open Circuit 15:56]]; fact, medium confidence)
  > they all all are operating in DC batteries, right? So they're DC out batteries
- Each inverter or converter in a data center's power path runs at roughly 97.5% to 98.7% efficiency, so at a gigawatt a loss of 2.5% to 3% makes a large difference, which is his case for fewer conversion steps. (Kishan Ponnadurai, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t001812|Open Circuit 18:12]]; mechanism, medium confidence)
  > you're looking at a power efficiency at around 98.7, um, 90, sometimes 97.5 in that range
- Solar inverters are fairly standardized at around five megawatts, but the DC blocks of non-traditional batteries range from about 500 kilowatts to sometimes three megawatts, depending on the maker's original design. (Cayman Berg, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t001916|Open Circuit 19:16]]; number, medium confidence)
  > those DC blocks can range from you know 500 kilowatts to sometimes three megawatts
- Data center designers have not agreed whether to bring AC all the way in and convert it near the servers, or to carry DC through the building directly to the rack. (Cayman Berg, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t002022|Open Circuit 20:22]]; fact, high confidence)
  > are we going AC all the way in and then converting to DC
- Shoals pitches its own cable bus as a replacement for open busway in [[High-Voltage DC Data Center Architecture|800-volt DC]] data centers, citing arc flash as the main safety concern and busway makers that are at full capacity. (Cayman Berg, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t002128|Open Circuit 21:28]]; opinion, low confidence)
  > open channel busway isn't going to make a lot of sense for people, especially when we talk about safety, the biggest concern being arc flash

## Numbers

| Metric | Value | Unit | As of | Region | Speaker | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Efficiency of one inverter or converter, as recalled by the guest | 97.5 to 98.7 | percent | 2026-09 |  | Kishan Ponnadurai | [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t001812\|Open Circuit 18:12]] |
| Common solar inverter block size | around 5 | MW | 2026-09 |  | Cayman Berg | [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t001916\|Open Circuit 19:16]] |
| DC block size of non-traditional batteries | 0.5 to 3 | MW | 2026-09 |  | Cayman Berg | [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t001916\|Open Circuit 19:16]] |
| Shoals cable bus material deployed to date, company claim | almost 100 | GW | 2026-09 |  | Cayman Berg | [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t002128\|Open Circuit 21:28]] |
| Subcontractors on one [[Data Center\|data center]] project | 10 to 20 | firms | 2026-09 |  | Kishan Ponnadurai | [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t001154\|Open Circuit 11:54]] |
| People without power at one point in a Nashville ice storm | 300,000 | people | 2026 | Nashville, Tennessee | Cayman Berg | [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t000845\|Open Circuit 8:45]] |

## Mental Models

- **One battery, two owners:** When the marginal hour of storage costs less than the first, a backup battery can be built longer than the backup needs. The owner keeps a fixed share in reserve and lets a power developer use the rest. Berg offers this as an idea, not as a deal he has seen. (Cayman Berg, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t000946|Open Circuit 9:46]])
- **Count the conversions:** Follow power from source to load and count each change between AC and DC. Every step loses roughly 1% to 3% by the guest's figures, so fewer steps matter more as sites reach gigawatt scale. (Kishan Ponnadurai, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t001812|Open Circuit 18:12]])

## Predictions

- [ ] After [[High-Voltage DC Data Center Architecture|800-volt DC]], data centers will probably step up to 1,500-volt DC, the voltage the renewables industry has used for years. (Cayman Berg, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t002438|Open Circuit 24:38]])
  > What I think will be the next step will probably be 1500 volt
- [ ] Asked about the market in 2030, Ponnadurai says [[Data Center|data center]] energy demand will grow far faster than utility-scale energy, though utility-scale capacity will still be very high. **Deadline:** 2030-12-31. (Kishan Ponnadurai, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t002539|Open Circuit 25:39]])
  > the pace at which data center demand, energy demand is growing, is is far gonna outpace the utility scale growth

## Disagreements

- **Starting voltage for DC data centers:** The [[Data Center|data center]] industry should probably have started its DC discussion at 1,500 volts instead of 800 volts. Against: The current industry move to [[High-Voltage DC Data Center Architecture|800-volt DC]] (Cayman Berg, [[Open Circuit 2026-09-18 The hidden power systems behind AI partner content (Transcript)#^t002438|Open Circuit 24:38]])

## Concepts

- [[AI UPS]]
- [[Data Center]]
- [[Hyperscale Data Center]]
- [[Computational Load]]
- [[Battery Energy Storage System]]
- [[Behind-the-Meter Storage]]
- [[Load Ride-Through]]
- [[Large Load Loss Event]]
- [[Storage Duration]]
- [[Revenue Stacking]]
- [[Flexible Data Center]]
- [[Iron-Air Battery]]
- [[Sodium-Ion Battery]]
- [[Long-Duration Energy Storage]]
- [[High-Voltage DC Data Center Architecture]]

## Entities

- Shoals Technologies Group (company)
- Kishan Ponnadurai (person)
- Cayman Berg (person)
- Stephen Lacey (person)

## Open Questions

- Which [[Data Center|data center]] projects, if any, already let a power developer use capacity in the UPS battery?
- How much energy would an [[High-Voltage DC Data Center Architecture|800-volt DC]] building save at a gigawatt campus once the remaining conversion steps are counted?
- How would a battery that is held for backup and also sold to the grid be metered and dispatched?
- Will one voltage become standard, or will 800-volt and 1,500-volt DC designs coexist?
