---
type: report
title: Incident Review Considering Simultaneous Voltage-Sensitive Load Reductions
publisher: North American Electric Reliability Corporation
year: 2025
url: https://www.nerc.com/our-work/reports/event-analysis-reports
importance: recent
fulltext: true
pillars:
- reliability-resilience
- demand-load-growth
- grid-fundamentals
tags:
- pillar/reliability-resilience
- pillar/demand-load-growth
- pillar/grid-fundamentals
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[North American Electric Reliability Corporation]] (2025). *Incident Review: Considering Simultaneous Voltage-Sensitive Load Reductions*.

[Source](https://www.nerc.com/our-work/reports/event-analysis-reports)

## Summary

[[North American Electric Reliability Corporation|NERC]]'s Event [[Analysis Group|Analysis group]] reviews an incident in the [[Eastern Interconnection]] at about 7 p.m. Eastern on July 10, 2024. A lightning arrestor failed on a 230 kV line and left a permanent fault. The line's [[Automatic Reclosing|automatic reclosing]] made three attempts at each end, so the area saw six faults in 82 seconds. Protection cleared every one correctly, in 42 to 66 milliseconds. Over the same period about 1,500 MW of load, all of it [[Data Center|data center]]-type, moved to backup power through its own protection and controls. No utility equipment disconnected it, and operators had not expected it.

The system effects were mild, but NERC warns that the risk could quickly increase as [[Computational Load|data center load]] grows. Frequency peaked at 60.047 Hz and settled in about four minutes. Voltage peaked at 1.07 [[Per-Unit Voltage|per unit]], and operators removed shunt capacitor banks to bring it down.

The review then explains why load left and stayed away. Battery-based UPS systems typically return load to the grid soon after voltage recovers. Diesel rotary systems typically need a manual return. Some owners also run a scheme that counts disturbances, typically three within one minute, and then moves the load to backup until someone reconnects it. About 1,260 MW dropped at the third voltage dip and stayed off for hours. NERC attributes most of the loss to the interaction between line reclosing and this counting scheme.

NERC says the grid has been planned for large generation losses, not for load losses of this size. It asks transmission operators and planners to require dynamic load models, study load loss from faults, reconsider reclosing settings, monitor for losses and put ramp rates in operating agreements. It leaves open whether [[Large Load|large loads]] should be NERC registered entities.

## Question

Why did about 1,500 MW of [[Computational Load|data center load]] leave the grid during a normally cleared transmission fault, and what should operators and planners do about that risk?

## Method

A nine-page [[North American Electric Reliability Corporation|NERC]] event review. It uses system records of voltage, frequency and load from the incident, a table of the six voltage depressions, and discussions with [[Data Center|data center]] owners about how their UPS systems and controls responded. The [[Demand Response|load response]] curves for UPS types are described as typical, and the review reports no simulation. All nine pages were read.

## Findings

- A fault on a 230 kV transmission line in the [[Eastern Interconnection]] led to the simultaneous, customer-initiated loss of approximately 1,500 MW of voltage-sensitive load, which [[Bulk Electric System]] operators had not anticipated. [[North American Electric Reliability Corporation|NERC]] does not name the utility, the state or the data centers. (p. 1)
  > A 230 kV transmission line fault led to customer-initiated simultaneous loss of approximately 1,500 MW of voltage-sensitive load that was not anticipated by the BES operators.
- The trigger was a lightning arrestor that failed at about 7:00 p.m. Eastern on July 10, 2024 and left a permanent fault. [[Automatic Reclosing|Automatic reclosing]] was set for three attempts, staggered at each end of the line, which turned one failure into six successive faults in 82 seconds. (p. 1)
  > This configuration resulted in 6 successive system faults in an 82-second period.
- Protection detected all six faults and cleared them properly, in 42 to 66 milliseconds each. Voltage in the load-loss area fell to between 0.25 and 0.40 [[Per-Unit Voltage|per unit]] during the faults. (p. 1)
  > The voltage magnitudes during the fault ranged from .25 to .40 per unit in the load-loss area.
- Utility equipment disconnected none of the load. It was disconnected on the customer side by customer protection and controls, and it was exclusively [[Data Center|data center]]-type load in an area with a high concentration of data centers. (p. 2)
  > None of this load was disconnected from the system by utility equipment; rather, the load was disconnected on the customer side by customer protection and controls.
- Losing load pushed frequency and voltage up. Frequency peaked at 60.047 Hz and returned to 60.0 Hz in approximately four minutes. Voltage peaked at 1.07 per unit, and operators removed shunt capacitor banks in the local area to return it to normal. NERC says neither rise posed a reliability concern in this incident. It warns that the risk of both grows as the potential for such load losses increases, and that it could quickly increase as data center loads keep growing rapidly (pp. 1 and 8). (p. 3)
  > Frequency rose to a high of 60.047 Hz and settled back to 60.0 Hz in approximately 4 minutes. At the highest level, voltage rose to 1.07 per unit.
- UPS design shapes how load looks to the grid after a fault. Battery-based systems, whether centralized (typically 2 to 5 MW units) or at the rack (typically 3 to 4 kW), typically give a short loss of load that returns quickly once voltage recovers. A diesel rotary UPS moves load to a flywheel and engine, and typically someone must transfer it back to the grid by hand. (p. 6)
  > Typically, transferring the load back to the grid from the DRUPS system must be done manually.
- Some data centers run a scheme that counts voltage disturbances. When a set number occur within a set time, typically three within one minute, the site moves to backup power and stays there until it is manually reconnected. The scheme can sit on both centralized and decentralized UPS designs. (p. 7)
  > The typical number of voltage disturbances that trigger this scheme is three, and a typical time is one minute.
- Most of the sustained loss came at the third voltage depression, when approximately 1,260 MW dropped off and did not return for hours. That is about 84 percent of the 1,500 MW total (our arithmetic). (p. 8)
  > At that time, approximately 1,260 MW of load dropped off the electric grid and did not return for hours.
- NERC attributes most of the load loss to an interaction: the line's automatic reclosing sequence produced repeated voltage dips, and the data centers' protection scheme counted them within a specified period. (p. 8)
  > Most of the load loss in this event can be attributed to the interaction between the automatic reclosing sequence on the faulted transmission line and the data center’s protection/control scheme that counts the number of voltage disturbances within a specified period of time.
- NERC says the grid has not historically seen simultaneous load losses of this size in response to a fault. Planning has covered large generation losses, but not such significant simultaneous load losses. (p. 1)
  > historically been planned for large generation losses but not for such significant simultaneous load losses.
- [[Service Reconnection|Reconnection]] is a separate risk. It caused no significant issues here, but NERC warns that [[Large Load|large loads]] returning in an uncontrolled way could challenge balancing authorities and transmission operators, and it treats [[Load Ramp|load ramp]] rates as just as critical as generation ramping. (p. 8)
  > Ramp rates for load connection are just as critical to system operations as generation ramping.
- Data centers are not the only loads that behave this way. NERC says similar incidents have occurred in other Interconnections with cryptocurrency mining and oil and gas loads, and that they present the same challenges to operators and planners. It gives no sizes or dates. (p. 8)
  > Similar incidents have occurred in other Interconnections with cryptocurrency mining loads as well as oil/gas loads.
- NERC lists actions transmission operators and planners should start taking: require dynamic response models of large loads in facility [[Interconnection|interconnection]] requirements, study how much load a fault could remove and what that does to the system, weigh [[Large Load Loss Event|voltage-sensitive load loss]] when setting reclosing schemes, and monitor for load losses that coincide with faults. Operators should also put connection and reconnection ramp rates in operating agreements. (p. 9)
  > Take into consideration the potential for voltage-sensitive load loss when configuring automatic reclosing schemes
- As of January 8, 2025 NERC listed basic rules as unresolved: whether large loads should be registered entities, whether Reliability Standards should change for [[Large Load Interconnection|large load interconnection]] requirements, what studies operators should perform, and what counts as a large load. (p. 9)
  > Should large loads be a NERC registered entity?

## Mental Models

- **Two correct schemes can add up to a large failure:** Protection cleared each fault properly, and the [[Data Center|data center]] controls acted to protect the equipment. The large loss came from the interaction: reclosing supplied repeated dips and the counting scheme reacted to repetition. When reviewing a protection setting, ask what else on the system is counting or timing the same events.
- **Loss of load has two effects:** [[North American Electric Reliability Corporation|NERC]] separates them. Frequency rises because generation exceeds load. Voltage rises rapidly because less power flows through the system. In this event the voltage side needed operator action, while frequency settled back within about four minutes.
- **Ask how the load comes back, not only how it leaves:** The same fault can give a brief dip with [[AI UPS|battery UPS]] systems, or an outage of hours where a diesel rotary system or a counting scheme needs a manual return. The return path decides whether the operator faces a blip or a long imbalance followed by a [[Service Reconnection|reconnection]] ramp.

## Limitations

- The review covers one event. It does not estimate how often such losses occur or how large the next one could be.
- It does not name the location, the utility, the data centers or the number of sites involved, so the figures cannot be checked against public load data from this document alone.
- Explanations of the [[Demand Response|load response]] rest on discussions with [[Data Center|data center]] owners. The three response curves were predominant in this event, but [[North American Electric Reliability Corporation|NERC]] says many variations exist.
- It does not split the lost load by UPS type or by control scheme. Only the 1,260 MW drop at the third depression is quantified.
- Internal wording conflict: page 8 says the third voltage depression coincided with the third [[Automatic Reclosing|automatic reclosing]] attempt, while Table 1 on page 2 labels depression 3 as the second automatic reclose at terminal A.
- It describes the position at January 8, 2025 and lists open rule questions. It is not a statement of current NERC requirements.
- The charts of load, frequency and voltage did not extract as text, so only figures stated in the prose and Table 1 were used.

## Implications

- A planner can test this risk with quantities the review supplies: the number of reclosing attempts, the spacing between them and the count and window that trigger customer transfer (inference from the mechanism [[North American Electric Reliability Corporation|NERC]] describes).
- An [[Interconnection|interconnection]] agreement for a [[Large Load|large load]] would need to cover [[Ride-Through|ride-through]] behavior, a dynamic model and a [[Service Reconnection|reconnection]] [[Ramp Rate|ramp rate]] to address the gaps NERC lists.
- Load lost to manual-return schemes can stay off for hours, so an energy or [[Long-Term Load Forecast|load forecast]] for the same day would also be affected (inference; the review does not discuss markets).

## Concepts

- [[Large Load Loss Event]]
- [[Automatic Reclosing]]
- [[Uninterruptible Power Supply Transfer]]
- [[Load Ride-Through]]
- [[Ride-Through]]
- [[Data Center]]
- [[Large Load]]
- [[Large Load Interconnection]]
- [[Cryptocurrency Mining Load]]
- [[Per-Unit Voltage]]
- [[Grid Frequency]]
- [[Reactive Power]]
- [[Ramp Rate]]
- [[Mandatory Reliability Standard]]
- [[Operating Reliability]]
- Voltage Disturbance Counting Scheme
- Diesel Rotary Uninterruptible Power Supply
