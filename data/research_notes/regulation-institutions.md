# Regulation and Institutions in the US Energy Market

Current as of 2026-11-01. Figures are dated wherever they can go stale. Worked examples are constructed for these notes, labelled as such, and their arithmetic was checked by script.

**Source tags.** No tag means the page itself was read. **[snippet]** means seen only in a search excerpt or summary, page not fetched. **[lead only]** means an RTO Insider paywalled article of which only the headline and lead were readable. **[sibling]** means taken from another note in this folder (`grid-fundamentals.md`, `wholesale-design.md`, `transmission-interconnection.md`, `regional-markets.md`), source not re-read here. **[Wikipedia]** marks use where a primary page was blocked.

**Research limits.** ferc.gov, spglobal.com, justia.com, nrc.gov PDFs and several state sites returned 403 to the fetcher, so FERC orders are known through law-firm alerts and trade press that quote them, and no FERC order text was read. The web search budget ran out partway through. After that, work continued from pages already surfaced, links inside those pages, direct fetches of known URLs, and the sibling notes. The topics hit hardest are listed in each Gaps section.

**Case name warning.** The brief names "CCI v. PJM Interconnection." I could not find any case with that caption, so it should not be cited. See the Gaps under the first question.

---

## How does this actually work, step by step, including a worked numeric example where one helps?

### Takeaway
US energy regulation is a divided system, not a hierarchy: FERC controls interstate transmission and wholesale sales, states control generation, retail and distribution, and most big fights are about which side of that line something falls on. Inside each lane the arithmetic is simple: a regulator approves a rate base, multiplies it by an allowed return, adds expenses and divides by sales, so capex growth is the utility's main earnings engine.

### Cited Findings

#### The jurisdictional map (current law)

| Layer | Who decides | Statutory anchor |
|---|---|---|
| Interstate transmission and wholesale power sales | FERC | [16 U.S.C. § 824(b)(1)](https://www.law.cornell.edu/uscode/text/16/824) |
| Generation facilities, local distribution, intrastate transmission | Not FERC, unless specifically provided | [§ 824(b)(1)](https://www.law.cornell.edu/uscode/text/16/824) |
| Retail sales | States, since the FPA "shall not apply to any other sale" | [§ 824(b)(1)](https://www.law.cornell.edu/uscode/text/16/824) |
| Federal, state and municipal utilities, and co-ops that have RUS financing or sell under 4,000,000 MWh | Exempt from most of Part II | [§ 824(f)](https://www.law.cornell.edu/uscode/text/16/824) |
| Bulk-power reliability standards | NERC, subject to FERC, over "all users, owners and operators" including § 824(f) entities | [§ 824o(b)(1)](https://www.law.cornell.edu/uscode/text/16/824o) |
| Interstate gas transport and sale for resale | FERC. Production, gathering and local distribution excluded | [15 U.S.C. § 717(b)](https://www.law.cornell.edu/uscode/text/15/717) |
| Gas and LNG exports | DOE public-interest test; FTA countries deemed in the public interest; FERC has exclusive authority over LNG terminal siting | [§ 717b](https://www.law.cornell.edu/uscode/text/15/717b) |
| Reactor licensing and safety | NRC | [42 U.S.C. § 5841](https://www.law.cornell.edu/uscode/text/42/5841) |
| Derivatives | CFTC exclusive jurisdiction, with a carve-out for FERC-approved tariff transactions | [7 U.S.C. § 2(a)(1)](https://www.law.cornell.edu/uscode/text/7/2) |

- States keep transmission siting. Updated 2026-12-28: since Dec. 3, 2026 FERC's backstop no longer needs a DOE corridor, see the table on Public Law 119-155 under "Current status: Congress" — [enrolled text, § 2101](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm). Before that it reached only cases where states withheld approval for at least a year and DOE designated a national-interest corridor — [RAP guide, p.20 of the document](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf); [16 U.S.C. § 824p](https://www.law.cornell.edu/uscode/text/16/824p)
- ERCOT sits outside FERC's rate jurisdiction, and the PUCT regulates it [sibling] — [RFF explainer](https://www.rff.org/publications/explainers/us-electricity-markets-101/)
- The D.C. Circuit's September 2026 description of the split: states are "largely responsible" for resource adequacy, FERC has "peripheral—and limited—oversight" and "no power to directly regulate generation facilities," and "DOE has no role whatsoever in the resource-adequacy planning process" — [Michigan v. DOE, No. 25-1159, Sept. 11, 2026](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf)

#### How a federal rate moves: Sections 205 and 206

- **Section 205 (the seller files).** A utility files a rate change on 60 days' notice. FERC may suspend it for up to five months beyond its effective date, then let it take effect subject to hearing — [16 U.S.C. § 824d](https://www.law.cornell.edu/uscode/text/16/824d)
- **Section 206 (someone else attacks).** FERC, on its own motion or on complaint, must find the existing rate unjust, unreasonable or unduly discriminatory, and then set the replacement — [16 U.S.C. § 824e](https://www.law.cornell.edu/uscode/text/16/824e)
- **Refund limits.** On a complaint, the refund effective date falls between the filing date and five months later. On FERC's own motion, it falls between publication of notice and five months after. Refunds run for at most 15 months after that date — [§ 824e(b)](https://www.law.cornell.edu/uscode/text/16/824e). This is why the Federal Register publication date of a FERC order can carry real money.
- **Contract rates.** Under *Mobile-Sierra*, FERC "must presume" a freely negotiated wholesale contract rate is just and reasonable, and the presumption yields only if the contract "seriously harms the public interest" — [Morgan Stanley v. Snohomish (2008)](https://www.law.cornell.edu/supct/html/06-1457.ZO.html)
- **DOE's agenda-setting lever.** Under DOE Organization Act § 403, the Secretary may propose rules. FERC keeps "exclusive jurisdiction" over the proposal but must take final action within the Secretary's "reasonable time limits" — [42 U.S.C. § 7173](https://www.law.cornell.edu/uscode/text/42/7173)
- **Commission structure on paper.** Five members, five-year terms, no more than three from one party, a President-designated chairman, and removal "only for inefficiency, neglect of duty, or malfeasance in office." A commissioner may hold over only to the end of the session of Congress in which the term expires. Staff are not subject to direction from elsewhere in DOE. Quorum is three — [42 U.S.C. § 7171](https://www.law.cornell.edu/uscode/text/42/7171). The removal clause is now likely unenforceable; see the third question.

#### Natural gas

- A pipeline needs a certificate of public convenience and necessity under Section 7 — [15 U.S.C. § 717f(c)](https://www.law.cornell.edu/uscode/text/15/717f). Certificate holders got federal eminent domain in 1947 — [PennEast v. New Jersey (2021)](https://www.law.cornell.edu/supremecourt/text/19-1039) — and it reaches state-owned land — [same](https://www.law.cornell.edu/supremecourt/text/19-1039)
- Except as specifically provided, the NGA does not affect states' rights under the Coastal Zone Management Act, the Clean Air Act or the Clean Water Act — [15 U.S.C. § 717b(d)](https://www.law.cornell.edu/uscode/text/15/717b)
- The NGA "was drawn with meticulous regard for the continued exercise of state power," and preemption turns on the target of the state law, so retail-aimed antitrust claims survived — [ONEOK v. Learjet (2015)](https://www.law.cornell.edu/supremecourt/text/13-271)

#### Holding companies and mergers

- The Public Utility Holding Company Act of 1935 was enacted to protect utility stockholders and consumers from holding-company abuses. Owning 10% or more of a utility's voting securities triggered extensive SEC regulation, and EPAct 1992 exempted a class of competitive generators — [DOE electricity primer, glossary](https://www.energy.gov/sites/prod/files/2015/12/f28/united-states-electricity-industry-primer.pdf)
- PUHCA 1935 was repealed by EPAct 2005 § 1263 on Aug. 8, 2005 — [15 U.S.C. §§ 79-79z-6](https://www.law.cornell.edu/uscode/text/15/79). What replaced it is mainly books-and-records access for FERC and states — [42 U.S.C. § 16452](https://www.law.cornell.edu/uscode/text/42/16452)
- Merger control is FPA Section 203: transactions above $10 million need FERC approval, and the standard is the public interest with no improper cross-subsidization. An application is deemed granted if FERC does not act within 180 days, unless FERC finds good cause for more time — [16 U.S.C. § 824b](https://www.law.cornell.edu/uscode/text/16/824b). States run their own reviews — [RAP guide, p.32 of the document](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)

#### PURPA

- Utilities must buy from qualifying facilities at a rate that cannot exceed "the incremental cost to the electric utility of alternative electric energy" — [16 U.S.C. § 824a-3(b)](https://www.law.cornell.edu/uscode/text/16/824a-3)
- Since Aug. 8, 2005, the mandatory purchase obligation can be lifted where a QF has nondiscriminatory access to competitive wholesale markets — [§ 824a-3(m)](https://www.law.cornell.edu/uscode/text/16/824a-3)

#### Reliability: NERC and Section 215

- NERC is the certified Electric Reliability Organization. It writes standards, FERC approves them, and they bind users, owners and operators — [16 U.S.C. § 824o](https://www.law.cornell.edu/uscode/text/16/824o). The 2003 Northeast blackout drove this. EPAct 2005 authorized the ERO, and FERC named NERC in 2006, replacing voluntary guidelines — [DOE primer](https://www.energy.gov/sites/prod/files/2015/12/f28/united-states-electricity-industry-primer.pdf)
- **The limit that matters most.** Section 215 "does not authorize the ERO or the Commission to order the construction of additional generation or transmission capacity or to set and enforce compliance with standards for adequacy or safety of electric facilities or services," and states keep authority over adequacy so long as they do not conflict with a reliability standard — [§ 824o(i)](https://www.law.cornell.edu/uscode/text/16/824o)
- A NERC Level 3 alert is a different instrument. The May 4, 2026 computational-load alert states that it "does not create a mandatory obligation" [sibling] — [NERC alert](https://www.nerc.com/globalassets/programs/bpsa/alerts/level-3-computational-load-alert.pdf)

#### Federal-state preemption: the working doctrine

- ***FERC v. EPSA* (Jan. 25, 2016).** FERC may regulate wholesale market compensation for demand response. "Affecting" jurisdiction is limited to practices that "directly affect" wholesale rates, and FERC had not regulated retail sales — [EPSA](https://www.law.cornell.edu/supremecourt/text/14-840)
- ***Hughes v. Talen* (Apr. 19, 2016).** Maryland's program was preempted because it "disregards an interstate wholesale rate required by FERC." The Court called the holding "limited," left alone tax incentives, land grants, direct subsidies, state-owned generation and re-regulation, and said states may use measures "untethered to a generator's wholesale market participation" — [Hughes](https://www.law.cornell.edu/supremecourt/text/14-614)
- ***New York v. FERC* (2002).** Upheld Order 888's open access for unbundled retail transmission, and agreed that transmissions on the interconnected national grids are interstate commerce — [opinion](https://www.law.cornell.edu/supct/html/00-568.ZO.html)
- **FERC's own 2026 line.** Rejecting PJM's large-load package in October 2026, FERC said provisions that "place obligations directly on eligible new large loads, which are, for the most part, retail customers," dictate which retail customers are curtailed, or set compensation, appear to intrude on state jurisdiction — [Utility Dive, Oct. 2026](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/). This is the current working boundary. An RTO tariff can govern transmission service and wholesale products, but not decide how a retail customer is treated.
- ***Attleboro* (1927).** The origin of the gap: a state could not set a wholesale rate on an interstate sale because that placed a direct burden on interstate commerce — [opinion](https://www.law.cornell.edu/supremecourt/text/273/83)

#### Worked example A: Hughes in numbers (constructed)

A state guarantees a new plant a strike price of $120/MW-day, and the plant must clear the RTO auction to get paid. If the auction clears at $50, in-state LSEs pay the plant $70. If it clears at $150, the plant pays back $30. Either way, the plant's effective revenue is $120, not the FERC-approved clearing price. That is the *Hughes* defect. A flat subsidy paid whether or not the plant clears is not tethered in the same way. Mechanics follow the program described in [Hughes](https://www.law.cornell.edu/supremecourt/text/14-614); the dollar figures are invented.

#### State cost-of-service ratemaking, step by step

1. **Test year.** The utility picks a historical or forecast year and matches costs and revenues to it, with adjustments for known and measurable changes. A forecast year needs more scrutiny, because an overstated cost forecast or understated sales forecast produces a windfall — [RAP guide, pp.50-51](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)
2. **Rate base.** Plant in service at original cost, less accumulated depreciation, plus working capital, less accumulated deferred taxes, plus or minus other approved adjustments. Investment must be "used and useful" and prudently incurred. The utility has the burden of proof but often enjoys a presumption absent contrary evidence — [RAP guide, p.52](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)
3. **Capital structure and cost of capital.** A weighted average of equity, preferred and debt. US utilities generally run 40-60% debt, and more equity quickly means higher rates, because equity returns carry income tax and interest is deductible — [RAP guide, p.54](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)
4. **Return on equity.** The most contested number, because it cannot be measured precisely. Each major party usually fields an expert — [RAP guide, pp.55-56](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)
5. **Procedure.** Filing and notice, intervention, discovery, expert and public testimony, settlement talks, briefs, an order, appeal. RAP's illustration uses nine months of commission consideration — [RAP guide, contents and p.51](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf). Most states have a consumer advocate, and many sit in the attorney general's office — [RAP guide, p.27](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)
6. **Cost allocation and rate design.** The revenue requirement is divided among customer classes through a cost-of-service study, then turned into prices within each class — [RAP guide, contents](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)
7. **Between cases.** Riders and trackers recover fuel and specific programs without a full case. Regulatory lag hurts when costs rise, and helps the utility when costs fall or sales rise — [RAP guide, pp.88, 100-105](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)

**The legal floor.** *Bluefield* (1923): a return equal to that earned on investments of "corresponding risks and uncertainties," but "no constitutional right to profits such as are realized or anticipated in highly profitable enterprises or speculative ventures" — [opinion](https://www.law.cornell.edu/supremecourt/text/262/679). *Hope* (1944): returns "commensurate with returns on investments in other enterprises having corresponding risks," enough to maintain credit and attract capital. "It is not theory but the impact of the rate order which counts," and if the total effect is not unjust "judicial inquiry under the Act is at an end" — [opinion](https://www.law.cornell.edu/supremecourt/text/320/591). *Duquesne* (1989): no single ratemaking method is constitutionally required, and a state does not "take" property simply by disallowing investment that is not used and useful — [opinion](https://www.law.cornell.edu/supremecourt/text/488/299)

#### Worked example B: a revenue requirement (constructed; ROE set at the H1 2026 median)

Inputs: rate base $10,000M; 52% equity and 48% debt; ROE 9.75%; debt cost 5.00%; composite income tax 25%; O&M $900M excluding fuel; depreciation $420M; property and other taxes $160M; sales 30,000 GWh. The 9.75% is RRA's H1 2026 electric general-rate-case median [snippet] — [S&P RRA, Sept. 3, 2026](https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/09/average-gas-roe-edges-down-as-electric-holds-firm-in-h1-2026).

| Step | Calculation | Result |
|---|---|---|
| Weighted return | 0.52 × 9.75% + 0.48 × 5.00% = 5.07% + 2.40% | 7.47% |
| Return in dollars | 7.47% × $10,000M | $747M ($507M equity, $240M interest) |
| Income-tax allowance | $507M ÷ (1 − 0.25) − $507M | $169M |
| Revenue requirement | 747 + 169 + 900 + 420 + 160 | **$2,396M** |
| Average non-fuel rate | $2,396M ÷ 30,000 GWh | 7.99¢/kWh |

Pre-tax, ratepayers fund 9.16% of rate base every year. The average rate here excludes fuel and purchased power and comes before class allocation.

| What changes | Effect on revenue requirement | Why it matters |
|---|---|---|
| ROE ±50 bp | ±$34.7M (1.45%) | The headline fight is worth far less than the capex plan |
| Equity ratio +2 points | +$16.0M | Quieter than ROE, same direction |
| +$1,000M new plant (40-year life, 1.6% property tax) | +$132.6M in the first full year (5.5%), or +0.44¢/kWh | About 13.3 cents of annual revenue per capex dollar |
| Same $1,000M, net income effect | +$50.7M | 10% rate-base growth gives 10% earnings growth, if earned |
| Same $1,000M in service, no rate relief for a year | Earned ROE falls to 8.01% against 9.75% authorized | Depreciation $25M, property tax $16M and interest $24M leak through. This is why utilities file constantly |

#### Emergency powers and DOE

- **Section 202(c).** In wartime, or when the Secretary "determines that an emergency exists by reason of a sudden increase in the demand for electric energy, or a shortage of electric energy or of facilities ... or of fuel or water for generating facilities, or other causes," DOE may order temporary connections and generation — [16 U.S.C. § 824a(c)](https://www.law.cornell.edu/uscode/text/16/824a). Orders that conflict with environmental law expire within 90 days but can be renewed — [same](https://www.law.cornell.edu/uscode/text/16/824a)
- **The court's reading (Sept. 11, 2026).** "We hold that a section 202(c) 'emergency' means a grid-reliability risk that calls for an immediate response by DOE in particular." It can be triggered if the state "has not and will not timely take steps that must be taken immediately to avert unacceptable risk to reliability." The Secretary's discretion is real but "does not grant a boundless license" — [Michigan v. DOE](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf). Note what the court did not adopt: petitioners' test of "sudden, unexpected, imminent."
- **Other DOE levers.** Section 403 rulemaking proposals — [42 U.S.C. § 7173](https://www.law.cornell.edu/uscode/text/42/7173); NIETC designations under [§ 824p](https://www.law.cornell.edu/uscode/text/16/824p); LNG export authorization under [§ 717b](https://www.law.cornell.edu/uscode/text/15/717b); and loan authority above $300 billion at the Office of Energy Dominance Financing, the former Loan Programs Office — [Utility Dive, Oct. 2026](https://www.utilitydive.com/news/doe-loans-constellation-alliant-nuclear-gas/873011/)

#### NRC

- Five commissioners, five-year terms beginning July 1, no more than three from one party, a chairman who serves "during the pleasure of the President," and removal "for inefficiency, neglect of duty, or malfeasance in office" — [42 U.S.C. § 5841](https://www.law.cornell.edu/uscode/text/42/5841)
- EO 14300 orders a "wholesale revision" of NRC rules: proposed rules within 9 months, final rules and guidance within 18 months, a deadline of no more than 18 months for a new-reactor decision and 1 year for continued operation, enforced by fixed caps on hourly-fee recovery. It also directs reconsideration of LNT and ALARA, and cuts ACRS to its statutory minimum — [EO 14300, 90 FR, May 29, 2025](https://www.govinfo.gov/content/pkg/FR-2025-05-29/pdf/2025-09798.pdf)

#### EPA

- The Clean Air Act is the main lever: Section 202(a) for vehicles, Section 111 for power-plant carbon, and hazardous-air-pollutant standards for MATS — [EPA GHG page](https://www.epa.gov/stationary-sources-air-pollution/greenhouse-gas-standards-and-guidelines-fossil-fuel-fired-power); [EPA MATS page](https://www.epa.gov/stationary-sources-air-pollution/mercury-and-air-toxics-standards)
- *West Virginia v. EPA* (2022) applied the major questions doctrine to "generation shifting" under Section 111 — [opinion](https://www.law.cornell.edu/supremecourt/text/20-1530). That limits what a future EPA could rebuild.

#### CFTC and market conduct

- The CFTC has exclusive jurisdiction over futures and swaps, except as otherwise provided — [7 U.S.C. § 2(a)(1)(A)](https://www.law.cornell.edu/uscode/text/7/2). Nothing in the Act limits FERC or state authority over transactions under a FERC or state-approved tariff that meet stated conditions — [§ 2(a)(1)(I)](https://www.law.cornell.edu/uscode/text/7/2). The CFTC may exempt transactions under FERC or state-approved tariffs if that serves the public interest — [7 U.S.C. § 6(c)(6)](https://www.law.cornell.edu/uscode/text/7/6)
- FERC has its own anti-manipulation authority, using the language of Section 10(b) of the Exchange Act, for electricity — [16 U.S.C. § 824v](https://www.law.cornell.edu/uscode/text/16/824v) — and gas — [15 U.S.C. § 717c-1](https://www.law.cornell.edu/uscode/text/15/717c-1)
- FPA civil penalties run up to $1,000,000 for each day a violation continues, before inflation adjustment — [16 U.S.C. § 825o-1](https://www.law.cornell.edu/uscode/text/16/825o-1). A respondent can elect an ALJ hearing or an immediate assessment, and the second path gets de novo district court review — [16 U.S.C. § 823b(d)](https://www.law.cornell.edu/uscode/text/16/823b)
- Enforcement is mostly settlements. In MISO demand response: Voltus paid a $10.9M penalty plus $7.1M in profits, Big River Steel nearly $22M, NIPSCO and Linde $66.7M, and FERC ordered Ketchup Caddy and its owner to pay about $27M — [Utility Dive, Oct. 2026](https://www.utilitydive.com/news/ferc-miso-penalties-demand-side-resource-lmr/873006/)

#### Judicial review

- Petitions go to the courts of appeals, and agency action is set aside if "in excess of statutory jurisdiction, authority, or limitations" — [Michigan v. DOE, citing 16 U.S.C. § 825l(b)](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf)
- *Loper Bright* (June 28, 2024): courts exercise independent judgment on statutory authority, and may not defer "simply because a statute is ambiguous." But when the best reading is that a statute delegates discretion, the court's job is to fix the boundaries and check for reasoned decisionmaking. Prior holdings remain under statutory stare decisis — [opinion](https://www.law.cornell.edu/supremecourt/text/22-451)
- *Seven County* (May 29, 2025): courts owe agencies "substantial deference" on NEPA, need not treat upstream and downstream projects separate in time or place as part of the review, and even a deficient EIS need not void an approval — [opinion](https://www.law.cornell.edu/supremecourt/text/23-975)
- *SEC v. Jarkesy* (June 27, 2024): the Seventh Amendment entitles a defendant to a jury when the SEC seeks civil penalties for securities fraud — [opinion](https://www.law.cornell.edu/supremecourt/text/22-859)

#### History (context only, not current status)

| Date | Event | Source |
|---|---|---|
| Before 1935 | State and local agencies oversaw nearly all electricity; no federal authority | [Michigan v. DOE](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf) |
| 1927 | *Attleboro* creates the interstate wholesale gap | [opinion](https://www.law.cornell.edu/supremecourt/text/273/83) |
| 1935 | FPA Part II and PUHCA | [New York v. FERC](https://www.law.cornell.edu/supct/html/00-568.ZO.html); [DOE primer](https://www.energy.gov/sites/prod/files/2015/12/f28/united-states-electricity-industry-primer.pdf) |
| 1938, 1954 | NGA; *Phillips* extends federal price control to wellhead sales into interstate pipelines | [NaturalGas.org](https://naturalgas.org/regulation/history/) |
| 1978 | NGPA begins phasing out wellhead controls; PURPA enacted | [NaturalGas.org](https://naturalgas.org/regulation/history/); [§ 824a-3](https://www.law.cornell.edu/uscode/text/16/824a-3) |
| 1989, 1992 | Wellhead Decontrol Act; Order 636 makes pipeline unbundling mandatory where Order 436 had been voluntary | [NaturalGas.org](https://naturalgas.org/regulation/history/) |
| 1992 | EPAct opens wholesale generation by exempting competitive generators from PUHCA | [DOE primer](https://www.energy.gov/sites/prod/files/2015/12/f28/united-states-electricity-industry-primer.pdf) |
| 1996, 1999 | Order 888 requires open-access tariffs and functional separation; Order 2000 encourages RTOs without mandating them | [RAP guide, pp.22, 98](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf) |
| Late 1990s | Many states deregulate; some force divestiture; nearly half of generation is non-utility by the mid-2010s | [RAP guide, pp.10, 14](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf) |
| 2000 | California crisis: 59% of the summer wholesale increase attributed to market power [sibling] | [Borenstein, Bushnell and Wolak 2002](https://doi.org/10.1257/000282802762024557) |
| 2005 | EPAct: ERO, PUHCA repeal, backstop siting, penalties, LNG siting authority | [§ 824o](https://www.law.cornell.edu/uscode/text/16/824o); [§ 79 note](https://www.law.cornell.edu/uscode/text/15/79); [§ 824p](https://www.law.cornell.edu/uscode/text/16/824p); [§ 717b(e)](https://www.law.cornell.edu/uscode/text/15/717b) |

### Inferences

- Almost every 2025-26 energy-law fight is the 1935 line being redrawn around things Congress did not imagine: a data center is a retail customer that behaves like a transmission-level participant, and a retiring coal plant is a state decision with interstate price effects.
- The worked example shows why ROE draws the headlines and capex drives the bills. In the example, $1B of new plant costs ratepayers nearly four times what a 50 bp ROE change saves them.
- Regulated earnings growth is close to a pure function of rate-base growth, as long as lag is managed. Forward test years, riders and frequent filings are therefore not procedural trivia. They are how the equity story works.
- *Michigan v. DOE* is not a pure "sudden and unexpected" ruling. It keeps a route for DOE if a state has actually failed to act on an immediate risk, so the next orders will likely be written to that test.

### Gaps

- **"CCI v. PJM Interconnection" could not be found.** Searches returned no case with this caption. Nearest PJM capacity disputes: *Calpine Corp. v. PJM*, 163 FERC ¶ 61,236 (2018) and 168 FERC ¶ 61,051 (2019), which led FERC to postpone PJM's auction in July 2019 pending replacement rules on state-subsidized resources — [Kirkland alert, July 29, 2019](https://www.kirkland.com/publications/kirkland-alert/2019/07/ferc-developments-august-2019); *Advanced Energy Management Alliance v. FERC* (D.C. Cir. 2017) [snippet]; *Delaware Division of the Public Advocate v. FERC* (D.C. Cir. 2021) [snippet]; *Vistra Corp. v. FERC* (D.C. Cir. 2023) on PJM default offer caps — [Reed Smith](https://www.reedsmith.com/articles/court-upholds-fercs-elimination-default-offer-caps-pjm-capacity-market/). "CCI" may be a typo or a party abbreviation; I could not resolve it, and the search budget ended before a second attempt. *Calpine* is the likeliest intended case, as it is the leading PJM capacity case that follows *Hughes* on state subsidies, but that is my guess.
- FERC orders themselves (Orders 888, 2000, 1000, 1920, 2023, 872) were not read, because ferc.gov was blocked and govinfo guesses for two of them failed.
- The status of the MOPR line after *Hughes* could not be reconstructed from fetched sources. Its 2018-2021 history rests on memory and is omitted here.
- *Hunter v. FERC* (D.C. Cir. 2013) on the CFTC-FERC boundary and the CFTC's 2013 RTO exemption order could not be fetched, so the boundary above rests on statute only.
- The inflation-adjusted FPA penalty figure was not retrieved. FERC formula-rate mechanics and FERC ROE methodology after the MISO remand were not sourced.

---

## Who are the players, what are their incentives, and who pays whom?

### Takeaway
Ratepayers pay for nearly everything, either through state-approved base rates or through FERC-approved transmission and capacity charges passed down the bill. Investor-owned utilities earn on capital they deploy, so they want rate-base growth and short lag; governors and elected commissioners now answer to voters on bills; and data centers want speed badly enough to accept paying more.

### Cited Findings

#### Who's who (dated)

| Player | Current position | Main incentive | Source |
|---|---|---|---|
| FERC | 3-2 Republican: Chair Swett, See, LaCerte; Rosner, Chang | Show speed to power while keeping orders legally durable | See third question |
| State PUCs | 10 elected by voters (AL, AZ, GA, LA, MS, MT, NE, ND, OK, SD); most others appointed | Affordability, reliability, capital access, re-election where elected | [Wikipedia table](https://en.wikipedia.org/wiki/Public_utilities_commission) |
| IOUs | 199 firms and 86.8M customers in 2014 data | Rate-base growth; narrow gap between earned and authorized ROE | [RAP guide, p.12](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf) |
| Munis and co-ops | 824 munis, 855 co-ops in 2014 data; mostly outside PUC rate regulation | Low member rates; governed by local boards | [RAP guide, pp.12, 27](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf) |
| IPPs | Sell into RTO markets | High clearing prices, market finality, no retroactive reruns | [Utility Dive, Oct. 2026](https://www.utilitydive.com/news/pjm-ferc-mon-power-winter-storm-fern-complaint/872855/) |
| RTOs | Six FERC-jurisdictional, covering nearly two-thirds of load | Reliability first; defending tariffs | [Foley, June 2026](https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/) |
| Consumer advocates | Most states; many in the AG's office | Lower revenue requirement | [RAP guide, p.27](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf) |
| Hyperscalers | Signed a voluntary ratepayer protection pledge in March 2026 | Speed to power; two of their trade groups endorsed BAAJA | [Latitude Media, Oct. 2026](https://www.latitudemedia.com/news/are-data-centers-ready-to-pay-double-to-unclog-the-grid/) |
| DOE and the White House | Active owner of reliability and AI policy | Keep firm capacity online; fast interconnection | See third question |
| Infrastructure capital | Taking utilities private | Long-duration regulated returns on load growth | Merger list below |

#### Why a utility wants capex

- A commonly cited critique, the Averch-Johnson effect, says utilities overspend on capital because allowed return is a function of investment — [RAP guide, p.86](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf). Recent evidence: a 1 point ROE rise increases capital assets by 3-4% — [Dunkle Werner and Jarvis, J. Public Economics 2026](https://doi.org/10.1016/j.jpubeco.2026.105654)
- EEI projected more than $1.1 trillion of member capex for 2025-2029. A PowerLines analysis in 2026 put capex through 2030 at $1.4 trillion, up 21% — [Utility Dive, Oct. 2026](https://utilitydive.com/news/q3-electric-gas-rate-requests-powerlines-analysis/832609)
- October 2026 plan updates: AEP raised its five-year plan 30% to $100B ($37B transmission, $20B gas generation), with contracted large load up 22% to 84 GW — [Utility Dive](https://www.utilitydive.com/news/aep-transmission-data-center-earnings/873189/). Xcel announced a $70B five-year plan — [Utility Dive headline](https://www.utilitydive.com/news/xcel-energy-renewables-wind-earnings/873273/). FirstEnergy's data center pipeline rose to 26 GW [headline only] — [Utility Dive](https://www.utilitydive.com/news/firstenergy-data-center-pipeline-maidsville/873149/)
- CMS Energy's CFO says 1 GW of incremental large load could drive $2-5 billion of capital investment — [Utility Dive, Oct. 2026](https://www.utilitydive.com/news/cms-energy-ceo-predicts-data-center-progress-after-midterms/873057/)

#### Who pays whom

| Flow | Payer → payee | Regulator | Latest figure |
|---|---|---|---|
| Base rates | Retail customers → utility, then to bondholders, shareholders, suppliers and tax authorities | State PUC | $23.1B of electric and gas increases requested in Q1-Q3 2026 — [Utility Dive](https://utilitydive.com/news/q3-electric-gas-rate-requests-powerlines-analysis/832609) |
| Regional transmission | Load → transmission owners, through RTO tariffs | FERC | SPP stakeholders endorsed a $23.7B plan [lead only] — [RTO Insider, Oct. 19, 2026](https://www.rtoinsider.com/148559-spp-stakeholders-approve-23b-itp-2026/) |
| Capacity | LSEs → capacity sellers | FERC-approved auction, passed through by states | PJM $16.4B for 2028/29 [sibling] — [Utility Dive](https://www.utilitydive.com/news/pjm-capacity-auction-price-cap-reserve-shortfall/825282/) |
| Forced-run coal | Ratepayers across a zone → plant owner | DOE orders, FERC cost allocation | Sierra Club tally above $620M net across seven orders, late Oct. 2026 — [RTO Insider](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/) |
| Large-load security | Data center → transmission owner | FERC-approved TSAs, state tariffs | PECO-Amazon TSA approved Nov. 2025; five ComEd TSAs approved Mar. 2026 — [Orrick](https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies) |
| Federal credit | Federal loans → utilities and generators | DOE | $10.1B in one October week, of which $5B is conditional — [Utility Dive](https://www.utilitydive.com/news/doe-loans-constellation-alliant-nuclear-gas/873011/) |

- For scale on the wholesale share of a bill: ISO-NE market prices averaged 30% of the New England residential rate across 2016-2025, and IOU default-service supply 44% [sibling] — [ISO-NE EMM 2025, p.33](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)

#### Worked example C: the Campbell ledger (reported figures; derived values marked)

| Item | Amount | Source |
|---|---|---|
| Net cost to Consumers Energy through Sept. 30, 2026 | $303M | [CMS filing via Utility Dive](https://www.utilitydive.com/news/cms-energy-ceo-predicts-data-center-progress-after-midterms/873057/) |
| MISO market revenue already netted | $344M | [same](https://www.utilitydive.com/news/cms-energy-ceo-predicts-data-center-progress-after-midterms/873057/) |
| Implied gross operating cost (derived) | $647M | 303 + 344 |
| Days since May 23, 2025 (derived) | 495 | Calendar |
| Implied net cost per MW-day (derived) | About $390-430 | 1,560 or 1,420 MW, which are the two reported capacities |

CMS plans to ask FERC to recover the whole net cost, and requests for the first three 90-day periods are still pending — [Utility Dive](https://www.utilitydive.com/news/cms-energy-ceo-predicts-data-center-progress-after-midterms/873057/). A South Dakota commissioner says the costs are being sought from consumers "across the northern portion of MISO's footprint" — [RTO Insider, Oct. 25, 2026](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/). NIPSCO is separately seeking $38M for Schahfer — [RTO Insider](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/).

#### Deal flow as an incentive signal (dated)

- NextEra agreed on May 18, 2026 to buy Dominion in an all-stock deal valued at about $67B [Wikipedia, citing AP] — [NextEra page](https://en.wikipedia.org/wiki/NextEra_Energy). The combined company would have 10 million customers in four states, a large-load pipeline above 130 GW and a $138B rate base, and could be the world's largest regulated electric utility. It needs Virginia, South Carolina, North Carolina and federal approval, FERC is weighing it, and Gov. Spanberger calls herself "skeptical" — [Utility Dive](https://www.utilitydive.com/news/nexteras-4m-trump-ballroom-donation-muddies-debate-over-dominion-merger/833201/). Virginia's review was ramping up as of Nov. 1, 2026 [lead only] — [RTO Insider](https://www.rtoinsider.com/150267-dominion-holds-earnings-call-as-merger-review-ramps-up/)
- A consortium of BlackRock's GIP and EQT agreed in March 2026 to buy AES at $33.7B enterprise value including $22.7B of debt [Wikipedia, citing FT] — [AES page](https://en.wikipedia.org/wiki/AES_Corporation)
- Constellation closed its $16.4B Calpine purchase in January 2026 [Wikipedia] — [Calpine page](https://en.wikipedia.org/wiki/Calpine). Blackstone agreed in 2025 to buy TXNM at $11.5B enterprise value [Wikipedia] — [TXNM page](https://en.wikipedia.org/wiki/TXNM_Energy)
- Portland General called Oregon PUC conditions on its holding-company bid "unworkable" (Oct. 29, 2026) [lead only] — [RTO Insider](https://www.rtoinsider.com/150122-pge-earnings-call-red-line-opuc-conditions/)

### Inferences

- The implied Campbell net cost of about $390-430/MW-day is higher than PJM's capped auction price of about $325-333/MW-day. So holding this old coal plant open has cost more per MW-day than the capacity price that politicians call a crisis. The comparison is rough: the markets differ, and Campbell's number is a loss after market revenue, not a capacity payment.
- Federal loans change the who-pays question. A low-cost DOE loan to a regulated utility should lower the debt component of rates if the commission flows it through, so the benefit depends on a state rate case.
- Take-privates by infrastructure funds imply that buyers see regulated returns as attractive relative to their cost of capital. That is market evidence for the "ROE is too high" side, though deal premiums also reflect load growth expectations, and AES is a mixed business, not a pure regulated utility.
- The same data center is a benefit to a utility (rate base), a threat to a PUC (bills), a counterparty to an IPP, and a voter issue to a governor. Most large-load positions become easier to read once that is clear.

### Gaps

- Current counts of IOUs, munis and co-ops were not refreshed; the figures above are 2014 data from a 2016 guide.
- No current national split of a residential bill into generation, transmission and distribution was retrieved.
- Deal values rest on Wikipedia summaries of AP, FT and Reuters. Filing dates and procedural schedules for NextEra-Dominion are unconfirmed, as is whether AES and TXNM have closed.
- FirstEnergy, Xcel and CenterPoint figures are headline-level only.

---

## What changed between 2024 and November 2026? Report the latest figures, rulings, auction results, prices and policy status with exact dates.

### Takeaway
The legal ground moved three times: *Loper Bright* (2024) ended default deference, *Slaughter* (June 29, 2026) removed the basis for for-cause tenure at agencies like FERC and the NRC even though it decided only the FTC's case, and *Michigan v. DOE* (Sept. 11, 2026) cut back the administration's main emergency tool. At the same time FERC chose region-by-region orders over a national large-load rule and then told PJM that much of the data center problem belongs to states, EPA rescinded the endangerment finding and partly repealed power plant carbon standards, and retail prices rose about 7% year on year, turning PUC races into national news.

### Cited Findings

#### Current status: who holds the seats (Nov. 1, 2026)

| Body | Members | Notes | Source |
|---|---|---|---|
| FERC | Chair Laura Swett (R, term to June 30, 2030); David LaCerte (R, June 30, 2031); Lindsay See (R, June 30, 2028); Judy Chang (D, June 30, 2029); David Rosner (D, June 30, 2027) | Swett and LaCerte confirmed Oct. 7, 2025 [snippet]. LaCerte's second term confirmed, date not shown [snippet] | [FERC, Swett and LaCerte](https://ferc.gov/news-events/news/senate-confirms-swett-lacerte-ferc); [FERC, LaCerte](https://ferc.gov/news-events/news/ferc-commissioner-david-lacerte-confirmed-second-term); [Wikipedia table](https://en.wikipedia.org/wiki/Federal_Energy_Regulatory_Commission) |
| NRC | Chairman Ho Nieh; David Wright; Bradley Crowell; Matthew Marzano; Douglas Weaver | Nieh designated Jan. 8, 2026. Full five seats after two December 2025 confirmations | [NRC](https://www.nrc.gov/about-nrc/organization/commfuncdesc); [POWER](https://www.powermag.com/nrc-launches-major-reorganization-as-licensing-deadlines-and-reform-workload-intensify/); [NIA](https://www.nuclearinnovationalliance.org/sites/default/files/2026-09/The%20Urgency%20of%20NRC%20Reform%20%28Updated%20September%202026%29%20.pdf) |
| CFTC | Chairman Michael Selig, sworn in Dec. 22, 2025, is the only commissioner listed on five seats | About 550 staff in 2026 [Wikipedia] | [CFTC](https://www.cftc.gov/About/Commissioners/index.htm); [Wikipedia](https://en.wikipedia.org/wiki/Commodity_Futures_Trading_Commission) |
| DOE | Secretary Chris Wright | | [Michigan v. DOE](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf) |
| EPA | Administrator Lee Zeldin | | [EPA](https://www.epa.gov/stationary-sources-air-pollution/greenhouse-gas-standards-and-guidelines-fossil-fuel-fired-power) |
| PJM | CEO David Mills | Photo caption, Oct. 29, 2026 [lead only] | [RTO Insider](https://www.rtoinsider.com/150129-regulators-amplify-call-greater-state-involvement-pjm-policy/) |

Evidence all five were sitting in fall 2026: Swett and See wrote concurrences on the Sept. 29 PJM backstop order — [Utility Dive](https://www.utilitydive.com/news/pjm-delays-backstop-procurement-ferc-data-center/831751/); Rosner concurred on the October PJM large-load order — [Utility Dive](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/); Chang and Rosner wrote a joint concurrence in October — [Utility Dive](https://www.utilitydive.com/news/ferc-miso-penalties-demand-side-resource-lmr/873006/); LaCerte spoke at a conference [lead only] — [RTO Insider, Oct. 26](https://www.rtoinsider.com/149708-lacerte-lauds-southeast-decries-politics-energy-decisions/).

#### Current status: agency independence

- ***Trump v. Slaughter* (June 29, 2026), 6-3.** Roberts wrote, Gorsuch concurred, and Sotomayor dissented with Kagan and Jackson. The FTC's for-cause clause violates the separation of powers. "If anything more is left of *Humphrey's*, the Court overrules it." Questions about the Federal Reserve and non-Article III courts were reserved — [opinion](https://www.law.cornell.edu/supremecourt/text/25-332)
- ***Trump v. Cook* (June 29, 2026), 5-4.** Governor Lisa Cook stays in office while her case proceeds, with the Court citing the Federal Reserve's tradition of protection from political interference — [Vinson & Elkins](https://www.velaw.com/insights/supreme-court-curbs-agency-head-removal-protections-in-trump-v-slaughter-and-trump-v-cook-implications-for-the-federal-energy-regulatory-commission/)
- **Effect on FERC.** Vinson & Elkins: commissioners are "very likely subject to removal from office by the President, at will," and the status of FERC ALJs is "in serious doubt" — [V&E](https://www.velaw.com/insights/supreme-court-curbs-agency-head-removal-protections-in-trump-v-slaughter-and-trump-v-cook-implications-for-the-federal-energy-regulatory-commission/). Steptoe: FERC shares the hallmarks the Court identified, while noting the Court said it did not decide the fate of officials not before it. Former commissioners had argued for a ratemaking exception — [Steptoe](https://www.steptoe.com/en/news-publications/the-supreme-court-kicks-humphreys-to-the-curb-at-end-of-term-that-saw-continued-refinement-of-limits-to-agency-power.html)
- **Status.** I found no report of any FERC commissioner being removed. Former chairs Chatterjee and Glick called near-term impact unlikely, noting the June large-load orders were unanimous — [Utility Dive, mid-2026](https://www.utilitydive.com/news/former-ferc-officials-supreme-court-slaughter-ruling-expanding-presidential-power-fire-regulators/824842/)
- **EO 14215 (Feb. 18, 2025)** requires "so-called independent agencies" to send proposed and final significant regulatory actions to OIRA before Federal Register publication, and makes the President's and Attorney General's legal opinions controlling on executive-branch employees. The Fed's monetary policy is excepted — [EO 14215](https://www.govinfo.gov/content/pkg/FR-2025-02-24/pdf/2025-03063.pdf). OIRA now reviews NRC rules — [NIA, Sept. 2026](https://www.nuclearinnovationalliance.org/sites/default/files/2026-09/The%20Urgency%20of%20NRC%20Reform%20%28Updated%20September%202026%29%20.pdf)

#### Current status: DOE emergency orders

- ***People of the State of Michigan v. DOE*, No. 25-1159** (argued May 15, decided Sept. 11, 2026; Srinivasan, Pillard writing, Wilkins). The court vacated the initial Campbell order, Order 202-25-3, reviewing authority de novo under *Loper Bright*. "The federal government generally lacks statutory authority to address long-term reliability risks." The panel's reading "is powerfully confirmed" by nearly a century of limited use, and DOE's own rule describes "an unexpected inadequate supply" — [opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf)
- **The limit of the win.** The order had already expired, and the extension petitions stay in abeyance — [opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf). Campbell has continued running, and CMS expects DOE to appeal — [Utility Dive, Oct. 2026](https://www.utilitydive.com/news/cms-energy-ceo-predicts-data-center-progress-after-midterms/873057/). Michigan's AG said it would challenge a sixth order, with the plant held to Nov. 14, 2026 [snippet] — [Michigan AG, Aug. 17, 2026](https://www.michigan.gov/ag/news/press-releases/2026/08/17/ag-nessel-to-challenge-6th-unlawful-doe-order-forcing-operation-of-jh-campbell-plant)
- **Scale.** 43 orders and extensions between May 2025 and Apr. 2, 2026, holding about 4.4 GW at six plants — [POWER log](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log). For comparison, DOE used the authority in 20 events from 2000 through June 2025 — [POWER log](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log). By late October 2026, RTO Insider cites seven orders on rolling issuance — [RTO Insider, Oct. 25](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/)
- **Other orders.** Eddystone (760 MW), Centralia Unit 2 (about 730 MW), Schahfer 17 and 18 (about 847 MW), Culley and Craig. Challenges are in the D.C. and Ninth Circuits — [ArentFox Schiff, Sept. 16, 2026](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid). Eddystone was renewed by Order 202-26-40 on Aug. 21, 2026 [sibling] — [NRDC et al. filing](https://www.energy.gov/documents/motion-intervene-and-request-rehearing-natural-resources-defense-council-citizens-5)
- **New order type.** As of Oct. 15, 2026, DOE had for the ninth time this year let PJM direct data centers onto backup generation, and PJM had not used it [sibling] — [PJM](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)
- **Conflict.** Campbell's size is 1,560 MW in [ArentFox Schiff](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid) and POWER, and "roughly 1,420-MW" or "majority-owned, 1,420-MW" in [Utility Dive](https://www.utilitydive.com/news/appeals-court-vacates-doe-emergency-order-michigan-power-plant/830189/). This is likely nameplate against owned or net capacity, but I could not confirm that.

#### Current status: large loads at FERC

- **June 18, 2026:** six Section 206 show-cause orders, one each to PJM, MISO, SPP, CAISO, ISO-NE and NYISO, at 195 FERC ¶¶ 61,211-61,216 — [Willkie, June 30, 2026](https://www.willkie.com/publications/2026/06/ferc-directs-grid-operators-to-reform-procedures-for-large-loads-connecting-to-the-bulk-transmission). They preliminarily find tariffs appear unjust and unreasonable. They do not change any tariff or bind non-RTO areas, and FERC says they affect 200 million people in over 30 states — [Foley](https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/)
- **Five reform categories:** study processes; cost transparency and cost-shift protection; co-location; flexible-load service; and generation serving nearby load — [McGuireWoods, June 22, 2026](https://www.mcguirewoods.com/client-resources/alerts/2026/6/ferc-issues-section-206-show-cause-orders-directing-all-six-rtos-isos-to-justify-or-reform-large-load-integration-rules/)
- **Proposed definition:** a commercial or industrial customer at a single site, at least 50 MW peak, at 69 kV or above, not part of a co-location arrangement — [Orrick](https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies). DOE had proposed above 20 MW — [DOE letter, Oct. 23, 2025](https://www.energy.gov/sites/default/files/2025-10/403%20Large%20Loads%20Letter.pdf)
- **Clock:** reports July 20; abeyance requests Aug. 3 (for up to 90 days); responses Aug. 17; comments 30 days later — [Orrick](https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies). RM26-4 remains open — [McGuireWoods](https://www.mcguirewoods.com/client-resources/alerts/2026/6/ferc-issues-section-206-show-cause-orders-directing-all-six-rtos-isos-to-justify-or-reform-large-load-integration-rules/)
- **The jurisdiction retreat.** FERC "did not pursue the broad jurisdictional assertion contemplated in the ANOPR," and framed each order on its authority over transmission service — [Foley](https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/)
- **Related rulings.** PJM co-location: 193 FERC ¶ 61,217 (2025), rehearing at 195 FERC ¶ 61,209 (2026) — [Willkie](https://www.willkie.com/publications/2026/06/ferc-directs-grid-operators-to-reform-procedures-for-large-loads-connecting-to-the-bulk-transmission). SPP's HILL process accepted January 2026; SPP's non-firm CHILLS service and PJM's Expedited Interconnection Track approved June 2026 — [Orrick](https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies)
- **PJM large-load package (FERC order about Oct. 9, 2026; a Friday, inferred from coverage dated Oct. 12).** FERC largely rejected the plan, including the Interim Resource Adequacy Service, which let new large loads connect without matching new capacity if they accepted curtailment. FERC found provisions "appear to place obligations directly on eligible new large loads, which are, for the most part, retail customers," "dictate which retail customers ... will be curtailed," and that the compensation framework "appears to establish a retail rate." It approved PJM's large-load definition and a large-load registry — [Utility Dive](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/); [RTO Insider, Oct. 12](https://www.rtoinsider.com/147920-ferc-rejects-pjm-interim-resource-adequacy-service-proposal/). "States have a crucial role to play ... by designating which retail customers must be curtailed," and Rosner warned that excluding those loads from the demand curve could show surplus capacity while the region sheds load — [Utility Dive](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/)
- **PJM backstop (FERC order Sept. 29, 2026).** FERC only partly approved it, accepting a $555/MW-day offer cap on a MW-weighted basis. It found cost allocation, transmission-owner exit rules and LSE collateral may be unjust and unreasonable, rejected a co-op and municipal opt-out as discriminatory, and suggested allocating costs on updated load forecasts. NOVEC said it would have had to post about $2B in collateral. PJM's target is 6.8 GW, and the auction planned for Sept. 30 was postponed — [Utility Dive](https://www.utilitydive.com/news/pjm-delays-backstop-procurement-ferc-data-center/831751/). Swett's concurrence: "This commission will not be forced into accepting a deeply flawed, eleventh-hour procurement mechanism with billion-dollar implications for consumers." FERC itself: "having only such powers as are given to us by Congress, we will not pretend that all of these issues can be solved exclusively by market design in the federal sphere" — [same](https://www.utilitydive.com/news/pjm-delays-backstop-procurement-ferc-data-center/831751/)
- **DOE stepped in (Oct. 7, 2026).** In a statement of position, apparently its first at FERC in at least five years, DOE urged PJM to file by Oct. 29 and adopt FERC's fixes, citing the Ratepayer Protection Pledge. PJM-area signers include AEP, AES, CenterPoint, Dominion, Exelon, FirstEnergy and PPL. FERC's hearing track runs through February absent a fix — [Utility Dive](https://www.utilitydive.com/news/doe-pjm-ferc-ratepayer-protection-large-load-data-center/832479/). DOE backed FERC's concerns about cost allocation in particular — [same](https://www.utilitydive.com/news/doe-pjm-ferc-ratepayer-protection-large-load-data-center/832479/). PJM announced its new proposal on Oct. 29 — [RTO Insider, Oct. 30](https://www.rtoinsider.com/150274-pjm-refiles-reliability-backstop-procurement/) — and filed it on Nov. 9, 2026 as ER27-454 (date corrected 2026-12-28) — [PJM answer, Dec. 22, 2026](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf).
- **Note on sibling wording.** `wholesale-design.md` says FERC "largely accepted" the backstop, based on PJM's description. [Utility Dive's account](https://www.utilitydive.com/news/pjm-delays-backstop-procurement-ferc-data-center/831751/) of FERC's language is stronger ("only partly approve"), and should take precedence.
- **Other October items.** FERC called MISO's zero-injection plan incomplete [lead only] — [RTO Insider, Oct. 13](https://www.rtoinsider.com/147967-ferc-miso-zero-inject-gen-plan-large-loads-incomplete/). Eleven of 15 MISO states urged rejection of MISO's 120-day LARS study — [Utility Dive, updated Oct. 26](https://www.utilitydive.com/news/miso-large-load-lars-ferc-google-oms/849887/). A FERC reliability technical conference focused on data center flexibility [lead only] — [RTO Insider, Oct. 21](https://www.rtoinsider.com/149155-ferc-tech-conference-explores-nitty-gritty-data-center-flexibility/)

#### Current status: reliability standards

- NERC's board adopted computational-load standards at a special meeting on Oct. 26, 2026, and they now go to FERC. RTO Insider counts five new standards, keyworded CLO-001, -002, -003, FAC-001 and FAC-002 [lead only] — [RTO Insider](https://www.rtoinsider.com/149724-nerc-trustees-approve-large-loads-standards/); [Utility Dive, Oct. 27](https://www.utilitydive.com/news/reliability-standards-ai-data-centers-crypto-miners-pass-final-nerc-ba/833094/). They cover interconnection studies and modeling, operational data, and protection coordination and disturbance monitoring — [Utility Dive](https://www.utilitydive.com/news/reliability-standards-ai-data-centers-crypto-miners-pass-final-nerc-ba/833094/)
- A separate NERC project on ride-through and active power recovery was approved Oct. 21 [lead only] — [RTO Insider](https://www.rtoinsider.com/149147-nerc-standards-committee-approves-large-load-project/)
- NERC's long-term assessment (Jan. 29, 2026) projects 224 GW of summer peak growth over 10 years and flags 13 of 23 areas [sibling] — [NERC LTRA 2025](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf). Category 2 inverter-based resources became registered May 15, 2026 [sibling] — [NERC SOR 2026](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)

#### Current status: EPA

- **Endangerment finding:** rescinded Feb. 12, 2026, with vehicle GHG standards removed — [National Law Review](https://natlawreview.com/article/epa-repeals-greenhouse-gas-endangerment-finding). Litigation sits in the D.C. Circuit as *American Public Health Association v. EPA*, No. 26-1037, with no briefing schedule as of May 1 [snippet] — [Chesapeake Bay Foundation](https://www.cbf.org/litigation-cases/endangerment-finding/). A 25-AG coalition filed in March [snippet] — [State Impact Center](https://stateimpactcenter.org/ag-work/ag-actions/twenty-five-ags-filed-lawsuit-challenging-epas-endangerment-finding-repeal)
- **Power plant carbon:** Zeldin signed the final Partial Repeal of the Carbon Pollution Standards on Sept. 14, 2026, and paired it with a separate proposal to rescind the GHG findings for power plants and repeal Section 111 GHG regulation. Hearings were Oct. 1-2, 2026 — [EPA](https://www.epa.gov/stationary-sources-air-pollution/greenhouse-gas-standards-and-guidelines-fossil-fuel-fired-power). The partial repeal reportedly removes existing-steam guidelines and carbon capture requirements for certain new units [snippet]. **So the final repeal is partial and the full repeal is still a proposal.**
- **Litigation:** NGOs filed Sept. 17, 2026 in the D.C. Circuit — [CATF](https://www.catf.us/2026/09/epa-sued-over-repeal-of-power-plant-carbon-reduction-rules/). States filed Oct. 1, with counts varying between 21 states plus DC and cities, and "25 states and cities" [snippet] — [Daily Record](https://thedailyrecord.com/2026/10/01/maryland-joins-states-suing-epa-power-plant-carbon-rule/). No stay or merits ruling was found as of early October.
- **MATS:** EPA finalized repeal of the 2024 amendments on Feb. 24, 2026 — [EPA](https://www.epa.gov/stationary-sources-air-pollution/mercury-and-air-toxics-standards)

#### Current status: NRC

- **Rulemaking count:** 7 final and 15 proposed, with 6 more from the rewrite, as of August 2026 — [NIA, Sept. 2026](https://www.nuclearinnovationalliance.org/sites/default/files/2026-09/The%20Urgency%20of%20NRC%20Reform%20%28Updated%20September%202026%29%20.pdf). In May it was 5 final and 7 proposed of 27 planned, with 33 active rulemakings against a usual 3-6 a year — [POWER, May 2026](https://www.powermag.com/how-trumps-eo-14300-is-reshaping-nrc-nuclear-licensing-and-regulation/)
- **Deadline:** 18 months from May 23, 2025 is Nov. 23, 2026 (derived) — [EO 14300](https://www.govinfo.gov/content/pkg/FR-2025-05-29/pdf/2025-09798.pdf). The rewrite "is taking a bit longer" — [NIA](https://www.nuclearinnovationalliance.org/sites/default/files/2026-09/The%20Urgency%20of%20NRC%20Reform%20%28Updated%20September%202026%29%20.pdf). The chairman reportedly conceded some final rules will land past 18 months [snippet].
- **Part 53:** finalized March 2026 and required by the 2019 NEIMA law — [NIA](https://www.nuclearinnovationalliance.org/sites/default/files/2026-09/The%20Urgency%20of%20NRC%20Reform%20%28Updated%20September%202026%29%20.pdf)
- **Licensing:** TerraPower's Kemmerer construction permit came in March 2026, in 18 months against a 27-month schedule. Long Mott and Clinch River are expected at 18.5 and 17 months — [NIA](https://www.nuclearinnovationalliance.org/sites/default/files/2026-09/The%20Urgency%20of%20NRC%20Reform%20%28Updated%20September%202026%29%20.pdf). The NRC also lists a first restart approval at Palisades and 18 license renewals covering about 17 GW — [POWER](https://www.powermag.com/how-trumps-eo-14300-is-reshaping-nrc-nuclear-licensing-and-regulation/)
- **Reorganization:** announced Feb. 4, 2026 into three business lines, tied explicitly to EO 14300 — [POWER](https://www.powermag.com/nrc-launches-major-reorganization-as-licensing-deadlines-and-reform-workload-intensify/)

#### Current status: bills and rate cases

| Measure | Latest | Comparison | Source |
|---|---|---|---|
| US residential price, August 2026 | 18.16¢/kWh | 17.57¢ in Aug. 2025 (+3.4%) | [EIA EPM Table 5.3, released Oct. 23, 2026](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_3) |
| Residential, year to date | 18.19¢ | 17.03¢ (+6.8%) | [same](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_3) |
| Residential, 12 months to August | 18.04¢ | 16.94¢ (+6.5%) | [same](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_3) |
| Residential 2026 peak so far | 18.86¢ (April) | | [same](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_3) |
| Commercial and industrial, YTD | 14.04¢ (+5.6%); 9.09¢ (+6.9%) | | [same](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_3) |
| Annual residential path | 13.15¢ (2020), 16.00¢ (2023), 16.48¢ (2024), 17.23¢ (2025) | +31.0% from 2020 to 2025 (derived) | [same](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_3) |
| EIA forecast | 18.21¢ (2026), 18.68¢ (2027) | +5.3%, +2.6% | [STEO, Oct. 2026, Table 7c](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf) |
| Rate requests, 2026 | Q1 $9.4B, Q2 $9.2B, Q3 $4.5B; **$23.1B YTD** in 28 states | About $31B in 2025 and $15B in 2024 [snippet] | [Utility Dive](https://utilitydive.com/news/q3-electric-gas-rate-requests-powerlines-analysis/832609); [E&E News](https://www.eenews.net/articles/utilities-sought-a-record-31b-in-rate-increases-last-year/) |
| Q3 2026 detail | South $2.2B ($9B YTD), Northeast $900M, Midwest $800M, West $600M. More than double Q3 2025 | Largest in Q3: JCP&L, $253M base plus $476M deferred storm costs, about 8.8% on bills from 2028 | [Utility Dive](https://utilitydive.com/news/q3-electric-gas-rate-requests-powerlines-analysis/832609) |
| Largest in H1 2026 | Oncor, $1.2B | | [T&D World](https://www.tdworld.com/utility-business/article/55390697/utilities-ask-for-186-billion-in-rate-increases-through-first-half-of-2026) |
| What gets approved | 58% of dollars requested over the past two years; 2 of 83 requests from 2025 rejected, with nearly half still pending at the start of 2026 | PowerLines figures | [T&D World](https://www.tdworld.com/utility-business/article/55390697/utilities-ask-for-186-billion-in-rate-increases-through-first-half-of-2026) |
| Authorized electric ROE, H1 2026 | 9.84% average (9.79% ex-riders); 9.75% median of general cases | FY2025 9.84%; H1 2025 9.68%; FY2024 9.74% [snippet] | [S&P RRA, Sept. 3, 2026](https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/09/average-gas-roe-edges-down-as-electric-holds-firm-in-h1-2026) |
| State affordability actions | 362 actions in 46 states, DC and Puerto Rico | NJ business-model work; Indiana performance-based ratemaking | [Utility Dive on NCCETC, June 2026](https://www.utilitydive.com/news/states-taking-action-energy-affordability-issue-deepens-report/824580/) |
| Winter heating outlook | Electric heat +9%, gas +5.8%, propane +8.7%, heating oil +31.3% | NEADA | [Utility Dive](https://utilitydive.com/news/q3-electric-gas-rate-requests-powerlines-analysis/832609) |

- **Data conflict.** NCCETC reports April 2026 residential at 18.8¢, up 7.3% on the year — [Utility Dive](https://www.utilitydive.com/news/states-taking-action-energy-affordability-issue-deepens-report/824580/). EIA's current table gives 18.86¢ against 17.20¢, which is +9.7%. The difference appears to be the April 2025 base, and EIA's figures are preliminary and revised. EIA also differs with itself for 2025: 17.23¢ in the EPM against 17.30¢ in the STEO.
- EIA says wholesale prices are "just one component" of residential prices, which also carry transmission and distribution upgrades and capacity costs — [STEO, Oct. 2026](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)

#### Current status: wholesale and capacity (brief; see `wholesale-design.md`)

- PJM's 2028/29 auction (results July 14, 2026) cleared at the $325/MW-day cap, about 6.8 GW short, for $16.4B. Uncapped it would have been $554.72 and about $29.7B [sibling] — [POWER](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/); [Utility Dive](https://www.utilitydive.com/news/pjm-capacity-auction-price-cap-reserve-shortfall/825282/)
- PJM's H1 2026 total wholesale cost was $114.50/MWh against $76.16 in H1 2025 [sibling] — [PJM IMM](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf). EIA forecasts 2026 wholesale prices at $52/MWh across 11 hubs, up 11%, with PJM up 41% [sibling] — [STEO](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)

#### Current status: gas

- On Oct. 15, 2026 FERC proposed streamlined review of smaller LNG upgrades and an end to its own air-pollution tests for NGA approvals; Swett called the reforms necessary for energy security [lead only] — [RTO Insider](https://www.rtoinsider.com/148542-ferc-proposes-landmark-changes-how-reviews-lng-gas-pipelines/)

#### Current status: FERC's signature rules in court (see `transmission-interconnection.md`)

- **Order 2023 (generator interconnection):** the D.C. Circuit denied the petitions on July 31, 2026 in *Advanced Energy United v. FERC*, No. 23-1282 [sibling] — [White & Case](https://www.whitecase.com/insight-alert/dc-circuit-upholds-interconnection-reforms-ferc-order-no-2023)
- **Order 1920 (long-range transmission planning):** *Appalachian Voices v. FERC*, No. 24-1650, was argued at the Fourth Circuit on Sept. 15, 2026, with a decision pending [sibling] — [PJM joint motion, Sept. 25, 2026](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20260925-rm21-17-000.pdf)

#### Current status: Congress

- **Law since Dec. 3, 2026 (updated 2026-12-28).** BAAJA, H.R. 2347, was approved on that day as Public Law 119-155 — [National Archives](https://www.archives.gov/federal-register/laws/current.html). The table after the next three bullets gives its transmission and interconnection terms from the enrolled text. The three bullets describe the bill as of Nov. 1, 2026.
- BAAJA was introduced in the Senate on Sept. 30, 2026 by Whitehouse, Heinrich, Lee and Capito — [Utility Dive, Oct. 1](https://www.utilitydive.com/news/senate-permitting-bill-would-expand-federal-role-in-electric-transmission-s/831886/). Cloture on the motion to proceed is scheduled for Nov. 9 — [Utility Dive](https://www.utilitydive.com/news/baaja-permitting-reform-interregional-transmission-harder/873041/)
- **Contents:** would end the federal right of first refusal; require a FERC rule for consolidated interconnection and regional planning; let FERC penalize non-compliant utilities, including through lower ROE; give FERC transmission permitting authority; limit revocation of issued permits; and give applicants a right to sue over "disparate" treatment by project type — [Utility Dive](https://www.utilitydive.com/news/baaja-permitting-reform-interregional-transmission-harder/873041/); [Utility Dive, Oct. 1](https://www.utilitydive.com/news/senate-permitting-bill-would-expand-federal-role-in-electric-transmission-s/831886/). Data centers and crypto miners would pay for both new lines and existing-grid use — [Latitude Media](https://www.latitudemedia.com/news/are-data-centers-ready-to-pay-double-to-unclog-the-grid/)
- It was **not law** on Nov. 1, 2026. DOJ's October motions to revoke approvals for Maryland Offshore Wind, New England Wind and Revolution Wind drew Whitehouse's response, "This is how you blow up a permitting deal" — [Utility Dive, Oct. 22](https://www.utilitydive.com/news/trump-administration-asks-courts-to-revoke-permits-for-offshore-wind-farms/833735/). Heatmap describes an intensifying fight among Democrats, with objections from tribes, elected officials and environmental groups — [Heatmap](https://heatmap.news/politics/baaja-transmission)

**Public Law 119-155 on transmission and interconnection (added 2026-12-28).** Every row is from Division B, Title I of the [enrolled text](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm). "FPA" is the Federal Power Act section the act adds or amends. Dates are counted from Dec. 3, 2026.

| Topic | Act section | What the text says | Date |
|---|---|---|---|
| Federal siting permit | § 2101 (FPA § 216) | The DOE corridor condition is gone. FERC issues a permit if it finds, among other things, that the line is at least 230 kV, protects or benefits consumers, improves reliability and is consistent with the public interest. State siting authority stays except in the cases § 216(b)(1) lists. FERC's one-year wait for a state now runs from the filing with that state. Not in ERCOT | None stated |
| Upgrades in existing rights-of-way | § 2102 (FPA § 216A) | Work that maintains or raises capacity inside an existing right-of-way, or in the minimum area needed up to a quarter mile beside it, is not a major federal action under NEPA. Reconductoring is named | None stated |
| Regional and interregional planning | § 2103 (FPA § 225) | FERC must require regional processes and joint processes between neighboring regions, with common inputs and a common set of benefits. FERC planning orders in effect on Dec. 3, 2026, including those published on June 11, 2024, Dec. 6, 2024 and Apr. 28, 2025, count as compliance for the regional part. Not in ERCOT | FERC rule by June 1, 2027; processes filed by Dec. 3, 2028; a planning cycle at least every four years |
| Who pays | §§ 2101 and 2103 (FPA §§ 216(f), 225(g)) | Costs go to customers that benefit, "at least roughly commensurate" with the benefits. Customers with no benefit, or a trivial one, cannot be charged involuntarily | With the rows above |
| Local projects | § 2104 (FPA § 226) | State commissions may refer a utility's local planning to FERC. Possible remedies include a lower ROE, loss of the presumption of prudence and a civil penalty of up to $5 million per facility | FERC rule by Dec. 3, 2027 |
| Right of first refusal | § 2105 (FPA § 227) | A federal right of first refusal is prohibited for facilities selected in a regional or interregional plan for cost allocation, except as a FERC rule or order in effect on Dec. 3, 2026 provides. The section does not mention state laws | None stated |
| Interconnection and planning in one process | § 2106 (FPA § 228) | Each Transmission Organization must file a consolidated process: a 20-year view, published interconnection locations, an upfront fixed fee per MW, a single decision point, nonrefundable security and withdrawal penalties | FERC rule by June 3, 2028; filings by Dec. 3, 2028 |
| Data center transmission rates | § 2107(a) | FERC must revise its 1994 pricing policy so that these customers pay the embedded cost plus a reasonable assessment of the incremental cost. Incremental payments are credited to the utility's annual transmission revenue requirement. Non-firm service must cost less | New policy and proposed rule by Mar. 3, 2027; final rule within a year of the proposal |
| Data center retail costs | § 2107(b) (FPA § 229) | No part of the retail incremental cost may be recovered from other customers, even if the data center leaves early. The section says it neither expands nor reduces FERC or state jurisdiction | Sites that interconnect on or after Dec. 3, 2026 |
| Grid-enhancing technologies | § 2109 (FPA § 232) | Public utilities must evaluate dynamic line ratings, power flow control, topology optimization and high-performance conductors, and use them on covered projects when the benefits exceed the costs | FERC rule or order by Dec. 3, 2027 |
| Generator interconnection studies | § 2110 | FERC must start a rulemaking on its pro forma Large Generator Interconnection Procedures so that providers use computing tools such as automation to speed up studies | Start by Dec. 3, 2027, then at least every four years |
| Grid data | § 2111 (FPA § 233) | Data needed for an interconnection or planning study must be supplied within 15 days of a request, unless FERC sets another time for that kind of data | FERC rule or order by Dec. 3, 2027 |
| RTO governance | § 2116 (FPA §§ 205(h), 206(f)) | FERC has jurisdiction over the corporate governance of a Transmission Organization | None stated |
| Limit | § 2118(b) | Nothing in the title gives FERC authority over retail sales or local distribution | None stated |

#### Current status: states

- Georgia's PSC is 3-2 Republican after Democrats won two seats in 2025. On Nov. 3, 2026, District 3 (Hubbard, D, against Fitz Johnson, R) and District 5 (open; Josh Tolbert, R, against Shelia Edwards, D) are on the ballot. Democrats flip the commission by holding 3 and winning 5, and data center expansion for Georgia Power is the central issue [Wikipedia] — [2026 election page](https://en.wikipedia.org/wiki/2026_Georgia_Public_Service_Commission_election). Bloomberg ran the race as a national story on Oct. 30 [headline only] — [Bloomberg](https://www.bloomberg.com/news/articles/2026-10-30/georgia-public-service-commission-race-gains-attention-as-power-bills-rise), and Canary reports the solar industry is spending to flip the commission [headline only] — [Canary Media](https://www.canarymedia.com/articles/politics/solar-industry-spends-to-flip-control-of-georgia-utility-commission)
- State regulators pressed PJM for a governance structure with a greater state role as PJM prepares a FERC filing on decision-making [lead only] — [RTO Insider, Oct. 29](https://www.rtoinsider.com/150129-regulators-amplify-call-greater-state-involvement-pjm-policy/). FERC held a PJM governance technical conference under AD26-7 [sibling] — [IMM filings list](https://www.monitoringanalytics.com/filings/2026.shtml)
- Duke reversed course and will seek a South Carolina large-load tariff, while Dominion there plans to rely on individual contracts [lead only] — [RTO Insider, Oct. 29](https://www.rtoinsider.com/150058-in-reversal-duke-energy-seek-large-load-tariff-south-carolina/)
- Jefferies expected the uncapped PJM auction result to fuel Exelon's push for utility-owned generation in Illinois [sibling] — [Utility Dive, July 15, 2026](https://www.utilitydive.com/news/pjm-capacity-auction-price-cap-reserve-shortfall/825282/)
- Five state commissions (AR, LA, MS, MT, ND) have a complaint against MISO's $22B long-range portfolio, and a report questioned how it was organized [lead only] — [RTO Insider, Oct. 18](https://www.rtoinsider.com/148659-new-report-questions-origins-5-state-miso-long-range-tx-complaint/)

#### History within the window (superseded)

| Date | Event | Source |
|---|---|---|
| June 27-28, 2024 | *Jarkesy*; *Loper Bright* | [Jarkesy](https://www.law.cornell.edu/supremecourt/text/22-859); [Loper Bright](https://www.law.cornell.edu/supremecourt/text/22-451) |
| Feb. 18, 2025 | EO 14215 | [EO](https://www.govinfo.gov/content/pkg/FR-2025-02-24/pdf/2025-03063.pdf) |
| May 23, 2025 | EO 14300; first Campbell order the same day | [EO](https://www.govinfo.gov/content/pkg/FR-2025-05-29/pdf/2025-09798.pdf); [Michigan v. DOE](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf) |
| May 29, 2025 | *Seven County* | [opinion](https://www.law.cornell.edu/supremecourt/text/23-975) |
| June 13, 2025 | Commissioner Hanson's NRC service ends [Wikipedia] | [NRC page](https://en.wikipedia.org/wiki/Nuclear_Regulatory_Commission) |
| Aug. 15, 2025 | FERC accepts cost tariffs for Campbell and Eddystone | [POWER log](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log) |
| Oct. 23, 2025 | DOE § 403 directive, final action sought by Apr. 30, 2026 | [DOE letter](https://www.energy.gov/sites/default/files/2025-10/403%20Large%20Loads%20Letter.pdf) |
| Dec. 2025 | FERC directs PJM co-location rules | [Orrick](https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies) |
| Mar. 2026 | White House ratepayer protection pledge | [Latitude Media](https://www.latitudemedia.com/news/are-data-centers-ready-to-pay-double-to-unclog-the-grid/) |
| Apr. 16, 2026 | FERC says it will act by end of June [snippet detail] | [Holland & Knight](https://www.jdsupra.com/legalnews/ferc-to-act-on-large-load-4921249/) |

- PJM auction prices across the window: $28.92 (2024/25), $269.92, $329.17, $333.44 (2027/28) [sibling] — [PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)

### Inferences

- FERC missed DOE's April 30 date and answered with a different instrument. Section 403 sets a timetable, but it did not control the form of the action. That was the first real test of the DOE-FERC relationship, and FERC kept discretion while still delivering speed.
- The show-cause route has a legal logic: jurisdiction is the question a court would now decide without deference, so FERC avoided a broad claim over load interconnection. Section 206 lets it make findings about tariffs it already regulates.
- *Slaughter* changes the price of dissent more than the vote count. If the President can remove at will, the two Democratic commissioners serve at sufferance, even though the statute's party-balance clause is still on the books. Removing both would leave three, which is still a quorum.
- The Nov. 14 Campbell expiry is the first Campbell renewal since the D.C. Circuit's ruling (derived from the 90-day sequence). A new order would have to be written to the court's "immediate response by DOE in particular" test, so its text is worth reading closely. By the same 90-day logic, Eddystone comes up around the third week of November.
- The D.C. Circuit (Sept. 11) and FERC's two PJM orders (Sept. 29 and about Oct. 9) point the same way within a month: adequacy and retail treatment belong largely to states. That convergence is notable, because one came from a court ruling against the administration and the others from a Republican-majority commission.
- Rate requests in Q3 ($4.5B) were about half of Q1 and Q2, yet more than double Q3 2025, so the lower number is not a slowdown signal by itself. I did not check how seasonal filings are.

### Gaps

- **Search budget.** The planned search on CFTC posture was blocked by the session search limit, and no later searches ran. Not researched: CFTC energy enforcement, the NERC CEO, FERC's NEPA rule changes and Order 871, PURPA developments after Order 872, and state re-regulation bills in PJM states including any follow-up to Ohio HB 15. These are absent rather than unchanged. Order 1920 and Order 2023 status comes only from `transmission-interconnection.md`.
- Suggested sources not used: Brattle and RMI were not reached, and RBN Energy returned 403. Canary article bodies did not extract, so its items are headline-level.
- Whether DOE has sought rehearing or certiorari in *Michigan v. DOE* is unconfirmed. CMS only "expected" an appeal. I also could not confirm what DOE said in any post-Sept. 11 orders.
- Post-Aug. 17 status of the show-cause dockets (who filed, who sought abeyance) is not confirmed.
- The 3-2 party split rests on 2025 sources, though all five commissioners appear in fall 2026 coverage.
- Utility Dive says the October PJM order came "about five weeks after" the Sept. 29 backstop order, but its own coverage and RTO Insider's Oct. 12 date put them about 10 days apart. I used the dates.
- Ground News summarizes a Dominion request of $1.5B, which would exceed the Oncor request that T&D World calls the largest of H1 2026. Not reconciled.
- The circumstances of Commissioner Hanson's departure were not verified here. Wikipedia gives only an end date.
- Other Nov. 3, 2026 PUC races (Arizona and others) were not researched.
- The reported H1 2026 ROE figures come from a search excerpt, because S&P blocked the fetch. The earned-versus-authorized gap was not retrieved.
- Details of FERC's Oct. 15 gas proposal are lead-only.

---

## What are the live disagreements, and what is the strongest evidence on each side?

### Takeaway
The biggest disputes are about who decides and who pays. On legal authority, recent courts have tended to rule for limits, while political pressure pushes the other way. On economics, the evidence supports efficiency gains from markets and also supports the claim that regulated returns run high, so both restructuring advocates and utility critics have real data.

### Cited Findings

#### 1. Can DOE use 202(c) to manage long-term adequacy?

- **DOE and supporters:** the emergency term covers an anticipated shortage — [DOE position described in Michigan v. DOE](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf). DOE cited a NERC warning of elevated summer reserve risk, 2,700 MW of Michigan coal retired since 2020, and an OMS-MISO survey projecting a 1.4 GW deficit in 2027 and 8.2 GW by 2030 — [POWER log](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log). America's Power says Campbell ran above 650 MW every day from Jan. 21 to Feb. 1, 2026, and that capacity prices would have been higher without it — [RTO Insider](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/)
- **Opponents:** petitioners argued the very document DOE drew on showed sufficient capacity. The court held that DOE's circumstances were not a 202(c) emergency, and that DOE's reading would let it "pick its preferred power sources" — [Michigan v. DOE](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf). MISO's stakeholder sectors other than the Affiliate Sector largely rejected the orders' value on Oct. 21, 2026. Schahfer's two units were offline for most of their emergency run — [RTO Insider](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/). Clean Grid Alliance says the orders delay replacement resources, so "reliability cuts both ways" — [same](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/)
- **Cost evidence:** a report covered by Canary finds nearly half of US coal plants benefit from federal handouts and pollution exemptions [lead only] — [Canary Media](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us)
- **Status:** the law favors opponents on the expired order — [Michigan v. DOE](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf). The facts on the ground still favor DOE, since Campbell keeps running — [Utility Dive](https://www.utilitydive.com/news/cms-energy-ceo-predicts-data-center-progress-after-midterms/873057/)

#### 2. Does FERC have jurisdiction over large-load interconnection?

- **For:** DOE's four theories are that load interconnection is a critical part of open-access transmission service; that it directly affects wholesale rates under *EPSA*; that it does not touch retail sales or generation siting; and that any contrary view conflicts with the FPA's core purposes — [DOE letter](https://www.energy.gov/sites/default/files/2025-10/403%20Large%20Loads%20Letter.pdf). NRG supported the approach and wanted a stronger version: a rebuttable presumption at 230 kV and no 20 MW threshold — [NRG comments](https://www.nrg.com/assets/documents/energy-policy/comments-of-nrg-energy-interconnection-of-large-loads-signed-travis-kavulla.pdf)
- **Against:** the FPA text reserves local distribution and retail sales — [§ 824(b)(1)](https://www.law.cornell.edu/uscode/text/16/824). Manufacturers, refineries and data centers have long been treated as retail customers under state oversight — [Willkie](https://www.willkie.com/publications/2026/06/ferc-directs-grid-operators-to-reform-procedures-for-large-loads-connecting-to-the-bulk-transmission). Even Foley notes the credit question is complicated because a large retail customer may not be a direct transmission customer — [Foley](https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/)
- **Strongest evidence so far is FERC's own:** in October 2026 FERC refused PJM tariff terms that reached retail customers, saying they would dictate retail curtailment and "establish a retail rate," and pointed states to the task of deciding who gets curtailed — [Utility Dive](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/). Jefferies read that as positive for IPPs and expects any revival to be led by states, with Ohio and Pennsylvania key — [same](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/)
- **Status:** the broad question is unresolved, because FERC stepped around it in June. But the line is clearer after October: transmission service terms are federal, and retail treatment is state. DOE itself limited its proposal to direct connections to transmission facilities "to avoid even arguably affecting the States' jurisdiction" — [DOE letter](https://www.energy.gov/sites/default/files/2025-10/403%20Large%20Loads%20Letter.pdf)

#### 3. Does *Slaughter* break FERC?

- **Yes, eventually:** former commissioners warn of lost quorum, loss of market certainty, reversals with each election and fewer qualified candidates — [Utility Dive](https://www.utilitydive.com/news/former-ferc-officials-supreme-court-slaughter-ruling-expanding-presidential-power-fire-regulators/824842/). V&E flags due-process and impartiality concerns for FERC adjudications — [V&E](https://www.velaw.com/insights/supreme-court-curbs-agency-head-removal-protections-in-trump-v-slaughter-and-trump-v-cook-implications-for-the-federal-energy-regulatory-commission/)
- **No, or not soon:** Chatterjee and Glick see no near-term effect, and June's orders were unanimous — [Utility Dive](https://www.utilitydive.com/news/former-ferc-officials-supreme-court-slaughter-ruling-expanding-presidential-power-fire-regulators/824842/). LaCerte, a Republican commissioner, still publicly criticized "politics-driven" decisions in both New England and Texas [lead only] — [RTO Insider, Oct. 26](https://www.rtoinsider.com/149708-lacerte-lauds-southeast-decries-politics-energy-decisions/)
- **Open door:** *Cook* leaves room to argue that a long tradition of independence matters — [V&E](https://www.velaw.com/insights/supreme-court-curbs-agency-head-removal-protections-in-trump-v-slaughter-and-trump-v-cook-implications-for-the-federal-energy-regulatory-commission/). Former commissioners pressed a ratemaking analogy — [Steptoe](https://www.steptoe.com/en/news-publications/the-supreme-court-kicks-humphreys-to-the-curb-at-end-of-term-that-saw-continued-refinement-of-limits-to-agency-power.html)

#### 4. Are authorized returns too high?

- **Yes:** Dunkle Werner and Jarvis find a significant premium over capital-cost benchmarks; returns respond faster to increases than decreases because firms time their rate cases strategically; and excess costs to US consumers average $7B a year — [J. Public Economics 2026](https://doi.org/10.1016/j.jpubeco.2026.105654). Rode and Fischbeck's paper is titled as a puzzle on this same point; the abstract was not retrieved — [Energy Policy 2019](https://doi.org/10.1016/j.enpol.2019.110891). Jigar Shah's "utility greed" column argues the political version, as described by his critic — [Utility Dive op-ed](https://www.utilitydive.com/news/jigar-shah-electricity-bills-utility-profit-caruso/833188/)
- **No:** Guy Caruso cites an Alliance for Innovation and Infrastructure report that requested and authorized ROEs have trended down for two decades, that an authorized ROE is an opportunity and not a guarantee, and that regulators reviewed the spending — [Utility Dive op-ed](https://www.utilitydive.com/news/jigar-shah-electricity-bills-utility-profit-caruso/833188/). *Hope* itself says regulation does not ensure net revenues — [opinion](https://www.law.cornell.edu/supremecourt/text/320/591)
- **Data:** authorized electric ROE moved from 9.74% in 2024 to 9.84% in 2025 and H1 2026 [snippet] — [S&P RRA](https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/09/average-gas-roe-edges-down-as-electric-holds-firm-in-h1-2026)

#### 5. What is driving bills?

- **Not load growth, on the historical record:** LBNL researchers found that the recent national rise largely tracked inflation. States with the biggest increases typically had *shrinking* load, partly linked to net-metered solar, and RPS programs with costly incremental supply. Wildfire costs in California and gas price swings through 2022-23 also mattered — [Wiser et al., Electricity Journal 2025](https://doi.org/10.1016/j.tej.2025.107516). NCCETC says certain large loads in some markets "can actually put downward pressure on rates" — [Utility Dive](https://www.utilitydive.com/news/states-taking-action-energy-affordability-issue-deepens-report/824580/)
- **Data centers now, at least in PJM:** the market monitor says including data center load in the capacity market raised H1 2026 total wholesale cost by $11.11/MWh, or 9.7% [sibling] — [PJM IMM Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
- **Regional story:** Charles River Associates, as cited by Caruso, finds recent residential increases concentrated in California, the Northeast and parts of the Mid-Atlantic — [Utility Dive op-ed](https://www.utilitydive.com/news/jigar-shah-electricity-bills-utility-profit-caruso/833188/). Utilities blame infrastructure spending; EDF and CURE argue demand forecasts are being used to justify gas plants that ratepayers will carry for 30 years — [Utility Dive op-ed](https://www.utilitydive.com/news/utilities-want-fossil-plants-more-expensive-clean-energy-regulators/833301/). All three op-eds are advocacy.

#### 6. Did restructuring work?

- **Efficiency gains are real:** markets cut production costs 5%, mainly by reallocating output, and gains from trade rose 55% — [Cicala, AER 2022](https://doi.org/10.1257/aer.20172034). Investor-owned plants in restructured states improved most — [Fabrizio, Rose and Wolfram, AER 2007](https://doi.org/10.1257/aer.97.4.1250). Divested nuclear plants improved operating performance 10%, worth $2.5B a year — [Davis and Wolfram, AEJ Applied 2012](https://doi.org/10.1257/app.4.4.194)
- **But the consumer promise was oversold:** Borenstein and Bushnell argue the main political motive was rent shifting. Restructuring is generally viewed as a disappointment, because promised price cuts relied on unsustainable rent transfers, and rate changes were driven more by exogenous factors like gas prices — [Annual Review of Economics 2015](https://doi.org/10.1146/annurev-economics-080614-115630)
- **Current politics:** Caruso claims deregulated regions now perform worse on affordability — [Utility Dive op-ed](https://www.utilitydive.com/news/jigar-shah-electricity-bills-utility-profit-caruso/833188/). LaCerte praises the Southeast for enabling infrastructure and data center buildout [lead only] — [RTO Insider](https://www.rtoinsider.com/149708-lacerte-lauds-southeast-decries-politics-energy-decisions/). Against that, high-bill politics is not confined to restructured markets: data center expansion by Georgia Power is the central issue in Georgia's PSC race — [Wikipedia](https://en.wikipedia.org/wiki/2026_Georgia_Public_Service_Commission_election)

#### 7. Transmission: who builds, who pays

- **More build:** the US has insufficient transmission and investment is well below what would be needed — [Davis, Hausman and Rose, JEP 2023](https://doi.org/10.1257/jep.37.4.155). Incomplete integration cost $2B in 2022 in two markets, and four firms would have lost $1.3B had markets been integrated, which helps explain why incumbents may block lines — [Hausman, AER 2025](https://doi.org/10.1257/aer.20240276). BAAJA's sponsors want to end the federal ROFR, and Rep. Harder says "essentially no new interregional transmission" has been built in a long time — [Utility Dive](https://www.utilitydive.com/news/baaja-permitting-reform-interregional-transmission-harder/873041/)
- **Who pays:** five state commissions are challenging MISO's $22B portfolio [lead only] — [RTO Insider](https://www.rtoinsider.com/148659-new-report-questions-origins-5-state-miso-long-range-tx-complaint/). MISO has also opened two more reviews over ATC and Xcel delays and overruns [headline only] — [RTO Insider](https://www.rtoinsider.com/150108-miso-initiates-2-more-tx-reviews-atc-xcel-face-delays-cost-overruns/)
- **An unusual point of agreement:** even BAAJA's environmental critics support its transmission section. NRDC, John Podesta and the Sierra Club all singled it out, and Heinrich's case is SunZia, a 550-mile line that took 17 years. Heatmap's podcast billing calls the bill a "historic victory over utilities" — [Heatmap](https://heatmap.news/politics/baaja-transmission); [Heatmap podcast](https://heatmap.news/podcast/shift-key-158-david-pomerantz-2678162537). The fight is over the rest of the bill: lawyers warn the "Project Certainty" section could exempt fully permitted projects from future regulation, or even let a company orchestrate a delay to win a payout. Negotiators face a choice on amendments before the Nov. 9 vote — [Heatmap](https://heatmap.news/politics/baaja-permitting-certainty)

#### 8. Should large loads pay twice?

- **For:** As a bill in October 2026, BAAJA would charge data centers for new lines and existing-grid use, and Public Citizen's Tyson Slocum expected the industry to accept it. Two buyer groups endorsed it — [Latitude Media](https://www.latitudemedia.com/news/are-data-centers-ready-to-pay-double-to-unclog-the-grid/). Updated 2026-12-28: the law tells FERC to have them pay the embedded cost and a reasonable assessment of the incremental cost — [enrolled text, § 2107(a)(3)](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm)
- **Against:** Latitude notes that charging a customer twice for the same capacity was historically considered illegal — [same](https://www.latitudemedia.com/news/are-data-centers-ready-to-pay-double-to-unclog-the-grid/). Commissioner Chang warned bilateral TSAs may not be enough to prevent cost shifts — [Orrick](https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies)

#### 9. Speed against independence at the NRC

- **Speed:** the NRC calls EO 14300 the catalyst, and cites TerraPower at 18 months and Robinson's renewal in under 12 — [POWER](https://www.powermag.com/how-trumps-eo-14300-is-reshaping-nrc-nuclear-licensing-and-regulation/)
- **Independence:** the Nuclear Innovation Alliance, which supports reform, says rules should be written and reviewed "solely by technical experts," and that independence underpins the export reputation of US nuclear technology — [NIA](https://www.nuclearinnovationalliance.org/sites/default/files/2026-09/The%20Urgency%20of%20NRC%20Reform%20%28Updated%20September%202026%29%20.pdf)

#### 10. Federal carbon authority after repeal

- **EPA:** the actions "would ensure affordable and reliable energy supplies" — [EPA](https://www.epa.gov/stationary-sources-air-pollution/greenhouse-gas-standards-and-guidelines-fossil-fuel-fired-power)
- **Challengers:** states and NGOs in the D.C. Circuit argue the repeals are unlawful — [CATF](https://www.catf.us/2026/09/epa-sued-over-repeal-of-power-plant-carbon-reduction-rules/). The practical view is that rescinding the finding may limit future GHG standards unless Congress or a later agency acts — [National Law Review](https://natlawreview.com/article/epa-repeals-greenhouse-gas-endangerment-finding)

#### 11. How much consolidation is too much?

- **Against:** many Virginia state and local officials oppose NextEra-Dominion. Public Citizen calls NextEra's $4M White House ballroom donation "obviously very problematic," and says DOJ Antitrust could challenge the deal. The merger would reach a $138B rate base, and NextEra agreed in June to pay $150M to settle Florida political-interference allegations — [Utility Dive](https://www.utilitydive.com/news/nexteras-4m-trump-ballroom-donation-muddies-debate-over-dominion-merger/833201/)
- **For:** I did not read the companies' own case. The deal announcement cites 10 million customers and a pipeline above 130 GW. In fairness to NextEra, the donation came more than six months before the bid and cannot be recovered from FPL ratepayers, as a critic concedes — [same](https://www.utilitydive.com/news/nexteras-4m-trump-ballroom-donation-muddies-debate-over-dominion-merger/833201/)

### Inferences

- NextEra-Dominion matters for institutions as well as for size: a major Section 203 decision would come from a commission whose members may now be removable at will, while the state reviews run on their own political clocks.
- *Michigan v. DOE* has a sentence that reaches beyond DOE: "The federal government generally lacks statutory authority to address long-term reliability risks." Expect it to be quoted against federally driven adequacy designs, including capacity backstops. It looks like dicta on that point, and FERC's authority rests on tariffs, but the argument will be made. FERC's "we will not pretend" language in the backstop order suggests the commission already sees that limit.
- The practical result of debates 1 and 2 is a gap. DOE cannot run adequacy through 202(c) on the court's reading, FERC says it cannot solve the problem through market design or reach retail customers, and PJM's stopgaps were rejected in part. That leaves states with the job, in a region whose governors and regulators want more say but do not control the RTO. Expect curtailment rules, large-load tariffs and possibly utility-owned generation bills to move to statehouses.
- *Loper Bright* cuts in unexpected directions. It was expected to hurt the climate regulators, and its first big energy use here was against the deregulatory DOE. Agencies of either party lose when they rely on a broad reading of an old statute.
- The ROE debate may be more important through scale than through level. If Dunkle Werner and Jarvis are right about $7B a year, that was measured on past rate bases, and the premium grows with the $1.4T plan.
- Debates 4, 5 and 6 are often run together, and they should not be. Whether returns are too high, whether load growth raises rates and whether markets beat regulation are three separate empirical questions with different answers in different regions.

### Gaps

- Primary filings from NARUC or state commissions opposing the DOE ANOPR were not read. The "against" case above comes from statute and law-firm framing.
- The AII and Charles River reports were read only through Caruso's op-ed, and Shah's Newsweek column only through its critic.
- RFF's BAAJA transmission analysis is headline-level only.
- No current study of retail bills in restructured against vertically integrated states was found.
- The Wiser et al. study window ends around 2024, before the 2025-26 price run-up, so it cannot settle what is driving current bills.

---

## What do newcomers commonly get wrong?

### Takeaway
Most errors come from treating the system as a single chain of command or treating words like "deregulated," "independent," "rate increase" and "vacated" as if they meant what they mean in everyday speech. The text of the statutes and orders usually corrects the error quickly.

### Cited Findings

1. **"FERC sets my electric bill."** FERC's reach stops at wholesale sales and transmission; retail is excluded by the FPA's own text — [§ 824(b)(1)](https://www.law.cornell.edu/uscode/text/16/824). Large transmission-level customers are the exception in practice, since FERC-set transmission rates can be almost their entire utility bill — [RAP guide, p.30](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)
2. **"FERC or NERC can order new plants."** Section 215 expressly denies authority to order new generation or transmission or to enforce adequacy standards — [§ 824o(i)(2)](https://www.law.cornell.edu/uscode/text/16/824o)
3. **"Deregulated means unregulated."** Distribution stayed a regulated monopoly in restructured states; the change was to generation and retail supply — [RAP guide, p.10](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf). Retail models differ too: most choice states have a default supplier, while Texas has none — [RAP guide, glossary](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)
4. **"Rate base is what the utility collects."** RAP calls this an error: rate base is the investment, and the revenue requirement is the larger annual number — [RAP guide, p.52](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf). Worked example B shows $10B against $2.4B.
5. **"ROE is a guaranteed profit margin."** It applies to the equity share of rate base, not to revenue, and it is an opportunity. *Hope* says regulation "does not insure that the business shall produce net revenues" — [opinion](https://www.law.cornell.edu/supremecourt/text/320/591). In example B, one year of lag on $1B cuts the earned figure to 8.01%.
6. **"There is a regulatory compact."** Common shorthand, but RAP notes that nowhere in the line from *Munn* through *Duquesne* did the Supreme Court accept the notion, and there is no binding agreement protecting utility owners — [RAP guide, p.6](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)
7. **"A $4.5B request is a $4.5B increase."** Requests are not outcomes. PowerLines says 58% of dollars requested over the past two years were approved. But "cut" is not "rejected," since only 2 of 83 requests from 2025 were rejected outright, with nearly half still pending at the start of 2026 — [T&D World](https://www.tdworld.com/utility-business/article/55390697/utilities-ask-for-186-billion-in-rate-increases-through-first-half-of-2026)
8. **"*Loper Bright* ended deference to FERC."** It ended deference on what a statute means. Where the best reading is a delegation of discretion, courts police the boundaries and reasoned decisionmaking — [opinion](https://www.law.cornell.edu/supremecourt/text/22-451). *Hope*'s end-result test is a different doctrine, and *Seven County* increased deference on NEPA — [opinion](https://www.law.cornell.edu/supremecourt/text/23-975)
9. **"*Hughes* banned state support for generation."** The Court called its holding "limited" and listed what it did not touch — [opinion](https://www.law.cornell.edu/supremecourt/text/14-614). The test is whether the support is tethered to wholesale market participation.
10. **"*EPSA* let FERC regulate retail."** The Court upheld the rule because it governed wholesale compensation and FERC "has not regulated retail sales" — [opinion](https://www.law.cornell.edu/supremecourt/text/14-840). FERC applied that same limit against PJM in October 2026 — [Utility Dive](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/)
11. **"*Slaughter* fired FERC's commissioners."** It decided the FTC's clause. FERC is likely covered by its reasoning, but the Court addressed only officials before it, and no FERC removal was found — [Steptoe](https://www.steptoe.com/en/news-publications/the-supreme-court-kicks-humphreys-to-the-curb-at-end-of-term-that-saw-continued-refinement-of-limits-to-agency-power.html). The removal clause still sits in the U.S. Code — [42 U.S.C. § 7171(b)](https://www.law.cornell.edu/uscode/text/42/7171)
12. **"The court shut Campbell."** It vacated one expired order, and the plant keeps running under later orders held in abeyance — [opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf); [Utility Dive](https://www.utilitydive.com/news/cms-energy-ceo-predicts-data-center-progress-after-midterms/873057/)
13. **"FERC issued a large-load rule."** There is no final rule and no NOPR. Many anticipated a NOPR, but FERC chose six show-cause orders that changed no tariff, and RM26-4 stays open — [Willkie](https://www.willkie.com/publications/2026/06/ferc-directs-grid-operators-to-reform-procedures-for-large-loads-connecting-to-the-bulk-transmission); [Foley](https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/); [McGuireWoods](https://www.mcguirewoods.com/client-resources/alerts/2026/6/ferc-issues-section-206-show-cause-orders-directing-all-six-rtos-isos-to-justify-or-reform-large-load-integration-rules/)
14. **"The endangerment repeal killed the power plant rule."** They are separate actions under different sections. Power-plant GHG rules are in a partial final repeal plus a separate pending proposal — [EPA](https://www.epa.gov/stationary-sources-air-pollution/greenhouse-gas-standards-and-guidelines-fossil-fuel-fired-power)
15. **"A NERC alert binds like a standard."** The May 2026 Level 3 alert says it "does not create a mandatory obligation" [sibling] — [NERC](https://www.nerc.com/globalassets/programs/bpsa/alerts/level-3-computational-load-alert.pdf). This trips up even careful coverage: Utility Dive quotes NERC describing actions entities "must implement" — [Utility Dive](https://www.utilitydive.com/news/reliability-standards-ai-data-centers-crypto-miners-pass-final-nerc-ba/833094/). The alert's own text controls. Standards are different, and those take effect through FERC approval — [§ 824o](https://www.law.cornell.edu/uscode/text/16/824o)
16. **"PUHCA still blocks utility ownership."** It was repealed in 2005, though FERC Section 203, state merger review and books-and-records access remain — [15 U.S.C. § 79](https://www.law.cornell.edu/uscode/text/15/79); [§ 824b](https://www.law.cornell.edu/uscode/text/16/824b)
17. **"PURPA's must-buy applies everywhere."** It can be lifted where QFs have access to competitive markets — [§ 824a-3(m)](https://www.law.cornell.edu/uscode/text/16/824a-3)
18. **"Public power answers to the PUC and FERC."** Consumer-owned utilities are generally outside state commission regulation — [RAP guide, p.27](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf) — and largely exempt from FPA Part II — [§ 824(f)](https://www.law.cornell.edu/uscode/text/16/824). Reliability standards still bind them — [§ 824o(b)(1)](https://www.law.cornell.edu/uscode/text/16/824o)
19. **"FERC-approved means FERC-set."** Under Section 205 the seller proposes and FERC accepts or rejects. PJM's rejected IRAS and refiled backstop are live examples [lead only] — [RTO Insider](https://www.rtoinsider.com/147920-ferc-rejects-pjm-interim-resource-adequacy-service-proposal/)
20. **"Market losses can be fixed after the fact."** Mon Power's $145M complaint runs into market finality and the bar on retroactive reruns, as generators argue — [Utility Dive](https://www.utilitydive.com/news/pjm-ferc-mon-power-winter-storm-fern-complaint/872855/). Section 206 refunds are also limited to a defined window — [§ 824e(b)](https://www.law.cornell.edu/uscode/text/16/824e)
21. **"Part 53 is Trump's nuclear reform."** Part 53 traces to the 2019 NEIMA statute; EO 14300 is a separate and broader rewrite — [NIA](https://www.nuclearinnovationalliance.org/sites/default/files/2026-09/The%20Urgency%20of%20NRC%20Reform%20%28Updated%20September%202026%29%20.pdf)
22. **"A monopoly is regulated only because it is a monopoly."** Haas's Oct. 19, 2026 post argues regulation often addresses the monopoly but not the *natural* part: the scale economies. Many distribution costs do not rise with use, which is the real rate-design problem — [Energy Institute at Haas](https://energyathaas.wordpress.com/2026/10/19/when-monopoly-comes-naturally/)
23. **"Wholesale prices are the retail price."** EIA calls them just one component — [STEO, Oct. 2026](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf). So the two need not move together month to month.
24. **"An RTO can just write rules for data centers."** RTOs file tariffs under FERC's jurisdiction, and FERC said PJM's tariff could not place obligations on retail customers or set a retail rate — [Utility Dive](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/)
25. **"FERC will fix the data center problem."** FERC's own words on Sept. 29: "we will not pretend that all of these issues can be solved exclusively by market design in the federal sphere" — [Utility Dive](https://www.utilitydive.com/news/pjm-delays-backstop-procurement-ferc-data-center/831751/)

### Inferences

- A quick test for any regulatory headline: which statute, which section, who filed, is it final, and who is the payer. Most mistaken takes fail one of those five.
- The most costly newcomer error in 2026 is confusing a preliminary or procedural step with a change in rights. Show-cause orders, proposed rules, requests and vacated expired orders all look like outcomes in headlines.

### Gaps

- The PowerLines reports themselves were not read, only press coverage of them.
- Retail-choice state counts were not verified, so item 3 omits a count. RAP's map is dated 2010.

---

## Which leading indicators, data releases and calendar events do practitioners track?

### Takeaway
The next 60 days are unusually dense: elections Nov. 3, BAAJA cloture Nov. 9, a Campbell expiry around Nov. 14, NRC's Nov. 23 EO deadline and PJM's December auction. The best leading signals are often not the headline events but regulatory text and filings: OIRA postings, 10-Q disclosures of 202(c) costs, Federal Register dates that set refund clocks, and how DOE words its next order.

### Cited Findings

#### Dated calendar

| Date | Event | Why it matters | Source |
|---|---|---|---|
| Nov. 3, 2026 | Midterms; Georgia PSC Districts 3 and 5 | Could flip a major elected PUC; governors' races shape data center policy | [Wikipedia](https://en.wikipedia.org/wiki/2026_Georgia_Public_Service_Commission_election); [RTO Insider](https://www.rtoinsider.com/data-centers-futures-hinge-on-what-governors-will-do/) [lead only] |
| Nov. 9, 2026 | Senate cloture vote on the motion to proceed to BAAJA (scheduled) | First floor test of permitting reform | [Utility Dive](https://www.utilitydive.com/news/baaja-permitting-reform-interregional-transmission-harder/873041/) |
| Nov. 9, 2026 | PJM FRR, DR and DER plan deadlines [sibling] | Inputs to the December auction | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.pdf) |
| Nov. 10, 2026 | EIA STEO [sibling] | Retail and wholesale forecasts | [EIA](https://www.eia.gov/outlooks/steo/) |
| About Nov. 14, 2026 | Current Campbell order expires [snippet] | First Campbell renewal decision after the vacatur | [Michigan AG](https://www.michigan.gov/ag/news/press-releases/2026/08/17/ag-nessel-to-challenge-6th-unlawful-doe-order-forcing-operation-of-jh-campbell-plant) |
| About mid-Nov. 2026 | NERC Winter Reliability Assessment, estimated [sibling] | Winter risk framing | [NERC 2025-26 WRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_wra_2025.pdf) |
| Nov. 23, 2026 | EO 14300's 18-month mark (derived) | Measure of NRC delivery | [EO](https://www.govinfo.gov/content/pkg/FR-2025-05-29/pdf/2025-09798.pdf) |
| Nov. 24, 2026 | Electric Power Monthly, September data | Next retail price print | [EIA release note](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_3) |
| Dec. 9-15, 2026 | PJM 2029/30 auction, results Dec. 22 [sibling] | A fourth straight cap would add pressure on the collar | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.pdf) |
| Early 2027 (estimated) | NERC LTRA; 2025 edition came Jan. 29, 2026 [sibling] | Adequacy narrative | [NERC LTRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf) |
| Early 2027 | NRC Part 57 (high-volume microreactor licensing) expected final | Past the EO's 18-month mark | [NIA](https://www.nuclearinnovationalliance.org/sites/default/files/2026-09/The%20Urgency%20of%20NRC%20Reform%20%28Updated%20September%202026%29%20.pdf) |
| Through Feb. 2027 | FERC hearing track on PJM backstop issues, unless the refiling moots it | Cost allocation for new firm capacity | [Utility Dive](https://www.utilitydive.com/news/doe-pjm-ferc-ratepayer-protection-large-load-data-center/832479/) |
| Mar. 1, 2027 | PJM backstop targeted to open, dependent on FERC [sibling] | Test of who pays for new firm capacity | [PJM](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/) |
| Mar. 3, 2027 | FERC's new transmission pricing policy and proposed rule for data centers due under Public Law 119-155 (added 2026-12-28) | Sets who pays for lines built for large loads | [Enrolled text, § 2107(a)(3)](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm) |
| June 1, 2027 | FERC's rule on regional and interregional planning due under Public Law 119-155 (added 2026-12-28) | Sets what joint plans between neighboring regions must contain | [Enrolled text, § 2103](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm) |
| June 1, 2027 | MISO's tougher LMR penalties start | Demand response economics | [Utility Dive](https://www.utilitydive.com/news/ferc-miso-penalties-demand-side-resource-lmr/873006/) |
| June 30, 2027 | Rosner's term ends; holdover allowed to end of that session | First post-*Slaughter* test of Democratic seat renewal | [Wikipedia table](https://en.wikipedia.org/wiki/Federal_Energy_Regulatory_Commission); [42 U.S.C. § 7171(b)](https://www.law.cornell.edu/uscode/text/42/7171) |
| Open-dated | Fourth Circuit Order 1920 decision; show-cause dockets; RM26-4; NERC CLO filing at FERC; 202(c) challenges in the D.C. and Ninth Circuits; APHA v. EPA, No. 26-1037; carbon repeal petitions; Virginia SCC and FERC review of NextEra-Dominion; PJM governance filing; FERC gas NOPR comments | | Sources in the third question |

#### Recurring data and where to look

- **EIA Electric Power Monthly, Table 5.3,** for retail price by sector, and table 5.6-type state data for regional splits; latest release Oct. 23, 2026 with August data — [EIA](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_3)
- **EIA STEO Table 7c** for regional retail forecasts, and its growth chart — [EIA](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)
- **PowerLines quarterly index** for rate requests; the Q3 2026 edition came out in late October — [Utility Dive](https://utilitydive.com/news/q3-electric-gas-rate-requests-powerlines-analysis/832609)
- **S&P RRA semiannual ROE reports,** with the H1 report published Sept. 3, 2026 [snippet] — [S&P](https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/09/average-gas-roe-edges-down-as-electric-holds-firm-in-h1-2026)
- **Quarterly earnings and 10-Q filings.** Capex plan changes appear here first (AEP +30%), and this is where 202(c) costs surface. CMS's $303M came from a securities filing, not a press release — [Utility Dive](https://www.utilitydive.com/news/cms-energy-ceo-predicts-data-center-progress-after-midterms/873057/)
- **DOE's CESER 202(c) pages and POWER's order log,** though the log was last updated Apr. 2, 2026 when read — [POWER](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log). Sierra Club also runs a cost calculator — [RTO Insider](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/)
- **OIRA's review list** for NRC and other formerly independent agency rules, under [EO 14215](https://www.govinfo.gov/content/pkg/FR-2025-02-24/pdf/2025-03063.pdf). NIA keeps an OIRA tracker and an expected-timeline page for NRC rules — [NIA](https://www.nuclearinnovationalliance.org/sites/default/files/2026-09/The%20Urgency%20of%20NRC%20Reform%20%28Updated%20September%202026%29%20.pdf)
- **Federal Register publication dates,** because they set Section 206 refund effective dates on FERC-initiated actions — [§ 824e(b)](https://www.law.cornell.edu/uscode/text/16/824e); [McGuireWoods](https://www.mcguirewoods.com/client-resources/alerts/2026/6/ferc-issues-section-206-show-cause-orders-directing-all-six-rtos-isos-to-justify-or-reform-large-load-integration-rules/)
- **NERC State of Reliability, LTRA, seasonal assessments and project pages** [sibling] — [NERC SOR 2026](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)
- **Market monitor quarterly reports,** particularly data center cost attributions [sibling] — [Monitoring Analytics](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026.shtml)
- **RTO Insider's FERC agenda summaries,** published just before each open meeting, for example Oct. 12, 2026 — [RTO Insider](https://www.rtoinsider.com/)
- **NCCETC's "50 States" reports** for state policy counts — [Utility Dive](https://www.utilitydive.com/news/states-taking-action-energy-affordability-issue-deepens-report/824580/)
- **State dockets:** large-load tariffs, general rate cases, IRPs and merger cases, with Virginia's SCC now the most watched — [RTO Insider](https://www.rtoinsider.com/150267-dominion-holds-earnings-call-as-merger-review-ramps-up/)

#### What the numbers mean and where they stand

- **Authorized ROE:** the H1 2026 general-case median is 9.75% [snippet] — [S&P RRA](https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/09/average-gas-roe-edges-down-as-electric-holds-firm-in-h1-2026)
- **Residential price growth:** YTD +6.8% against EIA's full-year +5.3%. EIA's Q4 2026 forecast of 18.16¢ against 17.63¢ in Q4 2025 is +3.0%, so EIA expects the pace to cool — [STEO, Oct. 2026, Table 7c](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)
- **Rate requests:** $23.1B through Q3 2026 becomes $27.6B if Q4 matches Q3's $4.5B. Matching 2025's roughly $31B would need about $8B in Q4 (derived) — [Utility Dive](https://utilitydive.com/news/q3-electric-gas-rate-requests-powerlines-analysis/832609)
- **Campbell net cost:** $303M as of Sept. 30, 2026 — [Utility Dive](https://www.utilitydive.com/news/cms-energy-ceo-predicts-data-center-progress-after-midterms/873057/). Sierra Club's seven-order net tally is above $620M — [RTO Insider](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/)
- **PJM cap versus uncapped:** $325 against $554.72 at the last auction [sibling] — [POWER](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/)
- **Commission votes:** June's six orders were unanimous. In my reading, concurrences are now the place to look for disagreement, such as the joint Chang-Rosner statement on MISO — [Utility Dive](https://www.utilitydive.com/news/ferc-miso-penalties-demand-side-resource-lmr/873006/) — and Swett's "mess" language on PJM — [Utility Dive](https://www.utilitydive.com/news/pjm-delays-backstop-procurement-ferc-data-center/831751/)

### Inferences

An authorized ROE clearly below 9.5% or above 10% would be a real regime signal. That threshold is my judgment, not a sourced figure.

Leading indicators, in rough order of signal value over the next 12 months:

1. **How DOE words its next Campbell order.** If it recites a state failure and an immediate need, it is trying to fit the court's test. If it repeats the old rationale, it is setting up a fight, possibly with a further appeal.
2. **Any presidential removal or non-renomination at FERC, NRC or CFTC.** One event would reprice independence faster than any legal memo.
3. **The Georgia PSC result.** A flip would be taken as a referendum on data center cost allocation in a vertically integrated state, and other elected PUCs would notice.
4. **State curtailment and large-load rules, especially in Ohio and Pennsylvania.** After FERC's October order, this is where PJM's large-load fight moves. Also watch whether FERC acts on abeyance-period filings as a set or one at a time.
5. **How FERC carries out BAAJA.** Updated 2026-12-28: the bill became Public Law 119-155 on Dec. 3, 2026. FERC's first dates under it are Mar. 3 and June 1, 2027.
6. **The ROE-to-capex ratio in rate orders.** Watch whether commissions respond to bill pressure by trimming ROE, cutting equity layers or deferring capex. Example B shows the capex route is by far the most powerful.
7. **How commissions treat DOE loan savings** in Alliant-type cases. That will show whether federal credit reaches customers.
8. **Whether the NRC's LNT and ALARA proposals appear,** and when. Those are the hardest parts of the rewrite, and they test the distance between the EO and the agency's technical judgment.

### Gaps

- FERC's November and December 2026 open meeting dates were not confirmed, because ferc.gov was blocked and the search budget was used up. FERC has usually met monthly, and the October agenda summary appeared Oct. 12.
- The NARUC annual meeting date was not confirmed.
- The Campbell Nov. 14 date comes from a search excerpt of a Michigan AG release (403 on fetch), though it matches the 90-day sequence.
- The appeal deadline in *Michigan v. DOE* was not calculated, because it depends on rehearing timing that could not be confirmed.
- The next PowerLines and RRA publication dates are unknown and are estimated by pattern only.
- The CFTC's calendar and any energy-related rulemaking were not researched.
