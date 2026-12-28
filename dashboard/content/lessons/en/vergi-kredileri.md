---
id: vergi-kredileri
track: tarife
title: "Tax credits: 45Y, 48E, 45X and the foreign-entity test"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: en
sources:
  - title: "Public Law 119-21 (2025-07-04)"
    url: "https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm"
    section: "70509, 70512 to 70514, with their effective dates"
  - title: "91 FR 56942, 2026 Section 45Y amounts (2026-09-04)"
    url: "https://www.govinfo.gov/content/pkg/FR-2026-09-04/pdf/2026-18105.pdf"
    section: "Inflation factor, base and alternative amounts"
  - title: "26 USC 45Y"
    url: "https://www.law.cornell.edu/uscode/text/26/45Y"
    section: "45Y(a) to (d), (g)(7), (g)(11), (g)(13)"
  - title: "26 USC 48E"
    url: "https://www.law.cornell.edu/uscode/text/26/48E"
    section: "48E(a), (b)(3)(C), (d)(6), (e), (h)(1)"
  - title: "26 USC 48"
    url: "https://www.law.cornell.edu/uscode/text/26/48"
    section: "48(a)(12)(C), size of the domestic content increase"
  - title: "26 USC 50"
    url: "https://www.law.cornell.edu/uscode/text/26/50"
    section: "50(a)(4) recapture, 50(c)(1) and (3) basis reduction"
  - title: "26 USC 168"
    url: "https://www.law.cornell.edu/uscode/text/26/168"
    section: "168(e)(3)(B)(viii), 168(k)(1)(A), 168(k)(10)"
  - title: "IRS Publication 946"
    url: "https://www.irs.gov/pub/irs-pdf/p946.pdf"
    section: "Table A-1, 5-year property, half-year convention"
  - title: "IRS Notice 2026-11, bonus depreciation"
    url: "https://www.irs.gov/pub/irs-drop/n-26-11.pdf"
    section: "100% for property acquired after 2025-01-19"
  - title: "26 USC 45X"
    url: "https://www.law.cornell.edu/uscode/text/26/45X"
    section: "45X(b), (c)(1)(C), (d)(4)"
  - title: "26 USC 7701"
    url: "https://www.law.cornell.edu/uscode/text/26/7701"
    section: "7701(a)(51)(A), (C) to (E), (J); 7701(a)(52)(A) to (D), (F)"
  - title: "26 USC 6418"
    url: "https://www.law.cornell.edu/uscode/text/26/6418"
    section: "6418(b), (e)(2), (g)(2), (g)(5)"
  - title: "IRS Notice 2025-42 (2025-08)"
    url: "https://www.irs.gov/pub/irs-drop/n-25-42.pdf"
    section: "3.01 to 3.04, 4.04, 6, 7"
  - title: "IRS Notice 2026-15 (2026-02-12), interim"
    url: "https://www.irs.gov/pub/irs-drop/n-26-15.pdf"
    section: "2.03, 3, 3.01, 4, 4.04(4), 8.01, fn. 14"
  - title: "IRS Notice 2026-39, energy community lists (2026-06)"
    url: "https://www.irs.gov/pub/irs-drop/n-26-39.pdf"
    section: "Section 3, Appendices 1 to 3"
  - title: "Public Law 119-155, permitting, H.R. 2347 (enrolled text, signed 2026-12-03)"
    url: "https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm"
    section: "Full text; in the tax code it amends only Section 104"
  - title: "NLR ATB 2025, equations and variables"
    url: "https://atb.nlr.gov/electricity/2025/equations_&_variables"
    section: "ProFinFactor, PVD, TR; same equations as in the 2024 edition"
  - title: "Lazard LCOE+ 2026, LCOE version 19.0"
    url: "https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf"
    section: "Page 8 notes, page 25"
  - title: "PJM market monitor, 2025 State of the Market, Section 3"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf"
    section: "Marginal resources, PDF p. 80"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "Aggregated offer curves, PDF p. 31"
  - title: "Crux, 2026 mid-year market intelligence report (secondary, 2026-08-20)"
    url: "https://www.cruxclimate.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers"
    section: "H1 2026 average prices, insurance"
  - title: "Crux, tax credit investors in H2 2026 (secondary, 2026-08-21)"
    url: "https://www.cruxclimate.com/blog/tax-credit-investors-need-to-know-in-h2-2026"
    section: "PFE premiums, volumes, indemnities"
  - title: "Crux, 45X tax credit (secondary)"
    url: "https://www.cruxclimate.com/blog/45x-tax-credit"
    section: "Quarterly 45X prices"
quiz:
  - q: "A project with a 130M dollar investment takes the 30% ITC and also qualifies for the energy community bonus. How large is the credit?"
    choices: ["39.00M dollars", "42.90M dollars", "52.00M dollars", "65.00M dollars"]
    answer: 2
    why: "The ITC bonus adds percentage points: 30% + 10 points = 40%, and 130M × 0.40 = 52.00M dollars. 42.90M dollars is the mistake of carrying PTC logic over to the ITC. Under the PTC the bonus raises the amount by 10% (3.1¢ × 1.1 = 3.41¢); under the ITC it adds 10 points to the rate."
  - q: "The 30% ITC on the same 130M dollar project is sold at 92¢. What is the depreciable basis?"
    choices: ["130.00M dollars", "112.06M dollars", "110.50M dollars", "104.00M dollars"]
    answer: 2
    why: "The basis reduction depends on the full credit, not on the sale price. 130M × (1 − 0.30/2) = 110.50M dollars. 112.06M dollars is the wrong answer you get by treating the credit as 27.6%. A sale lowers only the cash; the basis stays the same."
  - q: "A storage project began construction in 2026. Total Direct Costs are 100M dollars, of which 55M dollars come from a PFE. What happens?"
    choices: ["It receives 45% of the credit", "It loses the whole credit", "It passes, because the ratio is above 40%", "The credit is cut by the PFE share"]
    answer: 1
    why: "MACR = (100 − 55) / 100 = 45%. For storage that began construction in 2026 the threshold is 55%. The ratio is below the threshold, so the whole credit is lost; there is no partial eligibility. The 40% threshold applies to a qualified facility, not to storage: the same 45% would pass at a generating facility."
  - q: "There are two solar projects. X began physical work in June 2026 and will be placed in service in 2030. Y began construction in August 2026 and will be placed in service in March 2028. Which one can claim 45Y or 48E?"
    choices: ["Both", "Only X", "Only Y", "Neither"]
    answer: 1
    why: "X began before the 2026-07-04 cutoff. The continuity safe harbor gives it four calendar years, so it has until the end of 2030. Y began after the cutoff, so it had to be placed in service by 2027-12-31. March 2028 is too late. X also has to pass the 40% MACR test."
  - q: "VOM and REC are zero, the PTC is 31 dollars per MWh, and the tax rate is 21%. What is the lowest offer at which the plant is indifferent to profit? (The result of the derived formula, not a rule.)"
    choices: ["0 dollars per MWh", "−24.49 dollars per MWh", "−31.00 dollars per MWh", "−39.24 dollars per MWh"]
    answer: 3
    why: "Revenue is taxed and the credit is not. So the pre-tax value of the PTC is PTC/(1−t): 31 / 0.79 = 39.24. The plant prefers to keep running down to minus 39.24 dollars. −24.49 is the mistake of treating the credit like taxable revenue (31 × 0.79)."
---

US clean energy support lives in the federal income tax code. A plant owner earns a credit per kWh, or takes a percentage of its investment as a one-time credit. A factory earns a credit per unit it makes. The money comes from tax not collected, not from customer bills. It reshapes a project's economics from the start: in a representative solar project built with the ATB formula, a 30% credit lowers LCOE from \$51.77 to \$37.28/MWh. The budget law of 2025-07-04 put a deadline on wind and solar and added the foreign-entity test. So a credit calculation today is two questions: how large is the credit, and does the project qualify for it?

## How it works

**What a tax credit is.** A tax deduction lowers taxable income. A tax credit lowers the tax owed itself, dollar for dollar: \$1 of credit is \$1 of tax. That is why a credit is only worth as much as its holder's tax liability. An owner without enough liability sells the credit or brings in an investor.

This lesson has four parts:

- **Section 45Y, the production tax credit (PTC).** It pays a credit per kWh for 10 years after the facility is placed in service.
- **Section 48E, the investment tax credit (ITC).** It pays a percentage of the investment as a credit, all at once. In exchange, the depreciable basis shrinks.
- **Section 45X.** It goes to the factory, not the power plant. It pays a credit per unit produced and sold.
- **The foreign-entity test.** A prohibited foreign entity (PFE) is checked two ways: the status of the credit holder and the supply chain. The supply-chain test uses the Material Assistance Cost Ratio (MACR).

A project passes through five gates in order: technology, beginning of construction, placed-in-service date, the foreign-entity tests, and turning the credit into cash.

**Wind and solar.** The budget law of 2025-07-04 (P.L. 119-21, called OBBBA in the market) kept the structure of the credits but set a deadline for these two technologies:

- A facility that begins construction **after 2026-07-04** gets no credit unless it is placed in service by 2027-12-31.
- A facility that began by 2026-07-04 can use the continuity safe harbor. A safe harbor is a route that is treated as meeting the rule. Continuity is deemed met if the facility is placed in service by the end of the fourth calendar year after the year construction began. A 2026 start has until the end of 2030; a 2025 start, until the end of 2029. Force-majeure-type rules do not extend this window.
- The beginning-of-construction test is physical work: Notice 2025-42 calls it "the sole method". The test looks at the nature of the work, not its amount. The 5% spending route survives only for solar no larger than 1.5 MW AC. The notice does not apply to facilities that began under the old guidance before 2025-09-02.

**Other technologies.** Storage, nuclear and geothermal are not caught by this deadline. 48E(e)(4)(C) expressly excludes storage, even on a wind or solar site. The applicable percentage by construction start year is 100% through the end of 2033, 75% in 2034, 50% in 2035 and 0% after that.

**The foreign-entity test has three parts.**

1. **Ownership.** A PFE is either a specified foreign entity (SFE) or a foreign-influenced entity (FIE). An entity is an FIE if an SFE can directly appoint a board member or senior officer, if a single SFE owns at least 25%, if SFEs together own at least 40%, or if at least 15% of its debt was issued to SFEs. Status is measured on the last day of the tax year. Companies traded on qualified exchanges get a narrower test: the 25% and 40% limits count only SFEs that must report their holding under SEC rules, and the 15% limit looks only at publicly traded debt.
2. **Effective control.** The credit is lost if, in the previous year, a payment was made to an SFE under an arrangement that gives it effective control. Until guidance is issued, that means the right to determine the quantity or timing of production, to choose buyers, to restrict access to data or the site, or to maintain, repair or operate the plant exclusively. Licensing agreements have a longer list of their own.
3. **Material assistance.** This measures how much of a project's or product's cost comes from a PFE. The formula is below.

**Turning the credit into cash.** There are three routes: direct sale, tax equity and preferred equity. Tax equity brings in an investor who can use the credit as a partner in the project. Under Section 6418 the credit is sold to a third party for cash. This is called transferability, and it survived the 2025 law. The sale price is not taxable to the seller. The buyer cannot deduct what it paid. A credit can be sold once, never a second time, and never to an SFE. If the seller's credit was overstated, the buyer pays: its tax goes up by the excess, plus 20% unless it shows reasonable cause (6418(g)(2)). That is why 94% of deals carry a no-fault indemnity (Crux, August 2026). In the first half of 2026 the average price was 91.3¢ for a 2026 ITC and 93.0¢ for a PTC (Crux, secondary source).

**Dates:**

| Date | Event | Status |
|---|---|---|
| 2025-07-04 | P.L. 119-21 enacted | Law |
| 2025-08 | Notice 2025-42: physical work test, 1.5 MW exception | In effect |
| 2025-12-31 | Last day to begin construction without MACR | Passed |
| 2026-02-12 | Notice 2026-15: interim safe harbors for MACR | Interim |
| 2026-07-04 | Beginning-of-construction cutoff for wind and solar | Passed |
| 2026-09-04 | 2026 Section 45Y amounts published | In effect |
| 2026-12-03 | P.L. 119-155, the permitting law, signed | Does not change these credits |
| 2026-12-31 | Statutory deadline for effective control guidance and new MACR tables | Not published as of 2026-12-28 |
| 2027-12-31 | Placed-in-service deadline for late-starting wind and solar | Upcoming |

::: dikkat
**"The credits ended on July 4" is wrong.** 2026-07-04 is a beginning-of-construction date, not a placed-in-service date. Wind and solar that began before it can earn credits through the end of 2030. Storage, nuclear and geothermal continue into the 2030s. 45X has not ended either: the solar, battery and inverter credits run to 2032.

**Storage is not off the hook either.** It escaped the deadline, but it carries the strictest project MACR threshold: 55% for a 2026 start, against 40% for generation.
:::

## Calculation

Tax credits are federal. The formulas are the same in PJM, ERCOT or CAISO; they do not differ between markets. The only term that depends on location is the energy community bonus, because it turns on whether the site is on the list.

### Section 45Y: the production credit

::: formul
$$Credit_y = kWh_y \times A_y \times (1 + 0.10\,EC + 0.10\,DC) \times \phi$$

$$f_y = \frac{GDPD_{y-1}}{GDPD_{1992}}, \qquad A^{base}_y = \text{round}_{0.05}(0.3\,f_y), \qquad A^{alt}_y = \text{round}_{0.1}(1.5\,f_y)$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $Credit_y$ | Credit for year $y$, over 10 years | dollars | 26 USC 45Y |
| $kWh_y$ | Electricity produced and sold. At an independently metered facility: sold, consumed or stored | kWh | 26 USC 45Y |
| $A_y$ | Applicable amount, the amount per kWh | ¢/kWh | 91 FR 56942 |
| $EC$ | Energy community bonus, 1 if it applies | 0 or 1 | 26 USC 45Y, Notice 2026-39 |
| $DC$ | Domestic content bonus, 1 if it applies | 0 or 1 | 26 USC 45Y |
| $\phi$ | Phase-out percentage: 1 for construction starts through 2033, then 0.75, 0.50, 0 | ratio | 26 USC 45Y(d) |
| $f_y$ | Inflation adjustment factor, 2.0570 for 2026 | ratio | 91 FR 56942 |
| $GDPD$ | GDP implicit price deflator | index | 91 FR 56942 |

The higher alternative amount applies in three cases: the facility is under 1 MW AC, it meets the prevailing wage and apprenticeship requirements, or it began construction before 2023-01-29, the law's 60-day date. Otherwise the base amount applies.

The two bonuses do not compound. The domestic content bonus is computed without counting the energy community bonus, so the two add: 1 + 0.10 + 0.10.

### Section 48E: the investment credit and depreciation

::: formul
$$ITC = B \times (r + b_{EC} + b_{DC} + b_{LI})$$

$$DepBasis = B \times \left(1 - \frac{r+b}{2}\right)$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $B$ | Qualified investment, the basis for the credit | dollars | 26 USC 48E |
| $r$ | Base rate: 6%, or 30% with the wage requirements | ratio | 26 USC 48E |
| $b_{EC}$, $b_{DC}$ | Energy community and domestic content increase: 2 or 10 points | points | 26 USC 48E |
| $b_{LI}$ | Low-income increase: 10 or 20 points, for facilities under 5 MW AC that receive an allocation. Taken as 0 in this lesson | points | 26 USC 48E(h) |
| $b$ | Sum of the bonuses | points | |
| $DepBasis$ | Depreciable basis. Reduced by half the credit | dollars | 26 USC 50(c)(3) |

With all three bonuses the rate can reach 70%: 30 + 10 + 10 + 20. The domestic content threshold rises with the construction date: 40% for starts before 2025-06-16, 45% for the rest of 2025, 50% in 2026 and 55% after that. Offshore wind has lower steps, 20% at first and 35% in 2026: 48E(a)(3)(B). The 2025 law also added a recapture rule, now 50(a)(4). It covers owners allowed a 48E credit in a tax year that begins after 2027-07-04. If such an owner makes an effective control payment to an SFE within 10 years after the facility is placed in service, 100% of the credit is recaptured.

The depreciation schedule is MACRS, the US accelerated tax depreciation system. 45Y and 48E assets are 5-year property: 168(e)(3)(B)(viii). Section 70509 removed only the older Section 48 route, for construction that begins after 2024-12-31. Lazard's 2026 model also uses 5-year MACRS. It spreads over six years, because the half-year convention stretches the last year (IRS Publication 946, Table A-1):

| Year | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Share | 20.00% | 32.00% | 19.20% | 11.52% | 11.52% | 5.76% |

Bonus depreciation is 100% for property acquired after 2025-01-19: 168(k)(1)(A) and Notice 2026-11. For the first tax year ending after that date, 168(k)(10) allows an election of 40%, or 60% for property with a long production period. Our example uses no bonus depreciation. None of this is tax advice.

The true value of the investment credit has to count the tax shield it gives up. ATB's ProFinFactor term includes it. The simplification below is derived from it:

::: formul
$$V_{ITC} = B \times \left(r - TR \times PVD \times \frac{r}{2}\right), \qquad PVD = \sum_y \frac{FD_y}{(1+k)^y}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $V_{ITC}$ | Credit value net of the basis loss | dollars | Derived |
| $TR$ | Tax rate | ratio | ATB |
| $PVD$ | Present value share of depreciation | ratio | ATB |
| $FD_y$ | MACRS share in year $y$ | ratio | ATB |
| $k$ | Nominal discount rate | ratio | ATB |

### PTC or ITC

A facility gets one or the other. Once a credit is allowed under one section, the facility is shut out of the other in later years too: 45Y(b)(1)(E) and 48E(b)(3)(C). So both sides have to be modeled together:

::: formul
$$PV_{PTC} = \sum_{y=1}^{10}\frac{MWh_y \times A_y}{(1+k)^y} \qquad\text{versus}\qquad V_{ITC}$$
:::

The PTC carries production risk and grows with inflation. The ITC arrives at once and cuts the basis. The PTC has no basis reduction, because Section 50(c) covers only investment credits. A high capacity factor favors the PTC; a high capital cost favors the ITC.

### Section 45X: the manufacturing credit

::: formul
$$Credit_{45X} = Q \times u \times \phi_y$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $Q$ | Units produced and sold | Wdc, Wac, kWh, kg, m² | 26 USC 45X |
| $u$ | Amount per unit, table below | dollars / unit | 26 USC 45X(b) |
| $\phi_y$ | Phase-out: 1 through 2029, 0.75 in 2030, 0.50 in 2031, 0.25 in 2032, 0 after | ratio | 26 USC 45X(b) |

| Product | Amount | Product | Amount |
|---|---:|---|---:|
| PV cell | 4¢/Wdc | Polysilicon | \$3/kg |
| PV module | 7¢/Wdc | Wafer | \$12/m² |
| Battery cell | \$35/kWh | Battery module | \$10/kWh, \$45/kWh without cells |
| Central inverter | 0.25¢/Wac | Utility inverter | 1.5¢/Wac |
| Commercial inverter | 2¢/Wac | Residential inverter | 6.5¢/Wac |
| Microinverter | 11¢/Wac | Torque tube | 87¢/kg |
| Structural fastener | \$2.28/kg | Backsheet | 40¢/m² |
| Critical minerals | 10% of cost | Metallurgical coal | 2.5% of cost |

P.L. 119-21 Section 70514 closes three lines differently. Wind components end after 2027. Critical minerals phase down from 2031: 75% in 2031, 50% in 2032, 25% in 2033 and 0% after that. Metallurgical coal was added and ends after 2029. A component built into another one at the same factory can still earn its own credit. For sales in tax years beginning after 2026, at least 65% of the finished component's direct material cost then has to come from US-made components: 45X(d)(4). In 45X the foreign-entity tests apply to tax years beginning after 2025-07-04.

### The foreign-entity test and credit sales

::: formul
$$MACR = \frac{TDC - PFE_{TDC}}{TDC} \ge \tau_y$$

$$Cash = Credit \times \pi, \qquad \rho = \frac{1-\pi}{\pi}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $TDC$ | Total Direct Costs: direct cost of manufactured products and components | dollars | Notice 2026-15, 3.01 |
| $PFE_{TDC}$ | The part of that cost from a PFE | dollars | Notice 2026-15, 3.01 |
| $\tau_y$ | Threshold for the year | ratio | 26 USC 7701(a)(52) |
| $\pi$ | Price paid per dollar of credit | dollars / credit dollar | Crux, secondary |
| $\rho$ | Buyer's gain on the cash it pays | ratio | Derived |

MACR is computed **separately for each facility or each energy storage technology**. The threshold looks at the construction start year for projects and at the sale year for components. For a 45X component the ratio has the same form, but it uses direct material costs in place of total direct costs:

| Minimum MACR | 2026 | 2027 | 2028 | 2029 | After | Measured by |
|---|---:|---:|---:|---:|---:|---|
| Qualified facility | 40% | 45% | 50% | 55% | 60% | Construction start |
| Energy storage | 55% | 60% | 65% | 70% | 75% | Construction start |
| Solar components | 50% | 60% | 70% | 80% | 85% | Sale year |
| Wind components | 85% | 90% | none | none | none | Sale year |
| Inverters | 50% | 55% | 60% | 65% | 70% | Sale year |
| Battery components | 60% | 65% | 70% | 80% | 85% | Sale year |

For critical minerals the threshold is 0% through 2029, 25% in 2030, and rises to 50% after 2032.

For 45Y and 48E, MACR applies to facilities that begin construction after 2025-12-31. It looks at the start date, not the year the credit is generated. This test also uses a different start clock: not Notice 2025-42, but Notices 2013-29 and 2018-59 as in effect on 2025-01-01. So the two tests can give different answers for the same project.

There are three interim safe harbors for MACR. They came with Notice 2026-15 and are temporary:

- **Identification.** The 2023-2025 domestic content tables define the product list.
- **Cost Percentage.** Assigned percentages are used. The list is closed.
- **Certification.** A supplier statement replaces cost data. It is signed under penalties of perjury and kept for at least 6 years.

Projects that begin construction up to 60 days after the new tables are published can rely on these Section 4 safe harbors. For MACR errors the IRS has 6 years to assess the tax, and the understatement penalty starts at 1% of the tax due instead of 10%.

### The PTC and negative offers

Revenue is taxed; the credit is not. So 1 dollar of credit equals 1/(1−t) dollars of pre-tax revenue. The offer at which the plant is indifferent to profit is derived as follows. This is a derivation, not a tariff rule:

::: formul
$$(P - VOM + REC)(1-t) + PTC = 0 \quad\Rightarrow\quad P_{taban} = VOM - REC - \frac{PTC}{1-t}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $P_{taban}$ | Floor price: the lowest price at which the plant still prefers to run | \$/MWh | Derived |
| $VOM$ | Variable operating cost | \$/MWh | Assumption |
| $REC$ | Renewable energy credit revenue | \$/MWh | Assumption |
| $PTC$ | The credit, 31 in 2026 | \$/MWh | 91 FR 56942 |
| $t$ | Tax rate | ratio | Assumption |

::: dikkat
**MACR is a cliff, not a sliding scale.** A project below the threshold does not get a proportional credit; it loses all of it, because the law no longer treats it as a qualified facility: 45Y(b)(1)(E) and Notice 2026-15, Section 3. If the test fails, the credit is worth zero. Insurance does not cover this risk either, because policies generally exclude PFE risk (Crux). Being headquartered in the US is not enough: a US company that an SFE controls is itself a PFE, under 7701(a)(51)(C)(v).

**Selling the credit does not rescue the basis.** The basis reduction applies to the full credit. When a 30% ITC is sold at 92¢, the cash falls to 27.6%, but the basis is still cut by 15%. That is why setting the ITC rate to 0.276 in a model is wrong.

**The negative offer formula gives a bound, not an observed offer.** Observed offers do fit its sign. In PJM, 71.9% of marginal wind units had negative offers in 2025 (market monitor). In ERCOT, 35% of real-time capacity was offered at \$0 or less in 2025. The market monitor ties those offers mainly to wind and solar, many of which receive production tax credits. Neither report compares one plant's offer with its credit.
:::

## Example

::: ornek
**Illustrative example.** The real items are the 2026 amounts, the MACR thresholds, the 45X amounts, the IRS MACR example and the H1 2026 sale prices. The plants, the factories and the 92¢ price are illustrative. The numbers were run in Python.

**A. 45Y, 300 MW of wind at a 40% capacity factor**

1. Inflation factor: 128.986 / 62.707 = 2.05696, rounded to 2.0570.
2. Base amount: 0.3 × 2.0570 = 0.6171, rounded to the nearest 0.05 gives 0.60¢.
3. Alternative amount: 1.5 × 2.0570 = 3.0855, rounded to the nearest 0.1 gives 3.1¢.
4. Generation: 300,000 kW × 0.40 × 8,760 hours = 1,051,200 MWh.
5. Annual credit:

| Case | ¢/kWh | \$/MWh | Annual credit |
|---|---:|---:|---:|
| Base, wage requirements not met | 0.60 | 6.0 | \$6.31M |
| Alternative | 3.10 | 31.0 | \$32.59M |
| Alternative, one bonus | 3.41 | 34.1 | \$35.85M |
| Alternative, two bonuses | 3.72 | 37.2 | \$39.10M |

The wage requirements change the credit by a factor of 5.17. At a flat 3.1¢ the 10-year total is \$325.87M. The real amount is updated each year by a new notice.

**B. 48E, a \$130M project**

| Rate | Credit | Basis | Sold at 92¢ |
|---:|---:|---:|---:|
| 6% | \$7.80M | \$126.10M | \$7.18M |
| 30% | \$39.00M | \$110.50M | \$35.88M |
| 40% | \$52.00M | \$104.00M | \$47.84M |
| 50% | \$65.00M | \$97.50M | \$59.80M |

Steps for the 30% row:

1. Credit: \$130M × 0.30 = \$39.00M.
2. Basis: \$130M × (1 − 0.30/2) = \$110.50M.
3. Depreciation, at a 25.7% tax rate:

| Year | MACRS | Depreciation | Tax savings |
|---:|---:|---:|---:|
| 1 | 20.00% | \$22.100M | \$5.680M |
| 2 | 32.00% | \$35.360M | \$9.088M |
| 3 | 19.20% | \$21.216M | \$5.453M |
| 4 | 11.52% | \$12.730M | \$3.272M |
| 5 | 11.52% | \$12.730M | \$3.272M |
| 6 | 5.76% | \$6.365M | \$1.636M |

4. At a 7.7% discount rate, PVD = 0.8173.
5. Present value of the tax shield: \$27.31M on a \$130M basis, \$23.21M on a \$110.50M basis. The basis reduction costs \$4.10M.
6. Net value: \$39.00M − \$4.10M = \$34.90M. That is 0.2685 per dollar of investment, not 0.30.

**C. PTC or ITC: 100 MW of solar, \$150M, 25% capacity factor**

1. Generation is 219,000 MWh, or \$6.789M of PTC a year.
2. The 10-year annuity factor at 8% is 6.7101. The present value of a flat PTC is \$45.55M.
3. If the PTC grows 2% a year, the present value is \$49.26M. The 2% is an assumption.
4. ITC at 30%: \$45.00M. At 8%, PVD is 0.8113, the basis cost is \$4.69M, and the net is \$40.31M.
5. At sale prices: the ITC at 91.3¢ gives \$41.09M in cash, \$36.39M after the basis cost. The flat PTC at 93.0¢ gives \$42.37M.
6. The break-even capacity factor between the flat PTC and the net ITC is 22.12%. Without the basis cost it is 24.70%. The PTC comes out ahead for this project, but whether the margin is worth carrying production risk is a separate question.

**D. 45X**

| Year | $\phi_y$ | 1 GW module line | 1 GW cell line | 10 GWh battery, cells and modules |
|---|---:|---:|---:|---:|
| Through 2029 | 100% | \$70.0M | \$40.0M | \$450.0M |
| 2030 | 75% | \$52.5M | \$30.0M | \$337.5M |
| 2031 | 50% | \$35.0M | \$20.0M | \$225.0M |
| 2032 | 25% | \$17.5M | \$10.0M | \$112.5M |
| 2033 and after | 0% | \$0.0M | \$0.0M | \$0.0M |

Module line: 1,000,000,000 W × \$0.07 = \$70M. The battery row uses \$35 + \$10 = \$45/kWh: 10,000,000 kWh × \$45 = \$450M. Sold at the Q2 2026 average of 92.5¢, the module credit brings \$64.75M.

**E. MACR**

| TDC | PFE cost | MACR | Generation 2026 (40%) | Storage 2026 (55%) | Storage 2028 (65%) |
|---:|---:|---:|---|---|---|
| \$100M | \$55M | 45.00% | Passes | Fails | Fails |
| \$3,000 | \$1,080 | 64.00% | Passes | Passes | Fails |
| \$3,000 | \$1,900 | 36.67% | Fails | Fails | Fails |

The second row is the IRS example in Notice 2026-15, 4.04(4): a \$2,400 module plus \$600 of tracker and inverter. The calculation: (\$3,000 − \$1,080) / \$3,000 = 64%. The PFE share can be at most 60% at a generating facility and at most 45% for 2026 storage. On a \$3,000 project the limits are \$1,800 and \$1,350. If the third row described project C, a change in the supplier mix would wipe out a \$45M credit.

**F. Selling the credit**

1. A \$39.00M ITC at 92¢: \$35.88M in cash, tax-free.
2. The buyer gains \$3.12M: 8.70% on the cash it pays. That is its reward for taking on the tax risk.
3. The basis stays at \$110.50M. The sale does not restore it.
4. At the H1 2026 average of 91.3¢: \$35.61M in cash, 9.53% to the buyer.
5. The 1.5¢ premium for an ITC outside the PFE rules: \$585,000 on \$39.00M.
6. A \$32.59M annual PTC at 93.0¢: \$30.31M in cash.
7. Effect: in the ATB solar example, a 92¢ sale raises LCOE from \$37.28 to \$38.58/MWh, or \$1.30/MWh. The details are in the LCOE lesson.

**G. Negative offer floor, PTC 31 \$/MWh**

| Tax rate | PTC only | With VOM 4, REC 5 |
|---:|---:|---:|
| 21% | −39.24 | −40.24 |
| 25.7% | −41.72 | −42.72 |
| 40% | −51.67 | −52.67 |

The 21% row: 31 / 0.79 = 39.24. With VOM and REC: 4 − 5 − 39.24 = −40.24 \$/MWh.

**H. The cost with credits depends on the tax rate**

Lazard's 2026 report, onshore wind low case: 300 MW, 55% capacity factor, \$1,900/kW, 60% debt. Our own cash-flow model matched Lazard's unsubsidized \$36.7/MWh with \$36.69. The PTC grows 2% a year for 10 years. This model has no tax equity layer, so these are not Lazard's subsidized figures.

| Case, \$/MWh | Tax 40% | Tax 25.7% |
|---|---:|---:|
| Unsubsidized | 36.69 | 40.97 |
| PTC | −2.28 | 9.50 |
| ITC 30% | 18.45 | 25.19 |

The same credit moves the result by \$11.78/MWh depending on the assumed tax rate. An LCOE with credits should not be read without the tax rate written next to it.
:::

## Where to find it in the data

::: veri
**Credit amounts.** The IRS publishes them each year in the Federal Register. For 2026, 91 FR 56942 (2026-09-04): inflation adjustment factor 2.0570, base 0.6¢, alternative 3.1¢. One sentence of the notice says "calendar year 2025", but the numbers and the rest of the notice are for 2026.

**Energy community.** The lists in IRS Notice 2026-39. The county list in Appendix 1 applies from 2026-06-10 until the next annual update. The coal closure tracts add to the lists in earlier notices.

**Wind and solar rules.** Notice 2025-42. For MACR, Notice 2026-15, interim. Effective control guidance and the new MACR tables were not out on 2026-12-28: none of the IRS notices posted through 2026-72 has them, and neither does any Internal Revenue Bulletin through 2026-52 (2026-12-21).

**Sale prices.** Crux market reports, average ITC and PTC prices. A secondary source; there is no public record of trades. In H1 2026 the ITC averaged 91.3¢ and the PTC 93.0¢, and 45X reached 92.5¢ in Q2 2026. Credits exposed to PFE risk were about \$4bn, 20% of the market. Q2 2026 sale volume was a record \$14.9B.

**Credits by facility.** Not published. For 45X there is no factory-level data either, only company reports.

**Cost effect.** The annual NLR ATB and Lazard LCOE+ reports, for LCOE with and without credits.
:::
