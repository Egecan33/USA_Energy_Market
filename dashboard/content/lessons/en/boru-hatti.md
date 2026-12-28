---
id: boru-hatti
track: gaz
title: "Pipeline bills: reservation, fuel and capacity release"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "Tennessee Gas Pipeline FERC NGA Gas Tariff, Sixth Revised Vol. 1, Sheets 14-16 (RP26-1329-000, 2026-11-01'den geçerli)"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "FT-A oranları, Zone 1'den Zone 6'ya; Sheet 16 Not 4"
  - title: "Tennessee Gas Pipeline tarifesi, Sheet 32, Fuel and EPCR (RP26-589-000, 2026-04-01'den geçerli)"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "F&LR ve EPCR oranları"
  - title: "Tennessee Gas Pipeline tarifesi, General Terms and Conditions"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "Art. VI §1.6 (2014-06-01'den geçerli), §1.11(d), (i); Art. XXIV; Art. XXXVII §2, §3, §5 (2012-02-01 ve 2015-09-01'den geçerli)"
  - title: "Colorado Interstate Gas FERC tarifesi, Statement of Rates ve GT&C"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=CIG&fname=CIG_EntireTariff.pdf"
    section: "§1.1 TF-1 (2022-04-01'den geçerli); §2 Fuel and L&U (2026-10-01); GT&C §13.1, §13.2 (2018-11-01)"
  - title: "Southern Natural Gas FERC tarifesi, Statement of Rates ve GT&C"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=SNG&fname=SNG_EntireTariff.pdf"
    section: "§2.1 FT Contesting (2026-10-01'den geçerli); §2.1.1 FT Settlement ve §2.7 Negotiated Rates, Dalton Utilities (2026-11-01); GT&C §34.1 (2016-09-01), §35.2 (2025-07-01)"
  - title: "El Paso Natural Gas FERC tarifesi, Statement of Rates"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=EPNG&fname=EPNG_EntireTariff.pdf"
    section: "§3 Fuel, L&U ve EPC (2026-01-01'den geçerli)"
  - title: "18 CFR 284.7, firm taşıma ve reservation fee"
    url: "https://www.law.cornell.edu/cfr/text/18/284.7"
    section: "(e), (f)"
  - title: "18 CFR 284.8, firm kapasitenin devri"
    url: "https://www.law.cornell.edu/cfr/text/18/284.8"
    section: "(b)(2), (d), (e), (f), (h)"
  - title: "18 CFR 284.13, boru hattı bilgi yayını yükümlülükleri"
    url: "https://www.law.cornell.edu/cfr/text/18/284.13"
    section: "(c), (d)(1)"
  - title: "18 CFR 154.403, periyodik maliyet takip başvuruları"
    url: "https://www.law.cornell.edu/cfr/text/18/154.403"
    section: "§154.403"
  - title: "18 CFR 154.501, FERC faiz oranı formülü"
    url: "https://www.law.cornell.edu/cfr/text/18/154.501"
    section: "(d)(1)"
  - title: "FRED MPRIME, aylık prime rate (2026-12-28'de okundu)"
    url: "https://fred.stlouisfed.org/graph/fredgraph.csv?id=MPRIME&cosd=2025-01-01"
    section: "2026 Haziran-Kasım"
  - title: "EIA Henry Hub günlük spot serisi (2026-12-28'de okundu)"
    url: "https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm"
    section: "2026-01-23 satırı"
  - title: "FERC NOPR, Revisions to the Blanket Certificate Program, RM25-12-001 (2026-05-27)"
    url: "https://www.federalregister.gov/documents/2026/05/27/2026-10498/revisions-to-the-blanket-certificate-program"
    section: "Maliyet limitleri önerisi"
  - title: "FERC, blanket certificate önerisi için çevresel değerlendirme duyurusu, 2026-26209 (2026-12-23)"
    url: "https://www.federalregister.gov/d/2026-26209"
    section: "RM25-12-001, kural henüz öneri"
quiz:
  - q: "On one path the fuel rate is 5% of receipts. A shipper wants 100,000 Dth delivered. Gas costs 4.00 dollars per Dth at the receipt point. How many Dth does the pipeline retain, and what does fuel cost per delivered Dth?"
    choices: ["5,000 Dth, 0.2000 dollars per Dth", "5,263.2 Dth, 0.2105 dollars per Dth", "5,500 Dth, 0.2200 dollars per Dth", "4,750 Dth, 0.1900 dollars per Dth"]
    answer: 1
    why: "The rate applies to receipts, not deliveries. R = 100,000 / 0.95 = 105,263.2 Dth, so F = 5,263.2 Dth. Fuel per unit is 4.00 × 0.05 / 0.95 = 0.2105 dollars per Dth. The first choice applies the rate to deliveries. The gap looks small, but it grows as the price rises."
  - q: "A firm shipper's receipt price is 3.00 dollars per Dth, f = 3%, c = 0.20, e = 0.04 and a = 0.0015 dollars per Dth. Reservation works out to 0.70 dollars per delivered Dth. The delivery point is 0.40 dollars per Dth above the receipt point. Should the shipper flow gas?"
    choices: ["No, the full cost is 1.0343 dollars per Dth and the spread does not cover it", "No, because the spread is below the 0.70 dollars per Dth reservation", "Yes, V = 0.3343 dollars per Dth, and flowing earns 0.0657 dollars per Dth", "Yes, but only if reservation is zero"]
    answer: 2
    why: "Reservation is paid whether gas flows or not, so it does not enter the decision. V = 3.00 × 0.03 / 0.97 + 0.20 + 0.04 + 0.0015 = 0.3343. The 0.40 spread exceeds that, and the remaining 0.0657 recovers part of the reservation. Not flowing makes the loss bigger. The full cost answers whether the contract is worth holding, not whether to flow today."
  - q: "In a fuel tracker, Q = 9,500,000 Dth and estimated volumes are 620,000,000 Dth. Last period the pipeline under-collected, so B = +300,000 Dth. What is the new rate?"
    choices: ["1.4622%", "1.5091%", "1.5560%", "1.5806%"]
    answer: 2
    why: "f = 9,800,000 / (9,800,000 + 620,000,000) = 1.5560%. 1.4622% flips the sign; that is the over-collection case. 1.5091% ignores the balance. 1.5806% forgets to add fuel to the denominator. Under-collected gas is carried into next year's rate; the pipeline does not absorb the loss."
  - q: "Two bids arrive for the same capacity, both for 30,000 Dth/day. D: 0.40 dollars per Dth-day for 300 days. E: 0.60 dollars per Dth-day for 200 days. The interest rate is 6.75% a year. Both have net revenue of 3,600,000 dollars. Which wins the present value test?"
    choices: ["D, because the term is longer", "E, because it pays the same money sooner: 3,533,917 dollars against 3,501,644 dollars", "A tie, because net revenue is the same", "Neither, because E is invalid for exceeding the 0.60 maximum rate"]
    answer: 1
    why: "Net revenue ignores timing; present value does not. E fits the same cash into 200 days, so less is lost to discounting. The maximum-rate objection also fails: for a release of one year or less, 18 CFR 284.8(b)(2) sets no rate cap. The result depends on the chosen method and the interest rate, not on intuition."
  - q: "A releasing shipper releases 50,000 Dth/day of capacity for 151 days at 0.30 dollars per Dth-day. The maximum reservation rate is 16.0812 dollars per Dth-month. What does it still owe the pipeline, net, for those 151 days?"
    choices: ["Nothing, the contract moved to the new shipper", "2,265,000 dollars", "1,726,662.25 dollars", "3,991,662.25 dollars"]
    answer: 2
    why: "The contract stays in force, and the proceeds are credited against the bill. The bill is 16.0812 × 50,000 × 151 × 12 / 365 = 3,991,662.25 dollars. The proceeds are 0.30 × 50,000 × 151 = 2,265,000 dollars. The net is 1,726,662.25 dollars. 56.7% of the bill comes back. 2,265,000 mistakes the proceeds for the debt, and 3,991,662.25 forgets the credit."
---

In the US a shipper (the party holding transportation rights on a pipeline) buys gas transportation in two parts. Every month it pays a fixed reservation charge, whether gas flows or not. On top of that, it pays a small usage charge on each dekatherm that flows, and it pays for fuel in gas, not cash. This structure settles three things. The fixed part is a sunk cost, so the decision to flow looks only at the variable part. Because fuel is taken in gas, the cost of transportation rises with the gas price. And unused firm capacity can be sold through capacity release, a sale that has no rate cap for terms up to one year. A power plant's delivered gas cost and the spread between two hubs both come out of this arithmetic. This lesson builds the bill to the cent, shows how the fuel percentage is set, and ranks release bids with the tariff's own tests.

## How it works

**Scope.** The federal regulator FERC's rules in 18 CFR Part 284 bind interstate pipelines. Intrastate pipelines answer to state regulators and are not covered here. Rates and procedures sit in each pipeline's own tariff. This lesson uses Tennessee Gas Pipeline (TGP) and its FT-A firm transportation rate table as the example. These are TGP's figures, not a national rule.

**Units and contract.** The bill is written in Dth (dekatherms). The industry treats 1 Dth as 1 MMBtu. The key quantity in a firm contract is the MDQ (Maximum Daily Quantity), the shipper's daily entitlement.

**Reservation.** Once a pipeline is built, its costs are largely fixed. The rule carries that into the bill. Where a reservation fee is charged, it must recover the "all fixed costs" of firm service unless FERC allows otherwise (18 CFR 284.7(e)). The bill is based on MDQ. It is the same when flow is zero, because the shipper is paying for the right itself.

**The maximum rate is a ceiling for the standard rate only.** A shipper and a pipeline can also sign a negotiated rate, and it can sit above the maximum. SNG (Southern Natural Gas) says so in its tariff (GT&C §34.1) and lists the deals. Dalton Utilities pays 20.38 USD/Dth-month until 2036-09-30. SNG's highest published FT maximum is 12.77, or 9.94 for the parties to its rate settlement, outside its 2016 expansion. TGP's commodity rate also has a floor: Zone 1 to Zone 6 runs from a minimum of 0.0300 to a maximum of 0.2073 USD/Dth.

**Usage.** Each delivered Dth carries three cash items: the commodity charge; the EPCR (electric power cost rate), which TGP uses to pass through compressor electricity separately; and the ACA (Annual Charge Adjustment), which carries the unit charge FERC sets each fiscal year. TGP's rate sheets say "Rates stated above exclude the ACA Surcharge". So the ACA is added separately, with no double count.

**Fuel is taken in kind.** Compressors burn part of the gas, and some is lost. The shipper pays for this in gas: it puts more gas in at the receipt point than it takes out at delivery. At TGP the rate is called F&LR (fuel and losses), and from Zone 1 to Zone 6 it is 3.95%. Of that, 0.05% is losses. The rate rises with distance: 0.27% within Zone 6 and 4.73% from Zone 6 to Zone 0. Displacement service (paper transportation against the direction of flow) pays only the losses, 0.05%.

**How the fuel percentage is set.** TGP updates the rate every year, and the new rate starts on April 1. The base period is the 12 months ending 3 months before the effective date. The pipeline takes fuel and losses for that period, adds the prior period's over- or under-collection, and divides by volume. Fuel is allocated to zones by Dth-miles and losses by Dth. This is a tracker (an automatic true-up mechanism). Over-collected gas lowers next year's rate. The basis is 18 CFR 154.403. The calendar differs by pipeline: CIG resets its transportation fuel percentage every April 1 and October 1 (GT&C §13.1), and SNG updates its FT percentages twice a year (GT&C §35.2).

**The flow decision.** Reservation is already paid. A firm shipper has one question: does the spread between delivery and receipt exceed the variable cost of transportation? The inference: when the pipeline is not full, the spread between two points can sit near this variable cost, because a shipper holding rights will flow as long as the spread exceeds it. Once the pipeline is full the spread rises, and the money in between becomes the value of capacity.

**Capacity release.** Unused firm rights can be sold. The releasing shipper posts the capacity, and replacement shippers bid. The replacement shipper pays the pipeline. The releasing shipper's contract does not end. 18 CFR 284.8(f) is explicit: the contract "will remain in full force and effect", and net proceeds are credited against the releasing shipper's reservation charge.

- **Rate cap.** A release of one year or less has no rate cap if it starts within one year of the notice to the pipeline (284.8(b)(2)). For longer releases the cap applies.
- **Allocation.** The pipeline awards capacity to the highest rate (284.8(e)). At TGP this is measured by the "highest rate", "net revenue" or "present value" method (GT&C Art. VI §1.6). The releasing shipper picks the method. A prearranged bidder can match a higher bid (§1.6(d)).
- **Bidding exemptions.** Releases to an asset manager, releases to marketers in retail access programs, releases at the maximum rate for more than one year, and releases of 31 days or less are not put up for bid (284.8(h)). Repeating the 31-day exemption with the same replacement shipper requires a 28-day gap. An asset manager must stand ready to deliver or buy up to 100% of the daily entitlement on any day of a minimum period. For a release of up to one year that period is five months (155 days), or the whole term if the term is shorter.

## Calculation

Units are USD and Dth. All rates and section numbers are TGP's. FERC rules are marked as such.

### Reservation bill and rate structure

::: formul
$$Bill_{res} = MDQ \cdot R$$

$$r_{day} = R \cdot \frac{12}{365}, \qquad r_{100\%} = r_{day} + c$$

$$R^{max} = R^{base} + s^{res}, \qquad c^{max} = c^{base} + s^{com}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $Bill_{res}$ | Monthly reservation bill | USD/month | 18 CFR 284.7(e) |
| $MDQ$ | Contract daily quantity | Dth/day | Contract |
| $R$ | Monthly reservation rate. Maximum 16.0812 | USD/Dth-month | TGP Sheets 14-16 |
| $r_{day}$ | Daily equivalent of the rate | USD/Dth-day | TGP Sheets 14-16 |
| $c$ | Commodity rate. Maximum 0.2073, minimum 0.0300 | USD/Dth | TGP Sheets 14-16 |
| $r_{100\%}$ | Unit rate when the contract is fully used every day (100% load factor rate). Authorized overrun, the rate for permitted flow above MDQ, is close to it at 0.7359 | USD/Dth | TGP Sheets 14-16 |
| $R^{base}$, $c^{base}$ | Base rates: 16.0460 and 0.2059 | USD/Dth-month, USD/Dth | TGP Sheets 14-16 |
| $s^{res}$, $s^{com}$ | Surcharges inside the rate: 0.0352 monthly and 0.0014. Sheet 16 Note 4 gives the PS/GHG surcharge as 0.00116 in the daily reservation rate and 0.0014 in the commodity rate | USD/Dth-month, USD/Dth | TGP Sheet 16 Note 4 |

### Usage charges, fuel and the flow test

::: formul
$$R_q = \frac{D}{1-f}, \qquad F = R_q - D = D\,\frac{f}{1-f}$$

$$V = P_r\,\frac{f}{1-f} + c + e + a$$

$$\text{flow if } P_d - P_r > V$$

$$P^{all\text{-}in}_d = P_r + V + \frac{Bill_{res}}{D}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $D$ | Quantity delivered | Dth | Flow |
| $f$ | Fuel and loss rate, as a share of receipts. 0.0395 from Zone 1 to Zone 6 | fraction | TGP Sheet 32 (RP26-589-000) |
| $R_q$ | Quantity put in at the receipt point | Dth | Derived |
| $F$ | Gas retained by the pipeline | Dth | Derived |
| $P_r$, $P_d$ | Receipt and delivery point prices | USD/Dth | Market |
| $e$ | EPCR. 0.0422 from Zone 1 to Zone 6 | USD/Dth | TGP Sheet 32 |
| $a$ | ACA unit charge. Set for each FERC fiscal year. FERC posts it on its website, and it was not read. This lesson uses an illustrative 0.0015 | USD/Dth | TGP GT&C Art. XXIV |
| $V$ | Variable transportation cost per delivered Dth | USD/Dth | Derived |
| $P^{all\text{-}in}_d$ | Delivered cost including reservation | USD/Dth | Derived |

The first term of $V$ is fuel. Its factor is $f/(1-f)$, not $f$, because the rate applies to receipts while you measure per delivered Dth.

### Fuel percentage

::: formul
$$f = \frac{Q + B}{(Q + B) + V_{est}}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $Q$ | Base-period fuel and loss quantity | Dth | TGP GT&C Art. XXXVII §5 |
| $B$ | Deferred account balance. Negative: over-collected. Positive: under-collected | Dth | TGP GT&C Art. XXXVII §5 |
| $V_{est}$ | Estimated Volumes | Dth | TGP GT&C Art. XXXVII §5 |

The denominator includes fuel. If you read $V_{est}$ as delivered volume, this formula is the same thing as $F/R_q$ above: the rate is a share of receipts.

### Capacity release

::: formul
$$PV = r \cdot TQ \cdot \frac{(1+i)^n - 1}{i\,(1+i)^n}, \qquad n = \min(T,\ 1825)$$

$$NR = r \cdot T \cdot TQ, \qquad r^{month} = r \cdot \frac{365}{12}$$

$$Bill_{net} = Bill_{res} - \text{proceeds}$$

$$r^{*} \approx E[P_d - P_r] - V$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $r$ | Daily reservation bid | USD/Dth-day | TGP GT&C Art. VI §1.6 |
| $TQ$ | Quantity released | Dth/day | TGP GT&C Art. VI §1.6 |
| $T$ | Term | days | TGP GT&C Art. VI §1.6 |
| $n$ | Discount period, at most 1,825 days | days | TGP GT&C Art. VI §1.6 |
| $i$ | Daily interest: the FERC interest rate in effect / 365 | 1/day | TGP GT&C Art. VI §1.6 |
| $PV$, $NR$ | Present value and net revenue tests | USD | TGP GT&C Art. VI §1.6 |
| $r^{month}$ | Monthly equivalent of the bid | USD/Dth-month | Derived |
| $Bill_{net}$ | Releasing shipper's bill after the release | USD | 18 CFR 284.8(f) |
| $r^{*}$ | Economic upper bound for a rational bid. This is not a tariff rule; it is our framing | USD/Dth-day | Derived |

TGP takes the FERC interest rate from 18 CFR 154.501(d). It is the average prime rate for the fourth, third and second months before the quarter starts, rounded to 0.01 point. For the fourth quarter of 2026 those months are June, July and August: 6.75%. For the first quarter of 2027 they are September, October and November: 6.87%, 7.00% and 7.00%, so 6.96%. Both were computed here from the Federal Reserve series.

### How markets differ

| Topic | One example | Another example |
|---|---|---|
| Rate structure | TGP prices a full zone-to-zone matrix | CIG publishes a single TF-1 maximum: 7.4268 USD/Dth-month and 0.0095 USD/Dth commodity (version effective 2022-04-01) |
| Price | TGP's Zone 1 to Zone 6 maximum: 16.0812 USD/Dth-month | SNG negotiated rate for Dalton Utilities: 20.38 USD/Dth-month, above SNG's highest FT maximum of 12.77 |
| Fuel | TGP: one percentage per zone pair, updated yearly. 3.95% from Zone 1 to Zone 6 | CIG: one system percentage, 0.45% fuel plus 0.33% losses (2026-10-01). EPNG (El Paso Natural Gas): 2.08% mainline fuel plus 0.22% losses, with extra percentages by basin (2026-01-01) |
| Electricity | TGP: a separate EPCR line in USD/Dth | EPNG: a separate charge, 0.0015 USD/Dth in the Permian Basin. CIG: converts the cost to gas at its cash-out index and adds it to the loss percentage (GT&C §13.2) |
| Regulator | Interstate: FERC Part 284 | Intrastate: state regulator, not covered here |
| Value | Release rules are national for interstate pipelines | The value of a release is local: if the spread does not exceed $V$, a release is worth nothing |

### What changed in 2025 and 2026

| Date | Event | Status |
|---|---|---|
| 2026-04-01 | TGP F&LR and EPCR rates changed (RP26-589-000) | In effect. Annual tracker filing |
| 2026-05-27 | FERC proposed raising blanket certificate cost limits (RM25-12-001) | Still a proposal on 2026-12-23, when FERC announced its environmental assessment. Affects construction, not rates |
| 2026-11-01 | TGP FT-A rates changed (RP26-1329-000) | In effect. The base rates in this lesson did not change; the PS/GHG surcharge fell to 0.0352 monthly and 0.0014 in the commodity rate |

::: dikkat
Computing fuel as $P_r \cdot f$ is wrong. At low prices the error is small: 0.1059 instead of 0.1102 at 2.68 USD/Dth. The real trap is treating this figure as fixed. Fuel grows with the gas price. At 30.72 USD/Dth, Henry Hub's spot value on 2026-01-23 in the EIA series, the same path costs 1.2633 USD/Dth. That is more than the whole 100% load factor rate of 0.7360. A model that holds transportation cost fixed understates delivered cost in a price spike. Henry Hub is used here only as a price level; it is not the price at a TGP receipt point.
:::

## Example

::: ornek
**This is an illustration, not a real shipper.** The rates are TGP's current Zone 1-Zone 6 FT-A and fuel rates. Volumes, gas prices and bids are illustrative. ACA at 0.0015 USD/Dth is illustrative. The numbers were run in Python.

The shipper's MDQ is 50,000 Dth/day. The month has 30 days. The load factor is 80%. The receipt price is 2.68 USD/Dth.

**Step 1, check the rate structure.** Base: 16.0460 × 12 / 365 = 0.5275. The tariff's daily base is also 0.5275. Maximum: $r_{day}$ = 16.0812 × 12 / 365 = 0.5287. $r_{100\%}$ = 0.5287 + 0.2073 = 0.7360. The tariff's authorized overrun is 0.7359. The 0.0001 difference is at rounding level. Surcharges: 16.0812 − 16.0460 = 0.0352 and 0.2073 − 0.2059 = 0.0014.

**Step 2, reservation.** 50,000 × 16.0812 = 804,060 USD. It is the same at zero flow.

**Step 3, quantities.** $D$ = 50,000 × 0.8 × 30 = 1,200,000 Dth. $R_q$ = 1,200,000 / 0.9605 = 1,249,349.3 Dth. $F$ = 49,349.3 Dth. At 2.68 USD/Dth this fuel is worth 132,256.12 USD.

**Step 4, cash usage charges.** Commodity: 1,200,000 × 0.2073 = 248,760 USD. EPCR: 1,200,000 × 0.0422 = 50,640 USD. ACA: 1,200,000 × 0.0015 = 1,800 USD. Total 301,200 USD. With reservation, the cash transportation bill is 1,105,260 USD. Reservation is 72.7% of it, excluding in-kind fuel.

**Step 5, variable cost and the flow test.**

$V$ = 2.68 × 0.041124 + 0.2073 + 0.0422 + 0.0015 = 0.1102 + 0.2073 + 0.0422 + 0.0015 = 0.3612 USD/Dth. The flow threshold is $P_d$ = 2.68 + 0.3612 = 3.0412 USD/Dth.

| $P_d$ (USD/Dth) | Spread | Spread − $V$ | Decision |
|---|---:|---:|---|
| 2.95 | 0.27 | −0.0912 | Do not flow |
| 3.05 | 0.37 | +0.0088 | Flow |
| 3.40 | 0.72 | +0.3588 | Flow |

At 3.05 the full cost is not covered. But flowing is still right. The month's result is −793,516.12 USD with flow and −804,060 USD without. Flowing earns 10,543.88 USD.

**Step 6, cost including reservation.** 804,060 / 1,200,000 = 0.6701 USD/Dth. $P^{all\text{-}in}_d$ = 2.68 + 0.3612 + 0.6701 = 3.7113 USD/Dth. Check: reservation, cash usage charges and 1,249,349.3 Dth of gas total 4,453,516.12 USD. Divided by 1,200,000, that again gives 3.7113.

**Step 7, load factor.** The same fixed bill is spread over fewer Dth.

| Load factor | Reservation (USD/Dth) | Full cost (USD/Dth) |
|---:|---:|---:|
| 100% | 0.5360 | 3.5773 |
| 80% | 0.6701 | 3.7113 |
| 50% | 1.0721 | 4.1133 |
| 20% | 2.6802 | 5.7214 |
| 5% | 10.7208 | 13.7620 |

The 0.5360 in the 100% row is higher than Step 1's 0.5287. The reason is the length of the month. The monthly rate is divided by 30 days, while the average month is 30.4167 days.

**Step 8, when the gas price changes.**

| Receipt price (USD/Dth) | Fuel (USD/Dth) | $V$ (USD/Dth) |
|---:|---:|---:|
| 2.68 | 0.1102 | 0.3612 |
| 10.00 | 0.4112 | 0.6622 |
| 30.72 | 1.2633 | 1.5143 |

Even with the rate unchanged, $V$ more than quadruples. The path matters too. At 2.68 USD/Dth, fuel per unit is 0.0013 USD/Dth for displacement, 0.0073 within Zone 6 and 0.1331 from Zone 6 to Zone 0.

**Step 9, fuel percentage (separate illustrative data).** $Q$ = 9,500,000 Dth, $B$ = −300,000 Dth, $V_{est}$ = 620,000,000 Dth.

$f$ = 9,200,000 / 629,200,000 = 1.4622%. Without the balance it would be 1.5091%. With a balance of +300,000 Dth it would be 1.5560%. Check: 620,000,000 / (1 − 0.014622) = 629,200,000 Dth, so the difference is 9,200,000 Dth.

**Step 10, release bids.** Interest is 6.75%, so $i$ = 0.0675 / 365 = 0.00018493. The terms are under 1,825 days, so $n = T$. The discount factor is 148.8976 for 151 days and 74.4754 for 75 days.

| Bid | $r$ (USD/Dth-day) | $TQ$ (Dth/day) | $T$ (days) | $r^{month}$ (USD/Dth-month) | $NR$ (USD) | $PV$ (USD) |
|---|---:|---:|---:|---:|---:|---:|
| A | 0.30 | 50,000 | 151 | 9.1250 | 2,265,000 | 2,233,464 |
| B | 0.55 | 50,000 | 75 | 16.7292 | 2,062,500 | 2,048,075 |
| C | 0.42 | 30,000 | 151 | 12.7750 | 1,902,600 | 1,876,110 |

The highest rate test picks B. The net revenue and present value tests pick A. So the method the releasing shipper chooses decides the winner. B's 0.55 exceeds the maximum daily rate of 0.5287. Because the term is under a year, that is allowed.

**Step 11, the credit.**

| Winner | Period bill (USD) | Proceeds (USD) | Net (USD) |
|---|---:|---:|---:|
| A (151 days) | 3,991,662.25 | 2,265,000.00 | 1,726,662.25 owed |
| B (75 days) | 1,982,613.70 | 2,062,500.00 | 79,886.30 surplus |

The period bill is 16.0812 × 50,000 × $T$ × 12 / 365. A recovers 56.7% of the bill. B exceeds the bill. TGP credits the releasing shipper with the whole demand charge it invoices to the replacement shipper, and the tariff sets no cap at the releasing shipper's own bill (GT&C Art. VI §1.11(i)). A negotiated contract can say otherwise: several SNG deals credit the shipper with only half of the revenue above its own rate (§2.7).

**Step 12, the bid ceiling.** If the expected spread is 1.20 USD/Dth, $r^{*}$ = 1.20 − 0.3612 = 0.8388 USD/Dth-day. Its monthly equivalent is 25.5131 USD/Dth-month. That is above the maximum rate of 16.0812. For releases of up to a year, this too is allowed.
:::

::: dikkat
The spread between hubs is not the value of capacity. Published prices are at points, so the spread comes before $V$. On this path a 1.20 USD/Dth spread is worth 0.8388. If the spread is below $V$, capacity is worth nothing that day, but the reservation is still paid.
:::

## Where to find it in the data

::: veri
**Tariff rates.** Each pipeline has its own tariff file. At TGP, Sheets 14-16 give the FT-A rates and Sheet 32 the F&LR and EPCR rates. The source is Kinder Morgan's posting site. The last pages of the TGP file list every sheet with its effective date and docket, so you can see what changed.

**Fuel percentage.** The annual tracker filing and the updated Sheet 32. The 2026 filing is RP26-589-000.

**Capacity and flow.** Each interstate pipeline has its own EBB (electronic bulletin board). There is no single national EBB. 18 CFR 284.13(d)(1) requires available capacity at receipt points, on the mainline, at delivery points and in storage, with the "total design capacity" and "the amount scheduled" for each point. TC Energy, for example, posts its pipelines on TC eConnects InfoPost.

**Contracts.** A quarterly index of customers, the list of firm customers (18 CFR 284.13(c)). Negotiated rates can be listed in the tariff, as in the SNG example.

**Releases.** Release postings and bids are published on the pipeline's site (18 CFR 284.8(d)). Releases exempt from bidding are posted by the first nomination (284.8(h)(1)(v)). Read the column names on the site itself.

**Not visible.** Actual bills are private. Receipt and delivery prices require hub prices, and those come before $V$. The ACA unit charge is on FERC's site and was not read.
:::
