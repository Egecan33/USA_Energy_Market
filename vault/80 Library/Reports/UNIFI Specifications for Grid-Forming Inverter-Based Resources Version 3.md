---
type: report
title: UNIFI Specifications for Grid-Forming Inverter-Based Resources Version 3
publisher: UNIFI Consortium
year: 2026
url: https://unificonsortium.org/resources/
importance: recent
fulltext: true
pillars:
- grid-fundamentals
- generation
- reliability-resilience
tags:
- pillar/grid-fundamentals
- pillar/generation
- pillar/reliability-resilience
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

UNIFI Consortium (2026). *UNIFI Specifications for Grid-Forming [[Inverter-Based Resource|Inverter-Based Resources]]: Version 3*.

[Source](https://unificonsortium.org/resources/)

## Summary

The UNIFI Consortium, co-led by the [[National Laboratory of the Rockies]], UT Austin and [[Electric Power Research Institute|EPRI]] and funded by the [[US Department of Energy]], sets out what an inverter must do to count as grid-forming ([[Grid-Forming Inverter|GFM]]). It argues that each manufacturer may hold a slightly different idea of GFM, that responses to the same grid event can therefore vary, and that common performance specifications would help avoid the problems seen with existing inverter technology.

It adopts [[North American Electric Reliability Corporation|NERC]]'s definition: the inverter holds an internal voltage phasor constant or nearly constant in the first cycles after a disturbance, where a conventional grid-following ([[Grid-Following Inverter|GFL]]) inverter holds its current. Because newer GFL plants can also respond quickly, it recommends judging plants by performance rather than by label.

Four tiers build on each other. Tier 1 supports voltage only. Tier 2 adds brief frequency support. Tier 3 adds sustained support and islanded operation, with a GFM battery as the example. Tier 4 adds [[Black Start Service|black start]]. The document specifies capability and not how a plant is operated, so [[System Headroom|headroom]] is left to operators and markets.

Section 5 gives simulation tests on a validated electromagnetic transient model, covering weak grids, unbalance, frequency change, phase jumps, voltage steps and loss of the grid. They are written for Tier 3 and 4 units only, because UNIFI has limited experience with non-battery GFM and sees no industry consensus on criteria for the other tiers. The fault test has no pass-fail criteria, and there is no black start test.

Section 6 and Appendix A add frequency-domain specifications for all tiers. The document calls them recommended normative requirements in one place and informational in another, and asks industry for feedback.

## Question

What functional requirements and tests should an [[Inverter-Based Resource|inverter-based resource]] meet to be treated as grid-forming, whatever its vendor, size or energy source?

## Method

A consensus specification drafted by a working group of national laboratories, universities, [[Electric Power Research Institute|EPRI]], [[Energy Systems Integration Group|ESIG]], utilities, [[ISO New England|ISO-NE]] and equipment makers. It combines functional requirements with comments, time-domain simulation tests mostly derived from tests already used by industry (starting with [[Hawaiian Electric Industries|Hawaiian Electric]]), and frequency-domain criteria based on UNIFI's dynamic droop work and a 2025 ESIG report. It reports no field data and no pass rates for real products. All 66 pages were read; formulas in the frequency-domain tables extract poorly.

## Findings

- UNIFI follows [[North American Electric Reliability Corporation|NERC]]'s definition of grid-forming control: it maintains an internal voltage phasor (voltage magnitude and angle) that is constant or nearly constant in the sub-transient to transient time frame. The document describes the sub-transient period as the first two to five cycles after a disturbance and treats these time frames as general descriptions, not hard limits. (p. 11)
  > constant or nearly constant in the sub-transient to transient time frame
- Right after a disturbance (roughly 0 to 5 cycles) within the normal voltage range, a conventional [[Grid-Following Inverter|grid-following inverter]] tries to hold its output current, while a [[Grid-Forming Inverter|grid-forming inverter]] tries to hold voltage magnitude and phase angle and lets its active and [[Reactive Power|reactive power]] change. (p. 11)
  > control objective is to maintain its output current
- UNIFI says the line between grid-following and grid-forming can become blurred, because newer grid-following plants can give fast frequency and voltage response within the sub-transient time frame. It therefore recommends using performance specifications and functional requirements to set what a plant must do. (p. 12)
  > the demarcation line between GFL and GFM can become blurred
- The document proposes four tiers, each building on the one below. Tier 1 supports voltage magnitude only (example: GFM STATCOM). Tier 2 adds limited [[Real Power|active power]] and frequency support with minimum islanding capability (E-STATCOM, GFM wind, GFM PV). Tier 3 adds full active power and frequency support and extended islanding (GFM battery). Tier 4 adds [[Black Start Service|black start]]. (p. 12)
  > proposes four tiers of GFM device capability
- The specification covers capability, not use. A Tier 3 device that sometimes runs without active power [[System Headroom|headroom]] stays Tier 3, although its grid-forming performance may be limited at those times. Keeping headroom is the operator's task and outside the document's scope. (p. 14)
  > an operator would need to maintain headroom to ensure a GFM Tier 3 device can meet
- Standards written for grid-following plants, such as IEEE 2800-2022 and IEEE 1547-2018, generally also apply to grid-forming plants, but UNIFI says exceptions may be warranted until they are updated. Its example is that a grid-forming plant puts voltage response first and so may not control power as quickly. (p. 14)
  > exceptions may be warranted until these standards can be updated
- During a major grid event UNIFI recommends three priorities in order: self-protection of the equipment, then system-wide stability, then return to the desired power setpoints. The unit should keep its grid-forming behavior through the event as long as it has not reached an equipment limit. (p. 22)
  > Self-protection: The GFM [[Inverter-Based Resource|IBR]] should be allowed to prevent its current, active power
- UNIFI expects gains in system strength from grid-forming plants to come within equipment limits and says they may not involve current above rated capability. It ties the improvement to how the plant's current or power responds to small changes in voltage magnitude, angle or frequency, which can depend on software, control design and tuning. (p. 21)
  > may not entail injection of current beyond GFM IBRs’ rated capability
- The conformity tests are written for Tier 3 and Tier 4 units only. The stated reason is that UNIFI has limited experience with grid-forming resources other than batteries, so there is no industry consensus yet on quantitative criteria for the other tiers. Some tests may be usable for Tiers 1 and 2, directly or with modifications, but the document leaves that out of its scope. (p. 29)
  > limited UNIFI experience exists with non-[[Battery Energy Storage System|BESS]] GFM IBRs
- The tests are simulations that rely on an electromagnetic transient (EMT) model assumed to be already validated against hardware. To count as grid-forming, the unit must pass all tests with the same control settings, parameters and firmware, yet the document also says that failing one test by a small margin may not be grounds for excluding a technology that performs well in its intended use, and that existing synchronous machines may not pass all of them. (p. 31)
  > shall pass all tests using the same control settings, parameters, and firmware
- The weak-grid test steps the short circuit ratio down from 10 to 5, 3, 1.5 and 1.2, with a four-cycle three-phase fault before each step, and then repeats with a six-cycle two-phase-to-ground fault. The unit may not trip, and outside the fault periods neither active power nor voltage may stay below 0.95 [[Per-Unit Voltage|per unit]] for more than one second. (p. 32)
  > stepping [[Selective Catalytic Reduction|SCR]] down 3, 1.5, and 1.2
- The frequency test turns energy delivered into an equivalent [[Inertia|inertia]] figure: H = fn x (E1 - E0). fn is the [[Grid Frequency|nominal frequency]] (50 or 60 Hz), E1 the active energy injected in the first 500 ms of a 1 Hz per second frequency drop, and E0 the energy in the 500 ms before it, both per unit of rated active power. H must exceed 2.5 seconds. The test starts from zero active power at a short circuit ratio of 3. (p. 35)
  > H shall be greater than 2.5 seconds
- In the phase jump test, a 10 degree step must change the unit's active power by at least 0.2 per unit in the opposing direction, unless its current or power limit binds. At least 90% of that change must come within the first line cycle, and it must last at least three cycles. For 25 degree steps the criterion is only that oscillations are damped. (p. 36)
  > shall change by at least 0.2 p.u. in the direction that opposes the phase jump
- In the loss-of-grid test, two identical units must together pick up 90% of the active and reactive load deficit, calculated at 0.8 per unit voltage, within one cycle, without being told that the grid switch has opened. Voltage and frequency must settle within 5 seconds inside their continuous operating regions. UNIFI says the numbers exist to confirm voltage-source behavior and are not based on any particular system's needs. (p. 38)
  > within 1 cycle or less
- The fault test only records behavior and has no pass-fail criteria. UNIFI does not recommend prescriptive fault current requirements until industry has more experience. (p. 33)
  > performance requirements are not recommended until industry gains more experience
- Suggested frequency-scan metrics for voltage source behavior include a reactive power response above 0.5 per unit per unit of voltage change between 4 and 40 Hz, and an equivalent inductance no higher than 0.75 per unit. The document equates the latter to the grid strength of a system with a short circuit ratio of 1.33 in the short time frame. It says these examples are deliberately undemanding and should be adapted to each system. (p. 47)
  > short time frame as provided by a grid with an SCR of 1.33
- Appendix A treats droop as a function of frequency. In its simulated example, grid-forming and grid-following [[Governor Droop|droop control]] respond identically to a 0.1 Hz power oscillation, but at 30 Hz the grid-following unit shows large frequency deviations and the grid-forming unit small ones. (p. 55)
  > the GFM IBR exhibits small frequency deviations, i.e., stiffly controls frequency as desired
- UNIFI says black start from grid-forming plants may be essential in grids with high inverter shares, because synchronous machines may no longer provide it. Not every such plant is expected to offer it, since it may need extra hardware and design at added cost. Inrush current is harder for inverters because their overcurrent capability is lower. (p. 26)
  > may be essential in high IBR penetration grids since the black start capability may no longer be provided by synchronous machines

## Mental Models

- **Hold the voltage or hold the current:** Ask what the inverter tries to keep fixed in the first few cycles after a disturbance. A conventional grid-following unit keeps its current and lets voltage move. A grid-forming unit keeps its voltage magnitude and angle and lets its power move. On longer time scales both adjust to setpoints, so the difference shows only in the short window.
- **Capability is not utilization:** A device's tier is a property of the device. Whether the service is there at a given moment depends on [[System Headroom|headroom]] in power, energy and current, which operation decides. Two plants with the same tier can therefore perform differently on the same day.
- **Tiers follow the energy behind the inverter:** Voltage support needs no significant energy storage, so it is asked of every tier. Brief frequency support can come from a few seconds of storage, sustained droop from a battery or a synchronous generator, and [[Black Start Service|black start]] may need extra hardware and design. The document says the [[Real Power|active power]] requirements depend significantly on the resource and its energy storage.
- **Characterize the effect on the grid, not only the response to an event:** Passing an event test shows how a unit reacts to that event. UNIFI calls this a necessary condition at most, and argues that frequency-dependent droop describes the unit's impact on the network and so can support general rules for stability and interoperability.

## Limitations

- The document is a voluntary specification from a consortium, not a binding standard. The working group includes makers of the equipment it covers, among them GE, [[Siemens Energy]], [[Hitachi Energy]], SMA, Enphase and [[Engineering Procurement and Construction Contract|EPC]] Power.
- It contains no field results, no product test results, no costs and no market design. It cannot show how many commercial products would pass.
- The time-domain tests cover individual Tier 3 and 4 units. Plant-level testing, hybrid plants that mix grid-forming and grid-following units, site-specific performance and [[Black Start Service|black start]] are outside their scope.
- The status of the frequency-domain part is not consistent in the text: page 13 calls it recommended normative requirements, while page 30 says the tests are for information and not currently for conformity assessment.
- The dynamic droop specifications focus on resources connected to the bulk system; other criteria may be needed for distribution and [[Microgrid|microgrid]] uses (page 44).
- The weak-grid procedure says to repeat the step four times but lists three further ratios (3, 1.5 and 1.2). The load deficit formula on page 38 extracts as 0.82·0.9·(P3-P1-P2), which may be a lost exponent on 0.8. Check both against the PDF.
- Symbols and formulas in Tables 5 to 7 extract badly, so their detailed bounds are not reproduced here.

## Implications

- In a procurement or [[Interconnection|interconnection]] document, name the tier and the tests required. The word grid-forming alone does not say whether frequency support, islanding or [[Black Start Service|black start]] is included.
- If grid-forming service must be available at a given moment, a [[System Headroom|headroom]] requirement or payment has to sit in operating rules or contracts, because this specification leaves it out.
- Claims that solar, wind or STATCOM products are grid-forming cannot be checked against agreed time-domain pass-fail criteria in this version. The frequency-domain values cover all tiers but are, for now, offered for information and feedback.
- UNIFI says versions of [[North American Electric Reliability Corporation|NERC]]'s grid-forming battery specification, which used part of [[Hawaiian Electric Industries|Hawaiian Electric]]'s test, are in use or proposed by AEMO, [[Electric Reliability Council of Texas|ERCOT]], [[Midcontinent Independent System Operator|MISO]] and others. Compare a project's local rule with this document before relying on either.

## Concepts

- [[Grid-Forming Inverter]]
- [[Grid-Following Inverter]]
- [[Inverter-Based Resource]]
- Grid-Forming Capability Tier
- System Strength
- Voltage Source Behavior
- Dynamic Droop
- Electromagnetic Transient Model
- [[Governor Droop]]
- [[Virtual Inertia]]
- [[Inertia]]
- [[Fast Frequency Response]]
- [[Black Start Service]]
- [[Ride-Through]]
- [[Reactive Power]]
- [[Per-Unit Voltage]]
- [[Battery Energy Storage System]]
- Islanded [[Microgrid]]
