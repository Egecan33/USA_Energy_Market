---
type: paper
title: Turning AI Data Centers into Grid-Interactive Assets Results from a Field Demonstration in Phoenix, Arizona
authors:
- Philip Colangelo
- Ayse Kivilcim Coskun
- Jack Megrue
- Ciaran Roberts
- Shayan Sengupta
- Varun Sivaram
- Ethan Tiao
- Aroon Vijaykar
- Williams, Chris
- Daniel C. S. Wilson
- Zack MacFarland
- Daniel Dreiling
- Nathan Morey
- Anuja Ratnayake
- Baskar Vairamohan
year: 2025
venue: arXiv (Cornell University)
doi: 10.48550/arxiv.2507.00909
url: https://arxiv.org/abs/2507.00909
importance: recent
fulltext: true
pillars:
- demand-load-growth
- storage-flexibility
- reliability-resilience
tags:
- pillar/demand-load-growth
- pillar/storage-flexibility
- pillar/reliability-resilience
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

Philip Colangelo, Ayse Kivilcim Coskun, Jack Megrue, Ciaran Roberts, Shayan Sengupta, Varun Sivaram, Ethan Tiao, Aroon Vijaykar, Williams, Chris, Daniel C. S. Wilson, Zack MacFarland, Daniel Dreiling, Nathan Morey, Anuja Ratnayake, Baskar Vairamohan (2025). *Turning AI Data Centers into Grid-Interactive Assets: Results from a Field Demonstration in Phoenix, Arizona*. arXiv (Cornell University).

[doi:10.48550/arxiv.2507.00909](https://doi.org/10.48550/arxiv.2507.00909)

## Summary

[[Emerald AI]], with [[NVIDIA]], [[Salt River Project]] and [[Electric Power Research Institute|EPRI]] as co-authors' employers, reports a field trial of its software, Emerald Conductor, on a 256-GPU cluster in an [[Oracle]] cloud [[Data Center|data center]] in Phoenix. The question is whether AI computing can act as [[Demand Response|demand response]] without batteries, new hardware or broken service promises.

Each job was given a flexibility tier, from Flex 0 (no slowdown allowed) to Flex 3 (up to 50% lower average throughput over three to six hours). The software then slowed, paused or shrank flexible jobs, guided by a simulator built on advance profiles of each job. The utilities set the test: cut power 25% below average base load during the peak, hold it for three hours, ramp over 15 minutes and avoid a rebound above the earlier baseline.

The authors report that the cluster met these terms on May 1, 2025, for [[Arizona Public Service]]'s [[Peak Demand|system peak]], and on May 3 for Salt River Project's. It also followed a re-creation of California's August 2020 emergency, with a 15% cut followed by a further 10%. Across 33 experiments and 212 jobs they report no service violations, and a simulator error of 4.52%.

They argue that such flexibility could speed [[Interconnection|interconnection]], avoid upgrades and earn demand response payments, and they cite outside research that it could unlock up to 100 GW of data center capacity in the US. They also state limits. Strict-latency jobs such as real-time inference were not touched, one cluster cannot show system-level effects, and economic viability in grid programs is left to later work.

## Question

Can software that schedules and throttles AI jobs deliver a sustained, utility-specified power reduction from a GPU cluster without breaking service commitments, hardware changes or energy storage?

## Method

Field demonstration on 256 [[NVIDIA]] A100 GPUs (32 nodes of 8) in [[Oracle]]'s Phoenix cloud region, run through Databricks MosaicML. Four workload mixes of training, fine-tuning and inference on MPT and LLaMA models were tagged with flexibility tiers. Each job was profiled in advance, and a simulator chose among power capping, job pausing and GPU reallocation under a greedy or a fair rule. Two live events tracked local utility peaks, one test re-created the August 2020 [[California Independent System Operator|CAISO]] emergency, and 33 experiments of 3 to 6 hours were run in total. GPU power was read with NVIDIA-SMI and throughput with custom scripts. There is no cost analysis and no outside verification is described. All 10 pages were read.

## Findings

- The authors report that a 256-GPU cluster in a commercial cloud [[Data Center|data center]] in Phoenix reduced its power use by 25% for three hours during peak grid events while keeping AI service guarantees, using software only. (p. 1)
  > the trial achieved a 25% reduction in cluster power usage for three hours during peak grid events
- The utilities set the test terms: cut power 25% relative to average base load during the peak, hold the cut for three hours, ramp down and up over 15 minutes, and stay below the pre-event baseline afterwards to avoid a rebound. The two live events were May 1, 2025 ([[Arizona Public Service]] peak) and May 3, 2025 ([[Salt River Project]] peak). (p. 3)
  > sustain the reduction for 3 hours, and ramp down and up gracefully over 15 minutes
- Jobs were tagged in four tiers of allowed average throughput loss over a 3 to 6 hour period: Flex 0 none, Flex 1 up to 10%, Flex 2 up to 25% and Flex 3 up to 50%. The tiers were set with industry partners and are proposed as a basis for future service agreements. (p. 3)
  > Flex 0: no performance reduction (strict SLA)
- The field trial covered 33 experiments of three to six hours each and 212 individual jobs. The authors say every experiment reached the required power reduction and met job-specific service requirements. (p. 3)
  > a total of 33 experiments (each 3-6 hours long)
- In a re-creation of [[California Independent System Operator|CAISO]]'s August 2020 emergency, the cluster followed an initial 15% curtailment and then a further 10% step-down, for 25% in total. This was a synthetic event run as part of the trial, not a response to a live CAISO instruction. (p. 3)
  > responded to an initial 15% curtailment followed
- The simulator that guides the software predicted power with a root-mean-square error of 4.52% relative to average experiment power. The relationships it used came from profiling each job before the events. (p. 3)
  > achieved 4.52% root-mean-square error (RMSE)
- Three controls were used: capping GPU power through frequency scaling, pausing jobs, and cutting the number of GPUs a job uses. Combining power capping with pausing and spreading the slowdown across jobs in proportion to their tiers (DVFS + Job Pausing, Fair) gave the best balance between throughput and number of jobs affected. The Salt River Project event used that policy; the Arizona Public Service event used pausing and reallocation without power capping. (p. 7)
  > DVFS + Job Pausing, Fair provided the best
- Sensitivity to power caps depended on the type of work. Model pre-training lost more throughput in the middle range of power caps than fine-tuning and inference did, while the number of GPUs assigned made little difference. (p. 6)
  > more sensitive in the mid-range of power caps
- Not all AI work was flexible in the trial. Flex 0 jobs such as real-time inference, streaming and model serving were left unmodified, so the reductions came from batch-style training, fine-tuning and inference that could be slowed or paused. In the workload table (p. 8), Flex 0 jobs held 6, 14, 0 and 4 of the 32 nodes in the four job mixes, so between 56% and 100% of the nodes ran jobs tagged as flexible (shares calculated from the table). (p. 6)
  > “Flex 0” jobs such as real-time inference
- Power was measured at the GPUs with [[NVIDIA]]'s own tool. The paper does not report cooling, networking or whole-facility power, so the 25% applies to the GPU cluster and not to the data center. (p. 7)
  > We measured power consumption of GPUs via
- Citing outside studies, the authors say that cutting AI data center power by roughly 25% for up to 200 hours a year could unlock up to 100 GW of new US data center capacity without extensive new generation or transmission. The trial itself does not test this. (p. 4)
  > 100 GW of new data center capacity in the
- The authors argue that software flexibility may speed [[Interconnection|interconnection]] and siting approvals, avoid expensive upgrades and earn [[Demand Response|demand response]] credits in capacity or ancillary markets. The paper offers no measured price, payment or [[Avoided Cost|avoided cost]] for this. (p. 6)
  > Flexibility may accelerate data center
- The authors say a single cluster cannot show system-level effects. They call for larger deployments with full data center measurement and several zones, and leave day-ahead demand response, [[Frequency Regulation|frequency regulation]] and economic viability to future work. (p. 6)
  > fully understand system-level impacts, larger-scale

## Mental Models

- **Sell slowness in tiers:** Instead of asking whether a [[Data Center|data center]] is flexible, tag each job with the slowdown its user will accept over a set window. How much power can be cut then depends on the mix of tiers, and the operator can meet a grid request without touching strict jobs. The authors add that users would need a reason to opt in, such as lower cost or better access to computing.
- **Concentrate or spread the slowdown:** A greedy rule hits the most flexible jobs first and affects the fewest jobs. A fair rule spreads the slowdown more evenly over all jobs, in proportion to their limits. In the trial, pausing with a greedy rule touched the fewest jobs, and frequency scaling with a fair rule gave the best average throughput.
- **Four parts of a useful curtailment:** The utilities asked for more than a drop in load: a set depth (25% below average base load), a set duration (three hours), a controlled ramp (15 minutes) and no rebound above the earlier baseline at the end. A flexibility claim can be checked against each part separately.

## Limitations

- Most authors, including the corresponding author, work for [[Emerald AI]], which makes the software being tested. Others work for [[NVIDIA]], [[Salt River Project]] and [[Electric Power Research Institute|EPRI]]. The paper is an arXiv preprint dated July 1, 2025.
- The scale is small: one cluster of 256 GPUs, with chart axes that top out near 100 kW. Results may not carry over to a full facility or to other hardware, and the authors call for larger tests.
- Job mixes and flexibility tags were chosen by the authors with industry partners, not taken from customers' actual contracts. Flex 3 jobs were allowed to lose up to half their throughput.
- Power was read from the GPUs, so cooling and other facility load are outside the measurement.
- Jobs were profiled in advance, and the team tracked grid load to identify the coming peaks. The paper does not report tests with unfamiliar jobs or without notice.
- Checkpointing cost when pausing jobs was treated as negligible because events were rare and training runs are long. Frequent events could change that (inference).
- The paper gives no cost, compensation or lost-output figures and no table of results for the 33 experiments.

## Implications

- Treat this as evidence that sustained software curtailment of batch AI work is technically possible, and look elsewhere for its price and scale.
- When a [[Data Center|data center]] claims flexibility, ask what share of its jobs can be slowed, by how much, for how long, and whether the figure is for GPUs or the whole site.
- The authors suggest utilities and system operators could offer flexible AI data centers faster [[Interconnection|interconnection]], lower tariffs and flexibility payments.
- The 100 GW figure belongs to the cited [[System Headroom|headroom]] studies and should be credited to them, not to this trial.

## Concepts

- [[Flexible Data Center]]
- [[Demand Response]]
- [[Emergency Demand Response]]
- [[Load Flexibility]]
- [[Temporal Flexibility]]
- [[Spatial Flexibility]]
- [[AI Training Workload]]
- [[AI Inference Workload]]
- [[Data Center]]
- [[Curtailment-Enabled Headroom]]
- [[System Headroom]]
- [[Coincident Peak]]
- [[Peak Demand]]
- [[Speed to Power]]
- [[Large Load Interconnection]]
- [[Ancillary Service]]
- [[Frequency Regulation]]
- GPU Power Capping
- Flexible Compute Service Tier
