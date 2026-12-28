# US Electricity Markets 101

A five-page introduction for someone who knows electricity markets, EPTR in particular, but
not the US. Numbers are as of 2026-11-01 and come from the repo's field guides in
`vault/70 Field Guides/`, which cite their primary sources. This market changes monthly, so
check the date before you rely on a number. A few background statements are general knowledge that this repo has not
checked against a primary source: the share of load in organized markets, the count of
retail-choice states, and why ERCOT sits outside most FERC jurisdiction.

## 1. The shape of the system

**Three grids, not one.** The Lower 48 runs as three synchronous interconnections: Eastern,
Western and Texas. Transfers between them are small. Inside them, dozens of *balancing
authorities* each keep supply equal to demand every moment (EIA counts 60 US balancing areas
in its EIA-930 data).

**Two models of how power is sold.**

- **Organized markets.** Seven grid operators run central wholesale markets with locational
  prices. About two-thirds of US load is served inside them.

  | Operator | Area |
  |---|---|
  | PJM | Mid-Atlantic and Ohio Valley; the largest |
  | MISO | Midwest and the South-central states |
  | ERCOT | Most of Texas |
  | CAISO | California |
  | SPP | Great Plains |
  | NYISO | New York |
  | ISO-NE | New England |

- **Vertically integrated utilities.** The Southeast and most of the West outside California
  have no central market. Utilities own generation, plan to meet load, and trade bilaterally.
  The West is now choosing between two day-ahead markets:
  - CAISO's EDAM went live May 1, 2026 with PacifiCorp.
  - SPP's Markets+ targets October 2027.

**Who governs what.** Authority is split, and the split explains most US policy fights.

| Body | Controls |
|---|---|
| FERC (federal) | Wholesale sales and interstate transmission, under the Federal Power Act |
| States (public utility commissions) | Retail rates, distribution, siting of plants and lines, and what gets built |
| NERC | Reliability standards, under FERC oversight |
| NRC | Nuclear licensing |
| EPA | Emissions |
| CFTC | Derivatives |

No federal body owns *resource adequacy* (having enough capacity). FPA §215 bars NERC and
FERC from ordering new capacity. ERCOT sits mostly outside FERC jurisdiction because the
Texas grid barely connects across state lines; the Texas commission (PUCT) regulates it.

**EPTR comparison.** Turkey has one market operator, one national price and one data
platform. The US has seven market designs and seven data portals. Prices differ by node,
and there is no national price.

## 2. How an organized market works

Every US ISO/RTO runs the same core: **security-constrained unit commitment and economic
dispatch over a full network model, priced at the margin of each node.**

**The daily sequence (PJM as the example).**

1. **Day-ahead (D-1).** Bids and offers close at 11:00. The engine commits units over a
   48-hour horizon (SCUC: a mixed-integer program), then dispatches and prices them (SCED: a
   linear program). Results post by about 13:30. The output is hourly prices at every node
   and financially binding schedules.
2. **Reliability unit commitment.** After the day-ahead run the operator can commit extra
   units if bids fall short of its own load forecast.
3. **Real time.** SCED re-dispatches every five minutes against actual conditions.

The others vary the timing:
- CAISO adds a 15-minute market between day-ahead and five-minute dispatch.
- ERCOT's day-ahead market is voluntary and purely financial, and its real-time prices
  settle on 15-minute intervals.

**The price: LMP.** A locational marginal price is the cost of serving one more MW at a node.
It is a *shadow price* of the dispatch optimization, not a posted offer:

$$p_n = \lambda - \sum_k \phi_{n,k}\,\mu_k + \ell_n$$

| Term | Meaning | Units |
|---|---|---|
| λ | Energy price at the reference bus | $/MWh |
| μ_k | Shadow price of transmission constraint k (zero unless it binds) | $/MWh |
| φ_{n,k} | Flow on constraint k per MW injected at node n | unitless |
| ℓ_n | Marginal loss component | $/MWh |

Operators publish all three components. In ISO-NE files, LMP = energy + congestion + loss
holds to the cent.

*Example.* Two nodes share a 1,000 MW line:
- Node A has generation at $30/MWh.
- Node B has 1,400 MW of load and local generation at $80/MWh.

The line binds, so A sends 1,000 MW and B's plant runs 400 MW. Prices are A = $30 and
B = $80. Cash for the hour:

| Party | Cash |
|---|---:|
| Load at B pays | $112,000 |
| Generator A receives | $30,000 |
| Generator B receives | $32,000 |
| Left over: congestion rent, 1,000 MW × $50 | $50,000 |

That rent funds financial transmission rights (FTRs, called CRRs in ERCOT and TCCs in
NYISO). Holders buy them in auctions to hedge price differences between locations.

**Two settlements.** Day-ahead positions are paid at the day-ahead price. Only the deviation
settles at real time:

$$S = q_{DA}\,p_{DA} + (q_{RT} - q_{DA})\,p_{RT}$$

A load that clears 100 MWh at $50 and uses 125 MWh with real time at $48 pays $5,000 +
$1,200 = $6,200. There is no separate imbalance price: no SMF direction, no k/l
coefficients, no KÜPST-style deviation charge in most markets. Being long or short in real
time is just exposure to the real-time LMP.

**Virtual trading.** Financial participants submit *virtual* bids and offers (INC/DEC) that
buy day-ahead and sell back in real time, or the reverse. They hold no plants. Their role is
to pull day-ahead prices toward expected real-time prices.

**Energy and reserves clear together.** Every ISO now co-optimizes energy and reserves. ERCOT
was the last, going live with RTC+B on 2025-12-05. Because the same MW cannot be sold twice,
scarcity of reserves shows up inside the energy price through *reserve demand curves*.

**Price caps.** There is no single cap. Several numbers cap different things:
- $1,000 to $2,000/MWh: offer caps
- $3,700/MWh: PJM's shortage energy price (the $2,000 offer cap plus $1,700 of reserve penalties)
- $5,000/MWh: ERCOT's cap on day-ahead offers, and its limit on the system energy price. Real-time offers stop at $2,000 (Nodal Protocols §4.4.11, 2026-12-01)
- up to $30,000/MWh: PJM's day-ahead dispatch-run penalty factor for a transmission constraint

Penalty factors matter more than they sound. In H1 2026 they added $14.75/MWh to PJM's
real-time load cost, according to its market monitor.

**Uplift.** When market prices do not cover a unit that the operator committed, it is
made whole. The payment is called operating reserve credits (PJM), RSG (MISO), NCPC
(ISO-NE) or BPCG (NYISO). The role is like *Fark Tutarı*, except that the US publishes
uplift by resource, with a delay.

**Market monitors.** Each ISO has an independent market monitor that mitigates offers
(conduct and impact tests, the three-pivotal-supplier test) and publishes State of the Market
reports. Those reports are the best single source on how each market really performed.

## 3. Paying for reliability: capacity

Energy prices alone rarely pay for the plants needed on the few hardest hours. The markets
split on what to do about it:

| Market | Construct | Latest price |
|---|---|---|
| PJM | Forward auction (Reliability Pricing Model) on a demand curve | $325/MW-day UCAP for 2028/29, the cap |
| MISO | Seasonal prompt auction; self-supply allowed | about $116–126/MW-day, 2026-27 |
| NYISO | Monthly spot auctions on demand curves | $132/kW-yr in New York City, $51 elsewhere |
| ISO-NE | Moving from forward to prompt auctions from 2028 | $3.58/kW-month, 2027/28 |
| ERCOT | **Energy-only**: no capacity product; scarcity pricing pays instead | n/a |
| CAISO, SPP | Load must contract or self-supply capacity; no public price | n/a |

How the PJM requirement is set:
1. Planners find the reserve level that meets a one-day-in-ten-years loss-of-load standard.
2. They convert it to *accredited* capacity (UCAP). Each technology counts at a fraction of
   its nameplate: nuclear 96%, gas combined cycle 75%, 4-hour battery 57%, tracking solar 7%
   for 2029/30.
3. A demand curve is drawn around that target.

What a capacity price means for a bill: at $325/MW-day, one MW of peak load costs
325 × 365 × 0.9401 ≈ $111,500 a year. Spread over a 60% load factor, that is about
**$21/MWh**.

**Why it matters now:** PJM's capacity price rose more than tenfold in four auctions, from
$28.92 for 2024/25 to the $325 cap. The July 2026 auction still came up 6,831 MW short of
target. The market monitor attributes the shortfall to forecast data center load.

**EPTR comparison.** Turkey's capacity mechanism pays by formula. PJM, MISO, NYISO and
ISO-NE clear auctions on demand curves.

## 4. Wires: transmission and interconnection

- **Rates.** Transmission is regulated by FERC on a cost-of-service basis (formula rates).
  Customers pay for it through network service, not through energy prices.
- **Planning.** FERC Order 1920 governs long-range regional planning.
- **Generator interconnection.** Order 2023 reformed the queue into cluster studies, with
  rising deposits at each stage.
- **Large loads** (mostly data centers) have no federal rule. FERC opened six RTO-specific
  dockets in June 2026.
- **The queue counts options, not projects.** About 2,061 GW sat in queues at the end of
  2025. Only 13% of capacity requested in 2000–2020 was ever built, and the median plant
  built in 2025 took 61 months from request to operation.
- **Siting.** States site lines. FERC's backstop siting power is narrow and unused.

## 5. Retail: who the customer pays

- **The bill.** A US bill is a regulated *delivery* charge plus a *supply* charge. The
  average residential customer used 874 kWh a month at 17.23¢/kWh in 2025, for $150.68.
- **State choice.** Each state decides how supply is priced:
  - most states use the regulated utility's rates, set in rate cases
  - about a dozen states, plus D.C., allow retail choice with default-service auctions
  - Texas (ERCOT) is fully competitive
  - community aggregators buy for whole towns
- **Utility economics.** A regulated utility earns an authorized return on its *rate base*:
  revenue = return on rate base + taxes + expenses. Authorized ROE averaged about 9.8% in
  H1 2026. Profit follows capital invested, not kWh sold, which is why capex drives both
  bills and utility earnings.
- **Where bills are rising fastest.** EIA forecasts Middle Atlantic residential prices up
  9.7% in 2026, against 0.5–5.6% in most other regions. The difference is largely PJM
  capacity.

## 6. Fuel, supply and demand

**Gas sets the margin in most hours.** A combined cycle burns about 7.5 MMBtu per MWh, so
each $1/MMBtu on gas moves its cost about $7.5/MWh. The *spark spread* is power price minus
heat rate × gas price.

US gas markets:
- **Prices.** Henry Hub (Louisiana) and NYMEX futures set the national level. *Basis*, the
  local price minus Henry Hub, prices pipeline scarcity.
- **Recent extremes.** Winter Storm Fern pushed Henry Hub to $30.72/MMBtu on Jan 23, 2026,
  the highest in EIA's daily series. Waha in West Texas averaged negative in March.
- **Physical trading.** Gas trades by the 24-hour gas day on pipelines that nobody
  dispatches centrally.

**The fleet is changing.** January–August 2026 additions were 35.4 GW: 14.7 GW solar,
10.8 GW batteries, 7.0 GW wind and 2.9 GW gas. New gas is slow and expensive: turbine makers are selling 2032 delivery slots. Batteries
reached 56 GW at the end of September 2026, two-thirds of it in ERCOT and CAISO.

**Demand is growing again.**
- Load grew 0.1% a year in 2005–19 and about 1.7% a year since 2020.
- Data centers used 4.4% of US electricity in 2023. LBNL projects 11.8% by 2030.
- Request numbers are not demand. ERCOT tracked about 474 GW of large-load requests against
  a 91 GW record peak.

**Policy.** Federal support runs through tax credits, which projects usually sell to
corporate taxpayers:
- The 2025 budget law (OBBBA) set hard construction-start and in-service deadlines for wind
  and solar.
- It added foreign-content tests for most credits.
- Storage, nuclear and geothermal keep full credits for longer.

DOE has also used emergency orders (FPA §202(c)) to keep retiring coal plants running. The
D.C. Circuit vacated the first such order in September 2026, and DOE has kept issuing others.

## 7. Where the data is, and how to start

There is no US EPTR. Data sits in four layers:

1. **The seven ISO/RTO portals.** Prices, load, fuel mix, constraints and masked offers;
   minutes to four months late.
2. **Federal agencies.** EIA-930 hourly operations; EIA-860/923 plant data; FERC EQR, the
   prices of bilateral trades; EPA CAMPD, hourly unit emissions; CFTC positions. Slower but
   named.
3. **Open code.** `gridstatus` wraps all seven ISOs and EIA. PUDL republishes federal
   filings as clean Parquet files.
4. **Paid vendors.** Sensors, archives of past data versions, forecasts and settlement
   software.

**The key difference from Turkey.** Turkey publishes a plant's plan before delivery (KGÜP).
The US publishes it *after* delivery, in stages:

| When | What appears |
|---|---|
| D+2 | Aggregates |
| D+3 | Named outages |
| D+60 | Named offers and output (ERCOT) |
| About 90 days | Masked offers |
| Quarter end + 1 month | Priced bilateral trades (EQR) |

So US data is weak for "what will this plant do tomorrow" and very rich for "why did the
price form this way."

**Start here:** `docs/usgrid.md` and `uv run usgrid tour`. The tour walks this document's
ideas in order with one dataset each: LMP components, two settlements, prices that get
revised, congestion, reserves, capacity, federal data and fuel.

## Glossary for EPTR users

| US term | Meaning | Nearest Turkish concept |
|---|---|---|
| ISO / RTO | Independent operator running the grid and market | TEİAŞ + EPİAŞ roles combined |
| LMP (LBMP in NYISO) | Price at a node | PTF (day-ahead) or SMF (real time), but per location |
| Hub | Fixed-weight average of node prices; the trading benchmark | None (single price) |
| Day-ahead / real-time | The two settlement markets | GÖP / DGP |
| Virtual bid (INC/DEC) | Financial day-ahead position settled against real time | None |
| FTR / CRR / TCC | Right to congestion revenue between two nodes | None |
| Uplift / make-whole | Payment to committed units that prices did not cover | Fark Tutarı |
| Capacity auction (RPM, PRA, ICAP, FCM) | Payment for available MW | Kapasite Mekanizması |
| UCAP / ELCC | Accredited capacity: nameplate × reliability value | None |
| Resettlement (S7, S55...) | Scheduled recalculation of past days | GDDK |
| Load-serving entity | Party that buys power for end users | Tedarikçi |
| Rate case / rate base | Utility revenue set by a state regulator on invested capital | Tariff setting by EPDK |
