---
type: paper
title: Meteorological drivers of resource adequacy failures in current and high renewable Western U.S. power systems
authors:
- Srihari Sundar
- Michael Craig
- Ashley E. Payne
- David James Brayshaw
- Flavio Lehner
year: 2023
venue: Nature Communications
doi: 10.1038/s41467-023-41875-6
url: https://doi.org/10.1038/s41467-023-41875-6
importance: recent
fulltext: true
pillars:
- capacity-adequacy
tags:
- pillar/capacity-adequacy
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

Srihari Sundar, Michael Craig, Ashley E. Payne, David James Brayshaw, Flavio Lehner (2023). *Meteorological drivers of [[Resource Adequacy|resource adequacy]] failures in current and high renewable Western U.S. power systems*. Nature Communications.

[doi:10.1038/s41467-023-41875-6](https://doi.org/10.1038/s41467-023-41875-6)

## Summary

Sundar and co-authors ask which large-scale weather patterns put the Western US power system at risk of running short, and whether that changes as wind and solar grow. They build generator fleets for the [[Western Interconnection]] at about 9% (the fleet at the time), 30%, 45% and 60% wind and solar, for each of four weather years from 2016 to 2019. A Monte Carlo [[Resource Adequacy|resource adequacy]] model then finds the hours in which demand could exceed supply. Each risk hour is matched to one of nine summer circulation patterns drawn from 40 years of reanalysis data. The results focus on the California region (CAMX), the most exposed part of the system.

Three patterns, all high-pressure anomalies, account for 87% to 100% of risk hours and 96% to 100% of cumulative loss-of-load probability in every weather year. They bring heat, weak wind and mixed solar conditions, which raise demand and cut supply together. The [[Pattern Energy|pattern]] with the highest pressure anomaly becomes the more dominant driver at higher renewable shares.

In the 2019 case, going from 9% to 60% renewables cuts risk hours from 68 to 10, but the worst hourly loss-of-load probability rises from 0.27 to 0.63 and risk gathers between 6 and 8 p.m. Each fleet is adjusted with gas capacity to roughly the same annual reliability, so the study shows how risk moves, not whether renewables make the system more or less reliable.

The weather on August 14 and 15, 2020, when California had rotating outages, matches two of the three patterns. The authors propose using such patterns to choose stress periods for planning models, to guide climate downscaling, and to avoid scheduling maintenance when they are expected.

## Question

What large-scale circulation patterns drive the risk of regional [[Resource Adequacy|resource adequacy]] failures in the Western US, and how do these drivers change as wind and solar penetration rises?

## Method

A linked modeling chain, not an empirical study of outages. A deterministic [[Capacity Expansion Model|capacity expansion model]] picks wind, solar, 4-hour storage and transmission for five [[Western Electricity Coordinating Council|WECC]] sub-regions at 9%, 30%, 45% and 60% wind plus solar. A [[Resource Adequacy|resource adequacy]] model with 250 Monte Carlo samples of forced outages gives hourly loss-of-load probabilities, and gas combined-cycle capacity in CAMX is added or removed to bring each fleet to about 2.4 [[Loss of Load Hours|loss-of-load hours]] a year. Self-organizing maps sort June-September daily 500 hPa geopotential height anomalies from ERA5 (1981-2020) into nine weather patterns, and risk hours are assigned to them. Demand is observed hourly data for 2016-2019. All 13 pages were read; the supplementary information was not in the text.

## Findings

- Three high-pressure weather patterns drive nearly all modeled [[Resource Adequacy|resource adequacy]] failures in the Western US at up to 60% wind and solar. Across the 2016-2019 weather years they account for 87% to 100% of risk hours and 96% to 100% of cumulative loss-of-load probability. (p. 1)
  > three high pressure patterns drive nearly all RA failures
- At 60% renewables, the [[Pattern Energy|pattern]] with the highest pressure anomaly (WP 7) accounts for 20% to 100% of risk hours and 43% to 100% of cumulative risk, depending on the weather year. For 2016-2018 its share of cumulative risk is 84% to 100% at every renewable share, against 13% to 43% for 2019. (p. 1)
  > The highest pressure anomaly is the dominant driver, accounting for 20-100% of risk hours and 43-100% of cumulative risk at 60% renewable penetration.
- The three patterns matter because of the surface weather they bring. Heat raises demand and generator forced outages, wind speeds are below normal over large areas, and sunshine is below normal in the CAMX region, where much of the solar is installed, in the strongest pattern. Demand rises and supply falls at the same time. (p. 1)
  > solar radiation anomalies, and negative wind speed anomalies across our region, which collectively increase demand and decrease supply
- For the 2019 weather year, raising wind and solar from 9% to 60% of annual demand cuts modeled risk hours from 68 to 10 but raises the highest hourly loss-of-load probability from 0.27 to 0.63. Risk is spread over fewer, more severe hours. The 2018 case shows the same shift: 53 to 5 hours and 0.3 to 0.96. (p. 4)
  > the number of risk hours decrease from 68 to 10 and increasingly
- In the 2019 weather year all modeled risk hours fall in June through September, and most fall between 4 and 8 p.m. Pacific Standard Time. As renewables rise to 60%, they concentrate between 6 and 8 p.m. (p. 4)
  > Most risk hours occur between 4 and 8 p.m. Pacific
- Every modeled fleet is tuned to about the same reliability. Gas combined-cycle capacity is added or removed in CAMX until annual [[Loss of Load Hours|loss-of-load hours]] are near 2.4, which the authors treat as the [[One-Day-in-Ten-Years Criterion|1-in-10]] standard. Final fleets range from 2 to 2.6 hours. (p. 10)
  > is 2.4 in each case. This target value reflects the
- In the 2019 weather year case, moving from 9% to 60% wind and solar takes [[Western Electricity Coordinating Council|WECC]] capacity from 20 GW to 103 GW of wind, 16 GW to 70 GW of solar and 5 GW to 7 GW of storage, while gas combined-cycle capacity falls from 49 GW to 35 GW. (p. 4)
  > increase from 20 GW, 16 GW, 5 GW to 103 GW, 70 GW, and 7 GW
- The weather year used changes the fleet that a planning model builds, above all its solar and storage. At 60% renewables, solar capacity ranges from 27 GW with 2017 weather to 70 GW with 2019 weather, and storage from 7 GW (2019) to 19 GW (2018). The authors say gas combined-cycle (35 to 45 GW) and wind (95 to 116 GW) do not differ significantly between years. (p. 4)
  > across weather years, e.g., ranging from 27 GW in 2017 to 70 GW in
- In the 2019 weather year the balance between patterns shifts as renewables grow. Cumulative loss-of-load probability tied to WP 7 rises from 0.3 to 1.1 between 9% and 60% renewables, while WP 8 falls from 1.2 to 0.9 and WP 6 from 0.7 to 0.5. (p. 4)
  > the cumulative [[Loss of Load Probability|LOLP]] driven by WP 7 increases from 0.3 to 1.1
- Risk in the modeled Western system is concentrated in the California region. CAMX has at least 4x more probability of a resource adequacy failure than any other WECC region with the current fleet, and at least 27x more with renewables above 30%. The authors cite [[North American Electric Reliability Corporation|NERC]]'s 2022 assessment, which puts CAMX loss-of-load hours at 0.72 in 2024 and 9.79 in 2026, against at most 0.03 and 0.37 in other WECC regions. (p. 4)
  > we find CAMX has at least 4x and 27x more
- [[Expected Unserved Energy|Expected unserved energy]] in the modeled systems ranges from 3.5 to 4.6 GWh at 9% renewables and from 1.1 to 3 GWh at 60%, across the four weather years. (p. 5)
  > from 3.5 GWh to 4.6 GWh and 1.1 GWH to 3 GWh at 9% and 60% RE
- California's rotating outages of August 14 and 15, 2020 support the result. That year was outside the model runs for lack of data, but the study's classification puts the circulation on August 14 in WP 8 and on August 15 in WP 7, two of the three risky patterns. (p. 8)
  > belonging to WP 8 and on August 15 as belonging to WP 7
- The strongest high-pressure pattern became more common between 1981 and 2020, by 0.18 extended summer days a year, a trend that is statistically significant in a simple linear regression. The authors say this might bring more frequent adequacy challenges, and that more rigorous work is needed to separate natural variability from human-caused change. (p. 9)
  > increase of 0.18 extended summer days per year
- The authors argue that weather patterns give planning models a physical basis for choosing representative stress periods. They also suggest using them to limit costly downscaling of climate data to the periods that matter, and using forecasts of the patterns to avoid scheduling maintenance at risky times. (p. 8)
  > improve this subsampling process by providing a physical basis for
- Because high pressure drives the failures at renewable shares up to 60%, the authors expect high temperatures to keep accompanying outages. They see a long-term need to give vulnerable communities access to cooling during outages, for example through community hubs in public buildings. (p. 9)
  > high temperature anomalies will continue to accompany RA failures

## Mental Models

- **Weather [[Pattern Energy|pattern]] first, surface weather second:** Surface temperature, wind and sunshine affect the power system directly but vary a lot by place and hour. The circulation pattern above them covers a much larger area, lasts longer and is better captured by climate models. Classifying the pattern gives one handle on several correlated stresses.
- **Fewer risk hours, deeper risk:** When fleets with different renewable shares are held to a similar annual loss-of-load target, more renewables remove many mild risk hours and leave a few with a high chance of shortfall. Miner's inference: a single annual average can hide this change in shape.

## Limitations

- Only four weather years (2016-2019) are modeled because full observed hourly demand was limited to those years. The authors say this does not sample the full range of possible weather events.
- The scenarios stop at 60% wind and solar, so the results say nothing about higher shares.
- Fleets are adjusted to a common reliability target, so the paper does not show whether more renewables raise or lower overall risk.
- The analysis is restricted to CAMX. The authors report that risk hours in other regions coincide with CAMX risk hours in all but one scenario, but other regions' own drivers are not studied.
- Demand is historical. Heating [[Electrification|electrification]] and electric vehicles are left out, and so are flexible loads, which the authors name as a possible way to avoid failures.
- Outages of storage and transmission are assumed to be zero, wind and solar have a constant 5% outage rate, and the expansion model does not build or retire thermal units itself.
- One range on page 4 does not fit the others. The text gives WP 8 54% to 82% of cumulative risk in 2019 across renewable shares, but the values it prints for 60% (0.9 for WP 8, 1.1 for WP 7, 0.5 for WP 6) give about 36% by the miner's arithmetic. The range is left out of the findings.
- Supplementary figures and tables, which hold sub-regional capacities, transmission results and the weather [[Pattern Energy|pattern]] trends, are cited but not in the supplied text.

## Implications

- Miner's inference: adequacy studies for the West should check that their stress periods include regional high-pressure patterns, not only the highest load hours.
- Miner's inference: imports are a weaker hedge when the same [[Pattern Energy|pattern]] covers the whole region, since any risk hours in other [[Western Electricity Coordinating Council|WECC]] regions coincided with those in CAMX in all but one modeled scenario.
- Miner's inference: results from a planning model run on one weather year deserve caution, given how far solar and storage capacity moved between years here.

## Concepts

- Weather Regime
- [[Resource Adequacy]]
- [[Loss of Load Probability]]
- [[Loss of Load Hours]]
- [[Expected Unserved Energy]]
- [[One-Day-in-Ten-Years Criterion]]
- [[Capacity Expansion Model]]
- [[Correlated Failure]]
- [[Forced Outage Rate]]
- [[Weather-Synchronous Modeling]]
- [[Firm Load Shed]]
