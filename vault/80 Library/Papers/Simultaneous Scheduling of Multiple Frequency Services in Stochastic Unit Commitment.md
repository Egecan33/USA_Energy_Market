---
type: paper
title: Simultaneous Scheduling of Multiple Frequency Services in Stochastic Unit Commitment
authors:
- Luis Badesa
- Fei Teng
- Goran Štrbac
year: 2019
venue: IEEE Transactions on Power Systems
doi: 10.1109/tpwrs.2019.2905037
url: https://doi.org/10.1109/TPWRS.2019.2905037
importance: core
fulltext: true
pillars:
- grid-fundamentals
- wholesale-design
tags:
- pillar/grid-fundamentals
- pillar/wholesale-design
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

Luis Badesa, Fei Teng, Goran Štrbac (2019). *Simultaneous Scheduling of Multiple Frequency Services in Stochastic [[Security-Constrained Unit Commitment|Unit Commitment]]*. IEEE Transactions on Power Systems.

[doi:10.1109/tpwrs.2019.2905037](https://doi.org/10.1109/tpwrs.2019.2905037)

## Summary

When wind replaces thermal plants, the grid loses [[Inertia|inertia]] and frequency falls faster after a large unit trips. The paper asks how a rolling 24-hour scheduling model can choose the right mix of protection at least cost instead of holding a fixed amount of response.

The authors solve the swing equation and turn three security limits into constraints: the [[Rate of Change of Frequency|rate of change of frequency]] at the moment of the outage, the lowest point of frequency, and the settled frequency afterwards. The lowest-point constraint is the hard one. It multiplies inertia by primary response and squares the lost output that fast response does not cover, so they approximate it with linear terms that always err on the safe side. The constraints sit inside a stochastic [[Security-Constrained Unit Commitment|unit commitment]] that represents wind uncertainty with a scenario tree. For the first time, according to the authors, one model decides synchronised and [[Virtual Inertia|synthetic inertia]], a sub-second battery service called Enhanced Frequency Response, primary response and a reduced output of the largest unit.

Case studies use a simulated British system for 2030. Scheduling battery response hour by hour saves at least a third more than a fixed amount from the same 200 MW battery. Reducing the output of large nuclear units in advance can also save money and even cut emissions, because fewer part-loaded conventional plants are needed. The two options compete: with plenty of both, their joint savings are well below the sum of the separate ones. If wind turbines supply inertia close to that of conventional plants, the other new services add very little. A deterministic version of the model still finds savings, but smaller ones.

The results cover one simulated system, treat battery response as free, assume the same frequency everywhere on the grid, and leave pricing of these services to later work.

## Question

How can a [[Security-Constrained Unit Commitment|unit commitment]] model schedule energy together with [[Inertia|inertia]], fast and [[Primary Frequency Response|primary frequency response]] and a smaller largest infeed so that frequency stays secure at least cost, and how do these services interact?

## Method

Analytical solution of the swing equation gives constraints on [[Rate of Change of Frequency|rate of change of frequency]], [[Frequency Nadir|frequency nadir]] and quasi-steady-state frequency, with conservative linear approximations for a mixed-integer linear program. They are embedded in a rolling 24-hour stochastic [[Security-Constrained Unit Commitment|unit commitment]] with an hourly step and net-demand quantiles, and applied to a simulated Great Britain 2030 system (4 nuclear, 100 combined-cycle and 30 open-cycle gas units, 20 to 60 GW demand, up to 60 GW of wind, batteries and [[Pumped Storage Hydropower|pumped storage]]). Each run covers four months in different seasons. One example schedule is checked in a dynamic simulation. The text used is arXiv version 3 of March 2019.

## Findings

- Rate-of-change limit: right after an outage, frequency falls at the size of the lost infeed times [[Grid Frequency|nominal frequency]], divided by twice the remaining [[Inertia|inertia]], $P_L f_0 / (2H)$. This must stay below the permitted rate. Inertia and the size of the loss are the only levers in the formula; frequency response, which ramps up after the event, does not appear in it (equation 7). (p. 3)
  > realising that the highest value for [[Rate of Change of Frequency|RoCoF]] is achieved at the
- Nadir limit without damping (equation 13, p. 4; equation 19 adds damping): $(H/f_0 - R_S T_s/(4\Delta f_{max})) \cdot R_G \ge (P_L - R_S)^2 T_g/(4\Delta f_{max})$, where $H$ is inertia, $R_S$ fast response delivered by $T_s$, $R_G$ primary response delivered by $T_g$ and $P_L$ the lost infeed. Inertia and primary response work as a product, and the loss net of fast response enters squared. (p. 5)
  > and the quadratic term (PL − RS )2 on its right
- British frequency rules cited by the paper for a power outage: rate of change below 0.125 Hz/s, frequency never below 49.2 Hz, and recovery above 49.5 Hz after 60 seconds. The case studies use a relaxed rate limit of 0.5 Hz/s, which the authors describe as expected. (p. 3)
  > below 0.125Hz/s, 2) the [[Frequency Nadir|frequency nadir]] must never be below
- Enhanced Frequency Response in Great Britain must be delivered within one second, against ten seconds for primary response. [[National Grid]] procured a fixed 200 MW of it throughout 2017, although the authors argue the best mix of services changes with system conditions. (p. 2)
  > amount of 200MW EFR was procured throughout the year in
- In one example schedule checked in a dynamic simulation, frequency fell by 0.72 Hz against the 0.8 Hz limit used in the optimisation, and the other two limits also held (0.31 Hz/s and 0.35 Hz). The constraints err on the safe side. (p. 6)
  > simulation is 0.72Hz, while the limit for nadir was set to
- Ignoring load damping, the natural drop in demand when frequency falls, overstates the nadir requirement by 25 percent on average (0.19 Hz). The paper's linear approximation of damping cuts that to 6 percent (0.05 Hz) without affecting computing time, based on 3,500 sampled system conditions. (p. 7)
  > load damping leads to a 6% conservativeness (0.05Hz) on
- Accuracy is a tuning choice. Using a coarser 32 MW step for primary response cuts computing time by 70 percent and raises the cost of frequency services by 1 percent; a 1,024 MW step cuts time by 97 percent but raises that cost by 49 percent (Table IV). (p. 7)
  > Precision achieved 1MW 32MW 1024MW
- With a 200 MW battery, scheduling Enhanced Frequency Response hour by hour together with energy, inertia and primary response saves over 33 percent more than providing a fixed amount, at every wind level tested from 0 to 40 GW. The value of the service rises with wind capacity because inertia declines. (p. 8)
  > to optimise EFR provision are higher than 33% for any level
- A battery that is charging at full power can offer up to twice its rating as response, because it can swing from full charge to full discharge: 400 MW from a 200 MW battery. Charging in low net-demand hours therefore serves both energy cost and frequency security. (p. 8)
  > therefore RS,max = 400MW in this case; indeed an EFR of up
- The extra gain from optimising the service shrinks as batteries are added. In the 40 GW wind case it is very limited above 800 MW of batteries, because there is enough response even in low net-demand hours. (p. 8)
  > For cases with more than 800MW [[Battery Energy Storage System|BESS]]
- Lowering the output of the largest units ahead of low net-demand periods can save considerable operating cost, because it shrinks the event the system must survive. Savings fall when there are more large units, since all must be reduced together, and when units ramp slowly. (p. 9)
  > units, considerable cost saving can be achieved. However, a
- Reducing carbon-free nuclear output can lower total emissions in the model: with a smaller contingency, fewer part-loaded conventional generators need to be online, which leaves room for more renewable output. The authors note that nuclear owners may need subsidies for the lost production, which would reduce the savings. (p. 9)
  > reduces the need for frequency services and consequently
- Which option wins depends on wind. Battery response is worth more at low wind, where it is free in this framework while lost nuclear energy must be replaced by costlier thermal plants. At high wind, reducing nuclear output becomes more valuable, because wind replaces the energy at no cost and the effect is virtually immediate. (p. 9)
  > units for the low-wind scenario, as EFR provision is free of
- Frequency services compete. With 600 MW of batteries and up to 600 MW of nuclear reduction available, savings from optimising both are significantly lower than the sum of the savings from each alone. (p. 9)
  > egy are significantly lower than the sum of savings from just
- Higher load damping hardly changes the savings from battery response and nuclear reduction when little of either is available, but the savings become much more sensitive to it when availability is high. The authors suggest that more damping would reduce the volume of these services the system needs rather than their competitiveness. (p. 9)
  > available, but the savings become much more sensitive to
- [[Virtual Inertia|Synthetic inertia]] from wind can displace the other new services. In a 60 GW wind case with plenty of batteries and nuclear reduction available, if wind turbines provide an inertia constant similar to conventional plants (5 seconds), the benefit of and need for battery response and nuclear reduction are very limited; with 1.5 seconds, clear benefits remain. (p. 10)
  > plants, the benefits and need for alternative frequency services
- Under a deterministic [[Security-Constrained Unit Commitment|unit commitment]], co-optimising these services still saves £320 million a year with 20 GW of wind and £980 million a year with 60 GW in the simulated 2030 system (200 MW battery, up to 200 MW nuclear reduction). Those savings are 12 and 15 percent lower than under the stochastic model, and total operating cost is 0.6 and 1 percent higher. (p. 10)
  > Deterministic UC: £320m/year for the 20GW-wind case and

## Mental Models

- **Four levers on one frequency event:** After a unit trips, the paper gives the scheduler four levers: more [[Inertia|inertia]], fast response, slower primary response, or a smaller unit to lose. They are partial substitutes through the nadir formula, so each one's value depends on how much of the others is available. The initial rate of change is the exception, because only inertia and the size of the loss appear in it.
- **Shrink the contingency instead of covering it:** The requirement grows with the size of the largest infeed, and in the nadir constraint with the square of the loss net of fast response. Running the largest unit lower for a few hours can therefore cost less than holding enough inertia and response to survive its loss, above all when wind is high and demand is low.
- **Value services as a portfolio:** Savings from two frequency services should not be added. The paper compares each strategy alone with the joint one, and with high availability the joint savings fall well short of the sum. The same logic applies when a cheaper substitute such as [[Virtual Inertia|synthetic inertia]] arrives.

## Limitations

- All savings are simulated for one assumed Great Britain 2030 system with set plant costs and a CO2 cost of £45 per ton. They are not measured outcomes and are not calibrated to any US market.
- Battery response is treated as free of cost, and battery investment cost is not part of the comparison. Compensation to nuclear owners for lost output is mentioned but not modelled.
- The model uses one uniform frequency for the whole grid. The authors name locational frequency differences as future work.
- Governor and battery control deadbands are left out of the nadir formula, and response is modelled as a straight ramp. The authors argue the ramp is conservative and refer to other work for handling the deadband.
- The dynamic check in the text is a single example schedule, although the authors state that security is guaranteed in all cases by construction.
- The effects on prices and market design are not studied; the authors list them as future work.
- This is the arXiv version of March 2019, not compared with the final IEEE article. Values shown only in Figures 6 and 8 to 12, including annual savings by strategy, are not readable in the extraction and are left out.

## Implications

- When valuing a battery for fast frequency service, test the result against more batteries, [[Virtual Inertia|synthetic inertia]] and a smaller [[Most Severe Single Contingency|largest contingency]], because each reduces the need for the service in this model.
- Track the size of the largest unit or infeed online, not only the [[Inertia|inertia]] level, when explaining how much response a system needs.
- A fixed, year-round procurement volume for a fast service leaves savings on the table in this study; an hourly requirement that follows wind, demand and inertia captures more.
- Use the rate-of-change and nadir formulas as teaching tools. As a check with the paper's own example, 1.66 GW lost, 132 GWs of inertia and 50 Hz give about 0.31 Hz/s, the value the simulation reports (miner's arithmetic).

## Concepts

- [[Inertia]]
- [[Virtual Inertia]]
- Enhanced Frequency Response
- [[Fast Frequency Response]]
- [[Primary Frequency Response]]
- [[Frequency Nadir]]
- [[Rate of Change of Frequency]]
- Load Damping
- [[Most Severe Single Contingency]]
- Largest-Infeed Deloading
- Stochastic [[Security-Constrained Unit Commitment|Unit Commitment]]
- [[Co-Optimization]]
- [[Battery Energy Storage System]]
- [[Ancillary Service Saturation]]
