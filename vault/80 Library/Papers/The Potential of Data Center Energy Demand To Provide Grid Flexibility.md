---
type: paper
title: The Potential of Data Center Energy Demand To Provide Grid Flexibility
authors:
- Constance Crozier
- Matthew Liska
year: 2025
venue: Current Sustainable/Renewable Energy Reports
doi: 10.1007/s40518-025-00258-9
url: https://doi.org/10.1007/s40518-025-00258-9
importance: recent
fulltext: true
pillars:
- storage-flexibility
- demand-load-growth
tags:
- pillar/storage-flexibility
- pillar/demand-load-growth
signal: 3
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

Constance Crozier, Matthew Liska (2025). *The Potential of [[Data Center]] Energy Demand To Provide Grid Flexibility*. Current Sustainable/Renewable Energy Reports.

[doi:10.1007/s40518-025-00258-9](https://doi.org/10.1007/s40518-025-00258-9)

## Summary

Crozier and Liska review research on whether data centers can provide grid flexibility, focusing on compute centers, where they see the fastest growth in power use. They list five mechanisms: using backup power systems for reserve services, rerouting jobs between sites, smarter job scheduling, lowering chip clock rates, and pre-cooling. Rerouting and scheduling dominate the academic literature. In the authors' own test, underclocking one A100 GPU cut power 40% for a 22% loss of raw performance.

The review's main argument is economic. A GPU rents for about $2 an hour, while average use on the Frontier supercomputer implies 0.32 kW per GPU, so power costs under $0.04 of that hour. The electricity price at which energy cost outweighs the job is $6,250 (printed per MW), a level they say has only been reached in extreme events such as the Texas blackout. Better scheduling may therefore raise total consumption, because centers would use it to run more jobs. A survey of owners in China also found general resistance; single respondents cited low sensitivity to power prices and the risk of committing backup power.

Bitcoin mining is more price sensitive, with a break-even of $790 on the same basis, but it mostly runs on specialized hardware in separate facilities, and the authors call it a controversial source of flexibility. They propose two incentives instead: dynamic prices that pay users for accepting non-ideal job conditions, and cheaper [[Interconnection|interconnection]] for new centers in return for contracted flexibility. Total potential remains very hard to estimate, they say, because few compute centers publish utilization or energy data.

## Question

What is known about the mechanisms, scale, cost and incentives for data centers to provide flexibility to the electric grid?

## Method

Short literature review (6 pages, 26 references) plus two simple pieces of the authors' own evidence: an underclocking test on a single A100 GPU running the H-AMR astrophysics code, and a break-even electricity price computed from a $2 per hour GPU rental rate and average power use on the OLCF Frontier supercomputer. No market data, operator data or simulation of grid value.

## Findings

- Crozier and Liska (2025) conclude that many mechanisms for [[Flexible Data Center|data center flexibility]] have been proposed, but comparatively little is understood about the potential scale or cost. (p. 1)
  > many researchers propose mechanisms for increasing data center flexibility, comparatively little is
- Break-even calculation: a GPU rents for about $2 per hour (before discounts for large users) and draws an average of 0.32 kW, so at average energy prices electricity is less than $0.04 of that $2. The rental rate carries no citation; the power figure is an average implied by data from the OLCF Frontier supercomputer. (p. 5)
  > On average a GPU is rented out at $2/hr (with potential
- The authors put the electricity price at which energy cost outweighs a GPU job at $6,250, printed as per MW. They say this level has historically been hit only during extreme events such as the Texas blackout. The arithmetic ($2 divided by 0.32 kW for one hour) gives $6,250 per MWh, so the printed unit appears to mean MWh. (p. 5)
  > $6,250/MW– a price which has only historically been hit
- From that break-even the authors infer that, with electricity price as the only incentive, data centers would almost always be better off taking more jobs than providing flexibility. They consider routine price-based [[Energy Arbitrage|energy arbitrage]] by data centers unlikely. (p. 5)
  > would almost always be incentivized to take additional
- Better job scheduling can work against the grid: the algorithms that would allow load shifting also let a center use its own hardware more fully, which could raise total power consumption. Studies that count only the operator's direct costs leave out the opportunity cost of jobs not taken. (p. 5)
  > possibly increase the total power consumption
- Underclocking test by the authors: one A100 GPU running an astrophysics code used 40% less power at a 22% loss of raw performance. They argue clock-rate control could serve underused centers or cut power sharply in extreme events, but it is not used today because users submit fixed-duration jobs and expect consistent performance. (p. 3)
  > a 40% drop in power consumption at a 22% drop in raw
- Using a [[Data Center|data center]]'s uninterruptible power supply for [[Frequency Regulation|regulation]] or reserve service creates a conflict: the center must commit to put the grid service ahead of its own supply in an emergency. One respondent in a survey of owners in China said centers would be unwilling for this reason. (p. 3)
  > service over local power supply in an emergency event
- Data centers spend 20% to 40% of their energy on cooling, by the authors' figure (no citation given). Several already cut power use in peak hours by pre-cooling a large volume of coolant. (p. 3)
  > Data centers expend 20–40% of their energy on cooling
- A survey of data center owners in China, as reported in the review, found them generally resistant to providing flexibility. One respondent said very few centers are sensitive to electricity price compared with the revenue from processing jobs. The reference printed for this survey is a paper on 5G networks, so the source could not be confirmed from the text. (p. 4)
  > In general, data center owners were resistant to
- A 2024 preprint by Zhou and co-authors, based on computing traces from 14 high-performance computing sites, suggests AI-focused data centers may be better suited to flexibility than general-purpose clusters. It models maximum job delays of 10% or 20% and assumes any job could be delayed, so the review treats its estimate as an upper bound. (p. 4)
  > data centers may be especially well suited to provide
- The two flexibility types split by center type. Internet data centers can reroute requests to other sites at very low cost but must compute almost instantly, so they cannot help with timing. Compute centers queue jobs and can delay them, but they aim to run near full capacity. (p. 5)
  > instantaneous tasks, and thus can’t help with the temporal
- Bitcoin mining may be more price sensitive: at the Bitcoin value when the paper was written, energy cost exceeds revenue at $790, again printed per MW. The figure is for mining that now mostly runs on specialized chips in separate facilities, since GPU mining is rarely profitable. (p. 5)
  > energy cost exceeds the revenue at $790/MW
- The authors call crypto mining a controversial source of flexibility: new mining sites add total load, coin prices are volatile, and they see a relative lack of societal benefit. (p. 6)
  > benefit makes this a controversial source of flexibility
- Proposed incentive for centers, which the authors say are sensitive to often very high connection costs: discounted [[Interconnection|interconnection]] costs for new data centers in return for contracted flexibility, for example a set annual number of demand-reduction calls. The authors offer it as a possibly more promising avenue than electricity prices and give no cost or value estimate. (p. 6)
  > to negotiate discounted interconnection costs for new data
- Proposed incentive for users: dynamic job prices, where users state how much less they would pay to run on other hardware or node counts and centers post discounts for non-ideal terms. Today the usual reward is only a vague promise that a job may start sooner, so few users offer flexibility. The schedulers needed do not exist yet, the authors say. (p. 5)
  > that providing dynamic prices to users has the potential to
- The review cites a [[Duke Energy|Duke]] University study suggesting up to 76 GW of load could be added to the US system without more generation if a relatively small number of interruptions is accepted, and warns that this first-order figure should be read as an upper bound. (p. 2)
  > number of interruptions, up to 76GW of load could be added
- The authors say total data center flexibility is very hard to estimate because very few compute centers share public information on utilization or energy demand, and the large number of users makes workload performance data difficult to gather. (p. 5)
  > centers because very few compute data centers share public

## Mental Models

- **Break-even power price of a compute job:** Divide the revenue of a running chip-hour by its energy use. Below that electricity price the center earns more by running the job than by cutting load. With the paper's inputs, $2 per GPU-hour and 0.32 kW give $6,250 per MWh (unit corrected by the miner from the printed per MW).
- **Flexibility has to beat the opportunity cost of more jobs:** A center operator compares the payment for flexibility with the income from the jobs it could run instead, not only with the direct cost of shifting. Tools that make shifting possible also make fuller use of the hardware possible.
- **Location or time:** Ask which kind of flexibility a center can offer. Interactive services can move between sites but not in time. Queued compute can move in both, but the centers running it aim to stay near full capacity.

## Limitations

- The break-even price rests on one rental rate with no citation and one average power figure from the Frontier supercomputer, not on commercial AI [[Data Center|data center]] data. The abstract calls this real energy usage data.
- The comparison uses GPU power only as described; the text does not say whether cooling, networking or other facility load is included in the 0.32 kW.
- Break-even prices are printed as $/MW. The authors' own inputs imply $/MWh; this extraction keeps the printed figures and flags the unit.
- The references printed for the owner survey in China and for the backup-power mechanism (8 and 9) are 5G network papers, and reference 11 repeats reference 8. The survey evidence cannot be traced from this text.
- The underclocking result comes from one GPU and one scientific code, H-AMR, on which co-author Liska is the lead author of the cited paper. It is not a test of [[AI Training Workload|AI training]] or inference.
- The conclusion says internet data centers have "a lot of latency", while page 1 says their tasks need low latency. The meaning is probably tolerance for rerouting, but the text does not settle it.
- The review does not describe how papers were searched or selected, and it gives no estimate of total flexible MW.

## Implications

- Studies that assume data centers respond to wholesale energy prices should state the revenue per MWh of the workload they model.
- Demand-side programs for AI centers may work better when tied to connection terms than to energy prices, on the authors' reading.
- Crypto mining response should be modelled separately from GPU center response, because the hardware, the facilities and the break-even price differ.

## Concepts

- [[Flexible Data Center]]
- [[Load Flexibility]]
- [[Temporal Flexibility]]
- [[Spatial Flexibility]]
- [[Demand Response]]
- [[Cryptocurrency Mining Load]]
- [[Data Center Utilization]]
- [[Large Load Interconnection]]
- Compute Clock-Rate Modulation
