---
type: episode
title: Volts 2026-06-10 Why is NERC so worried about data centers
show: Volts
date: '2026-06-10'
duration_min: 74
episode_url: https://www.volts.wtf/p/why-is-nerc-so-worried-about-data
transcript: '[[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)]]'
guests:
- Colin McCormick
- Doug Bryan
pillars:
- reliability-resilience
- demand-load-growth
- grid-fundamentals
- regulation-institutions
- transmission-interconnection
tags:
- pillar/reliability-resilience
- pillar/demand-load-growth
- pillar/grid-fundamentals
- pillar/regulation-institutions
- pillar/transmission-interconnection
signal: 4
sources:
- '[[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)]]'
status: draft
generated: true
created: '2026-11-02'
updated: '2026-11-04'
---

> Data centers' UPS protection trips gigawatts of load off the grid in milliseconds; [[North American Electric Reliability Corporation|NERC]]'s [[NERC Level 3 Alert|Level 3 alert]] pulls loads into reliability planning, and the fix is mostly [[Ride-Through|ride-through]] and [[Service Reconnection|reconnection]] standards, not gigawatt-scale reserves.

[[Volts]] · 2026-06-10 · Guests: [[Colin McCormick]] (Chief science innovation officer, Carbon Direct), [[Doug Bryan]] (Senior energy modeling expert, Carbon Direct) · [Listen](https://www.volts.wtf/p/why-is-nerc-so-worried-about-data) · [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)|Transcript]]

## Summary

David Roberts talks with Colin McCormick and Doug Bryan of Carbon Direct, which advises utilities, tech giants and investors, about [[North American Electric Reliability Corporation|NERC]]'s May 2026 [[NERC Level 3 Alert|Level 3 alert]] on computational loads. McCormick explains that data centers meet the grid through power electronics: uninterruptible power supplies sense voltage and frequency and, under conservative design standards such as the ITIC curve, move the load to backup within about 20 milliseconds at minor disturbances. Because every facility senses the same grid and runs the same logic, many can trip together. Bryan describes the summer 2024 Virginia event, where a minor transmission fault sent about 60 data centers, roughly 1.5 GW, to on-site generators, forcing [[PJM Interconnection|PJM]] and [[Dominion Energy|Dominion]] to cut plant output. Generators must ride through disturbances while loads do not, and that mismatch is the core problem. A NERC survey found about 87% of transmission owners and distribution providers lacked clear large-load design, modeling and performance criteria. The guests walk through the seven essential actions: data collection at [[Interconnection|interconnection]], stability studies, commissioning of as-built facilities (including existing loads and a broader definition of a change), protection gaps, fault recording, and gentle encouragement of [[Ride-Through|ride-through]] rather than a mandate, because no consolidated standard or qualified equipment yet exists. Bryan expects enforceable standards around 2027 or 2028 through the NERC-to-[[Federal Energy Regulatory Commission|FERC]] pipeline. McCormick points to Germany's 50.2 Hz inverter problem, solved by randomizing trip thresholds in software, and stresses [[Service Reconnection|reconnection]] ramps as the mirror-image problem. Both reject building gigawatt-scale [[Ancillary Service|ancillary services]] as unscalable and uneconomic. On gas, Bryan says firm power is hard to procure; McCormick doubts on-site gas escapes [[Frequency Regulation|regulation]] and flags possible zombie gas projects. McCormick argues compliance is a light lift next to switchgear, transformer and power shortages, though Carbon Direct expects most queued data centers will not be built. Both close by saying a well-designed [[Data Center|data center]] campus could act almost like a [[Virtual Power Plant|VPP]] and support grid stability.

## Why It Matters

[[Large Load|Large loads]] are moving from presumed-benign to regulated reliability actors. Anyone tracking [[Data Center|data center]] [[Interconnection|interconnection]] should expect [[Ride-Through|ride-through]], [[Service Reconnection|reconnection]]-ramp, commissioning and data requirements first in [[Electric Reliability Council of Texas|ERCOT]] and then through [[North American Electric Reliability Corporation|NERC]] standards bound for [[Federal Energy Regulatory Commission|FERC]], and should model correlated load loss as a planning contingency.

## Episode Map

- [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0002|¶2]] **Why loads now matter to reliability:** Roberts frames [[North American Electric Reliability Corporation|NERC]]'s [[NERC Level 3 Alert|Level 3 alert]] as a structural shift: loads were presumed predictable, but giant data centers ramp, trip and oscillate at a scale that can cascade.
- [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0007|¶7]] **How computational loads differ:** McCormick explains UPS power electronics that trip to backup in about 20 ms; Bryan covers [[Ancillary Service|ancillary services]], training-load ramps and correlated tripping across clusters.
- [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0025|¶25]] **The 2024 Virginia load loss and the survey:** About 60 data centers and roughly 1.5 GW dropped after a minor fault; generator [[Ride-Through|ride-through]] rules versus load tripping; NERC's survey found most transmission owners lack large-load criteria.
- [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0036|¶36]] **[[Inverter-Based Resource|Inverter-based resources]] and the 50.2 Hz lesson:** Both inverter-based generators and loads lack [[Inertia|inertia]]; Germany fixed synchronized solar trips by randomizing thresholds in software; early regional ride-through rules are inconsistent.
- [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0044|¶44]] **NERC's seven essential actions:** Data collection, stability studies, commissioning, protection, fault recording and soft ride-through coordination; responses due in August and standards expected around 2027 to 2028 via [[Federal Energy Regulatory Commission|FERC]].
- [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0072|¶72]] **Hyperscaler objections and engineering fixes:** The [[Data Center Coalition]] objected to [[Electric Reliability Council of Texas|ERCOT]]'s ride-through proposal on hardware damage; McCormick says ride-through is feasible but equipment qualification is the hurdle; software event counters and battery stress are the levers.
- [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0085|¶85]] **Behind-the-meter, [[Co-Location|co-location]] and fast response:** Hybrid behind-the-meter arrangements complicate the problem; co-location differs; gigawatt-scale ancillary services are judged unscalable; [[Service Reconnection|reconnection]] ramps are the mirror-image problem.
- [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0120|¶120]] **States, clustering and gas:** State bills focus on prices, environment and incentives rather than reliability; clustering conflicts with stability; hyperscalers chase gas for firm power while storage is pitched as an alternative.
- [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0141|¶141]] **Will requirements slow the buildout:** Bryan sees harder forecasting; McCormick calls compliance minor next to equipment and power shortages, though Carbon Direct doubts the outer load projections; data centers could become grid assets.

## Key Claims

- [[Data Center|Data center]] UPS systems sense grid voltage and frequency and, when they detect what planners consider minor fluctuations, disconnect and serve the load from backup within about 20 milliseconds. (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0007|Volts ¶7]]; mechanism, high confidence)
  > 20 milliseconds or something like that
- Correlated tripping does not require cloud coordination: facilities on the same grid sense the same disturbance and are programmed to respond the same way. (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0023|Volts ¶23]]; mechanism, high confidence)
  > They don’t need to be coordinated in the cloud.
- [[North American Electric Reliability Corporation|NERC]]'s [[NERC Level 3 Alert|Level 3 alert]] responds to gigawatt-plus load drops; [[Ancillary Service|ancillary service]] markets are designed more for generator loss than for sudden load loss. (Doug Bryan, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0016|Volts ¶16]]; mechanism, medium confidence)
  > gigawatt plus scale drops off the grid
- In summer 2024 in Virginia, a minor transmission equipment failure caused brief voltage dips that sent about 60 data centers, roughly 1.5 GW, to on-site generators, and [[PJM Interconnection|PJM]] and [[Dominion Energy|Dominion]] had to scale back power plant output. (Doug Bryan, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0025|Volts ¶25]]; fact, high confidence)
  > We’re talking 60 data centers, I think it was around one and a half gigawatts
- Generators must ride through voltage and frequency disturbances under a separate standard while large data centers trip at the first sign of trouble, creating an instantaneous generation-load imbalance; aligning [[Ride-Through|ride-through]] conditions is the core fix. (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0027|Volts ¶27]]; mechanism, high confidence)
  > The large data centers basically trip off at the first sign of trouble.
- A NERC survey after its earlier Level 2 recommendation found about 87% of transmission owners and distribution providers lack clear facility design, modeling and performance criteria for [[Large Load|large loads]] in their [[Interconnection|interconnection]] requirements. (Doug Bryan, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0029|Volts ¶29]]; number, medium confidence)
  > I think it was 87% of transmission owners and distribution providers
- Germany's 50.2 Hz problem arose because [[Behind-the-Meter Solar|rooftop solar]] inverters were all set to trip at exactly 50.2 Hz; it was solved with a software change that randomized the thresholds so the units no longer tripped in sync. (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0041|Volts ¶41]]; fact, high confidence)
  > reprogram those inverters to have a little bit of randomization on the exact number
- A few operators, including [[Southwest Power Pool]] and German and Finnish grid operators, have large-load voltage ride-through requirements, but they differ in ride-through and [[Service Reconnection|reconnection]] terms and follow no consolidated standard. (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0043|Volts ¶43]]; fact, medium confidence)
  > They’re not following a consolidated standard across the industry.
- NERC's seven essential actions start with planners defining the technical data they need from computational loads and requiring transmission owners to collect it as a condition of interconnection. (Doug Bryan, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0047|Volts ¶47]]; fact, high confidence)
  > require transmission owners to collect it as a condition of interconnection
- Unlike [[Electric Reliability Council of Texas|ERCOT]]'s ride-through proposal, which covers only new interconnections, the NERC alert applies to new and existing computational loads and broadens what counts as a change requiring review. (Doug Bryan, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0060|Volts ¶60]]; fact, medium confidence)
  > this is for both new and existing computational loads
- UPS logic can include incident counters that trip only after several disturbances in a short window, behavior that is hard to model without the vendor's specific logic and that can be changed by software update. (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0064|Volts ¶64]]; mechanism, high confidence)
  > I saw three, I saw four within two seconds. Now I’m out.
- NERC stopped short of mandating ride-through, asking only for coordination with [[Computational Load|computational load]] customers, because industry feasibility concerns remain and no central standard such as one from IEEE exists yet. (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0066|Volts ¶66]]; fact, high confidence)
  > That’s not where the language has landed.
- NERC alerts are voluntary guidance; NERC drafts reliability standards and submits them to [[Federal Energy Regulatory Commission|FERC]], and once FERC approves them they become mandatory with possible financial penalties. (Doug Bryan, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0069|Volts ¶69]]; mechanism, high confidence)
  > Once FERC approves a [[Mandatory Reliability Standard|NERC standard]], it becomes mandatory
- The [[Data Center Coalition]] filed formal objections to ERCOT's original large-[[Load Ride-Through|load ride-through]] proposal, centered on the risk of hardware damage. (Doug Bryan, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0073|Volts ¶73]]; fact, medium confidence)
  > it largely centered on the hardware damage argument
- Building UPS systems with wider tolerance bands is electrically feasible; the barrier is that they were designed to the conservative ITIC curve and hyperscalers lack qualified, available compliant devices. (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0076|Volts ¶76]]; opinion, medium confidence)
  > something called the ITIC curve, which specifies a conservative view about when to trip off
- Hybrid behind-the-meter arrangements, with [[Behind-the-Meter Generation|on-site generation]] plus a grid tie, reduce the grid draw but make the system more complex to balance than a grid-only or fully [[Off-Grid Data Center|islanded data center]]. (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0088|Volts ¶88]]; mechanism, medium confidence)
  > it makes it a more complex problem
- Standing up gigawatt-scale ancillary services to cover possible data center trips would be unscalable and wildly uneconomic, so the fix belongs in ride-through engineering at the facility. (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0110|Volts ¶110]]; opinion, medium confidence)
  > is probably the wrong direction. Unscalable.
- Synchronized reconnection after a trip is as dangerous as the trip itself; a maximum UPS [[Ramp Rate|ramp rate]] on return is one candidate fix, but no broadly accepted standard exists. (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0114|Volts ¶114]]; mechanism, high confidence)
  > that’s just as big of a problem as tripping off
- Voltage disturbances are local, while frequency disturbances affect the whole [[Balancing Authority|balancing area]], so geographic dispersion helps stability but conflicts with states' wish to cluster data centers for the tax base. (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0123|Volts ¶123]]; mechanism, medium confidence)
  > frequency disturbances affect the entire balancing area
- As of June 2026, gas entries into ERCOT's [[Interconnection Queue|interconnection queue]] were up 150%, while some renewables were withdrawing. (David Roberts, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0126|Volts ¶126]]; number, medium confidence)
  > the number of gas entries into the interconnection queue is up 150%
- Projections of new gas production run around 10 to 11 [[Billion Cubic Feet per Day|Bcf/d]], but pipeline and distribution infrastructure to deliver it may not exist, which may leave zombie or partially completed gas projects. (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0129|Volts ¶129]]; forecast, low confidence)
  > 10 or 11 BCF a day is what you’re seeing
- Data center large-load compliance is a minor lift next to shortages of switchgear, transformers and bulk power; it becomes a real headache only if a mandate arrives before a clear standard and compliant equipment. (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0147|Volts ¶147]]; opinion, medium confidence)
  > If the regulators get it wrong and get ahead of where feasible solutions are available
- Carbon Direct's analysis treats the outer data center load projections as far off base; even a 40% completion rate would be an enormous amount of load by historical standards. (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0153|Volts ¶153]]; opinion, medium confidence)
  > If it’s a 40% completion rate, that’s still an enormous amount of load
- Data center load can be forecast from hyperscaler capex announcements and SEC filings, GPU and chip shipment data, and the interconnection queue after a significant haircut. (Doug Bryan, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0144|Volts ¶144]]; mechanism, medium confidence)
  > you can look at the GPU and chip shipment data
- A data center campus with on-site generation, battery backup, controllable load and fast power electronics is almost a [[Virtual Power Plant|VPP]] and could support grid stability if its design basis changes. (Doug Bryan, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0158|Volts ¶158]]; opinion, medium confidence)
  > The stack there is almost a VPP.

## Numbers

| Metric | Value | Unit | As of | Region | Speaker | Source |
| --- | --- | --- | --- | --- | --- | --- |
| [[Uninterruptible Power Supply Transfer\|UPS transfer]] time from grid to backup | about 20 | milliseconds | 2026-06 | United States | Colin McCormick | [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0007\|Volts ¶7]] |
| Data centers that switched to [[Behind-the-Meter Generation\|on-site generation]] in the 2024 Virginia event | 60 | data centers | 2024 | Virginia ([[PJM Interconnection\|PJM]]/[[Dominion Energy\|Dominion]]) | Doug Bryan | [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0025\|Volts ¶25]] |
| Load lost in the 2024 Virginia event | about 1.5 | GW | 2024 | Virginia (PJM/Dominion) | Doug Bryan | [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0025\|Volts ¶25]] |
| Transmission owners and distribution providers lacking clear large-load design, modeling and performance criteria | 87 | percent | 2026-05 | North America ([[North American Electric Reliability Corporation\|NERC]]) | Doug Bryan | [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0029\|Volts ¶29]] |
| Number of NERC essential actions on computational loads | 7 | actions | 2026-05 | North America (NERC) | Doug Bryan | [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0047\|Volts ¶47]] |
| German inverter over-frequency trip threshold | 50.2 | Hz | about 2016 | Germany | Colin McCormick | [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0041\|Volts ¶41]] |
| Growth in gas entries into the [[Texas Interconnection\|ERCOT interconnection]] queue | 150 | percent | 2026-06 | [[Electric Reliability Council of Texas\|ERCOT]] | David Roberts | [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0126\|Volts ¶126]] |
| Projected new US gas production | 10 to 11 | [[Billion Cubic Feet per Day\|Bcf/d]] | 2026-06 | United States | Colin McCormick | [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0129\|Volts ¶129]] |
| Illustrative [[Data Center\|data center]] queue completion rate | 40 | percent | 2026-06 | United States | Colin McCormick | [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0153\|Volts ¶153]] |

## Mental Models

- **[[Ride-Through|Ride-through]] tolerance mismatch:** Reliability depends on generators and loads sharing compatible disturbance tolerances. When generators must ride through but loads trip at the first dip, any fault creates an instantaneous imbalance, so the fix is aligning load-side ride-through with generator rules rather than adding reserves. (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0027|Volts ¶27]])
- **Identical settings create synchronized failure:** Many devices with the same trip threshold act as one giant device on a shared grid. Randomizing or scattering thresholds by software, as Germany did for the 50.2 Hz problem, breaks the synchronization more cheaply than hardware changes. (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0041|Volts ¶41]])
- **Trip and reconnect are mirror images:** A load that returns all at once when its internal logic clears is as disruptive as one that leaves all at once, so ride-through rules need paired [[Service Reconnection|reconnection]] ramp limits. (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0114|Volts ¶114]])
- **Bicycle pedal analogy for frequency:** On a fixed-gear bike, lifting your feet lets the pedals spin faster, as frequency rises when load drops; putting your feet back without matching the pedals hurts, as unsynchronized reconnection jolts the grid. (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0160|Volts ¶160]])
- **Rank compliance burdens against binding constraints:** Judge whether a new requirement slows a buildout by comparing it with the constraints that already bind, such as switchgear, transformers and bulk power; a light requirement only binds if it arrives before compliant equipment. (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0147|Volts ¶147]])

## Predictions

- [ ] [[North American Electric Reliability Corporation|NERC]] reliability standards on computational loads that follow the [[NERC Level 3 Alert|Level 3 alert]] will realistically be in force around 2027 or 2028. **Deadline:** 2028. (Doug Bryan, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0067|Volts ¶67]])
  > 2027, 2028 is probably a realistic time frame
- [ ] Carbon Direct expects a majority of the data centers in [[Interconnection|interconnection]] queues will not be built. **Deadline:** 2030. (David Roberts, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0148|Volts ¶148]])
  > a majority of the data centers in the queue are probably not going to get built

## Disagreements

- **Whether [[Ride-Through|ride-through]] requirements risk damaging [[Data Center|data center]] hardware:** Ride-through is electrically feasible; the real barrier is qualified, available UPS equipment. Against: The [[Data Center Coalition]], which objected to [[Electric Reliability Council of Texas|ERCOT]]'s original ride-through proposal on hardware damage grounds (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0076|Volts ¶76]])
- **Whether more batteries in [[Ancillary Service|ancillary service]] markets can cover gigawatt load trips:** Gigawatt-scale fast ancillary services to guard against load trips would be unscalable and wildly uneconomic; fix ride-through at the facility instead. Against: David Roberts's suggestion that booming ancillary service volume makes more batteries the answer (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0110|Volts ¶110]])
- **Whether on-site gas frees hyperscalers from grid [[Frequency Regulation|regulation]]:** Escaping regulation is a mirage because on-site gas still needs pipeline permitting and construction. Against: David Roberts's suggestion that own generation frees data centers from grid rules (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0133|Volts ¶133]])
- **Whether gas offers firmness that storage cannot:** Dispatchable storage is operationally as firm as gas; the preference for gas or nuclear is partly cultural. Against: Hyperscalers who treat gas firmness as unique (David Roberts, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0137|Volts ¶137]])
- **Whether new reliability requirements will slow the data center rush:** The incremental effort is minuscule next to switchgear, transformer and power shortages, unless a mandate precedes compliant equipment. Against: David Roberts and Doug Bryan, who expect added obligations to slow [[Interconnection|interconnection]] and complicate forecasts (Colin McCormick, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0145|Volts ¶145]])

## Concepts

- [[Computational Load]]
- [[Large Load Loss Event]]
- [[Uninterruptible Power Supply Transfer]]
- [[Load Ride-Through]]
- [[Ride-Through]]
- [[NERC Level 3 Alert]]
- [[Mandatory Reliability Standard]]
- [[July 2024 Data Center Load Loss]]
- [[Inertia]]
- [[Inverter-Based Resource]]
- [[Grid-Forming Inverter]]
- [[Ancillary Service]]
- [[Ancillary Service Saturation]]
- [[Ramp Rate]]
- [[Large Load Interconnection]]
- [[Behind-the-Meter Generation]]
- [[Behind-the-Meter Gas Generation]]
- [[Co-Location]]
- [[Demand Response]]
- [[Load Flexibility]]
- [[Flexible Data Center]]
- [[Interconnection Queue]]
- [[Long-Term Load Forecast]]
- [[Long-Duration Energy Storage]]
- [[Virtual Power Plant]]
- [[Data Center]]

## Entities

- [[North American Electric Reliability Corporation]] (agency)
- [[Federal Energy Regulatory Commission]] (agency)
- [[PJM Interconnection]] (market)
- [[Electric Reliability Council of Texas]] (market)
- [[Southwest Power Pool]] (market)
- [[Dominion Energy]] (company)
- Carbon Direct (company)
- [[Data Center Coalition]] (organization)
- NERC [[Large Load|Large Loads]] Working Group (organization)
- [[Electric Power Research Institute]] (organization)
- Fingrid (company)
- [[Form Energy]] (company)
- [[July 2024 Data Center Load Loss]] (event)
- Colin McCormick (person)
- Doug Bryan (person)

## Referenced Sources

- [[NERC Level 3 Alert|NERC Level 3 alert]] on computational loads with seven essential actions, [[North American Electric Reliability Corporation|NERC]] (report, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0002|Volts ¶2]])
- NERC Level 3 alert on [[Inverter-Based Resource|inverter-based resources]], NERC (report, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0036|Volts ¶36]])
- Large-load reliability guideline including load forecasting playbook, NERC [[Large Load|Large Loads]] Working Group (report, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0071|Volts ¶71]])
- [[Electric Reliability Council of Texas|ERCOT]] large-[[Load Ride-Through|load ride-through]] proposal, ERCOT (other, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0073|Volts ¶73]])
- [[Electric Power Research Institute|EPRI]] DCFlex initiative, EPRI (other, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0102|Volts ¶102]])
- Carbon Direct white paper on data centers in [[Interconnection|interconnection]] queues, Carbon Direct (report, [[Volts 2026-06-10 Why is NERC so worried about data centers (Transcript)#^p0148|Volts ¶148]])

## Open Questions

- How large an incremental change at a phased [[Data Center|data center]] should trigger recommissioning under [[North American Electric Reliability Corporation|NERC]]'s broadened definition of a change?
- What consolidated [[Ride-Through|ride-through]] and [[Service Reconnection|reconnection]] standard, from IEEE or elsewhere, will [[Large Load|large loads]] converge on, and when will qualified compliant UPS equipment be available?
- What maximum reconnection [[Ramp Rate|ramp rate]] keeps a gigawatt of returning load from recreating the trip problem?
- Will hybrid [[Behind-the-Meter Generation|behind-the-meter generation]] with a grid tie make correlated load trips worse or better in practice?
- Will any state regulator use siting levers to disperse data center clusters for stability, given the pull to cluster for tax base?
- How many queued gas projects for data centers become zombie or partially completed projects?
