---
type: paper
title: Carbon-Aware Computing for Datacenters
authors:
- Ana Radovanović
- Ross Koningstein
- Ian Schneider
- Bokan Chen
- Alexandre Duarte
- Binz Roy
- Diyue Xiao
- Maya Haridasan
- Patrick Hung
- Nick Care
- Saurav Talukdar
- Eric Mullen
- Kendal Smith
- MariEllen Cottman
- Walfredo Cirne
year: 2022
venue: IEEE Transactions on Power Systems
doi: 10.1109/tpwrs.2022.3173250
url: https://doi.org/10.1109/tpwrs.2022.3173250
importance: core
fulltext: true
pillars:
- demand-load-growth
- storage-flexibility
tags:
- pillar/demand-load-growth
- pillar/storage-flexibility
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

Ana Radovanović, Ross Koningstein, Ian Schneider, Bokan Chen, Alexandre Duarte, Binz Roy, Diyue Xiao, Maya Haridasan, Patrick Hung, Nick Care, Saurav Talukdar, Eric Mullen, Kendal Smith, MariEllen Cottman, Walfredo Cirne (2022). *Carbon-Aware Computing for Datacenters*. IEEE Transactions on Power Systems.

[doi:10.1109/tpwrs.2022.3173250](https://doi.org/10.1109/tpwrs.2022.3173250)

## Summary

The paper describes a system [[Google]] runs in production to move delay-tolerant computing to hours when the local grid is less carbon intensive. It works through one lever. Each evening an optimizer sets a Virtual Capacity Curve for every cluster, an hourly limit on computing resources for the next day. The job scheduler then simply sees less capacity in carbon-heavy hours, so flexible jobs wait. Work such as data processing, simulation and machine learning can wait if it finishes within 24 hours. Search, Maps, YouTube and cloud customers' virtual machines are not touched.

The optimizer minimizes a weighted sum of expected carbon and daily power peaks. It must keep each cluster's daily flexible work constant, respect circuit breaker and contract limits, and miss the daily work target no more than about one day a month. That reliability rule means planning on the 97th percentile of demand, so clusters with less predictable load can be shaped less.

The results are modest. In one example cluster [[Load Flexibility|flexible load]] fell by about half in peak carbon hours, and in a second the capacity curve fell by almost half, but total power fell only about 8%, for six hours in the first and three in the second. In a randomized experiment on one campus from February 2021, average cluster power fell 1-2% in the highest-carbon hours. The paper gives no figure for emissions avoided.

All the authors work for Google, which funded the study. They present the method as easy for other operators to adopt and say shifting work between locations comes next.

## Question

Can a hyperscale operator shift flexible computing in time, across its whole fleet and in production, to cut carbon and peak power without breaking its service commitments?

## Method

System description with operational data. Daily pipelines forecast cluster load (weighted moving averages plus a linear correction for the previous day), map CPU use to power with piecewise linear models, and take hourly average [[Carbon Intensity|carbon intensity]] forecasts from Tomorrow (electricityMap). A risk-aware optimizer then sets hourly capacity limits. The evidence is forecast errors over three months, two illustrative clusters on one day, and a controlled experiment on one campus: from February 12, 2021, each cluster was randomly assigned each day, with 50% probability, to be shaped or not.

## Findings

- In a randomized experiment on one [[Google]] campus starting February 12, 2021, average cluster power fell 1-2% in the highest-carbon hours on days when shaping was active, compared with the same clusters on unshaped days. Each cluster had a 50% chance of being shaped on any day. (p. 10)
  > drops by 1-2% during the highest carbon hours, compared to
- The control is a Virtual Capacity Curve: an hourly limit on a cluster's computing resources, set a day ahead. Lower limits in carbon-heavy hours stop the scheduler from starting as many flexible jobs, which wait in a queue. The scheduler itself does not change, and the authors say other operators could therefore adopt the method easily. (p. 4)
  > a Virtual Capacity Curve (VCC), which artificially limits the
- Only part of the load can move. Flexible work includes data compaction, machine learning, simulation and data processing that tolerates delay as long as it finishes within 24 hours. User-facing services such as Search, Maps and YouTube, and cloud customers' virtual machines, are treated as inflexible. The paper does not publish the flexible share. (p. 2)
  > tolerate delays as long as their work gets completed within 24
- The optimizer minimizes, over all clusters, expected carbon cost plus peak cost: λe times hourly [[Carbon Intensity|carbon intensity]] (kgCO2e/kWh) times forecast power, plus λp times each cluster's daily peak power. Hourly deviations of [[Load Flexibility|flexible load]] must sum to zero over the day, so work is moved and not cut. The internal weights are printed as λe = 40 and λp = 10, in $/kgCO2e and $/MW/day, and may change. (p. 7)
  > change. Currently, we have λe = 40 and λp = 10.
- Reliability sets the limit on shaping. A cluster may miss its daily flexible computing requirement no more than about one day a month, so each day's total capacity must cover the 97th percentile of forecast demand. If the limit is nearly reached two days in a row, one option is to stop shaping that cluster for about a week. (p. 7)
  > cannot be violated more often than one day per month when
- In example cluster X, the curve cut flexible load by roughly 50% in peak carbon hours, but total power fell only 8%, for about six hours. [[Effective Spare Capacity|Spare capacity]] held for forecast error put the curve about 18% above average load. (p. 9)
  > driving an 8% drop in power during the hours with peak carbon
- Predictable load is worth more. In example cluster Y, less certain forecasts put the curve about 33% above average load. The curve itself still dropped by almost 50% in peak carbon hours and power also fell roughly 8%, but for three hours and not six, so the carbon benefit was smaller. (p. 9)
  > average value of the VCC is about 33% higher than the average
- Google's load is predictable a day ahead in total. Median errors for inflexible use, total reservations and the reservations-to-usage ratio are under 10% for more than 90% of clusters. Daily flexible use has larger errors, and rare cases with very high errors, where shaping was inactive or ineffective, were left out of the chart. (p. 9)
  > are smaller than 10% for more than 90% of the clusters.
- The grid [[Signal Energy|signal]] is a forecast of average carbon intensity, not marginal emissions. It accounts for demand, generation and imports in each grid region. Its error over 6 to 32 hours ahead ranges from 0.4% to 26% across Google's locations. (p. 7)
  > where Google datacenters reside, ranges from 0.4% - 26% over
- Large and lasting limits leak. When the authors allowed bigger and longer cuts, some flexible jobs moved to other clusters, so daily work was no longer constant and total daily power in the shaped clusters fell slightly. The authors say this spontaneous shift may raise or lower emissions. (p. 10)
  > shifting to other locations may increase or decrease carbon
- Electricity prices are not in the objective. The system targets carbon and power peaks, and lower peaks reduce the need for future infrastructure. The authors note that generation cost could be added by users who face large hourly price swings. (p. 8)
  > in Fig. 4. Note that (6) does not seek to minimize electricity
- The system affects load in more than 20 Google data centers on four continents that use more than 15.5 TWh of electricity. Curves for all clusters are computed once a day at 6pm Pacific Time for the following Pacific Time day. The effect varies significantly by location. (p. 3)
  > load in more than 20 datacenters on 4 continents [33], consuming

## Mental Models

- **Shape the limit, not the job:** [[Google]] does not decide when each job runs. It lowers the hourly capacity the scheduler may use and lets the queue do the rest. The grid side and the computing side meet in one number per hour, so either can change without redesigning the other.
- **From [[Load Flexibility|flexible load]] to total power:** A deep cut in flexible load becomes a small cut in total power. The likely reason is that much of the load does not move (miner's inference; the paper does not state the flexible share). In one example cluster a 50% cut in flexible load gave 8% less power, and across a whole campus the average was 1-2% in the targeted hours. A flexibility claim should say which of these it means.
- **Forecast error uses up flexibility:** Capacity must cover the 97th percentile of demand to keep the service promise. The wider the forecast error, the higher the limit sits above real load and the less it can bind. Better prediction therefore creates more usable flexibility from the same jobs.

## Limitations

- The paper reports no emissions avoided, in tonnes or percent. The measured result is power in high-carbon hours.
- The experiment covers one campus, in normalized power. The text says two months but also describes the plotted lines as averages over one month (p.10).
- Clusters X and Y were chosen because they illustrate the role of predictability, on one selected day, so their 8% is not a typical result.
- The paper defines both average and marginal emissions, but the system uses average intensity and the paper does not test how the result would differ with a marginal [[Signal Energy|signal]].
- Jobs that leave a shaped cluster may land in an unshaped one. If this happened during the test it would affect the comparison between groups; the paper does not discuss it (reader's inference).
- The carbon weight is printed as λe = 40 with the unit $/kg CO2e. That equals $40,000 a tonne (reader's conversion), so the unit or scaling looks doubtful.
- All authors are [[Google]] employees, the work was supported by Google, and the flexible share of load is not disclosed. No outside check of the data is described.
- The paper does not measure any effect on the power system, such as prices, [[Peak Demand|peak demand]] on the grid or curtailment. It says future work should compare the method with other load shifting methods.
- All 11 pages were read. Equations extracted with broken layout, so formulas are described in words. Charts gave no values beyond those in the text.

## Implications

- Use 1-2% in the highest-carbon hours as the measured campus-level effect of this version, and do not quote the 50% or 8% figures without saying they come from two chosen clusters.
- A day-ahead hourly limit could carry signals other than carbon, such as price; the authors say price could be added to the objective (use for grid stress is this reader's inference).
- Estimates of [[Flexible Data Center|data center flexibility]] need two inputs that are often missing: the share of load that can wait, and how predictable that load is a day ahead.
- Read the result as shifting within 24 hours. It does not show that a [[Data Center|data center]] can cut its total energy use or stay down for days.

## Concepts

- Carbon-Aware Computing
- Virtual Capacity Curve
- Grid [[Carbon Intensity]]
- [[Temporal Flexibility]]
- [[Spatial Flexibility]]
- [[Load Flexibility]]
- [[Flexible Data Center]]
- [[Data Center]]
- [[Hyperscale Data Center]]
