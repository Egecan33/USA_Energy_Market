---
type: paper
title: Soaking up the Sun Battery Investment, Renewable Energy, and Market Equilibrium
authors:
- R. Andrew Butters
- Jackson Dorsey
- Gautam Gowrisankaran
year: 2025
venue: Econometrica
doi: 10.3982/ecta20411
url: https://doi.org/10.3982/ecta20411
importance: recent
fulltext: true
pillars:
- storage-flexibility
- regional-markets
- wholesale-design
tags:
- pillar/storage-flexibility
- pillar/regional-markets
- pillar/wholesale-design
signal: 3
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

R. Andrew Butters, Jackson Dorsey, [[Gautam Gowrisankaran]] (2025). *Soaking up the Sun: Battery Investment, Renewable Energy, and Market Equilibrium*. Econometrica.

[doi:10.3982/ecta20411](https://doi.org/10.3982/ecta20411)

## Summary

The text on file is the 24-page online supplement to Butters, Dorsey and Gowrisankaran's Econometrica paper, not the paper itself. It holds the extra tables, robustness checks and estimation details, so the authors' headline conclusions and policy results are not covered here.

The authors model a battery fleet that trades at five-minute intervals in the [[California Independent System Operator|CAISO]] [[Real-Time Market|real-time market]]. [[Net Load|Net load]] and the supply relationship of dispatchable generators are estimated for each sample day, and the fleet's operation feeds back into prices. Applied to 2016 to 2019, the counterfactual with 50,000 MWh of storage lowers the 5 to 10 PM price from $54.25 to $36.84 per MWh, while the 10 AM to 3 PM price barely changes. More than half of that evening decline comes from the first 10,000 MWh. Expected lifetime revenue per kWh falls by about two thirds between a 1,000 MWh and a 50,000 MWh fleet, and revenue falls for dispatchable generators and, by much less, for solar and wind.

The supplement also shows what drives battery income. The most profitable 1 percent of time periods earns about twice as much as all others together, or more, at every fleet size shown. A higher renewable share raises battery returns, but less so when the fleet is already large.

Several appendices defend the method. An alternative functional form gives similar but smaller price effects. A cost curve built from plant data explains at most 37 percent of day-ahead price variation and cannot reproduce price spikes, which the authors treat as signs of generator or transmission unavailability. A descriptive appendix shows ownership of California batteries becoming far less concentrated between 2020 and 2022.

## Question

How do battery operations and investment interact with wholesale prices and renewable growth in California, and how robust are the paper's estimates to its supply model, degradation and cost assumptions?

## Method

Read all 24 pages of the supplement; the main article was not available. The model is a dynamic battery operations problem with 288 five-minute intervals a day, solved so that fleet output and prices are consistent. The supply relationship (after Pirrong 2012, with ramping costs) is estimated for each day from the previous week of [[California Independent System Operator|CAISO]] day-ahead prices and [[Net Load|net load]] forecasts, with an average R-squared of 0.86 for 2016 to 2019. Real-time deviations are treated as supply and demand shocks whose joint distribution comes from 2015 data. Prices are for the [[South Path 15 Trading Hub|SP15]] hub. Investment uses a stochastic battery cost process fitted to [[National Laboratory of the Rockies|NREL]] projections. Results are simulations, not measured effects of real batteries.

## Findings

- In the authors' counterfactuals for 2016 to 2019, more storage lowers the load-weighted 5 to 10 PM [[California Independent System Operator|CAISO]] price: $54.25 per MWh with no storage, $52.75 with 1,000 MWh, $45.04 with 10,000 MWh and $36.84 with 50,000 MWh. The effect shrinks with scale: the first 10,000 MWh takes off about $9, while going from 25,000 to 50,000 MWh takes off about $3 (miner's subtraction). (p. 8)
  > 10000 32.70 29.52 24.90 45.04
- Storage barely changes midday prices in the same simulations. The 10 AM to 3 PM price is $25.15 per MWh without storage, dips to $24.88 at 5,000 MWh and is $25.42 at 50,000 MWh. The average over all hours falls from $35.92 to $30.20, so the narrower spread comes almost entirely from lower evening prices rather than higher charging prices. (p. 8)
  > 50000 30.20 28.61 25.42 36.84
- Expected lifetime revenue [[Per-Unit Voltage|per unit]] of battery capacity falls as the fleet grows: a present value of $204.83 per kWh with a 1,000 MWh fleet, $149.21 with 10,000 MWh and $67.80 with 50,000 MWh in the base model. These figures assume that 2016 to 2019 grid conditions, including renewable output, last forever. (p. 13)
  > 50000 MWh 67.80 93.37
- With 50,000 MWh of storage, the base model has annual dispatchable generator revenue falling by $1,393 million and solar and wind revenue by $87 million compared with no storage, over the 2016 to 2019 sample. The alternative supply model gives smaller losses of $961 million and $33 million. Annual battery profit is $5.34 million per GWh of capacity in the base model. (p. 13)
  > Dispatchable Generator Revenue Relative to K=0 -1,392.97 -960.74
- Simulated battery income is highly concentrated in time. For a 10 MWh fleet over 2016 to 2019, the most profitable 1 percent of time periods earns $40,679 per MWh of capacity and the other 99 percent earns $17,765. At 50,000 MWh both shrink, to $20,621 and $7,389, but the top 1 percent still earns the larger part. (p. 9)
  > Battery Capacity in MWh: 10 17,764.74 40,679.28
- In regressions on simulated weekly returns, a higher renewable share raises the annual battery return per kWh (coefficient 10.04, standard error 4.23), but the gain shrinks as fleet capacity grows (interaction with log capacity -0.688, standard error 0.132). The interaction holds in all four specifications. The direct renewable effect loses precision once a squared term is added (17.17, standard error 14.41). (p. 10)
  > Renewable Share (%) -0.6883 -0.6883 -0.6883 -0.6883
- The main results survive a different supply curve, though the size changes. With a functional form based on Ryan (2012) and Fowlie et al. (2016), mean 5 to 9 PM prices with 50,000 MWh of storage are $40.30 per MWh instead of $35.96, so the price effect is smaller. The authors call the results broadly similar and conclude they are unlikely to be specific to the functional form. (p. 12)
  > base model with 50,000 MWh of battery capacity predicts mean peak prices of $35.96/MWh versus $40.30/MWh with the R/[[Fixed Resource Requirement|FRR]] functional form.
- The adoption model shows cumulative battery capacity of zero in 2024, 0.91 in 2026, 28.99 in 2028 and 263.33 in 2030 in the base model, and 228.89 in 2030 under the alternative form. The table labels these values MWh. That unit looks doubtful, because the same supplement counts 4,737.8 MW of batteries already operating in California in 2022 and gives no policy or subsidy assumption beside the table. (p. 13)
  > 2030 263.33 228.89
- California battery ownership became much less concentrated as capacity grew. From [[Energy Information Administration|EIA]] Form 860 the authors count 17 entities and 233.3 MW in 2018 and 70 entities and 4,737.8 MW in 2022. The four largest operators' share fell from 71 percent in 2020 to 29 percent in 2022, and the [[Herfindahl-Hirschman Index|HHI]] from 2,522 to 432. Common parents behind different operating company names are not ruled out, so concentration could be understated. (p. 11)
  > market share of the four largest operating fell to just 29% and the market HHI dropped to 432 in 2022.
- The authors treat real-time price spikes as loss of available generation or transmission, not as fuel cost shocks. A $1 per [[Million British Thermal Units|MMBtu]] rise in the daily gas price goes with a $10.40 per MWh rise in the mean day-ahead price for 2016 to 2019, which they read as consistent with complete pass-through. High gas prices show no positive association with real-time prices exceeding day-ahead prices. (p. 15)
  > our assumption that [[Real-Time Market|RTM]] price spikes are due to generator or transmission unavailability, which batteries can then mitigate, rather than common cost shocks.
- An example of the spikes that pay batteries: on June 2, 2016 the CAISO real-time price was just under $50 per MWh at 5:10 PM and above $500 at 5:30 PM. The model explains the jump largely by a shock to available generating capacity rather than by [[Net Load|net load]] moving along the curve; the authors suggest unplanned outages or [[Transmission Congestion|congestion]] as possible causes. (p. 14)
  > was just under $50/MWh, then at 5:30 PM price rises to above $500/MWh.
- A cost curve built from plant heat rates and fuel prices is a poor price model for California. Regressing day-ahead prices on it explains at most 21 percent of the variation without day fixed effects and 37 percent with them, and it cannot predict real-time price spikes. The authors think market power, ramping costs, imports and transmission constraints may explain part of the gap. (p. 22)
  > the highest R2 we observe is 37 percent, implying that this approach does not predict the majority of the [[Day-Ahead Market|DAM]] price variation.
- Battery wear is modeled as calendar aging plus [[Cycle Aging|cycle aging]], after Xu et al. (2016), at a constant 25 degrees Celsius. Cycle damage rises more than proportionally with depth of discharge, so one full cycle hurts more than two half-depth cycles. The model lets both power and energy capacity degrade, although engineering studies show mainly energy capacity does, so the authors expect their figure to be a lower bound on the social value of storage. (p. 18)
  > Cycle degradation is convexly increasing in the depth of discharge.
- Battery capital cost in the investment model starts at $380 per kWh in 2018 and follows a random process with an estimated drift of -0.044 a year in logs and a shock standard deviation of 0.064. The parameters are fitted to a set of [[National Laboratory of the Rockies|NREL]] cost projections, not to realized costs, and cover lithium-ion only, without learning-by-doing. (p. 20)
  > we do not observe actual realizations of the battery capital cost process, only the set of projected cost realizations from Cole and Frazier (2019).

## Mental Models

- **Storage eats its own spread from the top:** In these simulations a growing battery fleet narrows the spread mainly by lowering evening prices, not by raising midday ones. Each further block of storage meets a flatter peak, so both the price effect and the revenue per kWh shrink.
- **Price spikes as missing capacity:** The model backs out how much generating capacity must have been available to justify each observed price. A spike then reads as a sudden loss of capacity, which stored energy can fill. The authors contrast this with a cost shock common to all generators, and their case for battery value rests on the first reading.
- **Perceived efficiency as a brake on wear:** The authors let the operator act on a perceived [[Round-Trip Efficiency|round-trip efficiency]] that can differ from the true one, a heuristic that limits cycling. They pick the value that maximizes approximate discounted profit in the 2015 training data after simulated degradation.

## Limitations

- The registered paper's main text is not on file. This extraction covers only its supplement, so the abstract, the main results, the policy analysis and the full model statement are missing.
- All storage effects are counterfactual simulations on 2016 to 2019 [[California Independent System Operator|CAISO]] data, before most of the battery capacity shown for 2022 existed. They are not measured effects.
- Evening price levels differ between tables because definitions differ: Table A.4 uses load-weighted prices for 5 to 10 PM and Table C.1 mean prices for 5 to 9 PM.
- Lifetime revenue figures hold grid conditions, including renewable output, constant forever.
- Prices refer to one hub ([[South Path 15 Trading Hub|SP15]]), and the supplement describes no explicit transmission network; the authors read [[Transmission Congestion|congestion]] as one possible cause of shocks to available capacity.
- Most figures in the supplement are charts without readable values in the extracted text.

## Implications

- Battery revenue forecasts should model fleet growth explicitly, since revenue per kWh depends strongly on how much storage is already built.
- Backtests of battery income should report how much comes from the top 1 percent of intervals, because missing or misforecasting them changes the result.
- A merit-order model from heat rates and fuel prices alone is a weak base for valuing storage in California.
- Read the main article before citing this study's adoption or policy conclusions.

## Concepts

- [[Battery Energy Storage System]]
- [[Battery Cannibalization]]
- [[Energy Arbitrage]]
- [[Merchant Storage]]
- [[Market Value of Renewable Generation]]
- [[Duck Curve]]
- [[Scarcity Pricing]]
- [[Day-Ahead to Real-Time Spread]]
- [[Real-Time Market]]
- [[Merit Order]]
- [[Short-Run Marginal Cost]]
- [[Heat Rate]]
- [[Herfindahl-Hirschman Index]]
- [[Cycle Aging]]
- [[Round-Trip Efficiency]]
- [[State of Charge]]
- [[Continuous Emissions Monitoring System]]
- [[Overnight Capital Cost]]
- [[Learning Rate]]
