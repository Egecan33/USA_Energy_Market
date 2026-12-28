---
type: report
title: Characteristics and Risks of Emerging Large Loads
publisher: North American Electric Reliability Corporation
year: 2025
url: https://www.nerc.com/initiatives/large-loads-action-plan
importance: core
fulltext: true
pillars:
- demand-load-growth
- reliability-resilience
- grid-fundamentals
- transmission-interconnection
tags:
- pillar/demand-load-growth
- pillar/reliability-resilience
- pillar/grid-fundamentals
- pillar/transmission-interconnection
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[North American Electric Reliability Corporation]] (2025). *Characteristics and Risks of Emerging [[Large Load|Large Loads]]*.

[Source](https://www.nerc.com/initiatives/large-loads-action-plan)

## Summary

This July 2025 white paper by [[North American Electric Reliability Corporation|NERC]]'s [[Large Load|Large Loads]] Task Force describes data centers, crypto mines, industrial sites and hydrogen plants, and sorts the reliability risks they may pose. It is the first of three planned products; a gap analysis and a guideline on mitigation come later.

The paper's case starts from events. On July 10, 2024, repeated faults on a 230 kV line in the [[Eastern Interconnection]] led customer-side controls to drop about 1,500 MW of mostly [[Computational Load|data center load]], and frequency rose to 60.053 Hz. [[Electric Reliability Council of Texas|ERCOT]] saw a load reduction of similar size involving many kinds of load. System operators had not anticipated the eastern loss.

The authors then argue that [[Peak Demand|peak demand]], the basis of most existing thresholds (75 MW in ERCOT, 100 MW at [[Dominion Energy|Dominion]]), is too narrow. Loads built on power electronics can move hundreds of MW in seconds, may produce oscillations, and may trip together. In planning, load can be built faster than generation, and it is uncertain which requests will materialize. In operations, unforecast swings can use up balancing reserves. In stability, a sudden load loss can push generators out of synchronism. Load-shedding and restoration plans also need review.

At publication, large-load owners and operators were not required to register with NERC, so its standards did not bind them, and operators have struggled to get data after events. The paper ranks [[Resource Adequacy|resource adequacy]], balancing and reserves, [[Ride-Through|ride-through]], [[Voltage Stability|voltage stability]], angular stability and oscillations as high priority, with frequency stability and cyber security medium, and power quality low. It sets no MW threshold and proposes no requirement, only further work by NERC groups.

## Question

What characteristics set emerging [[Large Load|large loads]] apart from traditional load, and which reliability risks do those characteristics pose to the North American [[Bulk Power System|bulk power system]]?

## Method

Task force white paper drafted by contributors from utilities, [[Independent System Operator|ISOs]], [[North American Electric Reliability Corporation|NERC]], labs, consultants and vendors. It combines a classification of load types, a voluntary sample of existing large-load rules, an informal survey on size thresholds, published event reviews, example field recordings, and one illustrative stability simulation. Risks are ranked in three tiers by reference to NERC's risk framework, without published scores. Read in full: all 49 pages; figures are images and were not readable.

## Findings

- The task force defines a [[Large Load|large load]] by its potential to pose reliability risks to the [[Bulk Power System|bulk power system]] through demand, operating characteristics or other factors, at a single site behind one or more [[Interconnection|interconnection]] points. As of July 2025 it had set no MW threshold. (p. 9)
  > The LLTF has not yet provided a MW threshold
- Existing large-load thresholds differ and rest mainly on [[Peak Demand|peak demand]]: 75 MW in [[Electric Reliability Council of Texas|ERCOT]] (20 MW if co-located with generation, under its interim process), 100 MW for a ring bus at [[Dominion Energy|Dominion]], and in NYISO 10 MW at 115 kV or above or 80 MW below that voltage. [[ISO New England|ISO-NE]] had no large-load definition. Dominion also limits load connected to a single substation to 300 MW. (p. 17)
  > those with a load of 10 MW or greater connecting at a voltage level of 115 kV or above
- In an informal November 2024 survey of task force participants, most called a load large above 50 MW and the most common single figure was 75 MW. The authors warn that one number could lead developers to size just below it, and that the effect of a given size depends on voltage level and local system. (p. 18)
  > the single size number most commonly suggested was 75 MW
- On July 10, 2024, a failed lightning arrestor on a 230 kV line in the [[Eastern Interconnection]] caused multiple faults within 82 seconds. About 1,500 MW of load, primarily data centers, dropped through customer-side protection and controls, not [[Utility Disconnection|utility disconnection]]. Frequency rose to 60.053 Hz and returned to 60.0 Hz within four minutes. (p. 31)
  > This sudden load loss caused frequency to rise to 60.053 Hz
- The size of the interconnection changes the harm from the same MW loss. The Eastern Interconnection has the most [[Inertia|inertia]] and frequency-responsive generation; the paper gives a rise of about 235 mHz in ERCOT as an example for load losses of a similar size. (p. 31)
  > a ~235 mHz rise in the [[Texas Interconnection|ERCOT Interconnection]]
- The trip mechanism can sit inside the customer's plant. Some data centers may switch to backup power after three transient voltage disturbances within one minute, as seen in the eastern event. The purpose is to protect the customer's process or equipment, but at scale the lost load disturbs the grid. (p. 29)
  > data centers may switch to backup power systems after three transient voltage disturbances within one minute
- Field examples of fast ramps in North America: a [[Data Center|data center]] fell from about 450 MW to about 40 MW in 36 seconds, and a crypto mine ramped down 298 MW in 25 seconds on an operator instruction, after a control issue had caused [[Real Power|real power]] oscillations of about 25 MW peak to peak (p. 27). (p. 26)
  > ramping down from about 450 MW to about 40 MW within 36 seconds
- [[AI Training Workload|AI training]] has its own load shape, with rapid swings between compute and checkpoint-saving phases. In a recording of a 50 MW block of a 200 MW site, supplied by EdgeTunePower, demand moved at 1.9 [[Per-Unit Voltage|per unit]] per second for about 250 milliseconds. Current [[AI Inference Workload|AI inference]] does not show these ramps, and traditional data centers are relatively static. The paper says [[xAI]]'s Colossus site in Memphis can change load by 35 to 70 MW or more within a minute (p. 27). (p. 13)
  > the demand changes at a rate of 1.9 p.u. per second for about 250 milliseconds
- As of July 2025, large-load developers, owners and operators were not required to register with [[North American Electric Reliability Corporation|NERC]], so they were not required to follow its Reliability Standards. Operators have cited multiple events in the Eastern Interconnection and ERCOT where getting information from the load customer was difficult. (p. 22)
  > large loads are not required to adhere to Reliability Standards
- ERCOT had 136 GW of large load in its [[Interconnection Queue|interconnection queue]] as of April 28, 2025, with energization dates from 2025 through 2030, against a historic peak of about 85 GW. The paper says some proposed loads are shopped across regions or canceled, but names under-forecasting as the primary reliability risk in planning. (p. 23)
  > had 136 GW of large load in its interconnection queue
- Load can arrive faster than supply. The paper cites 12 to 18 months to construct an individual data center building (a Virginia legislative study) against a median of nearly 5 years from interconnection request to operation for generators ([[Lawrence Berkeley National Laboratory]], 2024), and up to 10 years for a new transmission line. (p. 23)
  > the median duration from interconnection request (IR) to commercial operations date ([[Commercial Operation Date|COD]]) is nearly 5 years
- Flexibility during peak hours could reduce part of the adequacy risk, but the authors expect most computational and other large loads to request [[Firm Transportation|firm service]]. If demand exceeds generation and all reserves are used, manual load shedding may be needed. (p. 23)
  > large loads are expected to request firm service
- Price response is uneven. In an ERCOT analysis a handful of large loads were highly responsive to high prices, while another handful curtailed less than half of their demand. A large portion of ERCOT's large loads at that time were crypto mines, which are more price sensitive than cloud data centers. (p. 25)
  > another handful of large loads curtailed less than half of their demand when prices were high
- Losing load during a fault can break generator synchronism. After a fault, load provides much of the braking force that slows accelerating generators. If large loads trip and stay off, generators may be unable to stop accelerating. The paper adds that new plants sited near large loads because of transmission limits are especially exposed. Filters in some large loads also feed [[Reactive Power|reactive power]] to the grid, which can reduce the stability margin of nearby generators (p. 33). (p. 32)
  > reverses this acceleration and prevents a [[Angular Instability|loss of synchronism]]
- Large loads can also create oscillations. In 2023, power electronics at a large Midwest data center disturbed the grid once per second, and each disturbance set off a relatively well-damped 11 Hz ringdown. Risk is higher when the forcing matches a natural mode of the grid or of a turbine shaft. (p. 37)
  > A 1 Hz forced oscillation occurred when a natural frequency was stimulated
- Large loads can strain emergency plans. They may raise a transmission owner's under-frequency load-shedding obligation until shedding all its residential load is not enough, while tripping the large load itself could shed more than intended. The authors say reviewing these programs every five years may not be often enough. (p. 43)
  > must shed all its residential load but still cannot meet load-shed obligations
- In a [[Black Start Service|blackstart]], operators first restore small amounts of load, 10 to 15 MW in the paper's example. A large load without agreed internal segments, or one that raises demand without instruction, can pull down frequency or voltage and collapse the island. (p. 44)
  > small amounts of load (10–15 MW) are restored in a particular island
- Loads served only by their own [[Behind-the-Meter Generation|on-site generation]] still matter to the grid. If the generator trips and the load shifts to grid supply, the utility sees a rapid demand spike; without a formal interconnection agreement the load may simply be interrupted. Operators also have less visibility of such loads. (p. 20)
  > the utility supply sees a rapid demand spike, which may stress the transmission system
- The paper recommends a priority order. High: [[Resource Adequacy|resource adequacy]], balancing and reserves, [[Ride-Through|ride-through]], [[Voltage Stability|voltage stability]], angular stability, oscillations. Medium: demand forecasting, real-time coordination, transmission adequacy, frequency stability, cyber security, manual load-shed obligations and automatic under-frequency load shedding. Low: harmonics, voltage fluctuations, system restoration. (p. 45)
  > it is recommended that the risks be prioritized in the order shown
- The recommendations assign further NERC work, not duties for loads: assess gaps in standards and practices, write a guideline on mitigation, build a classification framework, approve load models for each load type, assess protection-system impacts, and study methods for judging resource adequacy risk. (p. 7)
  > should create and approve load models that can show the characteristics and risks

## Mental Models

- **Characteristics, not size:** Judge a [[Large Load|large load]] by a set of traits: connection speed, [[Peak Demand|peak demand]], demand profile, predictability, [[Ramp Rate|ramp rate]], power electronics, voltage sensitivity and internal segmentation. Then ask how each trait interacts with the local system, because the same MW can matter in one place and not in another.
- **Protection that is right for the customer can be wrong for the grid:** A [[Data Center|data center]] that moves to backup after repeated voltage dips protects its own service. If many nearby sites react to the same fault, they drop together, and the grid sees a loss that studies did not anticipate.
- **Load as a brake:** After a fault, generators have sped up and need load to slow them. Load that disappears during the fault removes the brake, so load loss is a stability problem for generators and not only a frequency problem.

## Limitations

- The paper identifies and ranks risks; it does not estimate their probability or cost, and it defers gaps in standards and mitigation to two later products.
- The three-tier ranking refers to exposure, scope, duration, impact and likelihood, but no scores or method details are shown.
- Existing large-load programs are covered only where organizations volunteered information, and the size survey was informal and limited to task force participants.
- Many contributors work for utilities, [[Independent System Operator|ISOs]], consultants or vendors with an interest in large-load rules. EdgeTunePower supplied the [[AI Training Workload|AI training]] recording and is also listed as a contributor.
- The cyber security section is described as theoretical, and the likelihood of attacks is not explored.
- Several statements are single examples: one Midwest oscillation, one crypto mine ramp, one simulation of generator instability. They show what can happen, not how often. The 2019 [[Eastern Interconnection]] oscillation in the paper came from a steam turbine, not a load.
- Forecast figures are secondary: the projection that data centers may use as much as 12% of US electricity by 2028, up from 4.4% in 2023, is the top end quoted from a [[Lawrence Berkeley National Laboratory]] report.
- Figures could not be read from the text, and the characteristics-to-risk table (Table B.1) lost its columns in extraction, so its mapping is not used.

## Implications

- [[Interconnection]] reviews that ask only for peak MW miss the traits this paper treats as decisive: [[Ride-Through|ride-through]] settings, ramp rates, load models and internal segmentation.
- Grid operators need to know in advance what makes a load move, whether price, emissions or a training schedule, or they may use more balancing reserves than expected.
- Co-siting new generation with a [[Large Load|large load]] to avoid transmission upgrades does not remove stability risk, on the paper's reasoning, because the same transmission limits can affect the new plant's ability to stay in synchronism.
- Load-shedding and restoration plans need updating as single customers grow to hundreds of MW or more.

## Concepts

- [[Large Load]]
- [[Computational Load]]
- [[Large Load Loss Event]]
- [[Load Ride-Through]]
- [[Uninterruptible Power Supply Transfer]]
- [[Bulk Power System]]
- [[Resource Adequacy]]
- [[Voltage Stability]]
- [[Angular Instability]]
- Forced Oscillation
- Power Electronic Load
- [[Ramp Rate]]
- [[Area Control Error]]
- [[Underfrequency Load Shedding]]
- [[Black Start Service]]
- [[Cryptocurrency Mining Load]]
- [[AI Training Workload]]
