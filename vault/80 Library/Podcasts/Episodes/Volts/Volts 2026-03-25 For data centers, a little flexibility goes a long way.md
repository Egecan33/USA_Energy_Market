---
type: episode
title: Volts 2026-03-25 For data centers, a little flexibility goes a long way
show: Volts
date: '2026-03-25'
duration_min: 71
episode_url: https://www.volts.wtf/p/for-data-centers-a-little-flexibility
transcript: '[[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)]]'
guests:
- Astrid Atkinson
- Jesse Jenkins
pillars:
- demand-load-growth
- transmission-interconnection
- storage-flexibility
- generation
- retail-affordability
tags:
- pillar/demand-load-growth
- pillar/transmission-interconnection
- pillar/storage-flexibility
- pillar/generation
- pillar/retail-affordability
signal: 4
sources:
- '[[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)]]'
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

> Astrid Atkinson and Jesse Jenkins argue that data centers which can drop off the grid for a few hours a year, and contract their own new capacity, could connect sooner than by waiting for grid upgrades, without leaning on on-site gas.

[[Volts]] · 2026-03-25 · Guests: [[Astrid Atkinson]] (CEO; former [[Google]] reliability engineer and former [[Emerald AI]] adviser, Camus Energy), [[Jesse Jenkins]] (Head of the [[Princeton ZERO Lab|ZERO Lab]]; founder of Firma Power and adviser to Emerald AI, Princeton University) · [Listen](https://www.volts.wtf/p/for-data-centers-a-little-flexibility) · [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)|Transcript]]

## Summary

David Roberts talks with Astrid Atkinson, CEO of the grid software firm Camus, and Jesse Jenkins, who heads Princeton's [[Princeton ZERO Lab|ZERO Lab]], about a study they did with the modeling firm encoord. Jenkins describes the default in early 2026 as a rush to on-site gas, sometimes with turbines on trucks, because developers think the grid process is broken. He expects few of those projects to work as intended. The alternative has two parts, matched to two obstacles. For transmission, a site takes a firm allocation plus a flexible one that the utility can curtail instead of building wires. encoord modeled a real utility system with 500 MW data centers at six sites: two had basically no constraints, and the others needed 7 to 35 hours of curtailment a year, with the longest events at five hours, which suits batteries, except for one of 16. For generation, the [[Data Center|data center]] buys accredited capacity and energy from a portfolio across the grid, not only from plants next door. Battery and load reduction were enough at three or four sites. Replacing gas with batteries where firming was needed cost another billion or two dollars, which Atkinson sets against about $7 billion a year for a gigawatt online earlier. Compute flexibility is real but uneven: [[Google]] can move load, while [[Microsoft]] and [[Amazon]] are held back by customer contracts. Jenkins adds a warning for supporters of [[Virtual Power Plant|virtual power plants]]. Peak shaving alone leaves idle coal and gas plants to serve the other 99% of hours, so new clean supply has to come with it. What stands in the way, they say, is mostly utility process: planners might have to run thousands of scenarios, and transmission owners have no duty to accept flexibility. To protect other customers, Jenkins wants data centers to pay for all the new supply they need. Both guests sell parts of this solution.

## Why It Matters

The study turns a slogan into hours: at these six modeled sites the flexibility that avoids a transmission upgrade is at most 35 hours a year. That comes from one utility's system, and Jenkins says other locations could face curtailment half the time, so it supports site screening rather than a general rule. It also separates accredited capacity, which markets already buy from [[Demand Response|demand response]], from local transmission relief, which utilities can still refuse.

## Episode Map

- [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0006|¶6]] **The rush to on-site gas:** Developers put gas generators on site to avoid the grid process, with [[xAI]] near Memphis as the example others follow.
- [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0010|¶10]] **Why fully off-grid is a poor fit:** On-site gas needs heavy redundancy, carries fuel risk and is not quick to build; it may also lock in stranded plants.
- [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0020|¶20]] **Flexible connection:** Data centers get full [[Installed Capacity Rating|nameplate]] service today; an agreement to use less at rare times could free existing grid capacity.
- [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0026|¶26]] **Two obstacles: wires and capacity:** Local and deeper transmission constraints are one barrier, accredited generation capacity is the other.
- [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0038|¶38]] **What the six-site study found:** Curtailment ran from 7 to 35 hours a year at the constrained sites, with the longest events between 5 and 16 hours.
- [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0058|¶58]] **Oversubscription as a planning idea:** Internet and phone networks schedule more work than they can serve at peak and drop low-priority traffic; grids plan for the worst case.
- [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0074|¶74]] **Bringing capacity from across the grid:** Once local constraints are solved, a portfolio of wind, solar, storage and [[Demand Response|demand response]] elsewhere can supply accredited capacity.
- [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0087|¶87]] **How flexible is compute:** Ability to shift load varies by provider and contract; cooling load and low average use add room.
- [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0109|¶109]] **[[Virtual Power Plant|Virtual power plants]] as [[Data Center|data center]] capacity:** Capacity markets accept demand response, but transmission owners need not; peak shaving alone would raise coal and gas output.
- [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0130|¶130]] **What has to change:** New [[Interconnection|interconnection]] agreements, scenario-based studies and proof that this path is quicker.

## Key Claims

- [[Halcyon]] was tracking 85 GW of planned US gas plant additions in early 2026, and a good and rapidly growing part of it was behind-the-meter projects at the load site. (Jesse Jenkins, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0007|Volts ¶7]]; number, medium confidence)
  > Halcyon is tracking 85 gigawatts of gas plant additions currently planned across the US
- [[xAI]] reached about a gigawatt of training capacity near Memphis by running small gas generators, meant to be temporary, almost nonstop. Jenkins says it violates air rules that the [[Environmental Protection Agency|EPA]] is not enforcing, and that other developers have started to copy the model. (Jesse Jenkins, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0008|Volts ¶8]]; fact, medium confidence)
  > They did that by building their own small, meant-to-be-temporary gas generators and just running them continuously
- Fully off-grid gas supply suits data centers poorly: its reliability profile is not great, it needs a lot of redundancy, and it exposes the site to gas price swings and delivery problems. (Astrid Atkinson, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0010|Volts ¶10]]; opinion, medium confidence)
  > The reliability profile is not great. You need a lot of redundancy to be able to do this on site
- Not all data centers in the queues will be built, so generation will likely be added in places for sites that never appear, which creates a gas lock-in problem. (Astrid Atkinson, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0019|Volts ¶19]]; forecast, medium confidence)
  > we’ll likely build generation in places to support sites that don’t end up happening
- The normal [[Data Center|data center]] [[Interconnection|interconnection]] supplies 100% of peak power need from the grid and does not account for [[Behind-the-Meter Generation|on-site generation]] or batteries, or for the few hours to perhaps two days a year when the grid is actually full. (Astrid Atkinson, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0021|Volts ¶21]]; mechanism, high confidence)
  > to have an interconnection that supplies you with 100% of your peak power need
- [[Electric Reliability Council of Texas|ERCOT]] has a [[Connect and Manage|connect-and-manage]] model for generators but, as of March 2026, not for load. It can curtail some loads through [[Security-Constrained Economic Dispatch|economic dispatch]] and was working on rules to count that ability when a load applies to connect. (Astrid Atkinson, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0025|Volts ¶25]]; fact, high confidence)
  > They do have a rule that enables loads to be curtailed as part of the overall security constraint, economic dispatch
- A data center must clear two separate obstacles to connect: enough transmission capacity, from the local substation to deeper grid constraints, and enough accredited generation capacity to serve it when it needs power. (Jesse Jenkins, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0028|Volts ¶28]]; mechanism, high confidence)
  > the transmission constraint and the generation adequacy or capacity constraint, are the two things that every data center has to overcome
- encoord modeled a real utility transmission system with 500 MW data centers at six sites. Two had basically no constraints; the others needed 7, 11, 13 and 35 hours of curtailment a year, at most 0.4% of hours. (Jenkins says three constrained sites but lists four figures.) (Jesse Jenkins, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0048|Volts ¶48]]; number, high confidence)
  > the annual curtailment in total was 7 hours, 11 hours, 13 hours, and 35 hours
- At three of the four constrained sites in the study the longest curtailment event lasted five hours and at the fourth 16 hours, with only three or four events a year, so batteries can ride through all but the 16-hour one. (Jesse Jenkins, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0048|Volts ¶48]]; number, high confidence)
  > The longest events at three of the four were five hours long, and the fourth one was 16 hours
- Under a flexible connection the utility skips slow and costly transmission upgrades and instead dispatches the data center to cut its draw at the [[Point of Interconnection|point of interconnection]] when a constraint would bind. (Jesse Jenkins, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0050|Volts ¶50]]; mechanism, high confidence)
  > It’s an operational strategy in lieu of a wires upgrade
- The study's contract splits service in two: a firm allocation guaranteed all the time, and a flexible allocation on top that depends on grid capacity. The split lets the data center bound its risk and plan its own backup for the flexible part. (Astrid Atkinson, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0053|Volts ¶53]]; mechanism, high confidence)
  > there’s a firm capacity allocation and then a flexible capacity allocation
- Flexibility does not rescue every site. Some locations might face curtailment half of the time, so each point on the grid still needs an interconnection study. (Jesse Jenkins, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0055|Volts ¶55]]; mechanism, high confidence)
  > you would have to curtail 50% of the time, but maybe just don’t connect there
- Batteries plus some on-site load reduction were enough at three or four of the study's sites. At a couple of others gas had a possible role as firming, and using batteries instead would cost another billion or two dollars. (Astrid Atkinson, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0040|Volts ¶40]]; number, medium confidence)
  > battery alone, as well as some component of on-site load reduction, was enough. That was true at three or four sites
- Atkinson's rough estimate is that flexibility could free about 30% more capacity on the existing grid after regional limits are counted. She calls it a back-of-the-envelope guess. (Astrid Atkinson, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0060|Volts ¶60]]; number, low confidence)
  > Our back-of-the-envelope calculation is that it’s somewhat on the order of about 30%
- Internet and cellular networks are oversubscribed: they sign up far more traffic than they can carry and drop low-priority load when busy. Grid planning instead sizes for the highest peak plus several failures, which leaves many resources idle much of the time. (Astrid Atkinson, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0068|Volts ¶68]]; mechanism, high confidence)
  > we’ll schedule a bit more work onto those resources than they can do at the peakiest peak
- How much compute can move depends on contracts as well as technology. [[Google]] can shift load between data centers almost at once, while [[Microsoft]] and [[Amazon]] struggle because cloud customers were promised specific servers in specific places. (Astrid Atkinson, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0095|Volts ¶95]]; mechanism, high confidence)
  > Microsoft and Amazon both struggle to do this, not from a technical capability perspective
- Most data centers probably average about 40% of [[Installed Capacity Rating|nameplate]], because cloud and inference sites follow user demand. Training and crypto sites do run at full power, but for limited periods. (Astrid Atkinson, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0105|Volts ¶105]]; number, medium confidence)
  > The data center is probably 40% utilized on average for the majority of sites
- A site with 800 MW of compute might need 150 to 250 MW of cooling at peak. Because that load follows the weather, there is spare room outside the hottest, most humid days, and shifting cooling is another source of flexibility. (Jesse Jenkins, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0108|Volts ¶108]]; number, medium confidence)
  > you might have 150 to 250 megawatts of cooling system load at peak
- [[PJM Interconnection|PJM]] and [[Midcontinent Independent System Operator|MISO]] accept [[Demand Response|demand response]] as accredited capacity that can serve a data center, but transmission owners, who control [[Large Load Interconnection|load interconnection]], are under no obligation to accept it as a solution to local constraints. (Jesse Jenkins, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0114|Volts ¶114]]; mechanism, high confidence)
  > they are under no obligation to accept that as a legitimate solution to their transmission constraints
- Jenkins says well-designed portfolios could unlock hundreds of gigawatts of resources already under development in the queue and ready between 2028 and 2030. Assembling such portfolios is the business of his company, Firma Power. (Jesse Jenkins, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0084|Volts ¶84]]; forecast, low confidence)
  > we can unlock hundreds of gigawatts of resources in the queue already under active development
- Flexible connections and [[Virtual Power Plant|virtual power plants]] are not enough alone: they solve about 1% of hours, and in the other 99% the grid would meet new demand mostly by running idle, less efficient coal and gas plants unless new clean energy is contracted too. (Jesse Jenkins, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0125|Volts ¶125]]; mechanism, medium confidence)
  > the grid is going to ramp up idle resources to meet your demand
- Jenkins's answer to the fear that data centers raise everyone's utility bills is to have them pay for all the new energy and capacity they need, through a [[Large Load Tariff|large load tariff]] or a retail contract, and to use flexible connections to avoid upgrade costs. (Jesse Jenkins, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0129|Volts ¶129]]; opinion, medium confidence)
  > make sure that data centers are paying bilaterally through a large load tariff or directly through a retailer arrangement
- Most utilities are not equipped to study flexible connections: in place of one moment and a few contingencies, planners might need to test thousands or tens of thousands of scenarios. Camus sells software for this. (Astrid Atkinson, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0135|Volts ¶135]]; mechanism, medium confidence)
  > you might need to look at thousands or tens of thousands of scenarios
- [[Flexible Interconnection|Flexible interconnection]] has been slowed by each side waiting for the other: data centers doubted that any utility would offer it, and utilities doubted that any data center would accept it. Atkinson says the study was released largely to move that conversation. (Astrid Atkinson, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0131|Volts ¶131]]; opinion, medium confidence)
  > We’re interested in that, but would any data center really do it?
- Camus values getting a gigawatt data center online a year earlier at about $7 billion, so an extra one or two billion dollars for batteries in place of a gas plant would pay back in under a year. (Astrid Atkinson, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0148|Volts ¶148]]; number, medium confidence)
  > getting a data center online a year earlier is about $7 billion for a gigawatt of capacity per year

## Numbers

| Metric | Value | Unit | As of | Region | Speaker | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Planned US gas plant additions tracked by [[Halcyon]] | 85 | GW | 2026-03 | United States | Jesse Jenkins | [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0007\|Volts ¶7]] |
| Modeled annual curtailment at the constrained study sites | 7, 11, 13 and 35 | hours per year |  | One unnamed US utility system | Jesse Jenkins | [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0048\|Volts ¶48]] |
| Highest modeled curtailment as a share of the year | 0.4 | percent of hours |  | One unnamed US utility system | Jesse Jenkins | [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0048\|Volts ¶48]] |
| Longest curtailment event at the most constrained site | 16 | hours |  | One unnamed US utility system | Jesse Jenkins | [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0048\|Volts ¶48]] |
| Size of the modeled [[Data Center\|data center]] at each site | 500 | MW [[Installed Capacity Rating\|nameplate]] |  | One unnamed US utility system | Jesse Jenkins | [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0048\|Volts ¶48]] |
| Extra cost of batteries in place of a gas plant, modeled where firming was needed at a couple of study sites | 1 to 2 | billion $ | 2026 | One unnamed US utility system | Astrid Atkinson | [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0040\|Volts ¶40]] |
| Extra grid capacity from flexibility, rough guess | about 30 | percent | 2026 | United States | Astrid Atkinson | [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0060\|Volts ¶60]] |
| Average use of data center nameplate at most sites | probably 40 | percent | 2026 |  | Astrid Atkinson | [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0105\|Volts ¶105]] |
| Peak cooling load for 800 MW of compute | 150 to 250 | MW | 2026 |  | Jesse Jenkins | [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0108\|Volts ¶108]] |
| Value of one gigawatt of data center online a year earlier | about 7 | billion $ per GW-year | 2026 |  | Astrid Atkinson | [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0148\|Volts ¶148]] |
| Time to ramp a gigawatt data center to full load | 2 to 3 | years | 2026 |  | Jesse Jenkins | [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0112\|Volts ¶112]] |

## Mental Models

- **Two constraints, two tools:** Treat a [[Large Load|large load]] request as two problems. A wires problem is local and rare in time, so it can be managed by operating the load. A supply problem needs new [[Contract Demand|contracted capacity]] and energy. Atkinson adds that flexibility can help on the supply side too, but a few flexible hours do not cover the energy used in the rest of the year. (Jesse Jenkins, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0028|Volts ¶28]])
- **Oversubscription with tiers of service:** A network can sell more than its peak capability if some of the work is agreed to be droppable. The method needs priority tiers and a tool that removes low-priority load when capacity is needed. (Astrid Atkinson, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0068|Volts ¶68]])
- **Big C and little c capacity:** Big C is what a [[Capacity Market|capacity market]] formally accredits. Little c is what the local utility trusts to show up in operations. A resource can pass the first test and still fail the second. (Jesse Jenkins, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0083|Volts ¶83]])

## Predictions

- [ ] US [[Peak Demand|peak demand]] will most likely grow by more than 100 GW by 2030. **Deadline:** 2030-12-31. (Jesse Jenkins, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0015|Volts ¶15]])
  > very real for 100 plus gigawatts of peak [[Load Growth|demand growth]] by 2030, most likely
- [ ] Not many of the behind-the-meter or largely behind-the-meter [[Data Center|data center]] power projects announced by early 2026 will work out as intended. (Jesse Jenkins, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0017|Volts ¶17]])
  > I don’t think many of those behind-the-meter or largely behind-the-meter projects will actually pan out as intended

## Disagreements

- **Going off grid for speed:** On-site gas is not quick to build, needs heavy redundancy and may not be the fast path to power that developers hope for. Against: [[Data Center|Data center]] developers who see on-site gas as a way around the grid process (Astrid Atkinson, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0012|Volts ¶12]])
- **Distributed capacity as a grid solution:** [[Demand Response|Demand response]] and distributed storage backed by contracts and [[Liquidated Damages|liquidated damages]] should count for local transmission constraints as well as for accredited capacity. Against: Utilities that say they do not trust anything that is not a gas plant (Jesse Jenkins, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0116|Volts ¶116]])
- **Whether [[Virtual Power Plant|virtual power plants]] are enough:** Peak relief must be paired with new clean energy, because better use of the existing grid also means more output from idle coal and gas plants. Against: Supporters who present virtual power plants as a full answer to data center growth (Jesse Jenkins, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0124|Volts ¶124]])

## Concepts

- [[Flexible Interconnection]]
- [[Bring Your Own New Capacity]]
- [[Data Center]]
- [[Large Load Interconnection]]
- [[Behind-the-Meter Gas Generation]]
- [[Off-Grid Data Center]]
- [[Connect and Manage]]
- [[Curtailment-Enabled Headroom]]
- [[System Headroom]]
- [[Battery Energy Storage System]]
- [[Capacity Accreditation]]
- [[Virtual Power Plant]]
- [[Demand Response]]
- [[Flexible Data Center]]
- [[Spatial Flexibility]]
- [[Data Center Utilization]]
- [[Speed to Power]]
- [[Conditional High Impact Large Load Service]]
- [[Large Load Tariff]]
- [[Large Load Rate Impact]]
- [[Interconnection Queue]]
- [[Speculative Load]]
- [[Stranded Cost]]
- [[Load Ramp]]

## Entities

- Camus Energy (company)
- [[Princeton ZERO Lab]] (organization)
- encoord (company)
- Firma Power (company)
- [[Emerald AI]] (company)
- [[Google]] (company)
- [[Microsoft]] (company)
- [[Amazon]] (company)
- [[Meta Platforms]] (company)
- [[xAI]] (company)
- [[Halcyon]] (organization)
- [[Voltus]] (company)
- [[Base Power]] (company)
- [[Intersect Power]] (company)
- [[Environmental Protection Agency]] (agency)
- [[Electric Reliability Council of Texas]] (market)
- [[PJM Interconnection]] (market)
- [[Southwest Power Pool]] (market)
- Jesse Jenkins (person)
- Astrid Atkinson (person)
- David Roberts (person)

## Referenced Sources

- Study and white paper on [[Flexible Data Center|flexible data center]] [[Interconnection|interconnection]] by [[Princeton ZERO Lab]], encoord and Camus, Princeton ZERO Lab, encoord and Camus (report, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0003|Volts ¶3]])
- [[Halcyon]] tracker of planned US gas plants, Halcyon (dataset, [[Volts 2026-03-25 For data centers, a little flexibility goes a long way (Transcript)#^p0007|Volts ¶7]])

## Open Questions

- Do the 7 to 35 hours found in one utility's territory hold in other systems, and what share of sites would face heavy curtailment?
- Which US utilities have signed a [[Flexible Interconnection|flexible interconnection]] with a [[Data Center|data center]], and did it connect sooner than a firm one?
- Will transmission owners be required to accept [[Load Flexibility|load flexibility]] as an alternative to an upgrade, and who would order it?
- How would accreditation change if many data centers relied on batteries during the same grid events?
- How many of the 85 GW of planned gas plants tracked by [[Halcyon]] are behind the meter, and how many will be built?
