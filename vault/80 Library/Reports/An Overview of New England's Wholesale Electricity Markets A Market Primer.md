---
type: report
title: An Overview of New England's Wholesale Electricity Markets A Market Primer
publisher: ISO New England Internal Market Monitor
year: 2025
url: https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf
importance: core
fulltext: true
pillars:
- wholesale-design
- regional-markets
- capacity-adequacy
- trading-risk
tags:
- pillar/wholesale-design
- pillar/regional-markets
- pillar/capacity-adequacy
- pillar/trading-risk
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

[[ISO New England]] Internal [[Independent Market Monitor|Market Monitor]] (2025). *An Overview of New England's Wholesale Electricity Markets: A Market Primer*.

[Source](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf)

## Summary

[[ISO New England]]'s Internal [[Independent Market Monitor|Market Monitor]] wrote this primer so readers can follow its quarterly and annual reports. The May 2025 version adds the [[Day-Ahead Ancillary Service|day-ahead ancillary services]] market and drops the older forward reserve section.

It starts with energy. Prices at more than a thousand nodes equal an energy, a [[Transmission Congestion|congestion]] and a [[Marginal Loss Component|loss component]]. The [[Day-Ahead Market|day-ahead market]] is financial and hourly. The [[Real-Time Market|real-time market]] is physical, prices every five minutes and settles only deviations from day-ahead positions. [[Fast-Start Pricing|Fast-start pricing]] separates dispatch from pricing so that inflexible units can set the price. [[Uplift]] covers as-offered costs, and some opportunity costs, that prices do not recover.

Reserves come next. Since February 28, 2025 the day-ahead market has [[Co-Optimization|co-optimized]] energy with four reserve products, settled as call options against the real-time [[Trading Hub|Hub price]]. Real-time reserves have no offers, so their prices reflect opportunity cost, up to administrative penalty factors. [[Frequency Regulation|Regulation]] pays for capacity and movement, adjusted by performance. Voltage support and [[Black Start Service|blackstart]] are paid at administrative rates.

The [[Capacity Market|capacity market]] buys supply about three years ahead against an administrative demand curve. [[Pay-for-Performance]] then charges or credits each resource during reserve shortages. [[Financial Transmission Right|Financial transmission rights]] pay the day-ahead congestion difference between two points.

The last section covers mitigation. Energy offers are replaced with reference values only when each applicable structure, [[Conduct and Impact Test|conduct and impact test]] is failed. In the capacity market the monitor reviews high delist bids from existing resources and out-of-market support for new ones.

The primer explains rules and gives worked examples. It reports no market data, and it says the Tariff governs where the two differ.

## Question

How do New England's energy, [[Ancillary Service|ancillary service]], capacity and transmission rights markets clear, set prices, settle and guard against market power?

## Method

Descriptive primer by the Internal [[Independent Market Monitor|Market Monitor]], version 2, dated May 23, 2025. It draws on the [[ISO New England|ISO-NE]] Tariff, manuals and operating procedures, with simplified numeric examples. There is no statistical analysis. All 83 pages were read.

## Findings

- A [[Locational Marginal Pricing|locational marginal price]] in New England is the sum of an energy, a [[Transmission Congestion|congestion]] and a [[Marginal Loss Component|loss component]]. The [[System Energy Price|energy component]] is the same everywhere and is measured at a [[Reference Point|reference point]], the load-weighted average of all nodal prices. Energy is priced at over a thousand nodes. The [[Trading Hub|Hub price]] is the simple average of the nodes that make up the Hub, 32 of them as of December 31, 2022. (p. 22)
  > The LMP at each location is the sum of three components: energy, congestion, and loss
- Energy settles twice: day-ahead MWh times the day-ahead price, then the real-time deviation times the real-time price. In the primer's example a [[Load-Serving Entity|load-serving entity]] clears 100 MWh at $50 and uses 125 MWh when the real-time price is $48. It pays $5,000 plus $1,200, or $6,200. The day-ahead purchase hedges price for the cleared volume but not the volume itself. (p. 36)
  > charge of $6,200 (-$5,000 + (-$1,200)).
- The two energy markets run on different clocks. Day-ahead bids are due by 10:30 a.m. Eastern the day before and clear hourly. In real time, dispatch software generally runs every ten minutes for output 10 to 15 minutes ahead, and prices are produced every five minutes. Fast-start commitment runs every 15 minutes and looks 90 minutes to four hours ahead. (p. 26)
  > Real-time prices, however, are produced every five minutes.
- [[Fast-Start Pricing|Fast-start pricing]] separates dispatch from pricing. Dispatch respects the fact that many fast-start units can only be off or at full output. Pricing then treats them as able to run anywhere from 0 MW to their maximum and spreads start-up and no-load costs over each MW. They can therefore set the price more often, and prices better reflect their cost. (p. 29)
  > The pricing process, however, treats fast-start resources as able to be dispatched between 0 MW and EcoMax, thereby eliminating their lumpiness.
- Operators sometimes act outside the market software, for example by cutting external transactions, holding generators back to save fuel, committing extra units, dispatching by hand or adding a reserve bias. The monitor says such actions can distort prices and may point to software limits, missing products or design gaps, so they need review. (p. 29)
  > It is important that market monitors assess out-of-market actions, as they can have significant market impacts and sometimes distort outcomes and market efficiency.
- Virtual trades exist only in the [[Day-Ahead Market|day-ahead market]] and settle on the difference between day-ahead and real-time prices. Virtual supply profits when the day-ahead price is higher, and virtual demand when it is lower. Profitable virtual trades generally pull day-ahead commitment closer to real-time needs, which narrows the price gap. The examples ignore transaction charges and other costs. (p. 34)
  > Generally, profitable virtual transactions help to more efficiently commit generation in the day-ahead market so that it better aligns with real-time needs.
- [[Uplift]] in New England is called [[Net Commitment Period Compensation]]. It follows a no-worse-off principle: a unit that follows [[Independent System Operator|ISO]] instructions should earn as much as its next-best alternative. Day-ahead uplift recovers as-offered production cost. Real-time uplift also covers opportunity costs, for example for a unit dispatched below its economic point when fast-start pricing raises the energy price. (p. 37)
  > The “no-worse off” principle underpins the design of uplift payments.
- New England has six external interfaces with New York, Hydro-Québec and New Brunswick. Listed capability totals 5,171 to 5,371 MW for imports and 3,650 MW for exports. The largest are Phase II from Québec (2,000 MW in, 1,200 MW out) and New York North (1,400 to 1,600 MW in, 1,200 MW out). The table carries no date, and the primer says limits frequently vary with weather, outages and contingencies. (p. 41)
  > New Brunswick (Canada) New Brunswick .I.SALBRYNB345 1 1,000 550 Total 5,171 – 5,371 3,650
- [[Coordinated Transaction Scheduling]] with New York clears price-spread bids for the New York North interface every 15 minutes, without fees. It relies on forecasts: [[ISO New England|ISO-NE]]'s supply data is set 45 minutes ahead and NYISO forecasts 30 minutes ahead. Schedules are therefore not always economic once prices are known, and participants carry that risk because no uplift is paid. (p. 45)
  > participants assume the risks of forecast error; there is no NCPC paid to transactions clearing out-of-merit.
- The [[Day-Ahead Ancillary Service|day-ahead ancillary services]] market began on February 28, 2025. The earlier Forward Reserve Market had run separately from energy and covered only some reserves in some [[On-Peak Block|on-peak hours]]. The new design clears energy together with ten-minute spinning, ten-minute non-spinning and thirty-minute reserves plus [[Energy Imbalance Reserve]]. (p. 47)
  > However, the [[Frequency Response Measure|FRM]] operated separately from the energy market and procured only a subset of required [[Operating Reserve|operating reserves]] in only certain on-peak hours.
- The Forecast Energy Requirement makes cleared physical energy plus Energy Imbalance Reserve meet or exceed the ISO's [[Long-Term Load Forecast|load forecast]] in every hour. Its price is paid to all supply that helps meet it. Physical day-ahead energy therefore earns this price on top of the locational price, and Energy Imbalance Reserve awards earn it too. (p. 49)
  > This means that resources cleared to provide physical DA energy are paid the FER Price, in addition to the DA LMP. EIR awards also receive the FER Price.
- Day-ahead reserves settle as a call option. The seller receives cleared MW times the clearing price and owes awarded MW times the amount by which the real-time Hub price exceeds the [[Strike Price|strike price]]. The strike price is the expected real-time Hub price for that hour plus $10. Running and selling energy in real time can offset the charge. (p. 50)
  > Close-out Charge = Awarded MW × max(RT Hub LMP−Strike Price, 0)
- Participants submit no price offers for real-time reserves, so the price reflects opportunity cost. In the primer's example energy clears at $110 per MWh and a unit has offered its top 50 MW at $100. Dispatch holds 40 MW of that as reserve. The unit forgoes $10 per MWh of margin, so the reserve price is $10 and the unit is indifferent between the two uses. (p. 53)
  > Participants do not submit offer prices to provide reserves in the [[Real-Time Market|real-time market]].
- Penalty factors cap what the market will pay to avoid a reserve shortage: $50 per MWh for ten-minute spinning, $1,500 for total ten-minute, $1,000 for minimum total thirty-minute, and $250 for total thirty-minute and for zonal reserves. The primer puts the highest possible reserve price at $2,550, the sum of the first three. It says this generally also acts as an adder to the real-time energy price. (p. 55)
  > the highest possible reserve clearing price is $2,550/MWh ($50 + $1,500 + $1,000).
- [[Frequency Regulation|Regulation]] pays separately for capacity and for movement. Capacity is the smaller of five times the unit's response rate in MW per minute and half the gap between its high and low regulation limits. Movement is measured on the ideal response, not actual output, so exaggerated swings earn nothing extra. A [[Regulation Performance Score|performance score]] from 0 to 1 scales both payments. (p. 58)
  > Regulation capacity is defined as the minimum of (1) five times the automatic response rate (i.e., the rate (MW/Minute) at which the generator can change its output), and (2) one-half of the difference between the regulation high and low limits.
- The [[Forward Capacity Auction]] buys capacity about three years ahead for a June-to-May year. For example, the 2023 auction (FCA 17) covers June 2026 to May 2027. A descending clock starts at a price typically 1.6 times [[Net Cost of New Entry|Net CONE]] and falls until supply equals an administrative demand curve. All cleared resources receive the clearing price, which can differ in import- and export-constrained zones. Annual and monthly reconfiguration auctions adjust positions later. (p. 66)
  > Scaled up Net CONE price (typically 1.6 x Net CONE) to begin auction
- In a capacity scarcity condition each resource is credited or charged (actual MW minus obligation MW times [[Balancing Ratio|balancing ratio]]) times the performance payment rate. With 15,000 MW of load and reserve needs against 20,000 MW of obligations the ratio is 75 percent. A 100 MW obligation then owes 75 MW: delivering 80 MW earns a credit on 5 MW, and 70 MW a charge on 5 MW. A resource with no obligation is paid for all it delivers. (p. 71)
  > Performance Credit/Charge = (ACP MW – [[Capacity Supply Obligation|CSO]] MW * BR) * PPR
- An FTR's hourly value is its MW times the day-ahead [[Marginal Congestion Component|congestion component]] at the sink minus that at the source. A negative result is a charge to the holder. Holders with positive values are paid from day-ahead and real-time [[Congestion Revenue|congestion revenue]] and from holders with negative values. The primer says speculation is permitted because it adds liquidity and competition, and warns that an FTR can quickly turn into an obligation. (p. 75)
  > a [[Target Allocation|target allocation]] is calculated by multiplying the MW amount of the FTR by the difference in the day-ahead congestion components of the FTR’s sink and source locations.
- An energy offer is mitigated only if it fails every test that applies. General threshold energy (real-time only) needs a [[Pivotal Supplier|pivotal supplier]], an offer above reference by the lower of $100 per MWh and 300 percent, and a price effect of the lower of $100 per MWh and 200 percent. In import-constrained areas both thresholds are the lower of $25 per MWh and 50 percent. Reliability commitments use a 10 percent conduct test alone. (p. 81)
  > Supply offers are only mitigated when a violation of each applicable test occurs.
- Capacity mitigation works on both sides. For existing resources the monitor reviews delist bids above the Dynamic Delist Bid Threshold and replaces an uncompetitive bid with its own estimate of a competitive one if the supplier is pivotal (retirements and permanent delists get a portfolio benefits test instead). For new resources it checks case by case whether out-of-market support would distort outcomes. Resources below 5 MW, passive [[Demand Response|demand response]] and those with no financial ties to load-serving entities or state-sponsored programs are exempt. (p. 82)
  > Resources below 5 MW, passive demand response, and those with no financial ties to load-serving entities or state-sponsored programs are exempt from mitigation.
- The monitor also watches for linked positions. It monitors and mitigates virtual bids by holders of [[Financial Transmission Right|financial transmission rights]], because those bids can create or magnify the congestion that pays the holder. [[Physical Withholding|Physical withholding]], such as false outage declarations, is monitored separately and handled after the fact by referral. (p. 83)
  > and [[Decrement Bid|decrement bids]] can be used to create or magnify congestion that benefits the holders of FTRs.

## Mental Models

- **Forward position first, then pay for the deviation:** The same shape appears in energy and in capacity. A participant takes a forward position (day-ahead MWh, or a [[Capacity Supply Obligation]]) and later settles only the difference between that position and what it delivered. To read any charge, find the forward quantity, the delivered quantity and the price applied to the gap.
- **Indifference is the test of a good price:** Reserve prices are set so that a unit held back earns what it gave up in energy, and [[Uplift|uplift]] makes a unit no worse off than its next-best alternative. In both cases the aim is that following the [[Independent System Operator|ISO]]'s instruction is never the losing choice.
- **A product is paid for every constraint it helps meet:** Under the [[Participation Payment Principle|participation payment principle]], [[Synchronized Reserve|ten-minute spinning reserve]] can meet the spinning, ten-minute and thirty-minute requirements, so it collects the value of each. If only the thirty-minute requirement binds at $40, all three products earn $40. If the ten-minute requirement binds at $70, the thirty-minute product does not earn that price.
- **Convergence means unbiased, not equal:** Day-ahead and real-time prices will differ often because conditions change. The primer's test is whether day-ahead prices are an unbiased expectation of real-time prices given what was known, so a single day's gap proves little.
- **Marginal-cost energy offers leave fixed cost unpaid:** The primer describes the capacity payment as a way to recover the fixed costs, or [[Missing Money|missing money]], that marginal-cost energy offers ignore. In return the resource must offer into the energy market and carries a financial obligation during scarcity.

## Limitations

- This is a teaching document. It gives no market data, so it cannot show how often these mechanisms bind or what they cost. The authors say the Tariff and Procedures govern in any discrepancy.
- Table 4-1 on page 35 looks wrong in one row: a 100 MWh import at $45 is shown as a $3,375 credit, although the stated method gives $4,500. With $4,500 the day-ahead total would be -$700 rather than -$1,825, and the combined total -$900 rather than -$2,025 (our arithmetic).
- Footnote 9 on page 19 says reserves are not presently priced in the [[Day-Ahead Market|day-ahead market]]. Section 5 of the same document describes day-ahead reserve pricing in place since February 28, 2025, so the footnote appears to be left from the earlier version.
- Several details carry older dates: load zone counts from November 2022, Hub node counts from December 2022, and [[Forward Capacity Auction|FCA]] 17 in 2023 as the [[Capacity Market|capacity auction]] example.
- The [[Pay-for-Performance]] rate in dollars per MWh and the stop-loss limits are not given, so the size of a performance charge cannot be computed from this document alone.
- The highest reserve price of $2,550 leaves out the $250 total thirty-minute [[Transmission Constraint Penalty Factor|penalty factor]]. The primer does not explain why.
- Interface capabilities in Table 4-5 have no date, and the text says they vary with system conditions.
- The mitigation table prints thresholds as a 'minimum of' a dollar and a percentage value. They are read here as the lower of the two. The section is written by the Internal [[Independent Market Monitor|Market Monitor]], which administers that mitigation.
- Several charts did not extract as text, including the reserve requirement breakdown in Figure 6-1, so figures come from prose and tables.

## Implications

- A day-ahead reserve seller is short a call option on the [[Trading Hub|Hub price]], so its risk is a real-time spike in hours when it does not run (inference from the settlement formula).
- During a reserve shortage a New England resource faces several prices at once: energy, reserves with penalty factors, and [[Pay-for-Performance]] if the total ten-minute or thirty-minute requirement is short.
- Analysts comparing day-ahead energy revenue before and after February 28, 2025 should add the Forecast Energy Requirement price, because physical day-ahead energy earns it on top of the locational price (inference).

## Concepts

- [[Locational Marginal Pricing]]
- [[Marginal Congestion Component]]
- [[Marginal Loss Component]]
- [[System Energy Price]]
- [[Reference Point]]
- [[Two-Settlement System]]
- [[Day-Ahead Market]]
- [[Real-Time Market]]
- [[Security-Constrained Unit Commitment]]
- [[Security-Constrained Economic Dispatch]]
- [[Reliability Unit Commitment]]
- [[Fast-Start Pricing]]
- [[Pricing Run]]
- [[Price Formation]]
- [[Virtual Bidding]]
- [[Increment Offer]]
- [[Decrement Bid]]
- [[Price Convergence]]
- [[Net Commitment Period Compensation]]
- [[Uplift]]
- [[Lost Opportunity Cost]]
- [[Coordinated Transaction Scheduling]]
- Total Transfer Capability
- [[Day-Ahead Ancillary Service]]
- [[Energy Imbalance Reserve]]
- Forecast Energy Requirement
- Reserve Close-Out Cost
- Forward Reserve Market
- [[Co-Optimization]]
- [[Operating Reserve]]
- [[Synchronized Reserve]]
- [[Non-Synchronized Reserve]]
- [[Thirty-Minute Reserve]]
- [[Reserve Penalty Factor]]
- [[Scarcity Pricing]]
- [[Participation Payment Principle]]
- [[Frequency Regulation]]
- [[Regulation Mileage]]
- [[Regulation Performance Score]]
- [[Black Start Service]]
- [[Reactive Power]]
- [[Forward Capacity Market]]
- [[Forward Capacity Auction]]
- [[Capacity Supply Obligation]]
- [[Net Cost of New Entry]]
- [[Descending Clock Auction]]
- [[Loss of Load Expectation]]
- [[Missing Money]]
- [[Pay-for-Performance]]
- [[Balancing Ratio]]
- [[Stop-Loss Limit]]
- [[Financial Transmission Right]]
- [[Target Allocation]]
- [[Simultaneous Feasibility Test]]
- [[Congestion Revenue]]
- [[Auction Revenue Right]]
- [[Independent Market Monitor]]
- [[Market Power Mitigation]]
- [[Economic Withholding]]
- [[Physical Withholding]]
- [[Pivotal Supplier]]
- Dynamic Delist Bid Threshold
- [[Minimum Offer Price Rule]]
