---
type: paper
title: Redesigning automated market power mitigation in electricity markets
authors:
- Jacqueline Adelowo
- Moritz Bohland
year: 2024
venue: International Journal of Industrial Organization
doi: 10.1016/j.ijindorg.2024.103108
url: https://doi.org/10.1016/j.ijindorg.2024.103108
importance: recent
fulltext: true
pillars:
- wholesale-design
tags:
- pillar/wholesale-design
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

Jacqueline Adelowo, Moritz Bohland (2024). *Redesigning automated [[Market Power Mitigation|market power mitigation]] in electricity markets*. International Journal of Industrial Organization.

[doi:10.1016/j.ijindorg.2024.103108](https://doi.org/10.1016/j.ijindorg.2024.103108)

## Summary

Several US market operators screen supply offers automatically and replace an offer with a reference level when it fails tests for market power. The reference level stands in for the plant's marginal cost, and in [[ISO New England|ISO-NE]], [[Midcontinent Independent System Operator|MISO]] and NYISO the default source is the plant's own accepted offers over the past 90 days. Adelowo and Bohland ask how accurate that is and whether better estimates exist. The supplied text is the ifo working paper of December 2022, not the published 2024 article.

They use offers from the Iberian [[Day-Ahead Market|day-ahead market]] in late 2017 for 89 coal and gas plants and build an engineering estimate that they treat as true marginal cost. They then compare four methods for one week in December: a NYISO-style benchmark; a best-response model that backs marginal cost out of profit-maximizing bids; a benchmark that drops offers likely to contain [[Start-Up Cost|start-up cost]]; and the same rule applied to four clusters of plants grouped by efficiency and size. Mean absolute errors are 11.52, 8.92, 7.27 and 2.77 €/MWh. Clustering also covers all 89 plants, and the authors argue it makes it harder for a firm to raise its own reference level over time.

In a simulated mitigation of the same week with the clustered levels, 4 of 168 hours are mitigated. In those hours buyer surplus increases by 25.60% on average, supplier surplus falls by 32.90% (47.33% when measured with the engineering cost) and total welfare increases by about 6.5%. The authors recommend that system operators consider clustering. The evidence is one week in one market, and the simulation holds observed offers fixed.

## Question

How accurately do reference levels based on past offers approximate a plant's marginal cost, and can other estimation methods improve automated [[Market Power Mitigation|market power mitigation]]?

## Method

Bid-level data from the Iberian [[Day-Ahead Market|day-ahead market]] (OMIE), September 5 to December 10, 2017, for 89 coal and gas plants, with ownership and an engineering estimate of [[Short-Run Marginal Cost|short-run marginal cost]] (fuel, carbon, variable O&M, taxes). Reference levels for December 4-10, 2017 are computed with four methods and compared by mean absolute deviation and plant coverage. A mitigation simulation then applies conduct and impact thresholds of 20 € or 50% to that week and recomputes clearing prices and surplus. The review of US procedures rests on tariffs and manuals of [[California Independent System Operator|CAISO]], [[ISO New England|ISO-NE]], [[Midcontinent Independent System Operator|MISO]] and NYISO accessed in 2020. All 44 pages of ifo Working Paper No. 387 (December 2022) were read.

## Findings

- Main result: the mean absolute error of the reference level against engineering marginal cost falls from 11.53 €/MWh with the NYISO-style benchmark (11.52 in the results table) to 2.77 €/MWh with clustering. The best-response method reaches 8.92 and the start-up method 7.27 €/MWh. Medians are 6.95, 5.10, 4.32 and 2.06 for benchmark, best response, start-up and clustering (p. 30). (p. 4)
  > reducing the mean absolute estimation error from 11.53 €/MWh to 2.77 €/MWh for our most precise alternative approach
- Automated mitigation in the reviewed US markets runs in steps: a structural screen (transmission constraint, [[Pivotal Supplier|pivotal supplier]], or both), a conduct test of the offer against a threshold, and an impact test on price. An offer that fails is replaced by the unit's reference level. In [[ISO New England|ISO-NE]], [[Midcontinent Independent System Operator|MISO]] and NYISO the conduct threshold is a percentage or a $/MWh amount above that level; [[California Independent System Operator|CAISO]] compares the offer with a competitive [[Locational Marginal Pricing|LMP]]. (p. 11)
  > the automated mitigation takes place by overriding the respective bid by a unit-specific reference level
- Reference levels come from four sources: accepted offers of the unit over the last 90 days (ISO-NE, MISO, NYISO), the lowest 25% of LMPs at its node when it was scheduled (50% for NYISO), cost data supplied by the owner, and negotiation (CAISO only). Offer-based and price-based levels are adjusted for fuel price changes. (p. 12)
  > the reference level is calculated as the mean or median of accepted offers over the last 90 days during competitive periods
- The three operators that default to accepted offers define the calculation base differently. ISO-NE counts periods when the unit was in economic [[Merit Order|merit order]], MISO those without transmission constraints and splits peak from off-peak hours, and NYISO keeps only 6 a.m. to 9 p.m., drops weekends, holidays and offers below $15/MWh, and gives no explicit definition of competitive. The authors say it is unclear which comes closest to a competitive bid. (p. 13)
  > The definition of competitive periods is, however, not consistent across analyzed [[Independent System Operator|ISOs]].
- Because the reference level is built from a plant's own past offers, a firm with enough market power can raise offers in unmitigated periods and lift its future reference level. The authors call this reference creep, cite experimental evidence for it, and find no measure against it in the tariffs they reviewed (2019-2020 versions). (p. 15)
  > Currently, this issue is addressed in none of the analyzed ISO tariffs
- Cost-based reference levels have their own weakness. They approximate marginal cost well, but rest on heat rates, O&M and opportunity costs disclosed by the owner, who has an incentive to overstate them. The authors note that [[PJM Interconnection|PJM]]'s [[Independent Market Monitor|market monitor]] has criticized such behavior in cost submissions (pp. 15-16). (p. 12)
  > regulators are unable to verify the accuracy of data disclosed
- The clustering method groups the 89 plants by efficiency and size with a k-means algorithm into four clusters (large and small coal, large and small combined-cycle gas) and sets one reference level per cluster from the pooled offers. This gives plants without recent offers of their own a level and dampens outliers. (p. 21)
  > apply a machine learning algorithm (k-means clustering) to cluster the 89 power plants in our sample
- The authors argue that clustering makes manipulation harder for two reasons: an unusual offer stands out against similar plants, and moving the cluster's level would take coordination between firms. This holds only when clusters are large enough to contain several owners, and the paper reasons it through without testing it. (p. 22)
  > Conducting reference creep would thus require significant coordination among firms.
- [[Start-Up Cost|Start-up cost]] distorts offer-based estimates. The start-up method keeps only offers from plants that also submitted a low first step (below 30 €/MWh), read as a sign that the plant was already running. It lowers the mean error to 7.27 €/MWh but yields a level for only 72 of 89 plants, against 82 for the benchmark, 85 for best response and 89 for clustering. (p. 30)
  > at the price of a reduced set of plants due to the restricted calculation basis
- The best-response method infers marginal cost as C' = p* - (QC - RD) / RD', where p* is the offer price, QC the firm's contracted quantity, RD its residual demand and RD' the slope of that demand (p. 18). It produces fewer outliers, but needs contract positions, which the authors had to estimate, and firms can influence the result in real time. (p. 32)
  > firms are able to influence the reference levels in real-time
- Contract cover changes the direction of the incentive. A firm whose contracted quantity exceeds its market sales is a net buyer and gains from bidding below marginal cost; a net seller gains from bidding above it. The authors use this to explain why coal offers in the sample often fall short of marginal cost. (p. 32)
  > When firms need to meet certain contract obligations, they often price below marginal cost.
- On average the error has a direction, but the paper is not consistent about it. Average signed deviations are +6.11 €/MWh for the benchmark, +2.71 for best response, +0.39 for start-up and -1.57 for clustering (Table A.3, p. 44; Figure 6 shows -1.61), and page 31 says overestimation prevails. The medians are -0.59, +0.59, -3.18 and -1.99, and page 32 says that, best response aside, the levels are mostly below true marginal cost. Levels that are too high can leave market power unnoticed at consumers' cost. Levels that are too low could hurt producers, which the margin in the conduct test is meant to absorb (p. 32). (p. 31)
  > overestimation of marginal cost is more prevalent than underestimation
- Simulated on December 4-10, 2017 with clustered reference levels and thresholds of 20 € or 50% for both conduct and impact, mitigation is triggered in 4 of 168 hours. The authors call this a somewhat reasonable incidence of intervention. (p. 34)
  > Out of the 168 hours in our weekly sample, mitigation occurs in 4 hours
- In the four mitigated hours only, supplier surplus falls by 32.90% and buyer surplus increases by 25.60% on average, with total welfare up 6.57%. Measured with engineering marginal cost, the supplier loss is 47.33% and the welfare gain 6.51%. No figure is given for the whole week. (p. 34)
  > supplier surplus on average decreases by 32.90 % and buyer surplus increases by 25.60 %
- The authors recommend that system operators consider clustered reference levels, and expect accurate mitigation to matter more as flexible fossil plants set prices in systems with growing intermittent renewables and limited storage. (p. 35)
  > System operators should hence consider the adoption of this approach for AMP purposes.

## Mental Models

- **Two costs of a wrong reference level:** If the proxy for marginal cost is too high, market power passes the screen and buyers pay. If it is too low, competitive offers can be cut below cost and sellers pay. Accuracy therefore helps both sides, and a wide threshold is a way to live with a poor estimate (pp. 9, 31-32; the point about wide thresholds is this extraction's inference).
- **Do not let the regulated party write its own benchmark:** A benchmark built from one firm's own offers or its own cost statements can be moved by that firm. Pooling comparable plants with different owners weakens the link between a firm's behavior and its own limit, though it needs enough owners per group (pp. 15 and 22).
- **Net position sets the direction of bidding:** With forward sales or retail obligations above its market output, a generator wants a low price and may bid below cost. With uncovered output it wants a high price. At the exact contract position it has no reason to move the price and bids at marginal cost, which is how the authors locate the unobserved [[Maximum Daily Quantity|contract quantity]] (p. 19).
- **Fuel-adjusted past offers:** To reuse an old offer at today's prices, solve the cost equation for the efficiency that would justify the old offer at old fuel and carbon prices, then recompute the offer with that efficiency at current prices. This keeps the offer's degree of competitiveness and removes input price changes (p. 42).

## Limitations

- Version mismatch: the registry lists the 2024 journal article, while the supplied text is ifo Working Paper No. 387 of December 2022. Numbers and pages here belong to the working paper and were not compared with the published version.
- The accuracy test covers one week in December 2017 in one market, chosen for its high share of fossil production. No other week, season or market is tested.
- The welfare result rests on four hours. It is an average for those hours and must not be read as a weekly or annual gain.
- The benchmark is an adaptation of NYISO rules to Iberian data: euro limits of 20 and 125 €/MWh replace the $15/MWh floor, and the authors designed the input price adjustment themselves because operators do not publish theirs. It does not measure the accuracy of NYISO's actual levels.
- True marginal cost is itself an estimate, with average efficiencies for plants without specific data and median O&M cost from a 2015 study. It leaves out [[Start-Up Cost|start-up cost]], by the authors' choice.
- Clustering groups plants by efficiency, and efficiency also enters the engineering cost used as the yardstick, so part of its good fit may come from the design of the test (extraction's inference, not discussed in the paper).
- The simulation keeps observed offers and does not model how firms would bid once mitigation is in place.
- The Iberian market had no nodal or zonal pricing, so the impact test is run for the whole market. US mitigation often concerns local constraints, where a cluster may include few competing owners.
- [[PJM Interconnection|PJM]]'s cost-based approach is left out of the comparison, and the US tariff review uses documents accessed in 2020.
- Small inconsistencies: the benchmark error is 11.53 in the abstract and 11.52 in the tables, and the clustering bias is -1.61 in Figure 6 and -1.57 in Table A.3.

## Implications

- A US test is a natural next step: compare clustered and unit-specific levels on published offer data, and check how many owners fall in each cluster inside constrained areas.
- When comparing mitigation between [[ISO New England|ISO-NE]], [[Midcontinent Independent System Operator|MISO]] and NYISO, check how each defines competitive periods first, since the same offers can give different reference levels.
- Coverage deserves as much attention as accuracy. A method that leaves plants without a level pushes them to another method, which mixes standards within one market.
- For research without access to plant cost data, pooled and fuel-adjusted offers of similar plants are a workable proxy for marginal cost, with the test conditions above kept in mind.
- A mitigation study should report results for mitigated hours and for the full period, because large percentages in a few hours can look like a market-wide effect.

## Concepts

- Automated Mitigation Procedure
- Reference Level
- Reference Creep
- Clustered Reference Level
- Best-Response Bidding
- [[Market Power Mitigation]]
- [[Conduct and Impact Test]]
- [[Pivotal Supplier]]
- [[Economic Withholding]]
- [[Short-Run Marginal Cost]]
- [[Price-Cost Markup]]
- [[Start-Up Cost]]
- [[Forward Contract]]
- [[Day-Ahead Market]]
- [[Merit Order]]
- [[Heat Rate]]
