---
type: report
title: PJM Manual 06 Financial Transmission Rights
publisher: PJM Interconnection
year: 2026
url: https://www.pjm.com/markets-and-operations/ftr
importance: core
fulltext: true
pillars:
- trading-risk
tags:
- pillar/trading-risk
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[PJM Interconnection]] (2026). *PJM Manual 06: [[Financial Transmission Right|Financial Transmission Rights]]*.

[Source](https://www.pjm.com/markets-and-operations/ftr)

## Summary

Manual 06, revision 35, effective September 24, 2026, is [[PJM Interconnection|PJM]]'s working rulebook for [[Auction Revenue Right|Auction Revenue Rights]] (ARRs) and [[Financial Transmission Right|Financial Transmission Rights]] (FTRs). The only change listed for this revision is a reference to the form used for elective-upgrade requests.

An FTR pays or charges its holder the hourly day-ahead [[Marginal Congestion Component|congestion price]] difference between two points, times its MW. It is financial only. An ARR is a claim on the money raised when FTRs are auctioned, valued at the clearing prices of the [[FTR Auction|Annual FTR Auction]].

Firm transmission customers get ARRs once a year. Stage 1A covers up to 60% of a network customer's [[Peak Demand|peak load]] from historical or replacement resources, Stage 1B goes up to the full peak load and adds hubs, zones and interfaces, and Stage 2 allocates the rest in two rounds. PJM must plan upgrades that keep Stage 1A rights feasible for ten years. Holders can keep the ARR, self-schedule it into an FTR, or bid for another path.

FTRs are then sold in long-term, annual and monthly auctions that maximize bid value subject to a [[Simultaneous Feasibility Test]]. The manual says this DC power flow test provides [[Revenue Adequacy|revenue adequacy]] by checking that the grid can support the awarded set under normal conditions.

The settlement rules cover the case where [[Transmission Congestion|congestion]] charges still fall short. Net positive portfolios are prorated each hour, excess charges fill gaps at month end, and what remains unfunded at the end of the planning period is met by an [[Uplift|uplift]] charged to FTR holders with net positive positions. Other sections cover forfeiture for holders whose virtual trades affect a binding constraint, defaulting members' positions, incremental and residual ARRs, and secondary trading.

## Question

How are [[Auction Revenue Right|Auction Revenue Rights]] and [[Financial Transmission Right|Financial Transmission Rights]] acquired, auctioned, valued, settled and unwound in [[PJM Interconnection|PJM]]?

## Method

An operating manual, not a study. [[PJM Interconnection|PJM]]'s Market Simulation and Market Settlements Development departments set out procedures, formulas and business rules that summarize or cite the Tariff and Operating Agreement. It holds a few worked examples and no market results. All 74 pages were read, including the [[Data Vintage|revision history]].

## Findings

- An FTR's hourly [[Target Allocation|target allocation]] in [[PJM Interconnection|PJM]] is its MW times the day-ahead [[Marginal Congestion Component|congestion price]] at the delivery point minus the day-ahead congestion price at the receipt point. If either point is an aggregate zone, the difference is weighted by each load bus's share of load at the annual peak. A participant's hourly total is the sum over all its [[Financial Transmission Right|FTRs]]. (p. 11)
  > The hourly economic value of an FTR is based on the FTR MW reservation and the difference between Day-ahead [[Transmission Congestion|Congestion]] Prices at the sink point (point of delivery) and the source point (point of receipt) designated in the FTR.
- A PJM [[FTR Obligation|FTR obligation]] becomes a charge when its path runs against the congested flow, while an [[FTR Option|FTR option]] is worth zero in that case. Options are sold only in the annual and monthly auctions, only on a subset of paths, and are not awarded when they clear below one dollar. (p. 12)
  > The hourly economic value of an FTR Option is zero (neither a benefit nor a liability) when the designated path is in the direction opposite to the congested flow.
- An ARR's target allocation for each round of the [[FTR Auction|Annual FTR Auction]] is (ARR MW / number of rounds) x (sink price - source price), using that round's clearing prices for FTR obligations. It can be negative, so an ARR can be a liability. Its value is therefore set by auction prices, not by the congestion that later occurs. (p. 15)
  > The settlements for [[Auction Revenue Right|Auction Revenue Rights]] will be based on the clearing prices from each round of the Annual FTR Auction.
- In Stage 1A of PJM's annual ARR allocation, a [[Network Integration Transmission Service|network service]] customer can request ARRs from active historical generation or Qualified Replacement Resources up to 60% of its [[Network Service Peak Load|network service peak load]]. Stage 1B covers the rest of [[Peak Demand|peak load]] and adds hubs, zones and interfaces as sources. Qualifying point-to-point customers are limited to 50% of their [[Firm Transportation|firm service]] in Stage 1A. (p. 21)
  > cannot exceed 60% of the participant’s total network service peak load in that zone or load aggregation zone
- Stage 2 of the ARR allocation has two rounds, each limited to half of the peak load left unallocated after Stage 1. The manual's example: a customer with 100 MW of peak load and 70 MW of Stage 1 ARRs may request (100-70)/2 = 15 MW in each round. (p. 30)
  > the ARR requests in each round of Stage 2 are limited to (100-70)/2 = 15 MW
- Every year PJM tests whether the grid can support Stage 1A ARRs covering 60% of network service peak load for the next ten years, with a zonal growth rate applied. If a year fails, PJM identifies a new or accelerated upgrade and recommends it for the [[Regional Transmission Expansion Plan|RTEP]], so Stage 1A rights are a driver of transmission planning. (p. 24)
  > PJM shall develop transmission system upgrades to maintain the feasibility of Stage 1A ARRs.
- PJM's Long-term FTR Auction covers the three planning periods after the current one and sells obligations only. It offers what is left after assuming that all ARRs from the last annual allocation, plus extra ARRs from an offline allocation run without transmission outages, are self-scheduled into FTRs. Five rounds each award 20% of the feasible capability. (p. 43)
  > are self-scheduled into FTRs, which shall be modeled as fixed injections and withdrawals in the Long-term FTR Auction. The Long-term FTR Auction is a multi-round auction consisting of five rounds. In each round, 20 percent of the feasible FTR available capability is awarded.
- PJM's Annual FTR Auction awards 25% of the whole system's feasible FTR capability in each of four rounds. Single-round monthly auctions then sell the residual capability for any single month left in the planning period, and let holders resell what they own. (p. 44)
  > In each of the four rounds, 25% of the feasible FTR capability of the entire PJM system is awarded.
- An ARR holder can convert its ARR into an FTR obligation by self-scheduling it as a price-taking buy bid in Round 1 of the Annual FTR Auction, up to the ARR's MW and on exactly the same source and sink. A quarter of the self-scheduled MW clears in each of the four rounds. (p. 46)
  > 25% of the MW amount self-scheduled in Round 1 will clear in each round.
- PJM FTR auctions pick the simultaneously feasible set of FTRs with the highest quote-based value. An A-to-B obligation clears at the negative of B-to-A. An option never clears below zero or below the obligation on the same path, and its price cannot be computed directly from nodal prices. (p. 46)
  > The clearing price of an A-to-B FTR Obligation is equal to the negative of the clearing price of a B-to-A FTR Obligation.
- The [[Simultaneous Feasibility Test]] uses a DC [[Power Flow Model|power flow model]] to check that the grid can support the awarded ARRs and FTRs under normal system conditions. The system must also sustain any single contingency with all facilities within short-term emergency ratings (p.62). PJM says the test provides [[Revenue Adequacy|revenue adequacy]], and also says it is not a reliability test or a model of actual operations. Annual auctions model outages expected to last two months or more. Monthly auctions model those of five days or more, plus shorter ones PJM thinks likely to cause revenue inadequacy. (p. 61)
  > It is not a system reliability test and is not intended to model actual system operating conditions.
- PJM may cut the capability it had raised to make infeasible Stage 1A ARRs fit, or reduce infeasibilities caused by selected modeled outages, but only under conditions that include ARR funding not being affected and net FTR auction revenue being positive. It also posts a list of future outages expected to cause infeasibilities, which may include outages that historically caused FTR underfunding. (p. 62)
  > only if ARR funding is not impacted and net FTR Auction revenues are positive
- When target allocations exceed day-ahead congestion charges in an hour, accounts whose FTR portfolio is net negative still settle at full target allocation. Accounts that are net positive share the available charges, including what the negative accounts pay, in proportion to their target allocations. Month-end excess can later offset the shortfall. (p. 57)
  > share of the total Day-Ahead Transmission Congestion Charges (including revenues resulting from the collection of the net negative target allocation positions) in proportion to its target allocation
- ARR or FTR deficiencies left at the end of PJM's planning period are paid through a transmission rights [[Uplift|uplift credit]]. The cost is charged to FTR holders in proportion to their net FTR target allocation. Holders with a net negative position are exempt. (p. 58)
  > are satisfied through a transmission rights uplift credit, the costs of which are allocated as charges to FTR holders on a pro-rata basis according to their net FTR target allocation position
- Long-term, annual and monthly auction revenues go first to ARR holders, up to the value of their ARRs at annual auction prices. Anything above that funds FTR target allocation shortfalls over the planning period. Congestion money still left at the end of the period covers ARR deficiencies and then goes to ARR holders pro rata, excluding those with a net negative ARR position. (p. 54)
  > Excess revenues after distribution to ARR holders will be used to fund any shortfall in FTR Target Allocations over the Planning Period.
- Under PJM's [[FTR Forfeiture Rule|forfeiture rule]], a holder of an auction-bought FTR loses hourly congestion credit tied to a day-ahead binding constraint when its [[Increment Offer|increment offers]], [[Decrement Bid|decrement bids]] or [[Up-to Congestion Transaction|up-to congestion]] trades widened the day-ahead price spread on the FTR path beyond the real-time spread. The virtual portfolio counts if its net flow meets a threshold stated as the greater of 0.1 MW or ten percent of the constraint limit. The loss is capped at the FTR's profit over its hourly cost. (p. 59)
  > exceeds the physical limit of such binding constraint by the greater of 0.1 MW or ten percent
- When a member defaults, PJM ends its rights to forward FTR positions and uses reasonable efforts to start resolving each one within two applicable auctions. It may offer a position in a regular or special auction, let it go to settlement, or choose another course meant to minimize members' losses. The resulting net charges or credits enter the [[Default Socialization|Default Allocation]] Assessment. (p. 49)
  > use reasonable efforts to initiate within two applicable auctions the following procedures to settle, liquidate or otherwise resolve each Financial Transmission Rights position
- Customers whose transmission projects or upgrades create new capability can receive Incremental ARRs for thirty years or the life of the facility, whichever is less. For [[Interconnection|interconnection]] and upgrade customers, the final assignment in each of three rounds must be between one third of 80% and one third of 100% of PJM's earlier non-binding estimate. (p. 35)
  > Incremental ARRs will be effective for thirty years or the life of the facility or upgrade, whichever is less.

## Mental Models

- **Two rights, two prices:** An ARR is paid from auction proceeds at [[FTR Auction|Annual FTR Auction]] prices. An FTR is paid from day-ahead [[Transmission Congestion|congestion]] charges at hourly congestion prices. An ARR holder can keep the first, self-schedule into the second on the same path, or bid for a different path. Miner's inference: the choice is between a price set at auction and an uncertain congestion outcome.
- **Feasibility as a funding test:** If the grid can support all awarded rights under normal conditions, [[PJM Interconnection|PJM]] expects congestion charges to cover them. Miner's inference: the promise holds only as far as the modeled grid matches the grid that operates, which is why the rules on which outages to model matter.
- **The deficiency waterfall:** FTR shortfalls are handled in order: proration in the hour, excess charges from other hours in the month, then remaining excess for earlier months in the planning period, with any balance carried forward. At period end leftover excess covers ARR deficiencies, and any right still deficient is made whole by [[Uplift|uplift]] on FTR holders with net positive positions.
- **Options cost the auction more room than obligations:** The feasibility check counts counterflow from obligations but ignores counterflow from options, and tests each constraint against the worst combination of awarded options and obligations. Miner's inference: an option therefore frees no room for other bidders, unlike an obligation in the counterflow direction.

## Limitations

- This is a rulebook. It gives no clearing prices, payout ratios, [[Uplift|uplift]] amounts, forfeitures or default losses, so it cannot show how well the design works.
- The manual restates or cites the Tariff and Operating Agreement on many points. Credit rules are only referenced (Tariff [[PJM Attachment Q|Attachment Q]]), and billing detail sits in Manuals 28 and 29. The allocation of [[Balancing Congestion|balancing congestion]] is not explained beyond the market suspension case.
- The text on ARR reassignment is not consistent: pages 24, 28 and 32 say the [[Load-Serving Entity|LSE]] gaining load must request it, while page 32 also calls it an automatic process conducted daily.
- The formula on page 55 and the calculation under the proration example on page 31 are missing from the extracted text. The ARR formula was taken from page 15, and no prorated MW result is given here.
- The forfeiture language on page 59 is hard to read as printed (a flow that "exceeds the physical limit" by 0.1 MW or ten percent, and "an increasing the value"). The finding paraphrases it, so check the Operating Agreement before relying on the threshold.
- Page 44 still says existing off-peak [[Financial Transmission Right|FTRs]] will expire by June 2026, although this revision takes effect in September 2026.
- Rules on FTR class types, bid limits, external load-serving entities, new zones, alternate Stage 1 resources, nodal remapping, storage charging and market suspensions were read but are not turned into findings.

## Implications

- Miner's inference: a model of FTR returns in [[PJM Interconnection|PJM]] should include the [[Uplift|uplift]] charge, because holders with net positive positions help pay for deficiencies in the same rights they hold.
- Miner's inference: traders who hold [[Financial Transmission Right|FTRs]] and also place virtual trades need to track constraint flows across both books, since the forfeiture test looks at the holder's whole virtual portfolio.
- Miner's inference: the capability on sale in the long-term auction depends on the previous ARR allocation, so changes to ARR rules also change long-term FTR supply.
- Miner's inference: outage assumptions deserve as much attention as load and fuel when valuing FTRs, because the length of an outage decides whether the annual or monthly auction models it.

## Concepts

- [[Financial Transmission Right]]
- [[Auction Revenue Right]]
- [[FTR Auction]]
- [[FTR Obligation]]
- [[FTR Option]]
- [[Self-Scheduled FTR]]
- [[Simultaneous Feasibility Test]]
- [[Target Allocation]]
- [[Revenue Adequacy]]
- [[FTR Payout Ratio]]
- [[FTR Forfeiture Rule]]
- [[Uplift]]
- [[Virtual Bidding]]
- [[Default Socialization]]
- [[Network Service Peak Load]]
- Incremental Auction Revenue Right
- Residual ARR
