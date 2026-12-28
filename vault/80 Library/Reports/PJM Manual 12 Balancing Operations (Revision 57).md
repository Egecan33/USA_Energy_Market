---
type: report
title: PJM Manual 12 Balancing Operations (Revision 57)
publisher: PJM Interconnection
year: 2026
url: https://www.pjm.com/library/manuals
importance: core
fulltext: true
pillars:
- grid-fundamentals
- regional-markets
- reliability-resilience
- wholesale-design
tags:
- pillar/grid-fundamentals
- pillar/regional-markets
- pillar/reliability-resilience
- pillar/wholesale-design
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[PJM Interconnection]] (2026). *PJM Manual 12: Balancing Operations (Revision 57)*.

[Source](https://www.pjm.com/library/manuals)

## Summary

Manual 12, revision 57, effective April 22, 2026, tells [[PJM Interconnection|PJM]] dispatchers and members how to run the system in the current hour. This revision came out of a periodic review and mostly corrects and updates text, including the steps for loading [[Synchronized Reserve|synchronized reserve]].

The manual starts with balance. [[Area Control Error]] (ACE) compares actual with scheduled interchange, plus a frequency term. PJM filters ACE into a single [[Frequency Regulation|regulation]] [[Signal Energy|signal]], and each resource that follows it is scored on accuracy. Energy, reserves and regulation are jointly optimized every five minutes, and operators may add a megawatt bias when forecasts are off. After a sudden loss of generation, dispatchers can call on synchronized reserve, typically all of it. For a reportable event ACE has to recover within 15 minutes.

[[Black Start Service|Black start]] has its own detailed rules: what counts as fuel assured, how long owners are committed, how units are tested and when they lose revenue.

For transmission, the manual sets an order. Dispatchers use measures that cost little or nothing first, then redispatch generation by its dollar-per-megawatt effect on the constraint, and only then emergency steps. Above the [[Firm Load Shed|load dump]] rating there are at most five minutes to relieve an overload before a load dump is ordered. Facilities outside the market are handled separately and cannot set the [[Locational Marginal Pricing|Locational Marginal Price]].

The last attachment covers generators whose output is moved electronically into or out of PJM, either as a pseudo-tie or as a dynamic schedule. The manual gives rules, not performance results.

## Question

How do [[PJM Interconnection|PJM]] dispatchers and members keep generation, load, reserves and transmission flows within limits in real time, and what must each side do?

## Method

An operating manual, not a study. [[PJM Interconnection|PJM]]'s Dispatch department sets out procedures, thresholds, formulas and member duties, citing [[North American Electric Reliability Corporation|NERC]] standards and other PJM manuals. It holds no performance or market results. All 131 pages were read, including the attachments and the [[Data Vintage|revision history]]. Several exhibits are images and did not survive text extraction.

## Findings

- [[PJM Interconnection|PJM]]'s [[Area Control Error]], in megawatts, is (actual [[Total Interchange|net interchange]] - scheduled net interchange) - 10 x B x (actual frequency - scheduled frequency) - meter error correction. B is the [[Frequency Bias|frequency bias setting]] in MW per 0.1 Hz, and the factor 10 converts it to MW per Hz. PJM describes positive ACE as overgeneration and negative ACE as undergeneration. (p. 19)
  > ACE = ([[Nuclear Innovation Alliance|NIA]] − NIS) − 10B(FA − FS) − IME
- PJM must meet three control performance tests set by [[North American Electric Reliability Corporation|NERC]] standards: CPS1 compliance of 100 percent, ACE outside its [[Balancing Authority ACE Limit]] for no more than 30 consecutive clock minutes, and recovery from every reportable disturbance within 15 minutes. (p. 21)
  > Each [[Balancing Authority]] must achieve CPS1 compliance of 100 percent and not exceed 30 consecutive BAAL clock minutes.
- PJM's real-time software jointly optimizes energy, reserves and [[Frequency Regulation|regulation]] every five minutes at three horizons. The [[Ancillary Service]] Optimizer commits regulation for the next half hour and inflexible reserves for the next operating hour. RT [[Security-Constrained Economic Dispatch|SCED]] sends energy basepoints and reserve commitments, and determines reserve shortages. IT SCED looks one to two hours ahead, recommends commitments and runs the [[Three Pivotal Supplier Test]] for energy. (p. 24)
  > The applications jointly optimize the products on a 5-minute basis to ensure that all system requirements are met using the least cost resource set.
- PJM operators may have to adjust RT SCED cases with a load bias, a megawatt value spread across the entire [[Regional Transmission Organization|RTO]]. The manual says it compensates for errors in the load, wind and solar, and interchange forecasts, for deviations in generator parameters, and can also cover lost data and emergencies. It gives no limit or formula for the size of the bias. (p. 25)
  > The bias is entered as a MW value and is distributed across the entire RTO.
- PJM now sends one regulation [[Signal Energy|signal]], RegA, a low-pass filter of ACE, on a two-second scan. Revision 56, dated October 1, 2025, removed the references to two signal types and to RegD, dropped the accuracy, delay and precision components of the old score, and cut the certification tests for new resources from three to two. (p. 22)
  > PJM calculates one Regulation signal, as shown by the PJM Regulation Signal Exhibit.
- PJM scores regulation resources as 1 minus the average error over the interval's ten-second samples. As far as the scrambled formula can be read, the error is the absolute gap between response and signal, divided by half the interval's average absolute signal plus half the assigned regulation. A ten-second delay is allowed for signal travel. (p. 50)
  > The [[Regulation Performance Score|performance score]] allows a 10 second latency for signal propagation delay for regulating resources.
- A PJM regulation resource needs a range of at least twice its assigned megawatts and must reach its bid capability within five minutes. It is certified after two consecutive 40-minute tests scored at 75 percent or better. It loses the right to offer when its historic score, a rolling average over the last 200 intervals, falls below 40 percent, and one successful certification test brings it back. (p. 48)
  > When the historical performance score falls below 40 percent, PJM will notify the resource owner and the resource will no longer be eligible to offer into the Regulation market.
- PJM assigns regulation in order of total cost, which includes real-time opportunity cost and the offer price. Load-serving entities owe a share based on their share of total load. If all available regulation is assigned and the requirement is still not met, the dispatcher runs the system short and logs it. (p. 43)
  > PJM dispatcher operates the system without the required amount of Regulation, logging such events.
- After a sudden loss, PJM dispatchers implement 100 percent of [[Synchronized Reserve|synchronized reserve]] and/or quick start reserves if regulation and economic generation cannot recover ACE in time. The start signal goes out by data link, followed by an ALL-CALL message naming the percentage to load: 25, 50, 75 or, typically, 100. Owners that respond load without regard to price. (p. 35)
  > Implement 100 percent Synchronized Reserve and/or Quick Start Reserves if there is insufficient regulation and economic generation to recover the ACE within DCS
- PJM must return ACE to zero, or to its earlier level if it was already negative, within 15 minutes of the start of a reportable disturbance, and then fully restore synchronized reserve within 90 minutes. Contingency losses count for reporting from the lesser of 900 MW or 80 percent of the [[Most Severe Single Contingency|most severe single contingency]]. The rule covers [[Loss of Supply|loss of supply]], not loss of load. (p. 90)
  > Subsequently, PJM must fully restore the Synchronized Reserve within 90 minutes.
- PJM restores reserves in order: synchronized first, then primary, then [[Operating Reserve|operating reserve]]. The last step is discretionary. Based on best judgment, the dispatcher may replace all, some or none of the operating reserve during the operating day. (p. 38)
  > The PJM dispatcher may choose to replenish all, some, or none of the Operating Reserve during the operating day.
- PJM and the [[Northeast Power Coordinating Council|NPCC]] areas can jointly activate part of their ten-minute reserves after losses of 500 MW or more (300 MW for the Maritimes), among other triggers. NYISO coordinates and assigns PJM its share. Help normally lasts 10 minutes and no longer than 30, and no energy payback is currently required. (p. 37)
  > Currently, payback MWh are not required for NPCC Simultaneous Activation of Reserves Events.
- PJM scores generators on [[Primary Frequency Response|primary frequency response]] in events where frequency leaves the +/-40 mHz deadband for 60 continuous seconds and reaches +/-53 mHz. An average of 50 percent or more of expected response counts as responsive, over a 12-month window with at least three events. Nuclear units, offline units, units without [[System Headroom|headroom]], units on regulation and units with a governor outage ticket are excluded. (p. 32)
  > A 50 percent or greater average performance will be considered frequency responsive.
- A PJM fuel assured [[Black Start Service|black start]] unit must be able to run 16 hours or more at full load. It qualifies through 16 hours of fuel stored on site, independent operation on two or more [[Interstate Natural Gas Pipeline|interstate pipelines]], a direct link to a gas [[Gathering System|gathering system]], or, for intermittent and hybrid resources, a PJM evaluation showing 16 hours of full load operation with 90 percent confidence. (p. 54)
  > either stores at least 16 hours of fuel on site, can operate independently on 2 or more interstate pipelines, is directly connected to a natural gas gathering system
- Each PJM transmission zone with a critical load requirement generally needs enough critical black start to serve that load plus a 10 percent margin, and at least two critical units. Every zone also needs at least one fuel assured unit or two others on different pipelines, and no gas unit without fuel assurance whose loss would add 10 hours or more to restoration. Exceptions are heard case by case and must be approved by PJM. (p. 55)
  > there must be sufficient critical black start to serve critical load (plus a 10 percent margin) and a minimum of two critical Black Start Units for each transmission zone that has a critical load requirement
- A PJM black start unit needs a successful test within the last 13 months to collect monthly revenue. After a failed test it has a 10-day grace period to retest; beyond that it forfeits revenue from the first day of the month of the failure until the month after it passes. If it is not repaired within 90 days it stops qualifying, unless PJM extends the period, to one year at most. Fuel assured units also lose revenue for months in which their fuel or other consumables fall short, with exceptions for approved regulatory outages and for operation during a [[Performance Assessment Interval|PAI]] (performance assessment interval). (p. 63)
  > To collect monthly black start revenues, a unit compensated under Black Start Service must have a successful black start test on record with PJM within the last 13 months.
- PJM black start units on the base [[Transmission Formula Rate|formula rate]] commit for at least two years, after which either side can end the service with one year's notice. Units that entered service or added capital costs under a capital recovery rate on or after June 6, 2021 are committed for the recovery period plus the remaining life of the black start equipment, with early exit only for listed reasons and with consent. (p. 57)
  > has a commitment to provide Black Start Service for the capital recovery period plus the remaining life of the Black Start equipment
- PJM uses all available non-cost measures before redispatch: phase angle regulators, transformer taps, reactive adjustments, switching, and curtailing transactions not willing to pay [[Transmission Congestion|congestion]]. For contingencies it then starts redispatch if controlling actions generally have more than a 5 percent effect on the overloaded facility. Wind and solar are redispatched like other generation, though PJM assumes they already run at maximum and cannot be moved up. RT SCED usually holds the facility to 95 to 100 percent of its rating. (p. 82)
  > PJM dispatch utilizes all available non-cost measures prior to generation re-dispatch.
- PJM ranks units for constraint control by dollars per megawatt of effect: (current dispatch rate - unit bid) / the unit's generation [[Power Transfer Distribution Factor|shift factor]] on the constraint. The objective is to minimize this value. A unit that submits no bid is assumed to bid zero. (p. 84)
  > The cost-effective re-dispatch ($/MW effect) objective is to minimize the function [(Current Dispatch Rate – Unit Bid) ÷ Unit Generation Shift Factor)].
- When a PJM facility is loaded above its short-term emergency rating but below its [[Firm Load Shed|load dump]] rating (generally 115 percent of the short-term rating), dispatchers have at most 15 minutes to bring it down before ordering a load dump. Above the load dump rating the limit is five minutes. (p. 76)
  > has up to a maximum of five minutes to analyze and relieve the overload. If not reduced to equal to or below the STE rating at the end of five minutes, the PJM dispatcher orders a load dump
- Some [[Bulk Electric System|bulk electric system]] facilities that PJM monitors are not market facilities. PJM redispatches generation for them manually at the transmission owner's request, caps the generators' offers and does not let them set [[Locational Marginal Pricing|LMP]]. If post-contingency flow exceeds the load dump limit, the owner's option no longer applies and PJM directs the redispatch. (p. 87)
  > The effective generation will be offer-capped, but not permitted to set LMP since the facility is not a Market facility.
- An outside generator can move its output into PJM as a pseudo-tie or as a dynamic schedule. A pseudo-tie counts as actual interchange, gets a nodal price and can provide reserves and regulation if it qualifies, but takes 12 to 30 months to implement at the owner's cost. A dynamic schedule counts as scheduled interchange, takes 3 to 6 months, gets interface pricing only and cannot provide ancillary services. (p. 94)
  > The major difference between a Dynamic Schedule and a Pseudo-Tie is how they are incorporated within a Balancing Authority’s ACE calculation.
- External [[Capacity Performance]] Resources must be pseudo-tied into PJM by the start of the [[Delivery Year|delivery year]]. Approval requires, among other tests, an equivalent [[Impedance|impedance]] of no more than 0.065 plus one adjacent bus, neighboring models that agree within 2 percent on flowgate shift factors, and a flexible internal PJM generator with at least a 1.5 percent effect on each eligible coordinated flowgate. (p. 98)
  > Any deviation of more than ± 2 percent will cause the requested Pseudo-Tie to fail the 2 Percent Modeling Accuracy Test.
- In a capacity emergency, a neighboring balancing authority can ask that the non-capacity part of a dynamic transfer into PJM be cut to zero, but only after declaring NERC [[Energy Emergency Alert]] Level 2. It cannot reduce transfers that carry a PJM capacity obligation, and can only ask to buy emergency energy instead. (p. 106)
  > Dynamic Transfers with [[Reliability Pricing Model|RPM]] Capacity obligations cannot be reduced by the Native Balancing Authority due to a capacity emergency in the Native BA.

## Mental Models

- **Free fixes, then money, then load:** Constraint control follows a ladder. Dispatchers first use equipment settings, switching and curtailment of transactions that will not pay [[Transmission Congestion|congestion]]. Next they redispatch generation at a cost. Emergency procedures and [[Firm Load Shed|load dump]] come last. The rung in use says how tight a constraint is (the last sentence is the miner's inference).
- **The worse the overload, the shorter the clock:** The manual ties time to severity. A thermal overload between the short-term emergency and load dump ratings has 15 minutes, one above the load dump rating has five. Transfers above a reactive limit after a contingency have 30 minutes while other effective actions remain, after which the steps go up to and include load dumping. If voltage is deteriorating and the system could not withstand the contingency, load dump is ordered without that wait.
- **Balancing by layers of speed:** [[Primary Frequency Response|Primary frequency response]] is automatic and starts within seconds without a central [[Signal Energy|signal]]. [[Frequency Regulation|Regulation]] follows a two-second signal. [[Security-Constrained Economic Dispatch|Economic dispatch]] resets basepoints about every five minutes. [[Synchronized Reserve|Synchronized reserve]] is called after a sudden loss. Miner's arrangement of rules the manual gives in separate sections.
- **[[PJM Interconnection|PJM]] directs, owners act:** The manual says PJM has no direct means of controlling the generation, transmission or distribution system. It sends signals, basepoints and calls; member companies move the equipment. That is why scores, tests, telemetry and notice periods take up so much of the rulebook (this last point is the miner's inference).

## Limitations

- This is a rulebook. It gives no data on how often reserves are loaded, how large operator bias is, how resources score, or how often constraints reach [[Firm Load Shed|load dump]], so it cannot show how well the rules work.
- The [[Frequency Regulation|regulation]] requirement in megawatts is not in the manual, which points to a table on pjm.com. Reserve requirements [[And Pricing|and pricing]] rules sit in Manuals 10 and 11, [[Black Start Service|black start]] procurement and pay in Manuals 14D and 27, and emergency procedures in Manual 13.
- Coordination with [[Midcontinent Independent System Operator|MISO]] is only named in a list of [[PJM Interconnection|PJM]]'s responsibilities (page 11). The manual does not explain the PJM/MISO [[Transmission Congestion|congestion]] management procedure.
- Exhibits that exist only as images are missing from the text, among them the [[Area Control Error|ACE]] block diagram, the regulation and dispatch [[Signal Energy|signal]] diagrams, the instantaneous reserve check definitions and sample, the disturbance recovery formula and the [[Primary Frequency Response|primary frequency response]] formulas.
- The [[Regulation Performance Score|performance score]] formula on page 50 is scrambled in the extracted text, so the finding gives a best reading of it.
- The proxy formula for historic regulation scores on page 49 divides by 100 although its weights are said to add up to 200. Check it before using it.
- The dynamic transfer table on page 109 still lists a sunset date of June 1, 2020 for dynamically scheduled capacity, and some internal section references are out of date.
- The manual makes no special distinction between price and cost, so cost in it can mean an offer price.
- Rules on time error correction, inadvertent interchange, voltage control, instantaneous reserve checks, modeling differences and partial-unit transfers were read but are not turned into findings.

## Implications

- A real-time price or reserve analysis for [[PJM Interconnection|PJM]] should allow for operator bias, which moves the dispatch solution without any change in actual load.
- Generation committed for non-market facilities cannot set [[Locational Marginal Pricing|LMP]], so prices will not show those constraints.
- [[Frequency Regulation|Regulation]] performance histories from before October 2025 were built on a different score and two signals, so they should not be joined to later data without an adjustment (miner's inference from the [[Data Vintage|revision history]]).
- An external generator that wants to sell PJM capacity has to plan for the pseudo-tie lead time: documents are due at least 1.5 to 3 years before the [[Delivery Year|delivery year]].
- [[Black Start Service|Black start]] owners carry a testing and fuel inventory risk: a missed test window or a fuel shortfall can stop monthly revenue.

## Concepts

- [[Area Control Error]]
- [[Automatic Generation Control]]
- [[Balancing Authority]]
- [[Balancing Authority ACE Limit]]
- [[Frequency Bias]]
- [[Frequency Regulation]]
- [[Regulation Performance Score]]
- [[Primary Frequency Response]]
- [[Synchronized Reserve]]
- [[Non-Synchronized Reserve]]
- [[Primary Reserve]]
- [[Operating Reserve]]
- [[Contingency Reserve]]
- [[Most Severe Single Contingency]]
- [[Security-Constrained Economic Dispatch]]
- [[Co-Optimization]]
- [[Black Start Service]]
- Fuel Assured Black Start Unit
- [[Transmission Congestion]]
- [[Power Transfer Distribution Factor]]
- [[Thermal Limit]]
- [[Reactive Transfer Interface]]
- [[Firm Load Shed]]
- [[Manual Load Dump Action]]
- [[Locational Marginal Pricing]]
- [[Offer Capping]]
- Pseudo-Tie
- Dynamic Schedule
- Dispatch Load Bias
- [[Market-to-Market Coordination]]
