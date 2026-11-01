---
type: paper
title: Developing reliable hourly electricity demand data through screening and imputation
authors:
- Tyler Ruggles
- David J. Farnham
- Dan Tong
- Ken Caldeira
year: 2020
venue: Scientific Data
doi: 10.1038/s41597-020-0483-x
url: https://doi.org/10.1038/s41597-020-0483-x
importance: core
fulltext: false
pillars:
- data-analytics
- grid-fundamentals
tags:
- pillar/data-analytics
- pillar/grid-fundamentals
status: seed
generated: true
created: '2026-11-02'
updated: '2026-11-02'
---

[[Tyler Ruggles]], David J. Farnham, Dan Tong, Ken Caldeira (2020). *Developing reliable hourly electricity demand data through screening and imputation*. Scientific Data.

[doi:10.1038/s41597-020-0483-x](https://doi.org/10.1038/s41597-020-0483-x)

## Why It Matters

Finds 2.2 percent of [[Energy Information Administration|EIA]] hourly [[Balancing Authority|balancing authority]] demand data missing and 0.5 percent negative or outlying, then screens and imputes a continuous series, the essential paper for anyone using [[Hourly and Daily Balancing Authority Operations Report|EIA-930]].

## Abstract

Electricity usage (demand) data are used by utilities, governments, and academics to model electric grids for a variety of planning (e.g., capacity expansion and system operation) purposes. The U.S. [[Energy Information Administration]] collects hourly demand data from all balancing authorities (BAs) in the contiguous United States. As of September 2019, we find 2.2% of the demand data in their database are missing. Additionally, 0.5% of reported quantities are either negative values or are otherwise identified as outliers. With the goal of attaining non-missing, continuous, and physically plausible demand data to facilitate analysis, we developed a screening process to identify anomalous values. We then applied a Multiple Imputation by Chained Equations (MICE) technique to impute replacements for missing and anomalous values. We conduct cross-validation on the MICE technique by marking subsets of plausible data as missing, and using the remaining data to predict this "missing" data. The [[Mean Absolute Percentage Error|mean absolute percentage error]] of imputed values is 3.5% across all BAs. The cleaned data are published and available [[Open-Access Transportation|open access]]: https://doi.org/10.5281/zenodo.3690240.
