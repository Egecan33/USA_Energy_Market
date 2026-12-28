---
type: report
title: Wholesale Electricity Prices (WEP) Tool, Version 2026.1
publisher: Lawrence Berkeley National Laboratory
year: 2026
url: https://emp.lbl.gov/wholesale-electricity-prices-wep-tool
importance: core
fulltext: true
pillars:
- data-analytics
- wholesale-design
tags:
- pillar/data-analytics
- pillar/wholesale-design
signal: 3
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[Lawrence Berkeley National Laboratory]] (2026). *Wholesale Electricity Prices (WEP) Tool, Version 2026.1*.

[Source](https://emp.lbl.gov/wholesale-electricity-prices-wep-tool)

## Summary

This three-page ReadMe explains how [[Lawrence Berkeley National Laboratory]] builds the figures in its Wholesale Electricity Prices (WEP) tool, version 2026.1. It reports no price results. The authors' premise is that nodal price patterns are complex and are often obscured in regional average annual trends, so the tool lets users compare locations, regions and timeframes.

The tool has two layers. A map and a plot use clusters of nodes, defined as grid cells with 30 km sides, and show three metrics by year: average price, the percentage of hours with negative prices, and the mean of the 100 highest-priced hours. Each value is found per node first and then averaged across the nodes in the cell. Seven further plots work at the [[Independent System Operator|ISO]] or all-ISO level, with filters for ISO, season and year.

The note then sets out the choices behind the numbers. Prices are hourly locational marginal prices reported by each ISO and compiled through the commercial product [[Velocity Suite]]. All dollars are real and inflated to the most recent year. For most ISO-level price figures, the hourly ISO price is an average across all nodes, and only the all-ISO series is weighted by hourly load. The median figure instead takes the annual average at each node and then the median across nodes. Load and generation leave out part of the [[Energy Imbalance Market|energy imbalance market]] footprint. Storage output can be added for some ISOs and years, while storage charging is always inside total load.

A short passage on [[Negative Pricing|negative pricing]] argues that it is not necessarily a problem in itself, and lists why wind, solar and other generators may run through it.

## Question

What data and calculation choices stand behind the prices, [[Negative Pricing|negative price]] frequencies and load figures shown in [[Lawrence Berkeley National Laboratory|LBNL]]'s Wholesale Electricity Prices tool?

## Method

A ReadMe for an interactive tool, read in full (three pages). It describes data sources ([[Independent System Operator|ISO]]-reported hourly [[Locational Marginal Pricing|LMPs]], load and renewable generation, mostly compiled in the commercial product [[Velocity Suite]]), inflation adjustment, spatial clustering, averaging and weighting, time zones and the storage option. It has no empirical results, tables or statistical identification.

## Findings

- [[Lawrence Berkeley National Laboratory|LBNL]]'s WEP tool draws on hourly locational marginal prices reported by each [[Independent System Operator|ISO]] and compiled through the commercial product [[Velocity Suite]]. The note counts over 50,000 individual [[Locational Marginal Pricing|LMP]] nodes across the seven major ISOs and associated energy imbalance markets. (p. 2)
  > There are over 50,000 individual LMP nodes across the 7 major ISOs and associated energy imbalance markets.
- The authors built the tool because nodal wholesale price patterns are often hidden in regional average annual trends. It compares average prices, [[Negative Pricing|negative price]] frequency and extreme high prices across locations and years, and relates price patterns to generation and load. (p. 1)
  > those patterns are often obscured when looking at regional average annual pricing trends.
- The WEP map groups nodes into grid cells with 30 km sides. Each metric is calculated for every node first and then averaged across the nodes in the cell. The mean price of the 100 highest-priced hours is therefore an average of each node's own top 100 hours, not of one shared set of hours. (p. 3)
  > the average of the top 100 priced hours is found for each node, and then averaged across all nodes in the cluster to provide the final value.
- For WEP figures on the average daily cycle, prices under varying conditions and the 365X24 [[Heatmap|heatmap]], the ISO price in each hour is an average across all nodes in that ISO. Only the all-ISO series is weighted, using hourly load, so larger ISOs count for more. (p. 3)
  > For each ISO, an hourly average price across all nodes in the ISO was calculated. To generate the ‘All-ISO’ figures, the weighted ISO-average prices were found using weights based on hourly load
- The WEP tool measures negative pricing in two ways. The node cluster map shows the percentage of hours with negative prices in a year. The ISO plot of negative price frequency under varying conditions uses, for each hour, the fraction of the ISO's nodes with a negative price. (p. 3)
  > for each hour, the fraction of an ISO’s nodes containing a negative price was calculated.
- All WEP prices are in real dollars, inflated to the most recent year's dollar value. The note cites the Personal consumption expenditures index within the Bureau of Economic Analysis's table of Implicit Price Deflators for Gross Domestic Product. (p. 2)
  > All reported prices are reported in real, not nominal dollars.
- LBNL's figure of median wholesale prices, with 10th and 90th percentiles, shows spread across nodes, not across hours. The annual average is found at each node, and the median and percentiles are then taken across the nodes of an ISO, or of all seven ISOs. It exists on an annual basis only. (p. 3)
  > we found the annual average price at each node, and then found the median value across all nodes in an ISO
- WEP load and generation data cover each ISO but not the full energy imbalance regions, for example not all of the Western [[Energy Imbalance Market|Imbalance Market]]. The price nodes do extend to associated energy imbalance markets, so the price footprint and the load footprint differ. (p. 2)
  > generation and load are not included across the full energy imbalance regions
- WEP reports all times in local daylight time. For aggregated statistics it uses one average value for the duplicated hours that occur around the daylight savings change. (p. 3)
  > All times are in local daylight time.
- When the storage option is checked for the ISOs and years that offer it, WEP adds storage output to the wind and solar chart and subtracts it from [[Net Load|net load]]. The chart leaves out storage charging, which is always counted inside total load. (p. 3)
  > storage charging is always included in the total load, whether the storage option is checked or not.
- LBNL's authors write that negative pricing is not necessarily a problem in itself, since it gives generators more reason to cut output and batteries more reason to charge. Wind and solar may keep running for renewable energy credits or the [[Production Tax Credit|production tax credit]]. Other plants may run because of slow ramping, [[Ancillary Service|ancillary services]], shutdown costs or higher prices expected later. (p. 3)
  > Negative pricing is not necessarily, in and of itself, a problem in electricity markets.

## Mental Models

- **Ask what was averaged first:** WEP averages in a different order for different figures. The map finds a value per node and then averages within a cell, the [[Independent System Operator|ISO]] plots average nodes within each hour, and the median figure averages over the year at each node before ranking nodes. Two figures from the same prices can answer different questions.
- **Negative prices as an incentive [[Signal Energy|signal]]:** The note treats a [[Negative Pricing|negative price]] as a stronger version of a low positive price: it pushes generators to reduce output and batteries to charge. Which plants still run then reflects their credits, ramping speed, shutdown costs, [[Ancillary Service|ancillary service]] aims and expected later prices.

## Limitations

- This is a user guide, not a study. It gives no price levels, trends or findings about any market, and it does not test the claim that regional averages hide nodal patterns.
- The note says hourly [[Locational Marginal Pricing|LMP]] data but never says whether the prices are day-ahead or real-time.
- It does not state which years the tool covers, which [[Independent System Operator|ISOs]] and years have the storage option, or how nodes that appear or disappear between years are handled.
- Prices come through a commercial database, [[Velocity Suite]], so the node set cannot be rebuilt from this note alone.
- The node averages are described without load weights inside an ISO, so they are not a measure of what load paid. That reading is the miner's inference from the stated method.

## Implications

- Convert WEP prices or the comparison series to the same dollar year before setting them side by side, because the tool restates all years in the latest year's dollars.
- Name the exact WEP metric when citing [[Negative Pricing|negative pricing]]: a share of hours on the map, a share of nodes in the [[Independent System Operator|ISO]] plot.
- Treat the all-ISO series as load weighted across ISOs but averaged across nodes inside each one.

## Concepts

- [[Locational Marginal Pricing]]
- [[Pricing Node]]
- [[Negative Pricing]]
- [[Net Load]]
- [[Battery Energy Storage System]]
- [[Production Tax Credit]]
- [[Renewable Energy Certificate]]
