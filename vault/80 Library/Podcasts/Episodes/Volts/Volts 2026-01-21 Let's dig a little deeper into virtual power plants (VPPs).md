---
type: episode
title: Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs)
show: Volts
date: '2026-01-21'
duration_min: 75
episode_url: https://www.volts.wtf/p/lets-dig-a-little-deeper-into-virtual
transcript: '[[Volts 2026-01-21 Let''s dig a little deeper into virtual power plants (VPPs) (Transcript)]]'
guests:
- Seth Frader-Thompson
pillars:
- storage-flexibility
- retail-affordability
- regulation-institutions
- demand-load-growth
tags:
- pillar/storage-flexibility
- pillar/retail-affordability
- pillar/regulation-institutions
- pillar/demand-load-growth
signal: 4
sources:
- '[[Volts 2026-01-21 Let''s dig a little deeper into virtual power plants (VPPs) (Transcript)]]'
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

> EnergyHub's CEO ranks [[Virtual Power Plant|virtual power plants]] from Level 0 to Level 4. Most hover around Level 2; going further needs plant-grade telemetry, integration with utility systems and an agreed value for local relief.

[[Volts]] · 2026-01-21 · Guests: [[Seth Frader-Thompson]] (Founder and CEO, EnergyHub) · [Listen](https://www.volts.wtf/p/lets-dig-a-little-deeper-into-virtual) · [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)|Transcript]]

## Summary

David Roberts interviews Seth Frader-Thompson, founder and CEO of EnergyHub, whose software runs [[Virtual Power Plant|virtual power plants]] (VPPs) for utilities, about the company's maturity framework. The yardstick is the Huels test: could a grid operator tell a VPP from a power plant? Operators want visibility, schedulability and availability. Level 0 is one-way [[Demand Response|demand response]]. Level 1 adds data coming back, but the load drop fades over the event. Level 2 models each device and staggers signals to hold a flat or drawn shape. Level 3 would be automated and built into the utility's own workflow, and Level 4 would also relieve specific parts of the distribution grid. By Roberts's summary most programs hover around Level 2; some companies claim Level 3 control, and nowhere has a complete Level 4 system. Frader-Thompson says the gaps are mostly practical: slow data, vendor software limits, telemetry that is not yet as good as a plant's, and utility data feeds that are locked down for good security reasons. The harder gap is value. Lower levels are paid against the cost of a gas [[Peaking Power Plant|peaker]], while nobody agrees what highly available or local capacity is worth, so utilities struggle to justify it to regulators. He expects pilots to supply data within a year or two. He argues against coordinating devices through price signals, saying successful large VPPs are concentrated in regulated US utility territory, and he praises bring-your-own-device programs and multi-year incentives such as Connected Solutions. Roberts pushes back that batteries may be doing the real work; Frader-Thompson answers that heating and cooling is still most of the load. EnergyHub reports about 3.5 GW today and a goal of 100 GW by 2035. His preference for a few utility-facing platforms matches what his company sells.

## Why It Matters

The levels give a way to question any [[Virtual Power Plant|VPP]] claim: does it hold a load shape, does it feed the utility's own dispatch tools, and can it target a substation or feeder? The interview also places the next obstacle in [[Frequency Regulation|regulation]] as much as technology, because Level 3 and 4 services have no agreed price. The framework and nearly all the evidence come from the largest vendor in the field, as Roberts describes it, so it is not a neutral benchmark.

## Episode Map

- [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0007|¶7]] **What EnergyHub runs today:** About 2.5 million devices and 3.5 GW, mostly thermostats by count, usually in single-device programs.
- [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0021|¶21]] **What operators need:** Visibility, schedulability and availability are what separate an operational resource from a backup.
- [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0033|¶33]] **The Huels test:** A Turing-style test for VPPs, broken into levels modeled on autonomous driving.
- [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0045|¶45]] **Levels 0 to 2:** From one-way switches to shaped, multi-device load reductions.
- [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0067|¶67]] **Levels 3 and 4:** Integration into utility workflow and then support for the distribution grid, which no place has fully built.
- [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0090|¶90]] **Eroding margins and distribution value:** [[Electrification]] uses up design cushions, and shifting local peaks can delay equipment upgrades.
- [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0102|¶102]] **Why higher levels are hard to pay for:** There is no agreed value for local or highly available capacity, so regulators cannot easily approve it.
- [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0109|¶109]] **Bring your own device or utility-built:** Frader-Thompson prefers customer-owned devices to utility-installed hardware.
- [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0111|¶111]] **The practical to-do list:** Telemetry, dispatch speed, vendor software limits and secure utility data feeds.
- [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0124|¶124]] **Price signals versus control:** He argues that a few integrated platforms are simpler than price discovery and points to regulated US utilities.
- [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0135|¶135]] **Advice to regulators:** Set simple goals, allow value experiments at scale and guarantee multi-year revenue.
- [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0151|¶151]] **Scale and data centers:** A 100 GW goal by 2035 and talks with [[Data Center|data center]] companies about funding VPPs.

## Key Claims

- EnergyHub reached about 2.5 million connected devices after buying Resideo Grid Services in December 2025, which added 650,000 devices; by count the vast majority are thermostats. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0008|Volts ¶8]]; number, high confidence)
  > they brought another 650,000 devices onto the platform
- Most US [[Virtual Power Plant|virtual power plant]] programs use a single device type because regulators tend to fund utilities program by program, such as one smart thermostat program at a time. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0018|Volts ¶18]]; mechanism, medium confidence)
  > The vast majority are single [[Distributed Energy Resource|DER]] programs
- Utilities treat a virtual power plant as an operational resource only if they can see what is available now, schedule its ramp and hourly shape, and count on enough available hours; low availability still has value, but less. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0026|Volts ¶26]]; mechanism, high confidence)
  > you need the ability to schedule it, you need to be able to give it a shape
- The Huels test asks whether a virtual power plant could replace a conventional plant without the grid operator noticing. EnergyHub says no VPP needs to pass it fully to displace a [[Peaking Power Plant|peaker]]'s dispatch. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0038|Volts ¶38]]; mechanism, high confidence)
  > Could you replace a conventional power plant with a VPP and a grid operator can not tell the difference?
- Sending one identical [[Signal Energy|signal]] to thousands of thermostats gives a [[Large Load|large load]] drop in the first hour that fades over hours two to four, because homes coast to the new set point and then start cooling again. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0058|Volts ¶58]]; mechanism, high confidence)
  > a big [[Firm Load Shed|load shed]] in the first hour that gradually decays in hours two, three, and four
- A Level 2 VPP holds a flat or custom load shape by training a model of each device's response and then softening or staggering the signals; combining device types can stretch a four-hour event to six or eight hours. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0058|Volts ¶58]]; mechanism, high confidence)
  > You train a model on what the behavior of each individual device is going to be in response to a signal
- Seth Frader-Thompson of EnergyHub does not think any VPP today is fully integrated into a utility's workflow, such as [[Security-Constrained Unit Commitment|unit commitment]], so even advanced ones are treated as an extra or as a demand-side tool. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0070|Volts ¶70]]; opinion, medium confidence)
  > I don’t think there are VPPs that fully integrate into the utility’s workflow today
- EnergyHub's CEO knows of no VPP whose telemetry matches a power plant's; his own company cannot yet provide the 2- to 6-second data its framework calls for at Level 4. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0112|Volts ¶112]]; fact, high confidence)
  > We can’t provide 2- to 6-second telemetry to provide a true real-time view
- A Level 4 VPP, which would support the distribution grid and the bulk system at once, exists nowhere in full, because it also needs a distribution grid able to signal where it is stressed. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0086|Volts ¶86]]; fact, medium confidence)
  > Nobody has the whole system in the world
- Distribution grids were built with design margin in place of real-time control, and home [[Electrification|electrification]], [[Behind-the-Meter Solar|rooftop solar]], batteries and [[Load Growth|load growth]] have been using up that cushion for about 30 years. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0090|Volts ¶90]]; mechanism, medium confidence)
  > What we’ve been doing is eroding those cushions for the last 30 years
- A VPP can put off a transformer or feeder upgrade by forecasting how the cars and air conditioners behind it will coincide and shifting some of that demand, so the local peak is lower or shorter; the CEO of EnergyHub sees a few years of delay as the minimum. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0094|Volts ¶94]]; mechanism, medium confidence)
  > You can bring that peak moment down and you can avoid an upgrade
- Most physical grid limits are thermal, so hotter nights matter: equipment that relied on cooling overnight loses its safety margin when the temperature does not drop, as in recent Arizona summers. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0096|Volts ¶96]]; mechanism, high confidence)
  > most of the limits we talk about in the physical grid are thermal limits
- Lower-level VPPs are paid from a gas peaker's capital and operating cost, derated into dollars per kW-year for 60 to 80 hours a year. No agreed value exists for highly available or local capacity, so utilities cannot easily justify it to regulators. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0102|Volts ¶102]]; mechanism, high confidence)
  > there isn’t a number that everybody agrees on what it’s worth
- Programs that enroll devices customers already bought scale far better than utility-installed hardware, which leaves the utility paying for equipment, truck visits and every fault, according to EnergyHub, whose business is built on that model. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0110|Volts ¶110]]; opinion, medium confidence)
  > All the data shows that is vastly more scalable than a centrally planned version
- Much of what holds VPPs back is old vendor software: some partners may take 15 minutes instead of one to dispatch 200,000 devices, or allow only 100 device groups when one utility might need 5,000 to map its distribution grid. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0116|Volts ¶116]]; mechanism, medium confidence)
  > One utility might have 5,000 individual groups where we need to map the distribution grid to devices
- EnergyHub's CEO rejects price signals as the way to coordinate devices: the only large, successful VPPs he knows of are in the US and mostly in regulated utility territory, not in places with complex time-varying rates. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0128|Volts ¶128]]; opinion, low confidence)
  > If price signals were the solution, we would see it working
- Regulators help VPPs most by giving utilities a simple megawatt goal, letting them test new value streams within large programs, and guaranteeing revenue for years, as the Northeast's Connected Solutions does for batteries at $250/kW-year for five years, says EnergyHub's CEO. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0138|Volts ¶138]]; opinion, medium confidence)
  > There’s a five-year guaranteed revenue stream for any battery provider or any aggregator that gets involved
- Batteries are the best-performing VPP resource, but heating and cooling is still most of the load in most parts of the US, so a VPP should control home batteries, vehicles and HVAC together, argues EnergyHub's CEO. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0142|Volts ¶142]]; opinion, medium confidence)
  > An HVAC system is still most of the load in most parts of the US
- EnergyHub's goal is 100 GW of virtual power plants by 2035, against roughly 3.5 to 4 GW in January 2026. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0154|Volts ¶154]]; fact, high confidence)
  > the goal we’ve set for ourselves is 100 gigawatts by 2035 and we are today approaching 4 gigawatts
- EnergyHub says it is talking with [[Data Center|data center]] companies about funding VPPs in the communities they join, which would add grid capacity and answer local anxiety about the projects. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0162|Volts ¶162]]; fact, medium confidence)
  > It’s an obvious win if you think about the level of community anxiety about these data centers

## Numbers

| Metric | Value | Unit | As of | Region | Speaker | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Devices on EnergyHub's platform after the Resideo Grid Services purchase | 2.5 million | devices | 2026-01 | United States | Seth Frader-Thompson | [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0008\|Volts ¶8]] |
| Capacity managed by EnergyHub | about 3,500 | MW | 2026-01 | United States | Seth Frader-Thompson | [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0012\|Volts ¶12]] |
| Commercial and industrial share of EnergyHub's capacity | maybe 20 | percent | 2026-01 | United States | Seth Frader-Thompson | [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0012\|Volts ¶12]] |
| Hours a year assumed for system-wide [[Virtual Power Plant\|VPP]] capacity | 60 to 80 | hours/year |  | United States | Seth Frader-Thompson | [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0102\|Volts ¶102]] |
| Telemetry interval needed for a true real-time view | 2 to 6 | seconds | 2026-01 |  | Seth Frader-Thompson | [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0112\|Volts ¶112]] |
| Connected Solutions battery payment, guaranteed for five years | 250 | $/kW-year | 2026-01 | Northeast | Seth Frader-Thompson | [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0138\|Volts ¶138]] |
| EnergyHub's VPP capacity goal | 100 | GW | 2035 | United States | Seth Frader-Thompson | [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0154\|Volts ¶154]] |
| Share of [[Data Center\|data center]] spending that could fund 100 GW of VPPs, as Roberts recalls a Piclo estimate | 3 | percent |  |  | David Roberts | [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0161\|Volts ¶161]] |

## Mental Models

- **The Huels test:** Judge a new resource by whether the operator could tell it from the plant it replaces. The test is pass or fail, so it is paired with levels that show how much value arrives before a full pass. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0038|Volts ¶38]])
- **[[Virtual Power Plant|VPP]] maturity levels:** Level 0 sends a [[Signal Energy|signal]] and hopes, Level 1 gets data back, Level 2 holds a chosen load shape, Level 3 is automated inside the utility's workflow, and Level 4 also serves the distribution grid. Higher levels add kinds of [[Avoided Cost|avoided cost]], from generation to distribution and grid services. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0045|Volts ¶45]])
- **Margin or control:** A grid can be run safely either by building [[Effective Spare Capacity|spare capacity]] or by controlling load in real time. As [[Electrification|electrification]] uses up the spare capacity, control becomes the alternative to rebuilding. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0090|Volts ¶90]])

## Predictions

- [ ] Within a year or two, enough data will come out of utilities' locational [[Virtual Power Plant|VPP]] pilots to start feeding into regulatory and planning processes. **Deadline:** 2028-01. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0104|Volts ¶104]])
  > in the next year or two we will start to see enough data emerge
- [ ] [[Data Center|Data center]] developers will fund VPPs in local communities, and it will take a couple of years for this to start happening at scale. **Deadline:** 2028. (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0164|Volts ¶164]])
  > it is going to take a couple of years for that to start happening at scale

## Disagreements

- **Price signals or direct control for coordinating devices:** A few platforms tightly integrated with utility systems are simpler than price discovery, which would be too complex for consumers and would not give a plannable resource. Against: Advocates of dynamic prices as the way to coordinate distributed devices (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0126|Volts ¶126]])
- **Whether device diversity matters or batteries do the work:** Heating and cooling is most of the load in most of the US, so it has to be controlled even where batteries are present. Against: David Roberts's suggestion that batteries are the real workhorses and more of them could replace the rest (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0140|Volts ¶140]])
- **Whether utilities' refusal to share data blocks VPPs:** It is not a substantial barrier, and most utilities should not open operational data to many outside systems; a single trusted platform is the better design. Against: The complaint, raised by Roberts, that VPPs cannot take off where utilities will not share [[Advanced Metering Infrastructure|smart meter]] data (Seth Frader-Thompson, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0124|Volts ¶124]])

## Concepts

- [[Virtual Power Plant]]
- [[Demand Response]]
- [[Distributed Energy Resource]]
- [[DER Aggregation]]
- [[Direct Load Control]]
- [[Load Flexibility]]
- [[Behind-the-Meter Storage]]
- [[Electric Vehicle Charging Load]]
- [[Peaking Power Plant]]
- [[Security-Constrained Unit Commitment]]
- [[Thermal Limit]]
- [[Avoided Cost]]
- [[Dynamic Pricing]]
- [[Vertically Integrated Utility]]
- [[Load Growth]]
- [[Data Center]]
- [[Large Load]]
- [[Capacity Accreditation]]

## Entities

- EnergyHub (company)
- Resideo Grid Services (company)
- [[Sunrun]] (company)
- [[National Grid]] (company)
- [[Arizona Public Service]] (company)
- [[Eversource Energy]] (company)
- [[Duke Energy]] (company)
- Piclo (company)
- [[Demand Side Grid Support]] (law)
- Seth Frader-Thompson (person)
- Matthias Huels (person)
- David Roberts (person)

## Referenced Sources

- [[Virtual Power Plant|VPP]] maturity model white paper, EnergyHub (report, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0002|Volts ¶2]])
- [[Distributed Energy Resource|DER]] Task Force podcast episode with Seth Frader-Thompson, DER Task Force (podcast, [[Volts 2026-01-21 Let's dig a little deeper into virtual power plants (VPPs) (Transcript)#^p0129|Volts ¶129]])

## Open Questions

- What is a kilowatt of highly available or locational [[Virtual Power Plant|VPP]] capacity worth, and who should set that number?
- How long can managed demand really delay a transformer or feeder upgrade?
- Could dynamic prices do the daily coordination while contracts or platforms provide the plannable capacity?
- Do VPPs do better under regulated utilities because of the utility model, or because those utilities already had [[Demand Response|demand response]] programs and budgets?
- Will utilities open secure feeds from the distribution grid to outside platforms, and on what terms?
