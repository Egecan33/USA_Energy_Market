---
type: paper
title: A data-driven merit order Learning a fundamental electricity price model
authors:
- Paul Ghelasi
- Florian Ziel
year: 2025
venue: Energy Economics
doi: 10.1016/j.eneco.2025.109114
url: https://doi.org/10.1016/j.eneco.2025.109114
importance: recent
fulltext: true
pillars:
- data-analytics
- wholesale-design
tags:
- pillar/data-analytics
- pillar/wholesale-design
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

Paul Ghelasi, Florian Ziel (2025). *A data-driven [[Merit Order|merit order]]: Learning a fundamental electricity price model*. Energy Economics.

[doi:10.1016/j.eneco.2025.109114](https://doi.org/10.1016/j.eneco.2025.109114)

## Summary

Ghelasi and Ziel start from two families of price models. Fundamental models simulate supply and demand and can be explained, but are often slow and too flat for short-term forecasting. Data-driven models forecast well in the short term but learn only from past patterns, so they can miss regime changes and the clustering of prices around zero when renewables are plentiful.

Their model keeps the mechanism of the first and the fitting of the second. Each plant type is a sloped block between a low and a high marginal cost, blocks are combined into one supply curve, and the price is where the curve meets load. Instead of fixing efficiencies and bid levels by expert judgement, they search for the values that minimise the mean absolute error (MAE) against observed prices. The classical expert model is the starting point and a special case. Extensions add capacity correction factors, net imports, a split of gas plants, hydro and must-run output.

Parameters are fitted on October 2022 to October 2023 and then held fixed for October 2023 to October 2024. The best version reaches a test MAE of 11.83 EUR/MWh, against 13.11 for Lasso, 13.96 for XGBoost, 18.56 for the neural network and 16.36 for the classical [[Merit Order|merit order]]. It does this without past prices as inputs. It is strongest at low and negative prices.

The gains are not uniform. Adding must-run shares raises the test error to 14.86, and the authors point to sensitivity to the calibration window and possible overfitting. Some fitted parameters are also hard to read as physical facts. The authors see the model as a base for work on probabilistic forecasts, storage and market coupling.

## Question

Can a [[Merit Order|merit order]] model with parameters estimated from historical prices forecast day-ahead electricity prices as well as machine learning models while staying interpretable?

## Method

All 44 pages read, including the appendix and Table 7. The text is the arXiv version 3 (dated November 13, 2025), not a checked copy of the Energy Economics article. Data: hourly German day-ahead prices, load, renewable forecasts, generation and available capacity from the [[European Network of Transmission System Operators for Electricity|ENTSO-E]] Transparency Platform, plus front-month gas, coal, oil and EU allowance futures from Refinitiv Eikon. Parameters are fitted by minimising mean absolute error on 01/10/2022-01/10/2023 with a gradient-free Bayesian search (mlrMBO, 60 minutes, around 3,600 configurations) and held fixed on the [[Test Year|test year]] 01/10/2023-01/10/2024. Benchmarks are a naive model, Lasso, XGBoost and a neural network with past prices as inputs, re-estimated on a rolling one-year window, plus the classical [[Merit Order|merit order]]. All 64 combinations of six parameter groups are run, with greedy forward selection on training error.

## Findings

- The best data-driven [[Merit Order|merit order]] had a mean absolute error of 11.83 EUR/MWh over the [[Test Year|test year]] (October 2023 to October 2024, German [[Day-Ahead Market|day-ahead market]]). Lasso had 13.11, XGBoost 13.96, the classical merit order 16.36, the neural network 18.56 and a naive model 24.96. The gain over Lasso is about 1.2 EUR/MWh or 10%, without using past prices as inputs. (p. 25)
  > The proposed data-driven merit order achieves the lowest MAE, improving by 1.2EUR/MWh (≈ 10%) over the best machine learning benchmark, Lasso.
- How the stack is built. For each plant type, marginal cost = (fuel price + CO2 intensity x CO2 price) / efficiency + other cost, in EUR per MWh of electricity, once with the lowest and once with the highest efficiency. Available capacity between those two costs forms a sloped block. Overlapping blocks are added along the price axis (by summing their inverses), and the price is where the combined curve meets load, which is treated as inelastic. Renewables have no fuel cost, so their blocks run between bid levels. (p. 15)
  > by constructing the supply curve as the marginal costs of power plants sorted from lowest to highest.
- The step that makes it data-driven: efficiencies of conventional plants and bid levels of renewables are no longer fixed but chosen, within bounds, to minimise the mean absolute error between modelled and observed prices. Fuel prices, capacities and CO2 intensities stay outside the search. The classical merit order with expert values is the starting point and a special case of the model. (p. 21)
  > which minimizes the mean absolute error (MAE) between the modelled price
- Each pure approach has a typical failure in short-term forecasting. Fundamental models are often described as too flat, because they miss the volatility of prices. Data-driven models handle volatility but can miss the clustering of prices around zero when renewable output is high, since they only learn past patterns and have no reason built in for the near-zero marginal cost. (p. 5)
  > they are often described as too ”flat” meaning that they fail to capture the high volatility of power prices
- Tuning efficiencies and bid levels was the largest step in training error (35.47 to 23.38 EUR/MWh) and cut the test error from 16.36 to 13.88. Along the selection path the test error then moved to 16.12 with capacity factors, 12.62 with net imports, 12.87 with a gas split and 11.83 with hydro, so on the test year the net import step cut it by more (3.50 against 2.48, miner's arithmetic). The authors rank efficiencies first, then capacity factors, net imports, the gas split and hydro, taken together, and must-run as adding little. (p. 28)
  > After efficiencies, the most impactful extensions are [[Co-Optimization|joint optimization]] of capacity factors, net imports, gas split, and hydro.
- More parameters did not always help. The full model with must-run shares had a test error of 14.86 EUR/MWh, worse than Lasso, although every extension was in it. The authors read this as sensitivity to the calibration window and possible overfitting. Three of the six models on the selection path beat Lasso on the test year (miner's count). (p. 28)
  > This highlights the model’s sensitivity to the calibration window and potential overfitting.
- The advantage is largest at low residual load. In the lowest 5% of residual load hours the best model had an error of 10.36 EUR/MWh against 14.33 for Lasso, and for negative prices 9.56 against 16.80. The authors say it and its variants beat nearly all benchmarks across the quantiles, except in the upper range, where Lasso was better on two occasions, probably because its past-price terms catch price peaks. In Table 6 Lasso beats every variant in the 60-65% and 70-75% bins and the best model also in the 85-90% bin, while in the top 10% of residual load hours the best model is ahead (16.68 against 19.01 and 21.83 against 23.90). (p. 28)
  > across all quantiles, except in the upper range, where Lasso performs better on two occasions.
- The fitted curve has a different shape from the classical one: exponential tails at both ends and a flat middle. The authors credit the tails for better volatility at the extremes and the flat part for reproducing the cluster of prices around zero. (p. 25)
  > classical version (Figure 11), featuring exponential tails and a flat middle section.
- Public capacity data understates what is available, because in the EU only plants above 100 MW must disclose capacity, outages and generation. The model multiplies reported capacity by a factor between 1 and 2. In the best version the factor is 1.34 for the first gas block, 1.28 for coal, 1.04 for [[Lignite|lignite]], 1.76 for oil and 1.45 for biomass. The factor cannot fall below 1, so the method cannot show over-reporting. (p. 22)
  > Reported plant capacities (Figure 7) are systematically underreported, as only plants above 100MW must disclose data on capacity
- Must-run output and net imports are handled as virtual plants with a cost of -500 EUR/MWh, so they are always dispatched and shift the supply curve sideways. Must-run stands for plants that stay on because of long-term contracts, start-up and ramping costs or heat obligations. Net imports are forecast separately with a Lasso model from load, renewables and past generation in Germany and the zones it exchanges power with, and move the curve right for imports and left for exports. (p. 23)
  > It is represented as a virtual plant with a marginal cost of −500 EUR/MWh, ensuring dispatch guarantee.
- The model is fast. One run over 8,760 hourly prices and 14 technology types takes about a second (mean 0.74 seconds, maximum 1.45 over 100 runs on a 14-core processor), which makes a search over around 3,600 parameter sets possible within the 60-minute limit. (p. 24)
  > It is highly efficient, requiring approximately 1 second per run to simulate a full year of hourly prices.
- Good price forecasts do not make the fitted parameters true. The authors say most estimates align with expert values, but coal and oil efficiencies tend to sit at their lower bounds and must-run shares for coal and gas are unexpectedly low. They call this the trade-off of optimising for price only and suggest tighter limits or a joint target of price and production. (p. 30)
  > trade-off in using an unconstrained optimization for price prediction.
- The model also shows how plant order changes with fuel prices. It places a switch from oil to gas in mid-2021, when gas prices surged (gas moving above oil in cost, in the miner's reading), and a switch back at the beginning of 2023. By late 2024 oil was the most expensive fuel, followed by gas, coal and lignite. (p. 32)
  > surging gas prices triggered a switch from oil to gas. This trend reversed at the beginning of 2023 as gas prices normalized.
- Its errors differ enough from those of the other models to suggest combining them. The Pearson correlation of forecast errors is 0.74 with the classical merit order, 0.70 with Lasso and 0.64 with XGBoost. The paper proposes model combination but does not test it. (p. 30)
  > captures distinct aspects, suggesting

## Mental Models

- **Fit the mechanism, not the price:** A regression learns how prices moved with inputs. This model keeps the market mechanism (stack meets load) and lets data adjust only its parameters. The mechanism still works when renewables or fuel prices change, and past prices correct the expert guesses.
- **Nest the expert model:** Start the search at the expert values and let the classical model be one point in the search space. If the expert values are best, the search can keep them. The result can then be read as a measured departure from the expert view.
- **Virtual plants for what does not bid:** Output that comes regardless of price, such as must-run plants or net imports, can be put at the far left of the stack at the price floor. It then moves the whole curve sideways without its own pricing model.
- **A good forecast is not a good measurement:** Parameters chosen to minimise price error absorb everything the model leaves out. They can forecast well and still be wrong as statements about plants, so they need their own check, for example against actual production.

## Limitations

- One market, one training year and one [[Test Year|test year]]. No test of statistical significance is reported for the error differences.
- The headline model is marked in Figure 13 as the one with the lowest test error. It also has the lowest training error on the selection path (21.63), so selection on training error would give the same model, but the full model, one step further on the path, does worse than Lasso (14.86 against 13.11).
- The comparison is not like for like in every respect. The benchmarks are re-estimated on a rolling window and use past prices, while the [[Merit Order|merit order]] is fixed after training. The benchmark equation (20) shows no hydro, net import or available capacity inputs, although the text says all models use the same data (miner's reading).
- The model leaves out [[Pumped Storage Hydropower|pumped storage]], start-up and ramping limits as explicit constraints, and network limits. Load is assumed inelastic and net imports are treated as price-insensitive.
- Some fitted values in the best model are far from the expert values in the paper's own table: upper efficiency of nuclear 0.83 against 0.42 and oil 0.78 against 0.44, lower efficiency of coal 0.17 against 0.35 (Table 7).
- The search is a time-limited stochastic one on a non-convex problem, so the best parameters found may not be the best that exist. The authors note that training error does not always fall when a parameter group is added.
- Forecasts are single values for the next day. Probabilistic forecasts and longer horizons are named as future work.
- Fuel and allowance prices come from a paid source, so the full study cannot be repeated with free data alone.

## Implications

- A simple stack model with fitted parameters is a serious benchmark for day-ahead price forecasting, above all in hours with low residual load or negative prices.
- Lasso, which uses past prices, was still slightly better in a few bins of higher residual load (60-65%, 70-75% and 85-90%), though not in the top 10% of hours. The authors see potential in combining the models.
- Do not use the fitted efficiencies, capacity factors or must-run shares as plant data without a separate check.
- Test any extension out of sample before adding it: in this study one extra parameter group turned the best model into one that loses to Lasso.
- Use in other markets needs its own test. The paper covers a single German price zone and does not model a nodal market.

## Concepts

- [[Electricity Price Forecasting]]
- [[Merit Order]]
- [[Short-Run Marginal Cost]]
- [[Price Formation]]
- [[Day-Ahead Market]]
- [[Negative Pricing]]
- [[Net Load]]
- [[Backtest]]
- Inverse Optimization
- Must-Run Generation
