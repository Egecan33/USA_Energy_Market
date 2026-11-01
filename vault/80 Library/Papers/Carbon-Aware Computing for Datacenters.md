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
fulltext: false
pillars:
- demand-load-growth
- storage-flexibility
tags:
- pillar/demand-load-growth
- pillar/storage-flexibility
status: seed
generated: true
created: '2026-11-02'
updated: '2026-11-02'
---

Ana Radovanović, Ross Koningstein, Ian Schneider, Bokan Chen, Alexandre Duarte, Binz Roy, Diyue Xiao, Maya Haridasan, Patrick Hung, Nick Care, Saurav Talukdar, Eric Mullen, Kendal Smith, MariEllen Cottman, Walfredo Cirne (2022). *Carbon-Aware Computing for Datacenters*. IEEE Transactions on Power Systems.

[doi:10.1109/tpwrs.2022.3173250](https://doi.org/10.1109/tpwrs.2022.3173250)

## Why It Matters

Describes [[Google]]'s production system for moving flexible compute against grid [[Carbon Intensity|carbon intensity]], published evidence from a hyperscaler that load can follow grid signals.

## Abstract

The amount of CO$_{2}$emitted per kilowatt-hour on an electricity grid varies by time of day and substantially varies by location due to the types of generation. Networked collections of warehouse scale computers, sometimes called Hyperscale Computing, emit more carbon than needed if operated without regard to these variations in [[Carbon Intensity|carbon intensity]]. This paper introduces [[Google]]’s system for global Carbon-Intelligent Compute Management, which actively minimizes electricity-based carbon footprint and power infrastructure costs by delaying temporally flexible workloads. The core component of the system is a suite of analytical pipelines used to gather the next day’s carbon intensity forecasts, train day-ahead demand prediction models, and use risk-aware optimization to generate the next day’s carbon-aware Virtual Capacity Curves (VCCs) for all [[Data Center|datacenter]] clusters across Google’s fleet. VCCs impose hourly limits on resources available to temporally flexible workloads while preserving overall daily capacity, enabling all such workloads to complete within a day with high probability. Data from Google’s in-production operation shows that VCCs effectively limit hourly capacity when the grid’s energy supply mix is carbon intensive and delay the execution of temporally flexible workloads to “greener” times.
