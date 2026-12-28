---
type: episode
title: Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy
show: Volts
date: '2026-05-08'
duration_min: 90
episode_url: https://www.volts.wtf/p/the-case-for-using-prices-rather
transcript: '[[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)]]'
guests:
- Bruce Nordman
pillars:
- retail-affordability
- storage-flexibility
- demand-load-growth
- regulation-institutions
tags:
- pillar/retail-affordability
- pillar/storage-flexibility
- pillar/demand-load-growth
- pillar/regulation-institutions
signal: 4
sources:
- '[[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)]]'
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

> Bruce Nordman argues that hourly, day-ahead retail import and export prices pushed to devices, plus separate capacity limits at the meter, should replace most [[Virtual Power Plant|VPP]] coordination and keep flexibility value with customers.

[[Volts]] · 2026-05-08 · Guests: [[Bruce Nordman]] (Research scientist (formerly [[Lawrence Berkeley National Laboratory]]), Lawrence Berkeley National Laboratory) · [Listen](https://www.volts.wtf/p/the-case-for-using-prices-rather) · [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)|Transcript]]

## Summary

David Roberts interviews Bruce Nordman, a buildings researcher who spent nearly four decades at [[Lawrence Berkeley National Laboratory]]. Nordman frames the grid as a unitary, tightly coupled system that should become networked like the Internet, with storage enabling loose coupling and the meter acting as the boundary between grid and customer site. He argues that price is the only coordination mechanism he has found that works at every scale and context. VPPs, in this view, exploit the gap between real-[[Extrinsic Value|time value]] and flat retail rates, and an aggregator takes a cut that Roberts puts at around 50%. Nordman's alternative has three elements: highly dynamic prices (intervals between five minutes and one hour, set no earlier than the day before, different every day, with separate import and export streams and no demand charges), a price server such as California's MIDAS or [[Pacific Gas and Electric|PG&E]]'s using OpenADR 3, and price-responsive devices. Inside a building, a controller turns the grid price into a local price, for example using the export price when the site is exporting or adding a customer-chosen greenhouse gas adder, and passes it down to nanogrids and devices. The grid sees only meter readings. Distribution capacity is handled by a separate, non-financial mechanism: Australian-style dynamic operating envelopes that limit site import or export. Utilities would set the shape of hourly prices to produce a desired load shape and then shift the level to recover the [[Revenue Requirement|revenue requirement]], rather than pricing by [[Cost Causation|cost causation]]. California's hourly bill compared with a [[Time-of-Use Rate|TOU]] backstop protects customers who would pay more. Nordman says the technology is cheap and already in his own [[Heat Pump|heat pump]] controller and EV charger through software updates; the barriers are institutional, and no industry lobbies for pricing because customers keep the savings. VPPs still have roles such as fast emergency load reduction. The episode is advocacy by one researcher; Nordman says he is fighting the tide.

## Why It Matters

The episode states the clearest case against aggregator-led VPPs as the default [[Distributed Energy Resource|DER]] coordination model and names concrete live infrastructure: [[Pacific Gas and Electric|PG&E]] hourly day-ahead prices for all customer types, MIDAS and OpenADR 3 price servers, and California's target for universal access. Anyone following [[Rate Design|rate design]], DER policy or [[Virtual Power Plant|VPP]] business models can use it to test whether dynamic tariffs plus operating envelopes erode the aggregator margin.

## Episode Map

- [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0005|¶5]] **From unitary to networked systems:** The telephone network became the Internet by moving from tightly to loosely coupled, entangled to isolated and deterministic to non-deterministic designs. Storage made loose coupling possible, and the WAN/LAN boundary is the model for the grid and customer site.
- [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0025|¶25]] **Retail electricity was never deterministic:** Nordman says wholesale markets are deterministic and will stay so, but retail consumption never was. VPPs try to force determinism; distribution capacity needs deterministic handling at the scale of a few customers.
- [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0028|¶28]] **Why prices instead of VPPs:** Prices work at every scale, keep all flexibility value with customers rather than sharing it with an aggregator, and preserve privacy because the grid sees only meter data.
- [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0042|¶42]] **Highly dynamic prices and the price server:** Prices between five-minute and hourly intervals, set at most a day ahead and different daily, with separate import and export streams and no demand charges. Price servers such as MIDAS and [[Pacific Gas and Electric|PG&E]]'s use OpenADR 3; the third element is price-responsive devices.
- [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0068|¶68]] **Local prices inside the building:** A building controller converts the grid price to a local price using import/export status or a greenhouse gas adder, then nanogrid controllers repeat the step. The grid never sees these local prices.
- [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0083|¶83]] **Herding and distribution capacity:** Precipitous price changes, as with [[Time-of-Use Rate|TOU]] timers, cause demand spikes. Smooth hourly price shapes help, and a separate [[Capacity Mechanism|capacity mechanism]] such as dynamic operating envelopes limits site import or export where transformers are constrained.
- [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0104|¶104]] **Equity, revenue and price setting:** Utilities should set the hourly shape for the desired load result and shift its level to recover the [[Revenue Requirement|revenue requirement]]. California compares the hourly bill with a TOU bill and charges the lower.
- [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0126|¶126]] **Cheap technology and real deployments:** Wi-Fi chips are already in appliances; Nordman's [[Heat Pump|heat pump]] controller and EV charger gained price response through software updates. Illinois has had hourly prices for a decade with little automation.
- [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0137|¶137]] **Path forward and politics:** Prices must come first, then a global limit on tariff complexity so devices work everywhere. California aims for universal access. VPPs keep a role, and no industry lobbies for pricing.

## Key Claims

- Nordman argues that retail electricity consumption has never been deterministic, while wholesale markets are and will stay deterministic, so VPPs that try to make retail deterministic are unnecessary for balancing supply and demand. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0025|Volts ¶25]]; opinion, medium confidence)
  > But retail electricity has never been deterministic.
- Roberts says a [[Virtual Power Plant|VPP]] aggregator takes around 50% of the flexibility value, whereas devices responding directly to prices leave all of it with the customer. (David Roberts, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0032|Volts ¶32]]; number, low confidence)
  > the aggregator takes a cut — around 50%
- Under Nordman's model the grid ends at the meter: it knows only the announced price and after-the-fact interval meter readings, and nothing about devices behind the meter. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0041|Volts ¶41]]; mechanism, high confidence)
  > It’s how much energy you consumed in the last time interval. It’s after the fact, not before the fact.
- Nordman defines a highly dynamic price as intervals between five minutes and one hour, set no earlier than the day before, and different every day. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0043|Volts ¶43]]; mechanism, high confidence)
  > You set those prices no farther in advance than the day before, and the prices are different every day.
- Nordman argues that the only bill-affecting tariff elements devices should optimize against are a stream of import prices and, if different, a stream of export prices; he calls demand charges obsolete and pathological to load optimization. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0051|Volts ¶51]]; opinion, medium confidence)
  > We should not have demand charges, which I would describe as evil.
- Nordman says California pilot tariffs from its largest utility, and soon the second largest, already have hourly locational prices for areas of several hundred thousand people, defined where distribution load shapes differ. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0055|Volts ¶55]]; fact, medium confidence)
  > the size of the locations is several hundred thousand people
- California's state MIDAS price server and [[Pacific Gas and Electric|PG&E]]'s price server distribute retail prices to devices using the OpenADR 3 protocol, and [[Southern California Edison]] is to use the same server. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0065|Volts ¶65]]; fact, high confidence)
  > the state of California set one up several years ago called MIDAS and PG&E, my utility, has one. It uses the OpenADR3 protocol.
- For new California solar customers who buy at about 50 cents/kWh and sell at about 8 cents/kWh, a water heater should see the import price while the site imports and the export price while it exports, so it uses its own cheap solar first. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0069|Volts ¶69]]; mechanism, medium confidence)
  > may be buying electricity at 50 cents, but if they want to sell it to the grid, they’re getting 8 cents
- A customer's local price can add a greenhouse gas adder: the grid emissions [[Signal Energy|signal]] multiplied by the customer's chosen dollars per ton, added to the retail price; this changes how devices shift load but not the bill. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0071|Volts ¶71]]; mechanism, high confidence)
  > multiply by the dollar per ton value that you, as the customer, believe is appropriate, add that to the retail price
- Nordman says VPPs remain the right tool for some services, such as emergency load reduction within one to two seconds after a plant or line failure, which pricing should not be used for. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0076|Volts ¶76]]; opinion, medium confidence)
  > That is a great use of VPPs, and that is not something you would do with pricing.
- Abrupt price steps cause synchronized demand spikes, as with EV chargers timed for a [[Time-of-Use Rate|TOU]] off-peak start at midnight; Nordman's remedy is finer hourly or half-hourly prices that change gradually. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0084|Volts ¶84]]; mechanism, medium confidence)
  > The answer is don’t have a precipitous change in price.
- Nordman argues retail prices should be set for the load shape they produce, as airlines do, not by [[Cost Causation|cost causation]], which he says utility people wrongly assume is required. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0086|Volts ¶86]]; opinion, medium confidence)
  > Prices should be set to produce the right result.
- Nordman's home uses about 1 kW on average with a highest hour a little over 4 kW before an EV, while a home EV charger can draw 7 to 9 kW alone. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0088|Volts ¶88]]; number, high confidence)
  > An EV charger can be 7 or even 9 kW all by itself.
- Australian distribution utilities first faced afternoon transformer limits from [[Behind-the-Meter Solar|rooftop solar]] and moved from blocking new PV to broadcasting dynamic operating envelopes that limit each site's net export, differing by customer and day. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0094|Volts ¶94]]; mechanism, medium confidence)
  > This is called dynamic operating envelopes.
- Nordman separates two mechanisms: one-way price signals for balancing supply and demand, and a non-financial [[Capacity Mechanism|capacity mechanism]], with negotiation for [[Large Load|large loads]] such as EVs, to keep distribution equipment within limits. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0098|Volts ¶98]]; mechanism, medium confidence)
  > This is fundamentally different from the pricing, where the communication is one direction.
- Nordman says retail prices need two calculations: the [[Revenue Requirement|revenue requirement]], as today, and a 24-hour or 48-half-hour price shape chosen for the best grid result, which is then shifted up or down to collect the required revenue. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0119|Volts ¶119]]; mechanism, medium confidence)
  > Then shift that shape up or down so they collect the right amount of revenue.
- California's near-term approach bills customers on hourly prices and also on a TOU rate, charging whichever is lower, so customers who are more expensive to serve keep paying TOU. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0105|Volts ¶105]]; mechanism, medium confidence)
  > If you would have paid less under the TOU, you pay that
- Nordman says the integrated circuits that go into appliances cost four or five dollars and often carry Wi-Fi and Bluetooth whether used or not, making connectivity effectively free. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0126|Volts ¶126]]; number, medium confidence)
  > The integrated circuits that go into appliances cost four or five dollars.
- Nordman says Illinois law requires utilities to offer hourly prices different every day and has for about ten years, but daily price variation is small and automation limited, so savings are limited. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0140|Volts ¶140]]; fact, medium confidence)
  > the variation over the course of the day isn’t very much
- Manufacturers will not build price response until enough customers face dynamic prices, so Nordman argues prices and price servers must come before devices. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0140|Volts ¶140]]; opinion, medium confidence)
  > The prices have to come first.
- PG&E offers hourly prices different every day to any customer type and has for more than a year, according to Nordman. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0152|Volts ¶152]]; fact, high confidence)
  > PG&E offers hourly prices different every day to any customer type today and has for more than a year.
- Nordman says pricing lacks an industry lobby because customers keep the savings, while VPPs attract venture capital and PR budgets. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0162|Volts ¶162]]; opinion, medium confidence)
  > With VPPs you’ve got tons of venture capital

## Numbers

| Metric | Value | Unit | As of | Region | Speaker | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Aggregator share of [[Virtual Power Plant\|VPP]] flexibility value | around 50 | % | 2026-05 | US | David Roberts | [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0032\|Volts ¶32]] |
| Highly dynamic price interval range | 5 to 60 | minutes | 2026-05 | General | Bruce Nordman | [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0043\|Volts ¶43]] |
| California pilot locational pricing area size | several hundred thousand | people | 2026-05 | California | Bruce Nordman | [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0055\|Volts ¶55]] |
| Price server concept dates back to at least | 2006 | year | 2026-05 | General | Bruce Nordman | [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0065\|Volts ¶65]] |
| New California solar customer import rate | 50 | cents/kWh | 2026-05 | California | Bruce Nordman | [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0069\|Volts ¶69]] |
| New California solar customer export compensation | 8 | cents/kWh | 2026-05 | California | Bruce Nordman | [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0069\|Volts ¶69]] |
| Nordman home average load, excluding PV | about 1 | kW | 2026-05 | California | Bruce Nordman | [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0088\|Volts ¶88]] |
| Nordman home highest single-hour load before EV | a little over 4 | kW | 2026-05 | California | Bruce Nordman | [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0088\|Volts ¶88]] |
| Home EV charger draw | 7 to 9 | kW | 2026-05 | US | Bruce Nordman | [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0088\|Volts ¶88]] |
| Appliance integrated circuit cost | 4 to 5 | USD | 2026-05 | General | Bruce Nordman | [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0126\|Volts ¶126]] |
| Years Illinois has offered daily-varying hourly prices | 10 | years | 2026-05 | Illinois | Bruce Nordman | [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0138\|Volts ¶138]] |
| Countries where millions pay dynamic prices | at least 20 | countries | 2026-05 | Global | Bruce Nordman | [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0160\|Volts ¶160]] |

## Mental Models

- **Grid ends at the meter:** Treat the customer site as a black box like a LAN behind a router. The grid exchanges only price and metered quantity, so technology on each side can evolve separately and privacy is preserved. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0038|Volts ¶38]])
- **Cascading local prices:** Each controller level takes the price it receives, adjusts it for local conditions such as import or export status or an emissions adder, and passes the new local price down to nanogrids and devices, so value is computed at every level in the same unit of dollars per kWh. (David Roberts, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0072|Volts ¶72]])
- **Two separate coordination channels:** Use one-way prices for energy balancing and a separate non-financial capacity limit, such as an operating envelope, for distribution constraints. Each answers a different problem at a different scale. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0100|Volts ¶100]])
- **Shape then level:** Set the hourly price shape for the load shape you want, then shift the whole curve up or down until it recovers the [[Revenue Requirement|revenue requirement]]. Shifting loads respond only to price differences, so the level does not disturb their behavior. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0119|Volts ¶119]])
- **Flat airline fares with a flexibility broker:** If airlines sold every seat at one flat price and a third party paid passengers to move flights, that broker would be the [[Virtual Power Plant|VPP]]. Charging time- and place-varying prices removes the need for the broker. (David Roberts, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0123|Volts ¶123]])

## Predictions

- [ ] California will not meet the Energy Commission's goal of giving every Californian access to daily-varying hourly prices within less than a year. **Deadline:** 2027. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0152|Volts ¶152]])
  > I don’t think we will make that deadline
- [ ] VPPs will remain in use for the foreseeable future but will decline relative to price response over time, as hybrids give way to EVs. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0158|Volts ¶158]])
  > we will make good use of VPPs for the foreseeable future

## Disagreements

- **Whether the grid can be rebuilt alongside the old system:** The WAN/LAN split shows customer-site technology can be built separately from the grid, as the Internet was built over phone lines. Against: David Roberts's view that electricity cannot build the new system alongside the old one. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0019|Volts ¶19]])
- **Retail pricing by [[Cost Causation|cost causation]]:** Retail prices should be set by the load result they produce, not by cost causation or infrastructure state. Against: Utility practitioners who assume retail prices must follow cost causation. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0086|Volts ¶86]])
- **VPPs as the default [[Distributed Energy Resource|DER]] coordination tool:** VPPs are expensive band-aids for charging the wrong price; correct prices make most of their work unnecessary and keep value with customers. Against: The [[Virtual Power Plant|VPP]] and aggregator model widely promoted for DER coordination. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0122|Volts ¶122]])
- **Feasibility of good retail prices:** Utilities can charge good retail prices and simply choose not to. Against: People who say it is impossible for a utility to charge a good retail price. (Bruce Nordman, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0025|Volts ¶25]])

## Concepts

- [[Dynamic Pricing]]
- [[Virtual Power Plant]]
- [[Distributed Energy Resource]]
- [[DER Aggregation]]
- [[Rate Design]]
- [[Time-of-Use Rate]]
- [[Retail Demand Charge]]
- [[Net Energy Metering]]
- [[Export Compensation Rate]]
- [[Cost Causation]]
- [[Cost Shifting]]
- [[Revenue Requirement]]
- [[Advanced Metering Infrastructure]]
- [[Carbon Adder]]
- [[Load Flexibility]]
- [[Demand Response]]
- [[Emergency Demand Response]]
- [[Locational Marginal Pricing]]

## Entities

- [[Lawrence Berkeley National Laboratory]] (organization)
- [[Pacific Gas and Electric]] (company)
- [[Southern California Edison]] (company)
- [[California Energy Commission]] (agency)
- MIDAS (organization)
- OpenADR 3 (organization)
- Bruce Nordman (person)
- Illinois (market)

## Referenced Sources

- Earlier Volts conversation with Jonas Bergerson on networked electricity, David Roberts (podcast, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0005|Volts ¶5]])
- Bruce Nordman's papers on prices to devices (brucenordman.com), Bruce Nordman (paper, [[Volts 2026-05-08 The case for using prices rather than VPPs to coordinate distributed energy (Transcript)#^p0171|Volts ¶171]])

## Open Questions

- What dynamic capacity reservation mechanism should replace the band-aid experiments [[Pacific Gas and Electric|PG&E]] and [[Southern California Edison|SCE]] are running for EV-scale loads?
- How large is the aggregator share of [[Virtual Power Plant|VPP]] value in practice, given the 50% figure was offered without a source?
- How much hourly price spread is needed for automated response to pay off, given Illinois's small daily variation?
- Can a global standard limiting tariff complexity to import and export price streams win acceptance from utilities and regulators?
