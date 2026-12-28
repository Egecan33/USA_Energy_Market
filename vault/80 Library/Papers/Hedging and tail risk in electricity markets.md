---
type: paper
title: Hedging and tail risk in electricity markets
authors:
- Farhad Billimoria
- Jacob Mays
- Rahmatallah Poudineh
year: 2024
venue: Energy Economics
doi: 10.1016/j.eneco.2024.108132
url: https://doi.org/10.1016/j.eneco.2024.108132
importance: recent
fulltext: true
pillars:
- trading-risk
- wholesale-design
- generation
tags:
- pillar/trading-risk
- pillar/wholesale-design
- pillar/generation
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

Farhad Billimoria, Jacob Mays, Rahmatallah Poudineh (2024). *Hedging and tail risk in electricity markets*. Energy Economics.

[doi:10.1016/j.eneco.2024.108132](https://doi.org/10.1016/j.eneco.2024.108132)

## Summary

The paper asks why long-term hedges are hard to buy in scarcity-priced electricity markets. It borrows from insurance theory, where fat tails, tail dependence and micro-correlations (the 'unholy trinity') can make a risk so expensive to cover that customers rationally go without. The supplied text is the April 2024 Oxford Institute for Energy Studies working paper, not the later journal article.

Using Australian National Electricity Market data, the authors find signs of fat tails in power, gas, coal and diesel prices, and a higher chance at the 95th percentile than at the median that coal and diesel are extreme when gas is. They do not find the same [[Pattern Energy|pattern]] in plant or renewable availability, though their data contain few freezing events.

A stochastic equilibrium model with one risk-averse supplier and one risk-averse consumer then prices a full-volume retail hedge over 237 monthly scenarios. In the thermal-dominated case, a risk-neutral supplier would sell near expected value but would lose money in about 26% of scenarios. A supplier cautious enough to stay solvent needs roughly two to three times the expected value. Consumer demand for the hedge jumps from nothing to most of load with small changes in risk attitude.

Adding wind, solar and storage lowers the minimum hedge price, by about 14% between the low and mid renewable cases for the most risk-averse supplier shown, and by only about 2% more in the high case. The reason given is tail diversity: renewable output still earns when fuel costs are extreme.

The authors stress that this is one case study without network limits, climate change effects or long-term fuel contracts, and with renewable capital costs discounted to break even.

## Question

Why have long-term hedges between electricity suppliers and consumers been hard to obtain, and does a shift from thermal plants to wind, solar and storage make such hedges easier or harder to provide?

## Method

Extreme value diagnostics (histograms, mean-excess, quantile and Zipf plots, conditional exceedance probabilities) on Australian prices, fuels and plant availability, followed by a two-stage stochastic equilibrium model. One supplier and one consumer maximize a weighted mix of expected surplus and conditional value-at-risk. The model uses 237 roughly monthly scenarios from January 2004 to October 2023, half-hourly dispatch, historical thermal availability, back-cast wind and solar, and fuel costs indexed to spot prices, for the mainland National Electricity Market. Four fixed resource mixes run from 6% to 79% renewable generation, plus one comparison where the mix adjusts. This is simulation, not an econometric estimate of real hedge prices. All 40 pages of the 2024 working paper were read.

## Findings

- Liquidity in wholesale power derivatives typically reaches only about one to three years ahead, while the long-term contracts that help finance generation are the particular area of concern. (p. 7)
  > Liquidity in wholesale derivative markets typically only extends to ~1-3 years ahead,
- In insurance, fat tails, tail dependence and micro-correlations together weaken the benefit of pooling. Insurers must then charge many times the expected loss to stay solvent, and customers with budget limits may rationally go without cover. The paper applies this logic to long-term electricity hedges. (p. 11)
  > insurers need to charge a price that is many times the expected loss in order to ensure solvency. At this price, homeowners with budget constraints may thus rationally forgo such insurance
- Australian gas, coal and diesel prices show heavy and possibly fat tails: the average excess over a threshold keeps growing above about $10/GJ for gas, $5/GJ for coal and $35/GJ for diesel. At still higher prices (about $25 to $30/GJ for gas, $10/GJ for coal and $40 for diesel) it falls again, which the authors discount because the data there are sparse. The authors infer that unhedged fuel volatility would reasonably have added to extreme power prices. (p. 13)
  > The graphs demonstrate a sharply increasing trend above thresholds of ~$10/GJ for gas, $5/GJ for coal and $35/GJ for diesel. This is indicative of heavy-, and possibly fat-tailed behaviour.
- Fuel extremes cluster in Australian daily data. When gas is above its median, coal is above its own median with probability 0.71; at the 95th percentile the figure is 0.81. For diesel given gas the figures are 0.48 and 0.80. The rise is not steady: at the 75th percentile both are lower than at the median, 0.67 and 0.37. The authors say the [[Pattern Energy|pattern]] is not limited to the 2022 supply crisis. (p. 15)
  > 0.71; at the 75th percentile a similar level of 0.67 is observed, while at the 95th percentile (P95) this increases to 0.81.
- Outages of thermal plants and back-cast shortfalls of wind and solar in Australia do not appear to show the same fat-tail pattern as fuel prices. The authors warn that this has limited use for regions with major winter freezes, such as [[Electric Reliability Council of Texas|ERCOT]] during [[Winter Storm Uri]]. (p. 14)
  > It does not immediately suggest that the statistical distributions are fat-tailed in nature.
- Each agent's utility is (1 - beta) x expected surplus + beta x CVaR of surplus, where beta from 0 to 1 is risk aversion and alpha sets which part of the tail counts. The supplier's minimum hedge price is the fixed price at which this risk-averse utility is zero when it covers all of the load. (p. 28)
  > defined (in A.1e) as a convex combination of the expected surplus and the CVaR of the surplus, where parameter β𝐺 , ranging between 0 and 1, weights expected returns against CVaR
- In the modeled thermal-dominated case, a supplier averse enough to tail risk to stay solvent in nearly all scenarios needs about two to three times the expected value of the hedge. With spot prices averaging $66/MWh (Australian dollars), that means a contract above $150 to $225/MWh. This is a model result, not an observed price. (p. 22)
  > reaching ~2-3 times of the expected value of hedge cashflows. For example, where spot prices average at $66/MWh in Case 1 – the hedge contract would need to be priced at above $150-225 per MWh.
- Cheap hedges and solvent sellers conflict in the thermal case. A risk-neutral supplier sells near expected value but has negative surplus in about 26% of scenarios; at higher risk aversion that share falls below 2 to 3%, while the required price rises. (p. 22)
  > are insufficient to pay fixed and variable costs (for example, ~26 per cent in the risk-neutral case).
- Consumer appetite for the hedge is very steep in the model. In one example the share of load hedged goes from zero to 0.77 when the consumer's risk-aversion weight moves from 0.1 to 0.2. The authors see a consumer protection issue if people understand tail risk only after a loss. (p. 23)
  > Given the presence of fat tails, small changes in risk parameters can result in substantial changes in contracting appetite.
- Adding renewables and storage lowers the minimum hedge price in the model, but with diminishing returns. For the most risk-averse supplier shown, it falls about 14% from the low (28% renewable generation) to the mid case (61%), and only about 2% more in the high case (79%). (p. 24)
  > a reduction of ~14 per cent for the most tail risk averse case shown
- When the resource mix is allowed to adjust, the low-carbon case ends with higher contract volumes and lower contract prices than a thermal case barred from adding wind, solar or storage. This holds for the parameter cases shown, with supplier risk aversion fixed at 0.3. (p. 24)
  > For the cases shown, the low-carbon case has higher contract volumes and low contract prices in equilibrium.
- The difference comes from bad months. A thermal supplier with a fixed-price sale pays out on the hedge while its own fuel bill soars, so high spot revenue is offset by fuel cost. With the mid renewable portfolio, wind and solar earn a surplus that supports the total, as the paper's example month shows. Supplier profit was lower in the thermal case in all but the worst of the 20 worst scenarios. (p. 25)
  > Fat tails and tail-dependence across thermal fuels exacerbates cost recovery in such situations where the generator cannot hedge its fuel risk.
- More renewables do not make modeled spot prices calm. From the thermal to the high renewable case, the standard deviation of monthly prices rises from $63 to $75/MWh, after dipping to $60 and $58 in the low and mid cases, and kurtosis rises from 18 to 100, while the 95th percentile falls from $174 to $114/MWh. The 99th percentile is slightly higher, $346 against $329. (p. 21)
  > α = 0.95 174 193 151 114 105 111
- The authors argue that market reform should reduce implicit and explicit protections that dull the incentive to manage tail risk. They name system and cumulative price caps as prime examples, the latter having triggered the suspension of the Australian market in 2022. (p. 27)
  > System and cumulative price caps (the latter of which precipitated the suspension of the [[Net Energy Metering|NEM]] in 2022) are prime examples of such.
- Government-led long-term contracts and subsidies do not remove tail risk, in the authors' view. They move it to someone else. (p. 27)
  > tail risk under such approaches is not eliminated but merely reallocated.
- The authors call energy storage critical to effective hedging in high-renewable grids and argue for policies that remove barriers to it, possibly including financial incentives and research support. The paper does not isolate storage's own effect on hedge prices. (p. 27)
  > Fourth is the critical role of energy storage in enabling effective hedging strategies, especially in grids with high renewable penetration

## Mental Models

- **Treat a long-term hedge as insurance:** Ask whether the seller can pay in the worst states, not only whether the price is fair on average. If losses are fat-tailed and arrive together, the solvent price can be a multiple of the expected value, and a missing market can be the rational result.
- **Volatility is not the same as hedgeability:** A price series can become more volatile while the portfolio behind the hedge becomes safer. What matters for the hedge seller is whether its costs and its payouts peak in the same months.
- **Tail diversity over average correlation:** Average co-movement can understate risk, because relationships change in extremes. Compare the probability that one input is above its 95th percentile when another is, against the same test at the median.
- **Price and deliverability trade off:** A low hedge price from a risk-neutral seller carries a hidden cost, the chance that the seller cannot perform. The paper reads the two together: the minimum contract price beside the share of scenarios with negative surplus.

## Limitations

- Version difference: the registry lists the 2025 Energy Economics article, while the supplied text is Oxford Institute for Energy Studies paper EL 53 of April 2024. The two were not compared.
- It is a stylized case study with one supplier and one consumer, a simple load-weighted contract, and no networks, system security or market power. The authors warn that results are specific to it and that regions differ.
- Renewable availability is a back-cast from past weather, climate change effects are not included, and the record holds few freezing events. A region with correlated winter failures could show tail dependence that this data does not.
- Fuel costs are indexed to spot. The authors say results could change if long-term fuel contracting became viable, so the thermal result rests on that assumption.
- In the renewable cases, capital costs of renewables and storage are discounted until expected utility is zero, and black coal capital is treated as fully written down. The lower hedge price therefore does not include the cost of that support.
- [[Firm Fuel|Firm gas]] peaking capacity is added to hold unserved energy constant and grows to 25,900 (from 10,300) in the high renewable case, so the result is not for a grid without gas. Hydro is not modeled.
- The solution method gives no guarantee of convergence or a unique equilibrium, as the authors state.
- Source inconsistencies: Table 2 is headed GW but lists values such as 24700; the text on p. 12 describes monthly Victoria prices while the Figure 1 caption says daily New South Wales prices; and the appendix explains alpha as the worst 1% at 0.01, while the results treat values near 0.99 as more tail-averse.
- Farhad Billimoria was a director at [[S&P Global]] Power Markets as well as a visiting research fellow. The paper states that its contents are the authors' sole responsibility.

## Implications

- Equilibrium studies of market design that leave out solvency and credit limits may give too optimistic a picture of commercial hedging, according to the authors.
- Planners and market participants should run tail analysis that covers financial, physical and digital systems, including new common-mode risks in renewable and storage-heavy grids.
- Where retail supply is regulated, the question is how far utilities should be obliged to hedge, since the implied risk tolerance affects financing, investment and reliability.
- Price caps imposed after an extreme event can be sub-optimal and teach consumers to expect protection, so the authors want market designs that take the politics of tail risk into account and bring demand into hedging markets as well as spot pricing.
- For a thermal hedge book, the joint behavior of fuels in extremes matters more than each fuel's average volatility (miner's inference from the paper's mechanism).

## Concepts

- [[Forward Contract]]
- [[Counterparty Credit Risk]]
- [[Energy-Only Market]]
- [[Scarcity Pricing]]
- [[Contract for Differences]]
- [[Value at Risk]]
- [[Expected Unserved Energy]]
- Tail Dependence
- Fat-Tailed Distribution
- Conditional Value at Risk
- Missing Risk Market
